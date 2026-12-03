"""Static pages of the new weintervisa.com (same paths as Wix).

Only facts we can stand behind: no promised reply times, prices or "free" claims until the owner
approves them (see GetWec KB questions). Visa questions always go to a registered migration agent.
Each entry: path (no leading slash) → (title, description, body HTML).
"""
from group_pages import icon
from home_page import img as _img


CONSENT = """<div class="field check">
  <label><input type="checkbox" name="consent" required> <span>I agree that We International Education &amp; Visa Pty Ltd may keep these details to contact me about my enquiry (<a href="/privacy-policy">privacy policy</a>).</span></label>
  <span class="err" data-err="consent"></span>
</div>
<div class="field check">
  <label><input type="checkbox" name="marketing"> <span>Send me course news and offers by email (optional, stop any time).</span></label>
</div>
<div class="hp" aria-hidden="true"><label>Leave this empty <input name="website" tabindex="-1" autocomplete="off"></label></div>"""

CONTACT_FIELDS = """<div class="field"><label for="{k}-name">Full name *</label>
  <input id="{k}-name" name="full_name" autocomplete="name" required maxlength="120"><span class="err" data-err="full_name"></span></div>
<div class="row2">
  <div class="field"><label for="{k}-email">Email</label>
    <input id="{k}-email" name="email" type="email" autocomplete="email" maxlength="200"><span class="err" data-err="email"></span></div>
  <div class="field"><label for="{k}-phone">Phone or LINE ID</label>
    <input id="{k}-phone" name="phone" autocomplete="tel" maxlength="60"></div>
</div>
<p class="hint">Email or phone / LINE: one is enough.</p>
<div class="field"><label for="{k}-loc">Where are you now?</label>
  <select id="{k}-loc" name="location" data-summary="Now in"><option value="">Choose…</option>
  <option value="australia">In Australia</option><option value="thailand">In Thailand</option><option value="other">Somewhere else</option></select></div>"""

VISA_NOTE = """<p class="note-box"><strong>Visa questions?</strong> We are an education agency, not a migration agent.
We can give general information about courses and study. For advice about your visa, we refer you to a
registered migration agent.</p>"""

contact_form = f"""<form class="lead" data-lead-form="enquiry" novalidate>
<h2>Send us a message</h2>
{CONTACT_FIELDS.format(k="c")}
<div class="field"><label for="c-topic">What is it about?</label>
  <select id="c-topic" name="topic" data-summary="Topic"><option value="">Choose…</option>
  <option>Courses and schools</option><option>Fast-track courses</option><option>Homestay</option>
  <option>OSHC (student health cover)</option><option>Partnership (school or agent)</option><option>Something else</option></select></div>
<div class="field"><label for="c-msg">Your message</label>
  <textarea id="c-msg" name="message" rows="5" maxlength="800"></textarea></div>
{CONSENT}
<button class="btn" type="submit">Send message</button>
<p class="form-status" role="status" aria-live="polite"></p>
</form>"""

contact_body = f"""<section class="hero home-hero contact-hero"><div class="wrap hero-grid contact-grid"><div>
<p class="kicker">Contact our team</p>
<h1>Let's talk about your next chapter.</h1>
<p class="lead">A question is a good place to start. Tell us what you want to study, where you are now and the language you prefer.</p>
<p class="actions"><a class="btn" href="#enquiry">Send an enquiry ↓</a> <a class="btn btn-fb" href="https://m.me/113772648238480" target="_blank" rel="noopener">Chat on Messenger ↗</a></p>
<ul class="reach">
<li><span class="reach-ico">{icon("chat")}</span><div><h2>Chat on Messenger</h2><a href="https://m.me/113772648238480" target="_blank" rel="noopener">Message our Facebook page ↗</a></div></li>
<li><span class="reach-ico">{icon("mail")}</span><div><h2>Start by email</h2><a href="mailto:info@weintervisa.com">info@weintervisa.com</a></div></li>
<li><span class="reach-ico">{icon("calendar")}</span><div><h2>Book a time to talk</h2><p>Pick a topic, a way to talk (phone, video, LINE or email) and the days that suit you. We confirm the time with you.</p><a href="/schedule">Book a time to talk →</a></div></li>
<li><span class="reach-ico">{icon("globe")}</span><div><h2>Online, wherever you are</h2><p>We confirm a contact method and appointment time with you. Mia, our AI assistant, can chat in many languages. Our team speaks Thai and English, so a reply from a person is in Thai or English.</p></div></li>
</ul>
<p class="small">Please do not send passports, bank statements or visa documents through a general enquiry.</p>
</div>
<div class="form-card" id="enquiry">
<p class="chip">Talk with our team</p>
<h2>Tell us about your plans</h2>
<p>You can write in Thai or English. This is a study or service enquiry, not a visa application. Your enquiry is sent only when you submit the form and see the confirmation. Read our <a href="/privacy-policy">privacy policy</a> to see how we handle your details.</p>
{contact_form}
{VISA_NOTE}
</div></div></section>
<section class="wrap">
<h2>Choose where to start</h2>
<ul class="paths">
<li class="path"><h3>A study question?</h3><p>We can help you explore education options.</p><a href="/courses">Browse study areas →</a></li>
<li class="path"><h3>Working Holiday?</h3><p>Practical Certificate III courses for 417/462 visa holders.</p><a href="/fast-track-courses">See Working Holiday courses →</a></li>
<li class="path"><h3>A provider enquiry?</h3><p>Tell us about your institution or service.</p><a href="/referral-partners">Partner with us →</a></li>
<li class="path"><h3>Need an answer first?</h3><p>Start with common questions.</p><a href="/frequently-asked-questions">Explore FAQs →</a></li>
</ul>
<ul class="contact-list">
  <li><strong>Email</strong> <a href="mailto:info@weintervisa.com">info@weintervisa.com</a></li>
  <li><strong>Blog</strong> <a href="/blog">Plain-English guides</a> on courses and life in Australia</li>
</ul>
</section>"""

