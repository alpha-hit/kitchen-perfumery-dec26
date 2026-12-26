#!/usr/bin/env python3
"""Tests for the Kitchen Perfumery entry."""

import os
import tempfile

from main import ENTRY, write_entry

NOTES = [
    "coffee", "vanilla", "jasmine", "orange blossom",
    "pear", "pink pepper", "patchouli", "cedar",
]


def test_length():
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)


def test_all_notes_and_grams():
    low = ENTRY.lower()
    for note in NOTES:
        assert note in low, note
    assert ENTRY.count("g,") + ENTRY.count("g;") + ENTRY.count("g.") >= 8


def test_steps_maceration_safety():
    low = ENTRY.lower()
    for word in ["water bath", "14 days", "rest 7", "patch-test", "ifra"]:
        assert word in low, word


def test_write_entry():
    with tempfile.TemporaryDirectory() as tmp:
        os.environ["MAKEFUN_OUTPUT_DIR"] = tmp
        path = write_entry()
        with open(path, encoding="utf-8") as f:
            assert f.read() == ENTRY


if __name__ == "__main__":
    test_length()
    test_all_notes_and_grams()
    test_steps_maceration_safety()
    test_write_entry()
    print(f"all tests pass; entry is {len(ENTRY)} characters")
