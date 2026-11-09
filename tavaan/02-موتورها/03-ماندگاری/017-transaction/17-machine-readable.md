# 17. خوانای ماشین — تراکنش

> **شناسه:** DOC-ENG-TRANSACTION-17 · **جزء:** تراکنش (Transaction) · **جنبه:** خوانای ماشین
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

این جنبه، خلاصهٔ ساختاریافتهٔ خوانا برای ماشین از جزء ارائه می‌کند. این خلاصه توسط ایجنت‌ها و ابزارهای ممیزی مصرف می‌شود و باید با سایر جنبه‌ها همسو باشد.

## مانیفست ساختاریافتهٔ تراکنش

شناسهٔ یکتا: `engine.transaction`

```json
{
  "id": "engine.transaction",
  "name": "Transaction",
  "persian_name": "تراکنش",
  "number": 17,
  "layer": 2,
  "phase": 230,
  "group": "persistence",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.database"
  ],
  "swappable": false
}
```
