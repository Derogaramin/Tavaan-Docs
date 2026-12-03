# Agent.md — هماهنگ‌کنندهٔ نقش و سطح (Role & Level Coordinator)

> **شناسه:** DOC-ENG-ROLE-AND-LEVEL-COORDINATOR-AGENT · **جزء:** هماهنگ‌کنندهٔ نقش و سطح (Role & Level Coordinator) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> خلاصهٔ خوانا برای ایجنت از ساختار ممیزی. برای جزئیات به فایل‌های جنبه‌ای مراجعه کنید. ایجنت باید طبق محتوای ثبت‌شده پیاده‌سازی کند، نه طبق تصمیم شخصی.

## شناسایی

- **جزء:** هماهنگ‌کنندهٔ نقش و سطح (Role & Level Coordinator)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.role-and-level-coordinator`
- **پیشوند DOC:** `DOC-ENG-ROLE-AND-LEVEL-COORDINATOR-`
- **قرارداد:** `EngineContract` (فضاینام `Engine\RoleAndLevelCoordinatorContract`)
- **گروه/لایه/فاز:** orchestration / 3 / 910
- **پروفایل/بقا:** shared و full / vital

## شناسه‌های جنبه‌ای

`DOC-ENG-ROLE-AND-LEVEL-COORDINATOR-01`, `DOC-ENG-ROLE-AND-LEVEL-COORDINATOR-02`, `DOC-ENG-ROLE-AND-LEVEL-COORDINATOR-03`, `DOC-ENG-ROLE-AND-LEVEL-COORDINATOR-04`, `DOC-ENG-ROLE-AND-LEVEL-COORDINATOR-05`, `DOC-ENG-ROLE-AND-LEVEL-COORDINATOR-06`, `DOC-ENG-ROLE-AND-LEVEL-COORDINATOR-07`, `DOC-ENG-ROLE-AND-LEVEL-COORDINATOR-08`, `DOC-ENG-ROLE-AND-LEVEL-COORDINATOR-09`, `DOC-ENG-ROLE-AND-LEVEL-COORDINATOR-10`, `DOC-ENG-ROLE-AND-LEVEL-COORDINATOR-11`, `DOC-ENG-ROLE-AND-LEVEL-COORDINATOR-12`, `DOC-ENG-ROLE-AND-LEVEL-COORDINATOR-13`, `DOC-ENG-ROLE-AND-LEVEL-COORDINATOR-14`, `DOC-ENG-ROLE-AND-LEVEL-COORDINATOR-15`, `DOC-ENG-ROLE-AND-LEVEL-COORDINATOR-16`, `DOC-ENG-ROLE-AND-LEVEL-COORDINATOR-17`، و `DOC-ENG-ROLE-AND-LEVEL-COORDINATOR-AGENT`.

## وابستگی‌ها

موتور 25 — RBAC (کنترل دسترسی مبتنی بر نقش)، موتور 24 — Auth (احراز هویت)

## استثناهای اختصاصی

CoordinatorException (Architecture/RoleLevel/Event/Service/Manifest/Resource/Runtime).

## چک‌لیست پذیرش (خلاصه)

- [ ] قرارداد `EngineContract` پیاده‌سازی شده.
- [ ] چرخهٔ عمر register/boot/shutdown.
- [ ] مانیفست `engine.role-and-level-coordinator` موجود.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.

## مانیفست

```json
{
  "id": "engine.role-and-level-coordinator",
  "name": "Role & Level Coordinator",
  "persian_name": "هماهنگ‌کنندهٔ نقش و سطح",
  "number": 46,
  "layer": 3,
  "phase": 910,
  "group": "orchestration",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.rbac",
    "engine.auth"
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
