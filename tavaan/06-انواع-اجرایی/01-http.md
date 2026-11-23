# HTTP Runtime

## مسئولیت

پردازش درخواست وب از طریق FPM یا وب‌سرور.

## جریان

`bootstrap → boot → handle(request) → terminate`

## توضیح

در هر درخواست، Kernel یک بار بوت می‌شود (یا از بوت قبلی در FPM استفاده می‌کند)، درخواست از میان‌افزارها عبور می‌کند، به Router می‌رسد، به Controller می‌رود، پاسخ ساخته و ارسال می‌شود، و سپس terminate چرخهٔ حیات موتورها را مدیریت می‌کند. در پروفایل shared، بدون Worker و بدون Preload دائمی کار می‌کند.

---

*مستندات Tavaan — نسخهٔ ۱.۰*


---

> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)
