#!/usr/bin/env python3
"""One-off generator for the two new QR Generator guides.

Reuses the header, navigation and footer of an existing guide page so the new
pages stay identical to the rest of the site, then drops in the bilingual
article bodies written below. Run: python3 .tools/make_guides.py
"""
import pathlib
import re

ROOT = pathlib.Path('easyqr/guides')
shell = (ROOT / 'wifi-qr-codes.html').read_text(encoding='utf-8')
head, rest = shell.split('<main id="main"', 1)
footer = '</main>' + rest.split('</main>', 1)[1]
MAIN = '<main id="main" class="wrap legal-page">\n'


def page(slug, en, ar, summary_en, summary_ar):
    h = head.replace('https://easyqr-73ydnd.freebuff.site/guides/wifi-qr-codes',
                     'https://easyqr-73ydnd.freebuff.site/guides/' + slug)
    h = h.replace('<title>WiFi QR Codes: How They Work and How to Make One - QR Generator</title>',
                  '<title>%s - QR Generator</title>' % en['title'])
    h = re.sub(r'<meta name="description" content="[^"]*">',
               '<meta name="description" content="%s">' % summary_en.replace('"', '&quot;'), h, count=1)
    h = re.sub(r'<meta property="og:title" content="[^"]*">',
               '<meta property="og:title" content="%s - QR Generator">' % en['title'], h, count=1)
    h = re.sub(r'<meta property="og:description" content="[^"]*">',
               '<meta property="og:description" content="%s">' % summary_en.replace('"', '&quot;'), h, count=1)
    h = re.sub(r'<body id="top" data-title-en="[^"]*" data-title-ar="[^"]*" data-desc-en="[^"]*" data-desc-ar="[^"]*">',
               '<body id="top" data-title-en="%s - QR Generator" data-title-ar="%s - QR Generator" '
               'data-desc-en="%s" data-desc-ar="%s">'
               % (en['title'], ar['title'], summary_en.replace('"', '&quot;'),
                  summary_ar.replace('"', '&quot;')), h, count=1)
    return h + MAIN + en['article'] + ar['article'] + footer


def article(lang, title, lede, toc, body, cta):
    crumb = '<a href="./">Guides</a>' if lang == 'en' else '<a href="./">الأدلة</a>'
    updated = ('Updated 25 November 2026 &middot; 5 minute read' if lang == 'en'
               else 'حُدّث في 25 نوفمبر 2026 &middot; قراءة في 5 دقائق')
    label = 'On this page' if lang == 'en' else 'في هذه الصفحة'
    # The Arabic article sits on the same page as the English one, so its
    # anchors need their own names or the page would carry duplicate ids.
    suffix = '' if lang == 'en' else '-ar'
    if suffix:
        body = re.sub(r'id="([a-z][a-z0-9-]*)"', r'id="\1' + suffix + '"', body)
    items = ''.join('<li><a href="#%s%s">%s</a></li>' % (sid, suffix, text) for sid, text in toc)
    hidden = '' if lang == 'en' else ' hidden'
    return ('\n  <article class="legal-card guide-page" data-lang-block="%s"%s>\n'
            '    <p class="guide-crumb"><a href="../">QR Generator</a> / %s</p>\n'
            '    <h1>%s</h1>\n    <p class="legal-updated">%s</p>\n'
            '    <p class="guide-lede">%s</p>\n\n'
            '    <nav class="guide-toc" aria-label="%s">\n      <p>%s</p>\n      <ol>%s</ol>\n    </nav>\n\n'
            '%s\n\n    %s\n  </article>\n'
            % (lang, hidden, crumb, title, updated, lede, label, label, items, body, cta))


