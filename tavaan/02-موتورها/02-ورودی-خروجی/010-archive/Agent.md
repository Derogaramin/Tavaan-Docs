# Agent.md — آرشیو (Archive)

> **شناسه:** DOC-ENG-ARCHIVE-AGENT · **جزء:** آرشیو (Archive) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> خلاصهٔ خوانا برای ایجنت از ساختار ممیزی. برای جزئیات به فایل‌های جنبه‌ای مراجعه کنید. ایجنت باید طبق محتوای ثبت‌شده پیاده‌سازی کند، نه طبق تصمیم شخصی.

## شناسایی

- **جزء:** آرشیو (Archive)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.archive`
- **پیشوند DOC:** `DOC-ENG-ARCHIVE-`
- **قرارداد:** `EngineContract` (فضاینام `Engine\ArchiveContract`)
- **گروه/لایه/فاز:** io / 2 / 90
- **پروفایل/بقا:** shared و full / non-vital

## شناسه‌های جنبه‌ای

`DOC-ENG-ARCHIVE-01`, `DOC-ENG-ARCHIVE-02`, `DOC-ENG-ARCHIVE-03`, `DOC-ENG-ARCHIVE-04`, `DOC-ENG-ARCHIVE-05`, `DOC-ENG-ARCHIVE-06`, `DOC-ENG-ARCHIVE-07`, `DOC-ENG-ARCHIVE-08`, `DOC-ENG-ARCHIVE-09`, `DOC-ENG-ARCHIVE-10`, `DOC-ENG-ARCHIVE-11`, `DOC-ENG-ARCHIVE-12`, `DOC-ENG-ARCHIVE-13`, `DOC-ENG-ARCHIVE-14`, `DOC-ENG-ARCHIVE-15`, `DOC-ENG-ARCHIVE-16`, `DOC-ENG-ARCHIVE-17`، و `DOC-ENG-ARCHIVE-AGENT`.

## وابستگی‌ها

موتور 6 — File (فایل)

## استثناهای اختصاصی

FileException (NotFound/Permission/Write/PathTraversal)؛ NetworkException (Http Client)؛ ProcessException (Native/Disabled).

## چک‌لیست پذیرش (خلاصه)

- [ ] قرارداد `EngineContract` پیاده‌سازی شده.
- [ ] چرخهٔ عمر register/boot/shutdown.
- [ ] مانیفست `engine.archive` موجود.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.

## مانیفست

```json
{
  "id": "engine.archive",
  "name": "Archive",
  "persian_name": "آرشیو",
  "number": 10,
  "layer": 2,
  "phase": 90,
  "group": "io",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "non-vital",
  "depends_on": [
    "engine.file"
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
