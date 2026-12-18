# Lab 14 — AI-assisted Software Quality Assurance

## 1. Зорилго

R1–R5 шаардлагын тест дизайн, Python unit tests, Playwright locator tests, synthetic data validation, ISO/IEC 25012-аас сонгосон зургаан data-quality хэмжүүрийг хэрэгжүүлж шалгав. `staff.csv`, `units.csv`, `DATA_DICTIONARY.md` эх файлууд өөрчлөгдөөгүй.

## 2. Суралцагч ба хэрэгслийн хувилбар

- Овог нэр: Э.Цэгмид
- Оюутны код: B232270107
- Python: 3.12.11; pytest: 9.2.0
- Node.js: v22.21.0; npm: 10.9.4
- Playwright: 1.62.1

```text
python3 --version          Python 3.12.11
pytest --version           pytest 9.2.0
node -v                    v22.21.0
npx playwright --version   Version 1.62.1
```

`pytest` нь энэ гаралтад төслийн virtual environment-ийн executable-ээр ажилласан.

## 3. Repository бүтэц

| Зам | Агуулга |
|---|---|
| `validators.py`, `tests_ai/` | Ажил 2 specification болон unit tests |
| `tests_ai_code_only/` | Code-only харьцуулалтын tests |
| `tests_pw/`, `demo-v*.html` | ID, self-healing, semantic locator tests, fixtures |
| `users.csv`, `users-bad.csv`, `users-v2.csv`, `check_data.py`, `test_check_data.py` | Synthetic data checker ба tests |
| `staff.csv`, `units.csv`, `DATA_DICTIONARY.md` | Өөрчлөлтгүй Ажил 5 эх өгөгдөл/spec |
| `check_staff.py`, `test_check_staff.py`, `DQ_REPORT.md` | DQ дүрэм, tests, тайлан |
| `prompts/`, `results/` | Provenance тэмдэглэл, бодитоор ажиллуулсан output |
| `requirements.txt`, `pyproject.toml` | Python dependency ба pytest тохиргоо |
| `package.json`, `package-lock.json`, `playwright.config.ts` | Node dependency ба Playwright тохиргоо |

`.gitignore` нь `venv/`, `.venv/`, `node_modules/`, cache, Playwright output, `.docx`, `starter.zip`-ийг хасна. `package-lock.json` ignore хийгдээгүй.

## 4. Ажил 1 — Test case generation

[test-cases.md](test-cases.md)-д R1–R5-тай холбоотой яг 14 давхардалгүй кейс, type, preconditions, steps, test data, expected result байна. AI-ийн энэ засварын session-д гарсан prompt/хариу [prompts/ajil1.md](prompts/ajil1.md)-д; өмнөх session-ийн түүхий transcript `Not available`. Бүртгэлгүй хэрэглэгчийн яг response, email-ийн формат, R3 түгжээний үргэлжлэх хугацаа шаардлагад бүрэн тодорхойгүй тул тодруулах зүйл гэж ялгасан.

## 5. Ажил 2 — AI testing ба validation

[tests_ai/test_validators.py](tests_ai/test_validators.py)-ийн анхны 14 тестийн baseline **4 failed, 10 passed** байсан ([baseline](results/pytest-ai-before.txt)); code-only suite мөн адил дөрвөн failure үзүүлсэн ([code-only](results/pytest-ai-code-only.txt)). Засварын дараах suite **18 passed** ([after](results/pytest-ai-after.txt)). Эдгээр нь гурван үндсэн зөрүүг илрүүлсэн: `@` яг нэг байх, local part хоосон биш байх, domain-д dot байх; олон email-ийн жишээ exact-one-`@` дүрмээр баригдсан.

| Failure input | Шалгасан зүйл | Шийдвэр / үндэслэл |
|---|---|---|
| `@example.edu` | Empty local part | Кодын алдаа; specification local part шаардана |
| `student@example` | Domain dot байхгүй | Кодын алдаа; domain-д dot шаардана |
| `student@@example.edu` | `@` хоёр | Кодын алдаа; яг нэг `@` шаардана |
| `student@example.com,other@example.com` | Нэг cell-д олон email | Кодын алдаа; хоёр дахь `@`-аар баригдана |

