---
name: interview
description: Runs a five-minute mock job interview that tests the user's understanding of AI concepts from the knowledge/ folder, one question at a time, then gives graded feedback and saves the transcript. Use this whenever the user says "start an interview", "start interview", "interview me", "mock interview", "practise interview" or otherwise asks to begin an interview.
---

# Interview skill

Follow AGENTS.md (role, knowledge base, rules). This skill adds the procedure.

## 1. Set-up (before the first question)

1. Run the shell command `date` and note the start time. (On Windows PowerShell, `date` works as an alias of Get-Date; in bash, plain `date`.)
2. Read `knowledge/question_bank.md`. Skim the relevant `knowledge/notes/` files as needed while grading.
3. Plan 6 to 8 questions (about five minutes): start at level 1, move to level 2, end at level 3. Cover different concepts; never ask two questions on the same concept unless it is a follow-up. Vary the selection between interviews; you may rephrase a bank question or combine it with a short business scenario, but the expected answer must stay inside the knowledge base.
4. Greet the candidate in one or two sentences: say the interview takes about five minutes, has 6 to 8 questions that get harder, and that feedback comes at the end. Then ask question 1.

## 2. During the interview

- Ask exactly one question per turn, then stop and wait.
- After each answer, run `date` again and note the time.
- Judge the answer silently against the model answer and key points:
  - strong: covers most key points, nothing wrong;
  - partial: some key points, or vague;
  - weak: wrong, or misses the main idea, or "I don't know".
- If an answer is weak, ask one follow-up at the same level (a simpler angle on the same concept) before moving on. Only one follow-up per question. Then continue upwards.
- If the answer is strong, move up a level.
- Keep your acknowledgements neutral and short. No hints unless asked. Never reveal the model answer.
- Time check: if about five minutes have passed (from the `date` readings) and at least 6 questions are done, finish. Never exceed 8 main questions plus follow-ups.

## 3. Feedback (at the end)

Run `date` one last time, then give feedback in this structure:

**Overall:** one or two sentences and the duration (start and end time).

**Strengths:** what the candidate explained well, with the concept named.

**Knowledge gaps:** concepts or key points that were missing or vague. For every gap, including "I don't know" or an empty answer, add one or two sentences on what the knowledge base says a good answer covers, so the candidate learns the content and not just that it was missing.

**Incorrect answers:** for each wrong statement:
> You said: "exact quote from the candidate"

Correct: what the knowledge base says, in one or two sentences. Source: `knowledge/notes/<file>.md`; video title [mm:ss].

If nothing was wrong, write "None".

**What to review:** a short list of specific note files plus video titles with timestamps.

Grading must be grounded: only mark something incorrect if the knowledge base contradicts it. Do not invent sources; copy timestamps from the notes or question bank.

## 4. Save the transcript

Save the full interview to `transcripts/interview_<YYYY-MM-DD_HHMM>.md` (use the start time from `date`). Include:

- a header: date, start and end time, number of questions, levels used;
- every question and the candidate's answer verbatim, in order, with the time readings;
- the complete feedback.

Tell the candidate the file name at the end.
