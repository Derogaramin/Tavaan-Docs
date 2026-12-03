# Agent.md — دیباگ (Debug)

> **شناسه:** DOC-ENG-DEBUG-AGENT · **جزء:** دیباگ (Debug) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> خلاصهٔ خوانا برای ایجنت از ساختار ممیزی. برای جزئیات به فایل‌های جنبه‌ای مراجعه کنید. ایجنت باید طبق محتوای ثبت‌شده پیاده‌سازی کند، نه طبق تصمیم شخصی.

## شناسایی

- **جزء:** دیباگ (Debug)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.debug`
- **پیشوند DOC:** `DOC-ENG-DEBUG-`
- **قرارداد:** `EngineContract` (فضاینام `Engine\DebugContract`)
- **گروه/لایه/فاز:** debug / 2 / 1070
- **پروفایل/بقا:** dev / non-vital

## شناسه‌های جنبه‌ای

`DOC-ENG-DEBUG-01`, `DOC-ENG-DEBUG-02`, `DOC-ENG-DEBUG-03`, `DOC-ENG-DEBUG-04`, `DOC-ENG-DEBUG-05`, `DOC-ENG-DEBUG-06`, `DOC-ENG-DEBUG-07`, `DOC-ENG-DEBUG-08`, `DOC-ENG-DEBUG-09`, `DOC-ENG-DEBUG-10`, `DOC-ENG-DEBUG-11`, `DOC-ENG-DEBUG-12`, `DOC-ENG-DEBUG-13`, `DOC-ENG-DEBUG-14`, `DOC-ENG-DEBUG-15`, `DOC-ENG-DEBUG-16`, `DOC-ENG-DEBUG-17`، و `DOC-ENG-DEBUG-AGENT`.

## وابستگی‌ها

موتور 5 — Container (کانتینر)

## استثناهای اختصاصی

DebugException (Dump/Profile/Emit).

## چک‌لیست پذیرش (خلاصه)

- [ ] قرارداد `EngineContract` پیاده‌سازی شده.
- [ ] چرخهٔ عمر register/boot/shutdown.
- [ ] مانیفست `engine.debug` موجود.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.

## مانیفست

```json
{
  "id": "engine.debug",
  "name": "Debug",
  "persian_name": "دیباگ",
  "number": 92,
  "layer": 2,
  "phase": 1070,
  "group": "debug",
  "profile": [
    "dev"
  ],
  "survival": "non-vital",
  "depends_on": [
    "engine.container"
  ],
  "swappable": false
}
```

## رفتار انتظاری از ایجنت

۱. پوشه را به‌ترتیب از README تا ۱۷ بخواند.
۲. قرارداد رسمی `EngineContract` را با امضای دقیق پیاده‌سازی کند.
۳. رفتار را طبق جنبهٔ ۰۵ (نه تفسیر شخصی) پیاده کند.
۴. خطاها را طبق جنبهٔ ۱۱ پیاده کند.
۵. چک‌لیست جنبهٔ ۱۴ را پیش از ادغام تأیید کند.
۶. هیچ تصمیم خارج از مستند نگیرد؛ در صورت نقص، ابتدا مستند تکمیل شود.
