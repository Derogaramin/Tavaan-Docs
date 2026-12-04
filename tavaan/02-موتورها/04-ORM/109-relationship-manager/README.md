# نمای کلی ممیزی — مدیر رابطه (Relationship Manager)

> **شناسه:** DOC-ENG-RELATIONSHIP-MANAGER-00 · **جزء:** مدیر رابطه (Relationship Manager) · **جنبه:** نمای کلی
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## تعریف

مدیریت رابطه‌ها (OneToOne/OneToMany/ManyToOne/ManyToMany).

## قرارداد

`EngineContract` · شناسهٔ مانیفست: `engine.relationship-manager` · گروه: `orm` · لایه: `2` · پروفایل: `shared و full` · بقا: `vital`

## وابستگی‌ها

موتور 105 — ORM Core (هستهٔ ORM)

## مانیفست

```json
{
  "id": "engine.relationship-manager",
  "name": "Relationship Manager",
  "persian_name": "مدیر رابطه",
  "number": 109,
  "layer": 2,
  "phase": 310,
  "group": "orm",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.orm-core"
  ],
  "swappable": false
}
```

## استقلال

این پوشه **مستقل** است: تعریف، قرارداد، رفتار، پیکربندی، امنیت، خطا، تست، مثال و معیار پذیرش را در خود دارد و می‌تواند به مخزن اختصاصی استخراج شود و در پروژه‌ای غیر از فریمورک Tavaan به‌کار رود. وابستگی‌ها فقط از طریق قراردادشان حل می‌شوند.

## ساختار ممیزی (۱۷ جنبه + مکمل)

- [1. هدف و دامنه](01-goal-scope.md) — `DOC-ENG-RELATIONSHIP-MANAGER-01`
- [2. مفاهیم کلیدی](02-concepts.md) — `DOC-ENG-RELATIONSHIP-MANAGER-02`
- [3. معماری و ساختار](03-architecture.md) — `DOC-ENG-RELATIONSHIP-MANAGER-03`
- [4. API عمومی](04-public-api.md) — `DOC-ENG-RELATIONSHIP-MANAGER-04`
- [5. رفتار و منطق](05-behavior.md) — `DOC-ENG-RELATIONSHIP-MANAGER-05`
- [6. پیکربندی](06-config.md) — `DOC-ENG-RELATIONSHIP-MANAGER-06`
- [7. قراردادها](07-contracts.md) — `DOC-ENG-RELATIONSHIP-MANAGER-07`
- [8. توسعه‌پذیری](08-extensibility.md) — `DOC-ENG-RELATIONSHIP-MANAGER-08`
- [9. امنیت](09-security.md) — `DOC-ENG-RELATIONSHIP-MANAGER-09`
- [10. عملکرد](10-performance.md) — `DOC-ENG-RELATIONSHIP-MANAGER-10`
- [11. مدیریت خطا](11-error-handling.md) — `DOC-ENG-RELATIONSHIP-MANAGER-11`
- [12. تست و اعتبارسنجی](12-testing.md) — `DOC-ENG-RELATIONSHIP-MANAGER-12`
- [13. نمونهٔ عملی](13-example.md) — `DOC-ENG-RELATIONSHIP-MANAGER-13`
- [14. معیار پذیرش](14-acceptance.md) — `DOC-ENG-RELATIONSHIP-MANAGER-14`
- [15. محدودیت‌ها](15-limitations.md) — `DOC-ENG-RELATIONSHIP-MANAGER-15`
- [16. منابع و پیوندها](16-references.md) — `DOC-ENG-RELATIONSHIP-MANAGER-16`
- [17. خوانای ماشین](17-machine-readable.md) — `DOC-ENG-RELATIONSHIP-MANAGER-17`

- [Agent.md (مکمل ایجنت)](Agent.md) — `DOC-ENG-RELATIONSHIP-MANAGER-AGENT`

## چک‌لیست سریع پذیرش

- [ ] قرارداد با امضای دقیق پیاده‌سازی شده.
- [ ] چرخهٔ عمر کامل.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.


---


<!-- A5-DEEPEN -->

---
## نمای کلی

مدیر رابطه (Relationship Manager) یکی از اجزای Tavaan است که با معیار «ممیزیِ پوشهٔ کامل» طراحی شده: هر پوشه یک جزء مستقل با تعریف، قرارداد، رفتار، پیکربندی، امنیت، خطا، تست، مثال و معیار پذیرش در خود دارد. هدف این نمای کلی، ارائهٔ یک نقطهٔ ورود واحد برای انسان و ایجنت است تا بدون نیاز به خواندن همهٔ فایل‌های جنبه‌ای، ساختار و مرزهای جزء روشن باشد. این فایل مکمل ۱۷ جنبهٔ اصلی و `Agent.md` است و در صورت تعارض، متن جنبه‌های تخصصی اولویت دارد.
## تعریف (گسترده)

