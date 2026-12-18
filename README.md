# Лаборатори №14: AI-д суурилсан чанарын баталгаа

## Суралцагчийн мэдээлэл

- Овог нэр: Э.Цэгмид
- Оюутны код: B232270107
- Python: 3.12.11
- pytest: 9.2.0
- Node.js: v22.21.0
- Playwright: 1.62.1

```text
Python 3.12.11
pytest 9.2.0
v22.21.0
Version 1.62.1
```

## Ажил 1: Шаардлага → тест кейс

Энэ ажлын 14 тест кейсийг [test-cases.md](test-cases.md)-д бүртгэв.

| Үйлдэл | Тоо | Шалтгаан |
|---|---:|---|
| Хэрэгтэй functional/negative/boundary/security кейс | 14 | R1-R5-ийн нэг эсвэл хэд хэдэн шаардлагыг шууд хамарна |
| Нэмэлт нь шаардлагад холбогдохгүй | 0 | Бүх кейс шаардлагатай холбоотой |

AI prompt болон сануулсан саналуудын нэгтгэлийг [prompts/ajil1.md](prompts/ajil1.md)-д хадгалав. SQL injection, тодорхойгүй role-д суурилсан, түгжээгүй хугацаанд тогтоогдохгүй кейсүүдийг шаардлагад холбогдсон hypothesis болгон шүүж хассан.

## Ажил 2: Код → нэгжийн тест

[tests_ai/test_validators.py](tests_ai/test_validators.py)-д спецификацийн дагуу email/password тестүүдийг нэмэв. Эхний унасан гаралт [results/pytest-ai-before.txt](results/pytest-ai-before.txt)-д 4 email хүлээлт унасан. Кодын оруулгагүйгээр [tests_ai_code_only/test_validators_code_only.py](tests_ai_code_only/test_validators_code_only.py)-д ижил 4 алдаа давтаж гарсан; харагдах үр дүн [results/pytest-ai-code-only.txt](results/pytest-ai-code-only.txt)-д хадгалагдсан.

Зөрүүгийн шийдвэр:

| Тест | Юуг шалгасан | Шийдвэр | Үндэслэл |
|---|---|---|---|
| `@example.edu` | Хоосон local хэсэг | Кодын алдаа | Спецификац: local хэсэг хоосон биш |
| `student@example` | Domain-д цэг байхгүй | Кодын алдаа | Спецификац: domain-д дор хаяж нэг цэг |
| `student@@example.edu` | Нэгээс олон `@` | Кодын алдаа | Спецификац: яг нэг `@` |
| `student@example.com,other@example.com` | Нэг нүдэнд олон email | Кодын алдаа | Хажуугийн агуулгыг нэг email хэлбэрээр олгох ёстой |

Зассан [validators.py](validators.py)-д exact one `@`, non-empty local хэсэг, домэйны цэгийн дүрмийг нэмж, бүх тест [results/pytest-ai-after.txt](results/pytest-ai-after.txt)-д 14/14 ногоон болгов.

## Ажил 3: Self-healing ба семантик локатор

[login.spec.ts](tests_pw/login.spec.ts)-д ID, AI self-healing болон semantic локаторын гурван төрлийн тест орсон.

| Баталгаа | Гаралт |
|---|---|
| [results/pw-v1.txt](results/pw-v1.txt) | demo-v1: 1 passed |
| [results/pw-v2-broken.txt](results/pw-v2-broken.txt) | demo-v2: TimeoutError, `#loginBtn` олдсонгүй |
| [results/pw-v2-healed.txt](results/pw-v2-healed.txt) | AI санал `button.btn.btn-primary, #loginBtn`: 1 passed |
| [results/pw-semantic-v1.txt](results/pw-semantic-v1.txt) | `getByRole` demo-v1: 1 passed |
| [results/pw-semantic-v2.txt](results/pw-semantic-v2.txt) | `getByRole` demo-v2: 1 passed |

AI-н class fallback эвдэрсэн DOM-д хурдан засвар өгч боловч CSS class нь UI redesign-д өөрчлөгдөж болно. Semantic role + accessible name нь v1/v2 хоёрын оршин тогтноход илүү хүчтэй тул урьдчилан сэргийлэхийн хувьд дээр.

## Ажил 4: Synthetic өгөгдөл ба чанарын скрипт

[users.csv](users.csv)-д 20 synthetic хэрэглэгч, PIIгүй, давхардалгүй, 1-119 насны мөрүүд үүсгэв. [users-bad.csv](users-bad.csv)-д давхардал, буруу email, age=200, хоосон name/country/role, age=-1 болон буруу email-ийг санаатай суулгав. Өөрийн бичсэн [check_data.py](check_data.py) эдгээрийг олж, мөрийн дугаартай хэд хэдэн асуудлыг [results/check-bad.txt](results/check-bad.txt)-д хэвлэв.

Эхний [users.csv](users.csv)-д цэвэр: [results/check-v1.txt](results/check-v1.txt) нь `Асуудал олдсонгүй` гэж гарлаа. Prompt-ын эхний ба сайжруулсан хувилбарыг [prompts/ajil4.md](prompts/ajil4.md)-д бүртгэв.

## Ажил 5: Өгөгдлийн чанар

[check_staff.py](check_staff.py)-д Уникаль байдал, бүрэн байдал, хүчинтэй байдал, тогтвортой байдал, үнэн зөв байдал, цаг үеийн чанарын дүрмүүдийг гүйцээв. [test_check_staff.py](test_check_staff.py)-д хэмжүүр бүрд зөрчил илрүүлэх болон false positive байхгүйг шалгах тестүүд орсон.

