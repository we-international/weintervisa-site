"""Privacy policy, English + Thai (3 Dec 2026).

Layout follows the live Wix page (owner rule 3 Dec 2026: version 1 of the new site carries the Wix design and
format): red eyebrow, H1, intro, effective date, Thai summary box, five jump links, 11 numbered sections in cards.
Wording is the Wix policy (29 Sep 2026) brought up to date for the new setup:
- website: static pages on GitHub Pages, no cookies, analytics or ad trackers; YouTube videos in privacy-enhanced mode
- forms (and Mia chat when it is switched on) -> GetWec on Supabase, database in Sydney (ap-southeast-2);
  GetWec app on Cloudflare Pages; Mia's general answers use Anthropic's Claude (US)
- email Google Workspace; older records still in Zoho CRM / Wix until moved or deleted
The Thai page is a full translation; the English version applies if they differ.
"""

UPDATED_EN = "3 December 2026"
UPDATED_TH = "3 ธันวาคม 2026"
MAIL = '<a href="mailto:info@weintervisa.com?subject=Privacy">info@weintervisa.com</a>'

# (anchor, English title, Thai title, English html, Thai html)
SECTIONS = [
("collect", "Information we collect", "ข้อมูลที่เราเก็บ",
"""<p>What we collect depends on the help you ask for. It can include:</p>
<ul>
<li>Your name, email, phone or LINE ID, your message, the course you are interested in, where you want to study and when you want to start.</li>
<li>Your study history, English level, country of citizenship or residence, visa or status details and how your application is going, when we need them for your request.</li>
<li>Application documents, identity details, money evidence or support needs, only at the application stage and only when needed. We ask for your consent before we collect health or other sensitive information, unless the law allows it another way.</li>
<li>Our messages with you, your consent records, who referred you, and the records we need to look after your enquiry.</li>
<li>Technical details your browser sends when you open a page, such as IP address, browser and device type, the page and the time. Our website host keeps these in its server logs.</li>
</ul>
<p>You can ask a general question without your name, or with a nickname, where that works. We need your real details to contact you, to check who is asking, or to help with an application. If you do not give the details we need, we may not be able to help.</p>""",
"""<p>ข้อมูลที่เราเก็บขึ้นกับเรื่องที่คุณขอให้ช่วย อาจมี:</p>
<ul>
<li>ชื่อ อีเมล เบอร์โทรหรือ LINE ID ข้อความของคุณ คอร์สที่สนใจ อยากเรียนที่ไหน และอยากเริ่มเมื่อไร</li>
<li>ประวัติการเรียน ระดับภาษาอังกฤษ ประเทศที่ถือสัญชาติหรืออาศัยอยู่ ข้อมูลวีซ่าหรือสถานะ และความคืบหน้าของใบสมัคร เมื่อจำเป็นต่อเรื่องที่คุณขอ</li>
<li>เอกสารสมัครเรียน ข้อมูลยืนยันตัวตน หลักฐานการเงิน หรือความช่วยเหลือที่คุณต้องการ เฉพาะช่วงสมัครเรียนและเมื่อจำเป็นเท่านั้น ข้อมูลสุขภาพหรือข้อมูลอ่อนไหวอื่น เราจะขอความยินยอมก่อน เว้นแต่กฎหมายอนุญาตทางอื่น</li>
<li>ข้อความที่เราคุยกับคุณ บันทึกความยินยอม ผู้แนะนำคุณมา และบันทึกที่จำเป็นต่อการดูแลเรื่องของคุณ</li>
<li>ข้อมูลทางเทคนิคที่เบราว์เซอร์ส่งมาเมื่อเปิดหน้าเว็บ เช่น IP address ประเภทเบราว์เซอร์และอุปกรณ์ หน้าที่เปิด และเวลา ผู้ให้บริการโฮสต์เว็บเก็บไว้ในบันทึกของเซิร์ฟเวอร์</li>
</ul>
<p>คุณถามคำถามทั่วไปโดยไม่บอกชื่อ หรือใช้ชื่อเล่นได้ในกรณีที่ทำได้ เราต้องใช้ข้อมูลจริงเมื่อจะติดต่อกลับ ตรวจสอบว่าใครเป็นผู้ขอ หรือช่วยเรื่องใบสมัคร ถ้าไม่ได้ข้อมูลที่จำเป็น เราอาจช่วยไม่ได้</p>"""),
("receive", "How we receive information", "เราได้รับข้อมูลอย่างไร",
"""<p>You give us information through our website forms, email, chat and conversations, and in documents you choose to send. With your permission, we may also receive information from a school, your representative or the person who referred you. If you give us someone else's information, please make sure you are allowed to, and tell them about this policy.</p>
<p>Website forms are for first questions. Please do not put passport scans, bank statements, medical records, passwords or card details in them. When we need documents, our team tells you why and how to send them safely. If we agree to receive documents by email, the email provider also handles that message and its attachments, and we may move them into your record.</p>""",
"""<p>คุณให้ข้อมูลเราผ่านฟอร์มบนเว็บไซต์ อีเมล แชท การพูดคุย และเอกสารที่คุณเลือกส่งมา เมื่อคุณอนุญาต เราอาจได้รับข้อมูลจากสถาบันการศึกษา ตัวแทนของคุณ หรือผู้ที่แนะนำคุณมา ถ้าคุณส่งข้อมูลของคนอื่นมา โปรดแน่ใจว่าคุณได้รับอนุญาตแล้ว และแจ้งเขาเรื่องนโยบายนี้</p>
<p>ฟอร์มบนเว็บใช้สำหรับคำถามแรกเท่านั้น กรุณาอย่าใส่สำเนาพาสปอร์ต รายการเดินบัญชี เอกสารการแพทย์ รหัสผ่าน หรือข้อมูลบัตร เมื่อต้องใช้เอกสาร ทีมงานจะบอกว่าใช้ทำอะไรและส่งอย่างปลอดภัยได้อย่างไร ถ้าเราตกลงรับเอกสารทางอีเมล ผู้ให้บริการอีเมลก็จะดูแลข้อความและไฟล์แนบนั้นด้วย และเราอาจย้ายเข้าบันทึกของคุณ</p>"""),
("use", "Why we use information", "เราใช้ข้อมูลทำอะไร",
"""<p>We use your information to reply to you, talk about study options, help with the applications and services you ask for, contact you and the providers you allow, keep case records, check consent and who referred you, stop misuse, improve our service, and meet our legal and record-keeping duties.</p>
<p>Sending an enquiry does not sign you up for marketing. We send course news only if you tick the news box, and every news email lets you stop it. You can ask us to stop at any time. We may still send messages you need about the request you made.</p>""",
"""<p>เราใช้ข้อมูลของคุณเพื่อตอบคุณ คุยเรื่องทางเลือกการเรียน ช่วยเรื่องใบสมัครและบริการที่คุณขอ ติดต่อคุณและผู้ให้บริการที่คุณอนุญาต เก็บบันทึกเคส ตรวจความยินยอมและผู้แนะนำ ป้องกันการใช้ในทางที่ผิด ปรับปรุงบริการ และทำตามหน้าที่ทางกฎหมายและการเก็บบันทึก</p>
<p>การส่งคำถามมาไม่ได้แปลว่าสมัครรับข่าวการตลาด เราส่งข่าวคอร์สเฉพาะเมื่อคุณติ๊กช่องรับข่าว และทุกอีเมลข่าวมีวิธียกเลิก คุณขอให้หยุดได้ทุกเมื่อ แต่เรายังอาจส่งข้อความที่จำเป็นเกี่ยวกับเรื่องที่คุณขอไว้</p>"""),
("share", "When information is shared", "เมื่อไรที่เราส่งต่อข้อมูล",
"""<p>We may share the information needed with:</p>
<ul>
<li>Schools and other providers you ask us to contact, to discuss or process your request.</li>
<li>A registered migration agent, when you ask for a visa referral and agree. We are an education agency, not a migration agent.</li>
<li>Your representative, parent or guardian, or the person who referred you, only as far as you allow. A referral alone does not give anyone access to your documents.</li>
<li>Technology providers that run our website, forms, customer records, email and file storage (see section 5).</li>
<li>Professional advisers, authorities or others when the law requires or allows it, or to deal with a legal claim or a serious safety issue.</li>
</ul>
<p>Schools, insurers and other independent providers look after your information under their own privacy policies once you deal with them. Opening a link to another provider does not mean we control what it does with data. We do not sell your personal information.</p>""",
"""<p>เราอาจส่งข้อมูลที่จำเป็นให้:</p>
<ul>
<li>สถาบันการศึกษาและผู้ให้บริการอื่นที่คุณขอให้เราติดต่อ เพื่อคุยหรือดำเนินเรื่องที่คุณขอ</li>
<li>เอเจนต์ด้านวีซ่าที่ขึ้นทะเบียน (registered migration agent) เมื่อคุณขอให้แนะนำต่อและยินยอมแล้ว เราเป็นเอเจนซีการศึกษา ไม่ใช่ migration agent</li>
<li>ตัวแทน พ่อแม่หรือผู้ปกครอง หรือผู้ที่แนะนำคุณมา เท่าที่คุณอนุญาตเท่านั้น การแนะนำมาอย่างเดียวไม่ได้ทำให้ใครเข้าถึงเอกสารของคุณได้</li>
<li>ผู้ให้บริการเทคโนโลยีที่ดูแลเว็บไซต์ ฟอร์ม ระบบลูกค้า อีเมล และที่เก็บไฟล์ของเรา (ดูข้อ 5)</li>
<li>ที่ปรึกษาวิชาชีพ หน่วยงานรัฐ หรือผู้อื่น เมื่อกฎหมายกำหนดหรืออนุญาต หรือเพื่อจัดการข้อเรียกร้องทางกฎหมายหรือเรื่องความปลอดภัยร้ายแรง</li>
</ul>
<p>เมื่อคุณติดต่อกับสถาบันการศึกษา บริษัทประกัน หรือผู้ให้บริการอิสระอื่นโดยตรง เขาดูแลข้อมูลของคุณตามนโยบายความเป็นส่วนตัวของเขาเอง การเปิดลิงก์ไปยังผู้ให้บริการอื่นไม่ได้แปลว่าเราควบคุมการใช้ข้อมูลของเขา เราไม่ขายข้อมูลส่วนบุคคลของคุณ</p>"""),
("storage", "Where information is kept, and overseas processing", "ข้อมูลเก็บไว้ที่ไหน และการประมวลผลในต่างประเทศ",
"""<ul>
<li><strong>Website forms</strong> go to our own customer system, GetWec. Its database is in Sydney, Australia (Supabase, Sydney region), and only our team can open it, by role. The GetWec app is served by Cloudflare.</li>
<li><strong>Website chat</strong>: when our chat assistant, Mia, is switched on, chat messages are kept in GetWec too. To write general answers, Mia sends the conversation to an AI model run by Anthropic in the United States.</li>
<li><strong>Email</strong> is provided by Google Workspace.</li>
<li><strong>Older records</strong>: enquiries made before we moved to GetWec may still be in Zoho CRM or in our old Wix website account until we move or delete them.</li>
<li><strong>This website</strong> is static pages hosted on GitHub Pages. It receives only the technical details your browser sends (section 1). Forms send nothing until you press Send.</li>
</ul>
<p>These providers are international companies. They may store or process information overseas, including in the United States, for hosting, support and security, depending on the service and its subprocessors. A school, provider or representative you ask us to contact may also receive information in their own country; we explain this when we arrange your service.</p>
<p>Provider policies: <a href="https://supabase.com/privacy">Supabase</a>, <a href="https://www.cloudflare.com/privacypolicy/">Cloudflare</a>, <a href="https://www.anthropic.com/legal/privacy">Anthropic</a>, <a href="https://policies.google.com/privacy">Google</a>, <a href="https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement">GitHub</a>, <a href="https://www.zoho.com/privacy.html">Zoho</a>, <a href="https://www.wix.com/about/privacy">Wix</a>.</p>""",
"""<ul>
<li><strong>ฟอร์มบนเว็บไซต์</strong> ส่งเข้าระบบลูกค้าของเราเองชื่อ GetWec ฐานข้อมูลอยู่ที่ซิดนีย์ ออสเตรเลีย (Supabase ภูมิภาคซิดนีย์) เฉพาะทีมงานของเราเปิดดูได้ตามหน้าที่ แอป GetWec ให้บริการผ่าน Cloudflare</li>
<li><strong>แชทบนเว็บไซต์</strong> เมื่อเปิดใช้ผู้ช่วยแชทชื่อ Mia ข้อความแชทจะเก็บไว้ใน GetWec เช่นกัน เพื่อเขียนคำตอบทั่วไป Mia ส่งบทสนทนาไปยังโมเดล AI ของ Anthropic ในสหรัฐอเมริกา</li>
<li><strong>อีเมล</strong> ใช้บริการ Google Workspace</li>
<li><strong>บันทึกเก่า</strong> คำถามที่ส่งมาก่อนเราย้ายมาใช้ GetWec อาจยังอยู่ใน Zoho CRM หรือในบัญชีเว็บไซต์ Wix เดิมของเรา จนกว่าเราจะย้ายหรือลบ</li>
<li><strong>เว็บไซต์นี้</strong> เป็นหน้าเว็บแบบ static โฮสต์บน GitHub Pages ได้รับเฉพาะข้อมูลทางเทคนิคที่เบราว์เซอร์ส่งมา (ข้อ 1) ฟอร์มไม่ส่งอะไรจนกว่าคุณจะกดส่ง</li>
</ul>
<p>ผู้ให้บริการเหล่านี้เป็นบริษัทระหว่างประเทศ อาจเก็บหรือประมวลผลข้อมูลในต่างประเทศ รวมถึงสหรัฐอเมริกา เพื่อการโฮสต์ การสนับสนุน และความปลอดภัย ขึ้นกับบริการและผู้รับจ้างช่วงของแต่ละราย สถาบัน ผู้ให้บริการ หรือตัวแทนที่คุณขอให้เราติดต่อ อาจได้รับข้อมูลในประเทศของเขาด้วย เราจะอธิบายเรื่องนี้เมื่อจัดบริการให้คุณ</p>
<p>นโยบายของผู้ให้บริการ: <a href="https://supabase.com/privacy">Supabase</a>, <a href="https://www.cloudflare.com/privacypolicy/">Cloudflare</a>, <a href="https://www.anthropic.com/legal/privacy">Anthropic</a>, <a href="https://policies.google.com/privacy">Google</a>, <a href="https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement">GitHub</a>, <a href="https://www.zoho.com/privacy.html">Zoho</a>, <a href="https://www.wix.com/about/privacy">Wix</a></p>"""),
("cookies", "Cookies, links, videos and chat", "คุกกี้ ลิงก์ วิดีโอ และแชท",
"""<p>This website does not use cookies, analytics or advertising trackers. Videos from YouTube load in privacy-enhanced mode; YouTube (Google) may set cookies only when you play a video. Links to other websites, such as schools, insurers or our Etsy shop, take you to sites with their own privacy policies.</p>
<p>Our chat assistant is an AI and says so. It answers general questions only from information our team has approved, it does not give visa advice, and it asks before it keeps your contact details. Please keep chat to general questions and do not send documents in it. Ask to talk to our team for your own case. The chat may not be switched on on every page or at every time.</p>""",
"""<p>เว็บไซต์นี้ไม่ใช้คุกกี้ เครื่องมือวิเคราะห์ หรือตัวติดตามโฆษณา วิดีโอจาก YouTube เปิดในโหมดเพิ่มความเป็นส่วนตัว YouTube (Google) อาจตั้งคุกกี้เฉพาะเมื่อคุณกดเล่นวิดีโอ ลิงก์ไปเว็บไซต์อื่น เช่น สถาบันการศึกษา บริษัทประกัน หรือร้าน Etsy ของเรา จะพาไปเว็บที่มีนโยบายความเป็นส่วนตัวของตัวเอง</p>
<p>ผู้ช่วยแชทของเราเป็น AI และบอกคุณว่าเป็น AI ตอบเฉพาะคำถามทั่วไปจากข้อมูลที่ทีมงานอนุมัติแล้ว ไม่ให้คำแนะนำเรื่องวีซ่า และถามก่อนจะเก็บข้อมูลติดต่อของคุณ กรุณาใช้แชทสำหรับคำถามทั่วไป และอย่าส่งเอกสารทางแชท ถ้าเป็นเรื่องเฉพาะของคุณ ขอคุยกับทีมงานได้ แชทอาจไม่ได้เปิดทุกหน้าหรือทุกเวลา</p>"""),
("protect", "Protecting and keeping information", "การดูแลและการเก็บรักษาข้อมูล",
"""<p>We take reasonable steps to protect personal information from misuse, interference, loss and unauthorised access, change or disclosure. Our team signs in to GetWec with two-step verification, and each person sees only what their role needs. No internet system can be completely secure.</p>
<p>We keep information for as long as we reasonably need it for your enquiry, application or service, for legal requirements and for handling disputes. The time depends on the record. When we no longer need it and no law requires us to keep it, we take reasonable steps to delete it or remove what identifies you. Backups and records held by independent providers may be deleted on their own schedules. If a data breach happens, we assess it and tell affected people and the regulator when required.</p>""",
"""<p>เราใช้มาตรการที่สมควรเพื่อปกป้องข้อมูลส่วนบุคคลจากการใช้ในทางที่ผิด การแทรกแซง การสูญหาย และการเข้าถึง แก้ไข หรือเปิดเผยโดยไม่ได้รับอนุญาต ทีมงานเข้าระบบ GetWec ด้วยการยืนยันตัวตน 2 ขั้นตอน และแต่ละคนเห็นเฉพาะข้อมูลที่หน้าที่ต้องใช้ ไม่มีระบบอินเทอร์เน็ตใดปลอดภัยได้ 100%</p>
<p>เราเก็บข้อมูลไว้นานเท่าที่จำเป็นอย่างสมควรสำหรับคำถาม ใบสมัคร หรือบริการของคุณ ตามข้อกำหนดทางกฎหมาย และเพื่อจัดการข้อพิพาท ระยะเวลาขึ้นกับประเภทบันทึก เมื่อไม่จำเป็นแล้วและไม่มีกฎหมายให้เก็บ เราจะลบหรือทำให้ระบุตัวคุณไม่ได้ ข้อมูลสำรองและบันทึกที่ผู้ให้บริการอิสระเก็บไว้อาจลบตามรอบของเขาเอง ถ้าเกิดข้อมูลรั่วไหล เราจะประเมินและแจ้งผู้ได้รับผลกระทบและหน่วยงานกำกับเมื่อกฎหมายกำหนด</p>"""),
("requests", "See, correct or delete your information", "ขอดู แก้ไข หรือลบข้อมูลของคุณ",
f"""<p>You can ask what personal information we hold, see it, correct it, withdraw a consent you gave, stop marketing, or ask us to delete it. Email {MAIL}. We may need to check who you are with details that fit the request; please do not send identity documents unless we ask through a safe channel.</p>
<p>We consider your request under the law, explain any limits or a refusal, and tell you how to complain. Withdrawing consent does not undo what was already done lawfully, and may limit the help we can keep giving. We may have to keep some records by law even after a deletion request.</p>""",
f"""<p>คุณขอทราบได้ว่าเราเก็บข้อมูลอะไรของคุณไว้ ขอดู ขอแก้ไข ถอนความยินยอมที่เคยให้ หยุดรับข่าวการตลาด หรือขอให้ลบ ส่งอีเมลมาที่ {MAIL} เราอาจต้องตรวจสอบว่าเป็นคุณจริงด้วยข้อมูลที่เหมาะกับคำขอ กรุณาอย่าส่งเอกสารยืนยันตัวตนจนกว่าเราจะขอผ่านช่องทางที่ปลอดภัย</p>
<p>เราพิจารณาคำขอตามกฎหมาย อธิบายข้อจำกัดหรือเหตุผลถ้าทำให้ไม่ได้ และบอกวิธีร้องเรียน การถอนความยินยอมไม่ย้อนลบสิ่งที่ทำไปแล้วอย่างถูกกฎหมาย และอาจทำให้เราช่วยต่อได้น้อยลง บางบันทึกเราอาจต้องเก็บตามกฎหมายแม้มีคำขอให้ลบ</p>"""),
("young", "Young people", "ผู้ที่อายุต่ำกว่า 18 ปี",
"""<p>If you are under 18, please ask a parent or guardian to be part of it when you ask for help with an application or send documents. Where it fits, we check their authority and involve them before we handle an application or sensitive information. A parent or guardian can contact us about a young person's information.</p>""",
"""<p>ถ้าคุณอายุต่ำกว่า 18 ปี กรุณาให้พ่อแม่หรือผู้ปกครองร่วมด้วยเมื่อขอให้ช่วยเรื่องใบสมัครหรือส่งเอกสาร ในกรณีที่เหมาะสม เราจะตรวจสอบอำนาจของผู้ปกครองและให้ร่วมด้วยก่อนดำเนินใบสมัครหรือข้อมูลอ่อนไหว พ่อแม่หรือผู้ปกครองติดต่อเราเรื่องข้อมูลของเยาวชนได้</p>"""),
("contact", "Contact and privacy complaints", "ติดต่อและร้องเรียนเรื่องความเป็นส่วนตัว",
f"""<p>Contact the privacy contact at We International Education &amp; Visa Pty Ltd: {MAIL}.</p>
<p>Please tell us your concern, the dates and the outcome you want. We confirm we have it, look into it and aim to give you a full reply within 30 days. If we need more time, we tell you why and keep you updated.</p>
<p>If you are not happy with our reply, you can contact the <a href="https://www.oaic.gov.au/privacy/privacy-complaints">Office of the Australian Information Commissioner (OAIC)</a>, or another privacy regulator that applies. The OAIC usually asks you to complain to us first.</p>""",
f"""<p>ติดต่อผู้ดูแลเรื่องความเป็นส่วนตัวของ We International Education &amp; Visa Pty Ltd ได้ที่ {MAIL}</p>
<p>กรุณาบอกข้อกังวล วันที่ที่เกี่ยวข้อง และผลที่คุณต้องการ เราจะยืนยันว่าได้รับเรื่อง ตรวจสอบ และตั้งใจตอบอย่างครบถ้วนภายใน 30 วัน ถ้าต้องใช้เวลามากกว่านั้น เราจะแจ้งเหตุผลและอัปเดตให้ทราบ</p>
<p>ถ้าไม่พอใจคำตอบของเรา ติดต่อสำนักงานคณะกรรมการข้อมูลแห่งออสเตรเลีย (<a href="https://www.oaic.gov.au/privacy/privacy-complaints"><span lang="en">Office of the Australian Information Commissioner</span>, OAIC</a>) หรือหน่วยงานกำกับด้านความเป็นส่วนตัวอื่นที่เกี่ยวข้องได้ ปกติ OAIC จะให้ร้องเรียนกับเราก่อน</p>"""),
("changes", "Changes to this policy", "การเปลี่ยนแปลงนโยบายนี้",
"""<p>We may update this policy when our services or the way we handle information change. This page shows the date it was last updated. We tell you about important changes where it is appropriate or required.</p>""",
"""<p>เราอาจปรับปรุงนโยบายนี้เมื่อบริการหรือวิธีดูแลข้อมูลของเราเปลี่ยนไป หน้านี้แสดงวันที่ปรับปรุงล่าสุด และเราจะแจ้งการเปลี่ยนแปลงสำคัญเมื่อเหมาะสมหรือกฎหมายกำหนด</p>"""),
]

