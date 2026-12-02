---
name: school-promo-pages
description: Use when adding or changing a school page on weintervisa.com (/schools, /schools/<slug>) from files a school sent to info@ — data file, owner-approval gate, fee tables on phones, Gmail attachment limits. Roles: web dev, web design/UX, CRM, QA.
---
# School promo pages (learned 21 Nov 2026, WEI-SCHOOL-BACKLOG-1120 step 4)

## Rules (owner, 20 Nov 2026)
- Only schools that **replied to us**, and only what they **sent us** (fee list, course list, marketing material, or an email that says it is for promotion). Never schools that have not replied, never "do-not-contact" schools, never a school that said it is not taking new agents.
- Do not wait for every school: ship one school, then add the next when its file arrives.
- No logos or photos unless the school gave them for promotion. No personal names. No "partner"/"official agent" claim unless the agreement is signed.
- Preview only until the owner approves: `"approved": false` in `content/schools.json`. The `--production` build drops unapproved schools; if none are approved, `/schools` is not built and `/courses` does not link it (test 12 checks both).

## Add a school
1. Find the reply in info@ (Gmail `from:<school domain> has:attachment`), read the files.
2. Save the files to Drive `07 Providers/<School>/` as `<school>_<type>_<year>.pdf`.
3. Add one object to `content/schools.json`: slug, name, summary, campuses, cricos, rto, https website, intakes, `fee_columns` (campus names), `fee_note` (what the total includes), `source` {file, received, year}, courses [{code, name, cricos, weeks, fees{campus: int}}]. No courses yet → leave `courses: []` and say "fees coming soon"; the card button then says "School details".
4. `python3 build.py && python3 tests/test_site.py && node tests/e2e.mjs` (e2e reads the slugs from the JSON).
5. Owner approves → set `"approved": true` in the same file (that is the only switch).

## Tricks / mistakes to avoid
- Gmail attachment download refuses files over 12 MB (e.g. a 15.6 MB marketing PDF). Do not retry or route it through Make; ask a person to use "Save to Drive" in Gmail, then read it from Drive.
- `get_thread` on threads with signature images is huge: it saves to a file; use `jq` to list `.messages[].attachments[].filename` and the first part of each body.
- Fee tables on phones: turn rows into blocks under 480px and label cells with `data-col` + `::before`. Make the `<caption>` `display:block` too, or it shrinks to one word per line.
- Always add the caveat: fees and dates can change; the school confirms them in the offer letter; visa questions go to a registered migration agent.
- Owner approved Alana Kaye College and Frontier Education on 22 Nov 2026 (both `approved: true`). A school added later starts at `false` again and needs its own approval; a test checks the approved names.
- Frontier (22 Nov 2026): the 15.6 MB marketing PDF became readable once a person saved it to Drive; `read_file_content` on the Drive file returns the text (price list + course sheets) — no download needed. Fee columns can be by student situation ("Already in Australia" / "Applying from overseas") instead of campus; a missing fee shows "Ask us" / "ถามเรา"; `cricos` per course is optional (an 11xxxNAT course may have none). Show the total (tuition + material + application) and say so in `fee_note`.

