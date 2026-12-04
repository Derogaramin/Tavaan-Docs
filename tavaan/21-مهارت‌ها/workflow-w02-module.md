---
name: module-creation
description: گردش‌کار ساخت ماژول کاربردی مستقل با مسیرها، مدل‌ها و migration.
agent: workflow
---

# مهارت: گردش‌کار: ساخت ماژول

> **شناسه:** DOC-SKILL-W02 · **نوع:** گردش‌کار · **نام:** `module-creation`
> > **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## هدف

این گردش‌کار ساخت یک ماژول کاربردی مستقل را از مشخصات ممیزی تا نصب هدایت می‌کند: تعریف ModuleContract، پیاده‌سازی Controllers/Models/Views، migration و rollback، نقش‌ها و اجازه‌ها، رویدادهای دامنه و تست feature/acceptance.

ماژول دامنهٔ کاربردی است و به سرویس‌های دامنه از طریق قرارداد وابسته است (ADR-017)، نه به درایور خاص. هر ماژول باید با درایور پیش‌فرض سرویس اجرا شود.

خروجی، ماژول قابل‌نصب با migration، نقش‌ها و تست است.

**زمان استفاده (trigger):** هنگام نیاز به کاربرد جدید end-to-end مانند وبلاگ یا فروشگاه.

## ورودی‌ها

| ورودی | توضیح | منبع / نوع |
|---|---|---|
| `audit_spec` | مشخصات ممیزی ماژول (۱۷ جنبه). | ۰۱-اجزای-ششگانه/02-ماژول |
| `domain_services` | سرویس‌های دامنهٔ مورد نیاز. | ۰۳-سرویس‌ها |
| `roles_perms` | الگوی نقش‌ها و اجازه‌ها. | ۰۷-امنیت |
| `event_catalog` | کاتالوگ رویدادهای دامنه. | ۰۹-استثناها / events |
| `depth_standard` | حداقل عمق هر جنبه. | ۰۰-مقدمه/06 §۳ |

## مراحل

**1. مرور ۱۷ جنبهٔ ممیزی ماژول**
- هر جنبه با عمق §۳.
- دامنهٔ کاربردی در یک جمله.
- وابستگی به سرویس دامنه از طریق قرارداد.

**2. تعریف ModuleContract**
- اینترفیس با نوع‌دهی کامل.
- ثابت VERSION و قواعد پایداری.
- نقاط mount مسیرها.

**3. پیاده‌سازی Controllers/Models/Views**
- Controllers نازک، منطق در Models/سرویس.
- Views با escaping خروجی.
- پشتیبانی RTL و PersianFirst.

> هیچ ارجاع مستقیم به درایور سرویس دامنه مجاز نیست (ADR-017).

**4. نوشتن migration و rollback**
- migration idempotent.
- rollback معکوس migration.
- بدون از دست رفتن داده در rollback پایدار.

**5. تعریف نقش‌ها و اجازه‌ها**
- نقش‌ها و اجازه‌های کمترین امتیاز.
- هر کنترلر یک نقش لازم دارد.
- هیچ نقش با امتیاز بیش از حد.

**6. انتشار رویدادهای دامنه**
- رویدادها از طریق Event Bus (فاز ۷۰۰).
- هر رویداد با payload نوع‌دهی‌شده.
- هیچ رویداد بدون قرارداد.

**7. تست feature و acceptance**
- تست end-to-end سناریو.
- تست با درایور پیش‌فرض.
- معیار پذیرش پاس شده.

**8. مستندسازی با DOC-MOD-***
- ۱۷ جنبه + README + Agent.md.
- DOC ID یکتا.
- ثبت در فاتالوگ ماژول‌ها و changelog.

```php
declare(strict_types=1);
interface ModuleContract
{
    public const VERSION = '1.0.0';
    public function mount(Router $router): void;
    public function migrate(Schema $schema): void;
    public function rollback(Schema $schema): void;
}
```

## خروجی‌ها

