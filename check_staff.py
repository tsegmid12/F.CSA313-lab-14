#!/usr/bin/env python3
"""
Лаб 14, Ажил 5: өгөгдлийн чанарын дүрэмд суурилсан шалгалт.

Ажиллуулах:  python3 check_staff.py staff.csv units.csv
Спецификаци: DATA_DICTIONARY.md

Функц бүр [(мөрийн_дугаар, шалтгаан), ...] жагсаалт буцаана.
Шалтгаан нь богино дүрмийн код байна (жишээ: "U1" эсвэл "U1 яг ижил мөр").
Нэг мөр нэг хэмжүүрт хэд хэдэн шалтгаантай байж болно. ДҮГНЭЛТ хэсэгт мөрийг
нэг л удаа тоолно.

Зөвхөн Python стандарт сан хэрэглэхэд хангалттай (csv, re, datetime, collections).
"""
import csv
import re
import sys
from collections import Counter
from datetime import date

AS_OF = date(2026, 9, 1)
PLACEHOLDERS = {"-", "0", "байхгүй", "мэдээлэл байхгүй"}


def _is_placeholder(value):
    normalized = (value or "").strip().casefold()
    return normalized in PLACEHOLDERS or (
        "мэдээлэл" in normalized and "байх" in normalized
    )


def _is_missing(value):
    return not (value or "").strip() or _is_placeholder(value)


def load(path):
    """CSV-г [(мөрийн_дугаар, dict), ...] болгоно. Толгой = 1-р мөр."""
    with open(path, encoding="utf-8", newline="") as f:
        return [(n, r) for n, r in enumerate(csv.DictReader(f), start=2)]


# ------------------------------------------------------------------ Uniqueness
def check_uniqueness(rows):
    """U1: яг ижил мөр. U2: staff_id өөр овог/нэртэй хүнтэй давхардсан."""
    found = []
    seen = set()
    staff_names = {}
    for n, r in rows:
        key = tuple(sorted(r.items()))
        if key in seen:
            found.append((n, "U1 яг ижил мөр"))
        seen.add(key)

        staff_id = r.get("staff_id", "").strip()
        person_name = (r.get("lastname", "").strip(), r.get("firstname", "").strip())
        if staff_id:
            if staff_id in staff_names and staff_names[staff_id] != person_name:
                found.append((n, "U2 staff_id өөр овог/нэр"))
            else:
                staff_names[staff_id] = person_name
    return found


# ------------------------------------------------------------------ Completeness
def check_completeness(rows):
    required = (
        "staff_id", "lastname", "firstname", "unit_id", "unit_name",
        "job_title", "education", "email", "hire_date", "updated_at",
    )
    found = []
    for n, r in rows:
        for field, raw_value in r.items():
            value = (raw_value or "").strip()
            if field in required and _is_missing(value):
                found.append((n, f"C1 {field} утгагүй"))
            elif field not in required and value and _is_placeholder(value):
                found.append((n, f"C1 {field} утгагүй"))
    return found


# ------------------------------------------------------------------ Validity
def check_validity(rows):
    found = []
    email_re = re.compile(r"^[A-Za-z0-9.!#$%&'*+/=?^_`{|}~-]+@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)+$")
    room_re = re.compile(r"^\d{3}[а-яөүё]?$")
    date_re = re.compile(r"^\d{4}-\d{2}-\d{2}$")

    def present(value):
        return not _is_missing(value)

    for n, r in rows:
        staff_id = (r.get("staff_id") or "").strip()
        if present(staff_id) and not re.fullmatch(r"S\d{5}", staff_id):
            found.append((n, "V1 staff_id формат"))

        email = (r.get("email") or "").strip()
        if present(email) and not email_re.fullmatch(email):
            found.append((n, "V2 email формат"))

        ext_phone = (r.get("ext_phone") or "").strip()
        if present(ext_phone) and not re.fullmatch(r"\d{4}", ext_phone):
            found.append((n, "V3 ext_phone 4 оронтой текст биш"))

        room = (r.get("room") or "").strip()
        if present(room) and not room_re.fullmatch(room):
            found.append((n, "V4 өрөөний формат"))

        for field in ("hire_date", "updated_at"):
            value = (r.get(field) or "").strip()
            if not present(value):
                continue
            if not date_re.fullmatch(value):
                found.append((n, f"V5 {field} YYYY-MM-DD формат биш"))
                continue
            try:
                parsed = date.fromisoformat(value)
            except ValueError:
                found.append((n, f"V5 {field} хүчингүй огноо"))
                continue
            if field == "hire_date" and parsed > AS_OF:
                found.append((n, "V6 hire_date as-of-оос хойш"))
    return found