Өргөтгөсөн edge cases whitespace-only local болон хоосон domain label-ийг хамарсан. `d0867b4` commit яг нэг `@`, non-empty local, domain dot гэсэн гурван суурь шалгалтыг аль хэдийн нэг дор оруулсан. Дараах `6a86034` нь `@` шалгалтын хэрэгжүүлэлтийг refactor хийсэн, `8f7460b` whitespace-only local-ийг хориглосон, `8b55874` хоосон domain label-ийг хориглосон. Гурван тусдаа commit байгаа ч эхний гурван шаардлагын засварыг дараалсан тусгаар commit-оор хийсэн гэдгийг Git history нотлохгүй. Public history-г rewrite хийхгүй; энэ заавал шаардлага хангаагүй гэж тэмдэглэнэ.

## 6. Ажил 3 — Playwright locator testing

[tests_pw/login.spec.ts](tests_pw/login.spec.ts) нь ID, CSS self-healing, semantic role/name locator-ийг шалгана. v2 дээр `#loginBtn` 10 секундийн `TimeoutError` өгсөн; CSS class locator v2-д ногоон болсон; `getByRole('button', { name: 'Нэвтрэх' })` v1 болон v2 дээр ногоон.

| Evidence | Бодит үр дүн |
|---|---|
| [pw-v1.txt](results/pw-v1.txt) | v1 ID locator: 1 passed |
| [pw-v2-broken.txt](results/pw-v2-broken.txt) | v2 ID locator: TimeoutError |
| [pw-v2-healed.txt](results/pw-v2-healed.txt) | v2 self-healing CSS locator: 1 passed |
| [pw-semantic-v1.txt](results/pw-semantic-v1.txt) | v1 semantic locator: 1 passed |
| [pw-semantic-v2.txt](results/pw-semantic-v2.txt) | v2 semantic locator: 1 passed |

CSS class нь redesign-д өөрчлөгдөх эрсдэлтэй; semantic role ба accessible name нь туршсан хоёр DOM хувилбарт тогтвортой ажилласан.

## 7. Ажил 4 — Synthetic data

[users.csv](users.csv) 20 synthetic мөртэй бөгөөд `example.test` ашигласан. [users-bad.csv](users-bad.csv) duplicate record/email, буруу email, age=200/-1, хоосон name/country/role агуулдаг. [check_data.py](check_data.py) эдгээрийг мөрийн дугаартай илрүүлдэг; [test_check_data.py](test_check_data.py)-д муу өгөгдлийг илрүүлэх, цэвэр өгөгдлийг зөвшөөрөх хоёр тест бий. Өмнөх session-ийн generation transcript `Not available`; энэ audit-д хадгалсан prompt-оор дахин 20 мөр үүсгэж [users-v2.csv](users-v2.csv)-д хадгалан checker-ээр шалгав. Бодит гаралт: [v1](results/check-v1.txt), [bad fixture](results/check-bad.txt), [regenerated v2](results/check-v2.txt).

## 8. Ажил 5 — Data Quality metrics

Нийт `N=296` мөр. Оноо: `100 × (N − тухайн хэмжүүрт зөрчилтэй unique мөр) / N`. Threshold: 0 зөрчилтэй мөр; энэ бол тайлангийн зорилтот босго бөгөөд DATA_DICTIONARY-д албан ёсны score threshold заагаагүй. Бүх хэмжүүр зөрчилтэй мөртэй тул эх өгөгдөлд засвар шаардлагатай.

| Metric | Тодорхойлолт, талбар | Зөрчилтэй мөр | Оноо | Үнэлгээ |
|---|---|---:|---:|---|
| Uniqueness | Бүх баганын яг давхардал, staff_id/lastname/firstname зөрчил | 10 | 96.6% | Засвар шаардлагатай |
| Completeness | Шаардлагатай хоосон/placeholder, optional placeholder | 17 | 94.3% | Засвар шаардлагатай |
| Validity | ID, email, phone, room, date format; hire_date as-of | 14 | 95.3% | Засвар шаардлагатай |
| Consistency | Нэрийн кирилл үсэг/зай, job_title, education | 18 | 93.9% | Засвар шаардлагатай |
| Accuracy | `unit_id → unit_name` лавлахын яг тааралт | 5 | 98.3% | Засвар шаардлагатай |
| Timeliness | `updated_at < 2024-09-01` | 8 | 97.3% | Засвар шаардлагатай |

