# 7. قراردادها — سرویس مدیریت محتوا

> **شناسه:** DOC-SRV-CONTENT-MANAGEMENT-07 · **جزء:** سرویس مدیریت محتوا (Content Management Service) · **جنبه:** قراردادها


---

## قرارداد کامل PHP با متدهای جانبی

بلوک زیر، قرارداد رسمی‌سرویس مدیریت محتوا را با متدهای چرخهٔ عمر و متدهای جانبی (سلامت، پیکربندی، تشخیص) به‌صورت یکجا نشان می‌دهد. همهٔ متدها در فضاینام `Engine` تعریف می‌شوند و از `EngineContract` پایه ارث می‌برند. جداسازی به چهار اینترفیس کوچک (ISP) امکان پیاده‌سازی انتخابی را فراهم می‌کند.

```php
<?php
declare(strict_types=1);

namespace Engine;

/**
 * چرخهٔ عمر رسمی ContentManagementService: ترتیب قطعی register → boot → عملیات → shutdown.
 * اینترفیس قرارداد برای همهٔ پیاده‌سازی‌های ContentManagementService الزامی‌است.
 */
interface ContentManagementServiceLifecycleContract
{
    public const STATE_NEW        = 'new';
    public const STATE_REGISTERED = 'registered';
    public const STATE_BOOTED     = 'booted';
    public const STATE_SHUTDOWN   = 'shutdown';

    /** انتقال به Registered؛ ایدیومپتنت؛ فقط یک‌بار اثرگذار. */
    public function register(): void;

    /** انتقال از Registered به Booted؛ منابع دائمی‌آماده می‌شوند. */
    public function boot(): void;

    /** انتقال از Booted به Shutdown؛ منابع آزاد می‌شوند. */
    public function shutdown(): void;

    /** وضعیت فعلی چرخهٔ عمر را برمی‌گرداند. */
    public function state(): string;
}
```


```php
<?php
declare(strict_types=1);

namespace Engine;

/**
 * قرارداد سلامت (ISP — فقط خواندنی) برای ContentManagementService.
 * در حالت بقا و در پروب‌های Health Coordinator استفاده می‌شود.
 */
interface ContentManagementServiceHealthContract
{
    /** آیا ContentManagementService فعال و سالم است؟ */
    public function isHealthy(): bool;

    /** فهرست بررسی‌های جزئی با نتیجهٔ بولی. */
    public function healthChecks(): array;

    /** آخرین خطای ثبت‌شده یا null. */
    public function lastError(): ?string;
}
```


```php
<?php
declare(strict_types=1);

namespace Engine;

/**
 * قرارداد پیکربندی (ISP — فقط نوشتنی/خواندنی) برای ContentManagementService.
 * اعتبارسنجی مقادیر پیش از boot را تضمین می‌کند.
 */
interface ContentManagementServiceConfigurationContract
{
    /** اعتبارسنجی کلید‌های پیکربندی قبل از boot. */
    public function validate(array $config): array;

    /** بازگرداندن کلیدهای پشتیبانی‌شده با پیش‌فرض. */
    public function schema(): array;
}
```


```php
<?php
declare(strict_types=1);

namespace Engine;

/**
 * قرارداد تشخیص (Diagnostics) برای ContentManagementService.
 * فقط در محیط توسعه/دیباگ فعال می‌شود؛ در تولید خاموش.
 */
interface ContentManagementServiceDiagnosticsContract
{
    /** عکس‌فوری وضعیت داخلی (state snapshot) برای دیباگ. */
    public function snapshot(): array;

    /** فهرست رویدادهای داخلی اخیر. */
    public function recentEvents(int $limit = 50): array;
}
```


پیاده‌سازی اصلی سرویس مدیریت محتوا باید حداقل `ContentManagementServiceLifecycleContract` و `ContentManagementServiceHealthContract` را ارضا کند؛ `ContentManagementServiceConfigurationContract` و `ContentManagementServiceDiagnosticsContract` اختیاری‌اند ولی برای محیط تولید توصیه می‌شوند. هیچ متدی نباید مقدار `mixed` بدون تایین هدف برگرداند؛ تایپ‌های بازگشتی دقیق (array, bool, string, ?string) الزامی‌اند.


## جدول مشخصات هر متد (پیش‌شرط / پس‌شرط / استثنا / ایدیومپتنسی)

