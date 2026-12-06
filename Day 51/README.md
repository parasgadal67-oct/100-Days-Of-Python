# Day 51: Pass/Fail Checker with pytest

## What it does
- `is_passing(mark)` in `grading.py` returns `True` for 50 or more and `False` for below 50.
- If the mark is not a number (text like "abc", or `None`), it returns `False` instead of crashing.
- `test_grading.py` has 5 pytest tests that check all of these cases.

## How to run
1. Activate the virtual environment: `venv\Scripts\activate`
2. Install the libraries: `pip install -r requirements.txt`
3. Run the tests: `pytest`

## Sample output
```
collected 5 items

test_grading.py .....                                    [100%]

======================== 5 passed in 0.17s ========================
```

## What I learned
- Test files and test functions must start with `test_`, or pytest won't find them.
- `assert` checks that something is true. If it isn't, the test fails.
- The best edge-case test is right next to the boundary: 49 is better than 48.
- `AssertionError` means the function ran but gave the wrong answer. `TypeError` means the function crashed.
- `None` and `False` are not equal, so `return None` failed a test that expected `False`.

## Planned upgrades
- Add tests for a mark of 49.5, a negative mark and a mark above 100.