EN1 = {
    'title': 'QR Code Colours, Logos and Sizes That Still Scan',
    'article': article(
        'en', 'QR code colours, logos and sizes that still scan',
        'A styled code can look far better than a plain black square, and it can also be the reason a phone gives up. '
        'This guide covers the contrast a scanner needs, which colour pairs work, how much room a centre logo may take, '
        'and how to check a code before you print a thousand of them.',
        [('contrast', 'The one rule that matters'), ('pairs', 'Colour pairs that work'),
         ('dark', 'Codes for dark backgrounds'), ('logos', 'Logos and error correction'),
         ('styles', 'Dots, corners and gradients'), ('test', 'Test before you print')],
        '''    <h2 id="contrast">The one rule that matters</h2>
    <p>A camera does not read colour, it reads brightness. What matters is the difference in luminance between the modules (the squares) and the background, not how different the two colours look to you. Two colours can be wildly different hues and still be the same brightness; a scanner then sees one flat grey shape and finds nothing.</p>
    <p>The practical target is a contrast ratio of at least 3:1, and 4.5:1 if you want the code to work in poor light. The generator measures this for you and warns as soon as a pair falls below 3:1, so you never have to guess.</p>
    <div class="callout">
      <p><strong>Dark modules on a light background.</strong> Every mainstream phone scanner expects the squares to be darker than the paper. Pale squares on a dark background look striking and fail on many Android devices, so keep that pattern for print work you can test yourself.</p>
    </div>

    <h2 id="pairs">Colour pairs that work</h2>
    <div class="table-scroll">
      <table class="guide-table">
        <thead><tr><th>Foreground</th><th>Background</th><th>Verdict</th></tr></thead>
        <tbody>
          <tr><td>Near-black <code>#111827</code></td><td>White <code>#FFFFFF</code></td><td>Ideal. The default for a reason.</td></tr>
          <tr><td>Navy <code>#1E3A8A</code></td><td>White</td><td>Safe, and softer than pure black.</td></tr>
          <tr><td>Deep teal <code>#0F766E</code></td><td>Very light mint <code>#E8F6F3</code></td><td>Works. Keep the background this light.</td></tr>
          <tr><td>Brand red <code>#B3261E</code></td><td>White</td><td>Works, though red prints darker than it looks on screen.</td></tr>
          <tr><td>Yellow <code>#FACC15</code></td><td>White</td><td>Fails. Yellow is too bright to read as a square.</td></tr>
          <tr><td>Light grey <code>#CBD5E1</code></td><td>White</td><td>Fails. The usual cause of &ldquo;it scanned on my screen but not on paper&rdquo;.</td></tr>
          <tr><td>White</td><td>Black</td><td>Inverted. Risky; many scanners refuse it.</td></tr>
        </tbody>
      </table>
    </div>
    <p>Printing dulls colour slightly and paper is never pure white, which is why a pair that just passes on screen is worth darkening by one step before it goes to a printer.</p>

    <h2 id="dark">Codes for dark backgrounds</h2>
    <p>On a dark poster or a black menu, an inverted code looks far better but is the most common way to break scanning. If the design demands it, do two things: raise the contrast well past the minimum, and add a generous quiet zone of the background colour around the code, at least four modules wide. Then test with several phones, including an older Android model, before committing to print.</p>

    <h2 id="logos">Logos and error correction</h2>
    <p>A QR code carries backup copies of its own data, and how much it can lose is set by its error correction level. A logo covering the middle destroys modules, so the generator switches to the high level (about 30% recoverable) whenever you add one. That keeps the code readable but it is not unlimited.</p>
    <ul>
      <li>Keep the logo under roughly a fifth of the width of the code. At a fifth the code still has room to rebuild itself.</li>
      <li>Do not place a logo over any of the three large corner squares; those tell the scanner where the code begins.</li>
      <li>A square image with a transparent or white surround reads best. Long logos force a bigger centre, which eats the margin.</li>
      <li>Adding a logo deletes data capacity, so shorten very long content before you add one.</li>
    </ul>

    <h2 id="styles">Dots, corners and gradients</h2>
    <p>Rounded dots and circle corners are safe as long as each shape still covers its own module: the scanner samples the middle of a module, and a dot centred there is read the same as a square. The style that breaks codes is one where the shapes shrink until the module is mostly empty, or where they touch and bleed into the gap between modules.</p>
    <p>Gradients are riskier than solid colour. The dark end of the gradient may pass the contrast test while the light end quietly fails, and the pattern lies across the whole code. If you want a gradient, test both ends of it in print.</p>

    <h2 id="test">Test before you print</h2>
    <p>Three checks cost under a minute and catch nearly everything:</p>
    <ol>
      <li>Scan the code on screen with a phone held at arm&rsquo;s length, then again from about 30 cm.</li>
      <li>Print one copy on the paper and printer you will actually use, then scan that. Screens emit light; paper reflects it.</li>
      <li>Ask someone with a different phone to scan it, ideally an older device with a weaker camera.</li>
    </ol>
    <p>Then set the printed size: for a poster read from two metres, the code should be at least 6 cm wide; for a table card read at 30 cm, 2.5 cm is enough. Bigger is better than denser.</p>''',
        '''<div class="guide-cta">
      <a class="btn btn-primary" href="../#generators">Design a code</a>
      <a class="btn btn-ghost" href="./">All guides</a>
    </div>
    <div class="guide-next">
      <p>Next: <a href="static-vs-dynamic-qr-codes">Static and dynamic QR codes</a> &mdash; whether a code you print today can ever be changed.</p>
    </div>'''),
}