جدول زیر هر متد قرارداد سرویس مدیریت محتوا را با چهار بُعد قطعی می‌کند: پیش‌شرط (حالت لازم پیش از فراخوانی)، پس‌شرط (تضمین پس از اجرا)، استثنا (شرایط و نوع) و ایدیومپتنسی (امن بودن فراخوانی مجدد). این مشخصات در زمان تست واحد به‌عنوان امضای رفتاری بررسی می‌شوند.

| متد | پیش‌شرط | پس‌شرط | استثنا | ایدیومپتنسی |
|---|---|---|---|---|
| `ContentManagementService::register()` | state=New | state=Registered؛ قرارداد در Container بسته شود | `EngineStateException` اگر state نادرست | بله — فراخوانی مجدد no-op |
| `ContentManagementService::boot()` | state=Registered | state=Booted؛ منابع دائمی‌آماده | `EngineStateException`؛ `ConfigurationException` | خیر — در Booted مجدد خطا |
| `ContentManagementService::shutdown()` | state=Booted | state=Shutdown؛ منابع آزاد | `EngineStateException` اگر در Shutdown | بله — فراخوانی مجدد no-op |
| `ContentManagementService::state()` | همیشه | یکی از ثابت‌های STATE_* | — | بله |
| `ContentManagementService::isHealthy()` | state=Booted | bool پایدار در پنجرهٔ زمانی کوتاه | — | بله |
| `ContentManagementService::healthChecks()` | state=Booted | array<string,bool> | — | بله |
| `ContentManagementService::lastError()` | همیشه | ?string (آخرین خطا یا null) | — | بله |
| `ContentManagementService::validate($config)` | همیشه | array کلیدهای معتبر | `ConfigurationException` در کلید نامعتبر | بله |
| `ContentManagementService::schema()` | همیشه | array کلید→پیش‌فرض | — | بله |
| `ContentManagementService::snapshot()` | state=Booted | array state snapshot | — | بله |
| `ContentManagementService::recentEvents($n)` | state=Booted | array آخرین رویدادها | — | بله |


## قراردادهای جانبی (ISP — Interface Segregation)

جداسازی رابط برای سرویس مدیریت محتوا به این دلیل انجام می‌شود: فراخواننده‌های گوناگون فقط به بُعدی از قرارداد نیاز دارند. Health Coordinator فقط `HealthContract` را می‌بیند، Config Loader فقط `ConfigurationContract`، و دیباگر فقط `DiagnosticsContract`. این جداسازی از وابستگی به قرارداد حجیم جلوگیری می‌کند و جایگزینی پیاده‌سازی را ایمن می‌سازد.

| قرارداد جانبی | فضاینام | هدف | اجباری |
|---|---|---|---|
| `ContentManagementServiceLifecycleContract` | `Engine` | چرخهٔ عمر رسمی | بله |
| `ContentManagementServiceHealthContract` | `Engine` | probe سلامت در حالت بقا | بله |
| `ContentManagementServiceConfigurationContract` | `Engine` | اعتبارسنجی پیکربندی | خیر (توصیه‌شده) |
| `ContentManagementServiceDiagnosticsContract` | `Engine` | فقط در توسعه/دیباگ | خیر |

قاعدهٔ ISP: هیچ اینترفیس جانبی نباید بیش از پنج متد داشته باشد؛ اگر فراتر رفت، باید به قرارداد کوچک‌تر شکسته شود. همهٔ قراردادهای جانبی باید در همان فضاینام تعریف شوند تا کشف آن‌ها با autoload یکپارچه باشد.


## سیاست نسخه‌بندی و پایداری

قرارداد سرویس مدیریت محتوا از SemVer پیروی می‌کند با پایداری قطعی برای نسخه‌های پایدار (major.minor.patch). نسخهٔ قرارداد در مانیفست (جنبهٔ ۱۷) و در ثابت `VERSION` داخل اینترفیس ثبت می‌شود.

| تغییر | نوع | الزام |
|---|---|---|
| افزودن متد جدید (پیش‌فرض نه) | minor | ADR خلاصه |
| حذف یا تغییر امضای متد | major (breaking) | ADR کامل + نسخهٔ جدید |
| تغییر رفتار بدون تغییر امضا | patch (اگر رفع باگ) | تست رگرسیون |
| تغییر ثابت‌های STATE_* | major | ADR + migration |

قاعدهٔ پایداری: هر نسخهٔ پایدار حداقل ۱۲ ماه پشتیبانی دریافت می‌کند. تغییر breaking فقط در نسخهٔ major بعدی و با پنجرهٔ منسوخی (deprecation window) حداقل دو نسخهٔ minor اعمال می‌شود. Deprecation Guard (لایهٔ ۱) در زمان بوت، استفاده از قرارداد منسوخ را هشدار می‌دهد.

