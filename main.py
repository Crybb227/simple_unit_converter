# simple_unit_converter.py

def convert_length(value, from_unit, to_unit):
    # base unit: meter
    conversions = {
        "m": 1.0,
        "cm": 0.01,
        "mm": 0.001,
        "km": 1000.0,
        "in": 0.0254,
        "ft": 0.3048,
        "yd": 0.9144,
        "mi": 1609.34
    }
    if from_unit not in conversions or to_unit not in conversions:
        print("Unsupported unit.")
        return None

    meters = value * conversions[from_unit]
    return meters / conversions[to_unit]

def convert_temperature(value, from_unit, to_unit):
    if from_unit == "C":
        if to_unit == "F":
            return (value * 9/5) + 32
        elif to_unit == "K":
            return value + 273.15
    elif from_unit == "F":
        if to_unit == "C":
            return (value - 32) * 5/9
        elif to_unit == "K":
            return (value - 32) * 5/9 + 273.15
    elif from_unit == "K":
        if to_unit == "C":
            return value - 273.15
        elif to_unit == "F":
            return (value - 273.15) * 9/5 + 32

    print("Unsupported conversion.")
    return None

def main():
    print("Simple Unit Converter")
    print("Supported units: m, cm, mm, km, in, ft, yd, mi, C, F, K")
    print("Type 'q' to quit.\n")

    while True:
        from_unit = input("From unit: ").strip()
        if from_unit.lower() == "q":
            break
        to_unit = input("To unit: ").strip()
        value_str = input("Value: ").strip()

        try:
            value = float(value_str)
        except ValueError:
            print("Please enter a number.\n")
            continue

        if from_unit in ["C", "F", "K"] and to_unit in ["C", "F", "K"]:
            result = convert_temperature(value, from_unit, to_unit)
        else:
            result = convert_length(value, from_unit, to_unit)

        if result is not None:
            print(f"{value} {from_unit} = {result:.4f} {to_unit}\n")

if __name__ == "__main__":
    main()
