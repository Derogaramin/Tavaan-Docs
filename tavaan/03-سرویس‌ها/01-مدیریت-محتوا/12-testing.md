# 12. تست و اعتبارسنجی — سرویس مدیریت محتوا

> **شناسه:** DOC-SRV-CONTENT-MANAGEMENT-12 · **جزء:** سرویس مدیریت محتوا (Content Management Service) · **جنبه:** تست و اعتبارسنجی
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## هدف

ماتریس تست، fixtures، اهداف پوشش و دروازه‌های CI این سرویس را قطعی می‌کند.

## ماتریس تست

| رده | نوع | پوشش |
|---|---|---|
| Unit | منطق Core | ۱۰۰٪ متدهای عمومی |
| Integration | قرارداد + وابستگی | سناریوهای جنبهٔ ۱۳ |
| Error | مسیرهای خطا | همهٔ کدهای جنبهٔ ۱۱ |
| Boundary | حالت‌های مرزی | جدول جنبهٔ ۰۵ |
| Performance | اهداف جنبهٔ ۱۰ | p95 |

## Fixtures

۱. پیکربندی نمونه (جنبهٔ ۰۶).
۲. وابستگی‌های mock از طریق قراردادشان.
۳. دادهٔ نمونه متناسب با مسئولیت.

## اهداف پوشش

- خطوط: ≥ ۹۰٪.
- شاخه‌ها: ≥ ۸۵٪.
- متدهای عمومی قرارداد: ۱۰۰٪.

## نمونهٔ تست

```php
<?php
declare(strict_types=1);

use PHPUnit\Framework\TestCase;
use Service\ContentManagementContract;

final class ContentManagementServiceTest extends TestCase
{
    public function testLifecycleIsHealthyAfterBoot(): void
    {
        $obj = $this->createInstance();
        $obj->register();
        $obj->boot();
        self::assertTrue($obj->isHealthy());
        $obj->shutdown();
    }

    private function createInstance(): ContentManagementContract
    {
        // factory با وابستگی‌های mock
    }
}
```

## دروازه‌های CI

۱. اجرای تست‌ها در هر PR.
۲. پوشش زیر حد مجاز = رد.
۳. تحلیل ایستا (سبک کد بومی) باید پاک باشد.

## چک‌لیست پذیرش

- [ ] ماتریس تست کامل است.
- [ ] fixtures تعریف شده.
- [ ] اهداف پوشش عددی.
- [ ] نمونهٔ تست PHP نوشته شده.

---

## ماتریس تست تفصیلی

این ماتریس رده‌های تست مسئولیت `service.content-management` را با هدف کمی پوشش، نوع ابزار و وابستگی به جنبه‌های دیگر قطعی می‌کند. هر رده باید حداقل یک نمونهٔ تست واقعی در پوشهٔ `tests/` داشته باشد.

| رده | نوع | هدف پوشش | ورودی از جنبه | ابزار بومی |
|---|---|---|---|---|
| Unit | منطق Core | ۱۰۰٪ متدهای عمومی | ۰۴-public-api | Tavaan\Test\Unit |
| Contract | قرارداد | ۱۰۰٪ متدهای قرارداد | ۰۷-contracts | Tavaan\Test\Contract |
| Integration | قرارداد + وابستگی | سناریوهای ۱۳-example | ۱۳-example | Tavaan\Test\Integration |
| Error | مسیرهای خطا | همهٔ کدهای ۱۱ | ۱۱-error-handling | Tavaan\Test\ErrorCase |
| Boundary | حالت‌های مرزی | جدول ۰۵-behavior | ۰۵-behavior | Tavaan\Test\Boundary |
| Performance | اهداف ۱۰-performance | p95 در حد مجاز | ۱۰-performance | Tavaan\Test\Perf |
| Config | کلیدهای ۰۶-config | همهٔ کلیدها | ۰۶-config | Tavaan\Test\ConfigCase |

## Fixtures تفصیلی

Fixtures در پوشهٔ `tests/Fixtures/` نگهداری می‌شوند و باید فقط از طریق قرارداد خود با جزء ارتباط برقرار کنند تا استقلال تست از پیاده‌سازی حفظ شود.

| Fixture | منبع | توضیح |
|---|---|---|
| `config.service.content-management.php` | جنبهٔ ۰۶ | پیکربندی نمونه با همهٔ کلیدها |
| `manifest.service.content-management.json` | جنبهٔ ۱۷ | مانیفست کامل برای تست حل‌وفصل |
| mock dependencies | قراردادها | mock برای: view, asset, validator, orm-core, repository |
| sample payload | مسئولیت جزء | دادهٔ نمونه متناسب با `service.content-management` |

## اهداف پوشش کمی

پوشش با ابزار گزارش پوشش بومی Tavaan اندازه‌گیری می‌شود و دروازهٔ CI هر شاخص زیر حد مجاز را رد می‌کند. اهداف بر اساس ریسک بقا و عمق قرارداد تنظیم شده‌اند.

| شاخص | هدف | دروازه CI |
|---|---|---|
| خطوط (lines) | ≥ ۹۰٪ | زیر ۹۰٪ = رد |
| شاخه‌ها (branches) | ≥ ۸۵٪ | زیر ۸۵٪ = رد |
| متدهای عمومی قرارداد | ۱۰۰٪ | زیر ۱۰۰٪ = رد |
| مسیرهای خطا (جنبهٔ ۱۱) | ۱۰۰٪ | زیر ۱۰۰٪ = رد |
| کلیدهای پیکربندی (جنبهٔ ۰۶) | ۱۰۰٪ | زیر ۱۰۰٪ = رد |

