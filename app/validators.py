import re
from datetime import date

STUDENT_ID_RE = re.compile(r"^\d{8}$")  # студент билеті: 8 сан


def iin_control_digit(first11):
    """ЖСН-нің 12-бақылау санын есептейді. Мүмкін болмаса None."""
    w1 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11]
    s = sum(a * b for a, b in zip(first11, w1)) % 11
    if s == 10:
        w2 = [3, 4, 5, 6, 7, 8, 9, 10, 11, 1, 2]
        s = sum(a * b for a, b in zip(first11, w2)) % 11
        if s == 10:
            return None
    return s


def is_valid_iin(iin):
    if not isinstance(iin, str) or len(iin) != 12 or not iin.isdigit():
        return False
    digits = [int(c) for c in iin]
    century_code = digits[6]
    if century_code not in (1, 2, 3, 4, 5, 6):
        return False
    base = {1: 1800, 2: 1800, 3: 1900, 4: 1900, 5: 2000, 6: 2000}[century_code]
    try:
        date(base + int(iin[0:2]), int(iin[2:4]), int(iin[4:6]))
    except ValueError:
        return False
    return iin_control_digit(digits[:11]) == digits[11]


def is_valid_student_id(sid):
    return isinstance(sid, str) and bool(STUDENT_ID_RE.match(sid))
