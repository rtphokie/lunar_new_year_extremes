#!/usr/bin/env python3
# python
from datetime import date
import argparse
import lunardate
"""Utilities for Chinese Lunar calendar conversions.

Provides get_lunar_new_year(year) -> datetime.date which returns the
Gregorian date of the lunar new year (lunar month=1, day=1) for the
specified year.

This module depends on the third-party package `lunardate`.
Example:
    >>> from lunar import get_lunar_new_year
    >>> get_lunar_new_year(2023)
    datetime.date(2023, 1, 22)
"""

def get_lunar_new_year(year: int) -> date:
    """Return the Gregorian date of Lunar New Year (Lunar month=1, day=1)

    Args:
        year: int - the Gregorian year for which to compute the Lunar New Year.
              Must be an int and within the range supported by the `lunardate`
              package.

    Returns:
        datetime.date object representing the Gregorian date of lunar new year.

    Raises:
        TypeError: if `year` is not an int.
        ImportError: if the `lunardate` package is not installed.
        ValueError: if the year is out of range or conversion fails.
    """
    if not isinstance(year, int):
        raise TypeError("year must be an int")

    try:
        # lunardate.LunarDate(year, month, day).toSolarDate() -> datetime.date
        solar = lunardate.LunarDate(year, 1, 1).toSolarDate()
        if not isinstance(solar, date):
            # Defensive check: ensure we return a date object
            raise ValueError("Conversion did not return a date")
        return solar
    except Exception as exc:
        # Normalize exceptions to ValueError with helpful message
        raise ValueError(f"Could not compute lunar new year for {year}: {exc}") from exc


if __name__ == "__main__":
    import sys

    parser = argparse.ArgumentParser(
        description="Get the Gregorian date of Lunar New Year for a given year or inclusive range of years."
    )
    parser.add_argument("year", nargs="?", type=int, help="The Gregorian year to compute the Lunar New Year for.")
    parser.add_argument("--begin", type=int, help="Start year (inclusive) for a range.")
    parser.add_argument("--end", type=int, help="End year (inclusive) for a range.")
    args = parser.parse_args()

    try:
        if args.begin is not None or args.end is not None:
            if args.begin < 1900:
                args.begin = 1900
                print("Warning: begin year adjusted to 1900 (minimum supported by lunardate)", file=sys.stderr)
            if args.end > 2099:
                args.end = 2099
                print("Warning: end year adjusted to 2099 (maximum supported by lunardate)", file=sys.stderr)
            earliest_date=None
            latest_date=None
            # Require both begin and end for a range
            if args.begin is None or args.end is None:
                parser.error("Both --begin and --end must be provided when specifying a range.")
            if args.begin > args.end:
                parser.error("--begin must be <= --end")
            print (f"Lunar New Year dates from {args.begin} to {args.end}:")
            for y in range(args.begin, args.end + 1):
                try:
                    lunar_new_year_date = get_lunar_new_year(y)
                    print(f"{lunar_new_year_date}")
                    if earliest_date is None or lunar_new_year_date < earliest_date.replace(year=y):
                        earliest_date = lunar_new_year_date
                    if latest_date is None or lunar_new_year_date > latest_date.replace(year=y):
                        latest_date = lunar_new_year_date
                except Exception as e:
                    print(f"Error for {y}: {e}", file=sys.stderr)
            if earliest_date is not None and latest_date is not None:
                print(f"\nEarliest lunar new year in range: {earliest_date}")
                print(f"Latest lunar new year in range:   {latest_date}")
        else:
            if args.year is None:
                parser.error("Provide a year or use --begin/--end to specify a range.")
            lunar_new_year_date = get_lunar_new_year(args.year)
            print(f"Lunar New Year for {args.year} falls on: {lunar_new_year_date}")
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)
