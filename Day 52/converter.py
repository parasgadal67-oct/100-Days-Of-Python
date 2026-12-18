# Plan: Four functions (km_to_miles, c_to_f, f_to_c), then tests, then argparse
def km_to_miles(km):
    return km * 0.621371 # as 1 km = 0.621371 miles
def miles_to_km(miles):
    return miles * 1.609344 # as 1 miles = 1.609344
def c_to_f(c):
    return c * 1.8 + 32
def f_to_c(f):
    return (f - 32) / 1.8       
