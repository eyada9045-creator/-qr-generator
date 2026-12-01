#!/usr/bin/env python3
"""Long-form English sections for the bulk and framed QR code guides.

The two English guides are written by tools/build_new_tools.py, which keeps
their bodies in the BULK_GUIDE_EN and FRAME_GUIDE_EN strings. This step adds a
second, page-specific part below that text so each article reaches article
length without touching the templates, the head or any shared markup:

  * guides/bulk-qr-codes.html  -> who-it-helps-bulk ... faq-bulk
  * guides/framed-qr-code.html -> who-it-helps-frame ... faq-frame

Both pages already ship JSON-LD (WebApplication + BreadcrumbList). A matching
FAQPage block is added for the new question sections, exactly as the site's
Arabic pages do through deep_content.faq_ld(); the existing graph is left as
it is.

It runs on the built pages in easyqr-dist/, after build_site.py, and is
idempotent: a page that already carries the section is left untouched. Only
these two files are opened, so the design, the SEO tags and the cookie banner
are untouched.

Run: python3 tools/en_extra.py   (or via the npm build script)
"""

import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "easyqr-dist"

BULK_BODY = """
    <h2 id="who-it-helps-bulk">Who a batch of codes is for</h2>
    <p>Most people who need a batch already have the list before they think about QR codes. A small shop
    keeping a code on each shelf label, a restaurant numbering its tables, an events team printing check-in
    sheets by ticket type, a teacher handing out one worksheet link per class: in each case the names,
    numbers or links sit in a spreadsheet, and the only real job is turning that column into images without
    losing the order.</p>
    <p>Reach for the batch when the list is longer than about ten rows and all the codes will be printed the
    same way. Below that, the single generator is quicker, because you see every code as you make it. Above a
    hundred rows, split the list by group &mdash; one run for room numbers, one for the shop floor &mdash; and
    keep each ZIP with the part of the list it came from. The batch is also the right choice when a colleague
    will print the codes later: a numbered ZIP plus its text sheet is easier to hand over than a folder of
    screenshots.</p>

    <h2 id="walkthrough-bulk">From spreadsheet column to printed sheet</h2>
    <ol>
      <li><strong>One value per row, nothing else.</strong> No header, no blank rows, no second column of
      notes. Whatever is on a line becomes the code, including a stray space at the end.</li>
      <li><strong>Tidy the column before generating.</strong> Trim spaces, delete duplicates, and shorten
      long addresses first. A tracking link can triple the pattern and turn a readable label into a blur.</li>
      <li><strong>Sort the rows the way you will hand the codes out.</strong> The order of the lines is the
      order of the files, so sort by room number or shelf before you paste, not after.</li>
      <li><strong>Paste the column and generate.</strong> The <a href="/bulk-qr-code-generator">bulk
      generator</a> takes up to a hundred lines in one run and returns every code in one ZIP.</li>
      <li><strong>Rename the files while the sheet is open.</strong> Open <code>codes.txt</code> beside the
      folder and rename <code>001.png</code> to <code>room-3.png</code> or <code>shelf-a2.png</code>. Ten
      minutes here saves an hour of guessing later.</li>
      <li><strong>Print one test sheet, then the run.</strong> Scan the first, a middle and the last code
      from the paper itself, at arm's length, in the light where they will live.</li>
      <li><strong>Keep the three pieces together.</strong> The list, the ZIP and the print file belong in one
      folder with a date in its name, so the next revision starts from the real list rather than from
      memory.</li>
    </ol>

    <h2 id="print-tips-bulk">Four things that decide whether the sheet scans</h2>
    <p><strong>Size.</strong> Twenty-five millimetres on a side is comfortable on a label; twenty is the
    practical floor for a modern phone. If the label is smaller than that, print fewer codes per sheet
    instead of shrinking the pattern.</p>
    <p><strong>Contrast.</strong> Black on white, or a very dark colour on white. Tinted label stock and
    pastel brand colours look tidy on screen and reduce the edge contrast the camera depends on.</p>
    <p><strong>Print quality.</strong> Matte labels, a laser printer or a well-maintained inkjet, and the
    &quot;actual size&quot; setting. Ink that spreads by a fraction of a millimetre closes the gaps inside a
    small pattern.</p>
    <p><strong>Testing before printing.</strong> One sheet costs a few labels and does the work of a
    proofreader: it catches a wrong link, a code printed at the edge, and a printer that quietly shrank the
    file. The <a href="/guides/printed-qr-code-size-contrast-quiet-zone">print-size guide</a> explains the
    margins behind these numbers.</p>

    <h2 id="avoid-bulk">Common mistakes to avoid</h2>
    <p>Naming every file after its row number and nothing else, then sending the folder without the text
    sheet. Sorted codes paired with unsorted labels, so table nine gets the code for table four. Printing
    from a browser tab with &quot;fit to page&quot; ticked, which scales the whole sheet down by a few per
    cent. Laminating the label with a glossy film that throws the ceiling lights back into the camera. And
    regenerating the whole batch because one row changed, when a single code on the same paper would have
    done the job.</p>

    <h2 id="faq-bulk">Questions worth answering before you print</h2>
    <h3>How many codes can I make in one run?</h3>
    <p>A hundred lines. A longer list is easier to manage in groups of a hundred anyway, because a single
    huge ZIP is hard to check and harder to send.</p>
    <h3>Do the codes change if I generate the batch again?</h3>
    <p>The same text with the same settings produces the same pattern, so a reprint matches the labels
    already on the shelf. The download is new; the code inside is not.</p>
    <h3>Can I change where a printed code points?</h3>
    <p>No. The address is stored in the pattern itself, which is why these codes never depend on a redirect.
    A new address means a new code and a new label.</p>
    <h3>What if one row is wrong after the run is printed?</h3>
    <p>Fix the row, make that one code in the single generator, and print the replacement on the same label
    stock at the same size. A replacement that looks different from its neighbours is noticed before the
    wrong link ever is.</p>
"""