| خروجی | توضیح | معیار پذیرش |
|---|---|---|
| `module_artifact` | ماژول قابل‌نصب. | Contract + Controllers/Models/Views + migration. |
| `migration` | migration و rollback idempotent. | قابل‌اجرای مجدد بدون خطا. |
| `roles_perms` | نقش‌ها و اجازه‌ها. | کمترین امتیاز، هر کنترلر نقش دارد. |
| `events` | رویدادهای دامنه. | هر رویداد با قرارداد و payload نوع‌دهی‌شده. |
| `docs` | ۱۷ جنبه + README + Agent.md. | DOC-MOD-* یکتا. |

## چک‌لیست
- [ ] ۱۷ جنبه با عمق §۳.
- [ ] دامنهٔ کاربردی در یک جمله.
- [ ] وابستگی به سرویس دامنه از طریق قرارداد.
- [ ] ModuleContract با نوع‌دهی کامل.
- [ ] Controllers نازک، منطق در Models/سرویس.
- [ ] Views با escaping خروجی.
- [ ] پشتیبانی RTL و PersianFirst.
- [ ] هیچ ارجاع مستقیم به درایور سرویس.
- [ ] migration idempotent.
- [ ] rollback معکوس migration.
- [ ] نقش‌ها کمترین امتیاز.
- [ ] هر کنترلر نقش دارد.
- [ ] رویدادها از طریق Event Bus.
- [ ] تست feature/acceptance با درایور پیش‌فرض پاس شده.
- [ ] ۱۷ جنبه + README + Agent.md با DOC-MOD-*.

## ارجاعات
- ۰۱-اجزای-ششگانه/02-ماژول/
- کاتالوگ ماژول‌ها
- ADR-017 (رابطهٔ سرویس‌های دامنه با ماژول‌های میزبان)
- ADR-009 (سرویس‌های دامنه بدون فاز اختصاصی)
- بخش ۰۷-امنیت

---

*مستندات Tavaan — نسخهٔ ۱.۰*

> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)


---

<!-- A8B-DEEPEN:workflow-w02-module -->

## بسط تکمیلی — گردش‌کار: ساخت ماژول

این بسط تکمیلی، نگارش migration و جدول مسیرها را می‌افزاید تا گردش‌کار ساخت ماژول، یک ماژول کامل و قابل‌استقرار تولید کند.

### مراحل تکمیلی

**۸. نگارش migration**

- migration را با طرح‌واره و دادهٔ اولیه بنویس.
- migration را idempotent نگه‌دار.
- rollback migration را هم بنویس.

> migration باید idempotent و قابل‌بازگردانی باشد.

**۹. جدول مسیرها**

- جدول مسیرها را با متد و کنترلر ثبت کن.
- middleware اختصاصی ماژول را فهرست کن.
- اعتبارسنج مسیر را در ساخت اجرا کن.

> هیچ مسیری بدون کنترلر پذیرفته نمی‌شود.

### نمونهٔ پیاده‌سازی (typed PHP)

```php
declare(strict_types=1);
final readonly class ModuleManifest
{
    /** @param list<array{method:string,path:string,handler:string}> $routes */
    public function __construct(
        public string $name,
        public array $routes,
        public string $migration,
    ) {}
}
```

### ورودی‌های تکمیلی

| ورودی | توضیح | منبع / نوع |
|---|---|---|
| `route_spec` | مشخصات مسیرها. | ۱۴-نقش‌ها-و-گردش‌کار |
| `schema_def` | تعریف طرح‌واره. | ۰۸-پایگاه-داده |
| `middleware_list` | فهرست middleware. | ۱۷-پایداری-و-امنیت |

### خروجی‌های تکمیلی

| خروجی | توضیح | معیار پذیرش |
|---|---|---|
| `module_manifest` | مانیفست کامل ماژول. | مسیرها و migration معتبر. |
| `migration_file` | فایل migration. | idempotent و با rollback. |
| `route_table` | جدول مسیرها. | هر مسیر کنترلر دارد. |

### چک‌لیست تکمیلی

- [ ] - [ ] migration idempotent است.
- [ ] - [ ] rollback migration نوشته شده.
- [ ] - [ ] هر مسیر کنترلر دارد.
- [ ] - [ ] اعتبارسنج مسیر در ساخت اجرا شده.
