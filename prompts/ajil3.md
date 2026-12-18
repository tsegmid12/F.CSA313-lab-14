# Ажил 3 — Locator prompt ба provenance

- AI бүтээгдэхүүн: Copilot SDK in VS Code
- Өмнөх session-ийн түүхий prompt/response transcript: Not available
- Өмнөх model: runtime notice-оос `mai-code-2-flash`; build/version Not available
- Огноо: 2026-12-18

## Одоогийн review-д ашигласан prompt

```text
demo-v2.html-ийн DOM-ыг шалга. #loginBtn ID байхгүй үед ажиллах CSS locator
болон accessibility role/name-д суурилсан semantic locator санал болго.
Санал бүрийн тогтвортой байдлын үндэслэл, итгэлцлийн хязгаарыг тайлбарла.
```

## Review-ийн хариу

v2 дээрх button нь `button.btn.btn-primary` бөгөөд accessible нэр нь `Нэвтрэх`.
Self-healing туршилтад CSS selector ашиглаж болох ч class өөрчлөгдөх эрсдэлтэй.
Тогтвортой шалгалтад
`page.getByRole('button', { name: 'Нэвтрэх' })` илүү семантик.

Шалгалт: `results/pw-v2-healed.txt`,
`results/pw-semantic-v1.txt`, `results/pw-semantic-v2.txt`.
