#########################################################################
# If not stated otherwise in this file or this component's Licenses.txt
# file the following copyright and licenses apply:
#
# Copyright 2026 RDK Management
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
# http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.
##########################################################################

import argparse
import ipaddress
import json
import sys

from scapy.all import Packet, rdpcap
from scapy.layers.dhcp6 import (
    DHCP6_Advertise,
    DHCP6_Release,
    DHCP6_Reply,
    DHCP6_Request,
    DHCP6_Solicit,
    DHCP6OptIAAddress,
    DHCP6OptIA_NA,
    DHCP6OptIA_PD,
    DHCP6OptIAPrefix,
)
from scapy.layers.inet6 import (
    ICMPv6EchoReply,
    ICMPv6EchoRequest,
    ICMPv6ND_NA,
    ICMPv6ND_NS,
    ICMPv6ND_RA,
    ICMPv6NDOptPrefixInfo,
    ICMPv6ND_RS,
    IPv6,
)


def packet_types(packets):
    results = []
    message_layers = (
        (1, DHCP6_Solicit),
        (2, DHCP6_Advertise),
        (3, DHCP6_Request),
        (7, DHCP6_Reply),
        (8, DHCP6_Release),
    )
    for packet in packets:
        for message_type, message_layer in message_layers:
            if message_layer in packet:
                results.append(message_type)
                break
    return results


def find_options(packet, option_type):
    # Scapy nests IA sub-options (e.g. IA_PD -> IAPrefix) inside list fields
    # such as iapdopt/ianaopts, so walk payloads and packet-valued fields.
    options = []

    def walk(layer):
        while layer is not None and layer.__class__.__name__ != "NoPayload":
            if isinstance(layer, option_type):
                options.append(layer)
            for value in layer.fields.values():
                items = value if isinstance(value, (list, tuple)) else [value]
                for item in items:
                    if isinstance(item, Packet):
                        walk(item)
            layer = layer.payload

    walk(packet)
    return options


def contains_ordered_sequence(values, expected):
    if not expected:
        return True
    index = 0
    for value in values:
        if value == expected[index]:
            index += 1
            if index == len(expected):
                return True
    return False


def filter_packets_after_epoch(packets, after_epoch=None):
    if after_epoch is None:
        return packets
    return [packet for packet in packets if float(packet.time) >= after_epoch]


def ipv6_values_in_network(values, network):
    """Match either IA_NA addresses or delegated prefixes against a network."""
    target = ipaddress.IPv6Network(network, strict=False)
    return all(
        ipaddress.IPv6Network(value, strict=False).subnet_of(target)
        if "/" in value else ipaddress.IPv6Address(value) in target
        for value in values
    )


def analyze_dhcp(packets, mode, expected_prefix, expected_pool, forbid_release):
    expected_types = [1, 2, 3, 7]
    types = packet_types(packets)
    release_absent = 8 not in types
    reply_packets = [packet for packet in packets if DHCP6_Reply in packet]
    option_type = DHCP6OptIA_PD if mode == "dhcp_pd" else DHCP6OptIA_NA
    address_option_type = DHCP6OptIAPrefix if mode == "dhcp_pd" else DHCP6OptIAAddress
    request_packets = [
        packet for packet in packets
        if DHCP6_Solicit in packet or DHCP6_Request in packet
    ]
    request_has_ia = any(
        find_options(packet, option_type) for packet in request_packets
    )
    delegated_values = []
    lifetimes = []
    for packet in reply_packets:
        if not find_options(packet, option_type):
            continue
        for option in find_options(packet, address_option_type):
            if mode == "dhcp_pd":
                prefix = str(option.prefix) + "/" + str(option.plen)
                delegated_values.append(prefix)
            else:
                delegated_values.append(str(option.addr))
            lifetimes.append((int(option.preflft), int(option.validlft)))
    has_exchange = contains_ordered_sequence(types, expected_types)
    has_expected = bool(delegated_values)
    values_in_range = True
    for network in (expected_prefix, expected_pool):
        if network:
            values_in_range = ipv6_values_in_network(delegated_values, network) and values_in_range
    positive_lifetimes = bool(lifetimes) and all(
        preferred > 0 and valid > 0 for preferred, valid in lifetimes
    )
    passed = (
        has_exchange and has_expected and values_in_range
        and positive_lifetimes and request_has_ia
        and (release_absent or not forbid_release)
    )
    return {
        "mode": mode,
        "passed": passed,
        "message_types": types,
        "exchange_present": has_exchange,
        "request_has_ia": request_has_ia,
        "release_absent": release_absent,
        "release_check_required": forbid_release,
        "addresses_or_prefixes": delegated_values,
        "lifetimes": lifetimes,
        "positive_lifetimes": positive_lifetimes,
        "expected_network_match": values_in_range,
    }