FRAME_BODY = """
    <h2 id="who-it-helps-frame">Where a frame earns its place</h2>
    <p>A frame is not decoration for its own sake. It is what turns a square of noise into something a
    passer-by recognises as a thing to scan: a café table tent that says what is behind the code, a market
    stall card that carries the stall's name, a sign at the entrance of an exhibition, a sheet handed out in
    a classroom. It also helps when the code has to sit close to other printed matter, because the border
    gives the eye a clear edge and keeps nearby text from crowding the pattern.</p>
    <p>Use one when the code will be seen for a second or two and needs to explain itself, when several
    codes appear on the same page, or when the print will be trimmed by someone else. Skip it when the code
    is already the whole object, such as a single sticker on a plain surface; a border there only takes up
    room the pattern could have used.</p>

    <h2 id="walkthrough-frame">Building one, step by step</h2>
    <ol>
      <li><strong>Write the instruction first.</strong> Four or five words: see the menu, book a table, open
      the map. It decides the frame's shape and size before any image exists.</li>
      <li><strong>Make the code from a short address.</strong> Generate it in the
      <a href="/framed-qr-code-generator">framed generator</a>, which keeps the white margin and places the
      caption below it.</li>
      <li><strong>Choose the frame type.</strong> A line of text under the pattern is the safest. A colour
      band works too, as long as it starts outside the white margin on every side.</li>
      <li><strong>Set the final print size, not a screen size.</strong> Decide the width in millimetres
      (forty is a comfortable table card) and export at that size, so the print dialog has nothing to
      scale.</li>
      <li><strong>Place it in the layout with room to breathe.</strong> Keep at least a few millimetres of
      plain background around the frame; never drop it over a photo, a pattern or a fold.</li>
      <li><strong>Print one and scan it where it will stand.</strong> Same paper, same light, arms length.
      Only then print the rest of the run.</li>
      <li><strong>Keep the exported file with the address written in its name</strong>, so a reprint next
      year does not mean rebuilding the code from scratch.</li>
    </ol>

    <h2 id="print-tips-frame">Four rules behind a frame that still works</h2>
    <p><strong>Size.</strong> Give the code itself at least twenty millimetres and let the frame grow around
    it. A wide border around a small pattern reads as a logo, not as something to scan.</p>
    <p><strong>Contrast.</strong> Dark modules on a light background, and caption text at the same strength
    as body copy or darker. Mid-grey captions on cream cards are the most common reason a good code gets
    ignored.</p>
    <p><strong>Print quality.</strong> Send a PDF or an SVG at final size, on matte stock. A frame invites
    close inspection, and a soft inkjet edge shows as much in the border as in the pattern.</p>
    <p><strong>Testing before printing.</strong> Scan the printed proof with two phones, one old and one
    new, and try it at a slight angle, the way a customer holds a phone. If both read it, the design is
    finished; if one refuses, <a href="/guides/why-qr-code-not-scanning">the troubleshooting guide</a>
    lists the usual causes in the order worth checking.</p>

    <h2 id="avoid-frame">Mistakes that quietly break a good design</h2>
    <p>Drawing the border tight against the black squares, which eats the quiet zone the scanner needs.
    Putting the caption so close that its tallest letters touch the pattern. Making the frame heavier than
    the code, so the eye reads the box and misses the square. Using the brand colour for the modules because
    it matches the band. Testing by scanning a photo of a screen instead of the printed sheet, which passes
    on a bright phone and fails on paper. Cropping the file at the print shop until the margin is gone
    &mdash; the frame may be cropped, the pattern never.</p>

    <h2 id="faq-frame">Four questions about framed codes</h2>
    <h3>Can I put my logo inside the code?</h3>
    <p>Only with care. Anything placed over the pattern covers modules a scanner needs, and small logos tend
    to survive on a bright screen and vanish on paper. The frame is the safe place for a mark: outside the
    white margin, never on top of it.</p>
    <h3>Does the frame change what the code contains?</h3>
    <p>No. The border and the caption are drawn around the exported image, so the pattern and its address
    are exactly what the generator produced.</p>
    <h3>Which file should I send to a printer?</h3>
    <p>A PDF sized to the finished card, or an SVG if they ask for vector artwork. Send the dimensions in
    writing as well, and ask for the actual size rather than fit to page.</p>
    <h3>Can the caption be in two languages?</h3>
    <p>Yes, if both lines stay short and share the same colour and weight. Two lines below the code are fine
    as long as neither line creeps into the white margin. If the card is small, one language and a clear
    instruction is better than two cramped ones.</p>
"""

