# Ажил 1 — Шаардлага → тест кейс prompt

- AI бүтээгдэхүүн: Copilot SDK in VS Code
- Загвар: `gpt-6-luna`
- Загварын build/version: Not available
- Огноо: 2026-12-18
- Өмнөх session-ийн түүхий prompt/transcript: Not available

## Одоогийн засварын session-д ашигласан prompt

```text
R1-R5 шаардлагуудыг ашиглан яг 14 давхардалгүй нэвтрэлтийн тестийн санал гарга.
Functional, Negative, Boundary, Security төрлүүдийг хамруул. Кейс бүрт
Test ID, Requirement ID, Test type, Preconditions, Test steps, Test data,
Expected result оруул. Шаардлага тодорхойлоогүй үр дүнг таамаглаж батлахгүй;
тодруулах шаардлагатайг ил тод тэмдэглэ. Холбоогүй кейс зохиохгүй.

R1. Хэрэглэгч бүртгэлтэй и-мэйлээ оруулна.
R2. Зөв нууц үг оруулбал Dashboard руу нэвтэрнэ.
R3. Буруу нууц үг 3 удаа оруулбал данс түр түгжигдэнэ.
R4. Нууц үг харах/нуух toggle байна.
R5. Хоосон и-мэйл оруулбал validation алдаа харуулна.
```

Одоогийн session-д үүссэн хариу доорх тусдаа хэсэгт байна.
Шүүсэн кейсүүд: [../test-cases.md](../test-cases.md).

## Одоогийн session-ийн AI хариу

Энэ бол одоогийн засварын session-д гарсан хариу; өмнөх session-ийн түүхий transcript биш.

| ID | Requirement | Type | Үндсэн алхам ба өгөгдөл | Хүлээгдэх үр дүн / тодруулах зүйл |
|---|---|---|---|---|
| AI-01 | R1 | Functional | Бүртгэлтэй email оруулах | Email-ийг form-д оруулах боломжтой |
| AI-02 | R1 | Negative | Бүртгэлгүй email оруулах | Яг response тодорхойгүй |
| AI-03 | R1 | Boundary | `@example.test` оруулах | Format behavior тодорхойгүй |
| AI-04 | R2 | Functional | Бүртгэлтэй email ба зөв нууц үгээр нэвтрэх | Dashboard нээгдэнэ |
| AI-05 | R2 | Negative | Буруу password оруулах | Dashboard нээгдэхгүй |
| AI-06 | R2 | Boundary | Зөв password-ийн нэг тэмдэгтийг өөрчлөх | Зөв credential биш тул нэвтрүүлэхгүй |
| AI-07 | R3 | Boundary | Эхний буруу password | Амжилтгүй; account түгжихгүй |
| AI-08 | R3 | Boundary | Хоёр дахь буруу password | Амжилтгүй; account түгжихгүй |
| AI-09 | R3 | Security | Гурав дахь буруу password | Түр түгжинэ |
| AI-10 | R3 | Security | Түгжээ идэвхтэйд дахин нэвтрэх | Түгжээний үед татгалзана; яг хугацааг тодруулах |
| AI-11 | R3 | Boundary | Түгжээний хугацаанд зөв password | Түр түгжээний policy-г дагаж татгалзах |
| AI-12 | R4 | Functional | Нууц үг оруулаад харах toggle дарах | Password харагдах горимд шилжинэ |
| AI-13 | R4 | Security | Toggle-ийг харах/нуух дарааллаар дарах | Password дахин нуугдана |
| AI-14 | R5 | Negative | Email хоосон, нэвтрэх дар | Validation алдаа гарна |

Бүртгэлгүй email-ийн яг response болон түгжээний хугацаа R1/R3-д тодорхойгүй тул шүүсэн кейсэд clarification гэж тэмдэглэв. SQL injection болон role-based Dashboard-ийг requirement-д байхгүй гэж хассан.