### Rule ID ба эх кодын мөр

| Rule ID | Тайлбар | Source file | Line | Metric | Давхар тооллын хяналт |
|---|---|---|---:|---|---|
| U1 | Бүх талбар ижил бол доод мөр | `check_staff.py` | 51 | Uniqueness | U2 тусдаа шалгалт |
| U2 | staff_id ижил, овог/нэр өөр бол доод мөр | `check_staff.py` | 58 | Uniqueness | Яг ижил мөрийн U1-ээс тусдаа |
| C1 | Required empties/placeholders; optional placeholders | `check_staff.py` | 75, 77 | Completeness | Placeholder формат шалгалтад skip |
| V1–V4 | Staff ID, email, phone, room формат | `check_staff.py` | 94, 98, 102, 106 | Validity | Missing үед формат шалгахгүй |
| V5 | Огнооны формат ба бодит огноо | `check_staff.py` | 113, 118 | Validity | Буруу огноог T1-д давхар тоолохгүй |
| V6 | Hire date as-of-оос хойш | `check_staff.py` | 121 | Validity | Зөвхөн hire_date-д хамаарна |
| C2/C3 | Нэрийн зай / латин эсвэл хориотой тэмдэг | `check_staff.py` | 143, 145 | Consistency | Зай ба тэмдэгтийн шалтгаан тусдаа |
| C4/C5 | Job title/education controlled list | `check_staff.py` | 149, 153 | Consistency | Missing утгыг алгасна |
| A1/A2 | Unit ID лавлахад байх, нэр яг тохирох | `check_staff.py` | 164, 166 | Accuracy | Placeholder утгууд Accuracy-д давхардахгүй |
| T1 | `updated_at` strict cutoff-оос өмнө | `check_staff.py` | 184 | Timeliness | Missing/malformed date-г алгасна |

Бүрэн мөрийн жагсаалт [results/check_staff.txt](results/check_staff.txt), засах газар ба үндэслэл [DQ_REPORT.md](DQ_REPORT.md)-д. Эхний 10 мөрөнд U2/C1/V2/A2/T1 болон бусад хэмжүүрээс зөрчил 0; AI-ийн одоогийн review ба хэрэгжүүлэлтийн харьцуулалт [prompts/ajil5.md](prompts/ajil5.md)-д байна.

## 9. K-anonymity

`unit_id + job_title + education` нь 142 ялгаатай quasi-identifier бүлэг үүсгэж, 61 мөр ганц гишүүнтэй (`k=1`). Үр дүнгийн тооцоо [results/k-anonymity-final-2026-12-18.txt](results/k-anonymity-final-2026-12-18.txt)-д. Жишээ singleton: мөр 5 `(U08, Менежер, Магистр)`; давтагдсан жишээ `(U10, Ахлах мэргэжилтэн, Магистр)` — 5 гишүүн. Нэр/email арилгах нь дангаараа anonymity баталгаа биш. Энэ хэмжүүр бусад эх сурвалжтай холбох эрсдэлийг үнэлээгүй.
Анхны audit command-ийн PowerShell quoting/encoding алдааг нуухгүйгээр [diagnostic logs](results/k-anonymity-diagnostic-attempts-2026-12-18.txt), [second attempt](results/k-anonymity-diagnostic-attempt-2026-12-18.txt)-д үлдээж, эцсийн амжилттай дахин шалгалтыг дээрх final output-д тусгав.

## 10. AI provenance

| Ажил | Бүтээгдэхүүн/model | Хадгалсан нотолгоо | Хязгаарлалт |
|---|---|---|---|
| 1 | Copilot SDK in VS Code / `gpt-6-luna` | Одоогийн review prompt/response `prompts/ajil1.md` | Өмнөх raw transcript Not available |
| 2 | Өмнөх generation model: Not available; энэ audit: Copilot SDK in VS Code / `gpt-6-luna` | Test artifact, review `prompts/ajil2.md` | Өмнөх raw transcript Not available |
| 3 | Copilot SDK in VS Code / өмнөх session `mai-code-2-flash` | Locator review `prompts/ajil3.md` | Өмнөх raw transcript Not available |
| 4 | Өмнөх artifact: `mai-code-2-flash`; энэ audit-ийн regeneration: `gpt-6-luna` | `users.csv`, `users-bad.csv`, шинэ `users-v2.csv`, `prompts/ajil4.md` | Өмнөх raw transcript Not available; шинэ prompt/output одоогийн audit-д үүссэн |
| 5 | Copilot SDK in VS Code / `gpt-6-luna` | Одоогийн sample review `prompts/ajil5.md` | Загварын build/version Not available |

