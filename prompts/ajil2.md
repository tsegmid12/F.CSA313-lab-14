# Ажил 2 — Prompt ба provenance

- AI бүтээгдэхүүн: Copilot SDK in VS Code
- Энэ засварын session-ийн model: `gpt-6-luna`
- Огноо: 2026-12-18

## Specification-оос сэргээн бичсэн review prompt

Доорх wording нь анхны AI харилцан ярианы verbatim transcript биш; эх prompt-ийн raw transcript Not available.

```text
validators.py файлыг бүхэлд нь (docstring дахь бизнесийн спецификаци болон
кодын хэрэгжүүлэлт) уншаад pytest тест үүсгэ. Код спецификациас зөрөх үед
тестийн хүлээлтийг спецификацийн дагуу тогтоо. Email:
яг нэг @, local part хоосон биш, domain-д дор хаяж нэг цэг, test.com domain хориотой.
Password:
<8 тэмдэгт weak; >=8 тэмдэгт боловч тоо эсвэл үсгийн нэг нь байхгүй бол medium;
>=8 бөгөөд дор хаяж нэг тоо ба нэг үсэг байвал strong.
Positive, negative, boundary кейс оруул.
```

## Хариуны artifact ба хүний баталгаажуулалт

Өмнөх session-ийн raw model response transcript байхгүй. Executable test artifact [../tests_ai/test_validators.py](../tests_ai/test_validators.py)-г specification-тэй тулгаж ажиллуулсан; анхны output [../results/pytest-ai-before.txt](../results/pytest-ai-before.txt)-д 4 failure, 10 pass. Code-only suite мөн 4 failure үзүүлсэн: [../results/pytest-ai-code-only.txt](../results/pytest-ai-code-only.txt). Засварын дараах бодит output: [../results/pytest-ai-after.txt](../results/pytest-ai-after.txt).

Хүний шийдвэр: 4 унасан input нь 3 үндсэн spec зөрчлийг харуулсан (хоосон local, domain dot байхгүй, яг нэг биш `@`); олон email кейс нь `@`-ийн яг нэг байх дүрмээр баригдана. Password тестүүд эхний suite-д бүгд ногоон.

## Шинээр сэргээн гаргасан AI test proposal

Энэ бол өмнөх Copilot transcript биш. Өмнөх session-ийн түүхий хариу олдохгүй тул одоогийн audit-ийн assistant-аар тестийн санал шинээр гаргуулж, түүхэн гаралттай хутгахгүйгээр хадгалав. Загварын яг build энэ session-д харагдахгүй.

```python
import pytest

from validators import is_valid_email, password_strength


@pytest.mark.parametrize("email", [
    "student@example.edu",
    "student+lab@university.edu",
    "student_name@sub.example.edu",
])
def test_email_accepts_spec_valid_examples(email):
    assert is_valid_email(email) is True


@pytest.mark.parametrize("email", [
    "student", "@example.edu", "   @example.edu", "student@example",
    "student@.example.com", "student@example..com", "student@example.",
    "student@@example.edu", "student@example.com,other@example.com",
    "student@test.com",
])
def test_email_rejects_spec_invalid_examples(email):
    assert is_valid_email(email) is False


@pytest.mark.parametrize(("password", "expected"), [
    ("short", "weak"),
    ("abcdefgh", "medium"),
    ("12345678", "medium"),
    ("Passw0rd", "strong"),
    ("A1234567", "strong"),
])
def test_password_strength_matches_spec(password, expected):
    assert password_strength(password) == expected
```

Энэ proposal нь existing [test artifact](../tests_ai/test_validators.py)-ийн 18 parameter case-тэй таарна; бодит pass/fail гаралт нь дээр холбоослосон pytest result-д байна.
