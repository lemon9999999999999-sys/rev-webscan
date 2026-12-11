# تشريح الموقع: premotio — finished design into polished motion

الرابط: https://premotio.com/  
الفحص: 2026-12-11 13:41 · زمن التحميل 3.3s · ارتفاع الصفحة 50734px · 1669 عقدة DOM (573 ظاهرة)

> premotio turns finished design into polished motion without sending you into a video editor. Pick a preset, drop in your work and export a looping video.

## ١. الهوية والتقنية

اللغة `en` والاتجاه `ltr`. التقنيات المكتشفة: GA/GTM

سمات البيانات المرتبطة بالحركة: `data-reveal` `data-reveal-whole` `data-reveal-lead`

**الخطوط المحمّلة (@font-face):**

- "Inter Tight Fallback: BlinkMacSystemFont" ·  · local("BlinkMacSystemFont")
- "Inter Tight Fallback: Segoe UI" ·  · local("Segoe UI")
- "Inter Tight Fallback: Helvetica Neue" ·  · local("Helvetica Neue")
- "Inter Tight Fallback: Arial" ·  · local("Arial")
- "Inter Tight Fallback: Noto Sans" ·  · local("Noto Sans")
- "Loader Digits" · 500 · url("data:font/woff2;base64,d09GMgABAAAAAAZoAA8AAAAAC4AAAAYQAAMBBgAAAAAAAAAAAAAA
- "Inter Tight" · 100 900 · local("Inter Tight Variable"), url("/fonts/InterTight-Variable.woff2") format("w

## ٢. الهيكل العام

المعالم: header: 1، nav: 2، main: 1، section: 11، footer: 1

| القسم | المقاس | من أعلى | الخلفية | التخطيط | النص |
| --- | --- | --- | --- | --- | --- |
| div#__nuxt | 1440×50734 | 0 | — | block | Designed already Now make it move Premotio turns |
| ↳ header .app-nav | 1312×56 | 20 | — | block | — |
| ↳ div .scroll-ruler | 14×900 | 0 | — | block | — |
| ↳ main .home | 1440×50734 | 0 | — | block | Designed already Now make it move Premotio turns |

## ٣. نظام التصميم

### الألوان

الخلفية الأساسية `#f5f5f7` والنص الأساسي `#1d1d1f`.

| لون خلفية | مرّات |
| --- | --- |
| #ffffff | 5 |
| #ffffff @0.5 | 4 |
| #1d1d1f | 4 |
| #f5f5f7 | 3 |
| #000000 | 1 |

| لون نص | مرّات |
| --- | --- |
| #1d1d1f | 86 |
| #f5f5f7 | 50 |
| #ffffff | 13 |
| #6e6e73 | 8 |
| #98989d | 5 |
| #000000 | 1 |

الحدود: `#1d1d1f @0.1 1px solid` (19)، `#1d1d1f 1px solid` (1)

**متغيّرات CSS المعلنة:**

| المتغيّر | القيمة |
| --- | --- |
| --bg | #f5f5f7 |
| --bg-rgb | 245,245,247 |
| --fg | #1d1d1f |
| --fg-rgb | 29,29,31 |
| --on-fg | #ffffff |
| --on-fg-rgb | 255,255,255 |
| --on-media | var(--bg) |
| --glass | rgba(255, 255, 255, 0.5) |
| --glass-rgb | 255,255,255 |
| --hairline | rgba(29, 29, 31, 0.1) |
| --hairline-rgb | 29,29,31 |
| --logo | #000000 |
| --logo-rgb | 0,0,0 |
| --fg-muted | #6e6e73 |
| --fg-muted-rgb | 110,110,115 |
| --fg-secondary | rgba(29, 29, 31, 0.8) |
| --fg-secondary-rgb | 29,29,31 |
| --border | #e5e5ea |
| --border-rgb | 229,229,234 |
| --track | #ededf0 |
| --track-rgb | 237,237,240 |
| --field | #f0f0f2 |
| --field-rgb | 240,240,242 |
| --tick | #d9d9d9 |
| --tick-rgb | 217,217,217 |
| --scrim | rgba(0, 0, 0, 0.2) |

### الطباعة

العائلة الأساسية: `"Inter Tight", "Inter Tight Fallback: BlinkMacSystemFont", "Inter Tight Fallback: Segoe UI", "Inter Tight Fall`

العائلات المستعملة: `Inter Tight` (176)، `Loader Digits` (1)

سلّم المقاسات: 16px (125)، 15px (29)، 99.9999px (19)، 51.9999px (4)

الأوزان: 500 (117)، 600 (59)، 400 (1) · ارتفاع السطر: 16px، 17.6px، 15px، 99.9999px، 89.9999px

| الوسم | النص | المقاس | الوزن | السطر | اللون | الخط |
| --- | --- | --- | --- | --- | --- | --- |
| h2 | Try the whole editor before we ask for y | 99.9999px | 500 | 89.9999px | #1d1d1f | Inter Tight |
| h3 | Just try it | 51.9999px | 500 | 51.9999px | #1d1d1f | Inter Tight |
| h3 | Save your work | 51.9999px | 500 | 51.9999px | #1d1d1f | Inter Tight |
| h3 | Remove the limits | 51.9999px | 500 | 51.9999px | #1d1d1f | Inter Tight |
| h2 | Put your work in. See where it ( moves ) | 99.9999px | 500 | 89.9999px | #f5f5f7 | Inter Tight |

### المسافات والحواف

الفجوات: 9.99999px (12)، 7.99999px (7)، 36px (5)، 20px (4)، 16px (4)، 40px (3)، 28px (3)، 2px (2)

الحشوات الشائعة: `0px 28px`، `7.99999px 14px`، `28px`، `4px`، `2px 7.99999px`، `0px 25px 0px 0px`، `0px 7.99999px 0px 22px`، `32px 63.9999px 63.9999px`

أنصاف الأقطار: 999px (14)، 26px (5)، 20px (3)

**الظلال:**

- `rgba(29, 29, 31, 0.12) 0px 7.99999px 24px 0px` × 1

عرض الحاويات المتكرّر: 366px (18)، 1440px (12)، 1312px (5)، 879px (3)، 424px (3)، 318px (2)

## ٤. المكوّنات

### الأزرار

| النص | المقاس | الخلفية | النص | الحواف | الحشوة | الخط | الإطار | الظل |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Monthly | 82×35 | شفاف | #1d1d1f | 999px | 7.99999px 14px | 15px/500 | بلا | بلا |
| Open premotio | 185×52 | شفاف | #1d1d1f | 999px | 0px | 16px/500 | بلا | بلا |
| — | 185×52 | #ffffff @0.5 | #1d1d1f | 26px | 0px | 16px/500 | 1px solid #1d1d1f @0.1 | بلا |
| Open premotio | 185×52 | شفاف | #1d1d1f | 0px | 0px 28px | 16px/500 | بلا | بلا |
| Open premotio | 129×16 | شفاف | #1d1d1f | 0px | 0px | 16px/500 | بلا | بلا |
| — | 14×15 | شفاف | #1d1d1f | 0px | 0px | 15px/500 | بلا | بلا |
| Go Pro | 127×52 | شفاف | #ffffff | 999px | 0px | 16px/500 | بلا | بلا |
| — | 127×52 | #1d1d1f | #ffffff | 26px | 0px | 16px/500 | بلا | بلا |

### البطاقات

| النص | المقاس | الخلفية | النص | الحواف | الحشوة | الخط | الإطار | الظل |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Guest Just try it $0 $ 0 1 | 424×681 | #ffffff | #1d1d1f | 20px | 28px | 16px/600 | 1px solid #1d1d1f @0.1 | بلا |
| Pro Remove the limits $15  | 424×681 | #ffffff | #1d1d1f | 20px | 28px | 16px/600 | 1px solid #1d1d1f | بلا |

### روابط التنقل

| النص | المقاس | الخلفية | النص | الحواف | الحشوة | الخط | الإطار | الظل |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Library | 49×16 | شفاف | #f5f5f7 | 0px | 0px | 16px/500 | بلا | بلا |

### الشريط العلوي

`position: fixed` بارتفاع 56px، خلفية `شفافة`، ضبابية `بلا`، ظل `بلا`، z-index 100.

بعد التمرير: خلفية `rgba(0, 0, 0, 0)`، ارتفاع 56px، ظل `none`، تحويل `none` — الصفّ: `app-nav`.

## ٥. الحركات — التفصيل الكامل

ملخّص: 8 تعريف @keyframes · 11 قاعدة animation · 46 عنصر متحرّك حيّ · 16 قاعدة تفاعل · 3 تغيّر مرصود عند التمرير.

### الإطارات المفتاحية

**@keyframes hero-marquee-321f34ea**

```css
100% { transform: translate(-50%) }
```

**@keyframes agents-bob-de13d765**

```css
0% { translate: 0 calc(var(--bob)*-1) }
100% { translate: 0 var(--bob) }
```

**@keyframes agents-blink-de13d765**

```css
50% { opacity: 0 }
```

**@keyframes start-marquee-edc3f623**

```css
100% { transform: translate(-50%) }
```

**@keyframes hero-marquee-321f34ea**

```css
100% { transform: translate(-50%) }
```

**@keyframes agents-bob-de13d765**

```css
0% { translate: 0 calc(var(--bob)*-1) }
100% { translate: 0 var(--bob) }
```

**@keyframes agents-blink-de13d765**

```css
50% { opacity: 0 }
```

**@keyframes start-marquee-edc3f623**

```css
100% { transform: translate(-50%) }
```

### قواعد التشغيل

```css
.hero__marquee-track[data-v-321f34ea]  →  3s linear 0s infinite normal none running hero-marquee-321f34ea
.hero__marquee-track[data-v-321f34ea]  →  auto ease 0s 1 normal none running none
.agents__caption[data-v-de13d765]  →  2.8s ease-in-out 0s infinite alternate none running agents-bob-de13d765
.agents__caption[data-v-de13d765]  →  auto ease 0s 1 normal none running none
.agents__caret[data-v-de13d765]  →  1.06s step-end 0s infinite normal none running agents-blink-de13d765
.agents__caret[data-v-de13d765]  →  auto ease 0s 1 normal none running none
.start__marquee-track[data-v-edc3f623]  →  3s linear 0s infinite normal none running start-marquee-edc3f623
.start__marquee-track[data-v-edc3f623]  →  auto ease 0s 1 normal none running none
.hero__marquee-track[data-v-321f34ea]  →  white-space:nowrap;will-change:transform;animation:3s linear infinite hero-marquee-321f34ea;
.agents__caption[data-v-de13d765]  →  will-change:transform;font-family:var(--font-sans);font-weight:500;font-size:var(--font-size-paragraph);line-height:var(
.start__marquee-track[data-v-edc3f623]  →  white-space:nowrap;will-change:transform;animation:3s linear infinite start-marquee-edc3f623;
```

### العناصر المتحرّكة فعلياً

| العنصر | النص | animation | transition | transform |
| --- | --- | --- | --- | --- |
| div.app-loader__mark.is-drawn | — | — | — | matrix(1, 0, 0, 1, -381.564, - |
| span.app-loader__digit | 1 | — | — | matrix(1, 0, 0, 1.3, 0, -20.25 |
| span.app-loader__digit | 0 | — | — | matrix(1, 0, 0, 1.3, 0, -20.25 |
| span.app-loader__digit | 0 | — | — | matrix(1, 0, 0, 1.3, 0, -20.25 |
| div.app-nav__bar | — | — | transform · 0.45s · cubic-bezier(0.16, 1,  | — |
| div.story__stage.is-told | Designed already Now m | — | — | matrix(1, 0, 0, 1, 0, 0) |
| span.price-roll__strip | 0 1 2 3 4 5 6 7 8 9 0 | — | — | matrix(1, 0, 0, 1, 0, 0) |
| span.app-button__skin | — | — | — | matrix(1, 0, 0, 1, 0, 0) |
| span.price-roll__strip | 0 1 2 3 4 5 6 7 8 9 0 | — | — | matrix(1, 0, 0, 1, 0, 0) |
| span.app-button__skin | — | — | — | matrix(1, 0, 0, 1, 0, 0) |
| span.price-roll__strip | 0 1 2 3 4 5 6 7 8 9 0 | — | — | matrix(1, 0, 0, 1, 0, -99.9999 |
| span.price-roll__strip | 0 1 2 3 4 5 6 7 8 9 0 | — | — | matrix(1, 0, 0, 1, 0, -500) |
| span.app-button__skin | — | — | — | matrix(1, 0, 0, 1, 0, 0) |
| span.start__marquee-track | moves | start-marquee-edc3f623 · 3s · linear · تأخير 0s · infinite | — | matrix(1, 0, 0, 1, -98.7688, 0 |
| span.app-button__skin | — | — | — | matrix(1, 0, 0, 1, 0, 0) |
| span.app-button__skin | — | — | — | matrix(1, 0, 0, 1, 0, 0) |
| span.app-link__char | — | — | — | matrix(1, 0, 0, 1, 0, 0) |
| span.app-link__char | — | — | — | matrix(1, 0, 0, 1, 0, 0) |
| span.app-link__char | — | — | — | matrix(1, 0, 0, 1, 0, 0) |
| span.app-link__char | — | — | — | matrix(1, 0, 0, 1, 0, 0) |
| span.app-link__char | — | — | — | matrix(1, 0, 0, 1, 0, 0) |
| span.app-link__char | — | — | — | matrix(1, 0, 0, 1, 0, 0) |
| span.app-link__char | — | — | — | matrix(1, 0, 0, 1, 0, 0) |
| span.app-link__char | — | — | — | matrix(1, 0, 0, 1.3, 0, 21.6) |
| span.app-link__char | — | — | — | matrix(1, 0, 0, 1.3, 0, 21.6) |
| span.app-link__char | — | — | — | matrix(1, 0, 0, 1.3, 0, 21.6) |

### حركات جافاسكربت الجارية (Web Animations API)

| الحركة | الهدف | المدة | التسارع | الحالة |
| --- | --- | --- | --- | --- |
| hero-marquee-321f34ea | span.hero__marquee-track | 3000 | linear | running |
| agents-bob-de13d765 | span.agents__caption--0 | 2800 | linear | running |
| agents-bob-de13d765 | span.agents__caption--1 | 3300 | linear | running |
| agents-bob-de13d765 | span.agents__caption--2 | 3000 | linear | running |
| agents-blink-de13d765 | span.agents__caret | 1060 | linear | paused |
| start-marquee-edc3f623 | span.start__marquee-track | 3000 | linear | paused |

### قواعد :hover و :focus من الأنماط

```css
a, a:focus, button, div, h1, h2, h3, h4, h5, h6, input, select, span, textarea { outline-color: currentcolor }
[tabindex="-1"]:focus { outline-color: initial; outline-style: none; outline-width: initial }
.app-link[data-v-50f980ac]:focus-visible { outline-offset: 0.25rem; outline-color: initial; outline-style: solid; outline-width: 2px }
.app-button[data-v-db62c44e]:focus-visible { outline-color: ; outline-style: ; outline-width: ; outline-offset: 2px }
.app-menu-button[data-v-48e754eb]:focus-visible { outline-color: ; outline-style: ; outline-width: ; outline-offset: 2px }
:is(.app-nav--active .app-nav__bar[data-v-a799f99b], .app-nav--coming .app-nav__ { transform: none }
.app-switch__option[data-v-a8df1068]:focus-visible { outline-color: ; outline-style: ; outline-width: ; outline-offset: 0.125rem }
.pricing__refund[data-v-26c880b4]:focus-visible { outline-color: ; outline-style: ; outline-width: ; outline-offset: 0.125rem }
a,a:focus,button,div,h1,h2,h3,h4,h5,h6,input,select,span,textarea { outline-color:currentColor }
[tabindex="-1"]:focus { outline:none }
.app-link[data-v-50f980ac]:focus-visible { outline-offset:.25rem;outline:2px solid }
.app-button[data-v-db62c44e]:focus-visible { outline:2px solid var(--fg);outline-offset:2px }
.app-menu-button[data-v-48e754eb]:focus-visible { outline:2px solid var(--fg);outline-offset:2px }
:is(.app-nav--active .app-nav__bar[data-v-a799f99b],.app-nav--coming .app-nav__bar[data-v- { transform:none }
.app-switch__option[data-v-a8df1068]:focus-visible { outline:2px solid var(--fg);outline-offset:.125rem }
.pricing__refund[data-v-26c880b4]:focus-visible { outline:2px solid var(--fg);outline-offset:.125rem }
```

### حركات التمرير — ما تغيّر أثناء النزول

| العنصر | السمة | قبل | بعد | عند y |
| --- | --- | --- | --- | --- |
| div.reveal-line | style | position: relative; display: b | position: relative; display: block | 462 |
| div.reveal-char | style | position: relative; display: i | position: relative; display: inlin | 462 |
| span.hero__marquee | style | translate: none; rotate: none; | translate: none; rotate: none; sca | 462 |

سلوك التمرير: `auto`

## ٦. الاستجابة

نقاط الكسر المعلنة:

- `(width <= 1024px)`
- `(width <= 640px) and (aspect-ratio <= 1 / 1)`
- `(width <= 640px)`
- `(width < 390px)`
- `(prefers-reduced-motion: reduce)`
- `(aspect-ratio > 1 / 1), (width > 640px)`
- `(width<=1024px)`
- `(width<=640px) and (aspect-ratio<=1)`
- `(width<=640px)`
- `(width<390px)`
- `(prefers-reduced-motion:reduce)`
- `(aspect-ratio>1),(width>640px)`
- `(width>=1100px) and (hover:hover) and (pointer:fine) and (prefers-reduced-motion:no-preference)`
- `(width<=1024px) and (height>=608px),(width<=640px) and (aspect-ratio<=1)`
- `(width>640px) and (width<=1024px) and (height<608px)`
- `(width<800px),(width<=1024px) and (height<600px)`
- `(width<=1024px) and (height<948px)`
- `(width<=768px)`

| العرض | عرض الجسم | خط الأساس | التنقل ظاهر | زر القائمة | الشبكات |
| --- | --- | --- | --- | --- | --- |
| 1440px | 1440 | 16px | نعم | نعم | 291.344px 52.6875px، 273.359px 70.6719px، 28 |
| 1024px | 1024 | 16px | لا | نعم | 291.25px 52.75px، 273.25px 70.75px، 281.5px  |
| 834px | 834 | 16px | لا | نعم | 291.25px 52.75px، 273.25px 70.75px، 281.5px  |
| 390px | 390 | 16px | لا | نعم | 289.25px 52.75px، 271.25px 70.75px، 279.5px  |

## ٧. الوسائط

2 صورة ظاهرة · 1 SVG داخلي · 0 فيديو · 6 كانفاس · 0 إطار مضمّن · 0 خلفية صورية.

| البديل | المعروض | الأصلي | object-fit | الحواف | التحميل | المصدر |
| --- | --- | --- | --- | --- | --- | --- |
| — | 825×900 | 816×760 | cover | 0px | lazy | https://premotio.com/library/wall.webp |
| premotio | 952×228 | 77×18 | fill | 0px | auto | emotio.com/_nuxt/wordmark-on-dark.Bh-0pk6H.svg |

## ٨. المحتوى

**العنوان الرئيسي:** 

**التنقل:** Library · How it works · MCP · Pricing · Contact · X / Twitter · Instagram · Terms · Privacy · Cookies · Refunds · Template license · Acceptable use

**الأقسام:**

- Preset categories
- Make it your own in the editor
- Try the whole editor before we ask for your email
- Put your work in. See where it (
moves
)

**أزرار الدعوة:** Carousels · Rings · Grids · Rolls · Fields · Reveals · Trails · Swap the media
Drop in your pictures or clips. The movement stays as it is. · Add type
Titles or a logo in any of 1,900+ fonts, animated in and out. · Change the background
A solid fill, a gradient or your own picture behind the cards. · Stack shots
Chain presets into one film, joined by ten kinds of transition. · Monthly · Yearly
−33

عدد الكلمات في الصفحة: 509

## ٩. اللقطات

![desktop_fold](shots/desktop_fold.png)

![desktop_full](shots/desktop_full.png)

![laptop_fold](shots/laptop_fold.png)

![tablet_fold](shots/tablet_fold.png)

![mobile_fold](shots/mobile_fold.png)

![mobile_full](shots/mobile_full.png)

## ١٠. خلاصة البناء

لإعادة إنتاج هذا الموقع ابدأ من: خلفية `#f5f5f7` ونص `#1d1d1f`، خط `Inter Tight`، حاوية بعرض 366px، حواف `999px`، فجوة `9.99999px`، ونقاط كسر عند 1024px، 640px، 640px، 390px، 640px. الحركة الغالبة هي hero-marquee-321f34ea.
