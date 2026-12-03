# 5. رفتار و منطق — یکپارچه‌سازی و Webhook

> **شناسه:** DOC-ENG-INTEGRATION-AND-WEBHOOK-05 · **جزء:** یکپارچه‌سازی و Webhook (Integration & Webhook) · **جنبه:** رفتار و منطق
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## هدف

رفتار، چرخهٔ عمر، الگوریتم و حالت‌های مرزی این موتور را قطعی می‌کند تا هیچ رفتار تعریف‌نشده‌ای باقی نماند.

## ماشین حالت

```
        register()           boot()
[Unregistered] ──────▶ [Registered] ──────▶ [Booted]
                                              │
                                              │ shutdown()
                                              ▼
                                         [Shutdown]
```

قواعد:
۱. انتقال خارج از مسیر بالا باید استثنا دهد.
۲. پس از Shutdown، تنها `register()` مجاز است (چرخهٔ جدید).
۳. هر متد قرارداد فقط در حالت Booted کار می‌کند (مگر `register`/`shutdown`).

## الگوریتم اصلی (شبه‌کد)

```
FUNCTION boot():
    load config (aspect 06)
    resolve dependencies via their contracts
    initialize internal state
    state := Booted
    IF survival == 'vital' AND not ready:
        RAISE EngineStateException

FUNCTION main_operation():
    PRE: state == Booted
    validate input
    perform responsibility
    ON ERROR: raise typed exception (aspect 11)
    return result

FUNCTION shutdown():
    release resources
    state := Shutdown
```

## حالت‌های مرزی

| حالت | رفتار مورد انتظار |
|---|---|
| ورودی نامعتبر | استثنای اعتبارسنجی (جنبهٔ ۱۱) |
| وابستگی در دسترس نیست | استثنای وابستگی + (در صورت غیرحیاتی) ادامه |
| منابع تمام | رد درخواست با استثنا |
| shutdown دوبار | Idempotent؛ بار دوم no-op |

## رفتار هم‌زمانی

۱. این موتور باید thread-safe در معنای PHP (per-request) باشد.
۲. حالت مشترک باید محافظت‌شده باشد.
۳. در Profile Worker، باید reentrant باشد.

## رفتار در حالت بقا

در حالت بقا غیرفعال یا به حالت حداقلی کاهش می‌یابد. عملکردی که به این موتور وابسته است، در صف قرار می‌گیرد یا با fallback اجرا می‌شود.

## چک‌لیست پذیرش

- [ ] ماشین حالت رسم‌بندی شده.
- [ ] الگوریتم اصلی شبه‌کد دارد.
- [ ] حالت‌های مرزی پوشش داده شده.
- [ ] رفتار هم‌زمانی و بقا قطعی است.
