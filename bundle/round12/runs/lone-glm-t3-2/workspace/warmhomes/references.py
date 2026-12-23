"""Application reference rules, section 14."""


def parse_reference(reference):
    """Return the (year, serial) pair encoded in a reference."""
    if not isinstance(reference, str) or len(reference) != 10:
        raise ValueError("reference must have the form WH-YY-NNNN")
    if reference[0:3] != "WH-" or reference[5] != "-":
        raise ValueError("reference must have the form WH-YY-NNNN")
    yy_text = reference[3:5]
    serial_text = reference[6:10]
    if not (all(c in "0123456789" for c in yy_text) and all(c in "0123456789" for c in serial_text)):
        raise ValueError("reference year and serial must be digits")
    yy = int(yy_text)
    serial = int(serial_text)
    if not 26 <= yy <= 35:
        raise ValueError("reference year is outside the supported range")
    if not 1 <= serial <= 9999:
        raise ValueError("reference serial must be from 0001 to 9999")
    return 2000 + yy, serial
