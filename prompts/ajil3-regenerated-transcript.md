# Ажил 3 — Шинээр үүсгэсэн AI transcript

- Гаралтын төрөл: шинэ AI response; өмнөх Copilot session-ийн хуулбар биш
- AI: одоогийн Codex assistant
- Model: GPT-6 суурьтай; яг build харагдахгүй
- Огноо: 2026-12-20

## Prompt

```text
demo-v1.html болон demo-v2.html-ийг харьцуул. v2 дээр #loginBtn ID алга болсон.
Ажиллах CSS fallback болон role/name semantic locator санал болго. Locator
бүрийн давуу тал, эмзэг тал, хүлээгдэх v1/v2 үр дүнг бич. Өөрийн санал болгосон
кодыг товч харуул; бодит runtime үр дүнг таамаглан green гэж бүү мэдэгд.
```

## Шинэ AI response

v2 button нь `button.btn.btn-primary` бөгөөд accessible нэр нь `Нэвтрэх`. CSS fallback-ийг `page.locator('button.btn.btn-primary')` гэж бичиж болно; энэ нь `#loginBtn` байхгүй v2-д таарах боловч class rename эсвэл redesign үед эвдэрнэ. Хоёр DOM хувилбарт `page.getByRole('button', { name: 'Нэвтрэх' })` тохирно; role ба accessible name нь хэрэглэгчид харагдах утгатай тул CSS class-аас илүү тогтвортой. Гэхдээ label/name өөрчлөгдвөл semantic locator мөн шинэчлэгдэх хэрэгтэй. Runtime амжилтыг зөвхөн Playwright-ийг v1/v2 дээр ажиллуулсны дараа нотолно; хүлээгдэх туршилт: хуучин `#loginBtn` v2 дээр timeout, CSS fallback болон semantic locator v2 дээр товчийг олно. Бодит output-ууд: [pw-v2-broken.txt](../results/pw-v2-broken.txt), [pw-v2-healed.txt](../results/pw-v2-healed.txt), [pw-semantic-v1.txt](../results/pw-semantic-v1.txt), [pw-semantic-v2.txt](../results/pw-semantic-v2.txt).
