# Agent.md — هماهنگ‌کنندهٔ مانیفست (Manifest Coordinator)

> **شناسه:** DOC-ENG-MANIFEST-COORDINATOR-AGENT · **جزء:** هماهنگ‌کنندهٔ مانیفست (Manifest Coordinator) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> خلاصهٔ خوانا برای ایجنت از ساختار ممیزی. برای جزئیات به فایل‌های جنبه‌ای مراجعه کنید. ایجنت باید طبق محتوای ثبت‌شده پیاده‌سازی کند، نه طبق تصمیم شخصی.

## شناسایی

- **جزء:** هماهنگ‌کنندهٔ مانیفست (Manifest Coordinator)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.manifest-coordinator`
- **پیشوند DOC:** `DOC-ENG-MANIFEST-COORDINATOR-`
- **قرارداد:** `EngineContract` (فضاینام `Engine\ManifestCoordinatorContract`)
- **گروه/لایه/فاز:** orchestration / 3 / 940
- **پروفایل/بقا:** shared و full / vital

## شناسه‌های جنبه‌ای

`DOC-ENG-MANIFEST-COORDINATOR-01`, `DOC-ENG-MANIFEST-COORDINATOR-02`, `DOC-ENG-MANIFEST-COORDINATOR-03`, `DOC-ENG-MANIFEST-COORDINATOR-04`, `DOC-ENG-MANIFEST-COORDINATOR-05`, `DOC-ENG-MANIFEST-COORDINATOR-06`, `DOC-ENG-MANIFEST-COORDINATOR-07`, `DOC-ENG-MANIFEST-COORDINATOR-08`, `DOC-ENG-MANIFEST-COORDINATOR-09`, `DOC-ENG-MANIFEST-COORDINATOR-10`, `DOC-ENG-MANIFEST-COORDINATOR-11`, `DOC-ENG-MANIFEST-COORDINATOR-12`, `DOC-ENG-MANIFEST-COORDINATOR-13`, `DOC-ENG-MANIFEST-COORDINATOR-14`, `DOC-ENG-MANIFEST-COORDINATOR-15`, `DOC-ENG-MANIFEST-COORDINATOR-16`, `DOC-ENG-MANIFEST-COORDINATOR-17`، و `DOC-ENG-MANIFEST-COORDINATOR-AGENT`.

## وابستگی‌ها

موتور 6 — File (فایل)، موتور 4 — Config (پیکربندی)

## استثناهای اختصاصی

CoordinatorException (Architecture/RoleLevel/Event/Service/Manifest/Resource/Runtime).

## چک‌لیست پذیرش (خلاصه)

- [ ] قرارداد `EngineContract` پیاده‌سازی شده.
- [ ] چرخهٔ عمر register/boot/shutdown.
- [ ] مانیفست `engine.manifest-coordinator` موجود.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.

## مانیفست

```json
{
  "id": "engine.manifest-coordinator",
  "name": "Manifest Coordinator",
  "persian_name": "هماهنگ‌کنندهٔ مانیفست",
  "number": 49,
  "layer": 3,
  "phase": 940,
  "group": "orchestration",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.file",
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
