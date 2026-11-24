# Worker Runtime

## مسئولیت

مصرف صف در محیط‌هایی با فرایند دائمی (پروفایل full).

## جریان

`bootstrap → boot → loop(messages) → terminate`

## یادداشت

Worker تنها موتور لایهٔ ۳ خارج از Coordinatorهاست. انتساب آن: گروه `queue`، لایهٔ ۳، فاز ۶۶۰ (درون باند queue). دلیل لایهٔ ۳: مصرف بلندمدت صف نیاز به مدیریت چرخهٔ حیات مستقل دارد.

---

*مستندات Tavaan — نسخهٔ ۱.۰*


---

> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)
