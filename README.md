# AI job interview simulator (project version)

A local mock interview for an entry-level business position involving AI. It runs inside an AI coding agent (Claude Code, or any tool that reads `AGENTS.md` and agent skills), asks one question at a time from basic to hard, and ends with feedback on strengths, knowledge gaps and incorrect answers, with sources to review. The knowledge base is the course material: Andrej Karpathy's "Deep Dive into LLMs like ChatGPT", 24 IBM Technology videos and the Anthropic Academy course "AI Capabilities and Limitations".

## Start an interview

1. Open Claude Code in this folder: `cd interview-project` then `claude`.
2. Type: **start an interview** (or "interview me").
3. Answer each question. After about five minutes (6 to 8 questions) you get feedback, and the transcript is saved to `transcripts/interview_<YYYY-MM-DD_HHMM>.md`.

`CLAUDE.md` imports `AGENTS.md`, so Claude Code loads the interviewer role automatically. The skill in `.claude/skills/interview/` triggers on "start an interview"; an identical copy in `.agents/skills/interview/` serves other agent tools that follow the open skills standard.

## Folder structure

```
interview-project/
  AGENTS.md                      role, knowledge-base boundary, interview rules
  CLAUDE.md                      @AGENTS.md (so Claude Code loads it)
  .claude/skills/interview/      SKILL.md: procedure, timing, feedback, saving
  .agents/skills/interview/      same SKILL.md for other tools
  knowledge/
    fetch_transcripts.py         downloads the raw transcripts (see below)
    notes/                       25 study notes, one per concept
    question_bank.md             64 questions, tagged by concept and level
    raw/                         transcripts (not in git, regenerate locally)
  transcripts/                   saved interviews
```

## Regenerate the raw transcripts

`knowledge/raw/` is excluded from git for copyright reasons. To rebuild it (Python 3.11):

```
py -m pip install --user youtube-transcript-api yt-dlp
py knowledge/fetch_transcripts.py
```

The script fetches every video in the assignment with youtube-transcript-api (yt-dlp auto-subtitles as fallback, with back-off on rate limits) and the public Anthropic Academy lesson pages from academy.claude.com, and writes one Markdown file per source with [mm:ss] timestamps in roughly one-minute blocks. Existing files are skipped, so it can be re-run after a failure. The interview works without `raw/`; the notes and question bank are enough.

## Notes

- `transcripts/TEST_simulated.md` is a test run with a scripted candidate, not a real interview.
- No API key is needed: the interview runs on the agent you open the folder with.
