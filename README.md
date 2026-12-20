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

[test-cases.md](test-cases.md)-д R1–R5-тай холбоотой яг 14 давхардалгүй кейс, type, preconditions, steps, test data, expected result байна. Анхны 20 кейстэй AI-ийн түүхий хариу хуучин `64aff53` commit-оос сэргээгдэж [prompts/ajil1-original-2026-12-17.md](prompts/ajil1-original-2026-12-17.md)-д бүтнээр хадгалагдсан; одоогийн сонгосон кейс ба хассан/зассан тэмдэглэл [prompts/ajil1.md](prompts/ajil1.md)-д байна. Бүртгэлгүй хэрэглэгчийн яг response, email-ийн формат, R3 түгжээний үргэлжлэх хугацаа шаардлагад бүрэн тодорхойгүй тул тодруулах зүйл гэж ялгасан.

## 5. Ажил 2 — AI testing ба validation

[tests_ai/test_validators.py](tests_ai/test_validators.py)-ийн анхны 14 тестийн baseline **4 failed, 10 passed** байсан ([baseline](results/pytest-ai-before.txt)); code-only suite мөн адил дөрвөн failure үзүүлсэн ([code-only](results/pytest-ai-code-only.txt)). Засварын дараах suite **18 passed** ([after](results/pytest-ai-after.txt)). Анхны AI-ийн үүсгэсэн test-code artifact `db4aa1e` commit-оос [prompts/ajil2-original-ai-test-artifact.py](prompts/ajil2-original-ai-test-artifact.py)-д сэргээсэн; энэ нь artifact болохоос chat transcript биш. Шинээр үүсгэсэн prompt/response transcript [prompts/ajil2-regenerated-transcript.md](prompts/ajil2-regenerated-transcript.md)-д байна. Эдгээр тест гурван үндсэн зөрүүг илрүүлсэн: `@` яг нэг байх, local part хоосон биш байх, domain-д dot байх; олон email-ийн жишээ exact-one-`@` дүрмээр баригдсан.

| Failure input | Шалгасан зүйл | Шийдвэр / үндэслэл |
|---|---|---|
| `@example.edu` | Empty local part | Кодын алдаа; specification local part шаардана |
| `student@example` | Domain dot байхгүй | Кодын алдаа; domain-д dot шаардана |
| `student@@example.edu` | `@` хоёр | Кодын алдаа; яг нэг `@` шаардана |
| `student@example.com,other@example.com` | Нэг cell-д олон email | Кодын алдаа; хоёр дахь `@`-аар баригдана |

Өргөтгөсөн edge cases whitespace-only local болон хоосон domain label-ийг хамарсан. Анхны өргөн засвар `d0867b4`-д гурван шалгалтыг хамтад нь оруулсан түүх хэвээр. Алдааг нэг бүрчлэн тусгаарлаж дахин зассан, тус тусдаа commit-ууд: `71e2050` яг нэг `@`, `7892af5` хоосон/зөвхөн зайтай local хэсэг, `78f9b0c` цэгтэй, хоосон label-гүй domain. Commit бүрийн дараа validator suite 18/18 ногоон гарсан. Эдгээр нь одоогийн тусдаа засварын нотолгоо; анхны commit-уудын цагийн дарааллыг өөрчилсөн гэж үзүүлэхгүй.

## 6. Ажил 3 — Playwright locator testing

[tests_pw/login.spec.ts](tests_pw/login.spec.ts) нь ID, CSS self-healing, semantic role/name locator-ийг шалгана. Анхны locator test-code artifact-ийг `1029cc5` commit-оос [prompts/ajil3-original-ai-locator-artifact.ts](prompts/ajil3-original-ai-locator-artifact.ts)-д сэргээсэн; шинэ prompt/response transcript [prompts/ajil3-regenerated-transcript.md](prompts/ajil3-regenerated-transcript.md)-д байна. v2 дээр `#loginBtn` 10 секундийн `TimeoutError` өгсөн; CSS class locator v2-д ногоон болсон; `getByRole('button', { name: 'Нэвтрэх' })` v1 болон v2 дээр ногоон.

