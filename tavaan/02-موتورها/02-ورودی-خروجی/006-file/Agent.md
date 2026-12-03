# Agent.md — فایل (File)

> **شناسه:** DOC-ENG-FILE-AGENT · **جزء:** فایل (File) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> خلاصهٔ خوانا برای ایجنت از ساختار ممیزی. برای جزئیات به فایل‌های جنبه‌ای مراجعه کنید. ایجنت باید طبق محتوای ثبت‌شده پیاده‌سازی کند، نه طبق تصمیم شخصی.

## شناسایی

- **جزء:** فایل (File)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.file`
- **پیشوند DOC:** `DOC-ENG-FILE-`
- **قرارداد:** `EngineContract` (فضاینام `Engine\FileContract`)
- **گروه/لایه/فاز:** io / 1 / 50
- **پروفایل/بقا:** shared و full / vital

## شناسه‌های جنبه‌ای

`DOC-ENG-FILE-01`, `DOC-ENG-FILE-02`, `DOC-ENG-FILE-03`, `DOC-ENG-FILE-04`, `DOC-ENG-FILE-05`, `DOC-ENG-FILE-06`, `DOC-ENG-FILE-07`, `DOC-ENG-FILE-08`, `DOC-ENG-FILE-09`, `DOC-ENG-FILE-10`, `DOC-ENG-FILE-11`, `DOC-ENG-FILE-12`, `DOC-ENG-FILE-13`, `DOC-ENG-FILE-14`, `DOC-ENG-FILE-15`, `DOC-ENG-FILE-16`, `DOC-ENG-FILE-17`، و `DOC-ENG-FILE-AGENT`.

## وابستگی‌ها

موتور 4 — Config (پیکربندی)

## استثناهای اختصاصی

FileException (NotFound/Permission/Write/PathTraversal)؛ NetworkException (Http Client)؛ ProcessException (Native/Disabled).

## چک‌لیست پذیرش (خلاصه)

- [ ] قرارداد `EngineContract` پیاده‌سازی شده.
- [ ] چرخهٔ عمر register/boot/shutdown.
- [ ] مانیفست `engine.file` موجود.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.

## مانیفست

```json
{
  "id": "engine.file",
  "name": "File",
  "persian_name": "فایل",
  "number": 6,
  "layer": 1,
  "phase": 50,
  "group": "io",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.config"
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
