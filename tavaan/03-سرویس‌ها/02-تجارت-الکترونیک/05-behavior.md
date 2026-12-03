# 5. رفتار و منطق — سرویس تجارت الکترونیک

> **شناسه:** DOC-SRV-E-COMMERCE-05 · **جزء:** سرویس تجارت الکترونیک (E-commerce Service) · **جنبه:** رفتار و منطق
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## هدف

رفتار، چرخهٔ عمر، الگوریتم و حالت‌های مرزی این سرویس را قطعی می‌کند تا هیچ رفتار تعریف‌نشده‌ای باقی نماند.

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

۱. این سرویس باید thread-safe در معنای PHP (per-request) باشد.
۲. حالت مشترک باید محافظت‌شده باشد.
۳. در Profile Worker، باید reentrant باشد.

## رفتار در حالت بقا

حیاتی برای خوانش سفارش/صورت‌حساب؛ غیرحیاتی برای ثبت سفارش جدید در حالت بقا (ثبت در صف و تأخیر).

## چک‌لیست پذیرش

- [ ] ماشین حالت رسم‌بندی شده.
- [ ] الگوریتم اصلی شبه‌کد دارد.
- [ ] حالت‌های مرزی پوشش داده شده.
- [ ] رفتار هم‌زمانی و بقا قطعی است.