AR1 = {
    'title': 'ألوان رموز QR وشعاراتها وأحجامها التي تُمسح فعلًا',
    'article': article(
        'ar', 'ألوان رموز QR وشعاراتها وأحجامها التي تُمسح فعلًا',
        'الرمز المنسّق قد يبدو أجمل بكثير من مربع أسود بسيط، وقد يكون أيضًا سبب استسلام الهاتف. يشرح هذا الدليل التباين الذي يحتاجه الماسح، وأي أزواج الألوان تعمل، وكم مساحة يجوز أن يأخذها الشعار في الوسط، وكيف تختبر الرمز قبل طباعة ألف نسخة منه.',
        [('contrast', 'القاعدة الوحيدة المهمة'), ('pairs', 'أزواج ألوان تعمل'),
         ('dark', 'رموز على خلفيات داكنة'), ('logos', 'الشعارات وتصحيح الأخطاء'),
         ('styles', 'النقاط والزوايا والتدرجات'), ('test', 'اختبر قبل الطباعة')],
        '''    <h2 id="contrast">القاعدة الوحيدة المهمة</h2>
    <p>الكاميرا لا تقرأ اللون، بل تقرأ السطوع. المهم هو الفرق في السطوع بين المربعات والخلفية، لا مدى اختلاف اللونين في نظرك. فقد يكون اللونان مختلفين تمامًا في الدرجة ومتشابهين في السطوع، فيرى الماسح شكلًا رماديًا واحدًا ولا يجد شيئًا.</p>
    <p>الهدف العملي نسبة تباين 3:1 على الأقل، و4.5:1 إن أردت أن يعمل الرمز في إضاءة ضعيفة. ويقيس المولّد هذه النسبة تلقائيًا وينبّهك فورًا إذا نزل الزوج تحت 3:1، فلا تحتاج إلى التخمين.</p>
    <div class="callout">
      <p><strong>مربعات داكنة على خلفية فاتحة.</strong> كل ماسحات الهواتف الشائعة تتوقع أن تكون المربعات أغمق من الورق. المربعات الفاتحة على خلفية داكنة تبدو لافتة لكنها تفشل في كثير من أجهزة أندرويد، فاحتفظ بهذا النمط للأعمال التي تستطيع اختبارها بنفسك.</p>
    </div>

    <h2 id="pairs">أزواج ألوان تعمل</h2>
    <div class="table-scroll">
      <table class="guide-table">
        <thead><tr><th>المقدمة</th><th>الخلفية</th><th>الحكم</th></tr></thead>
        <tbody>
          <tr><td>أسود قريب <code>#111827</code></td><td>أبيض <code>#FFFFFF</code></td><td>مثالي، وهو الافتراضي لسبب.</td></tr>
          <tr><td>كحلي <code>#1E3A8A</code></td><td>أبيض</td><td>آمن وأهدأ من الأسود الصريح.</td></tr>
          <tr><td>فيروزي غامق <code>#0F766E</code></td><td>نعناعي فاتح جدًا <code>#E8F6F3</code></td><td>يعمل، بشرط أن تبقى الخلفية بهذا الفتح.</td></tr>
          <tr><td>أحمر العلامة <code>#B3261E</code></td><td>أبيض</td><td>يعمل، لكن الأحمر يُطبع أغمق مما يبدو على الشاشة.</td></tr>
          <tr><td>أصفر <code>#FACC15</code></td><td>أبيض</td><td>يفشل، فالأصفر أفتح من أن يُقرأ كمربع.</td></tr>
          <tr><td>رمادي فاتح <code>#CBD5E1</code></td><td>أبيض</td><td>يفشل، وهو السبب المعتاد لعبارة «عمل على الشاشة ولم يعمل على الورق».</td></tr>
          <tr><td>أبيض</td><td>أسود</td><td>معكوس، ومحفوف بالخطر؛ كثير من الماسحات ترفضه.</td></tr>
        </tbody>
      </table>
    </div>
    <p>الطباعة تُخفت اللون قليلًا، والورق ليس أبيض نقيًا أبدًا؛ ولذلك يستحق الزوج الذي يمر بصعوبة على الشاشة أن تُغمّقه درجة واحدة قبل أن يذهب إلى المطبعة.</p>

    <h2 id="dark">رموز على خلفيات داكنة</h2>
    <p>على ملصق داكن أو قائمة سوداء، يبدو الرمز المعكوس أفضل بكثير لكنه أكثر أسباب تعطّل المسح شيوعًا. وإذا فرض التصميم ذلك، فافعل أمرين: ارفع التباين إلى ما يتجاوز الحد الأدنى بكثير، وأضف هامشًا سخيًا بلون الخلفية حول الرمز بعرض أربع وحدات على الأقل. ثم اختبره بعدة هواتف، من بينها جهاز أندرويد أقدم، قبل أن تلتزم بالطباعة.</p>

    <h2 id="logos">الشعارات وتصحيح الأخطاء</h2>
    <p>يحمل رمز QR نسخًا احتياطية من بياناته، ويحدد مستوى تصحيح الأخطاء كم يمكنه أن يفقد. والشعار الذي يغطي الوسط يتلف مربعات، ولذلك ينتقل المولّد إلى المستوى المرتفع (نحو 30% قابل للاستعادة) فور إضافة شعار. وهذا يحافظ على قابلية القراءة لكنه ليس بلا حدود.</p>
    <ul>
      <li>أبقِ الشعار تحت خُمس عرض الرمز تقريبًا؛ فعند الخُمس يبقى للرمز مجال لإعادة بناء نفسه.</li>
      <li>لا تضع الشعار فوق أي من المربعات الثلاثة الكبيرة في الزوايا؛ فهي تدل الماسح على بداية الرمز.</li>
      <li>الصورة المربعة ذات الحواف الشفافة أو البيضاء تُقرأ أفضل. والشعارات الطويلة تفرض مركزًا أكبر يلتهم الهامش.</li>
      <li>إضافة الشعار تحذف مساحة من البيانات، فاختصر المحتوى الطويل جدًا قبل إضافته.</li>
    </ul>

    <h2 id="styles">النقاط والزوايا والتدرجات</h2>
    <p>النقاط المستديرة وزوايا الدوائر آمنة ما دام كل شكل يغطي وحدته: فالماسح يأخذ عيّنة من منتصف الوحدة، والنقطة المتمركزة هناك تُقرأ كالمربع. أما النمط الذي يعطّل الرموز فهو الذي تتقلص فيه الأشكال حتى تفرغ الوحدة تقريبًا، أو تتلامس فتسيل إلى الفجوة بين الوحدات.</p>
    <p>التدرجات أكثر خطرًا من اللون الواحد. فقد يجتاز الطرف الغامق من التدرج اختبار التباين بينما يفشل الطرف الفاتح بهدوء، والنمط يمتد على الرمز كله. وإن أردت تدرجًا فاختبر طرفيه في الطباعة.</p>

    <h2 id="test">اختبر قبل الطباعة</h2>
    <p>ثلاثة فحوص لا تستغرق دقيقة وتكشف معظم المشكلات:</p>
    <ol>
      <li>امسح الرمز على الشاشة وهاتفك على مسافة ذراع، ثم مرة أخرى من نحو 30 سم.</li>
      <li>اطبع نسخة على الورق وبالطابعة التي ستستخدمها فعلًا ثم امسحها؛ فالشاشة تُصدر الضوء والورق يعكسه.</li>
      <li>اطلب من شخص بهاتف مختلف مسحه، ويُفضّل جهاز أقدم بكاميرا أضعف.</li>
    </ol>
    <p>ثم حدّد الحجم المطبوع: للملصق الذي يُقرأ من مترين يجب أن يكون عرض الرمز 6 سم على الأقل، وللبطاقة التي تُقرأ من 30 سم يكفي 2.5 سم. والأكبر أفضل من الأكثف.</p>''',
        '''<div class="guide-cta">
      <a class="btn btn-primary" href="../#generators">صمّم رمزًا</a>
      <a class="btn btn-ghost" href="./">كل الأدلة</a>
    </div>
    <div class="guide-next">
      <p>التالي: <a href="static-vs-dynamic-qr-codes">الرموز الثابتة والديناميكية</a> &mdash; هل يمكن تغيير رمز طبعته اليوم؟</p>
    </div>'''),
}

