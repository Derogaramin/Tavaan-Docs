# هماهنگ‌کنندهٔ Runtime (Runtime Coordinator)

> موتور 51 · گروه orchestration · لایهٔ ۳ · فاز 960

## مسئولیت

مدیریت Runtimeهای فعال (HTTP/CLI/Worker)، انتخاب و چرخهٔ حیات.

## قرارداد

`Coordinator\\RuntimeCoordinatorContract` با متدهای کلیدی: `detect, select, boot, handle, terminate, list`.

## معماری‌های ترکیبی که هماهند می‌کند

این Coordinator یک بُعد تخصصی از هماهنگی را مدیریت می‌کند (نقش/رویداد/سرویس/مانیفست/منابع/Runtime) و خود تحت Architecture Coordinator است.

## قواعد

- بدون منطق کسب‌وکار.
- نقض قوانین با خطای صریح گزارش می‌شود.
- خود قابل جایگزینی فقط با ADR (در صورت fixed).

---

*مستندات Tavaan — نسخهٔ ۱.۰*


---

> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)
