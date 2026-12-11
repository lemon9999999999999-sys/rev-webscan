# تشريح الموقع: Bruno's

الرابط: https://bruno-simon.com/  
الفحص: 2026-12-11 18:53 · زمن التحميل 4.2s · ارتفاع الصفحة 900px · 546 عقدة DOM (19 ظاهرة)

> Bruno Simon's creative portfolio

## ١. الهوية والتقنية

اللغة `en` والاتجاه `ltr`. التقنيات المكتشفة: Google Fonts، GA/GTM

**الخطوط المحمّلة (@font-face):**

- Pally-Regular · 400 · url("../fonts/Pally-Regular.woff2") format("woff2"), url("../fonts/Pally-Regular
- Pally-Medium · 500 · url("../fonts/Pally-Medium.woff2") format("woff2"), url("../fonts/Pally-Medium.w
- Pally-Bold · 700 · url("../fonts/Pally-Bold.woff2") format("woff2"), url("../fonts/Pally-Bold.woff"

## ٢. الهيكل العام

المعالم: form: 2

| القسم | المقاس | من أعلى | الخلفية | التخطيط | النص |
| --- | --- | --- | --- | --- | --- |
| div .js-fonts-loader | 5×80 | 901 | — | block | — |
| div .game | 1440×900 | 0 | — | block | — |
| ↳ canvas .js-canvas | 1440×900 | 0 | — | inline | — |
| ↳ button .js-menu-trigger | 44×44 | 20 | — | block | — |
| ↳ button .js-map-trigger | 44×44 | 70 | — | block | — |

## ٣. نظام التصميم

### الألوان

الخلفية الأساسية `—` والنص الأساسي `#000000`.

| لون خلفية | مرّات |
| --- | --- |
| #ffffff | 3 |

| لون نص | مرّات |
| --- | --- |

### الطباعة

العائلة الأساسية: `Nunito, sans-serif`

العائلات المستعملة: 

سلّم المقاسات: 

الأوزان:  · ارتفاع السطر: 

### المسافات والحواف

الفجوات: 

الحشوات الشائعة: 

أنصاف الأقطار: 

عرض الحاويات المتكرّر: 1440px (4)

## ٤. المكوّنات

### الأزرار

| النص | المقاس | الخلفية | النص | الحواف | الحشوة | الخط | الإطار | الظل |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| — | 44×44 | شفاف | #000000 | 0px | 0px | 20px/400 | بلا | بلا |

## ٥. الحركات — التفصيل الكامل

ملخّص: 1 تعريف @keyframes · 1 قاعدة animation · 2 عنصر متحرّك حيّ · 36 قاعدة تفاعل · 3 تغيّر مرصود عند التمرير.

### الإطارات المفتاحية

**@keyframes map-player-animation**

```css
0% { transform: scale(1) }
20% { transform: scale(1.2) }
40% { transform: scale(1) }
60% { transform: scale(1.2) }
80% { transform: scale(1) }
```

### قواعد التشغيل

```css
.map .player.is-bouncing::after  →  1s ease 0.5s 1 normal none running map-player-animation
```

### العناصر المتحرّكة فعلياً

| العنصر | النص | animation | transition | transform |
| --- | --- | --- | --- | --- |
| div.button-inner | — | — | transform · 0.15s · ease | matrix(1, 0, 0, 1, 48, 0) |
| div.button-inner | — | — | transform · 0.15s · ease | matrix(1, 0, 0, 1, 48, 0) |

### قواعد :hover و :focus من الأنماط

```css
.input-filter-wandering .experience:active, .input-filter-intro .experience:acti { cursor: grabbing }
html:not(.is-mode-touch) .button:not(.is-disabled):hover { color: rgb(255, 255, 255); border-top-width: 1px; border-right-width: 1px; border-bottom-width: 1px; border-left-width: 1px; border-top-style: solid; border-right-style:  }
html:not(.is-mode-touch) .input-group .input-flag .flag-button:hover svg * { fill: rgb(204, 204, 204) }
html:not(.is-mode-touch) .input-group .input-flag .flag-select .close-mini:hover { opacity: 1 }
html:not(.is-mode-touch) .input-group .input-flag .flag-select .remove:hover { opacity: 1 }
html:not(.is-mode-touch) .input-group .input-flag .flag-select .choices .choice: { opacity: 1 }
html:not(.is-mode-touch) .modals .content .close:hover { opacity: 1 }
html:not(.is-mode-touch) .menu-trigger:hover .button-inner { transform: translate(-4px) }
html:not(.is-mode-touch) .menu-trigger:hover .button-inner::after { opacity: 0.8 }
html:not(.is-mode-touch) .menu-trigger:hover .button-inner .icon-container { opacity: 1 }
html:not(.is-mode-touch) .menu .navigation .item:hover .button-inner { transform: translateY(-4px) }
html:not(.is-mode-touch) .menu .navigation .item:hover .button-inner::after { opacity: 0.8 }
html:not(.is-mode-touch) .menu .navigation .item:hover .button-inner .icon-conta { opacity: 1 }
html:not(.is-mode-touch) .menu .close:hover .button-inner { transform: translateY(-4px) }
html:not(.is-mode-touch) .menu .close:hover .button-inner::after { opacity: 0.8 }
.tabs .tabs-navigation .tab.is-active .icon-container, html:not(.is-mode-touch)  { opacity: 0.7 }
.tabs .tabs-navigation .tab.is-active .label, html:not(.is-mode-touch) .tabs .ta { opacity: 1 }
html:not(.is-mode-touch) .menu .contents .achievements-content .rewards-containe { opacity: 0.75 }
html:not(.is-mode-touch) .menu .contents .achievements-content .rewards-containe { opacity: 1 }
html:not(.is-mode-touch) .notifications .notification:hover .bottom .open-icon { opacity: 1 }
```

### حركات التمرير — ما تغيّر أثناء النزول

| العنصر | السمة | قبل | بعد | عند y |
| --- | --- | --- | --- | --- |
| button.js-reward.reward | class | js-reward reward has-tooltip | js-reward reward is-active | 0 |
| div.js-flag-button.flag-button | class | js-flag-button flag-button | js-flag-button flag-button has-fla | 0 |
| div.fill | style | — | transform: scaleX(0.2); | 0 |

سلوك التمرير: `auto`

## ٦. الاستجابة

نقاط الكسر المعلنة:

- `only screen and (width <= 520px)`
- `only screen and (width <= 440px)`
- `only screen and (orientation: portrait)`
- `only screen and (width <= 870px)`
- `only screen and (width <= 360px)`
- `only screen and (height <= 620px)`
- `only screen and (height <= 540px)`
- `only screen and (width <= 1100px)`
- `only screen and (width <= 800px)`
- `only screen and (width<=520px)`
- `only screen and (width<=440px)`
- `only screen and (orientation:portrait)`
- `only screen and (width<=870px)`
- `only screen and (width<=360px)`
- `only screen and (height<=620px)`
- `only screen and (height<=540px)`
- `only screen and (width<=1100px)`
- `only screen and (width<=800px)`

| العرض | عرض الجسم | خط الأساس | التنقل ظاهر | زر القائمة | الشبكات |
| --- | --- | --- | --- | --- | --- |
| 1440px | 1440 | 20px | لا | لا | — |
| 1024px | 1024 | 20px | لا | لا | — |
| 834px | 834 | 20px | لا | لا | — |
| 390px | 390 | 16px | لا | لا | — |

## ٧. الوسائط

1 صورة ظاهرة · 7 SVG داخلي · 0 فيديو · 1 كانفاس · 0 إطار مضمّن · 0 خلفية صورية.

| البديل | المعروض | الأصلي | object-fit | الحواف | التحميل | المصدر |
| --- | --- | --- | --- | --- | --- | --- |
| — | 26×26 | 26×26 | fill | 0px | lazy | https://bruno-simon.com/ui/map.svg |

## ٨. المحتوى

**الأقسام:**

- Three.js
- Three.js Journey
- Devlogs
- Source code
- Musics
- Some more links

**أزرار الدعوة:** Interact · Unstuck · A · Toggles sound · Toggles some effects
                                                    High · Teleports you to the closest respawn
                                                    Respawn · Resets every object
                                                    Reset · Your browser is not compatible with WebGPU resulting in performance loss
                           

عدد الكلمات في الصفحة: 1

## ٩. اللقطات

![desktop_fold](shots/desktop_fold.png)

![desktop_full](shots/desktop_full.png)

![laptop_fold](shots/laptop_fold.png)

![tablet_fold](shots/tablet_fold.png)

![mobile_fold](shots/mobile_fold.png)

![mobile_full](shots/mobile_full.png)

## ١٠. خلاصة البناء

لإعادة إنتاج هذا الموقع ابدأ من: خلفية `—` ونص `#000000`، خط `—`، حاوية بعرض 1440px، حواف `—`، فجوة `—`، ونقاط كسر عند 520px، 440px، 870px، 360px، 620px. الحركة الغالبة هي map-player-animation.