مدیر رابطه با شناسهٔ مانیفست `engine.relationship-manager` تعریف می‌شود. مسئولیت دقیق این جزء در جنبهٔ ۰۱ (هدف و دامنه) و رفتار دقیق در جنبهٔ ۰۵ قطعی شده‌اند. این README تنها خلاصه‌ای برای پیمایش سریع است و نباید به‌عنوان مرجع رفتار کامل استفاده شود؛ هر تصمیم پیاده‌سازی باید با جنبهٔ مربوطه سازگار باشد. نام فارسی و نام لاتین در مانیفست ثبت شده‌اند تا در پیام‌های خطا، لاگ و رابط کاربری همواره فارسی نمایش داده شود.
## قرارداد (جزئیات)

- قرارداد رسمی: `EngineContract`
- شناسهٔ مانیفست: `engine.relationship-manager`
- گروه: `orm`
- لایه: `2`
- پروفایل پشتیبانی: `shared، full`
- بقا: `vital` (`حیاتی`)
- قابل جابجایی: `false`

امضای قرارداد پس از انتشار قفل می‌شود؛ افزودن متد فقط با نسخهٔ جدید یا متد پیش‌فرض مجاز است. هر پیاده‌سازی باید `declare(strict_types=1);` داشته و نوع همهٔ پارامترها و خروجی صریح باشد.
## وابستگی‌ها با جهت

این جزء وابستگی مستقیم به: `engine.orm-core` دارد. همه از طریق قرارداد حل می‌شوند و هیچ وابستگی پنهانی به پیاده‌سازی مجاز نیست.
## تفسیر مانیفست

مانفست JSON بالای این صفحه، منبع واحد حقیقت برای شناسه، گروه، لایه، فاز (`310`)، پروفایل، بقا و وابستگی‌هاست. هر ابزار خودکارسازی باید از همین مانیفست بخواند و نسخهٔ پایدار آن را محترم بشمارد. تغییر در مانیفست نیازمند ADR و ضریب نسخه است.
## استقلال و استخراج به مخزن اختصاصی

این پوشه مستقل است و می‌تواند به مخزن اختصاصی استخراج شود و در پروژه‌ای غیر از فریمورک Tavaan به‌کار رود. مراحل استخراج:

۱. کپی کل پوشهٔ فعلی به مخزن جدید بدون تغییر نام فایل‌ها.
۲. حذف ارجاع به مسیرهای خارج از پوشه در کد و تست.
۳. ارائهٔ قراردادهای مصرفی از طریق کانتینر جداگانه در پروژهٔ هدف.
۴. تأیید چک‌لیست سریع پذیرش در پایین این فایل.
۵. ثبت نسخهٔ مانیفست در `composer.json` اختصاصی به‌عنوان نسخهٔ پایدار.
۶. اجرای مجموعهٔ تست جنبهٔ ۱۲ در پروژهٔ هدف پیش از انتشار.
## نمونهٔ استفادهٔ سریع

این نمونه فقط الگوی تزریق را نشان می‌دهد؛ امضای دقیق متدها در جنبهٔ ۰۴ و رفتار در جنبهٔ ۰۵ قطعی شده‌اند.

```php
<?php
declare(strict_types=1);

// نمونهٔ تزریق و استفادهٔ سریع از EngineContract
final class ExampleConsumer
{
    public function __construct(
        private readonly EngineContract $component,
    ) {}

    public function run(): void
    {
        // رفتار دقیق طبق جنبهٔ ۰۵ پیاده‌سازی شود
        // خطاها طبق جنبهٔ ۱۱ پرتاب و مهار شوند
    }
}
```
## چک‌لیست سریع پذیرش (افزوده)

- [ ] قرارداد `EngineContract` با امضای دقیق پیاده‌سازی شده.
- [ ] مانیفست `engine.relationship-manager` در مانیفست سراسری ثبت شده.
- [ ] چرخهٔ عمر register/boot/shutdown کامل است.
- [ ] بقای `vital` طبق ADR-014 پیاده و تست شده.
- [ ] پوشش تست ≥ ۹۰٪ در جنبهٔ ۱۲.
- [ ] هیچ وابستگی Composer خارجی اضافه نشده.
- [ ] تمام فایل‌ها با `declare(strict_types=1);` آغاز شده.
- [ ] این پوشه مستقل و قابل‌استخراج است.
- [ ] چک‌لیست جنبهٔ ۱۴ پیش از ادغام تأیید شده.
- [ ] نگاشت جنبه‌ها با DOC ID کامل است.
