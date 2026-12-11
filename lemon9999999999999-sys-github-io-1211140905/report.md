# تشريح الموقع: Mesh Atlas — معاينات ثلاثية الأبعاد تفاعلية للفرق الهندسية

الرابط: https://lemon9999999999999-sys.github.io/mesh-atlas/  
الفحص: 2026-12-11 14:13 · زمن التحميل 4.4s · ارتفاع الصفحة 49796px · 568 عقدة DOM (496 ظاهرة)

> Mesh Atlas يحوّل ملفات التصميم ثلاثية الأبعاد إلى معاينات تفاعلية تُفتح برابط في المتصفح، ليراجع الفريق القطعة دون برنامج CAD.

## ١. الهوية والتقنية

اللغة `ar` والاتجاه `rtl`. التقنيات المكتشفة: Google Fonts

## ٢. الهيكل العام

المعالم: header: 1، nav: 1، main: 1، section: 7، article: 13، footer: 1

| القسم | المقاس | من أعلى | الخلفية | التخطيط | النص |
| --- | --- | --- | --- | --- | --- |
| div .scroll-ruler | 14×900 | 0 | — | block | — |
| header#nav .nav | 1440×56 | 20 | — | row / center / normal / gap normal | Mesh Atlas الفكرة الفكرة الصيغ الصيغ كيف يعمل كي |
| ↳ div .nav__bar | 1312×56 | 20 | #fafafb @0.72 | row / space-between / center / gap norma | Mesh Atlas الفكرة الفكرة الصيغ الصيغ كيف يعمل كي |
| main | 1440×49500 | 0 | — | block | النموذج مكتمل والآن اجعله ( يدور يُقطَع يُقاس يُ |
| ↳ section#top .pin | 1440×6300 | 0 | — | block | النموذج مكتمل والآن اجعله ( يدور يُقطَع يُقاس يُ |
| ↳ section#idea .pin | 1440×8100 | 6300 | #1d1d1f | block | الفكرة ملف التصميم الهندسي لا يُفتح إلا في البرن |
| ↳ section#formats .pin | 1440×9000 | 14400 | — | block | الصيغ المدعومة عشر صيغ، معاينة واحدة 01 / 10 CAD |
| ↳ section#how .pin | 1440×9000 | 23400 | — | block | كيف يعمل 0 1 2 3 4 5 6 7 8 9 0 0 1 2 3 4 5 6 7 8 |
| ↳ section#integrations .pin | 1440×7200 | 32400 | #1d1d1f | block | التكامل مع أدوات الفريق المعاينة تصل إلى حيث يعم |
| ↳ section#pricing .pin | 1440×5400 | 39600 | — | block | الأسعار ابدأ مجاناً، وادفع حين يكبر الفريق شهريا |
| ↳ section#cta .pin | 1440×4500 | 45000 | #1d1d1f | block | ابدأ الآن ارفع ملفك الأول وشاهده ( يدور يُقاس يُ |
| footer .foot | 1440×296 | 49500 | #1d1d1f | block | Mesh Atlas معاينات ثلاثية الأبعاد تفاعلية لملفات |
| ↳ div .foot__grid | 1312×164 | 49556 | — | 486.391px 243.203px 243.203px 243.188px | Mesh Atlas معاينات ثلاثية الأبعاد تفاعلية لملفات |

## ٣. نظام التصميم

### الألوان

الخلفية الأساسية `#f5f5f7` والنص الأساسي `#1d1d1f`.

| لون خلفية | مرّات |
| --- | --- |
| #1d1d1f | 10 |
| #f5f5f7 | 8 |
| #ffffff | 8 |
| #ffffff @0.5 | 2 |
| #fafafb @0.72 | 1 |
| #1d1d1f @0.1 | 1 |
| #ffffff @0.06 | 1 |
| #ffffff @0.08 | 1 |

| لون نص | مرّات |
| --- | --- |
| #1d1d1f | 178 |
| #f5f5f7 | 124 |
| #6e6e73 | 51 |
| #98989d | 30 |
| #ffffff | 4 |
| #000000 | 1 |

الحدود: `#1d1d1f @0.1 1px solid` (39)، `#f5f5f7 @0.14 1px solid` (4)، `#1d1d1f @0.1 1px dashed` (3)، `#1d1d1f 1px solid` (1)، `#f5f5f7 @0.2 1px solid` (1)

**متغيّرات CSS المعلنة:**

| المتغيّر | القيمة |
| --- | --- |
| --bg | #f5f5f7 |
| --fg | #1d1d1f |
| --on-fg | #fff |
| --glass | rgba(255,255,255,.5) |
| --hairline | rgba(29,29,31,.1) |
| --fg-muted | #6e6e73 |
| --fg-soft | #98989d |
| --border | #e5e5ea |
| --track | #ededf0 |
| --field | #f0f0f2 |
| --tick | #d9d9d9 |
| --font | "Inter Tight","IBM Plex Sans Arabic","Noto Sans Arabic","Seg |
| --ease | cubic-bezier(.16,1,.3,1) |
| --fs-h2 | clamp(46px,6.94vw,100px) |
| --fs-h3 | clamp(32px,3.61vw,52px) |
| --pad | clamp(16px,4.5vw,64px) |

### الطباعة

العائلة الأساسية: `"Inter Tight", "IBM Plex Sans Arabic", "Noto Sans Arabic", "Segoe UI", system-ui, sans-serif`

العائلات المستعملة: `Inter Tight` (381)، `ui-monospace` (6)، `Times New Roman` (1)

سلّم المقاسات: 16px (157)، 15px (48)، 14px (46)، 60px (44)، 99.936px (21)، 18px (18)، 51.984px (17)، 136.8px (15)، 140px (13)، 388.8px (5)، 22px (2)، 37.44px (1)

الأوزان: 500 (367)، 600 (20)، 400 (1) · ارتفاع السطر: 17.6px، 15.4px، 76.8px، 20px، 107.931px

تباعد الأحرف: -7px (13)، -1.55952px (10)، -0.36px (2)، -0.44px (2)

| الوسم | النص | المقاس | الوزن | السطر | اللون | الخط |
| --- | --- | --- | --- | --- | --- | --- |
| h1 | النموذج مكتمل والآن اجعله ( يدور يُقطَع  | 99.936px | 500 | 107.931px | #1d1d1f | Inter Tight |
| h3 | بلا تثبيت | 51.984px | 500 | 57.1824px | #f5f5f7 | Inter Tight |
| h3 | بلا ترخيص للمراجع | 51.984px | 500 | 57.1824px | #f5f5f7 | Inter Tight |
| h3 | بلا نسخة ثانية | 51.984px | 500 | 57.1824px | #f5f5f7 | Inter Tight |
| h2 | ارفع الملف كما هو | 51.984px | 500 | 57.1824px | #1d1d1f | Inter Tight |
| h2 | نبني منه مشهداً خفيفاً | 51.984px | 500 | 57.1824px | #1d1d1f | Inter Tight |
| h2 | رابط واحد يفتح المعاينة | 51.984px | 500 | 57.1824px | #1d1d1f | Inter Tight |
| h2 | يراجع الفريق على القطعة نفسها | 51.984px | 500 | 57.1824px | #1d1d1f | Inter Tight |
| h3 | بطاقة فيها المجسّم ورابطه وزرّ للتعليق | 37.44px | 500 | 41.184px | #f5f5f7 | Inter Tight |

### المسافات والحواف

الفجوات: 10px (21)، 8px (9)، 20px (4)، 12px (4)، 24px (3)، 6px (2)، 28px (1)، 40px (1)

الحشوات الشائعة: `0px 12px`، `24px`، `0px 34.9776px`، `0px 47.88px`، `0px 2.1px`، `0px 28px`، `0px 64px`، `120px 64px 40px`

أنصاف الأقطار: 999px (49)، 26px (10)، 20px (2)

عرض الحاويات المتكرّر: 1440px (21)، 366px (19)، 316px (16)، 1312px (6)، 430px (2)، 313px (2)

## ٤. المكوّنات

### الأزرار

| النص | المقاس | الخلفية | النص | الحواف | الحشوة | الخط | الإطار | الظل |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| جرّب مجاناً | 125×40 | شفاف | #ffffff | 999px | 0px 18px | 16px/500 | بلا | بلا |
| اطّلع على الأسعار | 529×40 | شفاف | #1d1d1f | 999px | 0px 18px | 16px/500 | بلا | بلا |
| شهرياً | 65×35 | شفاف | #1d1d1f | 999px | 0px 16px | 15px/500 | بلا | بلا |
| ابدأ الآن | 366×52 | شفاف | #1d1d1f | 999px | 0px 28px | 16px/500 | 1px solid #1d1d1f @0.1 | بلا |
| جرّب الفريق 14 يوماً | 366×52 | شفاف | #ffffff | 999px | 0px 28px | 16px/500 | بلا | بلا |
| أنشئ حسابك المجاني | 210×52 | شفاف | #1d1d1f | 999px | 0px 28px | 16px/500 | بلا | بلا |
| احجز عرضاً لفريقك | 173×52 | شفاف | #f5f5f7 | 999px | 0px 28px | 16px/500 | 1px solid #f5f5f7 @0.14 | بلا |

### البطاقات

| النص | المقاس | الخلفية | النص | الحواف | الحشوة | الخط | الإطار | الظل |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| CAD محايد دقة كاملة STEP ا | 366×468 | #ffffff | #1d1d1f | 26px | 24px | 16px/500 | 1px solid #1d1d1f @0.1 | بلا |
| تصنيع 3MF حزمة الطباعة الح | 366×468 | شفاف | #1d1d1f | 26px | 24px | 16px/500 | 1px dashed #1d1d1f @0.1 | بلا |
| قريباً USD نعمل على دعمها. | 366×468 | #1d1d1f | #f5f5f7 | 26px | 24px | 16px/500 | 1px solid #1d1d1f | بلا |

### روابط التنقل

| النص | المقاس | الخلفية | النص | الحواف | الحشوة | الخط | الإطار | الظل |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Mesh Atlas | 118×24 | شفاف | #1d1d1f | 0px | 0px | 18px/600 | بلا | بلا |
| الفكرة الفكرة | 36×20 | شفاف | #1d1d1f | 0px | 0px | 16px/500 | بلا | بلا |
| جرّب مجاناً | 125×40 | شفاف | #ffffff | 999px | 0px 18px | 16px/500 | بلا | بلا |

### الشريط العلوي

`position: fixed` بارتفاع 56px، خلفية `شفافة`، ضبابية `بلا`، ظل `بلا`، z-index 100.

عناصره: Mesh Atlas · الفكرة
الفكرة · الصيغ
الصيغ · كيف يعمل
كيف يعمل · التكامل
التكامل · الأسعار
الأسعار · تسجيل الدخول
تسجيل الدخول · جرّب مجاناً

بعد التمرير: خلفية `rgba(0, 0, 0, 0)`، ارتفاع 56px، ظل `none`، تحويل `none` — الصفّ: `nav nav--hide`.

## ٥. الحركات — التفصيل الكامل

ملخّص: 2 تعريف @keyframes · 4 قاعدة animation · 46 عنصر متحرّك حيّ · 14 قاعدة تفاعل · 9 تغيّر مرصود عند التمرير.

### الإطارات المفتاحية

**@keyframes rise**

```css
0% { opacity: 0; transform: translateY(60%) }
100% { opacity: 1; transform: none }
```

**@keyframes marq**

```css
100% { transform: translateX(-50%) }
```

### قواعد التشغيل

```css
.ready .hero__title .w  →  rise 1.1s var(--ease) both
.marq__track  →  7s linear 0s infinite normal none running marq
.marq__track  →  auto ease 0s 1 normal none running none
.ready .hero__title .w  →  auto ease 0s 1 normal none running none
```

### العناصر المتحرّكة فعلياً

| العنصر | النص | animation | transition | transform |
| --- | --- | --- | --- | --- |
| i | — | — | — | matrix(1, 0, 0, 1, 0, 0) |
| div.nav__bar | Mesh Atlas الفكرة الفك | — | transform, background · 0.45s, 0.45s · cubic-bezier(0.16, 1,  | — |
| span | الفكرة | — | transform · 0.45s · cubic-bezier(0.16, 1,  | — |
| span | الفكرة | — | transform · 0.45s · cubic-bezier(0.16, 1,  | — |
| span | الصيغ | — | transform · 0.45s · cubic-bezier(0.16, 1,  | — |
| span | الصيغ | — | transform · 0.45s · cubic-bezier(0.16, 1,  | — |
| span | كيف يعمل | — | transform · 0.45s · cubic-bezier(0.16, 1,  | — |
| span | كيف يعمل | — | transform · 0.45s · cubic-bezier(0.16, 1,  | — |
| span | التكامل | — | transform · 0.45s · cubic-bezier(0.16, 1,  | — |
| span | التكامل | — | transform · 0.45s · cubic-bezier(0.16, 1,  | — |
| span | الأسعار | — | transform · 0.45s · cubic-bezier(0.16, 1,  | — |
| span | الأسعار | — | transform · 0.45s · cubic-bezier(0.16, 1,  | — |
| span | تسجيل الدخول | — | transform · 0.45s · cubic-bezier(0.16, 1,  | — |
| span | تسجيل الدخول | — | transform · 0.45s · cubic-bezier(0.16, 1,  | — |
| span.btn__skin | — | — | transform, background · 0.45s, 0.45s · cubic-bezier(0.16, 1,  | — |
| svg | — | — | transform · 0.45s · cubic-bezier(0.16, 1,  | — |
| h1.hero__title | النموذج مكتمل والآن اج | — | — | matrix(1, 0, 0, 1, 0, 0) |
| span.w | النموذج | rise · 1.1s · cubic-bezier(0.16, 1,  · تأخير 0s · 1 | — | matrix(1, 0, 0, 1, 0, 0) |
| span.w | مكتمل | rise · 1.1s · cubic-bezier(0.16, 1,  · تأخير 0s · 1 | — | matrix(1, 0, 0, 1, 0, 0) |
| span.w | والآن | rise · 1.1s · cubic-bezier(0.16, 1,  · تأخير 0s · 1 | — | matrix(1, 0, 0, 1, 0, 0) |
| span.w | اجعله | rise · 1.1s · cubic-bezier(0.16, 1,  · تأخير 0s · 1 | — | matrix(1, 0, 0, 1, 0, 0) |
| span.marq__track | يدور يُقطَع يُقاس يُشا | marq · 7s · linear · تأخير 0s · infinite | — | matrix(1, 0, 0, 1, -436.47, 0) |
| div.hero__caps | Mesh Atlas يحوّل ملفات | — | — | matrix(1, 0, 0, 1, 0, 0) |
| div.hero__scrollhint | مرّر للأسفل ↓ | — | — | matrix(1, 0, 0, 1, 0, 0) |
| span.w | ملف | — | — | matrix(1, 0, 0, 1, 0, 0) |
| span.w | التصميم | — | — | matrix(1, 0, 0, 1, 0, 0) |

### حركات جافاسكربت الجارية (Web Animations API)

| الحركة | الهدف | المدة | التسارع | الحالة |
| --- | --- | --- | --- | --- |
| rise | span.w | 1100 | linear | finished |
| rise | span.w | 1100 | linear | finished |
| rise | span.w | 1100 | linear | finished |
| rise | span.w | 1100 | linear | finished |
| marq | span.marq__track | 7000 | linear | running |
| marq | span.marq__track | 7000 | linear | running |

### قواعد :hover و :focus من الأنماط

```css
:focus-visible { outline-color: ; outline-style: ; outline-width: ; outline-offset: 2px }
a:hover .roll > span, button:hover .roll > span { transform: translateY(-100%) }
.btn--dark:hover .btn__skin { transform: scale(1.04); background-image: initial; background-position-x: initial; background-position-y: initial; background-size: initial; background-repeat: initial; b }
.btn--glass:hover .btn__skin { background-image: initial; background-position-x: initial; background-position-y: initial; background-size: initial; background-repeat: initial; background-attachment: in }
.dark .btn--glass:hover { color: rgb(29, 29, 31) }
.btn--light:hover .btn__skin { transform: scale(1.04); background-image: initial; background-position-x: initial; background-position-y: initial; background-size: initial; background-repeat: initial; b }
.btn:hover svg { transform: translateX(-4px) }
:focus-visible { outline:2px solid var(--fg);outline-offset:2px }
a:hover .roll>span,button:hover .roll>span { transform:translateY(-100%) }
.btn--dark:hover .btn__skin { transform:scale(1.04);background:#000 }
.btn--glass:hover .btn__skin { background:rgba(255,255,255,.85) }
.dark .btn--glass:hover { color:#1d1d1f }
.btn--light:hover .btn__skin { transform:scale(1.04);background:#fff }
.btn:hover svg { transform:translateX(-4px) }
```

### حركات التمرير — ما تغيّر أثناء النزول

| العنصر | السمة | قبل | بعد | عند y |
| --- | --- | --- | --- | --- |
| span.eyebrow | style | opacity: 0.211; transform: tra | opacity: 0.202; transform: transla | 14517 |
| h2.h2 | style | margin-top: 18px; opacity: 0.0 | margin-top: 18px; opacity: 0.086;  | 14517 |
| i | style | transform: translate3d(0px, 26 | transform: translate3d(0px, 266.6p | 14517 |
| header.nav | class | nav nav--hide | nav | 14510 |
| li.claim | style | opacity: 1; transform: transla | opacity: 0.811; transform: transla | 12908 |
| div.idea__stage2 | style | opacity: 1; transform: transla | opacity: 0.995; transform: transla | 11304 |
| img.idea__img | style | opacity: 1; transform: transla | opacity: 0.888; transform: transla | 11304 |
| p.idea__statement | style | margin-top: 28px; opacity: 0;  | margin-top: 28px; opacity: 0.46045 | 10423 |
| span.w | style | --i: 40; opacity: 1; | --i: 40; opacity: 0.83; | 9334 |

سلوك التمرير: `auto`

## ٦. الاستجابة

نقاط الكسر المعلنة:

- `(max-width: 1024px)`
- `(max-width: 640px)`
- `(prefers-reduced-motion: reduce)`
- `(max-width:1024px)`
- `(max-width:640px)`
- `(prefers-reduced-motion:reduce)`

| العرض | عرض الجسم | خط الأساس | التنقل ظاهر | زر القائمة | الشبكات |
| --- | --- | --- | --- | --- | --- |
| 1440px | 1440 | 16px | نعم | لا | 80px 592px 592px، 80px 592px 592px، 80px 592 |
| 1024px | 1024 | 16px | لا | لا | 80px 401.922px 401.922px، 80px 401.922px 401 |
| 834px | 834 | 16px | لا | لا | 80px 315.484px 315.484px، 80px 315.484px 315 |
| 390px | 390 | 16px | لا | لا | 354px، 354px، 354px، 354px |

## ٧. الوسائط

1 صورة ظاهرة · 4 SVG داخلي · 0 فيديو · 7 كانفاس · 0 إطار مضمّن · 0 خلفية صورية.

| البديل | المعروض | الأصلي | object-fit | الحواف | التحميل | المصدر |
| --- | --- | --- | --- | --- | --- | --- |
| — | 300×300 | 0×0 | fill | 0px | lazy | hub.io/mesh-atlas/assets/blueprint-bracket.svg |

## ٨. المحتوى

**العنوان الرئيسي:** النموذج
مكتمل
والآن اجعله
(
يدور
يُقطَع
يُقاس
يُشارَك
يدور
يُقطَع
يُقاس
يُشارَك
)

**التنقل:** Mesh Atlas · الفكرة
الفكرة · الصيغ
الصيغ · كيف يعمل
كيف يعمل · التكامل
التكامل · الأسعار
الأسعار · تسجيل الدخول
تسجيل الدخول · جرّب مجاناً

**الأقسام:**

- ثلاث مراجعات
بلا انتظار
- عشر صيغ،
معاينة واحدة
- ارفع الملف كما هو
- نبني منه مشهداً خفيفاً
- رابط واحد يفتح المعاينة
- يراجع الفريق على القطعة نفسها
- المعاينة تصل إلى
حيث يعمل الفريق
- ابدأ مجاناً،
وادفع حين يكبر الفريق
- ارفع ملفك الأول
وشاهده 
(
يدور
يُقاس
يُشارَك
يدور
يُقاس
يُشارَك
)

**أزرار الدعوة:** جرّب مجاناً · اطّلع على الأسعار · شهرياً · سنوياً
−20% · ابدأ الآن · جرّب الفريق 14 يوماً · تحدّث مع فريقنا · أنشئ حسابك المجاني · احجز عرضاً لفريقك

عدد الكلمات في الصفحة: 812

## ٩. اللقطات

![desktop_fold](shots/desktop_fold.png)

![desktop_full](shots/desktop_full.png)

![laptop_fold](shots/laptop_fold.png)

![tablet_fold](shots/tablet_fold.png)

![mobile_fold](shots/mobile_fold.png)

![mobile_full](shots/mobile_full.png)

## ١٠. خلاصة البناء

لإعادة إنتاج هذا الموقع ابدأ من: خلفية `#f5f5f7` ونص `#1d1d1f`، خط `Inter Tight`، حاوية بعرض 1440px، حواف `999px`، فجوة `10px`، ونقاط كسر عند 1024px، 640px، 1024px، 640px. الحركة الغالبة هي rise.
