# 17. خوانای ماشین — فرایند

> **شناسه:** DOC-ENG-PROCESS-17 · **جزء:** فرایند (Process) · **جنبه:** خوانای ماشین
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

این جنبه، خلاصهٔ ساختاریافتهٔ خوانا برای ماشین از جزء ارائه می‌کند. این خلاصه توسط ایجنت‌ها و ابزارهای ممیزی مصرف می‌شود و باید با سایر جنبه‌ها همسو باشد.

## مانیفست ساختاریافتهٔ فرایند

شناسهٔ یکتا: `engine.process`

```json
{
  "id": "engine.process",
  "name": "Process",
  "persian_name": "فرایند",
  "number": 9,
  "layer": 2,
  "phase": 80,
  "group": "io",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "non-vital",
  "depends_on": [
    "engine.stream"
  ],
  "swappable": false
}
```