def analyze_ra(packets, expected_prefix, require_rs):
    advertisements = [packet for packet in packets if ICMPv6ND_RA in packet]
    solicitations = [packet for packet in packets if ICMPv6ND_RS in packet]
    prefixes = []
    router_sources = []
    router_lifetimes = []
    for packet in advertisements:
        if IPv6 in packet:
            router_sources.append(str(packet[IPv6].src))
        router_lifetimes.append(int(packet[ICMPv6ND_RA].routerlifetime))
        for option in find_options(packet, ICMPv6NDOptPrefixInfo):
            prefixes.append({
                "prefix": str(option.prefix) + "/" + str(option.prefixlen),
                "autonomous": bool(option.A),
                "on_link": bool(option.L),
                "valid_lifetime": int(option.validlifetime),
                "preferred_lifetime": int(option.preferredlifetime),
            })
    prefix_match = bool(prefixes)
    if expected_prefix:
        prefix_match = ipv6_values_in_network(
            [item["prefix"] for item in prefixes], expected_prefix,
        ) and prefix_match
    pio_valid = bool(prefixes) and all(
        item["autonomous"] and item["on_link"]
        and item["valid_lifetime"] > 0 and item["preferred_lifetime"] > 0
        and item["preferred_lifetime"] <= item["valid_lifetime"]
        and ipaddress.IPv6Network(item["prefix"], strict=False).prefixlen == 64
        for item in prefixes
    )
    router_lifetime_valid = bool(router_lifetimes) and all(
        lifetime > 0 for lifetime in router_lifetimes
    )
    rs_present = bool(solicitations)
    passed = (
        bool(advertisements) and pio_valid and prefix_match
        and router_lifetime_valid
    )
    if require_rs:
        passed = passed and rs_present
    return {
        "mode": "ra",
        "passed": passed,
        "advertisements": len(advertisements),
        "solicitations": len(solicitations),
        "router_sources": router_sources,
        "router_lifetimes": router_lifetimes,
        "router_lifetime_valid": router_lifetime_valid,
        "prefixes": prefixes,
        "rs_present": rs_present,
        "expected_prefix_match": prefix_match,
    }


def analyze_ra_mo(packets, expected_managed=None, expected_other=None):
    advertisements = [packet for packet in packets if ICMPv6ND_RA in packet]
    flags = [
        {
            "managed": bool(packet[ICMPv6ND_RA].M),
            "other": bool(packet[ICMPv6ND_RA].O),
        }
        for packet in advertisements
    ]
    # Without expectations, an RA's mere presence says nothing about M/O flags.
    verifiable = expected_managed is not None or expected_other is not None
    passed = bool(advertisements) and verifiable
    if expected_managed is not None:
        passed = passed and all(item["managed"] is expected_managed for item in flags)
    if expected_other is not None:
        passed = passed and all(item["other"] is expected_other for item in flags)
    result = {
        "mode": "ra_mo",
        "passed": passed,
        "advertisements": len(advertisements),
        "flags": flags,
        "managed": flags[0]["managed"] if flags else None,
        "other": flags[0]["other"] if flags else None,
    }
    if not verifiable:
        result["error"] = "ra_mo requires expected_managed and/or expected_other"
    return result


