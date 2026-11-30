# PaperKit: project notes for Claude

PaperKit makes board-pattern test papers for Pakistani schools. The owner is not a programmer:
explain changes in plain words (he writes in Roman Urdu; reply the same way), make small steps, and keep the app working after every step.
The owner is building a BRAND: every screen should look finished and trustworthy. No placeholder text on printed papers, no rough edges.

## What exists today
- Next.js 16 + React 19 + TypeScript, static export (`output: "export"` in `next.config.ts`). No server, no database yet.
- One page app, flow in `src/components/App.tsx`: class → book → book home with three cards:
  1. Make your own paper: `TopicPicker.tsx` (whole book / chapters / topics) → `QuestionPicker.tsx` (MCQs, Short, Long tabs; filters most repeated / board / textbook / selected) → `PaperScreen.tsx`.
     Long questions: the teacher builds each one from a part (a) and a part (b) of their choice (`LongPick` in `custom.ts`).
  2. Board paper 2027: full paper from the pattern; "Questions from" = Textbook / Mix / Past papers (most repeated first).
  3. Old papers: `OldPapers.tsx` (papers by year + most repeated). Any old paper can be printed as it was, or remixed (`remixOldPaper`): same layout and chapters, new 2027-syllabus questions.
- Owner's rules (do not undo):
  - Never strike out topics or questions outside the syllabus. Show the label "Not in 2027" (`NOT_2027`) next to them; the teacher may still pick them.
  - Paper heading: school name in English, Urdu name under it written automatically (`src/lib/urdu.ts`), optional, editable. The line under it = teacher's own paper title + subject + class (filled in). Never pre-fill a title like "Board Paper 2025".
  - Number boxes use `NumberBox.tsx` (free typing + − / + buttons). Plain number inputs that clamp on every key were a bug.
  - No two near-identical questions in one generated paper (`similar` in `catalog.ts`).
- `PaperScreen.tsx` = sidebar (school details, sets, answer key) + `PaperView.tsx` (printed paper + key).
- `src/lib/catalog.ts` joins bank + topics + old papers into one list of `QItem`s (`poolFor`, `mostRepeated`).
- `src/lib/custom.ts` builds the teacher's own paper and turns an old paper into a printable paper.
- Paper engine: `src/lib/generator.ts`. Seeded random, so the same seed gives the same paper.
  - `generateBoardPaper` follows the exact board pattern in `src/data/patterns.json`.
  - `swapSlot` replaces one question with another from the same chapter and type.
  - Sets A–D reorder questions and MCQ options (`slotOrder`, `longOrder`, `optionOrder`).
- Data access: `src/lib/bank.ts`. Only place that reads data files. When we add Supabase, change this file, not the screens.
- Paper print styles live in `src/components/paperStyles.ts` (shared by screen, print and file download).

