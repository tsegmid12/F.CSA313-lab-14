# Ажил 4 — Synthetic data prompt ба provenance

- AI бүтээгдэхүүн: Copilot SDK in VS Code
- Өмнөх session-ийн model: runtime notice-оос `mai-code-2-flash`; build/version Not available
- Огноо: 2026-12-18
- Яг raw prompt/response transcript: Not available
- `users.csv` нь synthetic dataset output artifact; raw transcript гэж үзэхгүй.

## Хадгалагдсан prompt-ын хувилбар 1 (эх сурвалжийн transcript биш)

```text
20 мөр, бүрэн synthetic хэрэглэгчийн name,email,age,country,role CSV үүсгэ.
Бодит PII агуулаагүй бөгөөд зохиомол байх ёстой. Email давхцахгүй, format
буруу байхгүй, нас 0-120 дотор, талбар хоосон биш байна.
```

## Нэмэлт хувилбар 2

```text
Эхний өгөгдөл алдаатай үед 20 мөрийг дахин үүсгэ. Хоосон утга, давхардсан
мөр/email, буруу email, age <=0 эсвэл >=120-ийг checker-ээр илрүүлэхүйц
жишээг заавал оруул; цэвэр хувилбарыг users.csv-д хадгал.
```

Хувилбар 2-г ажиллуулсан нотолгоо байхгүй. Эхний `users.csv` бүх шалгалтыг давсан тул дахин үүсгэлт шаардагдаагүй.
Бодит гаралт: [../users.csv](../users.csv); bad fixture: [../users-bad.csv](../users-bad.csv).
Одоогийн checker-ийн гаралт: [../results/check-v1.txt](../results/check-v1.txt), [../results/check-bad.txt](../results/check-bad.txt).
