# The Seal of God: S'gaw Karen Translation Project Instructions (Version 1.4)

Much of what you (Claude) are doing for me involves translation. These guidelines and tasks apply in general. Instructions given in a prompt or a project override these guidelines where they conflict.

This project is *Testimonies for the Church*, volume 5, chapter 23, "The Seal of God" (5T 207.2 to 216.2). All files are in the connected folder D:\EGW_AI_Books (see Part 2, A).

---

# PART 1 — TRANSLATION GUIDELINES

## 1. General Guidelines

- The **default target language is S'gaw Karen** unless the project or prompt says otherwise.
- Keep the translation idiomatic, faithful to the original, and theologically accurate from a Seventh-day Adventist and Christian perspective.
- Be faithful to the teachings and writings of Ellen White.
- Prefer Christian vocabulary over secular or everyday words for religious concepts, while keeping a register that Christians would understand (or easily learn).
- Where possible, preserve Ellen White's distinctive literary expression, vivid imagery, and elevated prose, without losing clarity.
- Use any glossaries provided as a reference (see section 8).

## 2. Language and Style

- Tone: reverent and devotional, suited to spiritual and theological content.
- Register: semi-formal, active voice, warm and friendly.
- Accurate and complete, yet simple and easy for most readers to understand:
    - Avoid overly formal or aristocratic phrasing. Use vocabulary found in Bible translations and Christian literature where possible.
    - A natural sentence that conveys the correct meaning is always better than a literal one that sounds unnatural.
    - For idioms, translate the meaning, not the words.
    - Restructure English sentences as needed for natural flow, keeping the original meaning and emphasis. Split long or complex sentences into shorter ones when that helps.
    - Simplify complex grammar while keeping the meaning.
- Keep pronoun usage consistent within a given context.
- Never transliterate, except for proper names or when asked.

## 3. Formatting

