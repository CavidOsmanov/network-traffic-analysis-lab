import unittest
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from summarize_flows import summarize


class SummarizeFlowsTests(unittest.TestCase):
    def test_summarizes_protocols_addresses_and_dns(self):
        rows = [
            {"_ws.col.Protocol": "DNS", "ip.src": "192.0.2.1", "ip.dst": "203.0.113.53", "dns.qry.name": "example.invalid"},
            {"_ws.col.Protocol": "DNS", "ip.src": "203.0.113.53", "ip.dst": "192.0.2.1", "dns.qry.name": "example.invalid"},
        ]
        protocols, endpoints, dns = summarize(rows)
        self.assertEqual(protocols["DNS"], 2)
        self.assertEqual(endpoints["192.0.2.1"], 2)
        self.assertEqual(dns["example.invalid"], 2)

    def test_ignores_empty_fields(self):
        self.assertEqual([dict(counter) for counter in summarize([{}])], [{}, {}, {}])


if __name__ == "__main__":
    unittest.main()
