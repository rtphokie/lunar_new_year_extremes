# lunar

Find the earliest and latest gregorian dates for the lunar new year.

## Overview

`lunar.py` provides a small helper `get_lunar_new_year(year)` which returns the Gregorian `datetime.date` for the lunar new year (lunar month=1, day=1). The module also includes a small CLI to query a single year or an inclusive year range.

## Requirements

- Python 3.8+
- pip packages:
  - `lunardate` (runtime)
  - `pytest` (for running tests)

## Installation

1. Create a virtual environment and activate it:
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   ```