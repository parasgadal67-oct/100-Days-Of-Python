# Creating the passing marks function.
def is_passing(mark):
    if not isinstance(mark,(int, float)):
        return False
    return mark >= 50