SECTIONS = {
    "guides/bulk-qr-codes.html": {
        "marker": "who-it-helps-bulk",
        "body": BULK_BODY,
        "faq": [
            ("How many codes can I make in one run?",
             "A hundred lines. A longer list is easier to manage in groups of a hundred anyway, because a "
             "single huge ZIP is hard to check and harder to send."),
            ("Do the codes change if I generate the batch again?",
             "The same text with the same settings produces the same pattern, so a reprint matches the "
             "labels already on the shelf. The download is new; the code inside is not."),
            ("Can I change where a printed code points?",
             "No. The address is stored in the pattern itself, which is why these codes never depend on a "
             "redirect. A new address means a new code and a new label."),
            ("What if one row is wrong after the run is printed?",
             "Fix the row, make that one code in the single generator, and print the replacement on the "
             "same label stock at the same size. A replacement that looks different from its neighbours is "
             "noticed before the wrong link ever is."),
        ],
    },
    "guides/framed-qr-code.html": {
        "marker": "who-it-helps-frame",
        "body": FRAME_BODY,
        "faq": [
            ("Can I put my logo inside the code?",
             "Only with care. Anything placed over the pattern covers modules a scanner needs, and small "
             "logos tend to survive on a bright screen and vanish on paper. The frame is the safe place for "
             "a mark: outside the white margin, never on top of it."),
            ("Does the frame change what the code contains?",
             "No. The border and the caption are drawn around the exported image, so the pattern and its "
             "address are exactly what the generator produced."),
            ("Which file should I send to a printer?",
             "A PDF sized to the finished card, or an SVG if they ask for vector artwork. Send the "
             "dimensions in writing as well, and ask for the actual size rather than fit to page."),
            ("Can the caption be in two languages?",
             "Yes, if both lines stay short and share the same colour and weight. Two lines below the code "
             "are fine as long as neither line creeps into the white margin. If the card is small, one "
             "language and a clear instruction is better than two cramped ones."),
        ],
    },
}


def faq_script(pairs):
    items = ",".join(
        '{"@type":"Question","name":%s,"acceptedAnswer":{"@type":"Answer","text":%s}}'
        % (json.dumps(q, ensure_ascii=False), json.dumps(a, ensure_ascii=False))
        for q, a in pairs)
    return ('<script type="application/ld+json">{"@context":"https://schema.org",'
            '"@type":"FAQPage","mainEntity":[%s]}</script>\n' % items)


def main() -> None:
    if not OUT.is_dir():
        sys.exit(f"{OUT} not found: run python3 build_site.py first")
    changed = 0
    for relative, spec in SECTIONS.items():
        page = OUT / relative
        if not page.is_file():
            print(f"  skipped {relative}: not in this build")
            continue
        text = page.read_text(encoding="utf-8")
        if f'id="{spec["marker"]}"' not in text:
            article_end = text.rfind("</article>")
            if article_end == -1:
                print(f"  skipped {relative}: no article")
                continue
            cut = text.rfind("<p", 0, article_end)
            if cut == -1:
                print(f"  skipped {relative}: no anchor")
                continue
            text = text[:cut] + spec["body"].lstrip("\n") + "    " + text[cut:]
        if '"FAQPage"' not in text:
            head_end = text.find("</head>")
            if head_end != -1:
                text = text[:head_end] + faq_script(spec["faq"]) + text[head_end:]
        page.write_text(text, encoding="utf-8")
        changed += 1
    print(f"  english guide sections added to {changed} pages")


if __name__ == "__main__":
    main()
