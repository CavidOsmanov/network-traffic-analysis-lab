#!/usr/bin/env python3
"""Summarize protocol, address, and DNS fields exported by tshark."""

import argparse
import csv
from collections import Counter
from pathlib import Path


def summarize(rows):
    protocols = Counter()
    endpoints = Counter()
    dns_queries = Counter()
    for row in rows:
        protocol = row.get("_ws.col.Protocol", "").strip()
        if protocol:
            protocols[protocol] += 1
        for column in ("ip.src", "ip.dst"):
            address = row.get(column, "").strip()
            if address:
                endpoints[address] += 1
        query = row.get("dns.qry.name", "").strip()
        if query:
            dns_queries[query] += 1
    return protocols, endpoints, dns_queries


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_file", type=Path, help="tshark CSV export with documented field headers")
    args = parser.parse_args()
    if not args.csv_file.is_file():
        parser.error(f"not a readable file: {args.csv_file}")
    with args.csv_file.open(newline="", encoding="utf-8") as handle:
        protocols, endpoints, dns_queries = summarize(csv.DictReader(handle))
    for title, counts in (("Protocols", protocols), ("IP endpoints", endpoints), ("DNS queries", dns_queries)):
        print(f"{title}:")
        if not counts:
            print("  (none)")
        for value, count in counts.most_common():
            print(f"  {value}: {count}")


if __name__ == "__main__":
    main()
