import requests

# ---- Unit conversion (pure math, no API needed) ----

UNIT_CONVERSIONS = {
    # length (base: meters)
    ("km", "mi"): 0.621371,
    ("mi", "km"): 1.60934,
    ("m", "ft"): 3.28084,
    ("ft", "m"): 0.3048,
    ("cm", "in"): 0.393701,
    ("in", "cm"): 2.54,
    # weight (base: kg)
    ("kg", "lb"): 2.20462,
    ("lb", "kg"): 0.453592,
    ("g", "oz"): 0.035274,
    ("oz", "g"): 28.3495,
    # temperature handled separately below
}

def convert_unit(value: float, from_unit: str, to_unit: str) -> dict:
    """Converts a value between common length, weight, or temperature units.

    Supported units: km, mi, m, ft, cm, in, kg, lb, g, oz, c, f.

    Args:
        value: The numeric value to convert.
        from_unit: The unit to convert from (e.g. "km", "lb", "c").
        to_unit: The unit to convert to (e.g. "mi", "kg", "f").

    Returns:
        A dict with 'result', or an 'error' key if the conversion isn't supported.
    """
    from_unit = from_unit.lower().strip()
    to_unit = to_unit.lower().strip()

    if from_unit == to_unit:
        return {"result": value}

    if from_unit == "c" and to_unit == "f":
        return {"result": (value * 9 / 5) + 32}
    if from_unit == "f" and to_unit == "c":
        return {"result": (value - 32) * 5 / 9}

    factor = UNIT_CONVERSIONS.get((from_unit, to_unit))
    if factor is None:
        return {"error": f"Conversion from {from_unit} to {to_unit} is not supported."}

    return {"result": round(value * factor, 4)}


# ---- Currency conversion (free API, no key needed) ----

def convert_currency(amount: float, from_currency: str, to_currency: str) -> dict:
    """Converts an amount between currencies using live exchange rates.

    Args:
        amount: The amount of money to convert.
        from_currency: 3-letter currency code to convert from, e.g. "USD".
        to_currency: 3-letter currency code to convert to, e.g. "INR".

    Returns:
        A dict with 'result' and 'rate', or an 'error' key if the request failed.
    """
    try:
        resp = requests.get(
            "https://api.frankfurter.app/latest",
            params={"amount": amount, "from": from_currency.upper(), "to": to_currency.upper()},
            timeout=10,
        )
        data = resp.json()
        rate_data = data.get("rates", {})
        if to_currency.upper() not in rate_data:
            return {"error": f"Could not find rate for {to_currency.upper()}."}

        return {
            "result": rate_data[to_currency.upper()],
            "rate_date": data.get("date"),
        }
    except Exception as e:
        return {"error": str(e)}