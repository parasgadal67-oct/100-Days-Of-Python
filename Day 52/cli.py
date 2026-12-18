
# Import argparse, and four functions from converter
import argparse
from converter import km_to_miles, miles_to_km, c_to_f, f_to_c
# Make parser
parser = argparse.ArgumentParser(description="Unit converter")
# Add positional argument called value(number to convert), type=float
parser.add_argument("value", type=float)
# Add optional argument --mode, choices: km_to_miles, miles_to_km, c_to_f, f_to_c
parser.add_argument("--mode", choices=["km_to_miles", "miles_to_km", "c_to_f", "f_to_c"], required=True)
# Define args
args = parser.parse_args()
# Pick function that match args.mode
if args.mode == "km_to_miles":
    result = km_to_miles(args.value)
elif args.mode == "miles_to_km":
    result = miles_to_km(args.value)
elif args.mode == "c_to_f":
    result = c_to_f(args.value)
elif args.mode == "f_to_c":
    result = f_to_c(args.value)
# Print result
print(f"{args.value} → {result:.2f}")