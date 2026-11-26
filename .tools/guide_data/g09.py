# Guide 9 - a payment QR code.
GUIDES = [
    {
        "slug": "payment-qr-code",
        "gen": "paypal",
        "cat_en": "Payments",
        "cat_ar": "المدفوعات",
        "card_en": "Take payment from a scan, without ever handling card numbers.",
        "card_ar": "استلم الدفع بمسحة واحدة دون التعامل مع أرقام البطاقات.",
        "cta_en": "Open the payment generators",
        "cta_ar": "افتح مولّدات الدفع",
        "read": 8,
        "qr": {
            "text": "https://www.paypal.com/paypalme/example/25",
            "text_ar": "https://www.paypal.com/paypalme/example/25",
            "alt_en": "A payment QR code that opens a PayPal payment page for 25",
            "alt_ar": "رمز QR للدفع يفتح صفحة دفع PayPal بمبلغ 25",
            "cap_en": ("<strong>A payment link, not a card form.</strong> This one opens a PayPal "
                       "payment page for a sample account with the amount already set at 25. "
                       "Replace <code>example</code> with your own PayPal name; the structure is "
                       "identical."),
            "cap_ar": ("<strong>رابط دفع لا نموذج بطاقة.</strong> يفتح هذا الرمز صفحة دفع PayPal "
                       "لحساب تجريبي مع مبلغ محدد مسبقًا هو 25. استبدل <code>example</code> باسم "
                       "حسابك في PayPal؛ والبنية نفسها."),
        },
        "en": {
            "title": "Payment QR code: free ways to get paid with one scan",
            "desc": ("Take payment with a scan while keeping card details out of it. What to encode, "
                     "which formats exist, and how to stop a sticker scam."),
            "lede": ("A payment code should do one thing: send the payer to a payment page you "
                     "control, over https, with the right account and the right amount. It should "
                     "never collect a card number inside the code, and it should never be the only "
                     "thing standing between a customer and a stranger's bank account. Here is how to "
                     "set one up safely."),
            "body": """
    <h2 id="what-it-can-be">What a payment code can be</h2>
    <ul>
      <li><strong>A link to your payment page.</strong> A PayPal.me address, a request-money link, or a checkout link from a payment provider. The payer sees a normal, branded page with the amount filled in.</li>
      <li><strong>A bank transfer reference.</strong> In parts of Europe, a standard format (often called EPC or Girocode) lets a banking app prefill the account, the amount and a reference. The payer still confirms inside their own bank app.</li>
      <li><strong>A wallet link</strong> such as UPI in India, where the code opens the payer's app with the recipient and amount set.</li>
      <li><strong>Not a card form.</strong> A code that opens a page asking for a card number is either unnecessary &mdash; your provider already does that safely &mdash; or a scam.</li>
    </ul>
    <p>In every case the code holds a link. It never holds an account balance, a card number or a PIN, and any code that appears to ask for those should be treated as hostile.</p>

    <h2 id="stickers">The sticker problem, and how to defend against it</h2>
    <p>QR stickers are easy to print and easy to cover. Criminals have been caught sticking their own code over the real one at parking meters, in shops and on restaurant tables, so the payment goes to them. If you take payment by scan, treat the sticker like cash on the counter.</p>
    <ul>
      <li><strong>Put the code where a member of staff can see it.</strong> A code on a table at the back of a cafe is an open invitation.</li>
      <li><strong>Print it inside a design, not as a loose sticker.</strong> A code printed onto a laminated stand or a window graphic is much harder to cover convincingly.</li>
      <li><strong>Check it daily.</strong> Ten seconds at opening: is the code the one you printed, and is the price list still next to it?</li>
      <li><strong>Teach the payer to read the destination.</strong> "It should show our business name before you confirm" is one sentence that defeats the whole attack.</li>
      <li><strong>Keep a second payment route.</strong> A card terminal or a bank transfer for anyone who hesitates.</li>
    </ul>

    <h2 id="make-it">Make the code</h2>
    <ol>
      <li>Get the payment link from your provider: log in, choose "request money" or "payment link", set the amount and currency. Copy the link it gives you.</li>
      <li>Open the link on your own phone, logged out, and confirm the recipient name and amount shown on the page.</li>
      <li>Paste it into the <a href="/#gen-paypal">payment generator</a> and download the SVG.</li>
      <li>Print one copy and scan it. The payment page must show your business name, not a personal account you forgot about.</li>
      <li>Send yourself one small real payment from another device. Confirm the money arrives, the fee is what you expected, and the receipt carries your business name.</li>
    </ol>

    <h2 id="amount">Fixed amounts or an open amount</h2>
    <p>A fixed amount removes a typing mistake: a coffee-and-cake code charges 25. But it breaks when prices change, because the amount is inside the code. An open code lets the payer type the amount, which suits tips and variable bills.</p>
    <p>A good compromise: an open code on the counter for general payment, and a fixed amount only for a single product you will not reprice soon. Print the amount in words next to the code either way, so the payer can see what they are about to pay.</p>

    <h2 id="print">Where to put it</h2>
    <ul>
      <li><strong>At the counter, facing the customer</strong> &mdash; not on a wall behind the till where nobody points a phone.</li>
      <li><strong>On an invoice or a quote</strong>, with the reference written out so the payment can be matched.</li>
      <li><strong>On a tip card</strong>, where an open amount makes more sense than a fixed one.</li>
      <li><strong>At a market stall</strong>, printed on a rigid board that cannot be quietly swapped.</li>
      <li><strong>Never on a moving vehicle or a dark doorway</strong> where nobody can watch it.</li>
    </ul>
    <p>Use at least 3 cm, matte, and include the provider name in text: "Pay by PayPal" or "Bank transfer". The name reassures the payer and makes a swapped sticker obvious.</p>

    <h2 id="avoid">What not to accept</h2>
    <ul>
      <li><strong>A page that asks for a card number, expiry and CVV after a scan.</strong> Close it. Your provider's own checkout is the only place card details belong.</li>
      <li><strong>A code that asks for your banking PIN or a one-time code by message.</strong> No legitimate payment works that way.</li>
      <li><strong>A "refund" code sent by a stranger.</strong> Refunds never require the receiver to scan and pay.</li>
    </ul>

    <h2 id="mistakes">Mistakes worth avoiding</h2>
    <ul>
      <li><strong>A personal account on a business counter.</strong> It confuses customers, complicates refunds and mixes your tax records.</li>
      <li><strong>The wrong currency.</strong> A link built in dollars charges dollars; the payer's bank adds a conversion fee and blames you.</li>
      <li><strong>Testing only with the owner's phone.</strong> Test with a phone that has never paid you before.</li>
      <li><strong>A code with no receipt.</strong> If your provider does not email a receipt, offer one, or the customer has no proof of payment.</li>
      <li><strong>Assuming a scan means paid.</strong> The money is only there when the provider confirms it. Check before handing over goods.</li>
    </ul>
""",
            "faq": [
                ("How do I make a payment QR code for free?",
                 "Paste a payment link you already own - PayPal, a bank payment page or a Bitcoin address - into the free generator. It runs in your browser, adds no watermark and keeps no record of the link."),
                ("Is a payment QR code safe?",
                 "The code itself is just a link. The risk is the destination: a swapped sticker, or a page that asks for card details it should not need. Check the recipient name before confirming, and keep the code where staff can see it."),
                ("Can I put card details inside the code?",
                 "No, and you should never accept a code that contains them. Card details belong on your provider's encrypted checkout page, not in a pattern anyone can read."),
                ("Do payment codes work internationally?",
                 "They open the page, but paying across borders depends on the provider, the currency and local rules. State the currency and any fees in text beside the code."),
            ],
        },
        "ar": {
            "title": "كيف تنشئ رمز QR للدفع دون كشف بيانات البطاقة",
            "desc": "استلم الدفع بمسحة مع إبعاد بيانات البطاقة عن الرمز: ما الذي ترمّزه فعلًا، وأي الصيغ توجد، وكيف تمنع احتيال الملصق على الطاولة أو الواجهة.",
            "lede": ("رمز الدفع يجب أن يفعل شيئًا واحدًا: يوجّه الدافع إلى صفحة دفع تملكها، عبر "
                     "https، بالحساب الصحيح والمبلغ الصحيح. ولا يجب أن يجمع رقم بطاقة داخل الرمز، ولا "
                     "أن يكون الشيء الوحيد بين العميل وحساب بنكي لغريب. إليك طريقة إعداده بأمان."),
            "body": """
    <h2 id="what-it-can-be">ماذا يمكن أن يكون رمز الدفع</h2>
    <ul>
      <li><strong>رابطًا إلى صفحة دفعك.</strong> عنوان PayPal.me أو رابط طلب مبلغ أو رابط دفع من مزوّد خدمة. ويرى الدافع صفحة عادية بهوية معروفة وبالمبلغ مملوءًا.</li>
      <li><strong>مرجع تحويل بنكي.</strong> في أنحاء من أوروبا، تتيح صيغة معيارية (تُسمى غالبًا EPC أو Girocode) لتطبيق البنك تعبئة الحساب والمبلغ والمرجع. ويؤكد الدافع داخل تطبيق بنكه.</li>
      <li><strong>رابط محفظة</strong> مثل UPI في الهند، حيث يفتح الرمز تطبيق الدافع بالمستلم والمبلغ محددين.</li>
      <li><strong>لا نموذج بطاقة.</strong> فالرمز الذي يفتح صفحة تطلب رقم بطاقة إما غير ضروري &mdash; فمزوّدك يفعل ذلك بأمان &mdash; أو احتيال.</li>
    </ul>
    <p>وفي كل الحالات يحمل الرمز رابطًا. ولا يحمل رصيدًا ولا رقم بطاقة ولا رقمًا سريًا، وأي رمز يبدو كأنه يطلب ذلك يجب التعامل معه كتهديد.</p>

    <h2 id="stickers">مشكلة الملصق، وكيف تحمي نفسك</h2>
    <p>ملصقات QR سهلة الطباعة وسهلة التغطية. وقد ضُبط مجرمون يلصقون رمزهم فوق الرمز الحقيقي في عدادات المواقف والمتاجر وطاولات المطاعم، فيذهب الدفع إليهم. فإن كنت تستلم الدفع بالمسح فتعامل مع الملصق كنقد على المنضدة.</p>
    <ul>
      <li><strong>ضع الرمز حيث يراه أحد الموظفين.</strong> فر مز على طاولة في آخر المقهى دعوة مفتوحة.</li>
      <li><strong>اطبعه داخل التصميم لا كملصق سائب.</strong> والرمز المطبوع على حامل مغلّف أو على واجهة زجاج يصعب تغطيته بمصداقية.</li>
      <li><strong>افحصه يوميًا.</strong> عشر ثوانٍ عند الافتتاح: هل الرمز هو الذي طبعته، وهل قائمة الأسعار ما زالت بجانبه؟</li>
      <li><strong>علّم الدافع قراءة الوجهة.</strong> «يجب أن يظهر اسم نشاطنا قبل التأكيد» جملة واحدة تُفشل الهجوم كله.</li>
      <li><strong>أبقِ طريق دفع ثانيًا.</strong> جهاز بطاقة أو تحويل بنكي لمن يتردد.</li>
    </ul>

    <h2 id="make-it">أنشئ الرمز</h2>
    <ol>
      <li>خذ رابط الدفع من مزوّدك: سجّل الدخول، واختر «طلب مبلغ» أو «رابط دفع»، وحدّد المبلغ والعملة. وانسخ الرابط الذي يعطيه.</li>
      <li>افتح الرابط على هاتفك دون تسجيل دخول، وتأكد من اسم المستلم والمبلغ الظاهرين في الصفحة.</li>
      <li>الصقه في <a href="/?lang=ar#gen-paypal">مولّد الدفع</a> ونزّل SVG.</li>
      <li>اطبع نسخة وامسحها. يجب أن تعرض صفحة الدفع اسم نشاطك لا حسابًا شخصيًا نسيته.</li>
      <li>أرسل لنفسك دفعة حقيقية صغيرة من جهاز آخر. وتأكد من وصول المال، ومن أن العمولة كما توقعت، ومن أن الإيصال يحمل اسم نشاطك.</li>
    </ol>

    <h2 id="amount">مبلغ ثابت أم مفتوح</h2>
    <p>المبلغ الثابت أسرع ويمنع خطأ الكتابة: رمز لقهوة وكعكة بـ25 يحصّل 25. لكنه ينكسر لحظة تغيّر السعر، لأن المبلغ داخل الرمز المطبوع. أما الرمز المفتوح فيتيح للدافع كتابة المبلغ، ويناسب البقشيش والتبرعات والفواتير المتغيرة.</p>
    <p>والحل الوسط الجيد: رمز مفتوح على المنضدة للدفع العام، ومبلغ ثابت لمنتج واحد لن تغيّر سعره قريبًا. واكتب المبلغ بالكلمات بجوار الرمز في الحالتين، ليرى الدافع ما سيدفعه.</p>

    <h2 id="print">أين تضعه</h2>
    <ul>
      <li><strong>على المنضدة، في مواجهة العميل</strong> &mdash; لا على حائط خلف الصندوق حيث لا يوجّه أحد هاتفه.</li>
      <li><strong>على فاتورة أو عرض سعر</strong>، مع كتابة المرجع ليُطابق الدفع.</li>
      <li><strong>على بطاقة بقشيش</strong>، حيث يناسب المبلغ المفتوح أكثر من الثابت.</li>
      <li><strong>على كشك سوق</strong>، مطبوعًا على لوح صلب لا يمكن استبداله بهدوء.</li>
      <li><strong>لا على سيارة متحركة أو مدخل مظلم</strong> حيث لا يستطيع أحد مراقبته.</li>
    </ul>
    <p>استخدم 3 سم على الأقل، وورقًا مطفيًا، واكتب اسم مزوّد الدفع نصًا: «الدفع بـPayPal» أو «تحويل بنكي». فالاسم يطمئن الدافع ويجعل الملصق المستبدل واضحًا.</p>

    <h2 id="avoid">ما لا تقبله</h2>
    <ul>
      <li><strong>صفحة تطلب رقم بطاقة وتاريخ انتهاء ورمزًا سريًا بعد المسح.</strong> أغلقها. فصفحة الدفع لدى مزوّدك هي المكان الوحيد لبيانات البطاقة.</li>
      <li><strong>رمزًا يطلب رقمك السري البنكي أو رمزًا لمرة واحدة برسالة.</strong> لا عملية دفع شرعية تعمل بهذه الطريقة.</li>
      <li><strong>رمز «استرداد» يرسله غريب.</strong> فالاسترداد لا يتطلب من المستلم أن يمسح ويدفع أبدًا.</li>
      <li><strong>رمزًا بمبلغ مكتوب بخط اليد على قصاصة.</strong> المبلغ هو ما يقوله الرمز المطبوع.</li>
    </ul>

    <h2 id="mistakes">أخطاء تجنّبها</h2>
    <ul>
      <li><strong>حساب شخصي على منضدة تجارية.</strong> يربك العملاء ويعقّد الاسترداد ويخلط سجلاتك الضريبية.</li>
      <li><strong>العملة الخاطئة.</strong> الرابط المبني بالدولار يحصّل بالدولار؛ ويضيف بنك الدافع عمولة تحويل ويحمّلك السبب.</li>
      <li><strong>الاختبار بهاتف المالك فقط.</strong> اختبر بهاتف لم يدفع لك من قبل.</li>
      <li><strong>رمز بلا إيصال.</strong> فإن لم يرسل مزوّدك إيصالًا بالبريد فاعرض واحدًا، وإلا بقي العميل بلا إثبات دفع.</li>
      <li><strong>افتراض أن المسح يعني الدفع.</strong> المال يوجد حين يؤكده مزوّدك فقط. تحقق قبل تسليم البضاعة.</li>
    </ul>
""",
            "faq": [
                ("هل رمز الدفع آمن؟",
                 "الرمز مجرد رابط. والخطر في الوجهة: ملصق مستبدل، أو صفحة تطلب بيانات بطاقة لا تحتاجها. تحقق من اسم المستلم قبل التأكيد، وأبقِ الرمز حيث يراه الموظفون."),
                ("هل أستطيع وضع بيانات البطاقة داخل الرمز؟",
                 "لا، ولا يجب أن تقبل رمزًا يحتويها. فبيانات البطاقة مكانها صفحة الدفع المشفّرة لدى مزوّدك، لا في نمط يستطيع أي أحد قراءته."),
                ("هل تعمل رموز الدفع دوليًا؟",
                 "تفتح الصفحة، لكن الدفع عبر الحدود يعتمد على المزوّد والعملة والأنظمة المحلية. اكتب العملة وأي عمولات نصًا بجوار الرمز."),
            ],
        },
    },
]
