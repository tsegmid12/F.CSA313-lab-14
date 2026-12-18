"""
Дүрэм бол КОД — тиймээс дүрмийг ч тестлэнэ (Лекц 8).
Хэмжүүр бүрд дор хаяж: нэг "зөрчил олох ёстой" тест, нэг "цэвэр мөрийг
зөрчил гэж тоолохгүй" тест бич (false positive-оос сэргийлнэ).

Ажиллуулах:  pytest -v
"""
from check_staff import (
    check_uniqueness,
    check_completeness,
    check_validity,
    check_consistency,
    check_accuracy,
    check_timeliness,
    k_anonymity,
)


def row(**kw):
    """Толины бүх дүрмийг хангасан ЦЭВЭР мөр. Шаардлагатай талбараа kw-ээр дар."""
    base = {
        "staff_id": "S10001", "lastname": "Бат", "firstname": "Болд",
        "unit_id": "U01", "unit_name": "Компьютерийн ухааны тэнхим",
        "job_title": "Багш", "education": "Магистр",
        "email": "bold.b@example.edu", "ext_phone": "1234", "room": "304",
        "hire_date": "2015-09-01", "updated_at": "2026-03-01",
    }
    base.update(kw)
    return base


def rows_of(*dicts):
    return [(n, d) for n, d in enumerate(dicts, start=2)]


def test_u1_exact_duplicate_is_found():
    rows = rows_of(row(), row())
    assert [n for n, _ in check_uniqueness(rows)] == [3]


def test_u1_clean_rows_have_no_duplicates():
    rows = rows_of(row(), row(staff_id="S10002", firstname="Сүх", email="sukh.b@example.edu"))
    assert check_uniqueness(rows) == []


def test_u2_finds_lower_duplicate_staff_id():
    rows = rows_of(row(), row(lastname="Сүх"))
    assert [n for n, _ in check_uniqueness(rows)] == [3]


def test_u2_clean_staff_ids_have_no_false_positive():
    rows = rows_of(row(), row(staff_id="S10002"))
    assert check_uniqueness(rows) == []


def test_completeness_finds_missing_and_placeholder():
    r = row(email="", room="")
    r["unit_name"] = "-"
    assert {n for n, _ in check_completeness(rows_of(r))} == {2}
    assert any("email" in why for _, why in check_completeness(rows_of(r)))
    assert any("unit_name" in why for _, why in check_completeness(rows_of(r)))


def test_completeness_clean_row_has_no_issue():
    assert check_completeness(rows_of(row())) == []


def test_completeness_optional_empty_is_allowed_but_placeholder_is_not():
    assert check_completeness(rows_of(row(ext_phone="", room=""))) == []
    found = check_completeness(rows_of(row(ext_phone="0", room="мэдээлэл байхгүй")))
    assert {(n, why) for n, why in found} == {
        (2, "C1 ext_phone утгагүй"),
        (2, "C1 room утгагүй"),
    }


def test_validity_finds_formats_and_future_hire():
    r = row(staff_id="10001", email="a@.com", ext_phone="123", room="32а",
            hire_date="2026-09-02", updated_at="2026/03/01")
    found = check_validity(rows_of(r))
    assert any("staff_id" in why for _, why in found)
    assert any("email" in why for _, why in found)
    assert any("ext_phone" in why for _, why in found)
    assert any("өрөөний" in why for _, why in found)
    assert any("hire_date" in why for _, why in found)
    assert any("updated_at" in why for _, why in found)


def test_validity_clean_row_has_no_issue():
    assert check_validity(rows_of(row())) == []


def test_consistency_finds_latin_name_and_controlled_values():
    r = row(firstname="Sүх", job_title="Лектор", education="MSc")
    found = check_consistency(rows_of(r))
    assert any("firstname" in why for _, why in found)
    assert any("job_title" in why for _, why in found)
    assert any("education" in why for _, why in found)


def test_consistency_clean_row_has_no_issue():
    assert check_consistency(rows_of(row())) == []


def test_accuracy_finds_unknown_unit_and_name_mismatch():
    units = {"U01": "Компьютерийн ухааны тэнхим"}
    r = row(unit_id="U99", unit_name="Тест")
    found = check_accuracy(rows_of(r), units)
    assert any("unit_id" in why for _, why in found)

    r = row(unit_name="Буруу нэр")
    found = check_accuracy(rows_of(r), units)
    assert any("unit_name" in why for _, why in found)


def test_accuracy_clean_units_have_no_issue():
    units = {"U01": "Компьютерийн ухааны тэнхим"}
    assert check_accuracy(rows_of(row()), units) == []


def test_timeliness_finds_stale_update():
    assert check_timeliness(rows_of(row(updated_at="2024-08-31"))) == [(2, "T1 updated_at 2024-09-01-с өмнө")]


def test_timeliness_boundary_is_not_stale():
    assert check_timeliness(rows_of(row(updated_at="2024-09-01"))) == []


def test_timeliness_ignores_missing_and_malformed_dates():
    assert check_timeliness(rows_of(
        row(updated_at="-"),
        row(staff_id="S10002", updated_at="2024/08/31"),
    )) == []


def test_k_anonymity_returns_singleton_rows():
    r1 = row()
    r2 = row(staff_id="S10002", unit_id="U02", job_title="Профессор",
             education="Доктор")
    r3 = row(staff_id="S10003", unit_id="U02", job_title="Профессор",
             education="Доктор")
    assert k_anonymity(rows_of(r1, r2, r3)) == [2]