| Evidence | Бодит үр дүн |
|---|---|
| [pw-v1.txt](results/pw-v1.txt) | v1 ID locator: 1 passed |
| [pw-v2-broken.txt](results/pw-v2-broken.txt) | v2 ID locator: TimeoutError |
| [pw-v2-healed.txt](results/pw-v2-healed.txt) | v2 self-healing CSS locator: 1 passed |
| [pw-semantic-v1.txt](results/pw-semantic-v1.txt) | v1 semantic locator: 1 passed |
| [pw-semantic-v2.txt](results/pw-semantic-v2.txt) | v2 semantic locator: 1 passed |

CSS class нь redesign-д өөрчлөгдөх эрсдэлтэй; semantic role ба accessible name нь туршсан хоёр DOM хувилбарт тогтвортой ажилласан.

## 7. Ажил 4 — Synthetic data

[users.csv](users.csv) 20 synthetic мөртэй бөгөөд `example.test` ашигласан. Эхний CSV artifact-ийг `6862870` commit-оос [prompts/ajil4-original-ai-output.csv](prompts/ajil4-original-ai-output.csv)-д яг тэр чигээр сэргээсэн; шинэ prompt/response transcript [prompts/ajil4-regenerated-transcript.md](prompts/ajil4-regenerated-transcript.md)-д байна. [users-bad.csv](users-bad.csv) duplicate record/email, буруу email, age=200/-1, хоосон name/country/role агуулдаг. [check_data.py](check_data.py) эдгээрийг мөрийн дугаартай илрүүлдэг; [test_check_data.py](test_check_data.py)-д муу өгөгдлийг илрүүлэх, цэвэр өгөгдлийг зөвшөөрөх хоёр тест бий. Энэ audit-д хадгалсан prompt-оор дахин 20 мөр үүсгэж [users-v2.csv](users-v2.csv)-д хадгалан checker-ээр шалгав. Бодит гаралт: [v1](results/check-v1.txt), [bad fixture](results/check-bad.txt), [regenerated v2](results/check-v2.txt).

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

### 5б. AI-ийн дүрмийн санал ба өөрийн хэрэгжүүлэлтийн харьцуулалт

`DATA_DICTIONARY.md` болон `staff.csv`-ийн эхний 10 мөрөөр хийсэн шинэ харьцуулалтын тэмдэглэл [prompts/ajil5.md](prompts/ajil5.md)-д бий. Эхний 10 мөр цэвэр тул sample-аас алдаа илрүүлэх боломжгүй; дүрмийг толиос гаргах ёстой. Өмнөх Copilot-ийн түүхий гаралт байхгүй учраас доорх нь түүхэн Copilot transcript биш, одоогийн audit-д хийсэн дахин шинжилгээ юм.

| Хэмжүүр/дүрэм | AI дахин шинжилгээнд санал болгосон | Өөрийн кодын дүрэм | Зөрүү |
|---|---|---|---|
| Uniqueness U1/U2 | Ижил мөрийн хуулбар болон нэг ID өөр хүнд давхардахыг санал болгосон | Доод талын яг давхардлыг U1; ижил ID, өөр нэрийг U2 гэж тусад нь шалгана | Sample-д давхардалгүй тул аль аль нь sample-аас илрээгүй; dictionary-ийн хоёр тохиолдлыг код тусад нь барина |
| Completeness C1 | Заавал талбарын хоосон/placeholder утгыг санал болгосон | Required болон optional placeholder дүрмийг ялгаж, optional хоосон утгыг зөвшөөрнө | Хоосон ба placeholder-ийн тохиролцоог толиос авсан; эхний 10 мөрт зөрчил байгаагүй |
| Validity V1–V6 | ID, email, утас, өрөө, огнооны формат болон hire_date-ийн as-of шалгалтыг санал болгосон | `check_staff.py`-д эдгээрийг тус бүр шалгана | AI-ийн review-д `ext_phone`, `room`, hire_date-ийн ирээдүйн огнооны шалгалт орхигдсон; эдгээр нь тольд бий |
| Consistency C2–C5 | Кирилл нэр, зай, албан тушаал/боловсролын зөвшөөрөгдсөн утгыг санал болгосон | Нэрийн зай, тэмдэгт болон хоёр controlled list-ийг шалгана | Эхний 10 мөрөөс эдгээрт зөрчил гараагүй; кодын дүрэм толийг дагана |
| Accuracy A1/A2, Timeliness T1 | `unit_id → unit_name`, шинэчлэлтийн cutoff-ийг санал болгосон | Лавлахын ID ба яг нэрийг шалгаж, `updated_at < 2024-09-01`-ийг stale гэж тэмдэглэнэ | Санал кодтой таарсан; эхний 10 мөрт зөрчилгүй |
| Толинд байхгүй нэмэлт | Email-ийг давтагдашгүй байлгах, `hire_date ≤ updated_at` гэсэн санал гарсан | Ийм хоёр дүрэм кодод байхгүй | `DATA_DICTIONARY.md` эдгээр хязгаарлалтыг заагаагүй тул таамаглал гэж хассан; кодоор зөрчил тоолоогүй |

