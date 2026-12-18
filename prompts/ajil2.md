# Ажил 2 — Prompt ба provenance

- AI бүтээгдэхүүн: Copilot SDK in VS Code
- Өмнөх session-ийн model/build болон raw transcript: Not available
- Энэ засварын session-ийн model: `gpt-6-luna` (build/version Not available)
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