apply_form = f"""<form class="lead" data-lead-form="application" novalidate>
<h2>Your details</h2>
{CONTACT_FIELDS.format(k="a")}
<h2>What you want to study</h2>
<div class="field"><label for="a-field">Course area</label>
  <select id="a-field" name="field" data-summary="Course area"><option value="">Choose…</option>
  <option>Aged care / individual support</option><option>Nursing pathway</option><option>Early childhood education</option>
  <option>Health services assistance</option><option>English</option><option>Business / other</option><option>Not sure yet</option></select></div>
<div class="row2">
  <div class="field"><label for="a-level">Level</label>
    <select id="a-level" name="level" data-summary="Level"><option value="">Choose…</option>
    <option>Short course</option><option>Certificate III</option><option>Certificate IV</option><option>Diploma</option>
    <option>Bachelor or higher</option><option>Not sure yet</option></select></div>
  <div class="field"><label for="a-start">When do you want to start?</label>
    <input id="a-start" name="start" type="month" data-summary="Start"></div>
</div>
<div class="row2">
  <div class="field"><label for="a-city">Preferred city</label>
    <select id="a-city" name="city" data-summary="City"><option value="">Choose…</option>
    <option>Sydney</option><option>Melbourne</option><option>Brisbane</option><option>Perth</option><option>Adelaide</option>
    <option>Online</option><option>Any</option></select></div>
  <div class="field"><label for="a-eng">Your English</label>
    <select id="a-eng" name="english" data-summary="English"><option value="">Choose…</option>
    <option>Beginner</option><option>Can talk about daily life</option><option>Good / work level</option>
    <option>Have a test score (IELTS, PTE…)</option></select></div>
</div>
<div class="field"><label for="a-visa">If you are in Australia: your current visa (optional)</label>
  <input id="a-visa" name="visa" maxlength="60" placeholder="e.g. Working Holiday 417" data-summary="Current visa"></div>
<div class="field"><label for="a-msg">Anything else we should know?</label>
  <textarea id="a-msg" name="message" rows="4" maxlength="800"></textarea></div>
<p class="hint">Please do not send passport numbers or documents here. If we need them, we will send you a secure way to share them.</p>
{CONSENT}
<button class="btn" type="submit">Send application</button>
<p class="form-status" role="status" aria-live="polite"></p>
</form>"""

# Wix layout (3 Dec 2026, review/compare-47041129581 text/charter-application.css): hero = words + two buttons left,
# classroom photo right; the form follows in a white card.
apply_body = f"""<section class="hero home-hero"><div class="wrap hero-grid"><div>
<p class="kicker">Study application</p>
<h1>Study application</h1>
<p class="lead">Tell us what you want to study. Our team checks course options and entry needs with you, then helps with the school application.</p>
<ol class="steps"><li>Send this form</li><li>We contact you to talk about courses</li><li>You choose a course and we help you apply to the school</li></ol>
<p class="actions"><a class="btn" href="#apply-form">Start application ↓</a> <a class="btn ghost" href="mailto:info@weintervisa.com">Email us ↗</a></p>
</div><div class="hero-side">{_img({"file": "187087_ffb6404b938c4f989352725f9192b4fa-mv2.webp", "alt": "International students studying together in a classroom (illustrative image)"}, "hero-img", lazy=False, w=1536, h=1024)}</div></div></section>
<section class="wrap narrow">
{VISA_NOTE}
<div class="apply-anchor" id="apply-form">{apply_form}</div>
</section>"""

PAGES = {
    "contact-us": ("Contact us | We International",
                   "Ask We International about courses, schools, homestay or student health cover in Australia.",
                   contact_body),
    "charter-application": ("Study application | We International",
                            "Tell us what you want to study in Australia and our team will contact you about course options.",
                            apply_body),
}