# five jump links, as on the Wix page
JUMPS = [("collect", "Information we collect", "ข้อมูลที่เราเก็บ"), ("use", "How we use it", "เราใช้ทำอะไร"),
         ("storage", "Sharing &amp; storage", "การส่งต่อและที่เก็บ"), ("requests", "Your choices", "สิทธิ์ของคุณ"),
         ("contact", "Contact &amp; complaints", "ติดต่อและร้องเรียน")]

THAI_SUMMARY = f"""<div class="pp-summary" lang="th">
<h2>ข้อมูลของคุณ ใช้เพื่อช่วยดูแลเรื่องที่คุณติดต่อมา</h2>
<p>เรารับข้อมูลเพื่อช่วยตอบคำถาม วางแผนเรียน และประสานการสมัครตามที่คุณร้องขอ กรุณาอย่าส่งพาสปอร์ต รายการเดินบัญชี หรือเอกสารส่วนตัวผ่านฟอร์มสอบถามทั่วไปหรือแชท หากต้องใช้เอกสาร ทีมจะแจ้งช่องทางและวัตถุประสงค์ให้ทราบก่อน</p>
<p>คุณติดต่อเราเป็นภาษาไทยหรืออังกฤษเพื่อขอดู แก้ไข ขอให้ลบข้อมูล หรือร้องเรียนเรื่องความเป็นส่วนตัวได้ที่ {MAIL} โดยการลบอาจมีข้อจำกัดหากจำเป็นต้องเก็บตามกฎหมายหรือจัดการข้อพิพาท</p>
<p class="pp-small">ข้อความภาษาไทยส่วนนี้เป็นสรุป อ่านฉบับเต็มภาษาไทยได้ที่ <a href="/th/privacy-policy">นโยบายความเป็นส่วนตัว (ภาษาไทย)</a></p>
</div>"""