def analyze_ra_pio(packets):
    advertisements = [packet for packet in packets if ICMPv6ND_RA in packet]
    prefixes = []
    for packet in advertisements:
        for option in find_options(packet, ICMPv6NDOptPrefixInfo):
            prefixes.append({
                "prefix": str(option.prefix) + "/" + str(option.prefixlen),
                "autonomous": bool(option.A),
                "on_link": bool(option.L),
                "valid_lifetime": int(option.validlifetime),
                "preferred_lifetime": int(option.preferredlifetime),
            })
    usable_prefixes = []
    for item in prefixes:
        try:
            network = ipaddress.IPv6Network(item["prefix"], strict=False)
            valid = (
                network.prefixlen == 64
                and item["autonomous"]
                and item["valid_lifetime"] > 0
                and item["preferred_lifetime"] > 0
                and item["preferred_lifetime"] <= item["valid_lifetime"]
            )
        except ValueError:
            valid = False
        if valid:
            usable_prefixes.append(item)
    return {
        "mode": "ra_pio",
        "passed": bool(advertisements) and bool(usable_prefixes),
        "advertisements": len(advertisements),
        "prefixes": prefixes,
        "usable_prefixes": usable_prefixes,
    }


def analyze_icmp6_echo(packets, expected_sources, expected_target):
    target = ipaddress.IPv6Address(expected_target)
    sources = [ipaddress.IPv6Address(value) for value in expected_sources]
    exchanges = []
    for source in sources:
        request_count = sum(
            1 for packet in packets
            if IPv6 in packet
            and ICMPv6EchoRequest in packet
            and ipaddress.IPv6Address(packet[IPv6].src) == source
            and ipaddress.IPv6Address(packet[IPv6].dst) == target
        )
        reply_count = sum(
            1 for packet in packets
            if IPv6 in packet
            and ICMPv6EchoReply in packet
            and ipaddress.IPv6Address(packet[IPv6].src) == target
            and ipaddress.IPv6Address(packet[IPv6].dst) == source
        )
        exchanges.append({
            "source": str(source),
            "target": str(target),
            "requests": request_count,
            "replies": reply_count,
            "passed": request_count > 0 and reply_count > 0,
        })
    return {
        "mode": "icmp6_echo",
        "passed": bool(exchanges) and all(item["passed"] for item in exchanges),
        "exchanges": exchanges,
    }


def analyze_wan_ra(packets, expected_prefix, expected_lifetime):
    expected_network = ipaddress.IPv6Network(expected_prefix, strict=False)
    advertisements = [packet for packet in packets if ICMPv6ND_RA in packet]
    prefixes = []
    router_sources = []
    lifetimes = []
    flags_valid = bool(advertisements)
    prefix_valid = bool(advertisements) and expected_network.prefixlen == 64
    for packet in advertisements:
        advertisement = packet[ICMPv6ND_RA]
        flags_valid = flags_valid and bool(advertisement.M) and bool(advertisement.O)
        lifetimes.append(int(advertisement.routerlifetime))
        if IPv6 in packet:
            router_sources.append(str(packet[IPv6].src))
        options = find_options(packet, ICMPv6NDOptPrefixInfo)
        # Every RA must carry the configured PIO, not just one RA in the capture.
        prefix_valid = prefix_valid and bool(options)
        for option in options:
            network = ipaddress.IPv6Network(
                str(option.prefix) + "/" + str(option.prefixlen), strict=False
            )
            prefixes.append({
                "prefix": str(network),
                "autonomous": bool(option.A),
                "valid_lifetime": int(option.validlifetime),
                "preferred_lifetime": int(option.preferredlifetime),
            })
            prefix_valid = prefix_valid and network == expected_network and not option.A
    lifetime_valid = bool(lifetimes) and expected_lifetime > 0 and all(
        lifetime == expected_lifetime for lifetime in lifetimes
    )
    sources_valid = len(router_sources) == len(advertisements) and bool(router_sources) and all(
        ipaddress.IPv6Address(source).is_link_local for source in router_sources
    )
    return {
        "mode": "wan_ra_profile",
        "passed": flags_valid and prefix_valid and lifetime_valid and sources_valid,
        "advertisements": len(advertisements),
        "managed_and_other_flags": flags_valid,
        "router_sources": router_sources,
        "router_sources_valid": sources_valid,
        "router_lifetimes": lifetimes,
        "router_lifetime_valid": lifetime_valid,
        "prefixes": prefixes,
        "prefix_valid": prefix_valid,
    }


