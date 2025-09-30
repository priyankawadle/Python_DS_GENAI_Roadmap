"""
Temperature Converter Script

Convert temperatures between Celsius, Fahrenheit, and Kelvin.
Usage:
    python temperature_converter.py --value 100 --from C --to F
"""
import argparse
import sys

def c_to_f(c: float) -> float:
    return (c * 9 / 5) + 32


def f_to_c(f: float) -> float:
    return (f - 32) * 5 / 9


def c_to_k(c: float) -> float:
    return c + 273.15


def k_to_c(k: float) -> float:
    return k - 273.15


def f_to_k(f: float) -> float:
    return c_to_k(f_to_c(f))


def k_to_f(k: float) -> float:
    return c_to_f(k_to_c(k))

def convert(value: float, from_unit: str, to_unit: str) -> float:
    """Convert temperature between units."""
    if from_unit == to_unit:
        return value

    if from_unit == "C" and to_unit == "F":
        return c_to_f(value)
    if from_unit == "F" and to_unit == "C":
        return f_to_c(value)
    if from_unit == "C" and to_unit == "K":
        return c_to_k(value)
    if from_unit == "K" and to_unit == "C":
        return k_to_c(value)
    if from_unit == "F" and to_unit == "K":
        return f_to_k(value)
    if from_unit == "K" and to_unit == "F":
        return k_to_f(value)

    raise ValueError(f"Unsupported conversion: {from_unit} -> {to_unit}")

def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Convert temperatures between C, F, K.")
    parser.add_argument("--value", type=float, required=True, help="Temperature value")
    parser.add_argument(
        "--from",
        dest="from_unit",
        choices=["C", "F", "K"],
        required=True,
        help="Source unit (C, F, K)",
    )
    parser.add_argument(
        "--to",
        dest="to_unit",
        choices=["C", "F", "K"],
        required=True,
        help="Target unit (C, F, K)",
    )
    return parser.parse_args()

def main() -> None:
    args = parse_args()
    try:
        result = convert(args.value, args.from_unit, args.to_unit)
        print(f"{args.value:.2f}{args.from_unit} = {result:.2f}{args.to_unit}")
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main()