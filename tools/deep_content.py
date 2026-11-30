"""Long-form sections added below the tool or the article on ten pages.

Kept apart from the builders so the page templates stay untouched: each block is
plain HTML that is dropped in just before ``</main>``, plus the FAQ pairs that
become an FAQPage block in the head of pages that already carry schema.
"""

import json


def faq_ld(pairs):
    """Return an FAQPage JSON-LD script for a list of (question, answer) pairs."""
    items = ",".join(
        '{"@type":"Question","name":%s,"acceptedAnswer":{"@type":"Answer","text":%s}}'
        % (json.dumps(q, ensure_ascii=False), json.dumps(a, ensure_ascii=False))
        for q, a in pairs)
    return ('<script type="application/ld+json">{"@context":"https://schema.org",'
            '"@type":"FAQPage","mainEntity":[%s]}</script>' % items)


# ------------------------------------------------------------------ tool pages
# These are inserted inside <main>, after the tool and its existing sections.

TOOL_DEEP = {
    ("bulk", "en"): {
        "html": """
  <section class="wrap section" aria-labelledby="what-title">
    <h2 id="what-title">What a bulk QR generator is, and who needs one</h2>
    <p>A bulk generator takes a list and gives back a matching set of QR codes, one code per line. Instead of
    filling in a single-code form fifty times and renaming every download by hand, you paste the whole list once
    and receive every code together in one ZIP file.</p>
    <p>It is the tool for work that repeats. A shop with a different offer page for each branch, a restaurant
    whose tables all open the same menu but want a code per table, an event where every badge carries its own
    check-in address, a teacher giving five groups five different links: in all of these the codes differ only
    in the address, and the addresses already sit in a column of a spreadsheet. Copying that column is the whole
    job, and the batch is what saves the afternoon.</p>
  </section>

  <section class="wrap section" aria-labelledby="how-title">
    <h2 id="how-title">How to use it</h2>
    <ol class="guide-steps">
      <li><strong>Build the list outside the tool.</strong> Keep it in a spreadsheet where you can sort, filter
      and fix typos. One column is enough; the order of the rows becomes the order of the files.</li>
      <li><strong>Clean the column before pasting.</strong> Trim stray spaces at the ends, remove blank rows and
      make sure every line is either a full address starting with https:// or a plain piece of text. A missing
      <code>https://</code> turns a link into text that phones will show but not open.</li>
      <li><strong>Check the preview.</strong> The first three codes are shown at reading size. Scan one of them
      with your own phone before you commit to the rest of the batch.</li>
      <li><strong>Download the ZIP and keep the text sheet.</strong> The archive holds the PNG files and a
      <code>codes.txt</code> pairing each file with its line. Without it, numbered files are hard to match back to
      your rows.</li>
    </ol>
  </section>

  <section class="wrap section" aria-labelledby="tips-title">
    <h2 id="tips-title">Four practical tips</h2>
    <h3>Print at 25 mm or wider</h3>
    <p>Below about 20 mm a printed code depends on the printer more than on the file: home printers spread ink by
    a fraction of a millimetre, enough to blur the small modules. On A4 with 12 mm margins, 25 mm codes fit seven
    across and nine down.</p>
    <h3>Keep the dark-on-light rule</h3>
    <p>Black on white scans fastest. If your brand needs colour, keep the modules very dark and the background
    very light, and never invert the code: white on dark fails on many phones in low light.</p>
    <h3>Test three, not one</h3>
    <p>Scan the first code, one from the middle and the last. They were made the same way, so if those three read,
    the rest will too.</p>
  </section>

  <section class="wrap section" aria-labelledby="faq-title">
    <h2 id="faq-title">Questions people ask</h2>
    <h3>How many codes can I make at once?</h3>
    <p>One ZIP holds up to 100 codes. For more, download the first hundred, clear the box and paste the next.</p>
    <h3>Does each line have to be a link?</h3>
    <p>No. Coupon words, table numbers and instructions all work. A line that looks like a web address should
    include <code>https://</code> so phones offer to open it.</p>
    <h3>Are my links uploaded anywhere?</h3>
    <p>No. The images and the ZIP are made inside your browser, so nothing is sent to a server.</p>
    <h3>What ends up inside the ZIP?</h3>
    <p>One PNG per line at 600 by 600 pixels, plus the <code>codes.txt</code> sheet. That size prints well at 25
    to 40 mm.</p>
  </section>

  <section class="wrap section" aria-labelledby="more-title">
    <h2 id="more-title">Where to go next</h2>
    <p>For sheet layout, read <a href="/guides/bulk-qr-codes">the bulk guide</a>. For two or three codes,
    <a href="/url-qr-code-generator">the single link generator</a> is quicker.</p>
  </section>
""",
        "faq": [
            ("How many codes can I make at once?",
             "One ZIP holds up to 100 codes. For a larger batch, download the first hundred, clear the box and "
             "paste the next hundred."),
            ("Does each line have to be a link?",
             "No. Any short piece of text works, such as a coupon word, a table number or an instruction. A line "
             "that looks like a web address should include https:// so phones offer to open it."),
            ("Are my links uploaded anywhere?",
             "No. The QR images and the ZIP are generated in your browser, and nothing is sent to a server."),
            ("What ends up inside the ZIP?",
             "One PNG per line at 600 by 600 pixels, plus a codes.txt sheet that maps each file name to its line."),
        ],
    },

    ("bulk", "ar"): {
        "html": """
  <section class="wrap section" aria-labelledby="what-title-ar">
    <h2 id="what-title-ar">ما هو مولد الرموز بالجملة، ولمن يفيد</h2>
    <p>المولد بالجملة يأخذ قائمة ويعيد مجموعة رموز QR تقابلها، رمزًا لكل سطر. بدل أن تفتح نموذج الرمز الواحد
    خمسين مرة وتعيد تسمية كل ملف تنزيل بيدك، تلصق القائمة مرة واحدة وتستلم كل الرموز في ملف مضغوط واحد.</p>
    <p>هو أداة العمل المتكرر: متجر لكل فرع منه صفحة عرض مختلفة، ومطعم تفتح طاولاته القائمة نفسها لكنه يريد
    رمزًا لكل طاولة، وفعالية يحمل كل شارة فيها رابط تسجيل خاصًا بها، ومعلّم يوزّع على خمس مجموعات خمسة روابط
    مختلفة. في كل هذه الحالات لا يختلف الرمز إلا في العنوان، والعناوين موجودة أصلًا في عمود داخل جدول. نسخ
    ذلك العمود هو المهمة كلها، والدفعة هي ما يوفّر عليك بقية النهار.</p>
    <p>ولأن الرموز تُرسم داخل متصفحك، لا تصل القائمة إلى أي خادم. وهذا يهم كثيرًا حين تحتوي السطور على روابط
    حجز خاصة، أو عناوين تسجيل تُستخدم مرة واحدة، أو نصوص تخص عميلًا بعينه.</p>
  </section>

  <section class="wrap section" aria-labelledby="how-title-ar">
    <h2 id="how-title-ar">كيف تستخدمه</h2>
    <ol class="guide-steps">
      <li><strong>جهّز القائمة خارج الأداة.</strong> أبقِها في جدول تستطيع فيه الفرز والتصفية وتصحيح الأخطاء.
      يكفي عمود واحد، وترتيب الصفوف هو ترتيب الملفات.</li>
      <li><strong>نظّف العمود قبل اللصق.</strong> احذف المسافات الزائدة في الأطراف والصفوف الفارغة، وتأكد أن كل
      سطر إما عنوان كامل يبدأ بـ <code>https://</code> أو نص عادي. غياب <code>https://</code> يحوّل الرابط إلى
      نص يعرضه الهاتف دون أن يفتحه.</li>
      <li><strong>الصق ثم راجع العدد.</strong> العدّاد أسفل المربع يخبرك بعدد الأسطر الصالحة. قارنه بعدد صفوف
      جدولك؛ وأي اختلاف يعني غالبًا سطرًا فارغًا أو سطرًا انقسم إلى سطرين أثناء النسخ.</li>
      <li><strong>افحص المعاينة.</strong> تظهر أول ثلاثة رموز بمقاس القراءة. امسح واحدًا منها بهاتفك قبل أن
      تعتمد بقية الدفعة.</li>
      <li><strong>نزّل الملف واحتفظ بورقة النصوص.</strong> يحتوي الملف المضغوط صور PNG وورقة <code>codes.txt</code>
      تربط اسم كل ملف بالسطر الخاص به. احفظها بجانب الصور؛ فمجلد أسماء مرقّمة يصعب مطابقته بصفوفك دونها.</li>
    </ol>
  </section>

  <section class="wrap section" aria-labelledby="tips-title-ar">
    <h2 id="tips-title-ar">أربع نصائح عملية</h2>
    <h3>اطبع بعرض 25 مم أو أكثر</h3>
    <p>تحت 20 مم تقريبًا يبدأ الرمز المطبوع يعتمد على الطابعة أكثر من الملف. تنشر الطابعات المنزلية الحبر
    بزيادة أو نقصان جزء من المليمتر، وهذا كافٍ لطمس الوحدات الصغيرة التي تحمل البيانات. في ورقة A4 بهوامش
    12 مم تتسع سبعة رموز عرضًا وتسعة طولًا بمقاس 25 مم.</p>
    <h3>التزم بقاعدة الغامق على الفاتح</h3>
    <p>الوحدات السوداء على خلفية بيضاء تُمسح أسرع. وإن كان لون علامتك ضروريًا فاجعل الوحدات غامقة جدًا والخلفية
    فاتحة جدًا، ولا تعكس الرمز أبدًا: الوحدات البيضاء على خلفية غامقة تفشل على عدد غير قليل من الهواتف، خصوصًا
    في الإضاءة الضعيفة.</p>
    <h3>افحص ثلاثة لا واحدًا</h3>
    <p>امسح الأول ورمزًا من المنتصف والأخير. الثلاثة صُنعت بالطريقة نفسها، فإن قُرئت فبقية الدفعة كذلك.</p>
    <h3>اختصر العناوين الطويلة أولًا</h3>
    <p>العنوان الطويل المصحوب بمعاملات تتبع يضيف وحدات إلى النمط. وحدات أقل تعني مربعات أكبر على الورق ورمزًا
    يُقرأ حتى من الطرف الآخر للغرفة.</p>
  </section>

  <section class="wrap section" aria-labelledby="faq-title-ar">
    <h2 id="faq-title-ar">أسئلة تتكرر</h2>
    <h3>كم رمزًا يمكن إنشاؤه في المرة؟</h3>
    <p>يستوعب الملف الواحد حتى 100 رمز. وإن احتجت أكثر، نزّل المئة الأولى ثم أفرغ المربع والصق المئة التالية؛
    تُرقَّم الملفات من 001 في كل ملف مضغوط، فانقلها أو أعد تسميتها بين الدفعات لتبقى الأرقام مختلفة.</p>
    <h3>هل يجب أن يكون كل سطر رابطًا؟</h3>
    <p>لا. أي نص قصير يعمل: كلمة خصم أو رقم طاولة أو تعليمات. والسطر الشبيه بعنوان موقع يجب أن يتضمن
    <code>https://</code> ليفتحه الهاتف.</p>
    <h3>هل تُرفع روابطي إلى خادم؟</h3>
    <p>لا. تُنشأ الصور داخل متصفحك ويُجمع الملف المضغوط هناك أيضًا. لا يُرسل شيء، ولهذا تستمر الأداة في العمل
    باتصال بطيء بعد تحميل الصفحة.</p>
    <h3>ماذا يوجد داخل الملف المضغوط؟</h3>
    <p>صورة PNG لكل سطر بمقاس 600 × 600 بكسل، مع ورقة <code>codes.txt</code> تربط كل ملف بسطره. هذا المقاس
    مريح للطباعة بين 25 و40 مم وواضح بما يكفي على شاشة الهاتف.</p>
  </section>

  <section class="wrap section" aria-labelledby="limits-title-ar">
    <h2 id="limits-title-ar">حين لا تكون الدفعة هي الحل</h2>
    <p>الدفعة مناسبة حين تكون القيم معروفة ومكتوبة. أما إن كانت الروابط ستتغير كل أسبوع، أو تحتاج إلى تتبع من
    فتح الرمز، فالملف الثابت ليس الأداة المناسبة؛ ستحتاج رابطًا يمكن تعديله لاحقًا بدل إعادة الطباعة. كذلك لا
    تفيد الدفعة إن كان العدد ثلاثة أو أربعة، لأن كتابة قائمة من أربعة أسطر لا توفّر وقتًا يُذكر.</p>
    <p>وحالة ثالثة تستحق الانتباه: حين تختلف الرموز في أكثر من قيمة. إن كان لكل طاولة رابط واسم عرض مختلفان،
    فالملف المضغوط يعطي رمزًا لكل سطر فقط. في هذه الحالة أنشئ دفعة لكل مجموعة، أو استخدم الرمز الواحد مع فرق
    يظهر بعد المسح.</p>
  </section>

  <section class="wrap section" aria-labelledby="workflow-title-ar">
    <h2 id="workflow-title-ar">ترتيب العمل قبل التوليد وبعده</h2>
    <p>اجعل للعمل خطوتين واضحتين: تحضير القائمة، ثم توليد الدفعة. في التحضير راجع الترتيب والأسماء واحذف ما لا
    تحتاجه؛ وفي التوليد لا تعدّل شيئًا، فقط الصق ونزّل. الفصل بين الخطوتين يمنع أشهر خطأ في هذا العمل: تعديل
    سطر في المربع بعد التوليد ثم تنزيل الملف مرة أخرى، فيصبح لديك ملفان بترقيم واحد ومحتوى مختلف.</p>
    <p>وبعد التنزيل، افتح المجلد وانظر إلى ورقة codes.txt قبل أن ترسل الملف إلى أحد. إن كان عدد الأسطر فيها
    يطابق ما تتوقعه فالدفعة سليمة، وإن اختلف فالتصحيح هنا أسرع بكثير من التصحيح بعد الطباعة. واسمح لنفسك
    بدقيقتين لفحص ثلاثة رموز: الأول ورمز من المنتصف والأخير.</p>
  </section>

  <section class="wrap section" aria-labelledby="more-title-ar">
    <h2 id="more-title-ar">إلى أين بعد ذلك</h2>
    <p>إن كنت لم تحسم بعد طريقة توزيع الدفعة على الورق فاقرأ
    <a href="/ar/guides/bulk-qr-codes">دليل الرموز بالجملة</a>؛ وإن كانت حاجتك رمزين أو ثلاثة فقط فـ
    <a href="/ar/url-qr-code">مولد الرابط الواحد</a> أسرع من بناء قائمة.</p>
  </section>
""",
        "faq": [
            ("كم رمزًا يمكن إنشاؤه في المرة؟",
             "يستوعب الملف الواحد حتى 100 رمز. ولدفعة أكبر، نزّل المئة الأولى ثم أفرغ المربع والصق المئة "
             "التالية."),
            ("هل يجب أن يكون كل سطر رابطًا؟",
             "لا. أي نص قصير يعمل، مثل كلمة خصم أو رقم طاولة أو تعليمات. والسطر الذي يشبه عنوان موقع يجب أن "
             "يتضمن https:// ليعرض الهاتف فتحه."),
            ("هل تُرفع روابطي إلى خادم؟",
             "لا. تُنشأ الصور وملف ZIP داخل متصفحك، ولا يُرسل شيء إلى أي خادم."),
            ("ماذا يوجد داخل الملف المضغوط؟",
             "صورة PNG لكل سطر بمقاس 600 × 600 بكسل، مع ورقة codes.txt تربط اسم كل ملف بسطره."),
        ],
    },

    ("frame", "en"): {
        "html": """
  <section class="wrap section" aria-labelledby="what-title">
    <h2 id="what-title">What a framed code is for</h2>
    <p>A framed code is a QR code with a border and a short line of text around it. The frame does two jobs the
    pattern cannot: it tells a stranger what the code is for, and it makes the code look like part of your
    material rather than a sticker dropped on it.</p>
    <p>These are pages that have to work without an explanation. A café puts a code on the table and a guest has to
    see at a glance that scanning opens the menu. A market stall prints a code for its payment page, a salon
    leaves a booking link at the desk, a club pins a sign-up code to a noticeboard. In each case the frame carries
    the words that make the code self-explanatory, and it stays outside the white margin scanners rely on.</p>
  </section>

  <section class="wrap section" aria-labelledby="how-title">
    <h2 id="how-title">How to use it</h2>
    <ol class="guide-steps">
      <li><strong>Decide what the code opens.</strong> A menu page, a booking form, a payment link or a short
      piece of text. Paste it in the first field, keeping the address as short as you can.</li>
      <li><strong>Write the call to action.</strong> Three or four words: Scan for the menu, Order here, Join our
      Wi-Fi. It is read at arm's length, so long sentences disappear.</li>
      <li><strong>Pick a frame.</strong> A bar below the code is safest for print, a bar above suits posters read
      from below, a thin outline is quiet, and the split panel gives more room for text.</li>
      <li><strong>Choose the file.</strong> Download the PNG when you will print it yourself at a fixed size. Take
      the SVG when a designer or a print shop will scale it, or when the code has to go on a large banner.</li>
    </ol>
  </section>

  <section class="wrap section" aria-labelledby="tips-title">
    <h2 id="tips-title">Practical tips</h2>
    <h3>Let the code be the largest thing</h3>
    <p>On a table card the pattern should be 30 mm wide or more, and 50 mm and up for anything read from over a
    metre. If the frame is louder than the code, people photograph the frame and never scan.</p>
    <h3>Keep contrast in both parts</h3>
    <p>Dark text on a light bar, dark modules on a light background. A pale teal caption on white looks elegant on
    screen and vanishes in a dim room; give the caption the contrast you would give body text.</p>
    <h3>Test on paper, at the real size</h3>
    <p>A code that fills your monitor can be too small once printed at 40 mm. Print one copy on the real paper,
    put it where it will live, and scan from the distance a customer would.</p>
  </section>

  <section class="wrap section" aria-labelledby="faq-title">
    <h2 id="faq-title">Questions people ask</h2>
    <h3>Does the frame stop the code from scanning?</h3>
    <p>Not when it sits outside the white margin. Problems start when a border, photo or caption covers that
    margin or overlaps the pattern.</p>
    <h3>PNG or SVG, which should I take?</h3>
    <p>PNG prints at a known size and opens anywhere. SVG is vector, so it stays sharp at any size and suits a
    print shop, a banner or a designer.</p>
    <h3>Can I put my logo in the middle?</h3>
    <p>Possible with codes built to tolerate it, but it is the most common way to break a printed code. The frame
    exists so you never have to cover the pattern.</p>
    <h3>Can the text be in Arabic?</h3>
    <p>Yes. Arabic, English and mixed text all render inside the frame, and the layout keeps the code itself
    untouched.</p>
  </section>

  <section class="wrap section" aria-labelledby="more-title">
    <h2 id="more-title">Where to go next</h2>
    <p>For the reasoning behind the margins, read
    <a href="/guides/framed-qr-code">how to frame a QR code without breaking it</a>; if you only need the bare
    pattern, the <a href="/text-qr-code-generator">text and link generator</a> gives you the code on its own.</p>
  </section>
""",
        "faq": [
            ("Does the frame stop the code from scanning?",
             "Not when it sits outside the white margin around the pattern. Problems start when a border, a photo "
             "or a caption covers that margin or overlaps the code."),
            ("PNG or SVG, which should I take?",
             "PNG is ready to print at a known size and opens anywhere. SVG is vector, so it stays sharp at any "
             "size and suits a print shop, a banner or a designer."),
            ("Can I put my logo in the middle?",
             "It is possible with codes built to tolerate it, but covering the pattern is the most common way to "
             "break a printed code. The frame lets you add branding without doing that."),
            ("Can the text be in Arabic?",
             "Yes. Arabic, English and mixed text all render inside the frame while the code itself stays "
             "unchanged."),
        ],
    },

    ("frame", "ar"): {
        "html": """
  <section class="wrap section" aria-labelledby="what-title-ar">
    <h2 id="what-title-ar">لماذا تحتاج رمزًا مؤطرًا</h2>
    <p>الرمز المؤطر هو رمز QR مع إطار وسطر نصي قصير حوله. يؤدي الإطار وظيفتين لا يقدر عليهما النمط وحده: يقول
    للغريب ما الغرض من الرمز، ويجعل الرمز جزءًا من مادتك المطبوعة لا ملصقًا لُصق فوقها.</p>
    <p>من يحتاجه عادةً يطبع شيئًا يجب أن يعمل بلا شرح. مقهى يضع رمزًا على الطاولة، ويحتاج الضيف إلى أن يفهم من
    نظرة واحدة أن المسح يفتح القائمة. بسطة في سوق تطبع رمزًا لصفحة الدفع، ويحتاج الزبون إلى أن يرى أين تذهب
    نقوده. صالون يترك بطاقة على الكاونتر فيها رابط الحجز. ونادٍ يعلّق ملصقًا على لوحة إعلانات برمز لاستمارة
    الانتساب. في كل حالة يحمل الإطار الكلمات التي تجعل الرمز واضحًا بذاته.</p>
    <p>والقاعدة التي تقوم عليها الأداة بسيطة: يُرسم الإطار حول الرمز لا فوقه، ويبقى الهامش الأبيض الذي تعتمد
    عليه الماسحات سليمًا كما هو.</p>
  </section>

  <section class="wrap section" aria-labelledby="how-title-ar">
    <h2 id="how-title-ar">كيف تستخدمه</h2>
    <ol class="guide-steps">
      <li><strong>حدّد ماذا يفتح الرمز.</strong> صفحة قائمة، أو استمارة حجز، أو رابط دفع، أو نص قصير. الصقه في
      الحقل الأول واختصر العنوان قدر ما تستطيع.</li>
      <li><strong>اكتب عبارة الدعوة.</strong> ثلاث أو أربع كلمات أفضل ما يكون: امسح لعرض القائمة، اطلب من هنا،
      انضم إلى شبكتنا. تُقرأ العبارة من مسافة، فالجمل الطويلة تختفي.</li>
      <li><strong>اختر الإطار.</strong> الشريط أسفل الرمز هو الأكثر أمانًا للطباعة، والشريط أعلاه يناسب الملصقات
      التي تُقرأ من الأسفل، والإطار الرفيع هادئ ويناسب المطبوعات الورقية، واللوحة المقسومة تمنحك مساحة أوسع
      للنص.</li>
      <li><strong>راقب المعاينة.</strong> تُحدَّث أثناء الكتابة. تأكد أن النص غير مزدحم بالرمز وأن شيئًا لا
      يتداخل مع النمط.</li>
      <li><strong>اختر صيغة الملف.</strong> نزّل PNG إن كنت ستطبعه بنفسك بمقاس ثابت، وخذ SVG إن كان مصمم أو
      مطبعة سيكبّر العمل، أو إن كان الرمز سيذهب إلى لافتة كبيرة.</li>
    </ol>
  </section>

  <section class="wrap section" aria-labelledby="tips-title-ar">
    <h2 id="tips-title-ar">نصائح عملية</h2>
    <h3>اجعل الرمز أكبر عنصر</h3>
    <p>في بطاقة طاولة يجب أن يكون عرض النمط 30 مم على الأقل، وفي أي مطبوع يُقرأ من أكثر من متر يبدأ من 50 مم
    فما فوق. وإن كان الإطار أبرز من الرمز فسيصوّره الناس ولا يمسحونه.</p>
    <h3>حافظ على التباين في الجزأين</h3>
    <p>نص غامق على شريط فاتح، ووحدات غامقة على خلفية فاتحة. العبارة الفاتحة على الأبيض تبدو أنيقة على الشاشة
    وتختفي في غرفة خافتة الإضاءة؛ عامل العبارة بالتباين نفسه الذي تستخدمه لنص عادي.</p>
    <h3>اختبره على ورق وبالحجم الحقيقي</h3>
    <p>رمز يملأ شاشتك قد يكون صغيرًا جدًا حين يُطبع بعرض 40 مم. اطبع نسخة واحدة على الورق الذي ستستخدمه، وضعها
    في مكانها، وامسحها من المسافة التي سيقف عندها الزبون.</p>
    <h3>تأكد أن منطقة الهدوء باقية</h3>
    <p>المساحة البيضاء حول النمط جزء من الرمز. بعد قص البطاقة أو اقتصاص الصورة، انظر إلى الحواف عن قرب: إن صار
    الإطار يلامس المربعات السوداء فسيبدأ الرمز في الفشل.</p>
  </section>

  <section class="wrap section" aria-labelledby="faq-title-ar">
    <h2 id="faq-title-ar">أسئلة تتكرر</h2>
    <h3>هل يمنع الإطار مسح الرمز؟</h3>
    <p>لا، ما دام خارج الهامش الأبيض. تبدأ المشكلات حين يغطي إطار أو صورة أو عبارة ذلك الهامش أو يتداخل مع
    النمط نفسه.</p>
    <h3>PNG أم SVG، أيهما أختار؟</h3>
    <p>PNG جاهز للطباعة بمقاس معروف ويفتح في أي مكان. أما SVG فمتجهي، يبقى واضحًا بأي حجم، وهو الملف الصحيح
    لمطبعة أو لافتة أو مصمم.</p>
    <h3>هل أضع شعارًا في المنتصف؟</h3>
    <p>ممكن مع رموز مصممة لتحتمل ذلك، لكنه أكثر أسباب تعطّل الرموز المطبوعة. الإطار موجود أصلًا كي لا تحتاج إلى
    تغطية النمط لإضافة علامتك.</p>
    <h3>هل يمكن أن يكون النص بالعربية؟</h3>
    <p>نعم. العربية والإنجليزية والنص المختلط تظهر جميعها داخل الإطار، ويبقى الرمز نفسه دون تغيير.</p>
  </section>

  <section class="wrap section" aria-labelledby="print-title-ar">
    <h2 id="print-title-ar">الفروق التي تظهر على الورق فقط</h2>
    <p>الشاشة تُظهر الإطار أوضح مما يظهر على الورق. الشريط الملوّن يبدو أنيقًا على الشاشة، لكن الطابعة المنزلية
    قد تحوّل اللون الفاتح إلى خط رمادي باهت، والعبارة الصغيرة تفقد حدودها. اطبع نسخة واحدة بالمقاس النهائي قبل
    أن تطلب كمية، وانظر إليها من المسافة التي سيقف عندها الشخص، لا من مسافة القراءة المريحة.</p>
    <p>وانتبه إلى اتجاه النص عند الطباعة. بعض الطابعات والمطابع تعكس ترتيب الصفحة أو تقصّ الهوامش، فتظهر
    العبارة العربية مقربة من حافة الرمز أكثر مما في المعاينة. اترك هامشًا أوسع قليلًا في الملف، واطلب من
    المطبعة عينة ورقية إن كانت الكمية كبيرة.</p>
  </section>

  <section class="wrap section" aria-labelledby="words-title-ar">
    <h2 id="words-title-ar">اختيار العبارة نفسها</h2>
    <p>العبارة التي تعمل هي التي تقول ما سيحدث بعد المسح، لا مجرد دعوة عامة. «امسح لقائمة اليوم» أوضح من
    «امسحني»، و«انضم إلى شبكة الضيوف» أفضل من «واي فاي مجاني» حين تكون كلمة المرور مطلوبة. اجعلها بلغة المكان
    نفسه، واختبرها على شخص لا يعرف ما صنعت: إن سأل عن معناها فالعبارة تحتاج تغييرًا.</p>
    <p>وأبقِ العبارة قصيرة حتى لو كانت اللغة تسمح بالإطالة. النص الطويل يدفعك إلى تصغير الخط، والخط الصغير
    قرب رمز كبير يجعل العين تذهب إلى الرمز مباشرة، وهو ما تريده أصلًا. سطر واحد بخط واضح أفضل من سطرين
    متزاحمين.</p>
  </section>

  <section class="wrap section" aria-labelledby="more-title-ar">
    <h2 id="more-title-ar">إلى أين بعد ذلك</h2>
    <p>لمعرفة سبب هذه الهوامش بالأرقام اقرأ
    <a href="/ar/guides/framed-qr-code">كيف تضيف إطارًا إلى رمز QR دون أن يتعطل</a>؛ وإن كنت تحتاج النمط وحده
    فـ<a href="/ar/text-qr-code">مولد النص والرابط</a> يعطيك الرمز بلا إضافات.</p>
  </section>
""",
        "faq": [
            ("هل يمنع الإطار مسح الرمز؟",
             "لا، ما دام الإطار خارج الهامش الأبيض حول النمط. تبدأ المشكلات حين يغطي إطار أو صورة أو عبارة ذلك "
             "الهامش أو يتداخل مع الرمز."),
            ("PNG أم SVG، أيهما أختار؟",
             "PNG جاهز للطباعة بمقاس معروف ويفتح في أي مكان. أما SVG فمتجهي ويبقى واضحًا بأي حجم، ويناسب "
             "المطبعة أو اللافتة أو المصمم."),
            ("هل أضع شعارًا في المنتصف؟",
             "ممكن مع رموز مصممة لتحتمل ذلك، لكن تغطية النمط أكثر أسباب تعطّل الرموز المطبوعة. الإطار يتيح لك "
             "إضافة علامتك دون ذلك."),
            ("هل يمكن أن يكون النص بالعربية؟",
             "نعم. العربية والإنجليزية والنص المختلط تظهر جميعها داخل الإطار، ويبقى الرمز نفسه دون تغيير."),
        ],
    },

    ("printable", "en"): {
        "html": """
  <section class="wrap section" aria-labelledby="what-title">
    <h2 id="what-title">What a printable QR card is</h2>
    <p>A printable card is a finished A4 page: the code, a title above and one line of text below, with margins
    and ready to save as a PDF. You are producing the piece of paper that sits on the table, so layout, code size
    and wording matter together.</p>
    <p>These are places where guests ask the same question all day: a café whose customers want the Wi-Fi
    password, a guest house tired of writing it on a chalkboard, a restaurant handing out menus through a link, a
    clinic waiting room with a form, a classroom where every table needs the same worksheet. One printed card
    replaces a sentence staff repeat dozens of times.</p>
    <p>Two card types are built in. The Wi-Fi card encodes the network name, the security type and the password,
    so a guest scans once and joins. The table card encodes a link, usually a menu or an order page.</p>
  </section>

  <section class="wrap section" aria-labelledby="how-title">
    <h2 id="how-title">How to use it</h2>
    <ol class="guide-steps">
      <li><strong>Choose the card type.</strong> Pick the Wi-Fi card for a guest network or the table card when
      the code should open a link.</li>
      <li><strong>Fill in the details.</strong> For Wi-Fi, type the network name exactly as it appears on the
      router, pick the security type and add the password; leave it empty only for an open network. For a table
      card, paste the menu or order link.</li>
      <li><strong>Write the title and the line.</strong> The title is what the card is about, the line is the
      instruction: Scan to join the network, or Scan for today's menu. Both fields shorten gracefully, so keep
      them brief.</li>
      <li><strong>Save the PDF and print at Actual size.</strong> Fit to page shrinks the whole sheet by a few
      percent, and that is exactly the margin that makes a code awkward to scan.</li>
    </ol>
  </section>

  <section class="wrap section" aria-labelledby="tips-title">
    <h2 id="tips-title">Practical tips</h2>
    <h3>Print on card, not on copy paper</h3>
    <p>A table card folded from 80 g/m² paper curls and leans away from the phone. About 160 g/m² keeps a tent
    standing; 120 g/m² suits a card that lies flat.</p>
    <h3>Use the space the page gives you</h3>
    <p>The code prints about 100 mm wide, which scans from across a table. Making it smaller to fit more text
    gains nothing: the text is read from 40 cm, the code from a metre.</p>
    <h3>Print the network details as well</h3>
    <p>On a Wi-Fi card, print the network name and password as small text under the code, so a guest whose camera
    refuses to focus can type them.</p>
  </section>

  <section class="wrap section" aria-labelledby="faq-title">
    <h2 id="faq-title">Questions people ask</h2>
    <h3>Does the PDF work on any printer?</h3>
    <p>Yes. The page is A4 with ordinary margins, so any home or office printer that takes A4 will produce it, and
    a print shop can print it at actual size.</p>
    <h3>Can I put my Wi-Fi password on a card safely?</h3>
    <p>Treat it as a note on the wall: anyone who can read it can join. A guest network with its own password is
    the safe way, and you can change it and reprint.</p>
    <h3>Can I make several cards with different links?</h3>
    <p>One at a time: change the link and title, then save a new PDF. For many codes at once, the
    <a href="/bulk-qr-code-generator">bulk generator</a> is faster.</p>
    <h3>What if my network name has Arabic letters?</h3>
    <p>It works. The card encodes whatever you type, and the printed title can be in Arabic while the code stays
    readable by any phone.</p>
  </section>

  <section class="wrap section" aria-labelledby="more-title">
    <h2 id="more-title">Where to go next</h2>
    <p>If you only need the network code on its own, the
    <a href="/wifi-qr-code-generator">Wi-Fi QR generator</a> is the smaller tool; for paper weight, folding and
    the sizes that scan, read <a href="/guides/printable-qr-card">the printable card guide</a>.</p>
  </section>
""",
        "faq": [
            ("Does the PDF work on any printer?",
             "Yes. The page is A4 with ordinary margins, so any home or office printer that accepts A4 will "
             "produce it. A print shop can print it too, at actual size."),
            ("Can I put my Wi-Fi password on a card safely?",
             "Treat the card as a note on the wall: anyone who can read it can join. A guest network with its own "
             "password is the safe way, and you can change it and reprint."),
            ("Can I make several cards with different links?",
             "Yes, one at a time: change the link and title, then save a new PDF. For many codes at once, the bulk "
             "generator is faster."),
            ("What if my network name has Arabic letters?",
             "It works. The card encodes whatever you type, and the printed title can be in Arabic while the code "
             "stays readable on any phone."),
        ],
    },

    ("printable", "ar"): {
        "html": """
  <section class="wrap section" aria-labelledby="what-title-ar">
    <h2 id="what-title-ar">ما هي بطاقة QR القابلة للطباعة</h2>
    <p>البطاقة القابلة للطباعة صفحة A4 مكتملة: الرمز، وعنوان فوقه، وسطر نصي واحد أسفله، بتنسيق وهوامش جاهزة
    للحفظ كملف PDF. أنت لا تزيّن رمزًا، بل تنتج الورقة التي ستقف على الطاولة أو المكتب، ولهذا يهم التنسيق
    ومقاس النمط وصياغة الكلام معًا.</p>
    <p>من يحتاجها يدير مكانًا يتكرر فيه السؤال نفسه طوال اليوم. مقهى صغير يطلب زبائنه كلمة مرور الشبكة؛ وبيت
    ضيافة يفضّل ألا يكتب كلمة المرور على سبورة؛ ومطعم يوزّع قائمته عبر رابط؛ وعيادة تضع في صالة الانتظار
    استمارة تُملأ إلكترونيًا؛ وصف دراسي يريد فيه المعلم أن تصل كل طاولة إلى ورقة العمل نفسها. في كل حالة
    تستبدل بطاقة مطبوعة واحدة جملة يكررها الموظفون عشرات المرات.</p>
    <p>هناك نوعان جاهزان: بطاقة Wi-Fi تُضمّن اسم الشبكة ونوع التأمين وكلمة المرور، فيمسح الضيف مرة واحدة
    وينضم؛ وبطاقة طاولة تُضمّن رابطًا، غالبًا قائمة أو صفحة طلب.</p>
  </section>

  <section class="wrap section" aria-labelledby="how-title-ar">
    <h2 id="how-title-ar">كيف تستخدمها</h2>
    <ol class="guide-steps">
      <li><strong>اختر نوع البطاقة.</strong> اختر بطاقة Wi-Fi لشبكة الضيوف، أو بطاقة الطاولة حين يجب أن يفتح
      الرمز رابطًا.</li>
      <li><strong>املأ البيانات.</strong> في Wi-Fi اكتب اسم الشبكة كما يظهر في الراوتر تمامًا، واختر نوع
      التأمين وأضف كلمة المرور؛ واتركها فارغة للشبكة المفتوحة فقط. وفي بطاقة الطاولة الصق رابط القائمة أو
      الطلب.</li>
      <li><strong>اكتب العنوان والسطر.</strong> العنوان يقول موضوع البطاقة، والسطر يحمل التعليم: امسح للانضمام
      إلى الشبكة، أو امسح لقائمة اليوم. الحقلان يقبلان الاختصار، فأبقِهما موجزين.</li>
      <li><strong>راجع المعاينة.</strong> تعرض الصفحة كاملة لا الرمز وحده. تأكد أن النص داخل الهوامش وأن لا شيء
      فوق النمط.</li>
      <li><strong>احفظ PDF واطبع على «الحجم الفعلي».</strong> خيار «ملاءمة الصفحة» يصغّر الورقة ببضعة بالمئة،
      وهذا بالضبط الهامش الذي يجعل الرمز صعب المسح.</li>
    </ol>
  </section>

  <section class="wrap section" aria-labelledby="tips-title-ar">
    <h2 id="tips-title-ar">نصائح عملية</h2>
    <h3>اطبع على ورق مقوى لا على ورق نسخ</h3>
    <p>بطاقة الطاولة المثنية من ورق 80 جم/م² تتقوّس وتميل بعيدًا عن الهاتف. ورق بوزن 160 جم/م² تقريبًا يبقي
    المثلث واقفًا، ويكفي 120 جم/م² لبطاقة تُوضع مسطحة.</p>
    <h3>استفد من المساحة التي تمنحها الصفحة</h3>
    <p>يُطبع الرمز بعرض 100 مم تقريبًا، وهو ما يُمسح بارتياح من الطرف الآخر للطاولة. لا فائدة من تصغيره ليتسع
    نص أكثر؛ فالنص يُقرأ من 40 سم والرمز من متر.</p>
    <h3>اطبع بيانات الشبكة أيضًا</h3>
    <p>في بطاقة Wi-Fi أضف اسم الشبكة وكلمة المرور كنص صغير أسفل الرمز. الضيف الذي ترفض كاميراه التركيز
    يستطيع كتابتهما بدل سؤال الموظفين.</p>
    <h3>اختبر الورقة لا الشاشة</h3>
    <p>اطبع نسخة على الورق الحقيقي وامسحها في المكان الذي ستوضع فيه، بالإضاءة التي ستكون هناك. الانعكاسات
    والزوايا الخافتة أمران لا تُظهرهما أي معاينة.</p>
  </section>

  <section class="wrap section" aria-labelledby="faq-title-ar">
    <h2 id="faq-title-ar">أسئلة تتكرر</h2>
    <h3>هل يعمل ملف PDF على أي طابعة؟</h3>
    <p>نعم. الصفحة بمقاس A4 وهوامش عادية، فأي طابعة منزلية أو مكتبية تقبل A4 ستنتجها. ويمكن إرسالها إلى مطبعة
    أيضًا بشرط الطباعة بالحجم الفعلي.</p>
    <h3>هل أضع كلمة مرور شبكتي على بطاقة بأمان؟</h3>
    <p>عامل البطاقة كما تعامل ورقة معلّقة على الحائط: من يقرأها يستطيع الانضمام. الشبكة المخصصة للضيوف بكلمة
    مرور مستقلة هي الطريقة الآمنة، ويمكنك تغييرها وإعادة الطباعة عند الحاجة.</p>
    <h3>هل أستطيع إنشاء عدة بطاقات بروابط مختلفة؟</h3>
    <p>نعم، واحدة في كل مرة: غيّر الرابط والعنوان ثم احفظ PDF جديدًا. ولعدد كبير من الرموز دفعة واحدة،
    <a href="/ar/bulk-qr-code">المولد بالجملة</a> أسرع.</p>
    <h3>وماذا لو كان اسم الشبكة بحروف عربية؟</h3>
    <p>يعمل. تُضمّن البطاقة ما تكتبه، ويمكن أن يكون العنوان المطبوع بالعربية بينما يبقى الرمز مقروءًا على أي
    هاتف.</p>
  </section>

  <section class="wrap section" aria-labelledby="data-title-ar">
    <h2 id="data-title-ar">من البيانات إلى البطاقة</h2>
    <p>أكثر أسباب فشل بطاقة Wi-Fi ليس التصميم بل حرف واحد. اسم الشبكة حساس لحالة الأحرف، وكلمة المرور قد
    تحتوي على رموز تبدو متشابهة في الطباعة. عند كتابة البيانات، اقرأها من شاشة الراوتر لا من الذاكرة، ثم امسح
    البطاقة المطبوعة بهاتف لا يعرف الشبكة أصلًا. هذا الاختبار الواحد يكشف كل الأخطاء قبل الطباعة.</p>
    <p>ولبطاقة الطاولة، استخدم رابطًا قصيرًا ومباشرًا لصفحة القائمة لا لصفحة رئيسية فيها قوائم متعددة. الرابط
    القصير ينتج نمطًا أبسط يُقرأ من مسافة أبعد، والوصول المباشر يوفّر على الضيف خطوة قد يتوقف عندها.</p>
  </section>

  <section class="wrap section" aria-labelledby="keep-title-ar">
    <h2 id="keep-title-ar">الاحتفاظ بالبطاقة وتحديثها</h2>
    <p>احفظ ملف PDF واسم الشبكة في مجلد واحد، وأعد الطباعة عند أول تغيير بدل البحث عن نسخة قديمة. وللأماكن
    المزدحمة، اطبع نسختين: واحدة على الطاولة وأخرى احتياطية في الدرج، لأن البطاقة المبللة أو المفقودة تُترك
    عادةً بلا بديل أسبوعًا كاملًا.</p>
    <p>وأعطِ شبكة الضيوف اسمًا واضحًا وكلمة مرور مستقلة، واكتب الاسم صغيرًا أسفل الرمز. الضيف الذي ترفض
    كاميراه التركيز يقرأ الاسم ويكتبه بيده، وبهذا لا تتحول البطاقة إلى سبب لسؤال الموظفين في كل مرة.</p>
  </section>

  <section class="wrap section" aria-labelledby="more-title-ar">
    <h2 id="more-title-ar">إلى أين بعد ذلك</h2>
    <p>إن كنت تحتاج رمز الشبكة وحده فـ<a href="/ar/wifi-qr-code">مولد رمز Wi-Fi</a> أداة أصغر؛ ولمعرفة وزن
    الورق والثني والمقاسات التي تُمسح اقرأ <a href="/ar/guides/printable-qr-card">دليل بطاقات الطباعة</a>.</p>
  </section>
""",
        "faq": [
            ("هل يعمل ملف PDF على أي طابعة؟",
             "نعم. الصفحة بمقاس A4 وهوامش عادية، فأي طابعة منزلية أو مكتبية تقبل A4 ستنتجها، ويمكن للمطبعة "
             "طباعتها بالحجم الفعلي."),
            ("هل أضع كلمة مرور شبكتي على بطاقة بأمان؟",
             "عامل البطاقة كملاحظة معلّقة: من يقرأها يستطيع الانضمام. الشبكة المخصصة للضيوف بكلمة مرور مستقلة "
             "هي الطريقة الآمنة، ويمكنك تغييرها وإعادة الطباعة."),
            ("هل أستطيع إنشاء عدة بطاقات بروابط مختلفة؟",
             "نعم، واحدة في كل مرة: غيّر الرابط والعنوان ثم احفظ PDF جديدًا. ولعدد كبير من الرموز، المولد "
             "بالجملة أسرع."),
            ("وماذا لو كان اسم الشبكة بحروف عربية؟",
             "يعمل. تُضمّن البطاقة ما تكتبه، ويمكن أن يكون العنوان بالعربية بينما يبقى الرمز مقروءًا على أي "
             "هاتف."),
        ],
    },
}