EN2 = {
    'title': 'Static and Dynamic QR Codes: Which One You Need',
    'article': article(
        'en', 'Static and dynamic QR codes',
        '&ldquo;Can I change the link later?&rdquo; is the question that decides which kind of code you need. '
        'This guide explains what a static code really is, what a dynamic one costs you in control, '
        'what happens when the company behind a redirect shuts down, and how to choose for a menu, a poster or a business card.',
        [('static', 'What static means'), ('dynamic', 'What dynamic costs'),
         ('editing', 'Editing a code later'), ('expiry', 'Expiry and redirects'),
         ('choose', 'Which to choose'), ('print', 'Printing a static code well')],
        '''    <h2 id="static">What static means</h2>
    <p>A static code carries its content inside the picture. The address, the WiFi password or the contact card is encoded into the modules themselves, so the phone reads it without asking any server anything. Delete the website that made it and the code still works, exactly as a printed sentence still works after the author has gone.</p>
    <p>Every code from this site is static. It is also why the code never expires and why nothing you type is ever sent anywhere.</p>

    <h2 id="dynamic">What dynamic costs</h2>
    <p>A dynamic code holds a short redirect address belonging to a service. That service looks up where the code should go and forwards the phone there. You get the ability to change the destination without reprinting, and the service gets a record of every scan.</p>
    <p>The trade is control. The code is now a rented door: if the subscription lapses, the service closes, or the account is lost, the printed code opens an error page instead of your menu. When you see a poster whose code points at a dead link, that is usually what happened, not a printing fault.</p>

    <h2 id="editing">Editing a code later</h2>
    <p>You cannot edit a static code; it is a picture of data. What you can do is make the content itself easy to change: point a static code at a page you control, and change that page whenever you like. The address stays the same, so the code stays valid. This is how most long-lived static codes stay useful for years without a redirect service in the middle.</p>

    <h2 id="expiry">Expiry and redirects</h2>
    <div class="table-scroll">
      <table class="guide-table">
        <thead><tr><th></th><th>Static</th><th>Dynamic</th></tr></thead>
        <tbody>
          <tr><td>Content lives</td><td>Inside the picture</td><td>On the provider&rsquo;s server</td></tr>
          <tr><td>Can change the target</td><td>No</td><td>Yes</td></tr>
          <tr><td>Stops working if a company closes</td><td>Never</td><td>Likely</td></tr>
          <tr><td>Scan statistics</td><td>None</td><td>Yes, tracked by the provider</td></tr>
          <tr><td>Cost</td><td>Free</td><td>Often a subscription</td></tr>
          <tr><td>Best for</td><td>WiFi, contacts, permanent pages</td><td>Campaigns you expect to re-target</td></tr>
        </tbody>
      </table>
    </div>

    <h2 id="choose">Which to choose</h2>
    <p>Choose static when the content will not change: a WiFi password, a contact card, a fixed opening address, a table card pointing at a menu page you can edit yourself. These are also the cases where a code is printed once and expected to work for years.</p>
    <p>Choose dynamic only when you genuinely need to re-target the same printed code, such as a poster campaign that changes its landing page each month, and only from a provider whose terms you are willing to depend on. If you are unsure, static plus a page you control gives you most of the flexibility and none of the risk.</p>

    <h2 id="print">Printing a static code well</h2>
    <p>Because a static code packs all its content into the picture, more text means a denser code with smaller modules. A short address stays easy to scan at small sizes; a long one may need a bigger print or a shorter link.</p>
    <ul>
      <li>Use the shortest address that still does the job, and avoid tracking parameters.</li>
      <li>Print SVG for anything larger than a business card; it stays sharp at any size.</li>
      <li>Leave a quiet zone around the code; do not let a design crop into it.</li>
      <li>Scan the actual printed piece before the full run.</li>
    </ul>''',
        '''<div class="guide-cta">
      <a class="btn btn-primary" href="../#generators">Make a static code</a>
      <a class="btn btn-ghost" href="./">All guides</a>
    </div>
    <div class="guide-next">
      <p>Next: <a href="qr-code-colours-and-logos">Colours, logos and sizes that still scan</a>.</p>
    </div>'''),
}

