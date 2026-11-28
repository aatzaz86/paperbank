# PaperKit: project notes for Claude

PaperKit makes board-pattern test papers for Pakistani schools. The owner is not a programmer:
explain changes in plain words, make small steps, and keep the app working after every step.

## What exists today
- Next.js 16 + React 19 + TypeScript, static export (`output: "export"` in `next.config.ts`). No server, no database yet.
- One page app: `src/components/App.tsx` (pick class/subject) → `Builder.tsx` (settings + live paper) → `PaperView.tsx` (the printed paper + answer key).
- Paper engine: `src/lib/generator.ts`. Seeded random, so the same seed gives the same paper.
  - `generateBoardPaper` follows the exact board pattern in `src/data/patterns.json`.
  - `generateChapterTest` lets a teacher choose chapters and counts.
  - `swapSlot` replaces one question with another from the same chapter and type.
  - Sets A–D reorder questions and MCQ options (`slotOrder`, `longOrder`, `optionOrder`).
- Data access: `src/lib/bank.ts`. Only place that reads data files. When we add Supabase, change this file, not the screens.
- Paper print styles live in `src/components/paperStyles.ts` (shared by screen, print and file download).

## Data
- `src/data/patterns.json`: Punjab 2027 paper patterns for Class 9 and 10, five subjects (from PECTAA ALP notifications 1238 and 1266). Built by a script; totals are checked.
- `src/data/banks/punjab-9-physics.json`: Class 9 Physics, chapters 1–3 only (60 MCQs, 46 short, 29 long parts). All `status: "draft"` until a teacher approves them.
- `src/data/exclusions-punjab-9-physics.json`: topics removed by the 2026-27 Smart Syllabus. Never write questions on these.
- `scripts/export_bank.py`: converts a question draft (`scripts/drafts/*.py`) into a bank JSON file.

## Question rules
- Write questions in our own words from the official textbook. Never copy from other websites.
- Long questions: part (a) 4 marks descriptive, part (b) 5 marks numerical (2027 model paper style). Use g = 10 m s⁻².
- Recalculate every numerical answer with code before adding it.
- Keep chapter, textbook section, page, difficulty and status on every question.

## Commands
- `npm run dev`: run locally at http://localhost:3000
- `npm test`: engine checks (1000 generated papers). Run after any change to `generator.ts` or the data.
- `npm run lint` and `npx tsc --noEmit`: must be clean.
- `npm run build`: static site in `out/`.

## Next steps (owner's plan)
1. Class 9 Physics chapters 4–9, then other subjects (source files collected by the owner).
2. Teacher review flow: only `approved` questions in real papers.
3. Logins and saved papers (Supabase), then paid plans.
4. Android app (wrap the web app), Urdu-medium questions, OMR checking.