```php
<?php
declare(strict_types=1);

namespace Engine;

interface ContentManagementServiceVersioningContract
{
    public const VERSION = '1.0.0';
    public const STABILITY = 'stable';  // stable | beta | experimental
    public const DEPRECATED_SINCE = null; // نسخه یا null
    public function contractVersion(): string;
}
```


## ماتریس swappable

ماتریس زیر، تعویض‌پذیری سرویس مدیریت محتوا را قطعی می‌کند. این سرویس در گروه «—» قرار دارد و وضعیت تعویض آن «ثابت / نامطبق» است با حداقل «1» پیاده‌سازی.

| بُعد | مقدار | معنی |
|---|---|---|
| swappable | `n/a` | آیا پیاده‌سازی جایگزین مجاز است |
| min_implementations | `1` | حداقل تعداد پیاده‌سازی برای پذیرش |
| survival | `non-vital` (غیرحیاتی) | رفتار در حالت بقا |
| stability | `stable` | سطح پایداری قرارداد |
| port | `EngineContract` | رابط انتزاعی که پیاده‌سازی‌ها از آن تبعیت می‌کنند |

اگر `n/a` برابر `swappable` باشد، حداقل `1` پیاده‌سازی مستقل باید موجود باشد و هر دو باید همان نسخهٔ قرارداد را ارضا کنند؛ Coordinator سرویس در زمان فعال‌سازی پیاده‌سازی پیش‌فرض را بر اساس پروفایل و ماتریس سازگاری انتخاب می‌کند. اگر `fixed` باشد، جایگزینی فقط با ADR رسمی‌مجاز است (مانند ErrorHandler و Container). هیچ پیاده‌سازی جایگزین نباید قرارداد جانبی را نقض کند؛ تست سازگاری قرارداد (Contract Test) برای همهٔ پیاده‌سازی‌ها الزامی‌است.

ارجاع قطعی: شناسهٔ مستند `DOC-SRV-CONTENT-MANAGEMENT-07`. هر تغییری در این قرارداد باید با جنبهٔ ۰۳ (معماری) و جنبهٔ ۱۷ (مانیفست) هم‌خوان نگه‌داری شود.


> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## هدف

قرارداد رسمی‌و جانبی این سرویس را با امضای PHP و نسخه‌بندی قطعی می‌کند.

## قرارداد رسمی

```php
<?php
declare(strict_types=1);

namespace Service;

interface ContentManagementContract
{
    public function register(): void;
    public function resolve(string $key): mixed;
    public function isAvailable(): bool;
    public function shutdown(): void;
}
```

## توضیح قرارداد

—

## متدهای قرارداد (مشخصات)

هر متد قرارداد باید این مشخصات را داشته باشد:
۱. **پیش‌شرط**: چه حالتی لازم است (مثلاً state==Booted).
۲. **پس‌شرط**: چه تضمینی پس از اجرا.
۳. **استثنا**: در چه شرایطی کدام استثنا.
۴. **ایدیومپتنسی**: آیا فراخوانی مجدد امن است.

| متد | پیش‌شرط | پس‌شرط | استثنا |
|---|---|---|---|
| register | — | حالت Registered | EngineStateException |
| boot | Registered | حالت Booted | EngineStateException |
| shutdown | Booted | حالت Shutdown | — |

## قراردادهای جانبی

در صورت نیاز به segregation بیشتر (Interface Segregation)، قراردادهای کوچک‌تر (read-only, write-only) باید در همان فضاینام تعریف شوند و در این فایل فهرست گردند.

## نسخه‌بندی قرارداد

- نسخهٔ قرارداد در مانیفست (جنبهٔ ۱۷) ثبت می‌شود.
- تغییر breaking نیازمند ADR و نسخهٔ جدید است.
- پیاده‌سازی‌های جایگزین (swappable) باید همان نسخهٔ قرارداد را ارضا کنند.

## swappable

- swappable: `n/a` (موتورها) / min_implementations: `2` (سرویس‌ها).
- در صورت swappable=true، حداقل دو پیاده‌سازی باید موجود باشد.

## چک‌لیست پذیرش

- [ ] قرارداد رسمی PHP نوشته شده.
- [ ] هر متد پیش/پس‌شرط و استثنای مشخص دارد.
- [ ] قراردادهای جانبی فهرست شده.
- [ ] نسخه‌بندی تعریف شده.