# ------------------------------------------------------------------ Consistency
def check_consistency(rows):
    job_titles = {
        "Профессор", "Дэд профессор", "Ахлах багш", "Багш", "Туслах багш",
        "Мэргэжилтэн", "Ахлах мэргэжилтэн", "Нягтлан бодогч",
        "Номын санч", "Инженер", "Менежер",
    }
    educations = {"Бакалавр", "Магистр", "Доктор"}
    cyrillic_name = re.compile(r"^[А-Яа-яЁёӨөҮү-]+$")
    found = []

    for n, r in rows:
        for field in ("lastname", "firstname"):
            value = r.get(field) or ""
            stripped = value.strip()
            if _is_missing(stripped):
                continue
            if value != stripped or re.search(r"\s{2,}", value):
                found.append((n, f"C2 {field} илүү зай"))
            if not cyrillic_name.fullmatch(stripped):
                found.append((n, f"C3 {field} латин/зөвшөөрөгдөөгүй үсэг"))

        job_title = (r.get("job_title") or "").strip()
        if not _is_missing(job_title) and job_title not in job_titles:
            found.append((n, "C4 job_title хяналттай жагсаалтаас гадуур"))

        education = (r.get("education") or "").strip()
        if not _is_missing(education) and education not in educations:
            found.append((n, "C5 education хяналттай жагсаалтаас гадуур"))
    return found


# ------------------------------------------------------------------ Accuracy
def check_accuracy(rows, units):
    found = []
    for n, r in rows:
        unit_id = (r.get("unit_id") or "").strip()
        unit_name = (r.get("unit_name") or "").strip()
        if not _is_missing(unit_id) and unit_id not in units:
            found.append((n, "A1 unit_id лавлахад байхгүй"))
        elif not _is_missing(unit_id) and not _is_missing(unit_name) and units.get(unit_id) != unit_name:
            found.append((n, "A2 unit_name лавлахтай таарахгүй"))
    return found


# ------------------------------------------------------------------ Timeliness
def check_timeliness(rows):
    stale_before = date(2024, 9, 1)
    found = []
    date_re = re.compile(r"^\d{4}-\d{2}-\d{2}$")
    for n, r in rows:
        value = (r.get("updated_at") or "").strip()
        if _is_missing(value) or not date_re.fullmatch(value):
            continue
        try:
            updated = date.fromisoformat(value)
        except ValueError:
            continue
        if updated < stale_before:
            found.append((n, "T1 updated_at 2024-09-01-с өмнө"))
    return found


# ------------------------------------------------------------------ De-identification
def k_anonymity(rows, qi=("unit_id", "job_title", "education")):
    """Хагас таниулагч (qi) хослол нь ГАНЦХАН мөрт таарч буй (k=1) мөрийн дугаарууд."""
    groups = Counter(tuple(r.get(field, "") for field in qi) for _, r in rows)
    return [n for n, r in rows if groups[tuple(r.get(field, "") for field in qi)] == 1]


# ======================================================== өөрчлөх шаардлагагүй
DIMENSIONS = [
    ("Uniqueness", check_uniqueness), ("Completeness", check_completeness),
    ("Validity", check_validity), ("Consistency", check_consistency),
    ("Accuracy", check_accuracy), ("Timeliness", check_timeliness),
]


def run(staff_path, units_path):
    rows = load(staff_path)
    units = {r["unit_id"]: r["unit_name"] for _, r in load(units_path)}
    total, summary = len(rows), {}
    for dim, fn in DIMENSIONS:
        found = fn(rows, units) if dim == "Accuracy" else fn(rows)
        print(f"\n== {dim} ==")
        for n, why in found:
            print(f"  Мөр {n}: {why}")
        summary[dim] = len({n for n, _ in found})
    print(f"\nДҮГНЭЛТ (нийт {total} мөр)")
    print(f"{'Хэмжүүр':<14}{'Зөрчилтэй мөр':>15}{'Оноо':>9}")
    for dim, _ in DIMENSIONS:
        b = summary[dim]
        print(f"{dim:<14}{b:>15}{100 * (total - b) / total:>8.1f}%")
    print(f"\nk-anonymity (unit_id, job_title, education): ганц таарах (k=1) мөр — {len(k_anonymity(rows))}")
    return summary


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("Хэрэглээ: python3 check_staff.py staff.csv units.csv")
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    run(sys.argv[1], sys.argv[2])
