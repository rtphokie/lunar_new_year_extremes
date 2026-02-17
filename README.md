# lunar_new_year_extremes

Find the earliest and latest Gregorian dates for the lunar new year.

Note: limited to Gregorian years 1900-2099, the range supported by the `lunardate` package.

Created in support of the [WRAL-TV story on the 2026 Lunar New Year](https://www.wral.com/news/local/lunar-new-year-feb-2026/
)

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
   
```
% lunar_new_year_extremes.py  --begin 1900 --end 2099  
Lunar New Year dates from 1900 to 2099:
1900-01-31
...
1919-02-01
1920-02-20
1921-02-08
...
1965-02-02
1966-01-21
1967-02-09
...
2010-02-14
2011-02-03
2012-01-23
2013-02-10
2014-01-31
2015-02-19
2016-02-08
2017-01-28
2018-02-16
2019-02-05
2020-01-25
2021-02-12
2022-02-01
2023-01-22
2024-02-10
2025-01-29
2026-02-17
2027-02-06
2028-01-26
2029-02-13
2030-02-03
...
Earliest lunar new year in range: 1966-01-21
Latest lunar new year in range:   1920-02-20

```