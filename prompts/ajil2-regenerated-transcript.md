# Ажил 2 — Шинээр үүсгэсэн AI transcript

- Гаралтын төрөл: шинэ AI response; өмнөх Copilot session-ийн хуулбар биш
- AI: одоогийн Codex assistant
- Model: GPT-6 суурьтай; яг build харагдахгүй
- Огноо: 2026-12-20

## Prompt

```text
validators.py дахь docstring-ийн бизнесийн шаардлагыг эхлээд уншаад,
кодын одоогийн үр дүнгээс үл хамааран шаардлагад нийцсэн pytest тест санал болго.
Email-д яг нэг @, хоосон/зөвхөн зайтай биш local part, дор хаяж нэг цэгтэй
domain, test.com-ийг хориглох дүрмийг шалга. Password-д <8 weak; >=8 бөгөөд
үсэг эсвэл тооны аль нэггүй бол medium; >=8, үсэг ба тоо хоёул байвал strong.
Эерэг, сөрөг, boundary жишээг параметртэй тестээр өг.
``` 

## Шинэ AI response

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

Хүний review: `student@example.com,other@example.com` нь тусдаа дүрэм биш, яг нэг `@` гэсэн нөхцөлийг давхар шалгана. Дараах хүний ажилласан suite 18 тест ногоон гарсан: [pytest-ai-after.txt](../results/pytest-ai-after.txt).
