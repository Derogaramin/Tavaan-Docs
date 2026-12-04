# 17. خوانای ماشین — یکپارچه‌سازی و Webhook

> **شناسه:** DOC-ENG-INTEGRATION-AND-WEBHOOK-17 · **جزء:** یکپارچه‌سازی و Webhook (Integration & Webhook) · **جنبه:** خوانای ماشین
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## هدف

مانیفست کامل ساختاریافته و خلاصهٔ خوانای ماشین این موتور را ارائه می‌دهد.

## شناسهٔ یکتا

`engine.integration-and-webhook`

## مانیفست کامل

```json
{
  "id": "engine.integration-and-webhook",
  "name": "Integration & Webhook",
  "persian_name": "یکپارچه‌سازی و Webhook",
  "number": 123,
  "layer": 2,
  "phase": 690,
  "group": "integration",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "non-vital",
  "depends_on": [
    "engine.http-client",
    "engine.secret",
    "engine.queue",
    "engine.outbox"
  ],
  "swappable": false
}
```

## مدل داده (خلاصه)

| فیلد | مقدار |
|---|---|
| id | `engine.integration-and-webhook` |
| name | Integration & Webhook |
| persian_name | یکپارچه‌سازی و Webhook |
| contract | `EngineContract` |
| group | `integration` |
| profile | `shared و full` |
| survival | `non-vital` |

## قواعد مصرف ماشین‌خوان

۱. این مانیفست مرجع یکتای شناسایی جزء است.
۲. وابستگی‌ها از فیلد depends_on حل می‌شوند.
۳. swappable/min_implementations رفتار جایگزینی را تعیین می‌کند.

## هم‌خوانی با لایهٔ Humanized

این مانیفست باید همواره با فایل‌های جنبه‌ای هم‌خوان باشد؛ هر تغییر رفتاری باید در هر دو لایه ثبت شود.

---

## مانیفست بسط‌یافته (کامل)

این نسخهٔ کامل، تمامی فیلدهای ساختاری جزء را با مقادیر واقعی نمایش می‌دهد و مرجع نهایی برای مصرف ماشین‌خوان است. هر مصرف‌کننده باید این مانیفست را به‌جای نسخه‌های خلاصه به‌کار برد.

```json
{
  "id": "engine.integration-and-webhook",
  "name": "Integration & Webhook",
  "persian_name": "یکپارچه‌سازی و Webhook",
  "contract": "EngineContract",
  "number": 123,
  "layer": 2,
  "phase": 690,
  "group": "integration",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "non-vital",
  "depends_on": [
    "engine.http-client",
    "engine.secret",
    "engine.queue",
    "engine.outbox"
  ],
  "swappable": false,
  "min_implementations": 1,
  "audit_doc_prefix": "DOC-ENG-INTEGRATION-AND-WEBHOOK",
  "audit_aspect_count": 17
}
```

## مدل داده (کامل)

هر فیلد با نوع، مقدار فعلی، و توضیح قطعی Listed می‌شود. این جدول قرارداد استخراج و اعتبارسنجی مانیفست را در ابزارهای بومی Tavaan پشتیبانی می‌کند.

| فیلد | نوع | مقدار | توضیح |
|---|---|---|---|
| id | string | `engine.integration-and-webhook` | شناسهٔ یکتای جزء در پشتهٔ Tavaan |
| name | string | `Integration & Webhook` | نام انگلیسی جزء |
| persian_name | string | `یکپارچه‌سازی و Webhook` | نام فارسی جزء |
| contract | string | `EngineContract` | قرارداد متصل به جزء |
| number | int | `123` | شمارهٔ ترتیبی در گروه |
| layer | int | `2` | لایهٔ اجرایی در پشته |
| phase | int | `690` | فاز راه‌اندازی در بوت |
| group | string | `integration` | گروه مسئولیت جزء |
| profile | array | `['shared', 'full']` | پروفایل‌های مجاز اجرا |
| survival | string | `non-vital` | اولویت بقا در خاموشی اضطراری |
| depends_on | array | `['engine.http-client', 'engine.secret', 'engine.queue', 'engine.outbox']` | شناسه‌های وابستگی |
| swappable | bool | `false` | قابلیت جایگزینی در زمان اجرا |
| min_implementations | int | `1` | حداقل پیاده‌سازی‌های موردنیاز |
| audit_doc_prefix | string | `DOC-ENG-INTEGRATION-AND-WEBHOOK` | پیشوند شناسهٔ سند ممیزی |
| audit_aspect_count | int | `17` | تعداد جنبه‌های ممیزی استاندارد |

## قواعد مصرف ماشین‌خوان (تفصیلی)

ابزارهای بومی Tavaan که این مانیفست را می‌خوانند باید قواعد زیر را دقیقاً رعایت کنند تا رفتار حل‌وفصل وابستگی و انتخاب پیاده‌سازی یکتا بماند.

| قاعده | توضیح |
|---|---|
| مرجع یکتا | این مانیفست تنها مرجع شناسایی `engine.integration-and-webhook` است؛ نسخه‌های خلاصه صرفاً نمایشی‌اند. |
| حل وابستگی | وابستگی‌ها از `depends_on` به‌ترتیب اعلام حل می‌شوند. |
| جایگزینی | اگر `swappable=true`، تا `min_implementations` پیاده‌سازی مجاز است. |
| پروفایل | فقط در پروفایل‌های `profile` فعال می‌شود؛ در غیر این صورت نادیده. |
| بقا | در خاموشی اضطراری، فقط `survival=vital` باقی می‌ماند. |
| لایه | `layer` ترتیب بوت را تعیین می‌کند (۰ = ابتدا). |
| فاز | `phase` ترتیب درون‌لایه‌ای را تعیین می‌کند. |

