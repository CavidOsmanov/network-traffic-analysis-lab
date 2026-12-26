# Network Traffic Analysis Lab

![Focus](https://img.shields.io/badge/Focus-Network%20Analysis-173b63) ![Tools](https://img.shields.io/badge/Tools-Wireshark%20%7C%20tshark-1e5b9a) ![Status](https://img.shields.io/badge/Status-Learning%20lab-446b8a)

A small Python workflow for summarizing packet fields exported from an authorized PCAP with Wireshark/tshark. No packet capture is included; the bundled CSV is synthetic and exists only to exercise the analyzer.

## Objectives

- Export selected packet metadata from a capture using `tshark`.
- Summarize protocols, source/destination addresses, and DNS query names.
- Keep analysis scoped to traffic you own or are explicitly authorized to inspect.

## Requirements

- Python 3.10 or newer (standard library only)
- Wireshark or `tshark` for exporting fields from a PCAP
- A PCAP captured in an authorized lab or provided for analysis

## Installation and use

```bash
git clone https://github.com/CavidOsmanov/network-traffic-analysis-lab.git
cd network-traffic-analysis-lab
python3 src/summarize_flows.py data/sample_flows.csv
```

Export the expected fields from a local PCAP (replace the input path):

```bash
tshark -r capture.pcap -T fields -E header=y -E separator=, -E quote=d \\
  -e frame.number -e frame.time -e ip.src -e ip.dst -e _ws.col.Protocol -e dns.qry.name \\
  > data/flows.csv
python3 src/summarize_flows.py data/flows.csv
```

Review and protect exported data: packet metadata can contain sensitive internal addresses, domain names, and user activity. The script does not inspect payloads or determine whether traffic is malicious.

## Practical implementation

`src/summarize_flows.py` consumes the exported CSV and counts protocol names, source/destination addresses, and observed DNS query names. Tests run against a clearly synthetic fixture.

## Tests

```bash
python3 -m unittest discover -s tests -v
```

## Screenshots

No screenshots or PCAPs are included yet. Add screenshots from your own authorized analysis in `docs/screenshots/`, with sensitive details redacted.

## Results and findings

The sample CSV is generated synthetic data, not a packet capture and not evidence of a real network event. Record the capture source, time range, export fields, limitations, and independently validated observations here when you analyze your own authorized PCAP.

## Lessons learned

- Exporting a small, explicit field set makes first-pass analysis repeatable.
- Protocol labels and DNS observations are context, not verdicts.
- Preserve the original capture and document filters and time ranges.

## License

MIT. See [LICENSE](LICENSE).
