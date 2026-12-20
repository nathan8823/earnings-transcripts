#!/usr/bin/env python3
"""Unit tests for MotleyFoolScraper._extract_company.

Run: python3 -m pytest test_company_name.py -q   (or: python3 test_company_name.py)

Regression guard: the old regex turned "NIKE (NKE) Q2 2027 ..." into company "N".
"""
import unittest

from scrape_transcripts import MotleyFoolScraper

E = MotleyFoolScraper._extract_company


class CompanyNameTest(unittest.TestCase):
    def test_all_caps_name(self):
        self.assertEqual(E("NIKE (NKE) Q2 2027 Earnings Call Transcript", "NKE"), "NIKE")

    def test_name_equals_ticker(self):
        self.assertEqual(E("IBM (IBM) Q4 2025 Earnings Call Transcript", "IBM"), "IBM")

    def test_digit_name(self):
        self.assertEqual(E("3M (MMM) Q3 2025 Earnings Call Transcript", "MMM"), "3M")

    def test_mixed_case_name(self):
        self.assertEqual(
            E("Micron Technology (MU) Q1 2027 Earnings Call Transcript", "MU"),
            "Micron Technology",
        )

    def test_bare_ticker(self):
        self.assertEqual(E("Wells Fargo WFC Q4 2025 Earnings Call Transcript", "WFC"), "Wells Fargo")

    def test_unknown_ticker_falls_back_to_parens(self):
        self.assertEqual(E("NIKE (NKE) Q2 2027 Earnings Call Transcript", "UNKNOWN"), "NIKE")

    def test_no_match(self):
        self.assertEqual(E("Earnings Call Transcript", "UNKNOWN"), "")


if __name__ == "__main__":
    unittest.main()
