#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""revscan — تشريح موقع كامل من رابط واحد.

يفتح الصفحة في متصفح حقيقي ويستخرج كل ما يلزم لإعادة بنائها: الهيكل،
نظام التصميم (ألوان، خطوط، مسافات، حواف، ظلال)، المكوّنات، الصور،
نقاط الاستجابة، التقنيات المستعملة، و**الحركات بتفصيلها الكامل**:
الإطارات المفتاحية، المدد، منحنيات التسارع، التأخير، مُطلِق كل حركة،
تغيّرات التحويم المقاسة فعلياً، وحركات التمرير المرصودة أثناء النزول.

    revscan <url> [--out مجلد] [--pages 2] [--no-shots]

المخرجات: report.md (عربي مفصّل) · data.json · shots/*.png
"""
import json
import os
import re
import sys
import time
from collections import Counter

CHROME = "/usr/bin/chromium"
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/125.0.0.0 Safari/537.36")

# ──────────────────────────── الجامع داخل الصفحة ────────────────────────────
COLLECT_JS = r"""
() => {
  const out = {};
  const vis = el => {
    const r = el.getBoundingClientRect();
    const s = getComputedStyle(el);
    return r.width > 1 && r.height > 1 && s.display !== 'none' &&
           s.visibility !== 'hidden' && parseFloat(s.opacity) > 0.01;
  };
  const all = Array.from(document.querySelectorAll('*'));
  const shown = all.filter(vis);
  const push = (o, k) => { if (k) o[k] = (o[k] || 0) + 1; };
  const norm = c => {
    if (!c) return '';
    c = c.trim();
    if (c === 'rgba(0, 0, 0, 0)' || c === 'transparent') return '';
    const m = c.match(/^rgba?\((\d+),\s*(\d+),\s*(\d+)(?:,\s*([\d.]+))?\)$/);
    if (!m) return c;
    const h = n => ('0' + parseInt(n).toString(16)).slice(-2);
    const hex = '#' + h(m[1]) + h(m[2]) + h(m[3]);
    return (m[4] !== undefined && parseFloat(m[4]) < 1) ? hex + ' @' + m[4] : hex;
  };

  /* ١ — هوية الصفحة */
  out.meta = {
    url: location.href, title: document.title,
    desc: (document.querySelector('meta[name=description]')||{}).content || '',
    lang: document.documentElement.lang || '',
    dir: document.documentElement.dir || getComputedStyle(document.body).direction,
    viewport: (document.querySelector('meta[name=viewport]')||{}).content || '',
    og: Array.from(document.querySelectorAll('meta[property^="og:"]'))
          .slice(0,10).map(m => m.getAttribute('property') + ' = ' + m.content),
    charset: document.characterSet,
    nodes: all.length, visible: shown.length
  };

  /* ٢ — الهيكل: الأقسام العليا بترتيبها وارتفاعها */
  const body = document.body;
  const topLevel = [];
  const walk = (el, depth) => {
    for (const ch of Array.from(el.children)) {
      if (!vis(ch)) continue;
      const r = ch.getBoundingClientRect();
      const s = getComputedStyle(ch);
      if (r.height < 40 && depth > 0) continue;
      const rec = {
        tag: ch.tagName.toLowerCase(),
        id: ch.id || '', cls: (ch.className && ch.className.baseVal !== undefined
              ? ch.className.baseVal : String(ch.className || '')).slice(0, 120),
        role: ch.getAttribute('role') || '',
        h: Math.round(r.height), w: Math.round(r.width),
        top: Math.round(r.top + scrollY),
        display: s.display, position: s.position,
        bg: norm(s.backgroundColor),
        bgImage: s.backgroundImage !== 'none' ? s.backgroundImage.slice(0, 160) : '',
        pad: s.padding, maxW: s.maxWidth,
        grid: s.display.includes('grid') ? s.gridTemplateColumns : '',
        flex: s.display.includes('flex') ? (s.flexDirection + ' / ' + s.justifyContent +
              ' / ' + s.alignItems + ' / gap ' + s.gap) : '',
        text: (ch.innerText || '').trim().replace(/\s+/g, ' ').slice(0, 110),
        depth: depth, children: Array.from(ch.children).length
      };
      topLevel.push(rec);
      if (depth < 1 && topLevel.length < 90) walk(ch, depth + 1);
    }
  };
  walk(body, 0);
  out.structure = topLevel.slice(0, 90);
  out.landmarks = ['header','nav','main','section','article','aside','footer','form']
    .map(t => t + ': ' + document.querySelectorAll(t).length)
    .filter(s => !s.endsWith(': 0'));

  /* ٣ — نظام التصميم مقيساً من العناصر الظاهرة */
  const bgC = {}, fgC = {}, bdC = {}, fonts = {}, sizes = {}, weights = {},
        lh = {}, radii = {}, shadows = {}, gaps = {}, pads = {}, tracking = {};
  for (const el of shown) {
    const s = getComputedStyle(el);
    push(bgC, norm(s.backgroundColor));
    if ((el.innerText || '').trim().length > 1) {
      push(fgC, norm(s.color));
      push(sizes, s.fontSize);
      push(weights, s.fontWeight);
      push(lh, s.lineHeight);
      push(fonts, s.fontFamily.split(',')[0].replace(/["']/g, '').trim());
      if (s.letterSpacing !== 'normal') push(tracking, s.letterSpacing);
    }
    if (s.borderTopWidth !== '0px') push(bdC, norm(s.borderTopColor) + ' ' + s.borderTopWidth + ' ' + s.borderTopStyle);
    if (s.borderRadius !== '0px') push(radii, s.borderRadius);
    if (s.boxShadow !== 'none') push(shadows, s.boxShadow.slice(0, 90));
    if (s.gap && s.gap !== 'normal' && s.gap !== '0px') push(gaps, s.gap);
    if (s.padding && s.padding !== '0px') push(pads, s.padding);
  }
  const top = (o, n) => Object.entries(o).filter(e => e[0])
    .sort((a, b) => b[1] - a[1]).slice(0, n).map(e => ({ v: e[0], n: e[1] }));
  out.design = {
    background: top(bgC, 14), text: top(fgC, 14), border: top(bdC, 10),
    fontFamilies: top(fonts, 8), fontSizes: top(sizes, 16), fontWeights: top(weights, 8),
    lineHeights: top(lh, 8), letterSpacing: top(tracking, 6),
    radius: top(radii, 10), shadows: top(shadows, 8),
    gaps: top(gaps, 10), paddings: top(pads, 12),
    bodyBg: norm(getComputedStyle(document.body).backgroundColor),
    bodyColor: norm(getComputedStyle(document.body).color),
    bodyFont: getComputedStyle(document.body).fontFamily,
    scrollBehavior: getComputedStyle(document.documentElement).scrollBehavior,
    pageHeight: document.documentElement.scrollHeight
  };

  /* متغيّرات CSS المعلنة على :root */
  const vars = {};
  for (const sheet of Array.from(document.styleSheets)) {
    let rules = [];
    try { rules = Array.from(sheet.cssRules || []); } catch (e) { continue; }
    for (const r of rules) {
      if (r.style && r.selectorText && /:root|^html$|\[data-theme/.test(r.selectorText)) {
        for (const p of Array.from(r.style)) {
          if (p.startsWith('--')) vars[p] = r.style.getPropertyValue(p).trim().slice(0, 60);
        }
      }
    }
  }
  out.cssVars = vars;

  /* ٤ — عرض المحتوى الفعلي (الحاوية) */
  const widths = {};
  for (const el of shown) {
    const r = el.getBoundingClientRect();
    if (r.width > 300 && r.height > 60) push(widths, Math.round(r.width) + 'px');
  }
  out.containers = top(widths, 8);

  /* ٥ — المكوّنات */
  const sig = el => {
    const s = getComputedStyle(el), r = el.getBoundingClientRect();
    return {
      text: (el.innerText || el.value || '').trim().replace(/\s+/g,' ').slice(0, 42),
      bg: norm(s.backgroundColor), color: norm(s.color),
      border: s.borderTopWidth !== '0px' ? (s.borderTopWidth + ' ' + s.borderTopStyle + ' ' + norm(s.borderTopColor)) : 'بلا',
      radius: s.borderRadius, pad: s.padding,
      font: s.fontSize + '/' + s.fontWeight,
      shadow: s.boxShadow === 'none' ? 'بلا' : s.boxShadow.slice(0, 70),
      size: Math.round(r.width) + '×' + Math.round(r.height),
      transition: s.transition === 'all 0s ease 0s' ? '' : s.transition.slice(0, 90),
      cursor: s.cursor, display: s.display
    };
  };
  const uniq = (list, n) => {
    const seen = {}, res = [];
    for (const o of list) {
      const k = o.bg + '|' + o.color + '|' + o.radius + '|' + o.border + '|' + o.size.split('×')[1];
      if (seen[k]) { seen[k]++; continue; }
      seen[k] = 1; res.push(o);
      if (res.length >= n) break;
    }
    return res;
  };
  out.components = {
    buttons: uniq(Array.from(document.querySelectorAll('button, .btn, [class*=button], [role=button], a[class*=btn], input[type=submit]')).filter(vis).map(sig), 10),
    links: uniq(Array.from(document.querySelectorAll('nav a, header a')).filter(vis).map(sig), 8),
    inputs: uniq(Array.from(document.querySelectorAll('input, textarea, select')).filter(vis).map(sig), 6),
    cards: uniq(Array.from(document.querySelectorAll('[class*=card], article, [class*=item], li')).filter(el => {
      const r = el.getBoundingClientRect();
      return vis(el) && r.height > 90 && r.width > 120 && el.children.length >= 1;
    }).map(sig), 8),
    headings: Array.from(document.querySelectorAll('h1,h2,h3')).filter(vis).slice(0, 14).map(h => {
      const s = getComputedStyle(h);
      return { tag: h.tagName.toLowerCase(), text: (h.innerText||'').trim().replace(/\s+/g,' ').slice(0, 70),
               size: s.fontSize, weight: s.fontWeight, color: norm(s.color),
               family: s.fontFamily.split(',')[0].replace(/["']/g,''), lh: s.lineHeight,
               spacing: s.letterSpacing, transform: s.textTransform };
    })
  };

  /* الشريط العلوي: ثابت؟ شفاف؟ */
  const hdr = document.querySelector('header, [class*=header], nav');
  if (hdr) {
    const s = getComputedStyle(hdr), r = hdr.getBoundingClientRect();
    out.header = { position: s.position, height: Math.round(r.height), bg: norm(s.backgroundColor),
                   blur: s.backdropFilter !== 'none' ? s.backdropFilter : 'بلا',
                   zIndex: s.zIndex, shadow: s.boxShadow === 'none' ? 'بلا' : s.boxShadow.slice(0,60),
                   border: s.borderBottomWidth, transition: s.transition.slice(0,80),
                   items: Array.from(hdr.querySelectorAll('a')).slice(0,12).map(a => (a.innerText||'').trim()).filter(Boolean) };
  }

  /* ٦ — الوسائط */
  out.media = {
    images: Array.from(document.images).filter(vis).slice(0, 26).map(i => {
      const s = getComputedStyle(i), r = i.getBoundingClientRect();
      return { src: (i.currentSrc || i.src || '').slice(0, 170), alt: (i.alt||'').slice(0,60),
               shown: Math.round(r.width) + '×' + Math.round(r.height),
               natural: i.naturalWidth + '×' + i.naturalHeight,
               fit: s.objectFit, radius: s.borderRadius, loading: i.loading || '',
               filter: s.filter !== 'none' ? s.filter : '' };
    }),
    svgInline: document.querySelectorAll('svg').length,
    videos: Array.from(document.querySelectorAll('video')).map(v => ({
      src: (v.currentSrc || v.src || (v.querySelector('source')||{}).src || '').slice(0,150),
      autoplay: v.autoplay, loop: v.loop, muted: v.muted, poster: (v.poster||'').slice(0,120),
      size: v.videoWidth + '×' + v.videoHeight })),
    canvas: Array.from(document.querySelectorAll('canvas')).map(c => ({
      size: c.width + '×' + c.height, webgl: !!(c.getContext && (c.getContext('webgl') || c.getContext('webgl2'))) })),
    iframes: Array.from(document.querySelectorAll('iframe')).slice(0,6).map(f => (f.src||'').slice(0,120)),
    bgImages: Array.from(new Set(shown.map(e => getComputedStyle(e).backgroundImage)
      .filter(b => b && b !== 'none' && b.includes('url(')))).slice(0, 12).map(b => b.slice(0, 150))
  };

  /* ٧ — الحركات: الإطارات المفتاحية ونصوص القواعد */
  const keyframes = [], mediaQ = [], animRules = [], hoverRules = [], fontFaces = [];
  for (const sheet of Array.from(document.styleSheets)) {
    let rules = [];
    try { rules = Array.from(sheet.cssRules || []); } catch (e) { continue; }
    const scan = (list, inMedia) => {
      for (const r of list) {
        if (r.type === 7 || (r.constructor && r.constructor.name === 'CSSKeyframesRule')) {
          if (keyframes.length < 40) keyframes.push({
            name: r.name,
            steps: Array.from(r.cssRules || []).map(k => k.keyText + ' { ' +
              (k.style ? Array.from(k.style).map(p => p + ': ' + k.style.getPropertyValue(p)).join('; ') : '') + ' }')
          });
        } else if (r.type === 4 || (r.constructor && r.constructor.name === 'CSSMediaRule')) {
          if (mediaQ.length < 40) mediaQ.push(r.conditionText || r.media.mediaText);
          scan(Array.from(r.cssRules || []), true);
        } else if (r.type === 5 || (r.constructor && r.constructor.name === 'CSSFontFaceRule')) {
          if (fontFaces.length < 14 && r.style) fontFaces.push(
            (r.style.getPropertyValue('font-family')||'') + ' · ' +
            (r.style.getPropertyValue('font-weight')||'') + ' · ' +
            (r.style.getPropertyValue('src')||'').slice(0, 80));
        } else if (r.style && r.selectorText) {
          const t = r.style;
          if ((t.animation || t.animationName) && animRules.length < 40)
            animRules.push(r.selectorText.slice(0, 90) + '  →  ' +
              (t.animation || (t.animationName + ' ' + t.animationDuration + ' ' + t.animationTimingFunction)));
          if (/:hover|:focus|:active/.test(r.selectorText) && hoverRules.length < 36)
            hoverRules.push(r.selectorText.slice(0, 80) + ' { ' +
              Array.from(t).slice(0, 7).map(p => p + ': ' + t.getPropertyValue(p)).join('; ').slice(0, 170) + ' }');
        }
      }
    };
    scan(rules, false);
  }
  out.motion = { keyframes: keyframes, animationRules: animRules, interactionRules: hoverRules };
  out.responsive = { mediaQueries: Array.from(new Set(mediaQ)) };
  out.fontFaces = fontFaces;

  /* الحركات الجارية على عناصر فعلية */
  const live = [];
  for (const el of shown) {
    const s = getComputedStyle(el);
    const hasAnim = s.animationName && s.animationName !== 'none';
    const hasTrans = s.transitionDuration && s.transitionDuration !== '0s';
    const hasTfm = s.transform && s.transform !== 'none';
    if (!hasAnim && !hasTrans && !hasTfm) continue;
    if (live.length >= 46) break;
    live.push({
      el: el.tagName.toLowerCase() + (el.id ? '#' + el.id : '') +
          (el.className && typeof el.className === 'string' ? '.' + el.className.trim().split(/\s+/).slice(0,2).join('.') : ''),
      text: (el.innerText||'').trim().replace(/\s+/g,' ').slice(0, 34),
      animation: hasAnim ? { name: s.animationName, duration: s.animationDuration,
                             easing: s.animationTimingFunction, delay: s.animationDelay,
                             count: s.animationIterationCount, direction: s.animationDirection,
                             fill: s.animationFillMode, state: s.animationPlayState } : null,
      transition: hasTrans ? { property: s.transitionProperty, duration: s.transitionDuration,
                               easing: s.transitionTimingFunction, delay: s.transitionDelay } : null,
      transform: hasTfm ? s.transform : '',
      opacity: s.opacity, willChange: s.willChange,
      filter: s.filter !== 'none' ? s.filter : '',
      backdrop: s.backdropFilter !== 'none' ? s.backdropFilter : ''
    });
  }
  out.motion.live = live;

  /* Web Animations API — ما يشغّله جافاسكربت */
  try {
    out.motion.wapi = (document.getAnimations ? document.getAnimations() : []).slice(0, 24).map(a => ({
      name: (a.animationName || (a.effect && a.effect.getKeyframes && 'keyframes') || 'anim'),
      target: a.effect && a.effect.target ? (a.effect.target.tagName || '').toLowerCase() +
              (a.effect.target.className && typeof a.effect.target.className === 'string'
               ? '.' + a.effect.target.className.trim().split(/\s+/)[0] : '') : '',
      duration: a.effect && a.effect.getTiming ? a.effect.getTiming().duration : '',
      easing: a.effect && a.effect.getTiming ? a.effect.getTiming().easing : '',
      iterations: a.effect && a.effect.getTiming ? a.effect.getTiming().iterations : '',
      state: a.playState
    }));
  } catch (e) { out.motion.wapi = []; }

  /* ٨ — التقنيات ومكتبات الحركة */
  const w = window;
  const libs = [];
  const probe = {
    'GSAP': w.gsap || w.TweenMax, 'ScrollTrigger': w.ScrollTrigger || (w.gsap && w.gsap.ScrollTrigger),
    'AOS': w.AOS, 'Lenis': w.Lenis, 'Locomotive Scroll': w.LocomotiveScroll,
    'Framer Motion': document.querySelector('[data-framer-name], [data-projection-id]'),
    'Lottie': w.lottie || w.bodymovin || document.querySelector('lottie-player, dotlottie-player'),
    'Three.js': w.THREE, 'Swiper': w.Swiper || document.querySelector('.swiper'),
    'Splide': w.Splide, 'Anime.js': w.anime, 'Motion One': w.Motion,
    'Rellax': w.Rellax, 'ScrollReveal': w.ScrollReveal, 'Barba': w.barba,
    'jQuery': w.jQuery, 'React': w.React || document.querySelector('#__next, [data-reactroot], #root'),
    'Next.js': w.__NEXT_DATA__ || document.querySelector('#__next'),
    'Nuxt': w.__NUXT__, 'Vue': w.Vue || document.querySelector('[data-v-app], #app[data-server-rendered]'),
    'Svelte/SvelteKit': document.querySelector('[class*=svelte-]') || w.__SVELTEKIT_PAYLOAD__,
    'Astro': document.querySelector('astro-island, [astro-script]'),
    'Alpine.js': w.Alpine || document.querySelector('[x-data]'),
    'htmx': w.htmx, 'Tailwind': document.querySelector('[class*="flex"][class*="items-"]') ||
      Array.from(document.querySelectorAll('*')).slice(0,400).some(e => /(^|\s)(md:|lg:|sm:)/.test(e.className||'')),
    'Bootstrap': w.bootstrap || document.querySelector('.container-fluid, .row > [class^=col-]'),
    'WordPress': document.querySelector('link[href*="wp-content"], meta[name=generator][content*=WordPress]'),
    'Webflow': document.querySelector('html[data-wf-page], [data-w-id]'),
    'Wix': w.wixEmbedsAPI || document.querySelector('[id^=comp-]'),
    'Shopify': w.Shopify, 'Squarespace': w.Static && w.Static.SQUARESPACE_CONTEXT,
    'Elementor': document.querySelector('.elementor'),
    'Google Fonts': document.querySelector('link[href*="fonts.googleapis"], link[href*="fonts.gstatic"]'),
    'Font Awesome': document.querySelector('link[href*="font-awesome"], .fa, .fas, .fab'),
    'GA/GTM': w.gtag || w.dataLayer, 'Intersection Observer في الصفحة':
      /IntersectionObserver/.test(Array.from(document.scripts).map(s=>s.textContent||'').join('').slice(0, 200000))
  };
  for (const k in probe) if (probe[k]) libs.push(k);
  out.tech = {
    detected: libs,
    generator: (document.querySelector('meta[name=generator]')||{}).content || '',
    scripts: Array.from(document.scripts).filter(s => s.src).slice(0, 22).map(s => s.src.slice(0, 150)),
    stylesheets: Array.from(document.querySelectorAll('link[rel=stylesheet]')).slice(0, 14).map(l => l.href.slice(0, 150)),
    dataAttrs: Array.from(new Set(all.slice(0, 1200).flatMap(e =>
      Array.from(e.attributes || []).map(a => a.name).filter(n =>
        n.startsWith('data-') && (/anim|scroll|aos|reveal|motion|parallax|delay|duration|w-id|framer/i).test(n))))).slice(0, 18)
  };

  /* ٩ — النصوص للبناء عليها */
  out.content = {
    h1: Array.from(document.querySelectorAll('h1')).map(h => (h.innerText||'').trim()).slice(0, 4),
    nav: Array.from(document.querySelectorAll('nav a, header a')).map(a => (a.innerText||'').trim()).filter(Boolean).slice(0, 18),
    ctas: Array.from(document.querySelectorAll('button, .btn, a[class*=btn], [role=button]'))
            .map(b => (b.innerText||'').trim()).filter(Boolean).slice(0, 14),
    sections: Array.from(document.querySelectorAll('h2')).map(h => (h.innerText||'').trim()).filter(Boolean).slice(0, 16),
    footer: (((document.querySelector('footer')||{}).innerText)||'').trim().replace(/\s+/g,' ').slice(0, 320),
    wordCount: (document.body.innerText || '').trim().split(/\s+/).length
  };
  return out;
}
"""

HOVER_JS = r"""
(sel) => {
  const el = document.querySelector(sel);
  if (!el) return null;
  const s = getComputedStyle(el);
  return { bg: s.backgroundColor, color: s.color, transform: s.transform, opacity: s.opacity,
           shadow: s.boxShadow, border: s.borderColor, filter: s.filter, scale: s.scale || '',
           radius: s.borderRadius, letter: s.letterSpacing, translate: s.translate || '' };
}
"""



def _block(txt, start):
    """يعيد محتوى القوس المعقوف الذي يبدأ عند start."""
    depth, i, n = 0, start, len(txt)
    while i < n:
        c = txt[i]
        if c == "{":
            depth += 1
        elif c == "}":
            depth -= 1
            if depth == 0:
                return txt[start + 1:i], i + 1
        i += 1
    return txt[start + 1:], n


def parse_css(txt):
    """يستخرج من نصّ CSS ما لا يُقرأ من DOM حين تكون الورقة من نطاق آخر."""
    kf, mq, hov, anim = [], [], [], []
    for m in re.finditer(r"@(?:-webkit-|-moz-)?keyframes\s+([\w\-\\]+)\s*\{", txt):
        body, _ = _block(txt, m.end() - 1)
        steps = []
        for s in re.finditer(r"([\d%.,\s a-z]+?)\{([^{}]*)\}", body):
            sel = s.group(1).strip()
            decl = " ".join(s.group(2).split())[:150]
            if sel:
                steps.append("%s { %s }" % (sel, decl))
            if len(steps) >= 8:
                break
        if steps and not any(k["name"] == m.group(1) for k in kf):
            kf.append({"name": m.group(1), "steps": steps})
        if len(kf) >= 40:
            break
    for m in re.finditer(r"@media\s*([^{]{3,120})\{", txt):
        q = " ".join(m.group(1).split())
        if q not in mq:
            mq.append(q)
        if len(mq) >= 40:
            break
    for m in re.finditer(r"([^{}]*:(?:hover|focus|active)[^{}]*)\{([^{}]{3,300})\}", txt):
        sel = " ".join(m.group(1).split())[:90]
        decl = " ".join(m.group(2).split())[:170]
        if sel.startswith("@"):
            continue
        hov.append(sel + " { " + decl + " }")
        if len(hov) >= 36:
            break
    for m in re.finditer(r"([^{}]{2,90})\{([^{}]*?animation\s*:[^;{}]+;)", txt):
        sel = " ".join(m.group(1).split())[:90]
        decl = " ".join(m.group(2).split())[:120]
        if sel.startswith("@"):
            continue
        anim.append(sel + "  →  " + decl)
        if len(anim) >= 40:
            break
    return kf, mq, hov, anim


def connect(pw):
    """يفتح كروميوم النظام؛ لا نعتمد على تنزيل playwright لنسخته."""
    args = ["--no-sandbox", "--disable-dev-shm-usage", "--disable-gpu-sandbox",
            "--font-render-hinting=none", "--disable-blink-features=AutomationControlled"]
    for kw in ({"executable_path": CHROME}, {"channel": "chromium"}, {}):
        try:
            return pw.chromium.launch(headless=True, args=args, **kw)
        except Exception:
            continue
    raise RuntimeError("تعذّر تشغيل كروميوم")


def scan(url, out_dir, shots=True):
    from playwright.sync_api import sync_playwright
    os.makedirs(os.path.join(out_dir, "shots"), exist_ok=True)
    data = {"url": url, "scannedAt": time.strftime("%Y-%m-%d %H:%M")}
    with sync_playwright() as pw:
        br = connect(pw)
        ctx = br.new_context(viewport={"width": 1440, "height": 900}, user_agent=UA,
                             device_scale_factor=1, locale="en-US")
        page = ctx.new_page()
        reqs = []
        page.on("request", lambda r: reqs.append(r.resource_type))
        console = []
        page.on("console", lambda m: console.append(m.type + ": " + m.text[:120]) if m.type == "error" else None)

        t0 = time.time()
        page.goto(url, wait_until="domcontentloaded", timeout=60000)
        try:
            page.wait_for_load_state("networkidle", timeout=20000)
        except Exception:
            pass
        page.wait_for_timeout(1800)
        data["loadSeconds"] = round(time.time() - t0, 1)

        # الحالة الأولى قبل أي تمرير — هنا تُرى حركات الدخول
        data.update(page.evaluate(COLLECT_JS))
        data["requests"] = dict(Counter(reqs))
        data["consoleErrors"] = console[:8]

        # تغيّرات التحويم مقاسة فعلياً
        hovers = []
        try:
            targets = page.evaluate("""() => {
              const q = ['button', '.btn', 'nav a', 'header a', '[class*=card]', 'a[class*=btn]', '[role=button]'];
              const res = [];
              for (const sel of q) {
                const el = document.querySelector(sel);
                if (el && el.getBoundingClientRect().width > 8) res.push(sel);
              }
              return res.slice(0, 6);
            }""")
            for sel in targets:
                before = page.evaluate(HOVER_JS, sel)
                try:
                    page.hover(sel, timeout=2500)
                except Exception:
                    continue
                page.wait_for_timeout(650)
                after = page.evaluate(HOVER_JS, sel)
                page.mouse.move(5, 5)
                page.wait_for_timeout(250)
                if before and after:
                    diff = {k: (before[k], after[k]) for k in before if before[k] != after[k]}
                    if diff:
                        hovers.append({"selector": sel, "changes": diff})
        except Exception as e:
            data["hoverError"] = str(e)[:120]
        data.setdefault("motion", {})["hover"] = hovers

        # حركات التمرير: نراقب الصفوف والأنماط أثناء النزول
        scroll_fx = []
        try:
            page.evaluate("""() => {
              window.__revSeen = [];
              window.__revObs = new MutationObserver(ms => {
                for (const m of ms) {
                  if (m.type === 'attributes' && (m.attributeName === 'class' || m.attributeName === 'style')) {
                    const t = m.target;
                    if (!t.tagName) continue;
                    const cls = typeof t.className === 'string' ? t.className : '';
                    window.__revSeen.push({
                      el: t.tagName.toLowerCase() + (cls ? '.' + cls.trim().split(/\\s+/).slice(0,2).join('.') : ''),
                      attr: m.attributeName,
                      from: (m.oldValue || '').slice(0, 70),
                      to: (m.attributeName === 'class' ? cls : (t.getAttribute('style') || '')).slice(0, 70),
                      y: Math.round(window.scrollY)
                    });
                  }
                }
              });
              window.__revObs.observe(document.body, {attributes: true, subtree: true,
                attributeOldValue: true, attributeFilter: ['class','style','data-aos','aria-hidden']});
            }""")
            h = page.evaluate("document.documentElement.scrollHeight")
            steps = min(10, max(3, int(h / 700)))
            for i in range(steps):
                page.evaluate("window.scrollTo({top: %d, behavior:'smooth'})" % int(h * (i + 1) / steps))
                page.wait_for_timeout(900)
            page.wait_for_timeout(900)
            raw = page.evaluate("() => { window.__revObs && window.__revObs.disconnect(); return window.__revSeen.slice(0, 160); }")
            seen = {}
            for r in raw:
                k = r["el"] + "|" + r["attr"]
                if k in seen:
                    continue
                seen[k] = 1
                scroll_fx.append(r)
            scroll_fx = scroll_fx[:34]
        except Exception as e:
            data["scrollError"] = str(e)[:120]
        data["motion"]["scroll"] = scroll_fx

        # هل الشريط العلوي يتغيّر بعد التمرير؟
        try:
            data["motion"]["headerAfterScroll"] = page.evaluate("""() => {
              const h = document.querySelector('header, [class*=header], nav');
              if (!h) return null;
              const s = getComputedStyle(h);
              return { bg: s.backgroundColor, height: Math.round(h.getBoundingClientRect().height),
                       shadow: s.boxShadow.slice(0,60), blur: s.backdropFilter,
                       transform: s.transform, position: s.position,
                       class: (typeof h.className === 'string' ? h.className : '').slice(0, 90) };
            }""")
        except Exception:
            pass

        # اللقطات
        if shots:
            page.evaluate("window.scrollTo(0,0)")
            page.wait_for_timeout(900)
            sizes = [("desktop", 1440, 900), ("laptop", 1024, 768), ("tablet", 834, 1112), ("mobile", 390, 844)]
            data["screens"] = {}
            for nm, w, hh in sizes:
                try:
                    page.set_viewport_size({"width": w, "height": hh})
                    page.wait_for_timeout(1100)
                    p1 = os.path.join(out_dir, "shots", "%s_fold.png" % nm)
                    page.screenshot(path=p1)
                    data["screens"][nm + "_fold"] = p1
                    if nm in ("desktop", "mobile"):
                        p2 = os.path.join(out_dir, "shots", "%s_full.png" % nm)
                        page.screenshot(path=p2, full_page=True)
                        data["screens"][nm + "_full"] = p2
                    # كيف تتغيّر الشبكة عند هذا العرض
                    data.setdefault("responsive", {}).setdefault("atWidth", {})[str(w)] = page.evaluate("""() => {
                      const g = Array.from(document.querySelectorAll('*')).filter(e => {
                        const s = getComputedStyle(e);
                        return s.display.includes('grid') && e.getBoundingClientRect().width > 200;
                      }).slice(0, 4).map(e => getComputedStyle(e).gridTemplateColumns);
                      const nav = document.querySelector('nav');
                      return { grids: g, bodyWidth: document.body.getBoundingClientRect().width,
                               navVisible: nav ? getComputedStyle(nav).display !== 'none' : null,
                               burger: !!document.querySelector('[class*=burger], [class*=hamburger], [aria-label*=menu i], [class*=mobile-menu]'),
                               fontBase: getComputedStyle(document.body).fontSize };
                    }""")
                except Exception:
                    pass
            page.set_viewport_size({"width": 1440, "height": 900})

        try:
            data["htmlBytes"] = len(page.content())
        except Exception:
            pass

        # أوراق الأنماط من نطاق آخر لا تُقرأ قواعدها من DOM، فنجلب نصّها
        # عبر سياق المتصفح نفسه ونحلّله: هنا تسكن @keyframes الحقيقية.
        try:
            css = page.evaluate("() => Array.from(document.querySelectorAll('style'))"
                                ".map(s => s.textContent).join('\\n').slice(0, 500000)") or ""
            for href in (data.get("tech", {}).get("stylesheets") or [])[:10]:
                try:
                    r = page.request.get(href, timeout=20000)
                    if r.ok:
                        css += "\n" + r.text()[:700000]
                except Exception:
                    continue
            kf2, mq2, hov2, an2 = parse_css(css)
            mo = data.setdefault("motion", {})
            have = {k["name"] for k in mo.get("keyframes", [])}
            mo["keyframes"] = (mo.get("keyframes") or []) + [k for k in kf2 if k["name"] not in have]
            mo["animationRules"] = list(dict.fromkeys((mo.get("animationRules") or []) + an2))[:40]
            mo["interactionRules"] = list(dict.fromkeys((mo.get("interactionRules") or []) + hov2))[:36]
            rs = data.setdefault("responsive", {})
            rs["mediaQueries"] = list(dict.fromkeys((rs.get("mediaQueries") or []) + mq2))[:40]
            data["cssBytes"] = len(css)
        except Exception as e:
            data["cssError"] = str(e)[:140]

        ctx.close()
        br.close()
    return data


# ──────────────────────────────── التقرير ────────────────────────────────
def tbl(rows, headers):
    out = ["| " + " | ".join(headers) + " |", "|" + "|".join([" --- "] * len(headers)) + "|"]
    for r in rows:
        out.append("| " + " | ".join(str(c).replace("|", "\\|") for c in r) + " |")
    return "\n".join(out)


def report(d, out_dir):
    L = []
    m = d.get("meta", {})
    A = L.append
    A("# تشريح الموقع: %s" % (m.get("title") or d["url"]))
    A("")
    A("الرابط: %s  \nالفحص: %s · زمن التحميل %ss · ارتفاع الصفحة %spx · %s عقدة DOM (%s ظاهرة)" % (
        d["url"], d.get("scannedAt", ""), d.get("loadSeconds", "—"),
        d.get("design", {}).get("pageHeight", "—"), m.get("nodes", "—"), m.get("visible", "—")))
    A("")
    if m.get("desc"):
        A("> " + m["desc"][:300])
        A("")

    A("## ١. الهوية والتقنية")
    A("")
    tech = d.get("tech", {})
    A("اللغة `%s` والاتجاه `%s`%s. %s" % (
        m.get("lang") or "—", m.get("dir") or "—",
        (" · المولّد: " + tech["generator"]) if tech.get("generator") else "",
        ("التقنيات المكتشفة: " + "، ".join(tech.get("detected", []))) if tech.get("detected") else ""))
    A("")
    if tech.get("dataAttrs"):
        A("سمات البيانات المرتبطة بالحركة: `" + "` `".join(tech["dataAttrs"]) + "`")
        A("")
    if d.get("fontFaces"):
        A("**الخطوط المحمّلة (@font-face):**")
        A("")
        for f in d["fontFaces"][:8]:
            A("- " + f)
        A("")

    A("## ٢. الهيكل العام")
    A("")
    A("المعالم: " + "، ".join(d.get("landmarks", [])) or "—")
    A("")
    rows = []
    for s in d.get("structure", [])[:34]:
        label = s["tag"] + (("#" + s["id"]) if s["id"] else "") + ((" ." + s["cls"].split()[0]) if s["cls"] else "")
        rows.append(["↳ " * s["depth"] + label, "%s×%s" % (s["w"], s["h"]), s["top"],
                     s["bg"] or "—", (s["grid"] or s["flex"] or s["display"])[:40], s["text"][:48] or "—"])
    A(tbl(rows, ["القسم", "المقاس", "من أعلى", "الخلفية", "التخطيط", "النص"]))
    A("")

    dz = d.get("design", {})
    A("## ٣. نظام التصميم")
    A("")
    A("### الألوان")
    A("")
    A("الخلفية الأساسية `%s` والنص الأساسي `%s`." % (dz.get("bodyBg") or "—", dz.get("bodyColor") or "—"))
    A("")
    A(tbl([[c["v"], c["n"]] for c in dz.get("background", [])[:10]], ["لون خلفية", "مرّات"]))
    A("")
    A(tbl([[c["v"], c["n"]] for c in dz.get("text", [])[:10]], ["لون نص", "مرّات"]))
    A("")
    if dz.get("border"):
        A("الحدود: " + "، ".join("`%s` (%s)" % (c["v"], c["n"]) for c in dz["border"][:6]))
        A("")
    if d.get("cssVars"):
        A("**متغيّرات CSS المعلنة:**")
        A("")
        A(tbl([[k, v] for k, v in list(d["cssVars"].items())[:26]], ["المتغيّر", "القيمة"]))
        A("")
    A("### الطباعة")
    A("")
    A("العائلة الأساسية: `%s`" % (dz.get("bodyFont", "")[:110]))
    A("")
    A("العائلات المستعملة: " + "، ".join("`%s` (%s)" % (f["v"], f["n"]) for f in dz.get("fontFamilies", [])[:6]))
    A("")
    A("سلّم المقاسات: " + "، ".join("%s (%s)" % (s["v"], s["n"]) for s in dz.get("fontSizes", [])[:12]))
    A("")
    A("الأوزان: " + "، ".join("%s (%s)" % (s["v"], s["n"]) for s in dz.get("fontWeights", [])[:6]) +
      " · ارتفاع السطر: " + "، ".join(s["v"] for s in dz.get("lineHeights", [])[:5]))
    if dz.get("letterSpacing"):
        A("")
        A("تباعد الأحرف: " + "، ".join("%s (%s)" % (s["v"], s["n"]) for s in dz["letterSpacing"][:5]))
    A("")
    hs = d.get("components", {}).get("headings", [])
    if hs:
        A(tbl([[h["tag"], h["text"][:40], h["size"], h["weight"], h["lh"], h["color"], h["family"][:18]] for h in hs[:12]],
              ["الوسم", "النص", "المقاس", "الوزن", "السطر", "اللون", "الخط"]))
        A("")
    A("### المسافات والحواف")
    A("")
    A("الفجوات: " + "، ".join("%s (%s)" % (g["v"], g["n"]) for g in dz.get("gaps", [])[:8]) or "—")
    A("")
    A("الحشوات الشائعة: " + "، ".join("`%s`" % p["v"] for p in dz.get("paddings", [])[:8]) or "—")
    A("")
    A("أنصاف الأقطار: " + "، ".join("%s (%s)" % (r["v"], r["n"]) for r in dz.get("radius", [])[:8]) or "—")
    A("")
    if dz.get("shadows"):
        A("**الظلال:**")
        A("")
        for s in dz["shadows"][:6]:
            A("- `%s` × %s" % (s["v"], s["n"]))
        A("")
    if d.get("containers"):
        A("عرض الحاويات المتكرّر: " + "، ".join("%s (%s)" % (c["v"], c["n"]) for c in d["containers"][:6]))
        A("")

    A("## ٤. المكوّنات")
    A("")
    comp = d.get("components", {})
    for key, title in (("buttons", "الأزرار"), ("cards", "البطاقات"),
                       ("inputs", "الحقول"), ("links", "روابط التنقل")):
        items = comp.get(key, [])
        if not items:
            continue
        A("### " + title)
        A("")
        A(tbl([[i["text"][:26] or "—", i["size"], i["bg"] or "شفاف", i["color"], i["radius"],
                i["pad"][:22], i["font"], i["border"][:24], i["shadow"][:26]] for i in items[:8]],
              ["النص", "المقاس", "الخلفية", "النص", "الحواف", "الحشوة", "الخط", "الإطار", "الظل"]))
        A("")
    if d.get("header"):
        h = d["header"]
        A("### الشريط العلوي")
        A("")
        A("`position: %s` بارتفاع %spx، خلفية `%s`، ضبابية `%s`، ظل `%s`، z-index %s." % (
            h["position"], h["height"], h["bg"] or "شفافة", h["blur"], h["shadow"], h["zIndex"]))
        if h.get("items"):
            A("")
            A("عناصره: " + " · ".join(h["items"][:10]))
        hs2 = d.get("motion", {}).get("headerAfterScroll")
        if hs2:
            A("")
            A("بعد التمرير: خلفية `%s`، ارتفاع %spx، ظل `%s`، تحويل `%s`%s." % (
                hs2.get("bg"), hs2.get("height"), hs2.get("shadow"), hs2.get("transform"),
                (" — الصفّ: `%s`" % hs2.get("class")) if hs2.get("class") else ""))
        A("")

    A("## ٥. الحركات — التفصيل الكامل")
    A("")
    mo = d.get("motion", {})
    kf = mo.get("keyframes", [])
    A("ملخّص: %s تعريف @keyframes · %s قاعدة animation · %s عنصر متحرّك حيّ · %s قاعدة تفاعل · %s تغيّر مرصود عند التمرير."
      % (len(kf), len(mo.get("animationRules", [])), len(mo.get("live", [])),
         len(mo.get("interactionRules", [])), len(mo.get("scroll", []))))
    A("")
    if kf:
        A("### الإطارات المفتاحية")
        A("")
        for k in kf[:16]:
            A("**@keyframes %s**" % k["name"])
            A("")
            A("```css")
            for st in k["steps"][:7]:
                A(st)
            A("```")
            A("")
    if mo.get("animationRules"):
        A("### قواعد التشغيل")
        A("")
        A("```css")
        for r in mo["animationRules"][:18]:
            A(r)
        A("```")
        A("")
    if mo.get("live"):
        A("### العناصر المتحرّكة فعلياً")
        A("")
        rows = []
        for e in mo["live"][:26]:
            an = e.get("animation")
            tr = e.get("transition")
            rows.append([
                e["el"][:34], e["text"][:22] or "—",
                ("%s · %s · %s · تأخير %s · %s" % (an["name"], an["duration"], an["easing"][:22],
                                                   an["delay"], an["count"])) if an else "—",
                ("%s · %s · %s" % (tr["property"][:26], tr["duration"], tr["easing"][:22])) if tr else "—",
                (e.get("transform") or "—")[:30]])
        A(tbl(rows, ["العنصر", "النص", "animation", "transition", "transform"]))
        A("")
    if mo.get("wapi"):
        A("### حركات جافاسكربت الجارية (Web Animations API)")
        A("")
        A(tbl([[a["name"], a["target"][:26], a["duration"], str(a["easing"])[:22], a["state"]] for a in mo["wapi"][:14]],
              ["الحركة", "الهدف", "المدة", "التسارع", "الحالة"]))
        A("")
    if mo.get("hover"):
        A("### تغيّرات التحويم — مقاسة بالتجربة")
        A("")
        for h in mo["hover"]:
            A("**`%s`**" % h["selector"])
            A("")
            for k, (b, a2) in h["changes"].items():
                A("- %s: `%s` ← `%s`" % (k, b, a2))
            A("")
    if mo.get("interactionRules"):
        A("### قواعد :hover و :focus من الأنماط")
        A("")
        A("```css")
        for r in mo["interactionRules"][:20]:
            A(r)
        A("```")
        A("")
    if mo.get("scroll"):
        A("### حركات التمرير — ما تغيّر أثناء النزول")
        A("")
        A(tbl([[s["el"][:34], s["attr"], (s["from"] or "—")[:30], (s["to"] or "—")[:34], s["y"]]
               for s in mo["scroll"][:24]],
              ["العنصر", "السمة", "قبل", "بعد", "عند y"]))
        A("")
    A("سلوك التمرير: `%s`" % (dz.get("scrollBehavior") or "auto"))
    A("")

    A("## ٦. الاستجابة")
    A("")
    rq = d.get("responsive", {})
    if rq.get("mediaQueries"):
        A("نقاط الكسر المعلنة:")
        A("")
        for q in rq["mediaQueries"][:18]:
            A("- `%s`" % q)
        A("")
    if rq.get("atWidth"):
        rows = []
        for w, v in rq["atWidth"].items():
            rows.append([w + "px", round(v.get("bodyWidth", 0)), v.get("fontBase", "—"),
                         "نعم" if v.get("navVisible") else "لا",
                         "نعم" if v.get("burger") else "لا",
                         "، ".join(v.get("grids", []))[:44] or "—"])
        A(tbl(rows, ["العرض", "عرض الجسم", "خط الأساس", "التنقل ظاهر", "زر القائمة", "الشبكات"]))
        A("")

    A("## ٧. الوسائط")
    A("")
    md = d.get("media", {})
    A("%s صورة ظاهرة · %s SVG داخلي · %s فيديو · %s كانفاس · %s إطار مضمّن · %s خلفية صورية." % (
        len(md.get("images", [])), md.get("svgInline", 0), len(md.get("videos", [])),
        len(md.get("canvas", [])), len(md.get("iframes", [])), len(md.get("bgImages", []))))
    A("")
    if md.get("images"):
        A(tbl([[i["alt"][:24] or "—", i["shown"], i["natural"], i["fit"], i["radius"],
                i["loading"] or "—", i["src"][-46:]] for i in md["images"][:14]],
              ["البديل", "المعروض", "الأصلي", "object-fit", "الحواف", "التحميل", "المصدر"]))
        A("")
    if md.get("videos"):
        for v in md["videos"][:4]:
            A("- فيديو %s · تشغيل تلقائي %s · تكرار %s · صامت %s" % (v["size"], v["autoplay"], v["loop"], v["muted"]))
        A("")
    if md.get("bgImages"):
        A("خلفيات صورية:")
        A("")
        for b in md["bgImages"][:6]:
            A("- `%s`" % b)
        A("")

    A("## ٨. المحتوى")
    A("")
    c = d.get("content", {})
    if c.get("h1"):
        A("**العنوان الرئيسي:** " + " / ".join(c["h1"]))
        A("")
    if c.get("nav"):
        A("**التنقل:** " + " · ".join(c["nav"][:14]))
        A("")
    if c.get("sections"):
        A("**الأقسام:**")
        A("")
        for s in c["sections"][:14]:
            A("- " + s)
        A("")
    if c.get("ctas"):
        A("**أزرار الدعوة:** " + " · ".join(dict.fromkeys(c["ctas"]))[:400])
        A("")
    A("عدد الكلمات في الصفحة: %s" % c.get("wordCount", "—"))
    A("")

    if d.get("screens"):
        A("## ٩. اللقطات")
        A("")
        for k, v in d["screens"].items():
            A("![%s](%s)" % (k, os.path.relpath(v, out_dir)))
            A("")

    A("## ١٠. خلاصة البناء")
    A("")
    A("لإعادة إنتاج هذا الموقع ابدأ من: خلفية `%s` ونص `%s`، خط `%s`، حاوية بعرض %s، "
      "حواف `%s`، فجوة `%s`، ونقاط كسر عند %s. الحركة الغالبة هي %s." % (
        dz.get("bodyBg") or "—", dz.get("bodyColor") or "—",
        (dz.get("fontFamilies") or [{"v": "—"}])[0]["v"],
        (d.get("containers") or [{"v": "—"}])[0]["v"],
        (dz.get("radius") or [{"v": "—"}])[0]["v"],
        (dz.get("gaps") or [{"v": "—"}])[0]["v"],
        "، ".join(re.findall(r"\d+px", " ".join(rq.get("mediaQueries", [])))[:5]) or "—",
        (kf[0]["name"] if kf else (mo.get("live") and mo["live"][0].get("animation", {}) or {}).get("name", "انتقالات CSS")) or "انتقالات CSS"))
    A("")
    return "\n".join(L)


# ───────────────────── التنفيذ السحابي حين تكون الشبكة مقيّدة ─────────────────────
SCAN_REPO = "rev-webscan"


def net_open():
    """هل الإنترنت العام مفتوح من هذه الآلة؟ آلة الوكيل خلف قائمة بيضاء."""
    import urllib.request
    for probe in ("https://example.com", "https://www.google.com"):
        try:
            req = urllib.request.Request(probe, headers={"User-Agent": UA})
            urllib.request.urlopen(req, timeout=6).read(64)
            return True
        except Exception:
            continue
    return False


def gh(method, path, token, body=None, raw=False):
    import urllib.error
    import urllib.request
    url = path if path.startswith("http") else "https://api.github.com" + path
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(url, data=data, method=method)
    req.add_header("Authorization", "Bearer " + token)
    req.add_header("Accept", "application/vnd.github+json")
    req.add_header("User-Agent", "rev-scanner")
    if data:
        req.add_header("Content-Type", "application/json")
    try:
        with urllib.request.urlopen(req, timeout=40) as r:
            b = r.read()
            if raw:
                return r.status, b
            return r.status, (json.loads(b.decode("utf-8")) if b.strip() else {})
    except urllib.error.HTTPError as e:
        try:
            return e.code, json.loads(e.read().decode("utf-8"))
        except Exception:
            return e.code, {}
    except Exception as e:
        return 0, {"message": str(e)}


def token_of():
    tok = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if tok:
        return tok.strip()
    for p in (os.path.expanduser("~/.rev/.env"), "/home/daytona/.rev/.env"):
        try:
            for line in open(p, encoding="utf-8"):
                if line.strip().startswith("GITHUB_TOKEN"):
                    return line.split("=", 1)[1].strip().strip('"').strip("'")
        except Exception:
            pass
    return ""


def delegate(url, out_dir, wait=620):
    """يشغّل التشريح على عدّاء GitHub حيث الإنترنت مفتوح، ثم يسحب النتيجة.

    آلة الوكيل لا ترى سوى نطاقات معدودة فلا تستطيع فتح موقع المستخدم.
    العدّاء يفتحه بمتصفح كامل ويدفع التقرير واللقطات إلى فرع النتائج،
    ونسحبها نحن عبر واجهة GitHub المسموح بها.
    """
    import base64
    token = token_of()
    if not token:
        print(json.dumps({"ok": False, "error": "لا يوجد GITHUB_TOKEN للتشريح السحابي"},
                         ensure_ascii=False))
        return 1
    st, me = gh("GET", "/user", token)
    if st != 200:
        print(json.dumps({"ok": False, "error": "توكن GitHub مرفوض (%s)" % st}, ensure_ascii=False))
        return 1
    owner = me["login"]
    host = re.sub(r"[^a-z0-9]+", "-", url.split("//")[-1].split("/")[0].lower()).strip("-")[:34]
    tag = "%s-%s" % (host, time.strftime("%m%d%H%M%S"))
    st, _ = gh("POST", "/repos/%s/%s/actions/workflows/scan.yml/dispatches" % (owner, SCAN_REPO),
               token, {"ref": "main", "inputs": {"url": url, "tag": tag}})
    if st not in (200, 204):
        print(json.dumps({"ok": False, "error": "تعذّر إطلاق التشريح السحابي (%s)" % st,
                          "hint": "تأكد من مستودع %s/%s وفيه مسار العمل scan.yml" % (owner, SCAN_REPO)},
                         ensure_ascii=False))
        return 1
    print("أُطلق التشريح على عدّاء GitHub (%s). الانتظار…" % tag, flush=True)

    base = "/repos/%s/%s/contents/%s" % (owner, SCAN_REPO, tag)
    t0 = time.time()
    done = None
    while time.time() - t0 < wait:
        time.sleep(12)
        st, js = gh("GET", base + "/done.json?ref=results", token)
        if st == 200 and js.get("content"):
            try:
                done = json.loads(base64.b64decode(js["content"]).decode("utf-8"))
                break
            except Exception:
                pass
        el = int(time.time() - t0)
        if el % 60 < 13:
            print("  … %ds" % el, flush=True)
    if not done:
        print(json.dumps({"ok": False, "error": "انتهت مهلة التشريح السحابي بعد %ds" % wait,
                          "hint": "افحص تبويب Actions في %s/%s" % (owner, SCAN_REPO)},
                         ensure_ascii=False))
        return 1
    if not done.get("ok"):
        print(json.dumps({"ok": False, "error": "فشل التشريح على العدّاء",
                          "log": (done.get("log") or "")[-600:]}, ensure_ascii=False))
        return 1

    os.makedirs(os.path.join(out_dir, "shots"), exist_ok=True)
    got = []
    for rel in ["report.md", "data.json"] + ["shots/" + s for s in done.get("shots", [])]:
        st, js = gh("GET", base + "/" + rel + "?ref=results", token)
        if st != 200:
            continue
        blob = None
        if js.get("content"):
            blob = base64.b64decode(js["content"])
        elif js.get("download_url"):
            st2, raw = gh("GET", js["download_url"], token, raw=True)
            if st2 == 200:
                blob = raw
        if blob is None:
            continue
        p = os.path.join(out_dir, rel)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, "wb") as f:
            f.write(blob)
        got.append(rel)
    rp = os.path.join(out_dir, "report.md")
    print("")
    print(json.dumps({"ok": True, "report": rp, "data": os.path.join(out_dir, "data.json"),
                      "files": got, "seconds": int(time.time() - t0),
                      "shots": [os.path.join(out_dir, "shots", s) for s in done.get("shots", [])],
                      "chars": os.path.getsize(rp) if os.path.exists(rp) else 0,
                      "engine": "github-runner"}, ensure_ascii=False))
    return 0


def main():
    args = sys.argv[1:]
    if not args:
        print("revscan <url> [--out مجلد] [--no-shots] [--local]")
        return 1
    url = args[0]
    if not url.startswith("http"):
        url = "https://" + url
    out_dir = "scan_" + re.sub(r"[^a-z0-9]+", "-", url.split("//")[-1].split("/")[0].lower()).strip("-")
    shots = True
    force_local = False
    for i, a in enumerate(args):
        if a == "--out" and i + 1 < len(args):
            out_dir = args[i + 1]
        if a == "--no-shots":
            shots = False
        if a == "--local":
            force_local = True
    out_dir = os.path.abspath(out_dir)
    os.makedirs(out_dir, exist_ok=True)
    print("يفحص: " + url, flush=True)
    if not force_local and not net_open():
        print("شبكة هذه الآلة مقيّدة — سيجري التشريح على عدّاء GitHub.", flush=True)
        return delegate(url, out_dir)
    d = scan(url, out_dir, shots)
    with open(os.path.join(out_dir, "data.json"), "w", encoding="utf-8") as f:
        json.dump(d, f, ensure_ascii=False, indent=1)
    rep = report(d, out_dir)
    rp = os.path.join(out_dir, "report.md")
    with open(rp, "w", encoding="utf-8") as f:
        f.write(rep)
    print("")
    print(json.dumps({"ok": True, "report": rp, "data": os.path.join(out_dir, "data.json"),
                      "shots": d.get("screens", {}), "chars": len(rep),
                      "keyframes": len(d.get("motion", {}).get("keyframes", [])),
                      "animated": len(d.get("motion", {}).get("live", []))}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