def analyze_dhcp_outage(packets):
    types = packet_types(packets)
    solicit_count = types.count(1)
    no_server_response = 2 not in types and 7 not in types
    return {
        "mode": "dhcp_server_outage",
        "passed": solicit_count >= 2 and no_server_response,
        "message_types": types,
        "solicit_count": solicit_count,
        "no_advertise_or_reply": no_server_response,
    }


def analyze_reboot_recovery(packets, expected_prefix, expected_pool):
    iana = analyze_dhcp(packets, "dhcp_iana", expected_prefix, "", False)
    delegated = analyze_dhcp(packets, "dhcp_pd", "", expected_pool, False)
    passed = iana["passed"] and delegated["passed"]
    return {
        "mode": "reboot_recovery",
        "passed": passed,
        "dhcp_iana": iana,
        "dhcp_pd": delegated,
    }


def analyze_dad_and_no_ia_pd(packets):
    probes = []
    defended_targets = set()
    ia_pd_present = False
    for packet in packets:
        if ICMPv6ND_NS in packet and IPv6 in packet:
            target = str(packet[ICMPv6ND_NS].tgt)
            if packet[IPv6].src == "::":
                probes.append(target)
        if ICMPv6ND_NA in packet:
            defended_targets.add(str(packet[ICMPv6ND_NA].tgt))
        if find_options(packet, DHCP6OptIA_PD):
            ia_pd_present = True
    unique_probes = sorted(set(probes))
    defended = sorted(set(unique_probes).intersection(defended_targets))
    passed = bool(unique_probes) and not defended and not ia_pd_present
    return {
        "mode": "dad_and_no_ia_pd",
        "passed": passed,
        "dad_probe_targets": unique_probes,
        "defended_targets": defended,
        "ia_pd_present": ia_pd_present,
    }


def analyze_unsolicited_ra_interval(packets, max_interval, router_lifetime):
    advertisements = [
        packet for packet in packets
        if ICMPv6ND_RA in packet and IPv6 in packet
        and packet[IPv6].dst.lower() == "ff02::1"
    ]
    solicitations = [packet for packet in packets if ICMPv6ND_RS in packet]
    timestamps = [float(packet.time) for packet in advertisements]
    intervals = [
        round(timestamps[index] - timestamps[index - 1], 3)
        for index in range(1, len(timestamps))
    ]
    actual_lifetimes = [
        int(packet[ICMPv6ND_RA].routerlifetime) for packet in advertisements
    ]
    bounds_valid = bool(intervals) and all(
        interval <= max_interval and interval < router_lifetime
        for interval in intervals
    )
    ra_lifetimes_valid = bool(actual_lifetimes) and all(
        0 < lifetime <= router_lifetime for lifetime in actual_lifetimes
    )
    passed = (
        len(advertisements) >= 2 and not solicitations
        and bounds_valid and ra_lifetimes_valid
    )
    return {
        "mode": "unsolicited_ra_interval",
        "passed": passed,
        "unsolicited_advertisements": len(advertisements),
        "router_solicitations": len(solicitations),
        "intervals": intervals,
        "max_interval": max_interval,
        "router_lifetime_bound": router_lifetime,
        "interval_bounds_valid": bounds_valid,
        "ra_lifetimes": actual_lifetimes,
        "ra_lifetimes_valid": ra_lifetimes_valid,
    }


