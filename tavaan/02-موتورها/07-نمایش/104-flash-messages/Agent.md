# Agent.md — پیام‌های یک‌بارمصرف (Flash Messages)

> **شناسه:** DOC-ENG-FLASH-MESSAGES-AGENT · **جزء:** پیام‌های یک‌بارمصرف (Flash Messages) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> خلاصهٔ خوانا برای ایجنت از ساختار ممیزی. برای جزئیات به فایل‌های جنبه‌ای مراجعه کنید. ایجنت باید طبق محتوای ثبت‌شده پیاده‌سازی کند، نه طبق تصمیم شخصی.

## شناسایی

- **جزء:** پیام‌های یک‌بارمصرف (Flash Messages)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.flash-messages`
- **پیشوند DOC:** `DOC-ENG-FLASH-MESSAGES-`
- **قرارداد:** `EngineContract` (فضاینام `Engine\FlashMessagesContract`)
- **گروه/لایه/فاز:** presentation / 2 / 570
- **پروفایل/بقا:** shared و full / vital

## شناسه‌های جنبه‌ای

`DOC-ENG-FLASH-MESSAGES-01`, `DOC-ENG-FLASH-MESSAGES-02`, `DOC-ENG-FLASH-MESSAGES-03`, `DOC-ENG-FLASH-MESSAGES-04`, `DOC-ENG-FLASH-MESSAGES-05`, `DOC-ENG-FLASH-MESSAGES-06`, `DOC-ENG-FLASH-MESSAGES-07`, `DOC-ENG-FLASH-MESSAGES-08`, `DOC-ENG-FLASH-MESSAGES-09`, `DOC-ENG-FLASH-MESSAGES-10`, `DOC-ENG-FLASH-MESSAGES-11`, `DOC-ENG-FLASH-MESSAGES-12`, `DOC-ENG-FLASH-MESSAGES-13`, `DOC-ENG-FLASH-MESSAGES-14`, `DOC-ENG-FLASH-MESSAGES-15`, `DOC-ENG-FLASH-MESSAGES-16`, `DOC-ENG-FLASH-MESSAGES-17`، و `DOC-ENG-FLASH-MESSAGES-AGENT`.

## وابستگی‌ها

موتور 31 — Session (نشست)، موتور 42 — View (نما)

## استثناهای اختصاصی

ViewException (Render/Theme/Asset)؛ RouteException؛ FormException.

## چک‌لیست پذیرش (خلاصه)

- [ ] قرارداد `EngineContract` پیاده‌سازی شده.
- [ ] چرخهٔ عمر register/boot/shutdown.
- [ ] مانیفست `engine.flash-messages` موجود.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.

## مانیفست

```json
{
  "id": "engine.flash-messages",
  "name": "Flash Messages",
  "persian_name": "پیام‌های یک‌بارمصرف",
  "number": 104,
  "layer": 2,
  "phase": 570,
  "group": "presentation",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.session",
    "engine.view"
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
