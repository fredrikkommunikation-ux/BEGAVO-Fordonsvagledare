#!/usr/bin/env python3
"""Contract tests for the vehicle search filters using fictional, isolated fixtures.

These tests do not validate technical vehicle facts and do not load production data.
"""
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FIXTURE_PATH = ROOT / "tests" / "fixtures" / "search-cases.json"


def matches(record, query):
    manufacturer = str(query.get("manufacturer", "")).strip().lower()
    model = str(query.get("model", "")).strip().lower()
    year = str(query.get("year", "")).strip()
    topic = query.get("topic", "all")

    record_make = str(record.get("manufacturer", "")).lower()
    record_model = str(record.get("model") or record.get("vehicle_model") or "").lower()

    if manufacturer and manufacturer not in record_make:
        return False
    if model and model not in record_model:
        return False
    if year:
        if not year.isdigit() or len(year) != 4:
            return False
        start = int(record.get("model_year_from") or 0)
        end = int(record.get("model_year_to") or 9999)
        if not start <= int(year) <= end:
            return False
    return topic == "all" or record.get("topic") == topic


class SearchContractTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        payload = json.loads(FIXTURE_PATH.read_text(encoding="utf-8"))
        if payload.get("test_only") is not True:
            raise AssertionError("Fixture must be explicitly marked test_only")
        cls.records = payload["records"]
        cls.cases = payload["cases"]

    def test_fixture_records_are_clearly_non_production(self):
        for record in self.records:
            self.assertEqual(record.get("verification_status"), "unverified")
            self.assertNotIn("source_url", record)
            self.assertNotIn("source_title", record)

    def test_search_contract_cases(self):
        for case in self.cases:
            with self.subTest(case=case["name"]):
                query = {key: case[key] for key in ("manufacturer", "model", "year", "topic")}
                found = sum(matches(record, query) for record in self.records)
                self.assertEqual(found, case["expected"])

    def test_fixtures_are_not_inside_production_data_directory(self):
        self.assertFalse((ROOT / "data" / "search-cases.json").exists())


if __name__ == "__main__":
    unittest.main(verbosity=2)
