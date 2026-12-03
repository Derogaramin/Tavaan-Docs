# 6. پیکربندی — یکپارچه‌سازی و Webhook

> **شناسه:** DOC-ENG-INTEGRATION-AND-WEBHOOK-06 · **جزء:** یکپارچه‌سازی و Webhook (Integration & Webhook) · **جنبه:** پیکربندی
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## هدف

تمام کلیدهای پیکربندی، نوع، پیش‌فرض و قواعد اعتبارسنجی این موتور را قطعی می‌کند.

## منابع پیکربندی

۱. فایل پیکربندی پروژه (config).
۲. متغیرهای محیط (override).
۳. مقادیر مانیفست (جنبهٔ ۱۷) به‌عنوان پیش‌فرض ساختاری.

## جدول کلیدها

| کلید | نوع | پیش‌فرض | اعتبارسنجی | توضیح |
|---|---|---|---|---|
| enabled | bool | true | boolean | فعال‌بودن موتور |
| profile | string | shared | in [shared,full] | پروفایل اجرایی |
| survival | string | non-vital | in [vital,non-vital] | اولویت بقا |
| timeout | int | 30 | > 0 | مهلت زمانی (ثانیه) |
| log_level | string | info | in [debug,info,warning,error] | سطح لاگ |

> کلیدهای اختصاصیِ بیشتر باید در پیاده‌سازی طبق مسئولیت اضافه شوند و در همین جدول ثبت گردند.

## قواعد اعتبارسنجی

۱. کلیدهای ناشناخته باید هشدار دهند (نه silent ignore).
۲. مقادیر نامعتبر باید استثنای `ConfigException` تولید کنند.
۳. نوع‌دهی سخت‌گیرانه (strict) اعمال می‌شود.

## پیش‌فرض‌ها

همهٔ پیش‌فرض‌ها باید در کد به‌صورت ثابت قابل‌استخراج باشند و هیچ مقدار سختی (hardcoded) خارج از این جدول نباشد.

## نمونهٔ پیکربندی

```php
<?php
return [
    'engine.integration-and-webhook' => [
        'enabled' => true,
        'profile' => 'shared',
        'survival' => 'non-vital',
        'timeout' => 30,
        'log_level' => 'info',
    ],
];
```

## چک‌لیست پذیرش

- [ ] همهٔ کلیدها با نوع/پیش‌فرض/اعتبارسنجی فهرست شده.
- [ ] منابع پیکربندی مشخص‌اند.
- [ ] کلید ناشناخته هشدار می‌دهد.
- [ ] مقدار نامعتبر استثنا می‌دهد.

---

## کلیدهای ساختاری (مشتق از مانیفست)

این کلیدها به‌طور خودکار از مانیفست `engine.integration-and-webhook` (جنبهٔ ۱۷) استخراج می‌شوند و رفتار ساختاری جزء را در زمان راه‌اندازی قطعی می‌کنند. مقدار پیش‌فرض هر کلید با مقدار متناظر در مانیفست هم‌خوان است و هرگونه تغییر در مانیفست باید در همین جدول بازتاب یابد.

| کلید | نوع | پیش‌فرض | اعتبارسنجی | توضیح |
|---|---|---|---|---|
| contract | string | `EngineContract` | non-empty string | نام قراردادِ متصل به جزء |
| group | string | `integration` | in known groups | گروه مسئولیت و دسته‌بندی جزء |
| layer | int | `2` | >= 0 | لایهٔ اجرایی در پشتهٔ Tavaan |
| phase | int | `690` | >= 0 | فاز راه‌اندازی در چرخهٔ بوت |
| profile | array | `['shared', 'full']` | subset of [shared,full] | پروفایل‌های مجاز اجرا |
| survival | string | `non-vital` | in [vital,non-vital] | اولویت بقا هنگام خاموشی اضطراری |
| depends_on | array | `['engine.http-client', 'engine.secret', 'engine.queue', 'engine.outbox']` | list of valid ids | شناسه‌های وابستگی برای حل‌وفصل قرارداد |
| swappable | bool | `false` | boolean | آیا جزء قابل‌جایگزینی است |
| min_implementations | int | `1` | >= 1 | حداقل پیاده‌سازی‌های موردنیاز |

