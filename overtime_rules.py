"""Zero-dependency reference implementation for US FLSA, California daily overtime, and weighted overtime pay."""
from decimal import Decimal, ROUND_HALF_UP


def money(val: Decimal) -> Decimal:
    return val.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


def calc_flsa_weekly(hourly_rate: float, total_hours: float) -> dict:
    rate = Decimal(str(hourly_rate))
    hrs = Decimal(str(total_hours))
    reg_hrs = min(hrs, Decimal("40"))
    ot_hrs = max(Decimal("0"), hrs - Decimal("40"))
    reg_pay = money(reg_hrs * rate)
    ot_pay = money(ot_hrs * rate * Decimal("1.5"))
    return {
        "regular_hours": float(reg_hrs),
        "overtime_hours": float(ot_hrs),
        "regular_pay": float(reg_pay),
        "overtime_pay": float(ot_pay),
        "gross_pay": float(reg_pay + ot_pay),
    }


def calc_california_day(hourly_rate: float, day_hours: float, is_seventh_consecutive_day: bool = False) -> dict:
    rate = Decimal(str(hourly_rate))
    hrs = Decimal(str(day_hours))
    if is_seventh_consecutive_day:
        reg_hrs = Decimal("0")
        ot_15 = min(hrs, Decimal("8"))
        ot_20 = max(Decimal("0"), hrs - Decimal("8"))
    else:
        reg_hrs = min(hrs, Decimal("8"))
        ot_15 = max(Decimal("0"), min(hrs, Decimal("12")) - Decimal("8"))
        ot_20 = max(Decimal("0"), hrs - Decimal("12"))
    reg_pay = money(reg_hrs * rate)
    ot15_pay = money(ot_15 * rate * Decimal("1.5"))
    ot20_pay = money(ot_20 * rate * Decimal("2.0"))
    return {
        "regular_hours": float(reg_hrs),
        "ot_1_5x_hours": float(ot_15),
        "ot_2_0x_hours": float(ot_20),
        "gross_pay": float(reg_pay + ot15_pay + ot20_pay),
    }


def calc_weighted_overtime(jobs: list) -> dict:
    """jobs: list of (hours, hourly_rate) tuples worked in one FLSA workweek."""
    total_hrs = sum(Decimal(str(h)) for h, _ in jobs)
    straight_pay = sum(Decimal(str(h)) * Decimal(str(r)) for h, r in jobs)
    if total_hrs <= 0:
        return {"blended_rate": 0.0, "overtime_hours": 0.0, "gross_pay": 0.0}
    blended = straight_pay / total_hrs
    ot_hrs = max(Decimal("0"), total_hrs - Decimal("40"))
    ot_premium = ot_hrs * blended * Decimal("0.5")
    return {
        "total_hours": float(total_hrs),
        "blended_rate": float(money(blended)),
        "overtime_hours": float(ot_hrs),
        "overtime_premium": float(money(ot_premium)),
        "gross_pay": float(money(straight_pay + ot_premium)),
    }