Model build/version байхгүй үед таамаглаж бөглөөгүй. Checker, тестийн шийдвэр, тайланг хүн хянаж, ажиллуулсан.

Өмнөх session-ийн raw transcript-ууд байхгүй тул одоогийн audit-д үүссэн `users-v2.csv` болон review-г түүхэн AI output гэж үзэхгүй. Teams Assignment-д root repository link оруулж **Turn in** хийсэн эсэхийг энэ repository-оос нотлох боломжгүй; оюутан Teams дээр тусад нь баталгаажуулах шаардлагатай.

## 11. Шинэ орчинд ажиллуулах

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pytest -v
npm ci
npx playwright install chromium
npx playwright test
.\.venv\Scripts\python.exe check_staff.py staff.csv units.csv
.\.venv\Scripts\python.exe check_data.py users-bad.csv
.\.venv\Scripts\python.exe check_data.py users.csv
.\.venv\Scripts\python.exe check_data.py users-v2.csv
```

## 12. Бодит үр дүн

- pytest: **37 passed** ([audit output](results/pytest-audit-2026-12-18.txt)); AI validator suite: **18 passed** ([output](results/pytest-ai-after.txt)).
- Playwright default suite (v1): **3 passed** ([audit output](results/pw-audit-2026-12-18.txt)); v2 broken locator: `TimeoutError` ([expected failure](results/pw-v2-broken.txt)).
- `npm ci`: амжилттай; audit-аар 0 vulnerability. Цэвэр clone-ийн Python/npm/Playwright баталгаа: [clean-clone-2026-12-18.txt](results/clean-clone-2026-12-18.txt).
- `users-bad.csv`: duplicate row/email, invalid email, out-of-range ages, missing fields ([output](results/check-bad.txt)).
- `users.csv`: `Асуудал олдсонгүй` ([output](results/check-v1.txt)); шинэ `users-v2.csv` мөн цэвэр ([output](results/check-v2.txt)).
- Staff: 296 мөр; Completeness 17 зөрчилтэй мөр ([audit output](results/check_staff-audit-2026-12-18.txt)); k=1 singleton 61 ([group calculation](results/k-anonymity-final-2026-12-18.txt)).
- State-specific command/environment/output-ууд `results/` дотор хадгалагдсан; Playwright-ийн state output-ууд §6-д холбоостой.

## 13. Дүгнэлт

AI хамгийн их тус болсон хэсэг нь email-ийн specification/code зөрүүг тестээр ил гаргах, locator хувилбарууд санал болгох байв.
Хамгийн бага тус болсон хэсэг нь өмнөх ажлуудын түүхий AI transcript байхгүйгээс provenance-ийг батлах боломжгүй байсан явдал юм.
Validator-ын baseline дөрвөн failure нь хоосон local part, domain dot байхгүй, хоёр `@` гэсэн гурван үндсэн зөрүүг илрүүлэв.
Олон email-ийн failure нь тусдаа дүрэм биш, яг нэг `@` шаардлагын давхар нотолгоо байв.
CSS class locator туршилтаар ажилласан ч class өөрчлөгдвөл эвдрэх эрсдэлтэй тул semantic locator илүү найдвартай сонголт боллоо.
Энэ CSS-ийн сул тал нь AI-ийн бодит алдаа байсан эсэхийг түүхий transcript байхгүй тул баталж чадахгүй.
Bad synthetic fixture checker-ийн алдааны илрүүлэлтийг харуулж, одоогийн audit-д сайжруулсан prompt-оор шинэ clean dataset үүсгэн шалгав.
DQ босго нь тайлангийн operational target бөгөөд албан ёсны dictionary threshold биш; singleton бүлгүүд quasi-identifier-ийн эрсдэлийг харууллаа.
Ажлын байранд AI-г тест/кодын draft гаргуулахад ашиглаж, инженер шаардлагад тулгаж, бодитоор ажиллуулж, эрсдэл ба нотолгоог шалгасны дараа л merge/release зөвшөөрөх нь тохиромжтой.