def render(lang="en"):
    th = lang == "th"
    jumps = " ".join(f'<a href="#{a}">{t if th else e}</a>' for a, e, t in JUMPS)
    cards = "\n".join(
        f'<section class="pp-card" id="{a}"><h2>{i}. {tt if th else et}</h2>\n{bt if th else be}</section>'
        for i, (a, et, tt, be, bt) in enumerate(SECTIONS, 1))
    if th:
        head = f"""<p class="kicker">ข้อมูลของคุณ ทางเลือกของคุณ</p>
<h1>นโยบายความเป็นส่วนตัว</h1>
<p class="lead">นโยบายนี้อธิบายว่า We International Education &amp; Visa Pty Ltd (We International หรือ "เรา") ดูแลข้อมูลส่วนบุคคลอย่างไร เมื่อคุณเปิดเว็บไซต์ ติดต่อเรา หรือขอให้ช่วยเรื่องการเรียนและบริการที่เกี่ยวข้อง</p>
<p class="pp-meta">มีผลและปรับปรุงล่าสุด: {UPDATED_TH}<br>เว็บไซต์: weintervisa.com · ติดต่อเรื่องความเป็นส่วนตัว: {MAIL}</p>
<p class="note-box">นี่คือฉบับภาษาไทยของ <a href="/privacy-policy">Privacy Policy</a> ถ้าฉบับภาษาไทยกับภาษาอังกฤษมีข้อความต่างกัน ให้ถือตามฉบับภาษาอังกฤษ</p>"""
    else:
        head = f"""<p class="kicker">Your information, your choices</p>
<h1>Privacy Policy</h1>
<p class="lead">This policy explains how We International Education &amp; Visa Pty Ltd (We International, we, us) handles personal information when you browse our website, contact us or ask for help with education and related services.</p>
<p class="pp-meta">Effective and last updated: {UPDATED_EN}<br>Website: weintervisa.com · Privacy contact: {MAIL}</p>
{THAI_SUMMARY}"""
    hint = f"ปรับปรุงล่าสุด: {UPDATED_TH}" if th else f"Last updated: {UPDATED_EN}"
    return f"""<section class="wrap narrow pp">
{head}
<nav class="pp-jump" aria-label="{'ในหน้านี้' if th else 'On this page'}">{jumps}</nav>
{cards}
<p class="hint">{hint}</p>
</section>"""
