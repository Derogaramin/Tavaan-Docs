# ماتریس RACI توسعه‌یافته

> R = Responsible (مسئول اجرا)، A = Accountable (پاسخگو)، C = Consulted (مشاوره)، I = Informed (مطلع)

| فعالیت | AIO | CA | SG | CD | DA | SA | FA | TA | RA | CRIT |
|---|---|---|---|---|---|---|---|---|---|---|
| تعریف قرارداد | I | A | C | R | I | C | C | I | I | C |
| تعریف Domain | I | A | C | C | R | I | I | I | I | C |
| پیاده‌سازی هسته | I | A | I | C | I | C | I | I | R | C |
| پیاده‌سازی داده | I | A | I | C | C | I | I | I | R | C |
| پیاده‌سازی امنیت | I | A | I | C | I | R | I | C | C | C |
| پیاده‌سازی نمایش | I | A | I | C | I | C | R | C | C | C |
| پیاده‌سازی فارسی | I | A | C | C | I | C | C | I | R | C |
| تست | I | A | I | C | I | C | C | R | C | C |
| مستندسازی | I | A | C | C | C | C | C | C | R | C |
| عملیات | I | A | I | C | I | C | I | C | R | C |
| حل تعارض | A | R | C | C | C | C | C | C | C | C |
| ممیزی | R | A | C | I | I | C | C | C | C | R |
| دروازه نهایی | R | A | C | I | I | C | C | C | I | R |

ستون‌ها: AIO = AI Orchestrator، CA = Chief Architect، SG = Spec Guardian، CD = Contract Designer، DA = Domain Architect، SA = Security Architect، FA = Frontend Architect، TA = Test Architect، RA = Release/Admin، CRIT = Critics.

نکتهٔ کلیدی: در هیچ فعالیتی، یک نقش هم R و هم A نیست. تفکیک «مسئول اجرا» و «پاسخگو» تضمین می‌کند که کسی که کار را انجام می‌دهد، خودش تأیید نهایی ندهد. منتقدان (CRIT) در همهٔ فعالیت‌ها حداقل C هستند.

---

*مستندات Tavaan — نسخهٔ ۱.۰*

## الزامات و قواعد (نقش‌ها و گردش‌کار)

1. هر نقش باید مسئولیت، ورودی و خروجی صریح داشته باشد.
2. روابط نقش‌ها باید بدون هم‌پوشانی نامشخص باشد.
3. گردش‌کار ایجنت‌ها باید قطعی و قابل‌تکرار باشد.
4. هیچ تصمیمی خارج از مستندات گرفته نشود (اصل تصمیم‌صفر).

## چک‌لیست پذیرش

- [ ] نقش‌ها و مسئولیت‌ها فهرست شده.
- [ ] روابط مستند شده.
- [ ] گردش‌کار قطعی است.

## ارجاعات متقابل

مهارت‌ها (skills): [۲۱-مهارت‌ها](../21-مهارت‌ها/00-فهرست.md)


---

> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)
