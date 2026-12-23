"""TBP-4 section 2: consumption from meter readings."""


def consumption(previous, current, digits):
    for value in (previous, current, digits):
        if isinstance(value, bool) or not isinstance(value, int):
            raise ValueError("readings and digits are integers")
    if not 4 <= digits <= 8:
        raise ValueError("a meter has 4 to 8 dial digits")
    span = 10 ** digits
    if not 0 <= previous < span or not 0 <= current < span:
        raise ValueError("reading does not fit the dial")
    if current >= previous:
        used = current - previous
    else:
        used = current + span - previous
    if used * 10 > span * 4:
        raise ValueError("implausible consumption")
    return used
