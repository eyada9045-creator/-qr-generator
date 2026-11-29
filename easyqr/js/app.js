/* QR Generator - 20 QR generators and a QR reader, in English and Arabic.
   Everything runs in the browser: no network, no accounts, no tracking. */
(function () {
  'use strict';

  var Core = window.QRCore;
  var app = document.getElementById('tool-grid');
  if (!Core || !app) { return; }

  /* ================================================================ strings */

  var STRINGS = {
    en: {
      'nav.generators': 'Generators',
      'nav.reader': 'QR Reader',
      'nav.how': 'How it works',
      'nav.guides': 'Guides',
      'nav.about': 'About',
      'nav.contact': 'Contact',
      'nav.faq': 'FAQ',
      'nav.menu': 'Menu',
      'hero.eyebrow': 'English & Arabic · 20 generators · 1 reader',
      'hero.title': 'Free QR code generator, in English and Arabic',
      'hero.lede': 'Create a QR code for a link, your WiFi, a contact card, a menu, an event or a payment. Free, with no signup and no watermark, and it runs in your browser - including Arabic text QR codes that keep their right-to-left order.',
      'hero.pill1': '20 generators',
      'hero.pill2': 'No signup',
      'hero.pill3': 'PNG · SVG · PDF',
      'hero.pill4': 'Runs offline',
      'trust.free': 'Free',
      'trust.signup': 'No signup',
      'trust.watermark': 'No watermark',
      'trust.browser': 'Works in your browser',
      'trust.languages': 'English and Arabic',
      'hero.cta': 'Choose a generator',
      'hero.cta2': 'Read a QR code',
      'gen.title': '20 QR code generators',
      'gen.lede': 'Pick what you want to share. Every generator has its own page with a live preview, a guide and PNG, SVG and PDF downloads.',
      'style.title': 'Style and colours',
      'style.dots': 'Dot style',
      'style.corners': 'Corner style',
      'style.presets': 'Colour presets',
      'style.fg': 'QR colour',
      'style.bg': 'Background',
      'style.size': 'Export size',
      'style.logo': 'Centre logo',
      'style.logoFile': 'Your image',
      'style.logoHint': 'A logo switches the code to high error correction so it still scans. A square PNG works best.',
      'style.contrast': 'These colours are too close together - the code may not scan.',
      'logo.none': 'None',
      'logo.mark': 'QR Generator mark',
      'logo.upload': 'Upload your own…',
      'size.400': '400 px',
      'size.600': '600 px',
      'size.1000': '1000 px',
      'dots.square': 'Square',
      'dots.rounded': 'Rounded',
      'dots.dots': 'Soft',
      'corners.square': 'Square',
      'corners.rounded': 'Rounded',
      'corners.circle': 'Circle',
      'preset.teal': 'Teal',
      'preset.ink': 'Ink',
      'preset.blue': 'Classic blue',
      'preset.navy': 'Navy',
      'preset.forest': 'Forest',
      'preset.olive': 'Olive',
      'preset.plum': 'Plum',
      'preset.wine': 'Wine',
      'preset.slate': 'Slate',
      'preset.sand': 'Sand',
      'preset.sunset': 'Sunset',
      'preset.amber': 'Amber',
      'preset.night': 'Night',
      'lang.toArabic': 'Switch to Arabic',
      'lang.toEnglish': 'Switch to English',
      'guide.label': 'Read the guide:',
      'url.check': 'That does not look like a complete web address yet - the code will still be made from exactly what you typed.',
      'url.blocked': 'That is not a proper web address. javascript:, data: and vbscript: links are blocked, so no code is made from them. Remove that part to continue.',
      'preview.title': 'Live preview',
      'download.png': 'Download PNG - Free',
      'download.svg': 'Download SVG',
      'download.pdf': 'Download PDF',
      'download.copy': 'Copy content',
      'download.hint': 'PNG for screens and print · SVG is vector · PDF is a ready A4 page.',
      'reader.title': 'QR code reader',
      'reader.lede': 'Scan with your camera or upload a picture. The code is read inside your browser and never uploaded.',
      'reader.drop': 'Drop an image or click to choose one',
      'reader.dropHint': 'PNG, JPG or WebP up to 10 MB',
      'reader.cameraHint': 'Camera preview',
      'reader.start': 'Start camera',
      'reader.stop': 'Stop camera',
      'reader.cameraNote': 'Camera access stays on your device. You can stop it at any time.',
      'reader.empty': 'Your result will appear here',
      'reader.content': 'Scanned content',
      'reader.copy': 'Copy result',
      'reader.open': 'Open link',
      'how.title': 'How QR Generator works',
      'how.s1t': 'Choose a generator',
      'how.s1p': 'Twenty tools cover links, WiFi, contact cards, menus, events, social profiles and payments.',
      'how.s2t': 'Fill in your details',
      'how.s2p': 'Type in English or Arabic. The code updates as you go, with colours, dot styles and a centre logo.',
      'how.s3t': 'Download and scan',
      'how.s3p': 'Save a PNG, SVG or print-ready PDF. Test it with your phone before you print or share it.',
      'faq.title': 'Frequently asked questions',
      'faq.q1': 'Is QR Generator really free?',
      'faq.a1': 'Yes. Every generator and the reader are free, with no account, no watermark and no limit on how many codes you make.',
      'faq.q2': 'Does it support Arabic?',
      'faq.a2': 'The whole site switches between English and Arabic, including right-to-left layout, and Arabic text inside a code is encoded as UTF-8 so phones display it correctly.',
      'faq.q3': 'Do my codes expire?',
      'faq.a3': 'No. The content is stored inside the code itself, so it works forever and never depends on our servers.',
      'faq.q4': 'Is my data uploaded?',
      'faq.a4': 'No. Codes are drawn in your browser, the reader decodes images locally, and nothing you type or scan is sent anywhere.',
      'faq.q5': 'Which download should I use?',
      'faq.a5': 'PNG is best for screens and social posts, SVG for designers and large prints, and the PDF gives you a ready A4 page for posters and table tents.',
      'faq.q6': 'Why does a logo still scan?',
      'faq.a6': 'Adding a centre logo switches the code to high error correction, so the phone can rebuild the missing modules. Keep the logo under about a fifth of the code.',
      'footer.tagline': 'Free bilingual QR codes, made in your browser.',
      'footer.note': 'No signup · No watermark · English & Arabic',
      'footer.generator': 'Generators',
      'footer.guides': 'Guides',
      'footer.about': 'About',
      'footer.contact': 'Contact',
      'footer.privacy': 'Privacy policy',
      'footer.cookieSettings': 'Cookie settings',
      'a11y.skip': 'Skip to content',
      'lang.switch': 'Switch language',
      'status.empty': 'Fill in the fields to create your code.',
      'status.png': 'PNG downloaded - check your downloads folder.',
      'status.svg': 'SVG downloaded - vector, scales to any size.',
      'status.pdf': 'PDF downloaded - one A4 page, ready to print.',
      'status.copy': 'Content copied.',
      'status.copyFail': 'Could not copy. Select the text and copy it manually.',
      'status.exportFail': 'Something went wrong while exporting. Please try again.',
      'status.tooLong': 'This content is too long for one QR code. Shorten it a little and the download buttons will come back.',
      'menu.items': 'Dishes and prices',
      'menu.dish': 'Dish name',
      'menu.price': 'Price',
      'menu.add': '+ Add another dish',
      'menu.remove': 'Remove dish',
      'menu.hint': 'Add one dish per row. Empty rows are ignored.',
      'status.logoBig': 'That logo is over 3 MB - please use a smaller image.',
      'status.logoBad': 'That image could not be read. Try a PNG or JPG.',
      'placeholder.title': 'QR Generator',
      'placeholder.hint': 'Fill in the fields to see your code',
      'type.link': 'Link',
      'type.wifi': 'WiFi network',
      'type.contact': 'Contact card',
      'type.email': 'Email',
      'type.phone': 'Phone number',
      'type.sms': 'SMS',
      'type.geo': 'Location',
      'type.event': 'Calendar event',
      'type.text': 'Text',
      'reader.decoded': 'QR code decoded.',
      'reader.notFound': 'No QR code found in that image. Try a sharper, straighter photo with the whole code visible.',
      'reader.chooseImage': 'Please choose an image file (PNG, JPG or WebP).',
      'reader.reading': 'Reading image…',
      'reader.imageBad': 'That image could not be opened. Try a different file.',
      'reader.loadFail': 'The QR reader could not load. Reload the page and try again.',
      'reader.stopped': 'Camera stopped.',
      'reader.cameraBlocked': 'Camera access was blocked. Allow camera permission in your browser, then try again — or upload an image instead.',
      'reader.cameraInsecure': 'The camera needs a secure HTTPS connection. Open this page over HTTPS, or upload an image instead.',
      'reader.cameraNone': 'No camera was found on this device. You can upload an image instead.',
      'reader.cameraBusy': 'The camera is busy in another app. Close that app and try again.',
      'reader.cameraFail': 'The camera could not start. You can upload an image instead.',
      'reader.cameraOff': 'This browser does not support camera access. Upload an image instead.',
      'reader.copied': 'Result copied.'
    },
    ar: {
      'nav.generators': 'المولّدات',
      'nav.reader': 'قارئ الرموز',
      'nav.how': 'كيف يعمل',
      'nav.guides': 'الأدلة',
      'nav.about': 'من نحن',
      'nav.contact': 'اتصل بنا',
      'nav.faq': 'الأسئلة الشائعة',
      'nav.menu': 'القائمة',
      'hero.eyebrow': 'الإنجليزية والعربية · 20 مولّدًا · قارئ واحد',
      'hero.title': 'مولد باركود QR مجاني بالعربية والإنجليزية',
      'hero.lede': 'أنشئ باركود QR لرابط أو شبكة واي فاي أو بطاقة تواصل أو قائمة طعام أو موعد أو دفعة مالية — مجانًا وبدون تسجيل، ويعمل باللغتين.',
      'hero.pill1': '20 مولّدًا',
      'hero.pill2': 'بدون تسجيل',
      'hero.pill3': 'PNG · SVG · PDF',
      'hero.pill4': 'يعمل دون إنترنت',
      'trust.free': 'مجاني',
      'trust.signup': 'بلا تسجيل',
      'trust.watermark': 'بلا علامة مائية',
      'trust.browser': 'يعمل في متصفحك',
      'trust.languages': 'العربية والإنجليزية',
      'hero.cta': 'اختر المولّد',
      'hero.cta2': 'اقرأ رمز QR',
      'gen.title': '20 مولد باركود QR',
      'gen.lede': 'اختر ما تريد مشاركته. كل مولد ينشئ باركود QR حقيقيًا قابلًا للمسح مع معاينة مباشرة وتنزيل.',
      'style.title': 'التصميم والألوان',
      'style.dots': 'شكل النقاط',
      'style.corners': 'شكل الزوايا',
      'style.presets': 'ألوان جاهزة',
      'style.fg': 'لون الرمز',
      'style.bg': 'الخلفية',
      'style.size': 'حجم التصدير',
      'style.logo': 'شعار في الوسط',
      'style.logoFile': 'صورتك',
      'style.logoHint': 'إضافة شعار تفعّل تصحيح الأخطاء العالي ليبقى الرمز قابلًا للمسح. صورة PNG مربعة هي الأفضل.',
      'style.contrast': 'الألوان متقاربة جدًا — قد لا يعمل مسح الرمز.',
      'logo.none': 'بدون',
      'logo.mark': 'شعار QR Generator',
      'logo.upload': 'ارفع شعارك…',
      'size.400': '400 بكسل',
      'size.600': '600 بكسل',
      'size.1000': '1000 بكسل',
      'dots.square': 'مربعة',
      'dots.rounded': 'دائرية الحواف',
      'dots.dots': 'ناعمة',
      'corners.square': 'مربعة',
      'corners.rounded': 'دائرية الحواف',
      'corners.circle': 'دائرية',
      'preset.teal': 'تركوازي',
      'preset.ink': 'حبري',
      'preset.blue': 'أزرق كلاسيكي',
      'preset.navy': 'كحلي',
      'preset.forest': 'أخضر غامق',
      'preset.olive': 'زيتوني',
      'preset.plum': 'برقوقي',
      'preset.wine': 'نبيذي',
      'preset.slate': 'رمادي مزرق',
      'preset.sand': 'رملي',
      'preset.sunset': 'غروب',
      'preset.amber': 'عنبري',
      'preset.night': 'ليلي',
      'lang.toArabic': 'التبديل إلى العربية',
      'lang.toEnglish': 'التبديل إلى الإنجليزية',
      'guide.label': 'اقرأ الدليل:',
      'url.check': 'يبدو أن هذا ليس عنوان موقع مكتملًا بعد — سيُنشأ الرمز على أي حال من النص الذي كتبته تمامًا.',
      'url.blocked': 'هذا ليس عنوان موقع صحيحًا. روابط javascript: وdata: وvbscript: محظورة، ولا يُنشأ منها أي رمز. احذف هذا الجزء للمتابعة.',
      'preview.title': 'معاينة مباشرة',
      'download.png': 'تنزيل PNG - مجانًا',
      'download.svg': 'تنزيل SVG',
      'download.pdf': 'تنزيل PDF',
      'download.copy': 'نسخ المحتوى',
      'download.hint': 'PNG للشاشات والطباعة · SVG متجهي · PDF صفحة A4 جاهزة.',
      'reader.title': 'قارئ رمز QR',
      'reader.lede': 'امسح بالكاميرا أو ارفع صورة. يُقرأ الرمز داخل متصفحك ولا تُرفع الصورة إلى أي مكان.',
      'reader.drop': 'أفلت صورة أو اضغط للاختيار',
      'reader.dropHint': 'PNG أو JPG أو WebP حتى 10 ميجابايت',
      'reader.cameraHint': 'معاينة الكاميرا',
      'reader.start': 'تشغيل الكاميرا',
      'reader.stop': 'إيقاف الكاميرا',
      'reader.cameraNote': 'تبقى الكاميرا على جهازك، ويمكنك إيقافها في أي وقت.',
      'reader.empty': 'ستظهر النتيجة هنا',
      'reader.content': 'المحتوى المقروء',
      'reader.copy': 'نسخ النتيجة',
      'reader.open': 'فتح الرابط',
      'how.title': 'كيف يعمل QR Generator',
      'how.s1t': 'اختر المولّد',
      'how.s1p': 'عشرون أداة تغطي الروابط والواي فاي وبطاقات التواصل وقوائم الطعام والمواعيد والحسابات والمدفوعات.',
      'how.s2t': 'أدخل تفاصيلك',
      'how.s2p': 'اكتب بالعربية أو الإنجليزية. يتحدث الرمز أثناء الكتابة مع ألوان وأشكال نقاط وشعار في الوسط.',
      'how.s3t': 'نزّل وامسح',
      'how.s3p': 'احفظ PNG أو SVG أو ملف PDF جاهزًا للطباعة. جرّبه بهاتفك قبل الطباعة أو المشاركة.',
      'faq.title': 'الأسئلة الشائعة',
      'faq.q1': 'هل QR Generator مجاني حقًا؟',
      'faq.a1': 'نعم. كل المولّدات والقارئ مجانية، بدون حساب أو علامة مائية أو حد لعدد الرموز التي تنشئها.',
      'faq.q2': 'هل يدعم اللغة العربية؟',
      'faq.a2': 'يتحول الموقع بالكامل بين العربية والإنجليزية بما في ذلك الاتجاه من اليمين إلى اليسار، ويُرمّز النص العربي داخل الرمز بترميز UTF-8 ليظهر صحيحًا على الهواتف.',
      'faq.q3': 'هل تنتهي صلاحية رموزي؟',
      'faq.a3': 'لا. المحتوى محفوظ داخل الرمز نفسه، لذا يعمل دائمًا ولا يعتمد على خوادمنا.',
      'faq.q4': 'هل تُرفع بياناتي؟',
      'faq.a4': 'لا. تُرسم الرموز في متصفحك، ويقرأ القارئ الصور محليًا، ولا يُرسل أي شيء تكتبه أو تمسحه إلى أي مكان.',
      'faq.q5': 'أي صيغة تنزيل أختار؟',
      'faq.a5': 'PNG أفضل للشاشات ومنشورات التواصل، وSVG للمصممين والطباعة الكبيرة، وملف PDF يمنحك صفحة A4 جاهزة للملصقات ولوحات الطاولات.',
      'faq.q6': 'لماذا يبقى الرمز قابلًا للمسح مع شعار؟',
      'faq.a6': 'إضافة الشعار تفعّل تصحيح الأخطاء العالي، فيستطيع الهاتف إعادة بناء الأجزاء المخفية. أبقِ الشعار أقل من خُمس مساحة الرمز تقريبًا.',
      'footer.tagline': 'رموز QR مجانية بالعربية والإنجليزية، تُنشأ في متصفحك.',
      'footer.note': 'بدون تسجيل · بدون علامة مائية · عربي وإنجليزي',
      'footer.generator': 'المولّدات',
      'footer.guides': 'الأدلة',
      'footer.about': 'من نحن',
      'footer.contact': 'اتصل بنا',
      'footer.privacy': 'سياسة الخصوصية',
      'footer.cookieSettings': 'إعدادات ملفات تعريف الارتباط',
      'a11y.skip': 'انتقل إلى المحتوى',
      'lang.switch': 'تغيير اللغة',
      'status.empty': 'أكمل الحقول لإنشاء رمزك.',
      'status.png': 'تم تنزيل PNG — تحقق من مجلد التنزيلات.',
      'status.svg': 'تم تنزيل SVG — متجهي ويكبر بأي حجم.',
      'status.pdf': 'تم تنزيل PDF — صفحة A4 جاهزة للطباعة.',
      'status.copy': 'تم نسخ المحتوى.',
      'status.copyFail': 'تعذّر النسخ. حدّد النص وانسخه يدويًا.',
      'status.exportFail': 'حدث خطأ أثناء التصدير. حاول مرة أخرى.',
      'status.tooLong': 'هذا المحتوى أطول من أن يتسع في رمز QR واحد. اختصره قليلًا وستعود أزرار التنزيل.',
      'menu.items': 'الأطباق والأسعار',
      'menu.dish': 'اسم الطبق',
      'menu.price': 'السعر',
      'menu.add': '+ إضافة طبق آخر',
      'menu.remove': 'حذف الطبق',
      'menu.hint': 'أضف طبقًا واحدًا في كل صف. تُتجاهل الصفوف الفارغة.',
      'status.logoBig': 'الشعار أكبر من 3 ميجابايت — استخدم صورة أصغر.',
      'status.logoBad': 'تعذّر قراءة الصورة. جرّب PNG أو JPG.',
      'placeholder.title': 'QR Generator',
      'placeholder.hint': 'أكمل الحقول لرؤية رمزك',
      'type.link': 'رابط',
      'type.wifi': 'شبكة واي فاي',
      'type.contact': 'بطاقة تواصل',
      'type.email': 'بريد إلكتروني',
      'type.phone': 'رقم هاتف',
      'type.sms': 'رسالة نصية',
      'type.geo': 'موقع',
      'type.event': 'موعد',
      'type.text': 'نص',
      'reader.decoded': 'تم قراءة الرمز.',
      'reader.notFound': 'لم يُعثر على رمز في الصورة. جرّب صورة أوضح وبزاوية مستقيمة.',
      'reader.chooseImage': 'اختر ملف صورة (PNG أو JPG أو WebP).',
      'reader.reading': 'جارٍ قراءة الصورة…',
      'reader.imageBad': 'تعذّر فتح الصورة. جرّب ملفًا آخر.',
      'reader.loadFail': 'تعذّر تحميل القارئ. أعد تحميل الصفحة وحاول مرة أخرى.',
      'reader.stopped': 'تم إيقاف الكاميرا.',
      'reader.cameraBlocked': 'تم حظر الوصول إلى الكاميرا. اسمح بالوصول من إعدادات المتصفح ثم حاول مرة أخرى — أو ارفع صورة بدلًا من ذلك.',
      'reader.cameraInsecure': 'تحتاج الكاميرا إلى اتصال آمن عبر HTTPS. افتح الصفحة عبر HTTPS، أو ارفع صورة بدلًا من ذلك.',
      'reader.cameraNone': 'لا توجد كاميرا في هذا الجهاز. يمكنك رفع صورة بدلًا من ذلك.',
      'reader.cameraBusy': 'الكاميرا مستخدمة في تطبيق آخر. أغلقه ثم حاول مرة أخرى.',
      'reader.cameraFail': 'تعذّر تشغيل الكاميرا. يمكنك رفع صورة بدلًا من ذلك.',
      'reader.cameraOff': 'هذا المتصفح لا يدعم الوصول إلى الكاميرا. ارفع صورة بدلًا من ذلك.',
      'reader.copied': 'تم نسخ النتيجة.'
    }
  };

  /* ================================================================ helpers */

  /* Language order: an explicit ?lang= link (used by the hreflang versions),
     then the visitor's saved choice, then the browser's own language list, and
     English if none of them is Arabic. The toggle writes the choice back to
     local storage, so a visitor who switches keeps that choice on every page. */
  var lang = (function () {
    // /ar/ is a real Arabic page, so its address decides the language there
    // whatever the visitor saved before.
    if (/^\/ar(\/|$)/.test(window.location.pathname)) { return 'ar'; }
    var fromUrl = /[?&]lang=(ar|en)\b/.exec(window.location.search);
    if (fromUrl) { return fromUrl[1]; }
    try {
      var saved = window.localStorage.getItem('qrgen-lang');
      if (saved === 'ar' || saved === 'en') { return saved; }
    } catch (error) { /* storage can be blocked */ }
    var list = (navigator.languages && navigator.languages.length)
      ? navigator.languages
      : [navigator.language || ''];
    for (var i = 0; i < list.length; i++) {
      if (String(list[i]).toLowerCase().indexOf('ar') === 0) { return 'ar'; }
    }
    return 'en';
  })();

  function t(key) {
    var table = STRINGS[lang] || STRINGS.en;
    return Object.prototype.hasOwnProperty.call(table, key) ? table[key] : (STRINGS.en[key] || key);
  }

  function L(value) {
    if (!value) { return ''; }
    return typeof value === 'string' ? value : (value[lang] || value.en || '');
  }

  function trim(value) { return value == null ? '' : String(value).trim(); }

  function escapeHTML(value) {
    return String(value == null ? '' : value)
      .replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;')
      .replace(/"/g, '&quot;');
  }

  /* A gentle check for the URL tool: it never blocks anything, it only tells
     the visitor that what they typed will be encoded as-is. */
  function looksLikeUrl(raw) {
    var value = trim(raw);
    if (!value || /\s/.test(value)) { return false; }
    var rest = value.replace(/^[a-zA-Z][a-zA-Z0-9+.-]*:\/\//, '');
    var host = rest.split(/[/?#]/)[0].replace(/:\d+$/, '');
    if (!host) { return false; }
    return /^[^\s.]+(\.[^\s.]+)+$/.test(host) ||
      /^localhost$/i.test(host) ||
      /^\d{1,3}(\.\d{1,3}){3}$/.test(host);
  }

  function blockedUrl(raw) {
    return /^(?:javascript|data|vbscript):/i.test(trim(raw));
  }

  /* True when the open tool has a URL field holding a script or data scheme.
     Such a value must never reach a QR code, so exports stay disabled. */
  function urlFieldBlocked() {
    var tool = toolById(active);
    if (!tool) { return false; }
    return tool.fields.some(function (field) {
      return field.type === 'url' && blockedUrl(state[active][field.k] || '');
    });
  }

  function normalizeUrl(raw) {
    var value = trim(raw);
    if (!value || blockedUrl(value)) { return ''; }
    if (/^[a-zA-Z][a-zA-Z0-9+.-]*:/.test(value)) { return value; }
    return 'https://' + value;
  }

  function digitsOnly(raw) { return trim(raw).replace(/[^\d]/g, ''); }

  function normalizePhone(raw) {
    var value = trim(raw);
    if (!value) { return ''; }
    var plus = value.charAt(0) === '+';
    return (plus ? '+' : '') + digitsOnly(value);
  }

  function escapeWifi(value) {
    return trim(value).replace(/([\\;,:"])/g, '\\$1');
  }

  function escapeVCard(value) {
    return trim(value)
      .replace(/\\/g, '\\\\').replace(/;/g, '\\;').replace(/,/g, '\\,')
      .replace(/\r?\n/g, '\\n');
  }

  function icsDate(value) {
    var raw = trim(value).replace(/[^\dT]/g, '');
    var match = /^(\d{4})(\d{2})(\d{2})T(\d{2})(\d{2})/.exec(raw);
    if (!match) { return ''; }
    return match[1] + match[2] + match[3] + 'T' + match[4] + match[5] + '00';
  }

  function joined(lines) {
    return lines.filter(function (line) { return line !== ''; }).join('\r\n');
  }

  /* iCalendar helpers. Apple Calendar and Google Calendar expect a complete
     VCALENDAR file, CRLF line endings, escaped text and folded long lines. */

  function icsText(value) {
    return trim(value)
      .replace(/\\/g, '\\\\')
      .replace(/;/g, '\\;')
      .replace(/,/g, '\\,')
      .replace(/\r?\n/g, '\\n');
  }

  // Keep the timestamp stable for one event, so the same details always produce
  // the same code instead of a fresh DTSTAMP on every keystroke.
  var icsStampCache = {};

  function icsStamp(key) {
    if (icsStampCache[key]) { return icsStampCache[key]; }
    var d = new Date();
    var pad = function (n) { return (n < 10 ? '0' : '') + n; };
    var value = d.getUTCFullYear() + pad(d.getUTCMonth() + 1) + pad(d.getUTCDate()) + 'T' +
      pad(d.getUTCHours()) + pad(d.getUTCMinutes()) + pad(d.getUTCSeconds()) + 'Z';
    icsStampCache[key] = value;
    return value;
  }

  function icsUid(seed) {
    var hash = 0;
    for (var i = 0; i < seed.length; i++) { hash = (hash * 31 + seed.charCodeAt(i)) >>> 0; }
    return hash.toString(16) + '-' + seed.length + '@qr-generator';
  }

  function icsFold(line) {
    var parts = [], current = '', bytes = 0;
    for (var i = 0; i < line.length; i++) {
      var code = line.codePointAt ? line.codePointAt(i) : line.charCodeAt(i);
      var chunk = line.charAt(i);
      var size = 1;
      if (code > 0xFFFF) { chunk += line.charAt(i + 1); i++; size = 4; }
      else if (code > 0x7FF) { size = 3; }
      else if (code > 0x7F) { size = 2; }
      if (bytes + size > 73) {
        parts.push(current);
        current = ' ';
        bytes = 1;
      }
      current += chunk;
      bytes += size;
    }
    parts.push(current);
    return parts.join('\r\n');
  }

  /* ================================================================ tools */

  var SOCIAL = {
    instagram: 'https://instagram.com/',
    facebook: 'https://facebook.com/',
    x: 'https://x.com/',
    tiktok: 'https://tiktok.com/@',
    linkedin: 'https://linkedin.com/in/',
    youtube: 'https://youtube.com/@',
    snapchat: 'https://snapchat.com/add/'
  };

  var TOOLS = [
    {
      id: 'url', icon: 'link',
      name: { en: 'URL', ar: 'رابط' },
      desc: { en: 'Open a website or landing page', ar: 'افتح موقعًا أو صفحة هبوط' },
      fields: [
        { k: 'url', type: 'url', full: true, label: { en: 'Website address', ar: 'عنوان الموقع' }, ph: { en: 'https://example.com', ar: 'https://example.com' }, hint: { en: 'We add https:// if you leave it out.', ar: 'نضيف https:// تلقائيًا إن لم تكتبه.' } }
      ],
      build: function (v) { return normalizeUrl(v.url); }
    },
    {
      id: 'text', icon: 'text',
      name: { en: 'Text', ar: 'نص' },
      desc: { en: 'Notes, codes and instructions', ar: 'ملاحظات وأكواد وتعليمات' },
      fields: [
        { k: 'text', type: 'textarea', full: true, rows: 6, label: { en: 'Text', ar: 'النص' }, ph: { en: 'Any note, address or coupon code', ar: 'أي ملاحظة أو عنوان أو كود خصم' } }
      ],
      build: function (v) { return trim(v.text); }
    },
    {
      id: 'email', icon: 'email',
      name: { en: 'Email', ar: 'بريد إلكتروني' },
      desc: { en: 'A ready-to-send message in one scan', ar: 'رسالة جاهزة للإرسال بمسح واحد' },
      fields: [
        { k: 'to', type: 'email', full: true, label: { en: 'Send to', ar: 'إرسال إلى' }, ph: { en: 'hello@example.com', ar: 'hello@example.com' } },
        { k: 'subject', type: 'text', full: true, label: { en: 'Subject', ar: 'الموضوع' }, ph: { en: 'Hello from your QR code', ar: 'مرحبًا من رمز QR' } },
        { k: 'body', type: 'textarea', full: true, rows: 4, label: { en: 'Message', ar: 'الرسالة' }, ph: { en: 'The email body your customer will see', ar: 'نص الرسالة التي سيراها العميل' } }
      ],
      build: function (v) {
        var to = trim(v.to);
        if (!to) { return ''; }
        var query = [];
        if (trim(v.subject)) { query.push('subject=' + encodeURIComponent(trim(v.subject))); }
        if (trim(v.body)) { query.push('body=' + encodeURIComponent(trim(v.body))); }
        return 'mailto:' + to + (query.length ? '?' + query.join('&') : '');
      }
    },
    {
      id: 'phone', icon: 'phone',
      name: { en: 'Phone', ar: 'هاتف' },
      desc: { en: 'One-tap calling', ar: 'اتصال بلمسة واحدة' },
      fields: [
        { k: 'number', type: 'tel', full: true, label: { en: 'Phone number', ar: 'رقم الهاتف' }, ph: { en: '+971 50 123 4567', ar: '+971 50 123 4567' }, hint: { en: 'Include the country code so the code works abroad.', ar: 'أضف رمز الدولة ليعمل الرمز خارج بلدك.' } }
      ],
      build: function (v) {
        var number = normalizePhone(v.number);
        return number ? 'tel:' + number : '';
      }
    },
    {
      id: 'sms', icon: 'sms',
      name: { en: 'SMS', ar: 'رسالة نصية' },
      desc: { en: 'A text message ready to send', ar: 'رسالة نصية جاهزة للإرسال' },
      fields: [
        { k: 'number', type: 'tel', full: true, label: { en: 'Send to', ar: 'إرسال إلى' }, ph: { en: '+971 50 123 4567', ar: '+971 50 123 4567' } },
        { k: 'message', type: 'textarea', full: true, rows: 3, label: { en: 'Message', ar: 'الرسالة' }, ph: { en: 'The message that opens on the phone', ar: 'الرسالة التي ستظهر على الهاتف' }, hint: { en: 'Opens Messages on iPhone and Android with this text ready to send.', ar: 'يفتح تطبيق الرسائل على iPhone وAndroid مع النص جاهزًا للإرسال.' } }
      ],
      build: function (v) {
        var number = normalizePhone(v.number);
        if (!number) { return ''; }
        // sms: with a body parameter opens on iPhone and Android (SMSTO: is Android only).
        var body = trim(v.message);
        return 'sms:' + number + (body ? '?body=' + encodeURIComponent(body) : '');
      }
    },
    {
      id: 'whatsapp', icon: 'whatsapp',
      name: { en: 'WhatsApp', ar: 'واتساب' },
      desc: { en: 'Start a chat with you', ar: 'ابدأ محادثة معك' },
      fields: [
        { k: 'number', type: 'tel', full: true, label: { en: 'WhatsApp number', ar: 'رقم واتساب' }, ph: { en: '971501234567', ar: '971501234567' }, hint: { en: 'Country code first, digits only - 971501234567 for a UAE number.', ar: 'رمز الدولة أولًا وأرقام فقط — مثال 971501234567.' } },
        { k: 'message', type: 'textarea', full: true, rows: 3, label: { en: 'Pre-filled message (optional)', ar: 'رسالة مسبقة (اختياري)' }, ph: { en: 'Hi! I would like to book a table.', ar: 'مرحبًا! أود حجز طاولة.' } }
      ],
      build: function (v) {
        var number = digitsOnly(v.number);
        if (!number) { return ''; }
        return 'https://wa.me/' + number + (trim(v.message) ? '?text=' + encodeURIComponent(trim(v.message)) : '');
      }
    },
    {
      id: 'wifi', icon: 'wifi',
      name: { en: 'WiFi', ar: 'واي فاي' },
      desc: { en: 'Guests join your network without typing', ar: 'ضيوفك يتصلون دون كتابة كلمة المرور' },
      fields: [
        { k: 'ssid', type: 'text', label: { en: 'Network name (SSID)', ar: 'اسم الشبكة' }, ph: { en: 'CafeGuest', ar: 'CafeGuest' } },
        { k: 'password', type: 'text', label: { en: 'Password', ar: 'كلمة المرور' }, ph: { en: 'Network password', ar: 'كلمة مرور الشبكة' } },
        { k: 'security', type: 'select', label: { en: 'Security', ar: 'نوع الحماية' }, options: [
          { value: 'WPA', label: { en: 'WPA / WPA2 / WPA3', ar: 'WPA / WPA2 / WPA3' } },
          { value: 'WEP', label: { en: 'WEP', ar: 'WEP' } },
          { value: 'nopass', label: { en: 'No password', ar: 'بدون كلمة مرور' } }
        ] },
        { k: 'hidden', type: 'checkbox', full: true, label: { en: 'Hidden network', ar: 'شبكة مخفية' } }
      ],
      build: function (v) {
        var ssid = trim(v.ssid);
        if (!ssid) { return ''; }
        var security = v.security || 'WPA';
        var pass = security === 'nopass' ? '' : escapeWifi(v.password);
        return 'WIFI:T:' + security + ';S:' + escapeWifi(ssid) + ';P:' + pass + ';' + (v.hidden ? 'H:true;' : '') + ';';
      }
    },
    {
      id: 'vcard', icon: 'contact',
      name: { en: 'Contact card', ar: 'بطاقة تواصل' },
      desc: { en: 'Save your details in one tap', ar: 'احفظ بياناتك بلمسة واحدة' },
      fields: [
        { k: 'first', type: 'text', label: { en: 'First name', ar: 'الاسم الأول' }, ph: { en: 'Alex', ar: 'أحمد' } },
        { k: 'last', type: 'text', label: { en: 'Last name', ar: 'اسم العائلة' }, ph: { en: 'Morgan', ar: 'محمد' } },
        { k: 'org', type: 'text', label: { en: 'Company', ar: 'الشركة' }, ph: { en: 'Morgan Studio', ar: 'استوديو النور' } },
        { k: 'title', type: 'text', label: { en: 'Job title', ar: 'المسمى الوظيفي' }, ph: { en: 'Designer', ar: 'مصمم' } },
        { k: 'phone', type: 'tel', label: { en: 'Phone', ar: 'الهاتف' }, ph: { en: '+971 50 123 4567', ar: '+971 50 123 4567' } },
        { k: 'email', type: 'email', label: { en: 'Email', ar: 'البريد الإلكتروني' }, ph: { en: 'alex@example.com', ar: 'ahmed@example.com' } },
        { k: 'website', type: 'url', label: { en: 'Website', ar: 'الموقع' }, ph: { en: 'https://example.com', ar: 'https://example.com' } },
        { k: 'city', type: 'text', label: { en: 'City', ar: 'المدينة' }, ph: { en: 'Dubai', ar: 'دبي' } },
        { k: 'country', type: 'text', label: { en: 'Country', ar: 'الدولة' }, ph: { en: 'United Arab Emirates', ar: 'الإمارات' } },
        { k: 'note', type: 'text', full: true, label: { en: 'Note', ar: 'ملاحظة' }, ph: { en: 'Open Sunday to Thursday, 9-5', ar: 'مفتوح من الأحد إلى الخميس، 9-5' } }
      ],
      build: function (v) {
        var first = trim(v.first), last = trim(v.last);
        if (!first && !last && !trim(v.org) && !trim(v.phone) && !trim(v.email)) { return ''; }
        var lines = ['BEGIN:VCARD', 'VERSION:3.0'];
        lines.push('N:' + escapeVCard(last) + ';' + escapeVCard(first) + ';;;');
        lines.push('FN:' + escapeVCard((first + ' ' + last).trim()));
        if (trim(v.org)) { lines.push('ORG:' + escapeVCard(v.org)); }
        if (trim(v.title)) { lines.push('TITLE:' + escapeVCard(v.title)); }
        if (trim(v.phone)) { lines.push('TEL;TYPE=CELL:' + normalizePhone(v.phone)); }
        if (trim(v.email)) { lines.push('EMAIL:' + trim(v.email)); }
        if (trim(v.website)) { lines.push('URL:' + normalizeUrl(v.website)); }
        if (trim(v.city) || trim(v.country)) {
          lines.push('ADR;TYPE=WORK:;;;' + escapeVCard(v.city) + ';;;' + escapeVCard(v.country));
        }
        if (trim(v.note)) { lines.push('NOTE:' + escapeVCard(v.note)); }
        lines.push('END:VCARD');
        return lines.join('\r\n');
      }
    },
    {
      id: 'location', icon: 'pin',
      name: { en: 'Location', ar: 'موقع' },
      desc: { en: 'Directions in the map app', ar: 'الاتجاهات في تطبيق الخرائط' },
      fields: [
        { k: 'place', type: 'text', full: true, label: { en: 'Place or address', ar: 'المكان أو العنوان' }, ph: { en: 'Dubai Mall, Financial Center Road', ar: 'دبي مول، شارع المركز المالي' } },
        { k: 'coords', type: 'text', full: true, label: { en: 'Coordinates (optional)', ar: 'الإحداثيات (اختياري)' }, ph: { en: '25.1972,55.2744', ar: '25.1972,55.2744' }, hint: { en: 'Coordinates open the map exactly; an address opens a map search.', ar: 'تفتح الإحداثيات الموقع بدقة، أما العنوان فيفتح بحثًا في الخرائط.' } }
      ],
      build: function (v) {
        var coords = trim(v.coords).replace(/\s+/g, '');
        if (/^-?\d{1,3}(\.\d+)?,-?\d{1,3}(\.\d+)?$/.test(coords)) { return 'geo:' + coords; }
        var place = trim(v.place);
        if (!place) { return ''; }
        return 'https://www.google.com/maps/search/?api=1&query=' + encodeURIComponent(place);
      }
    },
    {
      id: 'event', icon: 'calendar',
      name: { en: 'Event', ar: 'موعد' },
      desc: { en: 'An invitation that adds itself to the calendar', ar: 'دعوة تُضاف إلى التقويم تلقائيًا' },
      fields: [
        { k: 'title', type: 'text', full: true, label: { en: 'Event name', ar: 'اسم المناسبة' }, ph: { en: 'Product launch', ar: 'إطلاق المنتج' } },
        { k: 'start', type: 'datetime-local', label: { en: 'Starts', ar: 'البداية' } },
        { k: 'end', type: 'datetime-local', label: { en: 'Ends (optional)', ar: 'النهاية (اختياري)' } },
        { k: 'place', type: 'text', full: true, label: { en: 'Venue', ar: 'المكان' }, ph: { en: 'Dubai World Trade Centre', ar: 'مركز دبي التجاري العالمي' } },
        { k: 'note', type: 'textarea', full: true, rows: 3, label: { en: 'Description', ar: 'الوصف' }, ph: { en: 'What guests should know', ar: 'ما يجب أن يعرفه الضيوف' } }
      ],
      build: function (v) {
        var title = trim(v.title), start = icsDate(v.start);
        if (!title && !start) { return ''; }
        var end = icsDate(v.end);
        var uid = icsUid(title + '|' + start + '|' + trim(v.place));
        var lines = [
          'BEGIN:VCALENDAR',
          'VERSION:2.0',
          'PRODID:-//QR Generator//Event QR code//EN',
          'CALSCALE:GREGORIAN',
          'METHOD:PUBLISH',
          'BEGIN:VEVENT',
          'UID:' + uid,
          'DTSTAMP:' + icsStamp(uid)
        ];
        if (title) { lines.push('SUMMARY:' + icsText(title)); }
        if (start) { lines.push('DTSTART:' + start); }
        if (end) { lines.push('DTEND:' + end); }
        if (trim(v.place)) { lines.push('LOCATION:' + icsText(v.place)); }
        if (trim(v.note)) { lines.push('DESCRIPTION:' + icsText(v.note)); }
        lines.push('END:VEVENT', 'END:VCALENDAR');
        return lines.map(icsFold).join('\r\n');
      }
    },
    {
      id: 'menu', icon: 'menu', custom: 'menu',
      name: { en: 'Menu', ar: 'قائمة طعام' },
      desc: { en: 'Dishes and prices, one row at a time', ar: 'الأطباق والأسعار صفًا بصف' },
      fields: [
        { k: 'name', type: 'text', full: true, label: { en: 'Restaurant or cafe name', ar: 'اسم المطعم أو المقهى' }, ph: { en: 'Bella Vista', ar: 'بيتزا النخيل' } }
      ],
      build: function (v) {
        var name = trim(v.name);
        var items = (v.items || []).map(function (item) {
          var dish = trim(item.name);
          if (!dish) { return ''; }
          var price = trim(item.price);
          return price ? dish + ' — ' + price : dish;
        }).filter(Boolean);
        if (!name && !items.length) { return ''; }
        return [name, items.join('\n')].filter(Boolean).join('\n\n');
      }
    },
    {
      id: 'coupon', icon: 'coupon',
      name: { en: 'Coupon', ar: 'كوبون خصم' },
      desc: { en: 'An offer and discount code', ar: 'عرض وكود خصم' },
      fields: [
        { k: 'code', type: 'text', label: { en: 'Coupon code', ar: 'كود الخصم' }, ph: { en: 'SAVE20', ar: 'SAVE20' } },
        { k: 'offer', type: 'text', label: { en: 'Offer', ar: 'العرض' }, ph: { en: '20% off all orders', ar: 'خصم 20% على جميع الطلبات' } },
        { k: 'expiry', type: 'text', label: { en: 'Valid until (optional)', ar: 'صالح حتى (اختياري)' }, ph: { en: '2026-12-31', ar: '2026-12-31' } },
        { k: 'website', type: 'url', label: { en: 'Website (optional)', ar: 'الموقع (اختياري)' }, ph: { en: 'https://example.com', ar: 'https://example.com' } }
      ],
      build: function (v) {
        var code = trim(v.code);
        if (!code) { return ''; }
        var lines = ['COUPON: ' + code];
        if (trim(v.offer)) { lines.push(trim(v.offer)); }
        if (trim(v.expiry)) { lines.push('Valid until ' + trim(v.expiry)); }
        if (trim(v.website)) { lines.push(normalizeUrl(v.website)); }
        return lines.join('\n');
      }
    },
    {
      id: 'social', icon: 'social',
      name: { en: 'Social profile', ar: 'حساب تواصل' },
      desc: { en: 'Open your profile on social media', ar: 'افتح ملفك على شبكات التواصل' },
      fields: [
        { k: 'platform', type: 'select', label: { en: 'Platform', ar: 'المنصة' }, options: [
          { value: 'instagram', label: 'Instagram' },
          { value: 'facebook', label: 'Facebook' },
          { value: 'x', label: 'X (Twitter)' },
          { value: 'tiktok', label: 'TikTok' },
          { value: 'linkedin', label: 'LinkedIn' },
          { value: 'youtube', label: 'YouTube' },
          { value: 'snapchat', label: 'Snapchat' }
        ] },
        { k: 'username', type: 'text', label: { en: 'Username or profile link', ar: 'اسم المستخدم أو رابط الملف' }, ph: { en: '@yourname', ar: '@yourname' } }
      ],
      build: function (v) {
        var user = trim(v.username);
        if (!user) { return ''; }
        if (/^https?:\/\//i.test(user)) { return user; }
        var base = SOCIAL[v.platform] || SOCIAL.instagram;
        return base + user.replace(/^@/, '');
      }
    },
    {
      id: 'telegram', icon: 'telegram',
      name: { en: 'Telegram', ar: 'تلغرام' },
      desc: { en: 'Open a chat or channel', ar: 'افتح محادثة أو قناة' },
      fields: [
        { k: 'username', type: 'text', label: { en: 'Username', ar: 'اسم المستخدم' }, ph: { en: '@yourchannel', ar: '@yourchannel' } },
        { k: 'message', type: 'textarea', full: true, rows: 3, label: { en: 'Message (optional)', ar: 'رسالة (اختياري)' }, ph: { en: 'Hello!', ar: 'مرحبًا!' } }
      ],
      build: function (v) {
        var user = trim(v.username).replace(/^@/, '').replace(/^https?:\/\/t\.me\//i, '');
        if (!user) { return ''; }
        return 'https://t.me/' + user + (trim(v.message) ? '?text=' + encodeURIComponent(trim(v.message)) : '');
      }
    },
    {
      id: 'review', icon: 'review',
      name: { en: 'Google review', ar: 'تقييم Google' },
      desc: { en: 'Open your review page in one scan', ar: 'افتح صفحة تقييمك بمسح واحد' },
      fields: [
        { k: 'link', type: 'url', full: true, label: { en: 'Google review link', ar: 'رابط تقييم Google' }, ph: { en: 'https://g.page/r/XXXXXXXX/review', ar: 'https://g.page/r/XXXXXXXX/review' }, hint: { en: 'In your Google Business Profile choose “Ask for reviews” and copy the short link — it looks like g.page/r/…/review. The code opens the review form straight away.', ar: 'من ملف نشاطك التجاري على Google اختر «اطلب تقييمات» ثم انسخ الرابط القصير، ويبدو بهذا الشكل g.page/r/…/review. يفتح الرمز نموذج التقييم مباشرة.' } }
      ],
      build: function (v) {
        var link = trim(v.link);
        if (!link) { return ''; }
        if (!/^https?:\/\//i.test(link)) { link = 'https://' + link; }
        return link;
      }
    },
    {
      id: 'video', icon: 'video',
      name: { en: 'Video', ar: 'فيديو' },
      desc: { en: 'A video link that can start at a set time', ar: 'رابط فيديو يبدأ من وقت محدد' },
      fields: [
        { k: 'url', type: 'url', full: true, label: { en: 'Video link', ar: 'رابط الفيديو' }, ph: { en: 'https://youtube.com/watch?v=…', ar: 'https://youtube.com/watch?v=…' } },
        { k: 'start', type: 'number', label: { en: 'Start at (seconds)', ar: 'البدء عند (ثانية)' }, ph: { en: '0', ar: '0' } }
      ],
      build: function (v) {
        var url = normalizeUrl(v.url);
        if (!url) { return ''; }
        var start = parseInt(v.start, 10);
        if (!start || start < 1) { return url; }
        return url + (url.indexOf('?') > -1 ? '&' : '?') + 't=' + start;
      }
    },
    {
      id: 'app', icon: 'app',
      name: { en: 'App', ar: 'تطبيق' },
      desc: { en: 'Send people to your app store page', ar: 'وجّه الناس إلى صفحة تطبيقك' },
      fields: [
        { k: 'platform', type: 'select', label: { en: 'Store', ar: 'المتجر' }, options: [
          { value: 'ios', label: 'App Store (iOS)' },
          { value: 'android', label: 'Google Play (Android)' },
          { value: 'web', label: { en: 'Web app', ar: 'تطبيق ويب' } }
        ] },
        { k: 'url', type: 'url', full: true, label: { en: 'Store link', ar: 'رابط المتجر' }, ph: { en: 'https://apps.apple.com/app/id123456789', ar: 'https://apps.apple.com/app/id123456789' }, hint: { en: 'One code opens one store - make a second code for the other platform.', ar: 'كل رمز يفتح متجرًا واحدًا — أنشئ رمزًا ثانيًا للمنصة الأخرى.' } }
      ],
      build: function (v) { return normalizeUrl(v.url); }
    },
    {
      id: 'bitcoin', icon: 'bitcoin',
      name: { en: 'Bitcoin', ar: 'بيتكوين' },
      desc: { en: 'A crypto payment address and amount', ar: 'عنوان دفع وعملة رقمية ومبلغ' },
      fields: [
        { k: 'address', type: 'text', full: true, label: { en: 'Bitcoin address', ar: 'عنوان بيتكوين' }, ph: { en: 'bc1q…', ar: 'bc1q…' } },
        { k: 'amount', type: 'text', label: { en: 'Amount (BTC)', ar: 'المبلغ (BTC)' }, ph: { en: '0.005', ar: '0.005' } },
        { k: 'label', type: 'text', label: { en: 'Label (optional)', ar: 'التسمية (اختياري)' }, ph: { en: 'Donation', ar: 'تبرع' } }
      ],
      build: function (v) {
        var address = trim(v.address);
        if (!address) { return ''; }
        var params = [];
        if (trim(v.amount)) { params.push('amount=' + encodeURIComponent(trim(v.amount))); }
        if (trim(v.label)) { params.push('label=' + encodeURIComponent(trim(v.label))); }
        return 'bitcoin:' + address + (params.length ? '?' + params.join('&') : '');
      }
    },
    {
      id: 'paypal', icon: 'paypal',
      name: { en: 'PayPal', ar: 'باي بال' },
      desc: { en: 'A quick PayPal payment link', ar: 'رابط دفع سريع عبر باي بال' },
      fields: [
        { k: 'username', type: 'text', label: { en: 'PayPal.Me name', ar: 'اسم PayPal.Me' }, ph: { en: 'yourname', ar: 'yourname' } },
        { k: 'amount', type: 'text', label: { en: 'Amount (optional)', ar: 'المبلغ (اختياري)' }, ph: { en: '25', ar: '25' } },
        { k: 'currency', type: 'select', label: { en: 'Currency', ar: 'العملة' }, options: ['USD', 'EUR', 'GBP', 'AED', 'SAR', 'EGP'].map(function (code) {
          return { value: code, label: code };
        }) }
      ],
      build: function (v) {
        var user = trim(v.username).replace(/^@/, '');
        if (!user) { return ''; }
        var amount = trim(v.amount);
        return 'https://paypal.me/' + user + (amount ? '/' + amount + (v.currency || 'USD') : '');
      }
    },
    {
      id: 'document', icon: 'document',
      name: { en: 'Document', ar: 'مستند' },
      desc: { en: 'Link to a PDF or shared file', ar: 'رابط إلى PDF أو ملف مشترك' },
      fields: [
        { k: 'url', type: 'url', full: true, label: { en: 'File link', ar: 'رابط الملف' }, ph: { en: 'https://example.com/menu.pdf', ar: 'https://example.com/menu.pdf' }, hint: { en: 'The file must be public - anyone who scans needs to open it.', ar: 'يجب أن يكون الملف عامًا ليتمكن أي شخص من فتحه بعد المسح.' } }
      ],
      build: function (v) { return normalizeUrl(v.url); }
    }
  ];

  var ICONS = {
    link: '<path d="M10 14a4 4 0 0 1 0-6l2-2a4 4 0 0 1 6 6l-1.5 1.5"/><path d="M14 10a4 4 0 0 1 0 6l-2 2a4 4 0 0 1-6-6l1.5-1.5"/>',
    text: '<path d="M5 7h14M5 12h14M5 17h8"/>',
    email: '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3.5 7 8.5 6 8.5-6"/>',
    phone: '<path d="M5 4h3l2 5-2 1.5a11 11 0 0 0 5 5L15 13l5 2v3a2 2 0 0 1-2 2A15 15 0 0 1 3 6a2 2 0 0 1 2-2z"/>',
    sms: '<path d="M4 5h16v11H9l-5 4V5z"/><path d="M8 9h8M8 12h5"/>',
    whatsapp: '<path d="M20 11.5A8 8 0 0 1 7.6 18L4 19l1.1-3.4A8 8 0 1 1 20 11.5z"/><path d="M9 9.5c0 3 2.5 5.5 5.5 5.5l1-1.5-2-1-.8.8a4.6 4.6 0 0 1-2-2l.8-.8-1-2z"/>',
    wifi: '<path d="M3 9a13 13 0 0 1 18 0"/><path d="M6.5 12.5a8 8 0 0 1 11 0"/><circle cx="12" cy="17" r="1.6" fill="currentColor" stroke="none"/>',
    contact: '<rect x="3" y="5" width="18" height="14" rx="2"/><circle cx="8.5" cy="11" r="2"/><path d="M5.5 16c.6-1.6 1.7-2.4 3-2.4s2.4.8 3 2.4M14 10h4M14 13h4M14 16h2.5"/>',
    pin: '<path d="M12 21s7-5.5 7-11a7 7 0 1 0-14 0c0 5.5 7 11 7 11z"/><circle cx="12" cy="10" r="2.6"/>',
    calendar: '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/><path d="M8 14h3M13 14h3M8 17h3"/>',
    menu: '<path d="M7 3v8a2 2 0 0 0 4 0V3M9 11v10"/><path d="M17 3c-1.5 1.5-2 3-2 6h4v12"/>',
    coupon: '<path d="M4 8a2 2 0 0 1 2-2h12a2 2 0 0 1 2 2v2a2 2 0 0 0 0 4v2a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2v-2a2 2 0 0 0 0-4z"/><path d="M12 7v10" stroke-dasharray="2 3"/>',
    social: '<circle cx="6" cy="12" r="2.5"/><circle cx="18" cy="6" r="2.5"/><circle cx="18" cy="18" r="2.5"/><path d="M8.3 10.7 15.7 7.3M8.3 13.3l7.4 3.4"/>',
    telegram: '<path d="M21 4 3.5 11l5 1.8L11 19l3-4 4.5 3L21 4z"/><path d="m8.5 12.8 8-5.3-5.6 7.6"/>',
    review: '<path d="m12 3.6 2.6 5.3 5.9.9-4.3 4.1 1 5.8-5.2-2.7-5.2 2.7 1-5.8L3.5 9.8l5.9-.9z"/>',
    video: '<rect x="3" y="5" width="13" height="14" rx="2.5"/><path d="m16 10 5-3v10l-5-3z"/><path d="m8.5 9.5 4 2.5-4 2.5z" fill="currentColor" stroke="none"/>',
    app: '<rect x="6" y="3" width="12" height="18" rx="2.5"/><path d="M12 7v7m0 0-3-3m3 3 3-3M10 18h4"/>',
    bitcoin: '<circle cx="12" cy="12" r="9"/><path d="M9 8h4.2a2.4 2.4 0 0 1 0 4.8H9zm0 4.8h4.6a2.4 2.4 0 0 1 0 4.8H9zM10.5 6v2M10.5 16v2"/>',
    paypal: '<rect x="3" y="6" width="18" height="12" rx="2.5"/><path d="M3 10h18M7 15h3"/>',
    document: '<path d="M6 3h7l5 5v13H6z"/><path d="M13 3v5h5M9 13h6M9 16h6"/>'
  };

  function iconSVG(name) {
    return '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">' + (ICONS[name] || ICONS.link) + '</svg>';
  }

  /* ================================================================ state */

  var state = {};
  TOOLS.forEach(function (tool) {
    var values = {};
    (tool.fields || []).forEach(function (field) {
      values[field.k] = field.type === 'checkbox' ? false : (field.type === 'select' ? (field.options[0] && field.options[0].value) || '' : '');
    });
    /* The URL generator starts with the site's own address so a QR code is on
       screen before the visitor types anything, instead of an empty preview. */
    if (tool.id === 'url') { values.url = 'https://easyqr-73ydnd.freebuff.site/'; }
    if (tool.id === 'menu') {
      values.items = [{ name: '', price: '' }, { name: '', price: '' }, { name: '', price: '' }];
    }
    state[tool.id] = values;
  });

  var active = TOOLS[0].id;

  var style = {
    fg: '#111827',
    bg: '#ffffff',
    dot: 'square',
    corner: 'square',
    size: '400',
    logo: 'none',
    logoImage: null,
    logoHref: '',
    logoWidth: 0,
    logoHeight: 0
  };

  var QUIET = 4;

  /* ================================================================ dom */

  var grid = document.getElementById('tool-grid');
  var panel = document.getElementById('tool-panel');
  var canvas = document.getElementById('qr-canvas');
  var statusEl = document.getElementById('status');
  var previewSize = document.getElementById('preview-size');
  var toolTitle = document.getElementById('tool-title');
  var toolDesc = document.getElementById('tool-desc');
  var toolIcon = document.getElementById('tool-icon');
  var toolGuideLink = document.getElementById('tool-guide-link');
  var dotPicker = document.getElementById('dot-picker');
  var cornerPicker = document.getElementById('corner-picker');
  var presetsEl = document.getElementById('presets');
  var qrColorInput = document.getElementById('qr-color');
  var bgColorInput = document.getElementById('bg-color');
  var sizeSelect = document.getElementById('size-select');
  var logoSelect = document.getElementById('logo-select');
  var logoField = document.getElementById('logo-field');
  var logoFile = document.getElementById('logo-file');
  var logoHint = document.getElementById('logo-hint');
  var contrastWarning = document.getElementById('contrast-warning');
  var downloadPng = document.getElementById('dl-png');
  var downloadSvg = document.getElementById('dl-svg');
  var downloadPdf = document.getElementById('dl-pdf');
  var copyBtn = document.getElementById('copy-content');

  function toolById(id) {
    return TOOLS.filter(function (tool) { return tool.id === id; })[0] || null;
  }

  function contentFor(tool, values) {
    try { return tool.build(values || {}).trim(); }
    catch (error) { return ''; }
  }

  function currentContent() { return contentFor(toolById(active), state[active]); }

  /* ================================================================ i18n */

  function renderStatic() {
    document.documentElement.lang = lang;
    document.documentElement.dir = lang === 'ar' ? 'rtl' : 'ltr';
    // A generator page ships its own title and description; only the home
    // page lets the script choose them.
    if (!document.body.getAttribute('data-page-title')) {
      document.title = lang === 'ar'
        ? 'مولد باركود QR مجاني - واي فاي، منيو، واتساب، رابط'
        : 'Free QR Code Generator - WiFi, Menu, WhatsApp, URL | No Signup';
    }
    document.querySelectorAll('[data-i18n]').forEach(function (node) {
      var key = node.getAttribute('data-i18n');
      var text = t(key);
      if (text && node.textContent !== text) { node.textContent = text; }
    });
    var label = document.getElementById('lang-label');
    if (label) { label.textContent = lang === 'ar' ? 'English' : 'العربية'; }
    // The guides are separate pages per language, so the link to their index
    // points at the edition that matches the current language.
    var guidesHref = lang === 'ar' ? '/ar/guides/' : '/guides/';
    document.querySelectorAll('[data-guides-link]').forEach(function (node) {
      if (node.getAttribute('href') !== guidesHref) { node.setAttribute('href', guidesHref); }
    });
    var toggle = document.getElementById('lang-toggle');
    if (toggle) {
      // English and Arabic are separate pages, so the toggle is a link to the
      // other edition rather than a query string on this one.
      toggle.setAttribute('href', document.body.getAttribute('data-alt-href') || (lang === 'ar' ? '/' : '/ar/'));
      toggle.setAttribute('hreflang', lang === 'ar' ? 'en' : 'ar');
      toggle.setAttribute('lang', lang === 'ar' ? 'en' : 'ar');
      toggle.setAttribute('aria-label', t(lang === 'ar' ? 'lang.toEnglish' : 'lang.toArabic'));
    }
    var navToggle = document.getElementById('nav-toggle');
    if (navToggle) { navToggle.setAttribute('aria-label', t('nav.menu')); }
  }

  function setLang(next) {
    if (next !== 'ar' && next !== 'en') { return; }
    lang = next;
    try { window.localStorage.setItem('qrgen-lang', lang); } catch (error) { /* ignore */ }
    renderStatic();
    renderToolGrid();
    renderStyleControls();
    renderPanel();
    updateHeading();
    update();
    refreshReaderLabels();
    message('');
    readerMessage('');
  }

  /* ================================================================ tool grid */

  /* Cards are built as elements and named with textContent, so a translated
     tool name can never be read as markup. The icon is a fixed local SVG. */
  function renderToolGrid() {
    grid.textContent = '';
    TOOLS.forEach(function (tool) {
      var card = document.createElement('a');
      card.className = 'tool-card';
      card.href = toolHref(tool.id);
      card.setAttribute('data-tool', tool.id);

      var icon = document.createElement('span');
      icon.className = 't-icon';
      icon.innerHTML = iconSVG(tool.icon);

      var body = document.createElement('span');
      var name = document.createElement('span');
      name.className = 't-name';
      name.textContent = L(tool.name);
      var desc = document.createElement('span');
      desc.className = 't-desc';
      desc.textContent = L(tool.desc);

      body.appendChild(name);
      body.appendChild(desc);
      card.appendChild(icon);
      card.appendChild(body);
      grid.appendChild(card);
    });
  }

  /* Every generator has its own page, so a card is a real link rather than a
     button that swaps the panel. A few older links still use #gen-<id>, which
     is handled at boot and keeps working. */
  grid.addEventListener('click', function (event) {
    var card = event.target.closest('[data-tool]');
    if (!card || card.tagName === 'A') { return; }
    selectTool(card.getAttribute('data-tool'), true);
  });

  function selectTool(id, focus) {
    if (!toolById(id)) { return; }
    active = id;
    renderToolGrid();
    renderPanel();
    updateHeading();
    update();
    if (focus) {
      var button = grid.querySelector('[data-tool="' + id + '"]');
      if (button) { button.focus({ preventScroll: true }); }
      try { history.replaceState(null, '', '#gen-' + id); } catch (error) { window.location.hash = 'gen-' + id; }
      mainScroll();
    }
  }

  function mainScroll() {
    var target = document.getElementById('workspace');
    if (!target) { return; }
    if (window.matchMedia('(max-width: 760px)').matches) {
      target.scrollIntoView({ behavior: 'smooth', block: 'start' });
    }
  }

  /* Each generator points at the guide that answers its questions. Everything
     without a dedicated guide gets the general one, so there is always a way
     from the tool to the reading. */
  /* The address of each generator's own page. Kept here rather than in the
     markup so the home grid, the guide links and the language switch all agree. */
  var PAGES = {
    url: ['url-qr-code-generator', 'url-qr-code'],
    text: ['text-qr-code-generator', 'text-qr-code'],
    email: ['email-qr-code-generator', 'email-qr-code'],
    phone: ['phone-qr-code-generator', 'phone-qr-code'],
    sms: ['sms-qr-code-generator', 'sms-qr-code'],
    whatsapp: ['whatsapp-qr-code-generator', 'whatsapp-qr-code'],
    wifi: ['wifi-qr-code-generator', 'wifi-qr-code'],
    vcard: ['vcard-qr-code-generator', 'vcard-qr-code'],
    location: ['google-maps-qr-code-generator', 'google-maps-qr-code'],
    event: ['event-qr-code-generator', 'event-qr-code'],
    menu: ['menu-qr-code-generator', 'menu-qr-code'],
    coupon: ['coupon-qr-code-generator', 'coupon-qr-code'],
    social: ['social-profile-qr-code-generator', 'social-profile-qr-code'],
    telegram: ['telegram-qr-code-generator', 'telegram-qr-code'],
    review: ['google-review-qr-code-generator', 'google-review-qr-code'],
    video: ['video-qr-code-generator', 'video-qr-code'],
    app: ['app-download-qr-code-generator', 'app-download-qr-code'],
    bitcoin: ['bitcoin-qr-code-generator', 'bitcoin-qr-code'],
    paypal: ['paypal-qr-code-generator', 'paypal-qr-code'],
    document: ['pdf-file-qr-code-generator', 'pdf-file-qr-code']
  };

  function toolHref(id) {
    var pair = PAGES[id];
    if (!pair) { return '/#gen-' + id; }
    return (lang === 'ar' ? '/ar/' : '/') + pair[lang === 'ar' ? 1 : 0];
  }

  var GUIDE = {
    url: { slug: 'website-link-qr-code', en: 'Make a link code', ar: 'أنشئ رمز رابط' },
    text: { slug: 'website-link-qr-code', en: 'Make a link code', ar: 'أنشئ رمز رابط' },
    wifi: { slug: 'wifi-qr-code-guests', en: 'WiFi codes for guests', ar: 'رموز واي فاي للضيوف' },
    menu: { slug: 'restaurant-menu-qr-code', en: 'Menu codes for tables', ar: 'رموز القوائم للطاولات' },
    vcard: { slug: 'vcard-qr-code-business-card', en: 'Contact card codes', ar: 'رموز بطاقات التواصل' },
    location: { slug: 'google-maps-qr-code', en: 'Location codes', ar: 'رموز المواقع' },
    event: { slug: 'event-invitation-qr-code', en: 'Event invitation codes', ar: 'رموز دعوات الفعاليات' },
    document: { slug: 'pdf-file-qr-code', en: 'PDF and file codes', ar: 'رموز الملفات' },
    whatsapp: { slug: 'whatsapp-qr-code', en: 'WhatsApp codes', ar: 'رموز واتساب' },
    paypal: { slug: 'payment-qr-code', en: 'Payment codes', ar: 'رموز الدفع' },
    bitcoin: { slug: 'payment-qr-code', en: 'Payment codes', ar: 'رموز الدفع' },
    all: { slug: 'why-qr-code-not-scanning', en: 'Why a code will not scan', ar: 'لماذا لا يُمسح الرمز' }
  };

  function updateHeading() {
    var tool = toolById(active);
    toolTitle.textContent = L(tool.name) + ' QR';
    toolDesc.textContent = L(tool.desc);
    toolIcon.innerHTML = iconSVG(tool.icon);
    var guide = GUIDE[tool.id] || GUIDE.all;
    if (toolGuideLink) {
      // Guides are separate pages per language, so the link follows the
      // language the generator is in.
      toolGuideLink.href = (lang === 'ar' ? '/ar/guides/' : '/guides/') + guide.slug;
      toolGuideLink.textContent = lang === 'ar' ? guide.ar : guide.en;
    }
  }

  /* ================================================================ form */

  /* Only the developer-written skeleton goes through innerHTML: ids, types and
     classes, never a translated string and never anything the visitor typed.
     Labels, hints, placeholders, options and values are filled in afterwards as
     text nodes and control properties (see fillField/fillMenu). */
  function fieldShell(tool, field) {
    var id = 'f-' + tool.id + '-' + field.k;
    var control;

    if (field.type === 'textarea') {
      control = '<textarea class="input" id="' + id + '" data-k="' + field.k + '" rows="' + (field.rows || 4) + '"></textarea>';
    } else if (field.type === 'select') {
      control = '<select class="input" id="' + id + '" data-k="' + field.k + '"></select>';
    } else if (field.type === 'checkbox') {
      return '<div class="field field-full"><label class="check" for="' + id + '"><input type="checkbox" id="' + id + '" data-k="' + field.k + '"> <span data-role="label"></span></label></div>';
    } else {
      var inputmode = field.type === 'email' ? ' inputmode="email"' : (field.type === 'tel' ? ' inputmode="tel"' : (field.type === 'url' ? ' inputmode="url"' : ''));
      control = '<input class="input" id="' + id + '" data-k="' + field.k + '" type="' + field.type + '"' + inputmode + '>';
    }

    return '<div class="field' + (field.full ? ' field-full' : '') + '">' +
      '<label class="label" for="' + id + '"></label>' + control +
      (field.hint ? '<p class="hint" data-role="hint"></p>' : '') +
      (field.type === 'url' ? '<p class="hint hint-caution" data-url-warning="' + field.k + '" role="status" hidden></p>' : '') +
      '</div>';
  }

  /* Writes the translated copy and the remembered value of one field without
     touching innerHTML at all. */
  function fillField(tool, field) {
    var id = 'f-' + tool.id + '-' + field.k;
    var input = document.getElementById(id);
    if (!input) { return; }
    var value = state[tool.id][field.k];
    var wrap = input.closest('.field');

    if (field.type === 'checkbox') {
      input.checked = !!value;
      var checkLabel = wrap && wrap.querySelector('[data-role="label"]');
      if (checkLabel) { checkLabel.textContent = L(field.label); }
      return;
    }

    var label = wrap && wrap.querySelector('label.label');
    if (label) { label.textContent = L(field.label); }

    if (field.type === 'select') {
      (field.options || []).forEach(function (option) {
        var item = document.createElement('option');
        item.value = option.value;
        item.textContent = L(option.label);
        input.appendChild(item);
      });
      input.value = value == null ? '' : String(value);
    } else {
      input.placeholder = L(field.ph);
      input.value = value == null ? '' : String(value);
    }

    var hint = wrap && wrap.querySelector('[data-role="hint"]');
    if (hint) { hint.textContent = L(field.hint); }
  }

  function menuRowsShell() {
    var items = state.menu.items;
    var rows = items.map(function (item, index) {
      return '<div class="menu-row">' +
        '<input class="input" type="text" data-item-name="' + index + '">' +
        '<input class="input menu-price" type="text" inputmode="decimal" data-item-price="' + index + '">' +
        '<button class="menu-remove" type="button" data-remove-item="' + index + '"' + (items.length === 1 ? ' disabled' : '') + '>×</button>' +
        '</div>';
    }).join('');

    return '<div class="field field-full">' +
      '<span class="label" data-role="menu-label"></span>' +
      '<div class="menu-rows">' + rows + '</div>' +
      '<button class="btn-add" type="button" id="menu-add"></button>' +
      '<p class="hint" data-role="menu-hint"></p>' +
      '</div>';
  }

  function fillMenu() {
    var items = state.menu.items;
    panel.querySelectorAll('[data-item-name]').forEach(function (input) {
      var index = Number(input.getAttribute('data-item-name'));
      var item = items[index] || { name: '', price: '' };
      input.placeholder = t('menu.dish');
      input.value = item.name == null ? '' : String(item.name);
      input.setAttribute('aria-label', t('menu.dish') + ' ' + (index + 1));
    });
    panel.querySelectorAll('[data-item-price]').forEach(function (input) {
      var index = Number(input.getAttribute('data-item-price'));
      var item = items[index] || { name: '', price: '' };
      input.placeholder = t('menu.price');
      input.value = item.price == null ? '' : String(item.price);
      input.setAttribute('aria-label', t('menu.price') + ' ' + (index + 1));
    });
    panel.querySelectorAll('[data-remove-item]').forEach(function (button) {
      button.setAttribute('aria-label', t('menu.remove') + ' ' + (Number(button.getAttribute('data-remove-item')) + 1));
    });
    var label = panel.querySelector('[data-role="menu-label"]');
    if (label) { label.textContent = t('menu.items'); }
    var add = document.getElementById('menu-add');
    if (add) { add.textContent = t('menu.add'); }
    var hint = panel.querySelector('[data-role="menu-hint"]');
    if (hint) { hint.textContent = t('menu.hint'); }
  }

  function renderPanel() {
    var tool = toolById(active);
    var shell = tool.fields.map(function (field) { return fieldShell(tool, field); }).join('');
    if (tool.custom === 'menu') { shell += menuRowsShell(); }

    if (!shell) {
      panel.textContent = '';
      var empty = document.createElement('p');
      empty.className = 'hint';
      empty.textContent = t('status.empty');
      panel.appendChild(empty);
    } else {
      panel.innerHTML = shell;
      tool.fields.forEach(function (field) { fillField(tool, field); });
      if (tool.custom === 'menu') { fillMenu(); }
    }
    updateUrlCheck();
  }

  function updateUrlCheck() {
    panel.querySelectorAll('[data-url-warning]').forEach(function (warning) {
      var key = warning.getAttribute('data-url-warning');
      var input = document.getElementById('f-' + active + '-' + key);
      var value = trim(state[active][key] || '');
      var blocked = blockedUrl(value);
      var incomplete = !!value && !blocked && !looksLikeUrl(value);
      var show = blocked || incomplete;
      warning.hidden = !show;
      warning.textContent = show ? t(blocked ? 'url.blocked' : 'url.check') : '';
      if (input) { input.setAttribute('aria-invalid', show ? 'true' : 'false'); }
    });
  }

  function editableValue(input) {
    return input.type === 'checkbox' ? input.checked : input.value;
  }

  function handleFieldEdit(input) {
    if (!input) { return; }
    if (input.hasAttribute('data-item-name')) {
      state[active].items[Number(input.getAttribute('data-item-name'))].name = input.value;
      update();
      return;
    }
    if (input.hasAttribute('data-item-price')) {
      state[active].items[Number(input.getAttribute('data-item-price'))].price = input.value;
      update();
      return;
    }
    if (input.hasAttribute('data-k')) {
      state[active][input.getAttribute('data-k')] = editableValue(input);
      update();
    }
  }

  panel.addEventListener('input', function (event) { handleFieldEdit(event.target); });
  panel.addEventListener('change', function (event) { handleFieldEdit(event.target); });

  panel.addEventListener('click', function (event) {
    if (event.target.closest('#menu-add')) {
      state.menu.items.push({ name: '', price: '' });
      renderPanel();
      var names = panel.querySelectorAll('[data-item-name]');
      if (names.length) { names[names.length - 1].focus(); }
      update();
      return;
    }
    var remove = event.target.closest('[data-remove-item]');
    if (remove) {
      state.menu.items.splice(Number(remove.getAttribute('data-remove-item')), 1);
      if (!state.menu.items.length) { state.menu.items.push({ name: '', price: '' }); }
      renderPanel();
      update();
    }
  });

  /* ================================================================ style */

  var DOT_GLYPHS = {
    square: '<svg viewBox="0 0 32 32" aria-hidden="true"><rect x="5" y="5" width="6" height="6" fill="currentColor"/><rect x="13" y="5" width="6" height="6" fill="currentColor"/><rect x="21" y="5" width="6" height="6" fill="currentColor"/><rect x="5" y="13" width="6" height="6" fill="currentColor"/><rect x="21" y="13" width="6" height="6" fill="currentColor"/><rect x="5" y="21" width="6" height="6" fill="currentColor"/><rect x="13" y="21" width="6" height="6" fill="currentColor"/><rect x="21" y="21" width="6" height="6" fill="currentColor"/></svg>',
    rounded: '<svg viewBox="0 0 32 32" aria-hidden="true"><g fill="currentColor"><rect x="5" y="5" width="6" height="6" rx="2"/><rect x="13" y="5" width="6" height="6" rx="2"/><rect x="21" y="5" width="6" height="6" rx="2"/><rect x="5" y="13" width="6" height="6" rx="2"/><rect x="21" y="13" width="6" height="6" rx="2"/><rect x="5" y="21" width="6" height="6" rx="2"/><rect x="13" y="21" width="6" height="6" rx="2"/><rect x="21" y="21" width="6" height="6" rx="2"/></g></svg>',
    dots: '<svg viewBox="0 0 32 32" aria-hidden="true"><g fill="currentColor"><circle cx="8" cy="8" r="2.6"/><circle cx="16" cy="8" r="2.6"/><circle cx="24" cy="8" r="2.6"/><circle cx="8" cy="16" r="2.6"/><circle cx="24" cy="16" r="2.6"/><circle cx="8" cy="24" r="2.6"/><circle cx="16" cy="24" r="2.6"/><circle cx="24" cy="24" r="2.6"/></g></svg>'
  };

  var CORNER_GLYPHS = {
    square: '<svg viewBox="0 0 32 32" aria-hidden="true"><rect x="4" y="4" width="10" height="10" fill="none" stroke="currentColor" stroke-width="3"/><rect x="18" y="18" width="10" height="10" fill="none" stroke="currentColor" stroke-width="3"/></svg>',
    rounded: '<svg viewBox="0 0 32 32" aria-hidden="true"><rect x="4" y="4" width="10" height="10" rx="3" fill="none" stroke="currentColor" stroke-width="3"/><rect x="18" y="18" width="10" height="10" rx="3" fill="none" stroke="currentColor" stroke-width="3"/></svg>',
    circle: '<svg viewBox="0 0 32 32" aria-hidden="true"><circle cx="9" cy="9" r="5" fill="none" stroke="currentColor" stroke-width="3"/><circle cx="23" cy="23" r="5" fill="none" stroke="currentColor" stroke-width="3"/></svg>'
  };

  function renderStyleControls() {
    dotPicker.innerHTML = Core.DOTS.map(function (dot) {
      return '<button class="pick" type="button" data-dot="' + dot.id + '" aria-pressed="' + (style.dot === dot.id) + '">' +
        (DOT_GLYPHS[dot.id] || DOT_GLYPHS.square) + '<span>' + escapeHTML(t('dots.' + dot.id)) + '</span></button>';
    }).join('');

    cornerPicker.innerHTML = Core.CORNERS.map(function (corner) {
      return '<button class="pick" type="button" data-corner="' + corner.id + '" aria-pressed="' + (style.corner === corner.id) + '">' +
        (CORNER_GLYPHS[corner.id] || CORNER_GLYPHS.square) + '<span>' + escapeHTML(t('corners.' + corner.id)) + '</span></button>';
    }).join('');

    presetsEl.innerHTML = Core.PRESETS.map(function (preset) {
      var label = t('preset.' + preset.id);
      return '<button class="preset" type="button" data-preset="' + preset.id + '" aria-pressed="' +
        (style.fg === preset.fg && style.bg === preset.bg) + '" aria-label="' + escapeHTML(label) + '" title="' + escapeHTML(label) + '" ' +
        'style="background:linear-gradient(135deg,' + preset.fg + ' 50%,' + preset.bg + ' 50%)"></button>';
    }).join('');
  }

  dotPicker.addEventListener('click', function (event) {
    var button = event.target.closest('[data-dot]');
    if (!button) { return; }
    style.dot = button.getAttribute('data-dot');
    renderStyleControls();
    update();
  });

  cornerPicker.addEventListener('click', function (event) {
    var button = event.target.closest('[data-corner]');
    if (!button) { return; }
    style.corner = button.getAttribute('data-corner');
    renderStyleControls();
    update();
  });

  presetsEl.addEventListener('click', function (event) {
    var button = event.target.closest('[data-preset]');
    if (!button) { return; }
    var preset = Core.PRESETS.filter(function (item) { return item.id === button.getAttribute('data-preset'); })[0];
    if (!preset) { return; }
    style.fg = preset.fg;
    style.bg = preset.bg;
    qrColorInput.value = preset.fg;
    bgColorInput.value = preset.bg;
    renderStyleControls();
    update();
  });

  qrColorInput.addEventListener('input', function () { style.fg = qrColorInput.value; renderStyleControls(); update(); });
  bgColorInput.addEventListener('input', function () { style.bg = bgColorInput.value; renderStyleControls(); update(); });
  sizeSelect.addEventListener('change', function () { style.size = sizeSelect.value; update(); });

  logoSelect.addEventListener('change', function () {
    style.logo = logoSelect.value;
    logoField.hidden = style.logo !== 'upload';
    if (style.logo !== 'upload') { style.logoImage = null; style.logoHref = ''; }
    logoHint.hidden = style.logo === 'none';
    update();
  });

  logoFile.addEventListener('change', function () {
    var file = logoFile.files && logoFile.files[0];
    if (!file) { return; }
    if (file.size > 3 * 1024 * 1024) { message(t('status.logoBig'), 'error'); return; }
    if (file.type.indexOf('image/') !== 0) { message(t('status.logoBad'), 'error'); return; }
    var reader = new FileReader();
    reader.onload = function () {
      var image = new Image();
      image.onload = function () {
        style.logoImage = image;
        style.logoHref = reader.result;
        style.logoWidth = image.naturalWidth || 256;
        style.logoHeight = image.naturalHeight || 256;
        update();
      };
      image.onerror = function () { message(t('status.logoBad'), 'error'); };
      image.src = reader.result;
    };
    reader.readAsDataURL(file);
  });

  /* ================================================================ logo */

  var iconCache = {};

  function markSVG(color) {
    return '<svg xmlns="http://www.w3.org/2000/svg" width="256" height="256" viewBox="0 0 32 32">' +
      '<g fill="' + color + '"><rect x="4" y="4" width="9" height="9" rx="2"/>' +
      '<rect x="19" y="4" width="9" height="9" rx="2"/>' +
      '<rect x="4" y="19" width="9" height="9" rx="2"/>' +
      '<rect x="19" y="19" width="4.5" height="4.5" rx="1"/>' +
      '<rect x="25.5" y="25.5" width="2.5" height="2.5" rx=".6"/></g></svg>';
  }

  function resolveLogo() {
    if (style.logo === 'upload') {
      if (!style.logoImage) { return null; }
      return { image: style.logoImage, href: style.logoHref, width: style.logoWidth, height: style.logoHeight };
    }
    if (style.logo === 'qr') {
      var key = 'mark|' + style.fg;
      var cached = iconCache[key];
      if (cached) { return cached.ready ? cached.entry : null; }
      var href = 'data:image/svg+xml;charset=utf-8,' + encodeURIComponent(markSVG(style.fg));
      var image = new Image();
      var entry = { image: image, href: href, width: 256, height: 256 };
      var record = { ready: false, entry: entry };
      iconCache[key] = record;
      image.onload = function () { record.ready = true; update(); };
      image.src = href;
      return null;
    }
    return null;
  }

  function options() {
    return { fg: style.fg, bg: style.bg, dot: style.dot, corner: style.corner, logo: resolveLogo() };
  }

  /* ================================================================ preview */

  function drawPlaceholder() {
    var ctx = canvas.getContext('2d');
    var px = canvas.width;
    ctx.clearRect(0, 0, px, px);
    ctx.fillStyle = style.bg || '#ffffff';
    ctx.fillRect(0, 0, px, px);
    ctx.strokeStyle = 'rgba(13, 148, 136, .35)';
    ctx.lineWidth = Math.max(4, px * 0.008);
    ctx.setLineDash([px * 0.03, px * 0.025]);
    if (ctx.roundRect) {
      ctx.beginPath();
      ctx.roundRect(px * 0.1, px * 0.1, px * 0.8, px * 0.8, px * 0.06);
      ctx.stroke();
    } else {
      ctx.strokeRect(px * 0.1, px * 0.1, px * 0.8, px * 0.8);
    }
    ctx.setLineDash([]);
    ctx.textAlign = 'center';
    ctx.fillStyle = style.fg || '#111827';
    ctx.font = '700 ' + Math.round(px * 0.11) + 'px "Segoe UI", system-ui, sans-serif';
    ctx.fillText(t('placeholder.title'), px / 2, px * 0.49);
    ctx.fillStyle = '#64748b';
    ctx.font = '400 ' + Math.round(px * 0.038) + 'px "Segoe UI", system-ui, "Noto Sans Arabic", sans-serif';
    ctx.fillText(t('placeholder.hint'), px / 2, px * 0.57);
  }

  var exportReady = false;

  /* Typing redraws a 1200 px canvas. Coalescing those redraws into one per
     animation frame keeps keystrokes responsive on slow Android devices
     instead of queueing a full render for every input event. */
  var drawQueued = false;

  function update() {
    if (drawQueued) { return; }
    drawQueued = true;
    requestAnimationFrame(function () {
      drawQueued = false;
      draw();
    });
  }

  function draw() {
    var content = currentContent();
    var optionsValue = options();
    var result = content ? Core.render(canvas, canvas.width, content, optionsValue) : { ok: false };
    var blocked = urlFieldBlocked();

    if (!content || !result.ok) { drawPlaceholder(); }

    var hasContent = !!content;
    // A code is only exportable when there is content, it fits inside a QR code
    // and every URL field holds a value that is safe to encode.
    exportReady = hasContent && !!result.ok && !blocked;
    downloadPng.disabled = !exportReady;
    downloadSvg.disabled = !exportReady;
    downloadPdf.disabled = !exportReady;
    copyBtn.disabled = !hasContent;

    if (blocked) {
      message(t('url.blocked'), 'error');
    } else if (!hasContent) {
      message(t('status.empty'));
    } else if (!result.ok) {
      message(t('status.tooLong'), 'error');
    } else {
      message('');
    }

    previewSize.textContent = style.size + ' px';
    contrastWarning.hidden = Core.contrastRatio(style.fg, style.bg) >= 3;
    logoHint.hidden = style.logo === 'none';
    updateUrlCheck();
  }

  function message(text, kind) {
    statusEl.textContent = text || '';
    statusEl.className = 'status' + (kind ? ' ' + kind : '');
  }

  /* ================================================================ export */

  function setBusy(button, on) {
    button.classList.toggle('is-busy', on);
    button.setAttribute('aria-busy', on ? 'true' : 'false');
    if (on) { button.disabled = true; } else { button.disabled = !exportReady; }
  }

  function runExport(button, successKey, task) {
    if (!exportReady) {
      message(currentContent() ? t('status.tooLong') : t('status.empty'), 'error');
      return;
    }
    setBusy(button, true);
    requestAnimationFrame(function () {
      setTimeout(function () {
        try {
          task();
          message(t(successKey), 'ok');
        } catch (error) {
          message(t('status.exportFail'), 'error');
        }
        setBusy(button, false);
      }, 20);
    });
  }

  function pngBlob() {
    var target = document.createElement('canvas');
    // Exactly the size chosen in Export size: a square PNG at 400, 600 or
    // 1000 px. Nothing is silently upscaled, so the download matches the label.
    var px = parseInt(style.size, 10) || 400;
    var result = Core.render(target, px, currentContent(), options());
    if (!result.ok) { throw new Error('render failed'); }
    var dataUrl = target.toDataURL('image/png');
    var bytes = atob(dataUrl.split(',')[1]);
    var buffer = new Uint8Array(bytes.length);
    for (var i = 0; i < bytes.length; i++) { buffer[i] = bytes.charCodeAt(i); }
    return new Blob([buffer], { type: 'image/png' });
  }

  downloadPng.addEventListener('click', function () {
    runExport(downloadPng, 'status.png', function () {
      Core.download(pngBlob(), 'qr-generator-' + active + '.png');
    });
  });

  downloadSvg.addEventListener('click', function () {
    runExport(downloadSvg, 'status.svg', function () {
      // width, height and viewBox are all the chosen size, so the vector file
      // opens at exactly the dimensions the dropdown promised.
      var result = Core.toSVG(parseInt(style.size, 10) || 400, currentContent(), options());
      if (!result) { throw new Error('svg failed'); }
      Core.download(new Blob([result.svg], { type: 'image/svg+xml' }), 'qr-generator-' + active + '.svg');
    });
  });

  downloadPdf.addEventListener('click', function () {
    runExport(downloadPdf, 'status.pdf', function () {
      var blob = Core.toPDF(currentContent(), options());
      if (!blob) { throw new Error('pdf failed'); }
      Core.download(blob, 'qr-generator-' + active + '.pdf');
    });
  });

  function copyText(text) {
    if (navigator.clipboard && navigator.clipboard.writeText && window.isSecureContext) {
      return navigator.clipboard.writeText(text);
    }
    return new Promise(function (resolve, reject) {
      var helper = document.createElement('textarea');
      helper.value = text;
      helper.setAttribute('readonly', '');
      helper.style.position = 'fixed';
      helper.style.top = '-1000px';
      document.body.appendChild(helper);
      helper.select();
      var copied = false;
      try { copied = document.execCommand('copy'); } catch (error) { copied = false; }
      document.body.removeChild(helper);
      copied ? resolve() : reject(new Error('copy failed'));
    });
  }

  copyBtn.addEventListener('click', function () {
    var content = currentContent();
    if (!content) { message(t('status.empty'), 'error'); return; }
    copyText(content).then(function () {
      message(t('status.copy'), 'ok');
    }).catch(function () {
      message(t('status.copyFail'), 'error');
    });
  });

  /* ================================================================ reader */

  var readerFile = document.getElementById('reader-file');
  var readerDrop = document.getElementById('reader-drop');
  var readerThumb = document.getElementById('reader-thumb');
  var readerStatus = document.getElementById('reader-status');
  var readerEmpty = document.getElementById('reader-empty');
  var readerResult = document.getElementById('reader-result');
  var readerType = document.getElementById('reader-type');
  var readerText = document.getElementById('reader-text');
  var readerCopy = document.getElementById('reader-copy');
  var readerOpen = document.getElementById('reader-open');
  var readerStart = document.getElementById('reader-start');
  var readerStop = document.getElementById('reader-stop');
  var readerVideo = document.getElementById('reader-video');
  var readerStage = document.getElementById('reader-stage');
  var readerPlaceholder = document.getElementById('reader-camera-placeholder');
  var readerCanvas = document.getElementById('reader-canvas');
  var readerCtx = readerCanvas.getContext('2d', { willReadFrequently: true });

  var stream = null;
  var scanFrame = null;
  var lastScan = 0;
  var readerHasResult = false;

  function readerMessage(text, isError) {
    readerStatus.textContent = text || '';
    readerStatus.className = 'status' + (isError ? ' error' : ' ok');
  }

  function labelledType(data) {
    var value = data.trim();
    if (/^https?:\/\//i.test(value)) { return t('type.link'); }
    if (/^WIFI:/i.test(value)) { return t('type.wifi'); }
    if (/^BEGIN:VCARD/i.test(value)) { return t('type.contact'); }
    if (/^MATMSG:/i.test(value)) { return t('type.email'); }
    if (/^mailto:/i.test(value)) { return t('type.email'); }
    if (/^tel:/i.test(value)) { return t('type.phone'); }
    if (/^smsto:/i.test(value)) { return t('type.sms'); }
    if (/^geo:/i.test(value)) { return t('type.geo'); }
    if (/^BEGIN:VEVENT/i.test(value)) { return t('type.event'); }
    return t('type.text');
  }

  function openableHref(value) {
    var v = value.trim();
    if (/^(https?:\/\/|mailto:|tel:)/i.test(v)) { return v; }
    if (/^www\./i.test(v)) { return 'https://' + v; }
    return null;
  }

  function showReaderResult(data) {
    readerHasResult = true;
    readerType.textContent = labelledType(data);
    readerText.value = data;
    var href = openableHref(data);
    if (href) {
      readerOpen.href = href;
      readerOpen.hidden = false;
    } else {
      readerOpen.removeAttribute('href');
      readerOpen.hidden = true;
    }
    readerEmpty.hidden = true;
    readerResult.hidden = false;
    readerMessage(t('reader.decoded'), false);
  }

  function refreshReaderLabels() {
    if (readerHasResult) { readerType.textContent = labelledType(readerText.value); }
  }

  function decodePixels(imageData) {
    if (typeof window.jsQR !== 'function') { return null; }
    var found = window.jsQR(imageData.data, imageData.width, imageData.height, { inversionAttempts: 'attemptBoth' });
    return found && found.data ? found.data : null;
  }

  function decodeImageElement(img) {
    var maxSide = 1600;
    var scale = Math.min(1, maxSide / Math.max(img.naturalWidth, img.naturalHeight));
    var w = Math.max(1, Math.round(img.naturalWidth * scale));
    var h = Math.max(1, Math.round(img.naturalHeight * scale));
    readerCanvas.width = w;
    readerCanvas.height = h;
    readerCtx.drawImage(img, 0, 0, w, h);
    var result = decodePixels(readerCtx.getImageData(0, 0, w, h));
    if (!result && scale < 1 && Math.max(img.naturalWidth, img.naturalHeight) <= 4000) {
      readerCanvas.width = img.naturalWidth;
      readerCanvas.height = img.naturalHeight;
      readerCtx.drawImage(img, 0, 0);
      result = decodePixels(readerCtx.getImageData(0, 0, readerCanvas.width, readerCanvas.height));
    }
    return result;
  }

  /* jsQR is about 250 KB, and most visitors only make codes. It is fetched
     the first time somebody actually scans something, so the generator page
     stays light and the scanner still works offline-once-loaded. */
  var jsqrPromise = null;

  function ensureJsQR() {
    if (typeof window.jsQR === 'function') { return Promise.resolve(true); }
    if (!jsqrPromise) {
      jsqrPromise = new Promise(function (resolve) {
        var script = document.createElement('script');
        // Absolute, so the reader also loads from /ar/ where a relative
        // path would point at /ar/js/... and 404.
        script.src = '/js/jsqr.js';
        script.onload = function () { resolve(typeof window.jsQR === 'function'); };
        script.onerror = function () { resolve(false); };
        document.head.appendChild(script);
      });
    }
    return jsqrPromise;
  }

  function handleReaderFile(file) {
    if (!file) { return; }
    if (!/^image\//.test(file.type)) { readerMessage(t('reader.chooseImage'), true); return; }
    readerMessage(t('reader.reading'), false);
    ensureJsQR().then(function (ready) {
      if (!ready) { readerMessage(t('reader.loadFail'), true); return; }
      decodeReaderFile(file);
    });
  }

  function decodeReaderFile(file) {
    var url = URL.createObjectURL(file);
    var img = new Image();
    img.onload = function () {
      var result = null;
      try { result = decodeImageElement(img); } catch (error) { result = null; }
      if (readerThumb) { readerThumb.src = url; readerThumb.hidden = false; }
      if (result) {
        showReaderResult(result);
      } else {
        readerHasResult = false;
        readerEmpty.hidden = false;
        readerResult.hidden = true;
        readerMessage(t('reader.notFound'), true);
      }
    };
    img.onerror = function () {
      readerMessage(t('reader.imageBad'), true);
      URL.revokeObjectURL(url);
    };
    img.src = url;
  }

  readerFile.addEventListener('change', function () {
    handleReaderFile(readerFile.files && readerFile.files[0]);
  });

  ['dragenter', 'dragover'].forEach(function (evt) {
    readerDrop.addEventListener(evt, function (event) {
      event.preventDefault();
      readerDrop.classList.add('is-drag');
    });
  });
  ['dragleave', 'dragend', 'drop'].forEach(function (evt) {
    readerDrop.addEventListener(evt, function () { readerDrop.classList.remove('is-drag'); });
  });
  readerDrop.addEventListener('drop', function (event) {
    event.preventDefault();
    var file = event.dataTransfer && event.dataTransfer.files && event.dataTransfer.files[0];
    if (file) { handleReaderFile(file); }
  });

  function stopCamera(showMessage) {
    if (scanFrame) { cancelAnimationFrame(scanFrame); scanFrame = null; }
    if (stream) {
      stream.getTracks().forEach(function (track) { track.stop(); });
      stream = null;
    }
    readerVideo.srcObject = null;
    readerVideo.hidden = true;
    readerStage.hidden = false;
    readerPlaceholder.hidden = false;
    readerStart.hidden = false;
    readerStop.hidden = true;
    if (showMessage) { readerMessage(t('reader.stopped'), false); }
  }

  function tick(now) {
    if (!stream) { return; }
    if (now - lastScan >= 120 && readerVideo.readyState >= 2 && readerVideo.videoWidth) {
      lastScan = now;
      var maxSide = 720;
      var scale = Math.min(1, maxSide / Math.max(readerVideo.videoWidth, readerVideo.videoHeight));
      var w = Math.round(readerVideo.videoWidth * scale);
      var h = Math.round(readerVideo.videoHeight * scale);
      if (readerCanvas.width !== w || readerCanvas.height !== h) {
        readerCanvas.width = w;
        readerCanvas.height = h;
      }
      readerCtx.drawImage(readerVideo, 0, 0, w, h);
      var result = decodePixels(readerCtx.getImageData(0, 0, w, h));
      if (result) {
        stopCamera();
        showReaderResult(result);
        return;
      }
    }
    scanFrame = requestAnimationFrame(tick);
  }

  function cameraError(error) {
    stopCamera();
    var name = error && error.name ? error.name : '';
    if (name === 'NotAllowedError' || name === 'SecurityError') { readerMessage(t('reader.cameraBlocked'), true); }
    else if (name === 'NotFoundError' || name === 'DevicesNotFoundError') { readerMessage(t('reader.cameraNone'), true); }
    else if (name === 'NotReadableError' || name === 'TrackStartError') { readerMessage(t('reader.cameraBusy'), true); }
    else { readerMessage(t('reader.cameraFail'), true); }
    readerStart.hidden = false;
    readerStart.disabled = false;
  }

  function startCamera() {
    if (!window.isSecureContext) {
      readerMessage(t('reader.cameraInsecure'), true);
      return;
    }
    if (!navigator.mediaDevices || !navigator.mediaDevices.getUserMedia) {
      readerMessage(t('reader.cameraOff'), true);
      return;
    }
    readerStart.disabled = true;
    ensureJsQR().then(function (ready) {
      if (!ready) {
        readerMessage(t('reader.loadFail'), true);
        readerStart.disabled = false;
        return;
      }
      openCamera();
    });
  }

  function openCamera() {
    navigator.mediaDevices.getUserMedia({
      video: { facingMode: 'environment' }
    }).then(function (mediaStream) {
      stream = mediaStream;
      readerVideo.srcObject = mediaStream;
      readerVideo.hidden = false;
      readerPlaceholder.hidden = true;
      readerStart.hidden = true;
      readerStop.hidden = false;
      readerStart.disabled = false;
      return readerVideo.play();
    }).then(function () {
      lastScan = 0;
      scanFrame = requestAnimationFrame(tick);
    }).catch(cameraError);
  }

  readerStart.addEventListener('click', startCamera);
  readerStop.addEventListener('click', function () { stopCamera(true); });

  function copyReaderResult() {
    if (!readerText.value) { return; }
    copyText(readerText.value).then(function () {
      readerMessage(t('reader.copied'), false);
    }).catch(function () {
      readerMessage(t('status.copyFail'), true);
    });
  }

  readerCopy.addEventListener('click', copyReaderResult);
  window.addEventListener('pagehide', function () { stopCamera(); });
  // Leaving the tab must release the camera, not just closing the page.
  document.addEventListener('visibilitychange', function () {
    if (document.hidden) { stopCamera(); }
  });

  /* ================================================================ boot */

  renderStatic();
  renderToolGrid();
  renderStyleControls();
  renderPanel();
  updateHeading();
  update();

  /* A dedicated generator page names its tool on <body>, so the panel opens on
     the right form without touching the address bar. */
  var pageTool = document.body.getAttribute('data-tool-page');
  if (pageTool && toolById(pageTool)) {
    active = pageTool;
    renderToolGrid();
    renderPanel();
    updateHeading();
    update();
  }

  var hash = /^#gen-([a-z]+)$/.exec(window.location.hash || '');
  if (hash && toolById(hash[1])) { selectTool(hash[1], false); }

  /* The toggle is a link to the other language's page. Remembering the choice
     before the browser follows the link keeps the next page in the language
     just picked, without a query string in the address. */
  var langToggleLink = document.getElementById('lang-toggle');
  if (langToggleLink) {
    langToggleLink.addEventListener('click', function () {
      try {
        window.localStorage.setItem('qrgen-lang', lang === 'ar' ? 'en' : 'ar');
      } catch (error) { /* storage can be blocked */ }
    });
  }

  /* Mobile navigation: the seven header links collapse into one button. */
  var navToggle = document.getElementById('nav-toggle');
  var siteNav = document.getElementById('site-nav');
  if (navToggle && siteNav) {
    var setNavOpen = function (open) {
      navToggle.setAttribute('aria-expanded', open ? 'true' : 'false');
      siteNav.classList.toggle('is-open', open);
    };
    navToggle.addEventListener('click', function () {
      setNavOpen(navToggle.getAttribute('aria-expanded') !== 'true');
    });
    siteNav.addEventListener('click', function (event) {
      if (event.target.closest('a')) { setNavOpen(false); }
    });
    document.addEventListener('keydown', function (event) {
      if (event.key === 'Escape') { setNavOpen(false); }
    });
  }

  /* Offline support: the worker caches what the visitor has already seen, so
     the generator reopens on a plane or with a dead signal. Registration is
     best effort - the site works normally where workers are unavailable. */
  if ('serviceWorker' in navigator) {
    window.addEventListener('load', function () {
      navigator.serviceWorker.register('/sw.js', { scope: '/' }).catch(function () { /* no offline */ });
    });
  }

  // Exposed for automated checks; harmless at runtime.
  window.QRGenerator = {
    tools: TOOLS,
    state: state,
    getLang: function () { return lang; },
    setLang: setLang,
    selectTool: function (id) { selectTool(id, false); },
    contentFor: function (id, values) {
      var tool = toolById(id);
      return tool ? contentFor(tool, values || state[id]) : '';
    },
    options: options,
    style: style,
    update: update,
    select: selectTool
  };
})();
