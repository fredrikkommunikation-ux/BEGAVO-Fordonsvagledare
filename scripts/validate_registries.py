#!/usr/bin/env python3
"""Structural quality checks for BEGAVO Fordonsvägledare JSON registries.

This test validates data shape and traceability fields. It does NOT verify that
a source is genuine, current, applicable, or that a technical claim is correct.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REGISTRIES = {
    "data/obd-register.json": "records",
    "data/awd-bromsprov-register.json": "records",
    "data/kopplingsanordningar-register.json": "records",
    "data/kallregister.json": "sources",
}
STATUSES = {"verified", "manufacturer_info_required", "unverified"}
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
URL_RE = re.compile(r"^https://")


def fail(errors, message):
    errors.append(message)


def check_record(record, path, index, errors):
    where = f"{path} {index}"
    if not isinstance(record, dict):
        fail(errors, f"{where}: record must be an object")
        return
    status = record.get("verification_status")
    if status not in STATUSES:
        fail(errors, f"{where}: invalid or missing verification_status")
    if status == "verified":
        required = ("manufacturer", "source_title", "source_url", "verified_on")
        for field in required:
            if not record.get(field):
                fail(errors, f"{where}: verified record missing {field}")
        if record.get("source_url") and not URL_RE.match(str(record["source_url"])):
            fail(errors, f"{where}: source_url must use https")
        if record.get("verified_on") and not DATE_RE.match(str(record["verified_on"])):
            fail(errors, f"{where}: verified_on must use YYYY-MM-DD")
        if path.endswith("obd-register.json") and not record.get("location_description"):
            fail(errors, f"{where}: verified OBD record needs location_description")
        if path.endswith("awd-bromsprov-register.json"):
            if not record.get("drive_configuration"):
                fail(errors, f"{where}: verified AWD record needs drive_configuration")
            if not record.get("brake_test_method"):
                fail(errors, f"{where}: verified AWD record needs brake_test_method")
            if record.get("roller_brake_tester_allowed") not in {True, False, "conditional", "unknown"}:
                fail(errors, f"{where}: invalid roller_brake_tester_allowed")
        if path.endswith("kopplingsanordningar-register.json"):
            if not record.get("coupling_device_type"):
                fail(errors, f"{where}: verified coupling record needs coupling_device_type")
            if not record.get("coupling_manufacturer"):
                fail(errors, f"{where}: verified coupling record needs coupling_manufacturer")


def main():
    errors = []
    for relative, collection_key in REGISTRIES.items():
        path = ROOT / relative
        if not path.is_file():
            fail(errors, f"{relative}: file not found")
            continue
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except (json.JSONDecodeError, UnicodeDecodeError) as exc:
            fail(errors, f"{relative}: invalid JSON ({exc})")
            continue
        if not isinstance(data, dict):
            fail(errors, f"{relative}: top level must be an object")
            continue
        collection = data.get(collection_key)
        if not isinstance(collection, list):
            fail(errors, f"{relative}: '{collection_key}' must be an array")
            continue
        if collection_key == "records":
            for index, record in enumerate(collection):
                check_record(record, relative, index, errors)
        else:
            for index, source in enumerate(collection):
                where = f"{relative} source {index}"
                if not isinstance(source, dict):
                    fail(errors, f"{where}: source must be an object")
                    continue
                if not source.get("id") or not source.get("organisation") or not source.get("source_name"):
                    fail(errors, f"{where}: id, organisation and source_name are required")
                url = source.get("source_url")
                if url is not None and not URL_RE.match(str(url)):
                    fail(errors, f"{where}: source_url must use https or be null")
    if errors:
        print("QUALITY CHECK FAILED")
        for error in errors:
            print(f"- {error}")
        return 1
    print("QUALITY CHECK PASSED")
    print("All registry JSON files are valid and structurally consistent.")
    print("Note: source authenticity, currentness and technical correctness require human verification.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
