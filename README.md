# US Overtime Pay Rules & Reference Formulas (2026)

[![NoLogin Verified](https://nologin.tools/badges/flat.svg)](https://nologin.tools/badge/timehalf-com "Verified by NoLoginTools.org")


A lightweight, zero-dependency Python reference library and JSON specification for calculating US non-exempt overtime pay under **FLSA**, **California daily/double-time statutes**, and **weighted average (blended rate) multi-rate payroll**.

Interactive browser calculators built on these rules are available at **[TimeHalf](https://timehalf.com/)**.

## What Is Included

| Module / File | Coverage | Interactive Web Tool |
| :--- | :--- | :--- |
| `overtime_rules.py` (`calc_flsa_weekly`) | Federal FLSA 40-hour 1.5x threshold with half-up decimal rounding | [Time and a Half Calculator](https://timehalf.com/time-and-a-half-calculator/) |
| `overtime_rules.py` (`calc_california_day`) | California >8h (1.5x), >12h (2.0x), and 7th consecutive workday rules | [California Overtime Calculator](https://timehalf.com/california-overtime-calculator/) |
| `overtime_rules.py` (`calc_weighted_overtime`) | FLSA 29 CFR 778.115 blended regular rate for dual-rate shifts | [Weighted Overtime Calculator](https://timehalf.com/weighted-overtime-calculator/) |
| `rules_2026.json` | Machine-readable 2026 thresholds & private-sector holiday overtime notes | [Holiday Time and a Half Rules](https://timehalf.com/holiday-time-and-a-half-rules/) |

For estimating qualified federal overtime deduction impact, see the [No Tax on Overtime Calculator](https://timehalf.com/no-tax-on-overtime-calculator/).

## Quick Usage

```python
from overtime_rules import calc_flsa_weekly, calc_california_day, calc_weighted_overtime

print(calc_flsa_weekly(hourly_rate=24.50, total_hours=46))
print(calc_california_day(hourly_rate=30.00, day_hours=13.5))
print(calc_weighted_overtime([(30, 20.0), (20, 30.0)]))
```

## Run Tests

```bash
python3 -m unittest test_overtime_rules.py
```

## Disclaimer

For payroll estimation and engineering reference only. Always verify local municipal ordinances, collective bargaining agreements, and official U.S. Department of Labor / state labor agency guidance.