# ----------------------------------------------------------------- guide pages
# These are inserted inside the guide card, after the existing article body.

GUIDE_DEEP = {
    ("printable", "en"): {
        "html": """
    <h2 id="who">Who a printed card is really for</h2>
    <p>A printed card is a small piece of self-service. It works when the person holding it is standing up, in a
    hurry, with one hand free. That is a different situation from a code on a website, where someone is sitting
    down and can zoom in, and it is the reason the paper, the size and the wording have to be decided together
    rather than one after another.</p>
    <p>The places that get the most out of one are small and busy: a café counter, a guest house hallway, a
    clinic reception desk, a market stall, a classroom table. All of them have staff who answer the same question
    several times an hour, and a card that answers it once is worth the five minutes it takes to make.</p>

    <h2 id="steps">Making a card, step by step</h2>
    <ol>
      <li>Decide the one thing the card should do: join the guest network, or open the menu.</li>
      <li>Write the details exactly. Network names are case-sensitive, and a mistyped letter produces a card that
      looks right and fails every time.</li>
      <li>Choose a title of one or two words and a line of instruction underneath. Anything longer competes with
      the code for attention.</li>
      <li>Save the PDF, then print a single copy at actual size before printing the batch.</li>
      <li>Scan the printed copy from the distance a guest would, in the light that will be there.</li>
      <li>Only then print the rest, and fold or trim the way the card will be used.</li>
    </ol>

    <h2 id="print">Getting the print right</h2>
    <h3>Paper weight decides whether the tent stands</h3>
    <p>Folded copy paper collapses slowly over a week and leans the code away from the phone. Card stock around
    160 g/m² holds its shape; a flat card on a table is fine at 120 g/m².</p>
    <h3>Matte beats gloss</h3>
    <p>A glossy sheet mirrors the ceiling lights and puts a bright band across the pattern. Matte paper, or a matte
    laminating pouch, removes the reflection and survives spilled drinks.</p>
    <h3>Ink coverage, not just contrast</h3>
    <p>Inkjet printers on plain paper can wick slightly into the fibres, which softens the edges of the small
    squares. A laser printer, or an inkjet on coated paper, keeps those edges crisp at the same size.</p>
    <h3>Leave the trim alone</h3>
    <p>If you cut the card down, cut outside the white margin. Trimming to the edge of the black squares removes
    the quiet zone and the code stops being reliable, even though nothing about the pattern changed.</p>

    <h2 id="faq">Questions people ask</h2>
    <h3>How big should the code be on an A4 card?</h3>
    <p>Between 80 and 100 mm across for a card read from the other side of a table. Below 50 mm the guest has to
    lean in, and the card stops working as self-service.</p>
    <h3>Can one card hold two codes?</h3>
    <p>It can, but two codes on one card usually means neither is obvious. Two cards, or a tent printed on both
    faces, keeps each code unambiguous.</p>
    <h3>Do I need to reprint when the Wi-Fi password changes?</h3>
    <p>Yes, the code contains the password, so a new password needs a new card. Keep the PDF file: changing one
    field and saving again takes a minute.</p>
    <h3>Will it work if the card gets wet?</h3>
    <p>Paper that has absorbed water swells and distorts the pattern. A matte laminated card keeps both the shape
    and the contrast, which is why cafés laminate table cards.</p>

    <p>Ready to make one? <a href="/printable-qr-card">Open the printable card maker</a>, or read
    <a href="/guides/wifi-qr-code-guests">the guide to Wi-Fi codes for guests</a> if the card is for a network.</p>
""",
        "faq": [
            ("How big should the code be on an A4 card?",
             "Between 80 and 100 mm across for a card read from the other side of a table. Below 50 mm the guest "
             "has to lean in."),
            ("Can one card hold two codes?",
             "It can, but two codes on one card usually means neither is obvious. Two cards, or a tent printed on "
             "both faces, keeps each code unambiguous."),
            ("Do I need to reprint when the Wi-Fi password changes?",
             "Yes, the code contains the password, so a new password needs a new card. Keep the PDF so you can "
             "change one field and save it again."),
            ("Will it work if the card gets wet?",
             "Paper that has absorbed water swells and distorts the pattern. A matte laminated card keeps its "
             "shape and contrast."),
        ],
    },

    ("printable", "ar"): {
        "html": """
    <h2 id="who">لمن تُصنع البطاقة المطبوعة فعلًا</h2>
    <p>البطاقة المطبوعة خدمة ذاتية صغيرة. تنجح حين يكون حاملها واقفًا ومستعجلًا وله يد واحدة فارغة. وهذا وضع
    مختلف عن رمز على موقع، حيث يجلس الشخص ويستطيع التكبير، ولهذا يجب أن يُحسم الورق والمقاس والصياغة معًا لا
    واحدًا بعد الآخر.</p>
    <p>أكثر من يستفيد منها أماكن صغيرة ومزدحمة: كاونتر مقهى، وممر بيت ضيافة، ومكتب استقبال عيادة، وبسطة سوق،
    وطاولة صف دراسي. كلها فيها موظفون يجيبون السؤال نفسه عدة مرات في الساعة، وبطاقة تجيب عنه مرة واحدة تستحق
    الدقائق الخمس التي تتطلبها.</p>

    <h2 id="steps">صناعة البطاقة خطوة بخطوة</h2>
    <ol>
      <li>حدّد الشيء الواحد الذي يجب أن تفعله البطاقة: الانضمام إلى شبكة الضيوف، أو فتح القائمة.</li>
      <li>اكتب البيانات بدقة. أسماء الشبكات حساسة لحالة الأحرف، وحرف واحد خاطئ ينتج بطاقة تبدو صحيحة وتفشل في
      كل مرة.</li>
      <li>اختر عنوانًا من كلمة أو كلمتين وسطر تعليم أسفله. أي شيء أطول ينافس الرمز على الانتباه.</li>
      <li>احفظ PDF ثم اطبع نسخة واحدة بالحجم الفعلي قبل طباعة الكمية.</li>
      <li>امسح النسخة المطبوعة من المسافة التي سيقف عندها الضيف، وبالإضاءة التي ستكون موجودة.</li>
      <li>بعد ذلك فقط اطبع الباقي، واثنِ أو اقصّ بالطريقة التي ستُستخدم بها البطاقة.</li>
    </ol>

    <h2 id="print">إتقان الطباعة</h2>
    <h3>وزن الورق يحدد إن كان المثلث سيقف</h3>
    <p>ورق النسخ المثني يتراخى خلال أسبوع ويميل بالرمز بعيدًا عن الهاتف. الورق المقوى بوزن 160 جم/م² يحافظ على
    شكله، وتكفي البطاقة المسطحة على الطاولة بوزن 120 جم/م².</p>
    <h3>المطفي أفضل من اللامع</h3>
    <p>الورقة اللامعة تعكس إضاءة السقف وتضع شريطًا ساطعًا فوق النمط. الورق المطفي، أو غلاف التغليف المطفي،
    يزيل الانعكاس ويصمد أمام انسكاب المشروبات.</p>
    <h3>تغطية الحبر لا التباين وحده</h3>
    <p>قد يتخلل حبر الطابعات النافثة للداخل في ألياف الورق العادي، فتتلين حواف المربعات الصغيرة. الطابعة
    الليزرية، أو النافثة على ورق مطلي، تحفظ تلك الحواف حادة بالمقاس نفسه.</p>
    <h3>اترك القص بعيدًا</h3>
    <p>إن قصصت البطاقة فاقتصّ خارج الهامش الأبيض. القص عند حدود المربعات السوداء يزيل منطقة الهدوء ويجعل الرمز
    غير موثوق، مع أن النمط نفسه لم يتغير.</p>

    <h2 id="faq">أسئلة تتكرر</h2>
    <h3>كم يجب أن يكون مقاس الرمز في بطاقة A4؟</h3>
    <p>بين 80 و100 مم عرضًا لبطاقة تُقرأ من الطرف الآخر للطاولة. وتحت 50 مم يضطر الضيف إلى الاقتراب فتفقد
    البطاقة صفتها كخدمة ذاتية.</p>
    <h3>هل يمكن أن تحمل البطاقة رمزين؟</h3>
    <p>ممكن، لكن رمزين في بطاقة واحدة يعني عادةً أن أياً منهما ليس واضحًا. بطاقتان، أو مثلث مطبوع على وجهيه،
    يبقي كل رمز لا لبس فيه.</p>
    <h3>هل أعيد الطباعة عند تغيير كلمة مرور الشبكة؟</h3>
    <p>نعم، الرمز يحتوي كلمة المرور، فكل كلمة جديدة تحتاج بطاقة جديدة. احتفظ بملف PDF: تغيير حقل واحد وحفظه
    يستغرق دقيقة.</p>
    <h3>هل تعمل البطاقة إن ابتلت؟</h3>
    <p>الورق الذي امتص الماء ينتفخ ويشوّه النمط. البطاقة المغلفة بغلاف مطفي تحفظ الشكل والتباين معًا، ولهذا
    تغلّف المقاهي بطاقات طاولاتها.</p>

    <h2 id="after">بعد الطباعة: التثبيت والتغيير</h2>
    <p>البطاقة تنجح أو تفشل بحسب مكانها أكثر من بحسب تصميمها. بطاقة موضوعة خلف كوب أو مائلة تحت مصباح لا
    يقرأها أحد، والبطاقة نفسها على حامل صغير عند حافة الطاولة تعمل كل يوم. خصص لها موضعًا ثابتًا وارتفاعًا
    مناسبًا، ولا تضعها حيث تنعكس إضاءة السقف في وجهها.</p>
    <p>وخطّط للتغيير من البداية. كلمة مرور الشبكة تتغير، وقائمة الطعام تتبدل موسميًا، والرابط قد ينتقل إلى
    نطاق آخر. احفظ ملف PDF واسم الشبكة والرابط في مكان تجده بعد شهور؛ إعادة الطباعة عندئذٍ تحتاج دقائق لا نصف
    يوم. وإن كانت البطاقة لشبكة ضيوف، اجعل كلمة المرور خاصة بها وحدها حتى لا تضطر إلى تغييرها على كل الأجهزة
    في المكان.</p>
    <p>وإذا كنت تطبع لعدة طاولات أو غرف، رقّم البطاقات في الخلف بقلم رفيع قبل توزيعها. حين تختلط البطاقات
    المتشابهة يصعب معرفة أيها يخص أي مكان، ورقم واحد على الظهر يجعل الاستبدال اللاحق سهلًا.</p>

    <p>جاهز للبدء؟ <a href="/ar/printable-qr-card">افتح صانع البطاقات للطباعة</a>، أو اقرأ
    <a href="/ar/guides/wifi-qr-code-guests">دليل رموز Wi-Fi للضيوف</a> إن كانت البطاقة لشبكة.</p>
""",
        "faq": [
            ("كم يجب أن يكون مقاس الرمز في بطاقة A4؟",
             "بين 80 و100 مم عرضًا لبطاقة تُقرأ من الطرف الآخر للطاولة. وتحت 50 مم يضطر الضيف إلى الاقتراب."),
            ("هل يمكن أن تحمل البطاقة رمزين؟",
             "ممكن، لكن رمزين في بطاقة واحدة يعني عادةً أن أياً منهما ليس واضحًا. بطاقتان، أو مثلث مطبوع على "
             "وجهيه، يحل ذلك."),
            ("هل أعيد الطباعة عند تغيير كلمة مرور الشبكة؟",
             "نعم، الرمز يحتوي كلمة المرور. احتفظ بملف PDF لتغيير حقل واحد وحفظه من جديد."),
            ("هل تعمل البطاقة إن ابتلت؟",
             "الورق المبلل ينتفخ ويشوّه النمط. البطاقة المغلفة بغلاف مطفي تحفظ الشكل والتباين."),
        ],
    },

    ("bulk", "ar"): {
        "html": """
    <h2 id="who">من تحتاج الدفعة فعلًا</h2>
    <p>الدفعة أداة من يدير عشرين نسخة من الشيء نفسه. متجر له فروع ولكل فرع صفحة عرض؛ مطعم يريد رمزًا على كل
    طاولة يشير إلى القائمة ذاتها؛ منظم فعالية يطبع شارات ولكل شارة رابط تسجيل مختلف؛ معلم يقسّم الصف مجموعات
    ويعطي كل مجموعة ورقة عمل برابطها. في كل حالة لا يختلف الرمز إلا في سطر واحد، والسطور موجودة أصلًا في جدول
    أو في تصدير من نظام الحجوزات.</p>
    <p>الخطأ الشائع أن يبدأ أحدهم بإنشاء الرموز ثم يبحث عن أسمائها. ابدأ بالجدول، وسمِّ الصفوف بأسماء تعرفها،
    ثم أنشئ الدفعة بعده. وإن جاءت القائمة من نظام حجوزات فصدّرها أولًا إلى ملف جدولي وراجعها فيه، لأن التصحيح
    داخل الجدول أسرع بكثير من إعادة إنشاء دفعة كاملة بعد طباعتها.</p>

    <h2 id="steps">كيف تُنجز الدفعة</h2>
    <ol>
      <li>صدّر القيم من مصدرها: عمود في جدول، أو ملف من نظام الحجوزات، أو قائمة مكتوبة.</li>
      <li>احذف الصفوف الفارغة والمكررة، وتأكد أن كل رابط يبدأ بـ https:// وأن النص العادي لا يحتوي أسطرًا
      مكسورة.</li>
      <li>الصق العمود في المولد، وقارن العدّاد بعدد الصفوف قبل التنزيل.</li>
      <li>نزّل الملف واحتفظ بورقة codes.txt معه في المجلد نفسه.</li>
      <li>امسح ثلاثة رموز من الدفعة قبل الطباعة أو التوزيع.</li>
    </ol>

    <h2 id="tips">نصائح تقلّل المتاعب</h2>
    <h3>أسماء ملفات مفهومة</h3>
    <p>مجلد فيه 001.png إلى 060.png لا يفيد أحدًا بعد أسبوع. إن كانت الرموز لتصميم أو طباعة، أعد تسميتها بما
    تشير إليه: table-12.png أو branch-jeddah.png.</p>
    <h3>اختصر الروابط قبل التوليد</h3>
    <p>معاملات التتبع تضيف وحدات إلى النمط. رابط أقصر يعني مربعات أكبر ورمزًا يُمسح من مسافة أبعد، وهذا يهم
    أكثر في الرموز الصغيرة على الورق.</p>
    <h3>لا تخلط دفعتين في مجلد واحد</h3>
    <p>كل ملف مضغوط يبدأ الترقيم من جديد. أنشئ مجلدًا لكل دفعة، أو أعد الترقيم بعد التنزيل، وإلا صار لديك
    ملفان بالاسم نفسه ونصوص مختلفة.</p>
    <h3>اطبع صفحة اختبار أولًا</h3>
    <p>قبل طباعة ستين رمزًا، اطبع ورقة واحدة فيها ثلاثة منها على الورق نفسه وبالمقاس النهائي. إن قُرئت فاطبع
    الباقي، وإن فشلت فقد وفّرت الورق والحبر.</p>

    <h2 id="faq">أسئلة تتكرر</h2>
    <h3>هل يمكن خلط روابط ونصوص في القائمة نفسها؟</h3>
    <p>نعم. كل سطر مستقل: رابط يفتح صفحة، ونص عادي يظهر كما هو. ما يهم أن يكون كل سطر قيمة كاملة بذاتها.</p>
    <h3>كم رمزًا أطبع في ورقة A4؟</h3>
    <p>بمقاس 25 مم وبهامش 12 مم تتسع نحو 63 رمزًا. وبمقاس 30 مم يقل العدد قليلًا لكن المسح يصبح أسهل من
    مسافة أبعد.</p>
    <h3>ماذا لو تجاوزت القائمة 100 سطر؟</h3>
    <p>قسّمها إلى دفعات من 100. نزّل الأولى، ثم أفرغ المربع والصق التالية؛ تُرقَّم الملفات من جديد في كل
    دفعة، فاحفظ كل دفعة في مجلد مستقل.</p>
    <h3>هل تصل روابطي إلى خادم؟</h3>
    <p>لا. تُرسم الرموز ويُجمع الملف داخل المتصفح، ولا يُرفع أي سطر إلى أي جهة.</p>

    <h2 id="handover">تسليم الدفعة إلى من سيطبعها</h2>
    <p>أكثر ما يتعثر فيه الناس ليس توليد الرموز بل التسليم. تُنشأ الدفعة في دقيقة، ثم يُكتشف بعد الطباعة أن
    سطرين في الجدول كانا مقلوبين، أو أن رابط فرع واحد بقي على صفحة قديمة. جهّز طريقة تحقق سريعة قبل أن تبدأ:
    عمود إضافي فيه اسم الفرع أو رقم الطاولة، وورقة codes.txt بجانب الصور، وثلاثة رموز تُمسح فعليًا.</p>
    <p>وإن كانت الدفعة ستذهب إلى مصمم أو موظف، سلّمها مع الورقة النصية لا مع الصور وحدها. من سيضع الرموز يحتاج
    إلى معرفة أي ملف يخص أي صف، وورقة واحدة تربط الاسمين توفّر عليه عشرات الأسئلة. احفظ الجدول نفسه مع المجلد
    أيضًا، لأن أول تحديث سيأتيك منه: إضافة فرع أو تغيير رابط واحد تحتاج معرفة الصفوف التي تغيّرت وحدها، لا
    إعادة بناء القائمة من الذاكرة.</p>
    <p>ولا تُنشئ الدفعة مرتين في اليوم نفسه بلا سبب. كل تعديل يمر بالجدول أولًا ثم يُعاد التوليد، وإلا صار لديك
    مجلدان بأسماء متقاربة ومحتوى مختلف، وهذا الخطأ أسوأ من خطأ واضح لأنه لا يظهر إلا حين يشتكي أحدهم من رابط
    لا يفتح.</p>

    <p>ابدأ من <a href="/ar/bulk-qr-code">المولد بالجملة</a>، ولمعرفة المقاسات والتباين قبل الطباعة اقرأ
    <a href="/ar/guides/printed-qr-code-size-contrast-quiet-zone">دليل مقاس الطباعة والتباين</a>.</p>
""",
        "faq": [
            ("هل يمكن خلط روابط ونصوص في القائمة نفسها؟",
             "نعم. كل سطر مستقل: رابط يفتح صفحة، ونص عادي يظهر كما هو، بشرط أن يكون كل سطر قيمة كاملة بذاتها."),
            ("كم رمزًا أطبع في ورقة A4؟",
             "بمقاس 25 مم وبهامش 12 مم تتسع نحو 63 رمزًا. وبمقاس 30 مم يقل العدد قليلًا لكن المسح يصبح أسهل."),
            ("ماذا لو تجاوزت القائمة 100 سطر؟",
             "قسّمها إلى دفعات من 100، واحفظ كل دفعة في مجلد مستقل لأن الترقيم يبدأ من جديد في كل ملف مضغوط."),
            ("هل تصل روابطي إلى خادم؟",
             "لا. تُرسم الرموز ويُجمع الملف داخل المتصفح، ولا يُرفع أي سطر إلى أي جهة."),
        ],
    },

    ("frame", "ar"): {
        "html": """
    <h2 id="who">أين يفيد الإطار أكثر ما يفيد</h2>
    <p>الإطار ليس زخرفة، بل جملة قصيرة تُقال قبل المسح. يفيد حين يكون الرمز في مكان يمر به الناس ولا يقفون
    عنده: واجهة متجر، أو ملصق على لوحة إعلانات، أو كيس تغليف، أو بطاقة على كاونتر. في هذه الأماكن لا أحد
    بجانبه ليشرح، فالعبارة داخل الإطار هي الشرح.</p>
    <p>ويفيد أيضًا حين تحتاج مادة مطبوعة إلى أن تبدو من عائلتك البصرية: قائمة أسعار، أو منشور فعالية، أو بطاقة
    عمل مصغّرة. الإطار يمنح الرمز حدودًا واضحة بدل أن يبدو مربعًا أبيض مفقودًا في تصميم ملوّن.</p>
    <p>ومن الاستخدامات القريبة: إطار يحمل اسم الفرع أسفل رمز واحد لعدة فروع، أو إطار يقول «اطلب عبر التطبيق»
    على كيس التغليف. في الحالتين الكلمات هي التي توجّه التصرف، والرمز يبقى بسيطًا في وسطه.</p>

    <h2 id="steps">كيف تختار الإطار وتطبعه</h2>
    <ol>
      <li>اكتب أولًا سبب المسح بجملة واحدة، ثم اختصرها إلى ثلاث أو أربع كلمات.</li>
      <li>الصق الرابط، واختصر العنوان قبل التوليد إن كان طويلًا.</li>
      <li>اختر إطارًا يناسب مكان العرض: شريط سفلي للبطاقات المسطحة، وشريط علوي للملصقات على الجدران.</li>
      <li>نزّل SVG إن كان الملف سيُكبَّر أو سيُطبع في مطبعة، وPNG إن كنت ستطبعه بنفسك.</li>
      <li>اطبع نسخة تجريبية بالمقاس النهائي وامسحها من المسافة الحقيقية.</li>
    </ol>

    <h2 id="tips">نصائح قبل الطباعة</h2>
    <h3>لا تُدخل النص داخل النمط</h3>
    <p>أي كلمة تُرسم فوق المربعات السوداء تُلغي جزءًا من البيانات. الإطار الآمن يبقى خارج النمط وخارج الهامش
    الأبيض حوله.</p>
    <h3>حجم العبارة بالنسبة للرمز</h3>
    <p>عبارة بحجم يقارب سُدس عرض الرمز تُقرأ من مسافة قريبة دون أن تسرق الانتباه. العبارة الضخمة تجعل الناس
    يقرأونها ولا يمسحون.</p>
    <h3>لون الشريط وخلفية الرمز</h3>
    <p>الشريط الملوّن جميل، أما خلفية الرمز فاتركها فاتحة وموحّدة. الخلفية المصوّرة أو المتدرجة تجعل الماسح
    يخطئ في تحديد حدود الوحدات.</p>
    <h3>اختبر على الخامة النهائية</h3>
    <p>رمز على شاشة يبدو واضحًا دائمًا. على ورق لامع قد يظهر شريط انعكاس فوقه، وعلى قماش أو أكريليك قد يتغير
    التباين. اطبع عينة على الخامة نفسها.</p>

    <h2 id="faq">أسئلة تتكرر</h2>
    <h3>هل يمكن تغيير الإطار دون إعادة إنشاء الرمز؟</h3>
    <p>يمكنك تغيير النص والإطار وتنزيل نسخة جديدة؛ الرمز يُعاد رسمه بالبيانات نفسها، فلا يتغير ما يفتحه.</p>
    <h3>هل يصلح الإطار للطباعة على قماش؟</h3>
    <p>يلزمك ملف متجهي وحبر ثابت. استخدم SVG واطلب من المطبعة عينة، لأن القماش يمتص الحبر ويوسّع الحواف.</p>
    <h3>هل أضع شعار المتجر داخل الإطار؟</h3>
    <p>نعم، في مساحة الإطار لا فوق النمط. شعار صغير في الشريط أسفل الرمز يمنح العلامة حضورها دون أي خطر على
    المسح.</p>
    <h3>ماذا أكتب إن كان الجمهور لا يعرف الإنجليزية؟</h3>
    <p>اكتب بلغة المكان. «امسح لعرض القائمة» أوضح من Scan me لمن يقف أمام طاولة في مطعم عربي.</p>

    <h2 id="where">أين يعمل الإطار وأين يفشل</h2>
    <p>الإطار مصمم للمواد التي تُقرأ من مسافة قريبة: بطاقة طاولة، ملصق على واجهة، كيس تغليف. أما اللافتات
    الكبيرة على الطرق أو على الزجاج الخلفي للسيارات فتحتاج معالجة مختلفة: المسافة تفرض رمزًا أكبر، والزجاج
    يعكس ضوء النهار ويحوّل الشريط الملوّن إلى كتلة داكنة ليلًا. في هذه الحالات استخدم ملفًا متجهيًا واطبع
    عينة على الخامة نفسها قبل الكمية.</p>
    <p>وهناك حالة ثالثة يُساء فيها استخدام الإطار: حين يوضع على خلفية مزدحمة. الإطار يمنح الرمز مساحته
    الخاصة، لكنه لا يعزله عن صورة أو نقشة تحته. إن كانت المادة المطبوعة ملوّنة، احتفظ بمساحة بيضاء داخل
    الإطار حول النمط، ولا تكتف بحدود رفيعة تفصل الرمز عن الخلفية.</p>
    <p>وإن كان الإطار سيحمل اسم فرع أو شعارًا صغيرًا، فذلك أفضل موضع للعلامة التجارية: مكان لا يلمس النمط
    ولا الهامش حوله. الشعار داخل الفراغ الأبيض يبدو أحيانًا فكرة جيدة على الشاشة، لكنه يقلّص ما يعتمد عليه
    الماسح، والفارق لا يظهر إلا عند أول هاتف قديم يحاول القراءة.</p>

    <p>جرّب الآن من <a href="/ar/framed-qr-code">مولد الرموز المؤطرة</a>، ولمعرفة أرقام المقاس والتباين اقرأ
    <a href="/ar/guides/printed-qr-code-size-contrast-quiet-zone">دليل الطباعة</a>.</p>
""",
        "faq": [
            ("هل يمكن تغيير الإطار دون إعادة إنشاء الرمز؟",
             "نعم. تغيير النص أو الإطار يعيد رسم الرمز بالبيانات نفسها، فلا يتغير ما يفتحه."),
            ("هل يصلح الإطار للطباعة على قماش؟",
             "يلزمك ملف متجهي وحبر ثابت. استخدم SVG واطلب عينة من المطبعة، لأن القماش يمتص الحبر ويوسّع "
             "الحواف."),
            ("هل أضع شعار المتجر داخل الإطار؟",
             "نعم، في مساحة الإطار لا فوق النمط. شعار صغير في الشريط أسفل الرمز آمن."),
            ("ماذا أكتب إن كان الجمهور لا يعرف الإنجليزية؟",
             "اكتب بلغة المكان. «امسح لعرض القائمة» أوضح من Scan me لمن يقف أمام طاولة في مطعم عربي."),
        ],
    },
}