## 9. K-anonymity

`unit_id + job_title + education` нь 142 ялгаатай quasi-identifier бүлэг үүсгэж, 61 мөр ганц гишүүнтэй (`k=1`). Үр дүнгийн тооцоо [results/k-anonymity-final-2026-12-18.txt](results/k-anonymity-final-2026-12-18.txt)-д. Жишээ singleton: мөр 5 `(U08, Менежер, Магистр)`; давтагдсан жишээ `(U10, Ахлах мэргэжилтэн, Магистр)` — 5 гишүүн. Нэр/email арилгах нь дангаараа anonymity баталгаа биш. Энэ хэмжүүр бусад эх сурвалжтай холбох эрсдэлийг үнэлээгүй.
Анхны audit command-ийн PowerShell quoting/encoding алдааг нуухгүйгээр [diagnostic logs](results/k-anonymity-diagnostic-attempts-2026-12-18.txt), [second attempt](results/k-anonymity-diagnostic-attempt-2026-12-18.txt)-д үлдээж, эцсийн амжилттай дахин шалгалтыг дээрх final output-д тусгав.

Нийтлэх хуулбараас `staff_id`, нэр, email, утас, өрөө болон бусад шууд таних утгыг хасна. `unit_id`/`unit_name`-ийг том нэгжийн бүлэгт, албан тушаалыг багшлах/удирдах/захиргааны өргөн ангилалд нэгтгэн ерөнхийлнө. Боловсролыг яг зэрэглэлээр нь бус бакалавр ба түүнээс дээш гэх мэт цөөн бүлэгт нэгтгэнэ. `hire_date` болон `updated_at`-ийн яг өдрийг нийтлэхгүй; жил эсвэл таван жилийн интервал болгон ерөнхийлнө. Одоогийн `(unit_id, job_title, education)` хослол 61 singleton (`k=1`) үүсгэж байгаа тул эдгээр хувиргалтын дараа бүлэг бүрийн k-г дахин тооцож, зорилтот `k≥5` хүрэхгүй бүлгийг цааш нэгтгэх эсвэл нийтлэхээс хасна.

## 10. AI provenance

| Ажил | Бүтээгдэхүүн/model | Хадгалсан нотолгоо | Хязгаарлалт |
|---|---|---|---|
| 1 | Анхны файлд ChatGPT / GPT-6 гэж тэмдэглэсэн; одоогийн review `gpt-6-luna` гэж тэмдэглэгдсэн | Анхны raw output: `prompts/ajil1-original-2026-12-17.md`; одоогийн prompt/response: `prompts/ajil1.md` | Анхны гаралт хуучин commit-оос сэргээгдсэн; бусад ажлын гаралттай provenance-г андуурахгүй |
| 2 | Өмнөх generation model: Not available; одоогийн transcript-ийг энэ assistant шинээр үүсгэсэн | Commit-оос сэргээсэн AI test artifact, `prompts/ajil2-regenerated-transcript.md` | Өмнөх Copilot transcript байхгүй; шинэ transcript хуучны хуулбар биш |
| 3 | Өмнөх session `mai-code-2-flash`; одоогийн transcript-ийг энэ assistant шинээр үүсгэсэн | Commit-оос сэргээсэн locator test artifact, `prompts/ajil3-regenerated-transcript.md` | Өмнөх Copilot transcript байхгүй; шинэ transcript хуучны хуулбар биш |
| 4 | Өмнөх artifact: `mai-code-2-flash`; одоогийн transcript-ийг энэ assistant шинээр үүсгэсэн | Commit-оос сэргээсэн эхний CSV, `users-v2.csv`, `prompts/ajil4-regenerated-transcript.md` | Өмнөх Copilot transcript байхгүй; шинэ transcript хуучны хуулбар биш |
| 5 | Copilot SDK in VS Code / `gpt-6-luna` | Одоогийн sample review `prompts/ajil5.md` | Загварын build/version Not available |