## نمونهٔ تست واحد (Unit)

تست واحد باید چرخهٔ عمر را بدون وابستگی واقعی بررسی کند و فقط از طریق قرارداد با جزء تعامل کند. متغیرها واقعی و بدون escape هستند:

```php
<?php
declare(strict_types=1);

namespace Tavaan\Tests\Unit;

use PHPUnit\Framework\TestCase;
use Tavaan\ContentManagementContract;

final class ContentManagementServiceUnitTest extends TestCase
{
    private ContentManagementContract $instance;

    protected function setUp(): void
    {
        $this->instance = $this->createInstance();
    }

    public function testLifecycleIsHealthyAfterBoot(): void
    {
        $obj = $this->instance;
        $obj->register();
        $obj->boot();
        self::assertTrue($obj->isHealthy());
        $obj->shutdown();
    }

    public function testContractSurfaceIsComplete(): void
    {
        $reflection = new \ReflectionClass($this->instance);
        foreach (CONTRACT_METHODS as $method) {
            self::assertTrue(
                $reflection->hasMethod($method),
                "missing contract method: {$method}"
            );
        }
    }

    private function createInstance(): ContentManagementContract
    {
        // factory با وابستگی‌های mock از قراردادهای ContentManagementContract
        return new \Tavaan\{pascal}();
    }
}
```

## نمونهٔ تست یکپارچه‌سازی (Integration)

تست یکپارچه‌سازی سناریوهای جنبهٔ ۱۳ را با وابستگی‌های واقعیِ حل‌شده از طریق قرارداد اجرایی می‌کند و رفتار سرتاسری جزء را در حضور کل وابستگی‌ها بررسی می‌کند.

```php
<?php
declare(strict_types=1);

namespace Tavaan\Tests\Integration;

use PHPUnit\Framework\TestCase;
use Tavaan\ContentManagementContract;

final class ContentManagementServiceIntegrationTest extends TestCase
{
    public function testEndToEndScenarioFromAspect13(): void
    {
        $container = \Tavaan\boot_container(__DIR__ . '/Fixtures/config.service.content-management.php');
        $obj = $container->resolve(ContentManagementContract::class);
        $obj->register();
        $obj->boot();

        $result = $obj->runScenario('aspect-13-primary');
        self::assertSame('ok', $result->status);
        self::assertGreaterThan(0, $result->count);

        $obj->shutdown();
    }
}
```

## دروازه‌های CI (تکمیلی)

هر Pull Request باید از دروازه‌های زیر عبور کند تا اجازهٔ ادغام یابد. شکست هر دروازه، ادغام را مسدود می‌کند.

| دروازه | ابزار | حد مجاز | پیامد شکست |
|---|---|---|---|
| اجرای تست‌ها | Tavaan\Test\Runner | ۰ failure | رد |
| پوشش خطوط | Tavaan\Coverage | ≥ ۹۰٪ | رد |
| پوشش شاخه‌ها | Tavaan\Coverage | ≥ ۸۵٪ | رد |
| تحلیل ایستا | Tavaan\Lint | ۰ خطا | رد |
| اعتبارسنجی مانیفست | Tavaan\Manifest\Check | معتبر | رد |
| هم‌خوانی جنبه‌ها | Tavaan\Audit\Consistency | ۰ تضاد | رد |

## تست جهش (Mutation Testing)

Tavaan از ابزار جهش خارجی استفاده نمی‌کند؛ در عوض اجراکنندهٔ تست بومی، جهش‌های رده‌بندی‌شده زیر را روی کد منبع اعمال می‌کند و هر جهشی که توسط تست‌ها کشف نشود (survivor) به‌عنوان کسری پوشش گزارش می‌شود. هدف: هیچ جهشی نباید زنده بماند.

| جهش | توضیح | انتظار |
|---|---|---|
| `>` ↔ `>=` | مرزهای مقایسه | تست شکست می‌خورد |
| `true` ↔ `false` | بازگشت بولی | تست شکست می‌خورد |
| `+` ↔ `-` | خطاهای حسابی | تست شکست می‌خورد |
| حذف بدنه | متد خالی | تست شکست می‌خورد |

تیم توسعه باید بر اساس گزارش survivorها، تست‌های افزوده تولید کند تا هر جهش قابل‌کشف شود. این چرخه تضمین می‌کند که پوشش ۹۰٪ خطوط، واقعاً معنی‌دار است و نه صرفاً عددی.

## دادهٔ تست نمونه

| ورودی | مقدار | خروجی مورد انتظار |
|---|---|---|
| پیکربندی معتبر | `service.content-management` با همهٔ پیش‌فرض‌ها | `isHealthy() === true` |
| کلید نامعتبر | timeout = -1 | `ConfigException` |
| کلید ناشناخته | `unknown_key = 1` | هشدار + ادامه |
| خاموشی اضطراری | survival = `non-vital` | بقا طبق `survival` |

## چک‌لیست پذیرش (تکمیلی)

- [ ] ماتریس تست تفصیلی با ابزار بومی پیاده‌سازی شده است.
- [ ] هر رده حداقل یک نمونهٔ تست واقعی دارد.
- [ ] fixtures فقط از طریق قرارداد تعامل می‌کنند.
- [ ] اهداف پوشش کمی در دروازهٔ CI اعمال می‌شوند.
- [ ] تست واحد + یکپارچه‌سازی نمونه نوشته شده‌اند.
- [ ] اجراکنندهٔ جهش بومی فعال و گزارش survivorها بررسی شده است.
