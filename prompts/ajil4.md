# Ажил 4 — Synthetic data prompt ба provenance

- AI бүтээгдэхүүн: Copilot SDK in VS Code
- Өмнөх session-ийн model: runtime notice-оос `mai-code-2-flash`
- Огноо: 2026-12-18
- `users.csv` нь synthetic dataset output artifact; raw transcript гэж үзэхгүй.

## Хадгалагдсан prompt-ын хувилбар 1 (эх сурвалжийн transcript биш)

```text
20 мөр, бүрэн synthetic хэрэглэгчийн name,email,age,country,role CSV үүсгэ.
Бодит PII агуулаагүй бөгөөд зохиомол байх ёстой. Email давхцахгүй, format
буруу байхгүй, нас 0-120 дотор, талбар хоосон биш байна.
```

## Өмнөх session-д хадгалсан candidate prompt (ажиллуулаагүй)

```text
Эхний өгөгдөл алдаатай үед 20 мөрийг дахин үүсгэ. Хоосон утга, давхардсан
мөр/email, буруу email, age <=0 эсвэл >=120-ийг checker-ээр илрүүлэхүйц
жишээг заавал оруул; цэвэр хувилбарыг users.csv-д хадгал.
```

Энэ candidate prompt-г өмнөх session-д ажиллуулсан нотолгоо байхгүй. Эхний `users.csv` цэвэр байсан тул тухайн үед regeneration хийгдээгүй.
Бодит гаралт: [../users.csv](../users.csv); bad fixture: [../users-bad.csv](../users-bad.csv).
Одоогийн checker-ийн гаралт: [../results/check-v1.txt](../results/check-v1.txt), [../results/check-bad.txt](../results/check-bad.txt).

## Одоогийн audit-д ажиллуулсан сайжруулсан prompt ба шинэ гаралт

- AI бүтээгдэхүүн: Copilot SDK in VS Code
- Загвар: `gpt-6-luna` (баталгаажсан identity; build/version Not available)
- Огноо: 2026-12-18
- Энэ бол одоогийн audit-д шинээр үүсгэсэн гаралт; өмнөх session-ийн transcript гэж үзэхгүй.

### Яг ашигласан prompt

```text
Create exactly 20 fully synthetic CSV rows with the header
name,email,age,country,role. Use clearly fictional names and the reserved
example.test email domain. Every field must be non-empty. Emails and full
records must be unique. Each email must have a valid local part and dotted
domain. Age must be an integer from 1 through 119. Output CSV only; do not
include real personal information or invalid rows.
```

### Бодит AI output

CSV output artifact: [../users-v2.csv](../users-v2.csv). Энэ файл нь дээрх prompt-д одоогийн audit-д үүсгэсэн 20 мөрийн гаралт; өмнөх raw transcript биш.
Checker-ийн бодит үр дүн: [../results/check-v2.txt](../results/check-v2.txt).
