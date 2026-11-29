from app.main import app
from app.validators import (iin_control_digit, is_valid_iin,
                            is_valid_student_id)


def make_iin(prefix="9001013"):
    """prefix = 7 сан (ЖЖААКК + ғасыр коды); дұрыс ЖСН құрастырады."""
    for serial in range(10000):
        first11 = [int(c) for c in prefix + f"{serial:04d}"]
        ctrl = iin_control_digit(first11)
        if ctrl is not None:
            return "".join(map(str, first11)) + str(ctrl)


def test_valid_iin():
    assert is_valid_iin(make_iin())


def test_iin_wrong_checksum():
    iin = make_iin()
    bad = iin[:-1] + str((int(iin[-1]) + 1) % 10)
    assert not is_valid_iin(bad)


def test_iin_wrong_length_and_letters():
    assert not is_valid_iin("12345")
    assert not is_valid_iin("90010130000a")


def test_iin_impossible_date():
    assert not is_valid_iin("901345300000")  # 45-ші ай


def test_student_id():
    assert is_valid_student_id("20241234")
    assert not is_valid_student_id("2024")
    assert not is_valid_student_id("abcd1234")


def test_api_rejects_bad_iin():
    client = app.test_client()
    r = client.post("/requests", json={
        "iin": "000000000000", "student_id": "20241234",
        "cert_type": "transcript"})
    assert r.status_code == 400


def test_api_rejects_bad_student_id():
    client = app.test_client()
    r = client.post("/requests", json={
        "iin": make_iin(), "student_id": "12",
        "cert_type": "transcript"})
    assert r.status_code == 400