ترکیب این کلیدهای ساختاری با پنج کلید پایهٔ بالا (enabled، profile، survival، timeout، log_level) مجموعهٔ کامل پیکربندی هر جزء را می‌سازد. هیچ کلید پیکربندی خارج از این دو جدول مجاز نیست.

## اولویت منابع پیکربندی

هنگام حل مقدار نهایی هر کلید، موتور پیکربندی Tavaan منابع را به‌ترتیب اولویت زیر پیمایش می‌کند؛ نخستین منبعی که کلید را ارائه کند، برنده است و منابع پایین‌تر نادیده گرفته می‌شوند.

| اولویت | منبع | دامنه | توضیح |
|---|---|---|---|
| ۱ | متغیر محیط | `TAVAAN_ENGINE_INTEGRATION_AND_WEBHOOK_*` | بازنویسی بالاترین اولویت؛ مخصوص استقرار |
| ۲ | فایل پیکربندی پروژه | `config/` | مقدارهای صریح پروژه |
| ۳ | مانیفست جزء | جنبهٔ ۱۷ | پیش‌فرض ساختاری از مانیفست |
| ۴ | ثابت‌های کد | `DEFAULTS` | پیش‌فرض نهایی نرم‌افزاری |

این چهارمنبعی بودن تضمین می‌کند که استقرار می‌تواند بدون ویرایش فایل پیکربندی، رفتار جزء را بازنویسی کند و در عین حال مقدار معقولی برای هر کلید همواره موجود باشد.

## قواعد بازنویسی محیط (Environment Override)

متغیرهای محیط با پیشوند `TAVAAN_ENGINE_INTEGRATION_AND_WEBHOOK_` شناسایی می‌شوند. نام کلید پس از پیشوند با حرف بزرگ کلید پیکربندی مطابقت داده می‌شود و مقدار رشته‌ایِ محیط به نوع اعلام‌شده در جدول کلیدها تبدیل (coerce) می‌شود.

| متغیر محیط | کلید پیکربندی | تبدیل نوع | هنگام نامعتبر |
|---|---|---|---|
| `TAVAAN_ENGINE_INTEGRATION_AND_WEBHOOK_ENABLED` | enabled | bool (`true`/`false`/`1`/`0`) | `ConfigException` |
| `TAVAAN_ENGINE_INTEGRATION_AND_WEBHOOK_PROFILE` | profile | string in enum | `ConfigException` |
| `TAVAAN_ENGINE_INTEGRATION_AND_WEBHOOK_SURVIVAL` | survival | string in enum | `ConfigException` |
| `TAVAAN_ENGINE_INTEGRATION_AND_WEBHOOK_TIMEOUT` | timeout | int > 0 | `ConfigException` |
| `TAVAAN_ENGINE_INTEGRATION_AND_WEBHOOK_LOG_LEVEL` | log_level | string in enum | `ConfigException` |

قواعد یکسان‌سازی: کاراکترهای اضافی فضای سفید (trim) حذف می‌شوند؛ مقدار خالی رشته‌ای برابر با «عدم بازنویسی» تفسیر می‌شود و کلید به منبع پایین‌تر محول می‌گردد. تبدیل نوع ناموفق هرگز سکوت نمی‌کند و همواره استثنا پرتاب می‌کند.

## قواعد اعتبارسنجی پیشرفته

اعتبارسنجی در سه لایه انجام می‌شود تا هم کلیدها و هم مقدارها در برابر خطای پیکربندی مقاوم باشند.

| لایه | قاعده | پیامد نقض |
|---|---|---|
| ۱ | کلید شناخته‌شده باشد | هشدار (UnknownKeyWarning) در لاگ |
| ۲ | نوع مقدار مطابق جدول باشد | `ConfigException` |
| ۳ | مقدار در enum/بازهٔ مجاز باشد | `ConfigException` |
| ۴ | وابستگی‌های اشاره‌شده موجود باشند | `ConfigException` |

