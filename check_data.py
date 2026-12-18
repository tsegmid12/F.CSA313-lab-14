import csv
import re
import sys


EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


def check_data(path):
    issues = []
    seen_emails = set()
    seen_records = set()

    with open(path, encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))

    if not rows:
        issues.append("Файлд өгөгдлийн мөр алга")

    for line_no, row in enumerate(rows, start=2):
        record = tuple((field, row.get(field, "")) for field in (
            "name", "email", "age", "country", "role"
        ))
        if record in seen_records:
            issues.append(f"Мөр {line_no}: бүрэн мөр давхардсан")
        else:
            seen_records.add(record)

        for field in ("name", "email", "age", "country", "role"):
            if not (row.get(field) or "").strip():
                issues.append(f"Мөр {line_no}: {field} хоосон")

        email = (row.get("email") or "").strip()
        if email:
            if not EMAIL_RE.fullmatch(email):
                issues.append(f"Мөр {line_no}: email={email} — формат буруу")
            elif email in seen_emails:
                issues.append(f"Мөр {line_no}: email={email} давхардсан")
            else:
                seen_emails.add(email)

        age_text = (row.get("age") or "").strip()
        try:
            age = int(age_text)
        except (TypeError, ValueError):
            issues.append(f"Мөр {line_no}: age={age_text} — тоо биш")
        else:
            if not 0 < age < 120:
                issues.append(f"Мөр {line_no}: age={age} — мужаас гадуур")

    return issues


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Хэрэглээ: python3 check_data.py users.csv")

    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    issues = check_data(sys.argv[1])
    if issues:
        for issue in issues:
            print(issue)
    else:
        print("Асуудал олдсонгүй")