## Working Holiday school pages (25 Nov 2026, WEI-WHV-CHARTER-1125)
- Owner-directed pages (Charter Australia first, KCA second) live in `content/working-holiday.json` + `whv_page.py`, not in `schools.json`: they sell one route (enrol with us → we send the application) instead of a fee catalogue. Add a school = add one object with `options` (form course choices).
- Use the school's agent fee table for the visa type (Charter: the "Study and Work Program" 2027 table, published 24 Jul 2026, attached to Charter's 10 Sep 2026 email; KCA: the 30 Sep 2026 reply in thread "KCA 2027 Pricing Schedule"). Gmail threads with long HTML exceed the tool limit: read the saved JSON with `jq '.messages[].plaintextBody'`, and `pdftotext -layout` the fee PDF.
- Never copy commission lines (KCA's email states one) — test greps `commission|25%`.
- A program the school lists as "up to 12 months" on a WHV page: show it as the school's wording, add the Home Affairs 4-month rule (condition 8548) + VEVO link, and warn when the course is close to the limit (KCA 16 weeks). No visa advice: registered migration agent.
- Expired intake dates (KCA's 2026 dates ended 18 Nov) are not shown; say "ask us for the next start date".

## One course, many schools: comparison pages (26 Nov 2026, policy-wei-enrolment-focus item 2)
- When several schools sent fees for the same course code (CHC33021 at Charter, KCA, Alana Kaye, Frontier), build one comparison page (`compare_page.py`, `/courses/aged-care-certificate-iii` + `/th/...`) instead of a new data file: read every number from `working-holiday.json` and `schools.json`, so it can never disagree with the school pages. A test re-reads the JSON and checks every A$ amount is on the EN and TH page.
- Use `schools.SCHOOLS` (owner-approved only in `--production`); WHV schools come from `working-holiday.json`. Order shortest first, then lowest fee; each row links the school page (Thai links Thai).
- "Who it is for" is a fact, not visa advice: "Working Holiday 417/462 (Study and Work Program)" vs "International students (CRICOS course <code>)" + the 8548 4-month line + "Check your visa conditions on homeaffairs.gov.au or with a registered migration agent".
- Form: reuse `pages.apply_form` / Thai `apply_form` (passed in, never imported from `thai_pages` → circular import), preset Course area + Certificate III, and add a "School you like" select (`data-summary="School"`, English values, "Not sure yet" selected) so staff see the school in the GetWec subject. e2e checks the summary.
- Long text in a `.fees` table: add class `cmp` (`white-space: normal`); a link cell with no `data-col` must not show the phone `": "` label (`.fees td:not([data-col])::before { content: none }`).
- Thai "mainly Thai" test: mark English proper names (school names, campuses, `<option>` school names) `lang="en"`; translate column labels like "Already in Australia" on the Thai page. Titles must be 15–60 characters.
- Add a course = add a spec to `compare_page.SPECS` (slug, codes, WHV schools, caption, EN + TH text); pages, Thai pairs and the "other comparison" link are built from the list. Childcare (`/courses/childcare-certificate-iii`, 26 Nov 2026) is the second spec.
- Same qualification, different codes (Charter CHC30125, Alana Kaye CHC30121): show each school's own code and say "not the same at both schools; your offer letter shows the code". Never call them the same course or say one is "newer" unless an official source says so in the file.
- A school special price (`"A$7,700 (special, was A$12,650)"`) is shown only with its end date from the school's own fee notes (`special prices run until 30 June 2027` → TH `30 มิ.ย. 2027`); no end date in the file = show the plain price. Policy item 7: the first time a discount goes onto the live site, Nora shows Ben once (preview is fine).
- A comparison page with only 2 schools is still worth it (policy item 2): shortest/WHV first, then the CRICOS course, plus one fact line about the next level (Diploma) at an approved school.
- e2e summary order is `School · Course area · Level`: check it with lookaheads (`/^(?=.*School: …)(?=.*Course area: …)/`), not one ordered regex.
- One school, one course, several ways in (Charter HLT33115: start with IELTS 5.5, or English for Healthcare and Nursing first with IELTS 4.5; 26 Nov 2026): still a comparison page (`/courses/health-services-assistance-certificate-iii`) — a `"paths": True` spec shows one row per fee row whose course text contains the code, "who" = visa + the school's English level, and a placement fee in the materials cell (`"A$200 + A$950 placement fee"`) is split into its own "placement fee" amount (TH `ค่าฝึกงาน`). The "School you like" select stays one option per school (dedupe names). Every spec page links all the other specs (`link` text per spec), so adding a spec adds the cross-links.
- Match the Thai `apply_form` option text exactly when presetting the course area (`ผู้ช่วยงานบริการสุขภาพ`, not a made-up label): the builder asserts the option exists, and GetWec reads the Course area words.

- CRICOS-only comparisons (29 Nov 2026: `/courses/ageing-support-certificate-iv` CHC43015 and `/courses/leadership-management-diploma` BSB50420, Alana Kaye + Frontier): `"whv": []`, `"back_to": "schools"` (a 52–74 week course is not a fast-track course, so the back link is "← All schools"), and `"level"` presets the form level (`Certificate IV`, `Diploma`; default `Certificate III`). The "fit" line has no 8548 rule (that is for WHV programs): "Both are CRICOS courses for international students. If you are in Australia on another visa, check what your visa lets you study" + the usual check line.
- Bug found: the Thai `two_fees` translated only the first fee column, so every Thai Frontier row said "Applying from overseas". Translate **both** columns (`t["cols"].get(b, b)`); a test now fails if `Applying from overseas` is on a Thai comparison page.
- Thai link text to other comparisons counts toward "mainly Thai" on **every** spec page: two new English-only link labels made the hospital Thai page fail. Write the link in Thai with the code in brackets (`เทียบคอร์สบริหารและการเป็นหัวหน้าทีม Diploma (BSB50420) 2 โรงเรียน →`).
- School pages link their comparisons: `schools.COMPARE` (code → spec slug) adds "Compare schools →" (TH `เทียบโรงเรียน →`) under the course name in the fee table. It lives in `schools.py` because `compare_page` imports `schools` (and `schools` builds PAGES at import, so it cannot import `compare_page`); a test checks `schools.COMPARE` equals the SPECS codes that an approved school teaches, so adding a spec without the link fails.
- Pick the next comparison from `schools.json`: a course code that two or more approved schools list (`python3 -c` over `courses[].code`). On 29 Nov 2026 the only same-code pairs left were CHC52021 vs CHC52025 (different codes, Diploma of Community Services) — that one needs the "not the same code" note like childcare.

## Fee tables with a repeated first column: group them (27 Nov 2026)
- Charter's WHV table repeated "Aged care / Hospital / Childcare" on every row; on a phone that was six blocks that all looked the same. `whv_page.fee_table` now groups automatically when the first column repeats (`grouped(s)`): one `<tbody>` per stream with a `<tr class="grp"><th colspan scope="colgroup">` heading, the course as the row header, the first `A$` column marked `td.amt` (bold), and a row of jump links (`ul.fee-jump`, ≥44 px pills) to `#fees-<stream>`. Tables without a repeat (KCA `Item / Amount`) stay plain. No JSON change: Thai gets the same from `content/th/working-holiday.json`.
- Anchors inside a page with a sticky header need `scroll-margin-top` (72 px here) on the target row, or the heading lands under the header.
- A grouped table in the 690 px content column overflowed on desktop because `.fees td` is `nowrap`; grouped tables set `td { white-space: normal }` and a `min-width` on the row header instead.
- Element screenshots with Playwright (`el.screenshot`) show the sticky header painted over the middle of a tall element — that is the screenshot, not the page. Check with a viewport screenshot after clicking a jump link, and read `scrollWidth` vs `clientWidth` of `.fees` to prove there is no sideways scroll.
- Test: every fee value from the JSON is still in the table (html-escaped), one heading per stream, one `amt` per row, EN + TH.

## A new school while comparison pages are live (2 Dec 2026, VIA Education)
- Trigger: a school mails a "Dear Valued Partner" price list to info@ (VIA, `support2@via.edu.au`, "Updated Price Lists & New Promotions for 2027 Intakes"). A partner mailing with the school's own fee file counts as "the school sent us its file". Check each run: `has:attachment newer_than:1d -in:sent (fee OR fees OR course OR brochure OR "price list" OR CRICOS)`.
- A one-page Canva PDF reads cleanly with `pdftotext -layout`; render it once (`pdftoppm -r 70 -png`) to check the columns (Canva tables can split one row over two text lines).
- **Comparison pages use `schools.APPROVED`, not `schools.SCHOOLS`.** In preview `SCHOOLS` includes unapproved schools, so a new school with a course on a live comparison page (VIA teaches BSB50420) would add a third row under an h1 that says "compare 2 schools", break the 2-school tests and put an unapproved school on a page that is already live. `compare_link(c, s=s)` also hides "Compare schools →" on an unapproved school's page. When the owner approves the school, update that spec's text ("3 schools") in the same PR.
- Onshore-only price list: keep the two usual columns (`Already in Australia` / `Applying from overseas`) and leave the overseas fee out, so the table shows "Ask us" / "ถามเรา". Put the promotion end date from the file ("valid until 31 March 2027") in `fee_note` + Thai (`31 มี.ค. 2027`); a test checks it.
- Totals = tuition total + materials (per-term materials × terms, e.g. A$50/term × 8 = A$400) + the enrolment fee. Write the sums out in a test (VIA Kitchen stream 25,200 + 2,300 + 200 = A$27,700).
- The same course code can appear on several rows (SIT60322 as Kitchen stream, F&B stream and the 52-week fast track): name each row by its stream, code + CRICOS stay the same. Nothing is keyed by code except `COMPARE`.
- Thai: add `SUMMARY_TH`, `INTAKES_TH`, `FEE_NOTE_TH` for the new slug, or `thai_more` stops the build on purpose.
