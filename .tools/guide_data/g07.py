# Guide 7 - an event invitation code that adds the event to the calendar.
GUIDES = [
    {
        "slug": "event-invitation-qr-code",
        "gen": "event",
        "cat_en": "Events",
        "cat_ar": "الفعاليات",
        "card_en": "A code that puts the date, time and place in the guest's calendar.",
        "card_ar": "رمز يضع التاريخ والوقت والمكان في تقويم الضيف.",
        "cta_en": "Open the event generator",
        "cta_ar": "افتح مولّد الفعاليات",
        "read": 8,
        "qr": {
            "text": "BEGIN:VCALENDAR\nVERSION:2.0\nBEGIN:VEVENT\nSUMMARY:Rooftop launch night\nDTSTART:20261212T140000Z\nDTEND:20261212T170000Z\nLOCATION:Blue Fig Rooftop, Dubai\nDESCRIPTION:Doors 18:00. Entry with this invitation.\nEND:VEVENT\nEND:VCALENDAR",
            "text_ar": "BEGIN:VCALENDAR\nVERSION:2.0\nBEGIN:VEVENT\nSUMMARY:ليلة إطلاق على السطح\nDTSTART:20261212T140000Z\nDTEND:20261212T170000Z\nLOCATION:سطح التين الأزرق، دبي\nDESCRIPTION:الاستقبال 18:00. الدخول بهذه الدعوة.\nEND:VEVENT\nEND:VCALENDAR",
            "alt_en": "An event QR code that adds a sample rooftop event to the calendar",
            "alt_ar": "رمز QR لفعالية يضيف فعالية تجريبية إلى التقويم",
            "cap_en": ("<strong>A real calendar code for a made-up event.</strong> Scanning it offers "
                       "to add <em>Rooftop launch night</em> on 12 December 2026, 14:00 UTC &mdash; "
                       "18:00 in Dubai. Notice that the time is stored in UTC, which is what keeps "
                       "it correct for guests in other countries."),
            "cap_ar": ("<strong>رمز تقويم حقيقي لفعالية وهمية.</strong> مسحه يعرض إضافة <em>ليلة "
                       "إطلاق على السطح</em> في 12 ديسمبر 2026 الساعة 14:00 بتوقيت UTC &mdash; أي "
                       "18:00 في دبي. لاحظ أن الوقت مخزّن بتوقيت UTC، وهذا ما يبقيه صحيحًا للضيوف في "
                       "بلدان أخرى."),
        },
        "en": {
            "title": "Event invitation QR code for calendars",
            "desc": ("A code that adds the date, time and venue to the guest's own calendar, with "
                     "the time zone trap that makes invitations show the wrong hour."),
            "lede": ("Guests who save an event to their calendar turn up. Guests who photograph a "
                     "printed date usually do not. A calendar code puts the date, start time, venue "
                     "and a short note into the phone in one tap, in the guest's own time zone. This "
                     "guide builds one and avoids the mistake that shifts it by hours."),
            "body": """
    <h2 id="what-it-holds">What the code contains</h2>
    <p>Inside is a calendar entry &mdash; the same text format that calendar files use, wrapped in <code>BEGIN:VCALENDAR</code> and <code>END:VCALENDAR</code>. The fields that matter:</p>
    <div class="table-scroll">
      <table class="guide-table">
        <thead><tr><th>Field</th><th>Meaning</th></tr></thead>
        <tbody>
          <tr><td><code>SUMMARY</code></td><td>The event name, as it will appear in the calendar.</td></tr>
          <tr><td><code>DTSTART</code></td><td>Date and start time.</td></tr>
          <tr><td><code>DTEND</code></td><td>End time, so the guest's evening is blocked out.</td></tr>
          <tr><td><code>LOCATION</code></td><td>Venue name and address, as text.</td></tr>
          <tr><td><code>DESCRIPTION</code></td><td>One or two lines: dress code, entry rules, a contact number.</td></tr>
        </tbody>
      </table>
    </div>

    <h2 id="timezone">The time zone trap</h2>
    <p>Times written as <code>20261212T140000Z</code> are in UTC. The trailing <code>Z</code> means "this is universal time", and each phone converts it to its own zone: 14:00 UTC shows as 18:00 in Dubai, 15:00 in London in December, and 09:00 in New York. That is exactly what you want for an international guest list.</p>
    <p>If you instead write a local time without a zone, phones disagree about what it means and the invitation can land hours off. The safest habit: decide the start time in your city, convert it to UTC, and enter that. If your event starts at 18:00 in Dubai, enter 14:00 UTC.</p>
    <p>Two more details worth knowing. A daylight-saving change can move a local time, but never a UTC time, which is another reason to use UTC. And an all-day event needs a date without a time, so do not use an all-day code for something with a start hour.</p>

    <h2 id="make-it">Make the code in five steps</h2>
    <ol>
      <li>Open the <a href="/#gen-event">event generator</a>.</li>
      <li>Give the event a name a guest will recognise in a crowded calendar three weeks later: "Layla's gallery opening", not "Opening".</li>
      <li>Set the start and end. A two-hour block is better than an open-ended one, which some calendars turn into all-day.</li>
      <li>Write the venue as name plus area, and put the door code or floor in the description.</li>
      <li>Download the SVG for the invitation and the PNG for the digital version.</li>
    </ol>

    <h2 id="what-happens">What the guest sees</h2>
    <p>On iPhone, the Camera app offers <em>Add to Calendar</em> and fills a form with the title, time and place. On Android, the event is offered to whichever calendar app is installed, and the guest may be asked which account to use. Both platforms let the guest edit before saving, so a wrong venue is not fatal &mdash; but a wrong time usually is, because nobody checks a time they just scanned.</p>

    <h2 id="print">Printing an invitation code</h2>
    <ul>
      <li><strong>At least 3 cm</strong> on a card, larger on a poster. A calendar code carries more text than a link, so the modules are smaller at the same size.</li>
      <li><strong>Print the date and time in words too.</strong> A guest should be able to read the invitation without a phone, and a code alone looks like a ticket, not an invitation.</li>
      <li><strong>Put the code where the guest will act.</strong> The bottom of an invitation gets scanned when the guest is at a desk with their phone, not in the street.</li>
      <li><strong>Matte stock.</strong> Foil and gloss are beautiful and unscannable.</li>
      <li><strong>One code per event.</strong> If you run a series, make separate codes; a code that adds the wrong date is worse than no code.</li>
    </ul>

    <h2 id="test">Test it like a guest</h2>
    <ol>
      <li>Scan the printed proof, not the screen.</li>
      <li>Accept the event into your calendar, then open it and read the start time out loud. Compare it with the invitation text.</li>
      <li>Delete it and scan again; the second scan must add the same event, not a duplicate with a different time.</li>
      <li>If you have a colleague in another country, ask them to scan it and report the time they see.</li>
    </ol>

    <h2 id="mistakes">Mistakes worth avoiding</h2>
    <ul>
      <li><strong>Typing the local time as if it were UTC.</strong> The single most common error: a 16:00 event arrives as 20:00.</li>
      <li><strong>A vague venue.</strong> "The Warehouse" means nothing in a city with four of them. Add the district.</li>
      <li><strong>A description that repeats the invitation.</strong> Use it for what a calendar entry cannot say: parking, dress code, whether plus-ones are welcome.</li>
      <li><strong>No end time.</strong> Guests plan around what the calendar shows; an empty end looks like an oversight.</li>
      <li><strong>Relying on the code alone.</strong> Some corporate phones block calendar links. The printed details are the fallback.</li>
    </ul>
""",
            "faq": [
                ("Does the guest need an app to save the event?",
                 "No. The camera reads the calendar data and the phone's built-in calendar app handles it. That is why a calendar code works even when the event's website is down."),
                ("Can I add a link to the event page?",
                 "Yes, in the description. Keep it short: every extra character makes the code denser, and a long URL is hard to read in a calendar entry anyway."),
                ("Why does my event show a different time for some guests?",
                 "Because the time was stored in a local zone instead of UTC. Rebuild the code with the UTC time and the difference disappears."),
            ],
        },
        "ar": {
            "title": "كيف تنشئ رمز QR لدعوة فعالية بتفاصيل التقويم",
            "desc": "رمز يضيف التاريخ والوقت والمكان إلى تقويم الضيف عند مسحه، مع فخ التوقيت الذي يجعل الدعوات تظهر بساعة خاطئة، وكيف تتجنبه قبل الإرسال.",
            "lede": ("الضيوف الذين يحفظون الفعالية في تقويمهم يحضرون. أما الذين يصوّرون تاريخًا مطبوعًا "
                     "فغالبًا لا. رمز التقويم يضع التاريخ ووقت البدء والمكان وملاحظة قصيرة في الهاتف "
                     "بلمسة واحدة وبتوقيت الضيف. هذا الدليل يبني رمزًا كذلك ويتجنّب الخطأ الذي يزيحه "
                     "ساعات."),
            "body": """
    <h2 id="what-it-holds">ما الذي يحتويه الرمز</h2>
    <p>داخله مدخل تقويم &mdash; الصيغة النصية نفسها التي تستخدمها ملفات التقويم، محاطة بـ<code>BEGIN:VCALENDAR</code> و<code>END:VCALENDAR</code>. وأهم الحقول:</p>
    <div class="table-scroll">
      <table class="guide-table">
        <thead><tr><th>الحقل</th><th>المعنى</th></tr></thead>
        <tbody>
          <tr><td><code>SUMMARY</code></td><td>اسم الفعالية كما سيظهر في التقويم.</td></tr>
          <tr><td><code>DTSTART</code></td><td>التاريخ ووقت البدء.</td></tr>
          <tr><td><code>DTEND</code></td><td>وقت الانتهاء، ليُحجز وقت الضيف في تقويمه.</td></tr>
          <tr><td><code>LOCATION</code></td><td>اسم المكان وعنوانه نصًا.</td></tr>
          <tr><td><code>DESCRIPTION</code></td><td>سطر أو سطران: الزي، وشروط الدخول، ورقم للتواصل.</td></tr>
        </tbody>
      </table>
    </div>

    <h2 id="timezone">فخ التوقيت</h2>
    <p>الأوقات المكتوبة مثل <code>20261212T140000Z</code> بتوقيت UTC. والحرف <code>Z</code> في النهاية يعني «هذا توقيت عالمي»، ويحوّله كل هاتف إلى منطقته: 14:00 UTC تصبح 18:00 في دبي، و15:00 في لندن في ديسمبر، و09:00 في نيويورك. وهذا بالضبط ما تريده لقائمة ضيوف دولية.</p>
    <p>أما إن كتبت وقتًا محليًا دون منطقة زمنية فستختلف الهواتف في تفسيره وقد تهبط الدعوة بفارق ساعات. والعادة الأسلم: حدّد وقت البدء في مدينتك، وحوّله إلى UTC، وأدخل ذلك. فإن بدأت فعاليتك 18:00 في دبي فأدخل 14:00 UTC.</p>
    <p>وتفصيلان آخران يستحقان المعرفة. تغيير التوقيت الصيفي قد يزيح وقتًا محليًا ولا يزيح وقت UTC أبدًا، وهذا سبب آخر لاستخدام UTC. والفعالية ليوم كامل تحتاج تاريخًا بلا وقت، فلا تستخدم رمز اليوم الكامل لشيء له ساعة بدء.</p>

    <h2 id="make-it">أنشئ الرمز في خمس خطوات</h2>
    <ol>
      <li>افتح <a href="/?lang=ar#gen-event">مولّد الفعاليات</a>.</li>
      <li>أعطِ الفعالية اسمًا يتعرّف عليه الضيف في تقويم مزدحم بعد ثلاثة أسابيع: «افتتاح معرض ليلى» لا «افتتاح».</li>
      <li>اضبط البداية والنهاية. فحجز ساعتين أفضل من وقت مفتوح تحوّله بعض التقاويم إلى يوم كامل.</li>
      <li>اكتب المكان باسمه ومنطقته، وضع رمز الباب أو الطابق في الوصف.</li>
      <li>نزّل SVG للدعوة وPNG للنسخة الرقمية.</li>
    </ol>

    <h2 id="what-happens">ما يراه الضيف</h2>
    <p>على آيفون يعرض تطبيق الكاميرا <em>إضافة إلى التقويم</em> ويملأ نموذجًا بالعنوان والوقت والمكان. وعلى أندرويد تُعرض الفعالية على تطبيق التقويم المثبّت، وقد يُسأل الضيف عن الحساب الذي يريد الحفظ فيه. ويستطيع الضيف على النظامين التعديل قبل الحفظ، فالمكان الخاطئ ليس كارثة &mdash; أما الوقت الخاطئ فغالبًا كذلك، لأن لا أحد يتحقق من وقت مسحه للتو.</p>

    <h2 id="print">طباعة رمز الدعوة</h2>
    <ul>
      <li><strong>3 سم على الأقل</strong> على بطاقة، وأكبر على ملصق. فر موز التقويم يحمل نصًا أكثر من رابط، فتصغر المربعات عند الحجم نفسه.</li>
      <li><strong>اطبع التاريخ والوقت بالكلمات أيضًا.</strong> فيجب أن يقرأ الضيف الدعوة دون هاتف، والرمز وحده يبدو تذكرة لا دعوة.</li>
      <li><strong>ضع الرمز حيث سيتصرف الضيف.</strong> أسفل الدعوة يُمسح حين يجلس الضيف إلى مكتبه بهاتفه، لا في الشارع.</li>
      <li><strong>ورق مطفي.</strong> الفويل واللمعان جميلان وغير قابلين للمسح.</li>
      <li><strong>رمز لكل فعالية.</strong> فإن نظّمت سلسلة فاصنع رموزًا منفصلة؛ والرمز الذي يضيف تاريخًا خاطئًا أسوأ من لا رمز.</li>
    </ul>

    <h2 id="test">اختبره كضيف</h2>
    <ol>
      <li>امسح النسخة المطبوعة، لا الشاشة.</li>
      <li>اقبل الفعالية في تقويمك، ثم افتحها واقرأ وقت البدء بصوت مسموع. وقارنه بنص الدعوة.</li>
      <li>احذفها وامسح مرة أخرى؛ يجب أن يضيف المسح الثاني الفعالية نفسها لا نسخة أخرى بوقت مختلف.</li>
      <li>وإن كان لديك زميل في بلد آخر، فاطلب منه مسحها وإخبارك بالوقت الذي يراه.</li>
    </ol>

    <h2 id="mistakes">أخطاء تجنّبها</h2>
    <ul>
      <li><strong>كتابة الوقت المحلي كأنه UTC.</strong> الخطأ الأكثر شيوعًا: فعالية 16:00 تصل 20:00.</li>
      <li><strong>مكان مبهم.</strong> «المستودع» لا يعني شيئًا في مدينة فيها أربعة. أضف الحي.</li>
      <li><strong>وصف يكرر الدعوة.</strong> استخدمه لما لا يقوله مدخل التقويم: المواقف، والزي، وهل يُسمح بمرافق.</li>
      <li><strong>لا وقت انتهاء.</strong> فالضيوف يخططون حسب ما يعرضه التقويم، والفراغ يبدو سهوًا.</li>
      <li><strong>الاعتماد على الرمز وحده.</strong> بعض هواتف الشركات تحجب روابط التقويم. والتفاصيل المطبوعة هي البديل.</li>
    </ul>
    <h2 id="two-codes-ar">رمز التقويم ورمز الموقع</h2>
    <p>إذا كانت القاعة جديدة أو في حي صناعي فاطبع رمزين: رمز التقويم أعلى الدعوة، ورمز الموقع على الخريطة بجواره. فالضيوف يحفظون الموعد من الأول ويجدون المكان بالثاني، دون البحث عن عنوان في محادثة قديمة.</p>
    <p>أما في لقاء عمل داخل مبنى معروف فيكفي رمز واحد؛ فأكثر من رمز على بطاقة صغيرة يربك الضيف ويزاحم التصميم.</p>

    <h2 id="arabic-date-ar">التاريخ كما سيظهر للضيف</h2>
    <p>تعرض بعض التقاويم التاريخ بأرقام عربية وأسماء أشهر عربية، وأخرى باللاتينية، وهذا يعتمد على لغة الهاتف لا على الرمز. ولهذا اطبع التاريخ بالكلمات على الدعوة &mdash; «السبت 12 ديسمبر 2026، الساعة 18:00» &mdash; ليكون واضحًا لكل ضيف مهما كانت لغة هاتفه. وإن كان جمهورك مختلطًا، فأضف الساعة بصيغة 24 ساعة إلى جانبها، لأن «الساعة 6» تعني عند بعضهم مساءً وعند آخرين صباحًا.</p>
""",
            "faq": [
                ("هل يحتاج الضيف تطبيقًا لحفظ الفعالية؟",
                 "لا. تقرأ الكاميرا بيانات التقويم ويتولاها تطبيق التقويم المدمج في الهاتف. ولهذا يعمل رمز التقويم حتى لو كان موقع الفعالية متوقفًا."),
                ("هل أستطيع إضافة رابط لصفحة الفعالية؟",
                 "نعم، في الوصف. اجعله قصيرًا: فكل حرف إضافي يجعل الرمز أكثف، والرابط الطويل صعب القراءة في مدخل تقويم على أي حال."),
                ("لماذا تظهر فعاليتي بوقت مختلف عند بعض الضيوف؟",
                 "لأن الوقت خُزّن بمنطقة زمنية محلية بدل UTC. أعد بناء الرمز بوقت UTC ويختفي الاختلاف."),
            ],
        },
    },
]