AR2 = {
    'title': 'الرموز الثابتة والديناميكية: أيّهما تحتاج',
    'article': article(
        'ar', 'الرموز الثابتة والديناميكية',
        'سؤال «هل أستطيع تغيير الرابط لاحقًا؟» هو ما يحدد نوع الرمز الذي تحتاجه. يشرح هذا الدليل ما يعنيه الرمز الثابت حقًا، وما تكلفك إياه الديناميكية من تحكم، وما يحدث حين تُغلق الشركة التي تدير إعادة التوجيه، وكيف تختار لقائمة طعام أو ملصق أو بطاقة عمل.',
        [('static', 'ماذا يعني الثابت'), ('dynamic', 'ماذا تكلف الديناميكية'),
         ('editing', 'تغيير الرمز لاحقًا'), ('expiry', 'الانتهاء وإعادة التوجيه'),
         ('choose', 'أيّهما تختار'), ('print', 'طباعة الرمز الثابت بجودة')],
        '''    <h2 id="static">ماذا يعني الثابت</h2>
    <p>الرمز الثابت يحمل محتواه داخل الصورة. العنوان أو كلمة مرور الواي فاي أو بطاقة التواصل مُشفّرة في المربعات نفسها، فيقرأها الهاتف دون أن يسأل أي خادم. واحذف الموقع الذي أنشأه، وسيظل الرمز يعمل، كما تظل جملة مطبوعة تعمل بعد رحيل كاتبها.</p>
    <p>وكل رمز من هذا الموقع ثابت. ولهذا لا ينتهي صلاحيته أبدًا، ولهذا لا يُرسل أي شيء تكتبه إلى أي مكان.</p>

    <h2 id="dynamic">ماذا تكلف الديناميكية</h2>
    <p>الرمز الديناميكي يحمل عنوان إعادة توجيه قصيرًا يخص خدمة ما. تبحث الخدمة عن وجهة الرمز وتُحوّل الهاتف إليها. فتحصل على إمكانية تغيير الوجهة دون إعادة الطباعة، وتحصل الخدمة على سجل لكل عملية مسح.</p>
    <p>والمقابل هو التحكم. صار الرمز بابًا مستأجرًا: إن انتهى الاشتراك أو أُغلقت الخدمة أو ضاع الحساب، فتح الرمز المطبوع صفحة خطأ بدلًا من قائمتك. وحين ترى ملصقًا يشير رمزه إلى رابط ميت، فهذا هو السبب المعتاد وليس خطأً في الطباعة.</p>

    <h2 id="editing">تغيير الرمز لاحقًا</h2>
    <p>لا يمكن تعديل رمز ثابت؛ فهو صورة لبيانات. لكن يمكنك أن تجعل المحتوى نفسه سهل التغيير: وجّه رمزًا ثابتًا إلى صفحة تملكها، وعدّل تلك الصفحة متى شئت. يبقى العنوان كما هو فيبقى الرمز صالحًا. وهكذا تظل معظم الرموز الثابتة الطويلة العمر مفيدة لسنوات دون خدمة إعادة توجيه في الوسط.</p>

    <h2 id="expiry">الانتهاء وإعادة التوجيه</h2>
    <div class="table-scroll">
      <table class="guide-table">
        <thead><tr><th></th><th>ثابت</th><th>ديناميكي</th></tr></thead>
        <tbody>
          <tr><td>مكان المحتوى</td><td>داخل الصورة</td><td>على خادم المزوّد</td></tr>
          <tr><td>إمكانية تغيير الوجهة</td><td>لا</td><td>نعم</td></tr>
          <tr><td>يتوقف إذا أُغلقت الشركة</td><td>أبدًا</td><td>مرجّح</td></tr>
          <tr><td>إحصاءات المسح</td><td>لا</td><td>نعم، يجمعها المزوّد</td></tr>
          <tr><td>التكلفة</td><td>مجاني</td><td>غالبًا اشتراك</td></tr>
          <tr><td>الأفضل لـ</td><td>الواي فاي، وجهات الاتصال، الصفحات الدائمة</td><td>الحملات التي تتوقع تغيير وجهتها</td></tr>
        </tbody>
      </table>
    </div>

    <h2 id="choose">أيّهما تختار</h2>
    <p>اختر الثابت حين لن يتغير المحتوى: كلمة مرور واي فاي، أو بطاقة تواصل، أو عنوان ثابت، أو بطاقة طاولة تشير إلى صفحة قائمة تستطيع تعديلها بنفسك. وهذه أيضًا الحالات التي تُطبع فيها البطاقة مرة واحدة ويُتوقع أن تعمل سنوات.</p>
    <p>واختر الديناميكي فقط إذا كنت تحتاج فعلًا إلى إعادة توجيه الرمز المطبوع نفسه، كحملة ملصقات تغيّر صفحتها كل شهر، ومن مزوّد تقبل الاعتماد على شروطه. وإن لم تكن متأكدًا، فالرمز الثابت مع صفحة تملكها يمنحك معظم المرونة وبلا مخاطرة.</p>

    <h2 id="print">طباعة الرمز الثابت بجودة</h2>
    <p>لأن الرمز الثابت يحزم كل محتواه في الصورة، فالنص الأكثر يعني رمزًا أكثف ووحدات أصغر. والعنوان القصير يبقى سهل المسح بأحجام صغيرة، أما الطويل فقد يحتاج طباعة أكبر أو رابطًا أقصر.</p>
    <ul>
      <li>استخدم أقصر عنوان يؤدي الغرض، وتجنّب معاملات التتبع.</li>
      <li>اطبع SVG لأي شيء أكبر من بطاقة عمل؛ فسيبقى حادًا بأي حجم.</li>
      <li>اترك هامشًا حول الرمز، ولا تدع التصميم يقصّه.</li>
      <li>امسح القطعة المطبوعة نفسها قبل الطبعة الكاملة.</li>
    </ul>''',
        '''<div class="guide-cta">
      <a class="btn btn-primary" href="../#generators">أنشئ رمزًا ثابتًا</a>
      <a class="btn btn-ghost" href="./">كل الأدلة</a>
    </div>
    <div class="guide-next">
      <p>التالي: <a href="qr-code-colours-and-logos">الألوان والشعارات والأحجام التي تُمسح</a>.</p>
    </div>'''),
}

PAGES = [
    ('qr-code-colours-and-logos', EN1, AR1,
     'Which colours, logos and styles still scan: the contrast a camera needs, safe colour pairs, how large a centre logo may be, and how to test a code before printing.',
     'أي الألوان والشعارات والأنماط تبقى قابلة للمسح: التباين الذي تحتاجه الكاميرا، وأزواج ألوان آمنة، وحجم الشعار المسموح، وكيف تختبر الرمز قبل الطباعة.'),
    ('static-vs-dynamic-qr-codes', EN2, AR2,
     'Static or dynamic QR code? What lives inside a static code, what a redirect service costs you in control, what happens when it shuts down, and how to choose.',
     'رمز ثابت أم ديناميكي؟ ما يعيش داخل الرمز الثابت، وما تكلفك إياه خدمة إعادة التوجيه، وما يحدث عند إغلاقها، وكيف تختار.'),
]

for slug, en, ar, summary_en, summary_ar in PAGES:
    out = ROOT / (slug + '.html')
    out.write_text(page(slug, en, ar, summary_en, summary_ar), encoding='utf-8')
    print('wrote', out, out.stat().st_size, 'bytes')
