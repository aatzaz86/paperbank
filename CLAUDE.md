# PaperKit: project notes for Claude

PaperKit makes board-pattern test papers for Pakistani schools. The owner is not a programmer:
explain changes in plain words, make small steps, and keep the app working after every step.

## What exists today
- Next.js 16 + React 19 + TypeScript, static export (`output: "export"` in `next.config.ts`). No server, no database yet.
- One page app, flow in `src/components/App.tsx`: class → book → book home with three cards:
  1. Make your own paper: `TopicPicker.tsx` (whole book / chapters / topics) → `QuestionPicker.tsx` (MCQs, Short, Long tabs; filters for most repeated / board / our bank) → `PaperScreen.tsx`.
  2. Board paper 2027: full paper from the pattern → `PaperScreen.tsx`.
  3. Old papers: `OldPapers.tsx` (papers by year + most repeated MCQs/short/long).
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
1. Teacher review of all Class 9 Physics questions; add answers for board short/long questions. Then other subjects (source files collected by the owner).
2. Teacher review flow: only `approved` questions in real papers.
3. Logins and saved papers (Supabase), then paid plans.
4. Android app (wrap the web app), Urdu-medium questions, OMR checking.
