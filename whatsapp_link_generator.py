#!/usr/bin/env python3
"""Build wa.me click-to-chat links from a phone number and message."""
import argparse
import re
import sys
from urllib.parse import quote


def normalize_number(number):
    """Return digits-only international number, or raise ValueError."""
    digits = re.sub(r"[\s\-()]", "", number.strip())
    if digits.startswith("+"):
        digits = digits[1:]
    if digits.startswith("00"):
        digits = digits[2:]
    if not digits.isdigit():
        raise ValueError("phone number must contain digits only "
                         "(spaces, dashes and a leading + are allowed)")
    if not 7 <= len(digits) <= 15:
        raise ValueError("phone number must be 7 to 15 digits including country code")
    if digits.startswith("0"):
        raise ValueError("use the international format with country code, "
                         "without a leading 0")
    return digits


def build_link(number, message=""):
    digits = normalize_number(number)
    link = f"https://wa.me/{digits}"
    if message:
        link += f"?text={quote(message)}"
    return link


def main(argv=None):
    parser = argparse.ArgumentParser(description="Generate a WhatsApp wa.me link.")
    parser.add_argument("number", help="Phone number in international format, "
                                       "e.g. +1 234 567 890")
    parser.add_argument("message", nargs="*", help="Optional prefilled message")
    args = parser.parse_args(argv)
    try:
        print(build_link(args.number, " ".join(args.message)))
    except ValueError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