## Data
- `src/data/patterns.json`: Punjab 2027 paper patterns for Class 9 and 10, five subjects (from PECTAA ALP notifications 1238 and 1266). Built by a script; totals are checked.
- `src/data/banks/punjab-9-physics.json`: Class 9 Physics, whole book, chapters 1–9 (136 MCQs, 109 short, 86 long parts). All `status: "draft"` until a teacher approves them.
- `src/data/topics-punjab-9-physics.json`: 89 textbook topics; 27 marked removed by the Smart Syllabus (built by `scripts/build_topics.py`).
- `src/data/oldpapers-punjab-9-physics.json`: 8 past board papers 2022–2025 (336 items). These papers use the OLD textbook, so each question is tagged `st`: cur (in today's syllabus), rem (removed topic) or old (not in new book). Only `cur` questions appear in pickers by default. `key` groups the same concept so repeats can be counted; `asked` = number of papers.
- Chemistry 9 (new curriculum book, 2025-26 English medium edition; printed page = PDF page − 4): `banks/punjab-9-chemistry.json` (161 MCQs, 145 short, 54 long parts; long (a) = 5 marks, (b) = 4 marks), `topics-punjab-9-chemistry.json` (65 topics, 14 removed; "2.3R"/"5.3R" are the removed parts of 2.3 and 5.3, shown with `label`), `oldpapers-punjab-9-chemistry.json` (8 papers 2022–2025, old book). Chapters 12 and 13 are deleted for 2027.
- Biology 9 (new curriculum book, 2025-26 English medium; printed page = PDF page): `banks/punjab-9-biology.json` (153 MCQs, 153 short, 50 long parts; (a) 5, (b) 4 marks), `topics-punjab-9-biology.json` (60 topics, 13 removed; chapter 11 Biostatistics deleted), `oldpapers-punjab-9-biology.json` (8 papers 2022–2025, old book; long marks as printed, some years (a) 4 + (b) 5). Reused board long parts take the current marks for their part (`partMarks` in `catalog.ts`). Drafts: `biology9_ch1_5.py`, `biology9_ch6_10.py`, `oldpapers_b9.py`. The new book's levels of organization stop at the organism (no population/community).
- Paper language English / Urdu / Both: Urdu text lives in `src/data/urdu/punjab-9-<subject>.json` (English text -> Urdu; ⟨ ⟩ marks formulas, symbols and English names that read left-to-right). Add Urdu for new questions with `python3 scripts/urdu_todo.py <subject> list|merge|stats`; `npm test` fails if any question or option has no Urdu. Urdu terms follow the PCTB Urdu-medium books; teacher review still needed.
- Print, Save PDF (browser draws the paper with html2canvas-pro, cut into pages between questions, jsPDF) and Save Word (`docx`, built from the paper data, Urdu font Jameel Noori Nastaleeq). Page setup: A4/Letter/Legal, margins, text size (`src/lib/pageSetup.ts`). In the Claude preview printing is blocked, so Print tells the teacher to use Save PDF. Paper fonts (Tinos, Noto Nastaliq Urdu) are bundled with @fontsource.
- Mathematics 9 (new curriculum book, 2025-26 English medium; 75 marks; chapter 8 Logic removed): `banks/punjab-9-mathematics.json` (123 MCQs, 122 short, 63 long parts; (a) 4 + (b) 4; every chapter has both parts so chapter tests work; sub-parts inside a long part are written (i)(ii), see `roman_subparts`), `topics-punjab-9-mathematics.json` (52 topics, 14 removed), `oldpapers-punjab-9-mathematics.json` (8 papers 2022–2025, Lahore/Gujranwala, old book: any 6 of 9 short, Q5–Q8 (a)+(b), Q9 a whole theorem with OR; attempt 3, Q9 compulsory; 2022 smart syllabus any 2; 2022-G1 MCQs 2–3 unreadable and left out). Old-book topics (matrices, complex numbers, congruence/area theorems, Pythagoras, factor theorem, identities) are `old`. Whole long questions get id `…-9L` and are remixed as (a)+(b). The 2027 pattern has two choice groups (any 2 of Q5–Q7, any 1 of Q8–Q9); sets B/C shuffle long questions only inside a group. Numeric answers are checked by `scripts/check_math9.py`. Drafts: `math9_ch1_6.py`, `math9_ch7_13.py`, `oldpapers_m9.py`.
- Computer Science & Entrepreneurship 9 (subject key `computer`; PCTB revised 2026-27 edition, printed page = PDF page − 3; 50 marks): pattern from PECTAA ALP 1255 (10 MCQs; Q2–Q4 any 4 of 6 short; Q5 unit 1, Q6 unit 3, Q7 unit 6 or 9, attempt 2). The board asks one 8-mark question per unit; we print it as (a) 4 + (b) 4 from the SAME chapter (pattern rule "same chapter", handled in `generateBoardPaper`; remix keeps both parts in the old question's chapter). Unit 2 is removed completely; also number systems/data representation/binary arithmetic (1.4–1.6), LARP and debugging (4.6–4.7), CSS and JavaScript (5.6–5.7), IPR (8.4). `banks/punjab-9-computer.json` (186 MCQs, 170 short, 70 long parts), `topics-punjab-9-computer.json` (57 topics, 12 removed), `oldpapers-punjab-9-computer.json`: ONLY 2026 (Lahore Group I code 5835, Group II code 5836), because the book changed completely in 2025-26 (owner's rule: no older computer papers). The 2026 papers were typed from the printed papers; long questions there are whole 8-mark questions. Drafts: `computer9_ch1_4.py`, `computer9_ch5_9.py`, `oldpapers_cs9.py`; topics: `scripts/build_topics_cs9.py`.
- Physics 10 (new curriculum book "Physics 10 EM 2026-27", image-only PDF, OCR'd with tesseract; printed page = PDF page − 3; chapters 10–21; 60 marks; long (a) 4 descriptive + (b) 5 numerical): `banks/punjab-10-physics.json` (171 MCQs, 176 short, 112 long parts), `topics-punjab-10-physics.json` (78 topics, 36 removed by ALP 2026-27; "14.2R" = the removed critical angle/prism part of 14.2), `oldpapers-punjab-10-physics.json` (8 Lahore papers 2022–2025, old book; SHM, capacitors, thermionic emission, CRO, ICT etc. are `old`; four board MCQs with unreadable answers have no `a`), `urdu/punjab-10-physics.json`. Drafts: `physics10_ch10_15.py`, `physics10_ch16_21.py`, `oldpapers_p10.py`; topics: `scripts/build_topics_p10.py`. Class 10 entries in `export_bank.py`/`urdu_todo.py` are named `physics10` etc. (`cls: 10`). Tests take the class in their subject tuples.
- Chemistry 10 (book "Chemistry 10, PECTAA 2026-27 English medium", 13 chapter PDFs from ilmkidunya, image-only, OCR'd with tesseract; chapters 14–26; 60 marks; long (a) 5 + (b) 4, Q5 = ch14/15, Q6 = ch20/22, Q7 = ch23/25, attempt 2; chapter 25 has no MCQ in the pattern): `banks/punjab-10-chemistry.json` (304 MCQs, 249 short, 85 long parts; formulas use Unicode subscripts), `topics-punjab-10-chemistry.json` (96 topics, 38 removed; x.0 = chapter introduction; "18.5R"/"21.6R" = removed parts of 18.5/21.6), `oldpapers-punjab-10-chemistry.json` (8 Lahore papers 2022–2025, old book: equilibrium, acids/bases, atmosphere, hard water, Solvay, metallurgy etc. are `old`; unsolved scans, so a few MCQs without a sure answer have no `a`), `urdu/punjab-10-chemistry.json`. Drafts: `chemistry10_ch14_19.py`, `chemistry10_ch20_26.py`, `oldpapers_c10.py`; topics: `scripts/build_topics_c10.py`. Every chapter has at least two (a) and two (b) long parts so chapter tests work.
- Pakistan Studies 10 (book PCTB "Mutalia-e-Pakistan 10", Urdu medium only, read from page images; chapters 1, 2, 3, 5, 6, 8 — ALP 1266 deletes ch 4 and 7 whole; 100 marks, 3 hours: 20 MCQs, short Q2 12/8 (ch2, ch6), Q3 12/8 (ch5, ch8), Q4 13/9 (ch1, ch3), Q5–Q9 one whole 10-mark question each (ch1, ch2, ch3, ch5, ch6 or 8), attempt 3). Short and long questions are ONLY the book's exercise questions (pairing scheme rule), so SHORT/LONG drafts hold exactly the exercise questions in book order; MCQs come from the whole chapter. Long questions are whole questions stored as part "a" (10 marks) with no part "b": the engine treats a bank with no (b) as "whole long questions" (catalog maps old long parts to "a", remix does not split, QuestionPicker hides parts, tests pair nothing). Uneven short sections: `CustomOptions.shortGroups`, set by `testSetupFor('full')`; chapter/half tests use groups of 8 (attempt 5) because ch 6 has only 10 exercise shorts. Files: `banks/punjab-10-pakstudies.json` (271 MCQs, 80 short, 32 long), `topics-punjab-10-pakstudies.json` (sec codes are ours, the book has none), `oldpapers-punjab-10-pakstudies.json` (EMPTY: old Lahore papers were from the old book; couldn't be downloaded — Old papers card and Board/Mix toggles hide when a subject has no papers), `urdu/punjab-10-pakstudies.json` (1000 strings, exercise questions follow the book's Urdu wording). Drafts: `pakstudies10_ch1_3.py`, `pakstudies10_ch5_8.py`, `oldpapers_ps10.py`; topics: `scripts/build_topics_ps10.py`.
- Make a test (`TestSetup.tsx`, `pickTest` in `custom.ts`): chapter-wise (~27 marks), half book (50), full book (60). Questions spread round-robin over chapters; (a)/(b) from different chapters when possible.
- Drafts: `scripts/drafts/chemistry9_ch1_4.py`, `chemistry9_ch5_11.py`, `oldpapers_c9.py`. Export all subjects with `python3 scripts/export_bank.py` (or one: `... chemistry`).
- Board MCQs printed with no correct option are stored without `a` and never reused in new papers.
- Old papers: short questions are "any 5 of 8 at 2 marks" unless the paper sets `shortAttempt`/`shortMarks` (physics 2022: any 4, 2.5 marks).
- Board short/long questions have no answers yet (answer key says so).
- `src/data/exclusions-punjab-9-physics.json`: topics removed by the 2026-27 Smart Syllabus. Never write questions on these.
- `scripts/export_bank.py`: converts question drafts (`scripts/drafts/physics9_*.py`, `oldpapers_p9.py`) into the JSON files. MCQ options are shuffled with a fixed seed.

## Question rules
- Write questions in our own words from the official textbook. Never copy from other websites.
- Long questions: part (a) 4 marks descriptive, part (b) 5 marks numerical (2027 model paper style). Use g = 10 m s⁻².
- Recalculate every numerical answer with code before adding it.
- Keep chapter, textbook section, page, difficulty and status on every question.

## Commands
- `npm run dev`: run locally at http://localhost:3000
- `npm test`: engine checks (1000 generated papers) + flow checks (topics, custom paper, old papers). Run after any change to `src/lib` or the data.
- `npm run lint` and `npx tsc --noEmit`: must be clean.
- `npm run build`: static site in `out/`.

## Next steps (owner's plan)
1. Teacher review of Class 9 Physics, Chemistry, Biology, Maths and Computer questions; add answers for board short/long questions. Then English (needs translation/letter/essay sections in the engine) and the rest of Class 10 (Biology and Maths next; English later; Pakistan Studies old papers if wanted).
2. Teacher review flow: only `approved` questions in real papers.
3. Logins and saved papers (Supabase), then paid plans.
4. Android app (wrap the web app), Urdu-medium questions, OMR checking.
