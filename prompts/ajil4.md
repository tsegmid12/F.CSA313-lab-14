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

Энэ нь дээрх prompt-д одоогийн audit-ийн assistant-аар шинээр үүсгэсэн output; өмнөх Copilot session-ийн raw transcript биш. Үүсгэсэн CSV-г `users-v2.csv`-д яг энэ байдлаар хадгалсан:

```csv
name,email,age,country,role
Synthetic User 01,synth01@example.test,21,Testland,Analyst
Synthetic User 02,synth02@example.test,22,Testland,Tester
Synthetic User 03,synth03@example.test,23,Testland,Engineer
Synthetic User 04,synth04@example.test,24,Testland,Designer
Synthetic User 05,synth05@example.test,25,Testland,Reviewer
Synthetic User 06,synth06@example.test,26,Testland,Analyst
Synthetic User 07,synth07@example.test,27,Testland,Tester
Synthetic User 08,synth08@example.test,28,Testland,Engineer
Synthetic User 09,synth09@example.test,29,Testland,Designer
Synthetic User 10,synth10@example.test,30,Testland,Reviewer
Synthetic User 11,synth11@example.test,31,Testland,Analyst
Synthetic User 12,synth12@example.test,32,Testland,Tester
Synthetic User 13,synth13@example.test,33,Testland,Engineer
Synthetic User 14,synth14@example.test,34,Testland,Designer
Synthetic User 15,synth15@example.test,35,Testland,Reviewer
Synthetic User 16,synth16@example.test,36,Testland,Analyst
Synthetic User 17,synth17@example.test,37,Testland,Tester
Synthetic User 18,synth18@example.test,38,Testland,Engineer
Synthetic User 19,synth19@example.test,39,Testland,Designer
Synthetic User 20,synth20@example.test,40,Testland,Reviewer
```

CSV artifact: [../users-v2.csv](../users-v2.csv).
Checker-ийн бодит үр дүн: [../results/check-v2.txt](../results/check-v2.txt).
