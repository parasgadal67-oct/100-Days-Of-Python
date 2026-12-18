# Day 52 – CLI Unit Converter (argparse)

A command-line tool that converts distances and temperatures. You type the number and the mode, and it prints the result.

## What it does
- Converts km → miles, miles → km, °C → °F and °F → °C
- Reads the number and the mode from the command line with `argparse`
- Shows a clear error for a missing number, a missing mode, a wrong mode or a number that isn't a number

## How to run
```
cd "Day 52"
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python cli.py 10 --mode km_to_miles
```

Modes: `km_to_miles`, `miles_to_km`, `c_to_f`, `f_to_c`

## Sample output
```
> python cli.py 10 --mode km_to_miles
10.0 → 6.21

> python cli.py 212 --mode f_to_c
212.0 → 100.00

> python cli.py 10 --mode banana
cli.py: error: argument --mode: invalid choice: 'banana'

> python cli.py . --mode miles_to_km
cli.py: error: argument value: invalid float value: '.'
```

## Tests
The four conversion functions in `converter.py` have 7 pytest tests (freezing, boiling, -40, zero, decimals with `pytest.approx`).
```
pytest
```
Result: `7 passed`

## Files
- `converter.py` – the 4 conversion functions (maths only)
- `cli.py` – reads the command line and prints the result
- `test_converter.py` – pytest tests for `converter.py`

## What I learned
- `argparse` reads values typed after the program name
- A positional argument (`value`) is required; `type=float` turns the text into a number
- `choices=[...]` only allows those words, and argparse shows the error for me
- `required=True` makes `--mode` compulsory
- `elif` stops checking once one mode matches
- Keeping maths (`converter.py`) apart from input (`cli.py`) keeps the tests simple

### Bugs I fixed
- `result = km_to_miles` without `(args.value)` stored the function, not the answer → `TypeError: unsupported format string passed to function.__format__`
- `choices` without quotes held the functions, not the words, so the help text showed `<function ...>`
- A line that looked right had hidden characters; deleting it and typing it again fixed it
- Two tests with the same name: the second one replaced the first, so only 5 of 7 ran