کلید ناشناخته هرگز به‌صورت خاموش (silent) نادیده گرفته نمی‌شود: در سطح لاگ `warning` ثبت می‌شود تا در زمان ممیزی ردیابی شود، اما اجرا را متوقف نمی‌کند. در مقابل، مقدار نامعتبر همواره اجرا را با `ConfigException` متوقف می‌کند تا جزء با وضعیت نیمه‌معتبر بوت نشود.

## نمونهٔ اعمال پیش‌فرض‌ها و پرتاب استثنا

پیاده‌سازی موتور پیکربندی باید پیش‌فرض‌ها را به‌صورت ثابت قابل‌استخراج نگه دارد و در زمان اعتبارسنجی نامعتبر، استثنای `ConfigException` با شناسهٔ جزء و کلید نامعتبر پرتاب کند:

```php
<?php
declare(strict_types=1);

namespace Tavaan\Config;

final class ConfigException extends \RuntimeException
{
    public function __construct(string $component, string $key, string $reason)
    {
        parent::__construct("config invalid: [{$component}] {$key} — {$reason}");
    }
}

// پیش‌فرض‌های ساختاری جزء engine.integration-and-webhook
final class Defaults
{
    public const ID = 'engine.integration-and-webhook';
    public const CONTRACT = 'EngineContract';
    public const GROUP = 'integration';
    public const SURVIVAL = 'non-vital';
    public const PROFILE = 'shared';
    public const TIMEOUT = 30;
    public const LOG_LEVEL = 'info';
}

/**
 * کلید ناشناخته را هشدار می‌دهد، مقدار نامعتبر را استثنا می‌کند.
 */
function validate_key(string $key, mixed $value): void
{
    if (!in_array($key, KNOWN_KEYS, true)) {
        trigger_error("Unknown config key: {$key}", E_USER_WARNING);
        return;
    }
    if (!is_valid($key, $value)) {
        throw new ConfigException('engine.integration-and-webhook', $key, 'invalid value');
    }
}
```

## نمونهٔ پیکربندی کامل

این نمونه هر دو لایهٔ کلید (پایه + ساختاری) را در قالب آرایهٔ PHP نمایش می‌دهد و باید در `config/` پروژه قرار گیرد. تنها کلیدهایی که از پیش‌فرض فاصله دارند نیازمند ذکر صریح هستند.

```php
<?php
// config/engine.integration-and-webhook.php
return [
    'engine.integration-and-webhook' => [
        // کلیدهای پایه
        'enabled' => true,
        'profile' => 'shared',
        'survival' => 'non-vital',
        'timeout' => 30,
        'log_level' => 'info',
        // کلیدهای ساختاری
        'contract' => 'EngineContract',
        'group' => 'integration',
        'profile_list' => ['shared', 'full'],
        'depends_on' => ['engine.http-client', 'engine.secret', 'engine.queue', 'engine.outbox'],
        'swappable' => false,
        'min_implementations' => 1,
    ],
];
```

## چک‌لیست پذیرش (تکمیلی)

- [ ] کلیدهای ساختاری از مانیفست جنبهٔ ۱۷ (`DOC-ENG-INTEGRATION-AND-WEBHOOK-17`) استخراج شده‌اند.
- [ ] اولویت چهارمنبعی در پیاده‌سازی رعایت شده است.
- [ ] متغیرهای محیط با پیشوند `TAVAAN_ENGINE_INTEGRATION_AND_WEBHOOK_` پیاده‌سازی شده‌اند.
- [ ] تبدیل نوع ناموفق به `ConfigException` منجر می‌شود.
- [ ] کلید ناشناخته در سطح `warning` ثبت می‌شود و اجرا را متوقف نمی‌کند.
- [ ] پیش‌فرض‌ها در کلاس `Defaults` به‌صورت ثابت موجودند.
