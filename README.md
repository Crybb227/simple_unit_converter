# Simple Unit Converter

A straightforward command-line unit converter written in Python that supports length and temperature conversions.

## Features

- **Length Conversions**: Convert between metric and imperial units
- **Temperature Conversions**: Convert between Celsius, Fahrenheit, and Kelvin
- **Interactive CLI**: User-friendly command-line interface
- **Error Handling**: Validates input and handles unsupported conversions gracefully

## Supported Units

### Length Units

- `m` - Meters
- `cm` - Centimeters  
- `mm` - Millimeters
- `km` - Kilometers
- `in` - Inches
- `ft` - Feet
- `yd` - Yards
- `mi` - Miles

### Temperature Units

- `C` - Celsius
- `F` - Fahrenheit
- `K` - Kelvin

## Usage

1. Run the program:

   ```bash
   python main.py
   ```

2. Follow the interactive prompts:
   - Enter the unit you're converting **from**
   - Enter the unit you're converting **to**
   - Enter the **value** to convert
   - Type `q` to quit the program

### Example Session

```text
Simple Unit Converter
Supported units: m, cm, mm, km, in, ft, yd, mi, C, F, K
Type 'q' to quit.

From unit: m
To unit: ft
Value: 10
10.0 m = 32.8084 ft

From unit: C
To unit: F
Value: 25
25.0 C = 77.0000 F

From unit: q
```

## How It Works

The converter uses two main functions:

- **`convert_length()`**: Converts length units by first converting to meters (base unit) then to the target unit
- **`convert_temperature()`**: Handles temperature conversions with specific formulas for each conversion pair

All length conversions are based on meters as the base unit, ensuring accuracy across all supported units.

## Requirements

- Python 3.x
- No external dependencies required

## Installation

1. Clone this repository:

   ```bash
   git clone https://github.com/Crybb227/simple_unit_converter.git
   ```

2. Navigate to the project directory:

   ```bash
   cd simple_unit_converter
   ```

3. Run the converter:

   ```bash
   python main.py
   ```

## License

This project is licensed under the terms specified in the LICENSE file.