### AI ба өөрийн хийсэн ажлын ялгаа

| Ажил | AI (Copilot)-ийн оролцоо | Өөрийн шалгасан, шийдсэн, зассан ажил |
|---|---|---|
| 1 | R1–R5-аас тестийн кейсийн draft санал болгосон; prompt ба одоогийн review `prompts/ajil1.md`-д | Шаардлагад ID-г тулгаж 14 кейс сонгосон; тодорхойгүй response/lock хугацааг таамаглал болгоогүй; хассан/зассан кейсийг тэмдэглэсэн. Анхны session-ийн raw output байхгүйг тусад нь заасан. |
| 2 | Өмнөх code artifact-аас гадна шинэ prompt/response transcript санал болгосон | Failure бүрийг спецификацитай тулгаж шийдвэрийн хүснэгт гаргаж, `validators.py`-г зассан; baseline ба after suite-ийг ажиллуулж үр дүнг хадгалсан. |
| 3 | CSS fallback болон semantic locator-ийн хувилбар санал болгосон; шинэ transcript-д prompt/хариуг хадгалсан | DOM хувилбаруудын тестийг ажиллуулж TimeoutError, self-healing, semantic locator-ийн үр дүнг харьцуулсан; runtime-г тусад нь нотолсон. |
| 4 | Synthetic CSV artifact болон шинэ prompt/response transcript гаргасан | `check_data.py`-г өөрөө бичиж, `users-bad.csv`-д алдаатай өгөгдөл суулган checker бүхнийг олж байгааг шалгасан; CSV болон prompt хувилбаруудыг ялгаж хадгалсан. |
| 5 | DQ дүрмийн санал болон эхний 10 мөрийн review-д тусалсан | Толины дүрмийг `check_staff.py`-д кодолж, хэмжүүр бүрийг тестээр шалгасан; 296 мөрийн үр дүн, k тооцоо, засах газрыг тайлагнасан. 5б-ийн одоогийн харьцуулалт нь өмнөх Copilot-ийн raw output биш гэдгийг ил тод тэмдэглэсэн. |

### Commit-ийн цаг ба хязгаарлалт

Git-ийн commit цагт `d0867b4` (`validators.py`-ийн анхны өргөн засвар) **15:11:09**-д орсон; Ажил 3, 4, 5-ын commit-ууд **15:11:38**, **15:11:51**, **15:12:08**-д буюу бүгд нэг минутын дотор орсон. Анхны commit гурван email шалгалтыг хамтад нь өөрчилсөн тул түүхэн нөхцөл хэвээр. Дараа нь яг эдгээр шалгалтыг тус тусад нь зассан шинэ commit-ууд **2026-12-20 12:27:40**, **12:28:02**, **12:28:18 (+08:00)**-д орсон: `71e2050`, `7892af5`, `78f9b0c`; commit бүрийн дараа 18 тест ногоон болсон. Ажил 1-ийн бүтэн AI raw output болон Ажил 2–4-ийн анхны AI artifact-ууд хуучин commit-уудаас сэргээгдсэн. Ажил 2–4-ийн түүхий chat transcript байхгүй тул сэргээсэн code/CSV artifact-ийг transcript гэж нэрлээгүй.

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