## اعتبارسنجی شمای مانیفست

ابزار `Tavaan\Manifest\Check` باید هر مانیفست را در برابر شمای زیر اعتبارسنجی کند. هر نقض با کد خطای مشخص گزارش می‌شود و دروازهٔ CI را متوقف می‌کند.

| فیلد | الزام | کد خطا هنگام نقض |
|---|---|---|
| id | non-empty, unique | MANIFEST_ID_INVALID |
| contract | non-empty string | MANIFEST_CONTRACT_INVALID |
| profile | non-empty array, subset of [shared,full] | MANIFEST_PROFILE_INVALID |
| survival | in [vital,non-vital] | MANIFEST_SURVIVAL_INVALID |
| depends_on | array of valid ids (no cycle) | MANIFEST_DEPS_INVALID |
| swappable | boolean | MANIFEST_SWAPPABLE_INVALID |
| min_implementations | int >= 1 | MANIFEST_MIN_IMPL_INVALID |
| layer | int >= 0 | MANIFEST_LAYER_INVALID |

اعتبارسنجی چرخهٔ وابستگی (cycle detection) باید قبل از اجرای بوت انجام شود تا از حلقهٔ بی‌نهایت در حل‌وفصل جلوگیری شود. هر چرخه با کد `MANIFEST_DEPS_CYCLE` گزارش می‌شود.

## نمونهٔ شمای JSON (JSON Schema)

ابزار `Tavaan\Manifest\Check` این شما را روی هر مانیفست اعمال می‌کند. شمای زیر حداقلِ اجباری است و فیلدهای اختیاری جزء می‌توانند آن را گسترش دهند، اما هرگز نمی‌توانند الزام‌های بنیادیین را حذف کنند.

```json
{
  "$schema": "https://json-schema.org/draft-07/schema#",
  "type": "object",
  "required": [
    "id",
    "name",
    "contract",
    "profile",
    "survival"
  ],
  "properties": {
    "id": {
      "type": "string",
      "minLength": 1
    },
    "name": {
      "type": "string",
      "minLength": 1
    },
    "contract": {
      "type": "string",
      "minLength": 1
    },
    "profile": {
      "type": "array",
      "items": {
        "enum": [
          "shared",
          "full"
        ]
      },
      "minItems": 1
    },
    "survival": {
      "enum": [
        "vital",
        "non-vital"
      ]
    },
    "depends_on": {
      "type": "array",
      "items": {
        "type": "string"
      }
    },
    "swappable": {
      "type": "boolean"
    },
    "min_implementations": {
      "type": "integer",
      "minimum": 1
    },
    "layer": {
      "type": "integer",
      "minimum": 0
    },
    "phase": {
      "type": "integer",
      "minimum": 0
    }
  }
}
```

## نمونهٔ مصرف در ابزار بومی

ابزارهای بومی Tavaan باید مانیفست را فقط از طریق خوانندهٔ مرکزی بخوانند تا کش‌شدگی و اعتبارسنجی یکتا بماند. نمونهٔ PHP زیر الگوی مصرف صحیح را نشان می‌دهد: خواندن از کش، اعتبارسنجی اجباری، و در دسترس‌قرار دادن نتیجه برای حل‌وفصل وابستگی.

```php
<?php
declare(strict_types=1);

namespace Tavaan\Manifest;

final class Reader
{
    /** @var array<string, array<string, mixed>> */
    private static array $cache = [];

    public static function load(string $id): array
    {
        if (isset(self::$cache[$id])) {
            return self::$cache[$id];
        }
        $manifest = self::readFile($id);
        self::validate($manifest);
        self::$cache[$id] = $manifest;
        return $manifest;
    }

    private static function validate(array $m): void
    {
        Check::assertId($m['id'] ?? '');
        Check::assertContract($m['contract'] ?? '');
        Check::assertNoCycle($m['depends_on'] ?? []);
    }
}
```

## هم‌خوانی با لایهٔ Humanized (تفصیلی)

این مانیفست لایهٔ ماشین‌خوان است؛ لایهٔ Humanized همان فایل‌های جنبه‌ای ۰۱ تا ۱۶ و README. هرگونه تغییر در رفتار جزء باید در هر دو لایه به‌طور همزمان ثبت شود.

| رابطه لایه | مانیفست | جنبهٔ متناظر |
|---|---|---|
| تعریف | `name`/`persian_name` | ۰۱-goal-scope |
| قرارداد | `contract` | ۰۷-contracts |
| رفتار | `depends_on` | ۰۵-behavior |
| پیکربندی | `profile`/`survival` | ۰۶-config |
| خطا | — | ۱۱-error-handling |
| مثال | — | ۱۳-example |
| پذیرش | `swappable`/`min_implementations` | ۱۴-acceptance |

ابزار `Tavaan\Audit\Consistency` هر پوشهٔ ممیزی را پیمایش می‌کند و هر تضاد بین مانیفست و متن جنبه‌ای را با کد `AUDIT_INCONSISTENT` گزارش می‌کند. این بررسی در دروازهٔ CI اجباری است.

## چک‌لیست پذیرش (تکمیلی)

- [ ] مانیفست بسط‌یافته با همهٔ فیلدهای ساختاری موجود است.
- [ ] مدل داده کامل برای همهٔ فیلدها توضیح دارد.
- [ ] شمای مانیفست با کدهای خطا تعریف شده است.
- [ ] اعتبارسنجی چرخهٔ وابستگی پیاده‌سازی شده است.
- [ ] هم‌خوانی با لایهٔ Humanized در CI بررسی می‌شود.
- [ ] قواعد مصرف ماشین‌خوان مستند شده است.
