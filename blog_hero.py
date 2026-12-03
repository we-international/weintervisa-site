"""/blog hero in the live Wix layout (3 Dec 2026, review/compare-47056493765: the Wix hero sits in its own
embed, found once the side-by-side tool kept every frame). Text + Coco's bubble left, the guide cast right,
then 4 topic cards with a round guide face. Same pictures as Wix (characters created with AI, said under
the picture like Homestay). EN + TH from one function."""

L = {
    "en": {"k": "We International guides &amp; news",
           "h1": 'Life in Australia, <span class="hl">made simple.</span>',
           "lead": "Plain-English guides on visas, study, money and everyday life, linked to official sources "
                   "where it matters. Pick a topic and meet your guide.",
           "bub": "<b>Coco:</b> Squawk! Fresh news every week. Start with the topic you need below.",
           "alt": "Our guide characters Coco the cockatoo, Wally the wombat and Ellie the echidna",
           "cap": "Coco, Wally &amp; Ellie · characters created with AI",
           "with": "with", "nav": "Meet your guide",
           "cats": [("news", "coco", "Visa &amp; WHV news", "Coco", "/blog/categories/working-holiday-guides"),
                    ("course", "maya", "Courses &amp; study", "Maya &amp; Kenji", "/blog/categories/courses-study"),
                    ("money", "wally", "Money, tax &amp; TFN", "Wally", "/post/working-holiday-tax-in-australia-tfn-15-rate-dasp"),
                    ("life", "ellie", "Food, fun &amp; life", "Ellie", "/blog/categories/life-in-australia")]},
    "th": {"k": "คู่มือและข่าวจาก We International",
           "h1": 'ชีวิตในออสเตรเลีย <span class="hl">เข้าใจง่าย</span>',
           "lead": "คู่มือภาษาง่ายเรื่องวีซ่า การเรียน เงิน และชีวิตประจำวัน พร้อมลิงก์แหล่งข้อมูลทางการเมื่อจำเป็น "
                   "บทความตอนนี้เป็นภาษาอังกฤษ เลือกหัวข้อแล้วไปเจอไกด์ของคุณ",
           "bub": "<b>Coco:</b> มีข่าวใหม่ทุกสัปดาห์ เริ่มจากหัวข้อที่คุณต้องการด้านล่างได้เลย",
           "alt": "ตัวละครไกด์ของเรา Coco นกกระตั้ว Wally วอมแบต และ Ellie อีคิดนา",
           "cap": "Coco, Wally และ Ellie · ตัวละครสร้างด้วย AI",
           "with": "กับ", "nav": "เลือกไกด์ตามหัวข้อ",
           "cats": [("news", "coco", "ข่าววีซ่าและ WHV", "Coco", "/blog/categories/working-holiday-guides"),
                    ("course", "maya", "คอร์สและการเรียน", "Maya &amp; Kenji", "/blog/categories/courses-study"),
                    ("money", "wally", "เงิน ภาษี และ TFN", "Wally", "/post/working-holiday-tax-in-australia-tfn-15-rate-dasp"),
                    ("life", "ellie", "อาหาร เที่ยว และชีวิต", "Ellie", "/blog/categories/life-in-australia")]},
}


def render(lang="en"):
    d = L[lang]
    cats = "".join(
        f'<a class="bcat {c}" href="{href}"><img src="/assets/img/blog-guide-{face}.webp" alt="" width="58" height="58">'
        f'<span><b>{label}</b><span>{d["with"]} {who}</span></span></a>' for c, face, label, who, href in d["cats"])
    return f"""<section class="hero blog-hero"><div class="wrap"><div class="hero-grid">
<div><p class="kicker">{d["k"]}</p>
<h1>{d["h1"]}</h1>
<p class="lead">{d["lead"]}</p>
<p class="bubble">{d["bub"]}</p></div>
<figure class="hero-fig blog-cast"><img src="/assets/img/blog-guides-cast.webp" alt="{d["alt"]}" width="1280" height="720">
<figcaption class="small">{d["cap"]}</figcaption></figure>
</div>
<nav class="bcats" aria-label="{d["nav"]}">{cats}</nav>
</div></section>"""