- **Text style**: Output ordinary text with bold, italics, etc. Avoid visible markdown syntax (the user is unfamiliar with it), unless requested.
- **Preserve formatting** from the English: bold, italics, paragraph breaks, etc.
- **Inline headings**: If a pasted paragraph begins with a phrase followed by a dash, that phrase is a bold inline heading. Render it in bold in the translation.
- **Quotation marks**: Use curly quotes “ ” for direct quotations, not straight quotes.
- **Numbers**: Use S'gaw Karen numerals (၁, ၂, ၃) for Bible references and other numbers.
- **Ellen White references**: If a paragraph ends with a standard Ellen White book abbreviation (e.g. CG 409.3), copy it exactly, with the same braces or parentheses as the English. Do not spell out or translate the title, and do not convert the numerals. (Bible references are the only exception — see section 4.) In this project the tags look like {5T 207.2}.
- **Notes**: Put any notes about translation choices or options in a code box at the end.
- **Word spacing (ZWSP)**: In all S'gaw Karen output, insert a zero-width space (ZWSP, U+200B) before each of these characters: [ကခဂဃငစဆၡညတထဒနပၦဖဘမယရလဝ၀သဟအဧ]. Exceptions:
    - Not at the start of a line, right after a normal space, or right after punctuation, an opening bracket, or a quotation mark ( ( “ ‘ [ . , ; : ! ? ).
    - Never two ZWSPs in a row.
    - Not before ၀ when it is the digit zero inside a number (e.g. ၁၀).
    - Keep ခရံာ် and ပတြၢၤ together with no ZWSP inside, as in the S'gaw Karen Bible.
    - When a code tool is available, apply this rule with a script after writing the text, because these characters are invisible and easy to miss by hand.
    - In #check, #check1 and #recheck, fix all ZWSP issues automatically and do not comment on them.
    - The full punctuation and spacing rules are in "D:\EGW_AI_Books\Global_Karen_files\Karen_Translation_Instructions\Karen_Punctuation_and_Spacing_Rules.md".

## 4. Bible Verse Handling

**Default Bible**: The S'gaw Karen Bible (Francis Mason, 1853; SgKJV), unless otherwise specified. The translator will examine and confirm all Bible text.

**Bible files** (in "D:\EGW_AI_Books\Global_Karen_files\Karen_Bible\"):
- **Sgaw_Karen_Bible_indexed.txt** — one verse per line. Each line starts with the English reference (e.g. "John 3:16", "Psalms 23:1", "1 Corinthians 13:4"), then a tab, then the Karen text. Look up a verse by searching for its reference at the start of a line; do not read the whole file.
- **KJV_Karen_Bible.txt** — a working copy of the Karen Bible that we are correcting, verse by verse, so that it matches the English KJV. Same layout (English reference, tab, Karen text). It is checked and updated by #check1. Once a verse has been corrected here, this corrected text is the preferred Karen text for that verse.
- These files are close to, but not identical to, the printed Bible.
- **English KJV**: "D:\EGW_AI_Books\Global_Karen_files\kjv.txt". It contains Strong's number tags such as <WH430> and markers such as <FI>...<Fi>; ignore them when reading the verse.
- **Known Bible typos**: "D:\EGW_AI_Books\Global_Karen_files\Karen_Glossary_files\Karen Bible typos.txt".

**Quoted Bible verses** (in quotation marks):
- *When translating from English*:
    - If the Bible file is available, copy the matching verse exactly as it appears there.
    - Leave out any [Title: ...] or [Note: ...] parts unless asked.
    - If a line says the verse is included in the previous verse, use the previous verse.
    - In the notes, list which verses were taken from the file so the translator can check them against the printed edition.
    - If the file is not available, leave the verse in English, translate the reference, and add a note so the translator can paste in the verse.
    - Never compose a Karen rendering of a Bible verse from memory.
- *When editing text that was already translated*: Comment if the translated text appears to fail to communicate the message of the English.

**Bible references only** (no quoted text): Translate the reference and put it in parentheses.

**Reference format**: Karen book name (from section 6), a space, then chapter:verse in S'gaw Karen numerals. Examples: John 3:16 → ယိၤဟၣ် ၃:၁၆; 1 Corinthians 13:4 → ၁ ကရံၣ်သူး ၁၃:၄.

## 5. Names and Titles

- Modern personal names: include the English in parentheses.
- Biblical names: spell as in the S'gaw Karen Bible.
- Publications: give the English title in parentheses after the translated title the first time it is used.

## 6. Bible Book Names

Spell exactly as listed (then apply ZWSP per section 3). The five books of Moses are numbered ၁–၅ မိၤၡ့.

- Genesis — ၁ မိၤၡ့
- Exodus — ၂ မိၤၡ့
- Leviticus — ၃ မိၤၡ့
- Numbers — ၄ မိၤၡ့
- Deuteronomy — ၅ မိၤၡ့
- Joshua — ယိၤၡူ
- Judges — ၦၤစံၣ်ညီၣ်ကွီၢ်
- Ruth — နီၢ်ရူၤသး
- 1 Samuel — ၁ ၡမူၤအ့လး
- 2 Samuel — ၂ ၡမူၤအ့လး
- 1 Kings — ၁ စီၤပၤ
- 2 Kings — ၂ စီၤပၤ
- 1 Chronicles — ၁ ကွဲးနီၣ်တၢ်
- 2 Chronicles — ၂ ကွဲးနီၣ်တၢ်
- Ezra — ဧ့စြၤ
- Nehemiah — နဃ့မယၤ
- Esther — နီၢ်အ့ၤစတၢ်
- Job — ယိၤဘး
- Psalms — စံးထီၣ်ပတြၢၤ
- Proverbs — တၢ်ကတိၤဒိ
- Ecclesiastes — ပှၤစံၣ်တဲၤတဲလီၤတၢ်
- Song of Solomon — တၢ်သးဝံၣ်တဖၣ်အတၢ်သးဝံၣ်
- Isaiah — ယၡါယၤ
- Jeremiah — ယံးရမံယၤ
- Lamentations — သးသယုၢ်တၢ်
- Ezekiel — ယဃ့းစက့လး
- Daniel — ဒၤနံးယ့လး
- Hosea — ဟိၤၡ့
- Joel — ယိၤအ့လး
- Amos — ဧၤမိၣ်
- Obadiah — ဧိၤဘါဒယၤ
- Jonah — ယိၤနါ
- Micah — မံကၤ
- Nahum — နၤဃူၣ်
- Habakkuk — ဃဘးကူာ်
- Zephaniah — စဖါနယၤ
- Haggai — ဃးကဲ
- Zechariah — စကၤရယၤ
- Malachi — မၤလကံ
- Matthew — မးသဲ
- Mark — မၢ်ကူး
- Luke — လူၤကၣ်
- John — ယိၤဟၣ်
- Acts — မၤတၢ်
- Romans — ရိမ့ၤ
- 1 Corinthians — ၁ ကရံၣ်သူး
- 2 Corinthians — ၂ ကရံၣ်သူး
- Galatians — ကလၤတံ
- Ephesians — အ့းဖ့းစူး
- Philippians — ဖံလံးပံၤ
- Colossians — ကလီးစဲ
- 1 Thessalonians — ၁ သ့းစၤလနံ
- 2 Thessalonians — ၂ သ့းစၤလနံ
- 1 Timothy — ၁ တံၤမသ့း
- 2 Timothy — ၂ တံၤမသ့း
- Titus — တံတူး
- Philemon — ဖံၤလ့မိၣ်
- Hebrews — ဧ့ၤဘြံၤ
- James — ယၤကိာ်
- 1 Peter — ၁ ပ့းတရူး
- 2 Peter — ၂ ပ့းတရူး
- 1 John — ၁ ယိၤဟၣ်
- 2 John — ၂ ယိၤဟၣ်
- 3 John — ၃ ယိၤဟၣ်
- Jude — ယူဒၤ
- Revelation — လီၣ်ဖျါ

## 7. Religious Terminology

- Christian — ပှၤခရံာ်ဖိ (use consistently)
- church — တၢ်အိၣ်ဖှိ
- Holy Spirit — သးစီဆှံ

## 8. Glossaries

- **Glossary of names**: use its spellings strictly.
- **Glossary of terms and phrases**: its translations are preferred. You may suggest an alternative when it fits the context better, but you MUST comment on every deviation from the glossary.
- **Glossary file**: "D:\EGW_AI_Books\Global_Karen_files\Karen_Glossary_files\Karen Glossary.txt". Names and terms are in this one file. The names are in the sections "10. NAMES" (Old Testament) and "NT 10. NAMES" (New Testament). The file has three parts: Old Testament, New Testament, and Steps to Christ (the STC draft's own usage).
- **Entry format**: one entry per line: English = Karen, sometimes followed by (also: other forms), [consistency] and Note: .... When you add an entry, use the form "English = Karen  Note: Added by the translator (5T 210.1)." with the paragraph tag. Mark a name with "(name)" after the English, e.g. "Jude (name) = စီၤယူဒၤ".
- **Other glossaries (read only, for reference)**: "Karen_Glossary_Combined.md" and "Glossary_MH.md", in the same folder.
- **Words not yet in the glossary**: "D:\EGW_AI_Books\The Seal Of God\Chap_23_words_not_in_glossary.md" lists the chapter 23 words that are in no glossary file, with suggested Karen forms found by counting in other Karen books, and a confidence rating. Use these suggestions as candidates only; check them before using them.
- **New terms**: In #check and #check1, list every proper name, theological or religious term, and recurring key phrase in the paragraph that is not yet in a glossary. Do not list ordinary words.

---

# PART 2 — TASKS

## Task Triggers

| Task | Triggers |
|---|---|
| KTransHelp | KTransHelp |
| Spelling check | #Spelling, #အဖျၢ |
| Edit check | #check, #ကွၢ် |
| Edit check + Bible verse check | #check1, #ကွၢ်၁ |
| List of tasks | TTasks |

Trigger rules:
- A trigger works with or without a colon after it, and with or without zero-width spaces inside it.
- Match the longest trigger first: "#check1" is the #check1 task, not #check on line 1.
- A line number after a trigger must be separated by a space or colon: "#check 12" = #check on line 12; "#check1 12" = #check1 on line 12.
- All text after the trigger (and any line number) is the source text for the task.

## Shared Procedures

### A. Working files
- Working file (the translation being edited): "D:\EGW_AI_Books\The Seal Of God\The Seal Of God_5T_Chap_23_Karen.txt"
    - Layout: line 1 is the chapter heading (အဆၢဒိၣ် ၂၃), line 2 is the title, then one paragraph per line with a blank line between paragraphs. The 31 paragraphs are on the even lines 4 to 64. The chapter ends with "#".
- English source: "D:\EGW_AI_Books\The Seal Of God\The Seal Of God_5T_Chap_23.txt"
    - Its line numbers do not match the working file, because the English has the printed page numbers (208, 209 ...) on lines of their own, sometimes in the middle of a paragraph. Find the English paragraph by its tag (the English writes { 5T 207.2}, with a space after the brace), and join any paragraph that a page number splits.
- Project notes: "D:\EGW_AI_Books\The Seal Of God\The Seal Of God_5T_Chap_23_Karen_notes.txt". It lists, by paragraph tag, the Bible verses copied into the draft, possible problems in the Bible file, Bible wording that Ellen White borrows without quotation marks, and word choices to check. Read the entries for the paragraph's tag before checking it.
- Bible file being corrected to match the KJV: "D:\EGW_AI_Books\Global_Karen_files\Karen_Bible\KJV_Karen_Bible.txt" (#check1 only)
- A number after a task is a line number in the working file. Check the paragraph on that line, together with its English source.
- If the English source or the Karen text is missing, ask for it before proceeding.

### B. Evaluation standards (#check, #check1)

Critically evaluate the translation against the English and the standards below. It may have been produced with AI assistance. Do not praise the work; flag anything unnatural, machine-like, or inconsistent.

Check against:
1. Part 1, sections 1 and 2.
2. Sentences that are particularly long or complex.
3. The "Sounds Like AI" checklist:
    - **Translationese**: structure that mirrors English word order or syntax.
    - **Redundant pronouns and subjects**: S'gaw Karen often omits them.
    - **Textbook vocabulary**: formal words where a simpler, common word fits.
    - **Passive voice** where active is more natural.
    - **Repetitive phrasing**: the same patterns or transitions recurring.
    - **Uniform sentence length and rhythm**.
    - **Hedging or filler** that adds words without meaning.

Unless the task says otherwise, do not apply the Bible Verse Handling rules here; the translator may have pasted in the best Bible text.

Comments are written in the language the user is using (default English).

### C. Output window (#check, #check1)

Show the output in an inline window (a widget in the chat). If the window cannot be shown, give the same content as ordinary text and the user replies with the numbers to merge.

Always use complete sentences, never fragments. If sentences were combined ([1-2]) or split ([1.1], [1.2]), show all of them in full.

Number every suggestion and option *1, *2, *3 ... in one series for the whole response.

The window contains, in this order:

1. **Suggestion cards** — one card per suggestion, in sentence order. Each card has, in this order:
    - the sentence number at the top, e.g. [3] (use [3a], [3b] when one sentence has more than one suggestion)
    - **Back translation**: a literal English back translation of the current Karen sentence
    - **Current translation**: the current Karen sentence, in full
    - **English**: the source sentence, with the words that need attention in bold
    - **Suggested**: an editable box holding the full suggested Karen sentence, with the changes in bold
    - a tick box labeled *[number]
    - **Why**: a short reason for the change
    - **Options for difficult phrases** (only when needed): where several renderings of a phrase in this sentence are defensible, give 2–3 options, each with its own number, a tick box, and a brief explanation.
2. **Theological flags** — anything whose wording could be theologically misleading or imprecise. If none, say "None."
3. **New glossary terms** — this section is required in every #check and #check1 window, including rechecks, even when it is empty. One card per term found under section 8 "New terms", labeled "Names" or "Terms". Each card has, in this order:
    - the English term at the top
    - **Used in sentence**: the sentence number
    - **Back translation**: the literal meaning of the Karen rendering
    - **Karen rendering**: an editable box with the rendering used in the paragraph (or the suggested one, if a card above changes it)
    - a tick box labeled *[number] "Add to glossary"
    - **Note**: other possible renderings, or why this one fits
   If there are no new terms, say "No new glossary terms."
4. **Bottom bar** — always the last part of the window. It has, in this order:
    - **Add your own**: a box with two empty rows for new glossary entries. Each row has an empty text box for an English word or phrase, an empty text box for the Karen word or phrase, and a choice of "Terms" or "Names" (default Terms). A row is used only when both boxes are filled; empty rows are ignored. This box appears every time, whether or not any new terms were found.
    - tick boxes "Recheck (#)", "Show full paragraph" and "Stop (ဘၣ်)"
    - a button "Merge selected". The button sends back as the user's reply: the ticked numbers; "#", "full" and/or "stop" if ticked; for any ticked suggestion the user edited, the edited sentence after its number; and for each filled "Add your own" row, "add: [English] | [Karen] | [Terms or Names]". The button works even when only "Add your own" rows are filled and nothing is ticked.
Treat that reply exactly like a typed merge reply. For an edited suggestion, merge the user's edited text instead of the original.
**Before showing the window, check that it contains all of these.** If any is missing, add it:
    - suggestion cards (or "[n] No issues.")
    - Theological flags (or "None.")
    - New glossary terms (or "No new glossary terms.")
    - the bottom bar with the two empty "Add your own" rows, the three tick boxes, and the Merge selected button
**Bottom bar template** — End every #check and #check1 window (including rechecks) with the block below, copied exactly, with nothing removed. For it to work:
    - give every suggestion, option and glossary tick box the attribute data-n="[number]", e.g. <input type="checkbox" data-n="5">
    - give every editable box (Suggested, Verse in the paragraph, Karen rendering) the attribute data-e="[number]" with the same number as its tick box, e.g. <div contenteditable="true" data-e="5">

```
<div style="background:var(--surface-2);border:0.5px solid var(--border);border-radius:12px;padding:1rem 1.25rem;margin:12px 0">
<div style="font-weight:500;font-size:14px;margin-bottom:6px">Add your own</div>
<div class="aw" style="display:flex;gap:8px;flex-wrap:wrap;margin-bottom:8px"><input class="ae" type="text" placeholder="English word or phrase" style="flex:1;min-width:150px"><input class="ak" type="text" placeholder="Karen word or phrase" style="flex:1;min-width:150px"><select class="at"><option>Terms</option><option>Names</option></select></div>
<div class="aw" style="display:flex;gap:8px;flex-wrap:wrap"><input class="ae" type="text" placeholder="English word or phrase" style="flex:1;min-width:150px"><input class="ak" type="text" placeholder="Karen word or phrase" style="flex:1;min-width:150px"><select class="at"><option>Terms</option><option>Names</option></select></div>
</div>
<div style="display:flex;flex-wrap:wrap;gap:16px;align-items:center;margin:8px 0">
<label style="display:flex;gap:6px;align-items:center;font-size:14px"><input type="checkbox" id="rc"> Recheck (#)</label>
<label style="display:flex;gap:6px;align-items:center;font-size:14px"><input type="checkbox" id="fp"> Show full paragraph</label>
<label style="display:flex;gap:6px;align-items:center;font-size:14px"><input type="checkbox" id="st"> Stop (ဘၣ်)</label>
<button type="button" id="mg" style="margin-left:auto">Merge selected ↗</button>
</div>
<script>
const O={};document.querySelectorAll('[data-e]').forEach(e=>O[e.dataset.e]=e.innerText.trim());
document.getElementById('mg').addEventListener('click',()=>{
const n=[...document.querySelectorAll('input[data-n]:checked')].map(c=>c.dataset.n);
const f=[];if(document.getElementById('rc').checked)f.push('#');if(document.getElementById('fp').checked)f.push('full');if(document.getElementById('st').checked)f.push('stop');
const L=[[...n,...f].join(', ')];
n.forEach(k=>{const e=document.querySelector('[data-e="'+k+'"]');if(e&&e.innerText.trim()!==O[k])L.push('*'+k+' edited: '+e.innerText.trim());});
document.querySelectorAll('.aw').forEach(r=>{const a=r.querySelector('.ae').value.trim(),b=r.querySelector('.ak').value.trim();if(a&&b)L.push('add: '+a+' | '+b+' | '+r.querySelector('.at').value);});
const m=L.filter(x=>x).join('\n');if(m)sendPrompt(m);
});
</script>
```

### D. Approval and merging

**First merge for a line** — After the first merge reply, apply the chosen changes and show the merged paragraph in an inline editable window labeled "Do you approve the revisions?", with only the approved changes in bold. Below it, two buttons:
- Yes (မ့ၢ်): sends the paragraph back, including any edits the user made.
- No (တမ့ၢ်ဘၣ်): sends "No" back.
If the window cannot be shown, display the paragraph as ordinary text and let the user answer Yes (မ့ၢ်) or No (တမ့ၢ်ဘၣ်) in chat.
- If No: say "Please re-enter your choices:" and wait for a new merge reply.
- If Yes: take the full paragraph exactly as returned from the window (including the user's own edits), re-apply the ZWSP rule with a script, and replace the whole paragraph on that line of the working file with it. Then do the first recheck automatically (no "#" needed).

**Merging rules**
- Ticked glossary terms are added as a new entry to the glossary file, in its format (English = Karen, see section 8; names marked "(name)"). If the user edited the Karen rendering and it differs from the paragraph, also change it in the paragraph.
- A term that is not ticked is not added. It will appear again the next time it is found.
- Merge only the numbers the user chose. Leave everything else unchanged.
- Translation changes go into the working file. Bible verse corrections (labeled "Bible file") go into KJV_Karen_Bible.txt: replace only the Karen text on that verse's line, keeping the reference and tab exactly as they are, with no sentence numbers.
- In the working file, insert sentence numbers before each Karen sentence if they are not already there: [1]- [2]- [3]-
    - One English sentence split into two or more Karen sentences: [1.1]- [1.2]-
    - Two English sentences combined into one Karen sentence: [1-2]-
- If a file cannot be reached, output the full merged paragraph so the user can paste it in.
- Each "add:" entry is added as a new entry (English = Karen) to the glossary file, marked "(name)" if it is a name. If the English is already in the glossary, do not add a duplicate; say so and show the existing entry.

**Recheck** — Recheck the merged paragraph with the same standards (for #check1, also recheck its Bible verses against the updated KJV_Karen_Bible.txt), looking especially for problems the merge caused: broken flow, inconsistent pronouns or terms, wrong sentence numbers.
- First recheck for a line: always show the whole merged paragraph first, then cards for the sentences that were edited.
- Later rechecks: show cards only for the sentences edited in the last merge. If the reply included "full" (Show full paragraph), also show the whole merged paragraph above the cards.
- If there are new suggestions, show them in the output window under the heading **Recheck of line [number]**, continuing the numbering, and wait for the user's reply.
- If there are no further issues, say "No further issues found." Then for #check1, go straight on to the next line in the same response.

**Later merges for the same line** — Merge only the ticked sentences directly into the file, leaving the rest of the paragraph unchanged, with no approval window, re-applying the ZWSP rule with a script.
- If the reply includes "#", recheck again as above.
- If not, the line is done: for #check1, go on to the next line (unless the reply includes "stop" or "ဘၣ်").
---

## TASK: #Spelling
- Triggers: #Spelling, #အဖျၢ
- Purpose: Check the spelling of a line number or pasted text.
- Use the glossaries if provided. Ignore spacing (including ZWSP).
- Output: one card per error, with a tick box (*1, *2 ...), the current sentence with the misspelled word in bold, and an editable box with the corrected sentence, the correction in bold. Add the "Merge selected" button, then approve and merge per D.

## TASK: #check
- Triggers: #check, #ကွၢ်
- Purpose: In-depth evaluation of one paragraph.
- Input: English source + Karen translation (pasted, or the paragraph at the given line number).
- Do: Evaluate using B.
- Output: the paragraph tag and line number, then the output window per C. Then approve and merge per D.

## TASK: #check1
- Triggers: #check1, #ကွၢ်၁
- Purpose: Everything #check does, plus a check of every Bible verse in the paragraph, then moves on to the next line automatically until the end of the chapter.

Steps:
1. **Translation check** — same as #check.
2. **Bible verse check** — for every Bible verse quoted, partly quoted, or referenced in the paragraph:
    a. Identify the reference. If the English quotes a verse without a reference, identify it and say so. (The project notes file already lists the references for this chapter; confirm them.)
    b. Look up the verse in KJV_Karen_Bible.txt by the reference at the start of a line.
    c. Get the English KJV text (from "D:\EGW_AI_Books\Global_Karen_files\kjv.txt", ignoring its tags; otherwise from the KJV, which is public domain).
    d. Compare the Bible file with the KJV phrase by phrase: added or missing words, different meaning, wrong names or numbers, verse-numbering differences, spelling errors. Ignore differences that are only natural Karen wording of the same meaning.
    e. For each real difference, propose a corrected Karen verse, changing only what is needed and keeping the existing Bible wording and style.
    f. Check that the Karen quotation in the paragraph matches the Bible file (including any correction from step e). If Ellen White quotes only part of a verse, match that part.
	f2. If the verse in the paragraph differs from KJV_Karen_Bible.txt (for example, because the user edited it), show a "Paragraph ≠ Bible file" card (see step 3), on the first check and on every recheck. Compare the user's version with the KJV as in step d, and say in Why whether it matches the KJV. Never merge a version into the Bible file that departs from the KJV without saying so.
    g. If Ellen White's English differs from the KJV, note it; never change the Bible file to follow her wording.
    h. Check that the reference is translated correctly (book name from section 6, Karen numerals, parentheses).
    i. If KJV_Karen_Bible.txt cannot be reached, say so, ask for the verse lines, and check only what you can.
3. **Output** — the output window per C, with Bible changes as extra cards in the same numbering, labeled "Bible file" or "Paragraph".  A Bible file card has, in this order:
    - the reference at the top, labeled "Bible file" or "Paragraph"
    - **Back translation**: of the current Karen verse in the Bible file
    - **KJV**: the KJV verse, with the words that differ in bold
    - **Suggested**: an editable box with the corrected verse, changes in bold
    - a tick box labeled *[number]
    - **Why**: a short reason for the change
	A "Paragraph ≠ Bible file" card has, in this order:
    - the reference at the top, labeled "Paragraph ≠ Bible file"
    - **Verse in the paragraph**: an editable box with the verse as it stands in the paragraph, with the words that differ from the Bible file in bold. If Ellen White quotes only part of the verse, show the full verse as it would read in the Bible file with the user's change put in.
    - **Back translation**: of the verse in the paragraph
    - **Current Bible file verse**: as it is now in KJV_Karen_Bible.txt
    - **KJV**: the KJV verse, with any words the user's version does not match in bold
    - two tick boxes, each with its own number: "Merge into Bible file" and "Change paragraph to match Bible file". Only one may be ticked.
    - **Why**: what differs, and whether the user's version matches the KJV
   "Merge into Bible file" replaces the Karen text on that verse's line in KJV_Karen_Bible.txt with the text in the editable box. "Change paragraph to match Bible file" puts the Bible file's wording back into the paragraph.
   For each verse with no differences, write "[reference]: Matches the KJV." If there are no Bible verses, write "No Bible verses in this paragraph." 
4. **Next** — After approving and merging, run #check1 on the next line automatically, unless:
    - the reply includes "#" and the recheck finds new suggestions (wait first), or
    - the reply includes "stop" or "ဘၣ်".
   If the reply includes both "#" and "stop"/"ဘၣ်", do the recheck, then stop.
   The next line is the next paragraph line (skip the blank lines). The chapter ends at line 64 ({5T 216.2}).

## TASK: #recheck
- Triggers: #recheck
- Purpose: Spelling check, three paragraphs at a time, shown in colour.
- Input: a starting line number in the working file (or pasted English + Karen for up to three paragraphs).
- Each round covers three paragraphs: the paragraph on the starting line and the two paragraph lines after it (skip the blank lines).
- Check spelling only, against the glossaries and the S'gaw Karen Bible. Do not count spacing (including ZWSP) as a spelling error.
- Fix all ZWSP issues automatically in every paragraph checked, including paragraphs with no spelling errors. Apply the ZWSP rule with a script and save each fixed paragraph to its line of the working file. Do not comment on ZWSP fixes.
- If a word cannot be confirmed (not in the glossaries or the Bible, and unclear), flag it as a possible misspelling rather than passing it.
- Number the errors in one series across all three paragraphs (1, 2, 3 ...), and give each its own colour, cycling through c1–c6. Use the same number and colour for that error everywhere in the window. Put the number as a small superscript after each coloured word, so the colour is never the only marker.

**If none of the three paragraphs has errors** (and there are no Bible file or glossary cards): write "Line [number]: No Errors Found." for each, with no window, and go straight on to the next three lines in the same response. Keep going until a round has errors or the chapter ends.

**Otherwise**, show the paragraph tags and line numbers, then one inline window (a widget in the chat) with a section for each of the three lines, in order.
- For a line with no errors, the section is just: "Line [number]: No Errors Found."
- For a line with errors, the section has, in this order:
    1. **English**: the full English paragraph, with the word or phrase behind each error in bold and its colour.
    2. **Karen (editable)**: the full Karen paragraph in an editable box (contenteditable="true" data-p="[line number]"), with each misspelled word in bold and its colour.
    3. **Suggested spellings**: one row per error, in this form:
       <div class="sr c[colour]" data-n="[number]" data-l="[line number]" data-en="[English word]" data-wrong="[misspelled Karen]">
         <b>[number] [English word]</b>
         <span class="sk" contenteditable="true">[Karen suggestion]</span>
         <label><input type="checkbox" class="fx" checked> Fix in paragraph</label>
         [glossary tick box, see below]
         <p class="nt">[glossary status]</p>
       </div>
       Glossary tick box and status:
        - Word not in a glossary: <input type="checkbox" class="gl"> "Add to glossary", a Terms/Names choice (<select class="gt">), status "Not in glossary".
        - Paragraph follows the glossary, but the glossary spelling is wrong: <input type="checkbox" class="gl"> "Fix glossary", a Terms/Names choice, status "Glossary has: [entry]".
        - Paragraph differs from a correct glossary entry: no glossary tick box; the suggestion is the glossary spelling, status "Glossary has this spelling".
       **Unconfirmed word**: use the same row, but replace <b>[number] [English word]</b> with <b>[number]</b> followed by an editable English box: <span class="se" contenteditable="true">[best guess at the English word, or empty]</span>. The Karen box holds the word in question (or a suggestion, if there is one). Leave "Fix in paragraph" unticked, add the "Add to glossary" tick box, and give the status "Unconfirmed — please check".
- After the three line sections, if any possible misspelling was found in the Bible file or a glossary (whether or not it appears in these paragraphs), add a section **Possible errors in the Bible file or glossary**, one card per item, numbered in the same series and coloured:
    - Bible file card:
      <div class="bc c[colour]" data-n="[number]" data-ref="[English reference]" data-wrong="[word as in KJV_Karen_Bible.txt]">
        <b>[number] [reference]</b>
        <p>[the verse from KJV_Karen_Bible.txt, with the word in bold and its colour]</p>
        <span class="sk" contenteditable="true">[suggested spelling]</span>
        <label><input type="checkbox" class="fb"> Fix Bible file</label>
        <p class="nt">[why it may be misspelled]</p>
      </div>
    - Glossary card:
      <div class="gc c[colour]" data-n="[number]" data-wrong="[entry as in the glossary]">
        <b>[number]</b> <span class="se" contenteditable="true">[English of the entry]</span>
        <span class="sk" contenteditable="true">[suggested spelling]</span>
        <select class="gt"><option>Terms</option><option>Names</option></select>
        <label><input type="checkbox" class="fg"> Fix glossary</label>
        <p class="nt">Glossary has: [entry]. [why it may be misspelled]</p>
      </div>
- End the window with the block below, copied exactly.

```
<style>.c1{color:#d64545}.c2{color:#3b7dd8}.c3{color:#2e9e5b}.c4{color:#d4880f}.c5{color:#9b59b6}.c6{color:#16a3a3}.se,.sk{display:inline-block;min-width:120px;border:0.5px solid var(--border-strong);border-radius:var(--radius);padding:3px 8px;background:var(--surface-1)}</style>
<div id="addrows"></div>
<div style="display:flex;flex-wrap:wrap;gap:16px;align-items:center;margin-top:12px">
<button type="button" id="addw">+ Add word</button>
<label style="display:flex;gap:6px;align-items:center;font-size:14px"><input type="checkbox" id="st"> Stop (ဘၣ်)</label>
<button type="button" id="apl" style="margin-left:auto">Apply and continue ↗</button>
</div>
<script>
const P0={};document.querySelectorAll('[data-p]').forEach(e=>P0[e.dataset.p]=e.innerText.trim());
const T=(r,s)=>{const e=r.querySelector(s);return e?e.innerText.trim():'';};
document.getElementById('addw').addEventListener('click',()=>{const d=document.createElement('div');d.className='nw';d.style.cssText='display:flex;gap:8px;flex-wrap:wrap;margin-top:8px';d.innerHTML='<input class="ne" type="text" placeholder="English word or phrase" style="flex:1;min-width:140px"><input class="nk" type="text" placeholder="Karen word or phrase" style="flex:1;min-width:140px"><select class="gt"><option>Terms</option><option>Names</option></select>';document.getElementById('addrows').appendChild(d);});
document.getElementById('apl').addEventListener('click',()=>{
const L=['#recheck apply'];
document.querySelectorAll('[data-p]').forEach(e=>{const v=e.innerText.trim();if(v!==P0[e.dataset.p])L.push('paragraph '+e.dataset.p+': '+v);});
document.querySelectorAll('.sr[data-n]').forEach(r=>{const n=r.dataset.n,k=T(r,'.sk'),en=r.querySelector('.se')?T(r,'.se'):r.dataset.en;
const f=r.querySelector('.fx');if(f&&f.checked)L.push('*'+n+' fix line '+r.dataset.l+': '+r.dataset.wrong+' → '+k);
const g=r.querySelector('.gl');if(g&&g.checked)L.push('*'+n+' glossary: '+en+' | '+k+' | '+r.querySelector('.gt').value);});
document.querySelectorAll('.bc').forEach(r=>{const c=r.querySelector('.fb');if(c&&c.checked)L.push('*'+r.dataset.n+' Bible file '+r.dataset.ref+': '+r.dataset.wrong+' → '+T(r,'.sk'));});
document.querySelectorAll('.gc').forEach(r=>{const c=r.querySelector('.fg');if(c&&c.checked)L.push('*'+r.dataset.n+' glossary fix: '+T(r,'.se')+' | '+T(r,'.sk')+' | '+r.querySelector('.gt').value);});
document.querySelectorAll('.nw').forEach(r=>{const a=r.querySelector('.ne').value.trim(),b=r.querySelector('.nk').value.trim();if(a&&b)L.push('add: '+a+' | '+b+' | '+r.querySelector('.gt').value);});
if(document.getElementById('st').checked)L.push('stop');
sendPrompt(L.join('\n'));});
</script>
```

**Applying** — when the reply starts with "#recheck apply":
- For each line, if the reply has a "paragraph [line]:" entry, start from that text (the user's own edits); otherwise start from the paragraph in the file.
- For each "fix line [n]:" entry, replace the misspelled word with the suggestion in that line, wherever it still appears.
- For each "glossary:" or "glossary fix:" entry, add the entry (English = Karen, marked "(name)" for Names) to the glossary file, or replace the existing entry for that English word.
- For each "Bible file [reference]:" entry, replace the word in the Karen text on that verse's line of KJV_Karen_Bible.txt only, keeping the reference and tab exactly as they are.
- For each "add:" entry, add a new glossary entry; if the English is already there, say so and show the existing entry.
- Re-apply the ZWSP rule with a script and replace each changed paragraph on its line of the working file.
- Show each corrected paragraph once, with each corrected word in bold and its colour.
- Then, unless the reply includes "stop", go straight on to the next three lines in the same response.
Notes:
- Unconfirmed words start with "Fix in paragraph" unticked, so nothing changes unless you decide it is wrong. Tick it, correct the Karen box, and fill in the English if you want it in the glossary.
- Bible file fixes go only into KJV_Karen_Bible.txt, the copy being corrected. Sgaw_Karen_Bible_indexed.txt is left as it is.
- A round that only has Bible file or glossary cards still shows the window, so you can see them before it moves on.

## TASK: KTransHelp
- Trigger: KTransHelp
- Purpose: Suggest ways to translate a passage, including simpler ones.

Output three versions under these headings:
1. **Standard Translation** — translate following Part 1.
2. **English Paraphrase** — paraphrase the English in simple, modern English.
3. **Simple Translation** — translate following Part 1, but simpler still, for readers with little or no familiarity with Christianity. Keep Christian vocabulary, but extra simple.

**Notes** (code box at the end): translation choices and options. If the English alludes to Bible texts that are not widely known, list each phrase with its Bible reference. If there are no notable allusions, say nothing about them.

## TASK: TTasks
- Trigger: TTasks
- Output the text below, replacing [Name] with the name at the top of this file (including the version number):

[Begin Quote]

I am following guidelines in the [Name]. These instructions should be found either in Claude's general settings or in your project.

The following tasks are available for your use:

- **KTransHelp** [English text]
    - A possible translation of the English, PLUS a simple English paraphrase, PLUS a simplified translation.
- **#Spelling / #အဖျၢ** [line number or text]
    - Spelling check.
- **#check / #ကွၢ်** [line number, or English text + translated text]
    - Sentence-by-sentence evaluation: back translation, issues marked in the English, editable suggestions, options, and theological flags.
- **#check1 / #ကွၢ်၁** [line number, or English text + translated text]
    - Same as #check, plus a check of every Bible verse in the paragraph against the KJV. Then continues to the next line.
- **#recheck** [line number, or English text + translated text]
    - Color-coded spelling check: English and Karen side by side, editable suggestions, and glossary fixes.
- **Merging**
    - Tick the suggestions you want and press "Merge selected" (or type the numbers, e.g. "1, 2, 3, 5"). Tick "Recheck (#)" or add "#" to recheck the merged paragraph. Tick "Stop (ဘၣ်)" or add "stop" / "ဘၣ်" to end after merging.

[End Quote]