### Дүрмийн кодын хураангуй

| Код | Дүрэм | Хэмжүүр | Зөрчилтэй мөрийн тоо |
|---|---|---|---:|
| U1 | Бүх талбараараа бүхэлдээ яг давхардсан мөрийн доод хуулбар | Uniqueness | 6 |
| U2 | Нэг staff_id өөр овог/нэртэй хүнтэй холбоотой доод мөр | Uniqueness | 4 |
| C1 | `staff_id`, `lastname`, `firstname`, `unit_id`, `unit_name`, `job_title`, `education`, `email`, `hire_date`, `updated_at` утгагүй эсвэл орлуулагч утгатай | Completeness | 8 |
| C2 | Нэрийн эхэнд/төгсгөлд илүү зай эсвэл дотор илүү зайтай | Consistency | 6 |
| C3 | Нэр кирилл үсэгээс гадна латин үсэг/зөвшөөрөгдөөгүй тэмдэгт агуулсан эсвэл зайны дүрмийг зөрчсөн | Consistency | 6 |
| C4 | job_title хяналттай жагсаалтаас гадуур | Consistency | 3 |
| C5 | education хяналттай жагсаалтаас гадуур | Consistency | 3 |
| V1 | staff_id `S` + 5 орон форматтай биш | Validity | 0 |
| V2 | Нэг энгийн `локал@домэйн.tld` формат биш email | Validity | 8 |
| V3 | ext_phone тогтмол 4 орон биш эсвэл текстэд тоо бус тэмдэгт орсон | Validity | 0 |
| V4 | room 3 оронтой тоо, хажууд нэг кирилл жижиг үсэгтэй формат биш | Validity | 0 |
| V5 | Огноо `YYYY-MM-DD` формат/хүчингүй огноо биш | Validity | 4 |
| V6 | hire_date as-of огноо (`2026-09-01`) хоёроос хойш | Validity | 2 |
| A1 | unit_id лавлахад байхгүй | Accuracy | 0 |
| A2 | unit_name unit_id-ийн лавлах нэртэй яг таарахгүй | Accuracy | 5 |
| T1 | updated_at `2024-09-01`-ээс өмнө | Timeliness | 8 |

### ДҮГНЭЛТ

| Хэмжүүр | Зөрчилтэй мөр | Оноо |
|---|---:|---:|
| Uniqueness | 10 | 96.6% |
| Completeness | 8 | 97.3% |
| Validity | 14 | 95.3% |
| Consistency | 18 | 93.9% |
| Accuracy | 5 | 98.3% |
| Timeliness | 8 | 97.3% |

Бүрэн output нь [results/check_staff.txt](results/check_staff.txt)-д хадгалагдсан.

### Тест баталгаажуулалт

```text
29 passed
```

Дэлгэрэнгүй үр дүн: [results/pytest-final.txt](results/pytest-final.txt).

### k-anonymity

`(unit_id, job_title, education)` хослолын чанарын хувьд ГАНЦХАН мөрт таарсан **61 мөр** байна.

Нэр болон email-ийг хасах нь хангалтгүй; тухайн хослол нь мэргэжил, боловсрол, нэгжийн мэдээлэлээр хүнээцэх боломжтой. Дэлгэрэнгүй аюулгүй байдлын дүгнэлт: [DQ_REPORT.md](DQ_REPORT.md).

### AI-тай харьцуулалт

DATA_DICTIONARY.md болон staff.csv-ийн эхний 10 мөрийг AI-д өгсөн байхад үүссэн дүрмийг тэмдэглэх хариу баримт одоогийн репод бүрэн байхгүй. Уг харьцуулалтыг дуусгахын тулд AI-аас эхний 10 мөрөөс дүрмийн кодтай жагсаалт үүсгэн, толинд байгаа U2/C1/V2/A2/T1 дүрэмтэй мөрээр мөрөөр харьцуулж, олдохгүй дүрмийг тусад нь тэмдэглэх хэрэгтэй.

## Өгөгдлийн чанарын тайлан

[DQ_REPORT.md](DQ_REPORT.md)-д бүх хэмжээ, жишээ мөр, засах газар болон үндэслэл орсон.

## Дүгнэлт

Ажил 5-д тольгоос дүрэм гаргаж, код болон test fixture-д холбосон нь хамгийн тод нотолгоотой болсон.
AI шаардлага, доголдол болон local/edge кейсүүдийг олон хурдан бодож гаргахад хамгийн их тусалсан.
Ажил 2-д AI test generation нь хүлээж байсан дөрвөн email bug-г эмпирик зөв шалгах боловч password/кейс сонголтыг хүний давхар шалгалтаар батлав.
Ажил 3-д semantic локатор нь DOM redesign-д ID/self-healing-аас илүү тогтвортой байсан.
Ажил 4-д synthetic PIIгүй dataset, bad dataset, row-wise checker-г хүн бүртгэж, prompt-ын хоёр хувилбарт ялгааг шинжилсэн.
Ажил 1-д шаардлагад холбогдохгүй аюулгүй байдлын таамаглал, зорилтгүй UI behavior-ийг хүний шүүлтээр хассан.
k-anonymity тооцоо 61 ганц тааралтай мөрийг илрүүлж, нэр/email хасах нь хангалтгүй болохыг харуулсан.
`staff.csv`, `units.csv`, `DATA_DICTIONARY.md` нь өөрчлөгдөөгүй; тэдгээрийг source-of-truth гэж баримталсан.
"AI үүсгэнэ — та шалгана" зарчимд AI-ийн саналыг hypothesis гэж авч, тест, runtime болон дүрмийн мөрөөр нотлох ёстой.
