# Temperature Converter

A simple terminal-based temperature converter between Celsius and Fahrenheit.

## What it does

- Shows a menu with three options: Celsius to Fahrenheit, Fahrenheit to Celsius, or Exit
- Validates the menu choice and keeps asking until a valid option (1, 2, or 3) is entered
- Converts Celsius to Fahrenheit using the formula `(C × 9/5) + 32`
- Converts Fahrenheit to Celsius using the formula `(F - 32) × 5/9`
- Displays the result rounded to 2 decimal places

## How to run it

```bash
python temperature_converter.py
```

Choose `1` to convert Celsius to Fahrenheit, `2` to convert Fahrenheit to Celsius, or `3` to exit. Enter the temperature when prompted.

## What I learned building this

- Applying real mathematical formulas (unit conversion) directly in code
- Using `float()` to handle decimal temperature values, not just whole numbers
- Formatting output with `:.2f` to round to 2 decimal places instead of showing long decimals
- Validating menu input with a `while` loop before running the main logic
- Structuring a program with multiple `if`/`elif` branches, each handling a different conversion direction