def analyze_packets(
    packets, mode, expected_prefix="", expected_pool="", require_rs=False,
    forbid_release=False, after_epoch=None, expected_router_lifetime=None,
    max_ra_interval=None, ra_router_lifetime=None, expected_sources=None,
    expected_target="", expected_managed=None, expected_other=None,
):
    """Analyze decoded packets with the same result shape used by the CLI."""
    packets = filter_packets_after_epoch(packets, after_epoch)
    if mode == "ra":
        return analyze_ra(packets, expected_prefix, require_rs)
    if mode == "ra_mo":
        return analyze_ra_mo(packets, expected_managed, expected_other)
    if mode == "ra_pio":
        return analyze_ra_pio(packets)
    if mode == "icmp6_echo":
        if not expected_sources or not expected_target:
            raise ValueError("icmp6_echo requires expected sources and target")
        return analyze_icmp6_echo(packets, expected_sources, expected_target)
    if mode == "wan_ra_profile":
        if not expected_prefix or expected_router_lifetime is None or expected_router_lifetime <= 0:
            raise ValueError("wan_ra_profile requires a prefix and a positive router lifetime")
        return analyze_wan_ra(packets, expected_prefix, expected_router_lifetime)
    if mode == "dhcp_server_outage":
        return analyze_dhcp_outage(packets)
    if mode == "reboot_recovery":
        return analyze_reboot_recovery(packets, expected_prefix, expected_pool)
    if mode == "dad_and_no_ia_pd":
        return analyze_dad_and_no_ia_pd(packets)
    if mode == "unsolicited_ra_interval":
        if max_ra_interval is None or ra_router_lifetime is None:
            raise ValueError("Both RA timing bounds are required")
        return analyze_unsolicited_ra_interval(packets, max_ra_interval, ra_router_lifetime)
    if mode in ("dhcp_pd", "dhcp_iana"):
        return analyze_dhcp(packets, mode, expected_prefix, expected_pool, forbid_release)
    raise ValueError("Unsupported Packet Analyzer mode: " + mode)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--pcap", required=True)
    parser.add_argument(
        "--mode", required=True,
        choices=(
            "dhcp_pd", "dhcp_iana", "ra", "ra_mo", "ra_pio",
            "icmp6_echo", "wan_ra_profile",
            "dhcp_server_outage", "reboot_recovery",
            "dad_and_no_ia_pd", "unsolicited_ra_interval",
        ),
    )
    parser.add_argument("--expected-prefix", default="")
    parser.add_argument("--expected-pool", default="")
    parser.add_argument("--require-rs", action="store_true")
    parser.add_argument("--forbid-release", action="store_true")
    parser.add_argument("--expected-router-lifetime", type=int)
    parser.add_argument("--max-ra-interval", type=float)
    parser.add_argument("--ra-router-lifetime", type=float)
    parser.add_argument("--expected-source", action="append", default=[])
    parser.add_argument("--expected-target", default="")
    parser.add_argument("--expected-managed", choices=("true", "false"))
    parser.add_argument("--expected-other", choices=("true", "false"))
    parser.add_argument(
        "--after-epoch", type=float, default=None,
        help="Analyze only packets captured at or after this epoch timestamp",
    )
    arguments = parser.parse_args()
    if arguments.mode == "wan_ra_profile" and (
        not arguments.expected_prefix or arguments.expected_router_lifetime is None
        or arguments.expected_router_lifetime <= 0
    ):
        parser.error("wan_ra_profile requires --expected-prefix and a positive --expected-router-lifetime")
    if arguments.mode == "icmp6_echo" and (
        not arguments.expected_source or not arguments.expected_target
    ):
        parser.error("icmp6_echo requires --expected-source and --expected-target")
    try:
        result = analyze_packets(
            rdpcap(arguments.pcap), arguments.mode,
            expected_prefix=arguments.expected_prefix,
            expected_pool=arguments.expected_pool, require_rs=arguments.require_rs,
            forbid_release=arguments.forbid_release, after_epoch=arguments.after_epoch,
            expected_router_lifetime=arguments.expected_router_lifetime,
            max_ra_interval=arguments.max_ra_interval,
            ra_router_lifetime=arguments.ra_router_lifetime,
            expected_sources=arguments.expected_source,
            expected_target=arguments.expected_target,
            expected_managed=(
                None if arguments.expected_managed is None
                else arguments.expected_managed == "true"
            ),
            expected_other=(
                None if arguments.expected_other is None
                else arguments.expected_other == "true"
            ),
        )
        print(json.dumps(result, sort_keys=True))
        return 0 if result["passed"] else 1
    except (OSError, ValueError) as error:
        print(json.dumps({"passed": False, "error": str(error)}, sort_keys=True))
        return 2


if __name__ == "__main__":
    sys.exit(main())
