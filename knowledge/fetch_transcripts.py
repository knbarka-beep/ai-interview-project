"""Download the knowledge-base sources from ASSIGNMENT.md into knowledge/raw/.

Videos: youtube-transcript-api, fallback yt-dlp auto-subs (json3). Anthropic Academy: public lesson pages + lesson videos.
Usage: py knowledge/fetch_transcripts.py   (from the interview-project folder)
"""
import json
import subprocess
import sys
import tempfile
import time
from pathlib import Path

VIDEOS = [
    ("karpathy-deep-dive-llms", "Deep Dive into LLMs like ChatGPT (Andrej Karpathy)", "7xTGNNLPyMI"),
    ("how-llms-work", "How Large Language Models Work", "5sLYAQS9sWQ"),
    ("ai-ml-dl-genai", "AI, Machine Learning, Deep Learning and Generative AI Explained", "qYNweeDHiyU"),
    ("transformers", "What are Transformers?", "ZXiruGOCn9s"),
    ("context-window", "What is a Context Window? Unlocking LLM Secrets", "-QVoIxEpFkM"),
    ("hallucinations", "Why Large Language Models Hallucinate", "cfqtFvWOfg0"),
    ("agents-vs-business-rules", "AI Agents vs Business Rules: Which Should Make Decisions?", "i1ZmNUbRGD4"),
    ("word-embeddings", "What are Word Embeddings?", "wgfSDrqYMJ4"),
    ("vector-database", "What is a Vector Database?", "t9IDoenf-lo"),
    ("rag", "What is Retrieval-Augmented Generation?", "T-D1OfcDW1M"),
    ("context-vs-prompt-engineering", "Context Engineering vs. Prompt Engineering", "vD0E3EUb8-8"),
    ("tool-calling", "What is Tool Calling? Connecting LLMs to Your Data", "h8gMhXYAv1k"),
    ("mcp-vs-api", "MCP vs API: Simplifying AI Agent Integration with External Data", "7j1t3UZA1TY"),
    ("ai-agents", "What are AI Agents?", "F8NKVhkZZWI"),
    ("agents-real-world-workflows", "Building AI Agents for Real-World Problems & Workflows", "4Vg2aVtrX8k"),
    ("agent-skills", "What AI Agent Skills Are and How They Work", "Lg-meK5IU8Q"),
    ("agent-memory", "The Four Types of Memory Every AI Agent Needs", "BacJ6sEhqMo"),
    ("reasoning-models", "What Are Large Reasoning Models?", "enLbj0igyx4"),
    ("ai-stack", "What Is an AI Stack?", "RRKwmeyIc24"),
    ("prompt-injection", "What Is a Prompt Injection Attack?", "jrHRe9lSqqA"),
    ("llm-benchmarks", "What are Large Language Model Benchmarks?", "kDY4TodQwbg"),
    ("llm-as-a-judge", "LLM as a Judge: Scaling AI Evaluation Strategies", "trfUBIDeI1Y"),
    ("explainable-ai", "What is Explainable AI?", "jFHPEQi55Ko"),
    ("synthetic-data", "What is Synthetic Data?", "HIusawrGBN4"),
    ("ai-use-case-selection", "Select the right AI use case for your business", "C1ecR-sIE1A"),
]

# Anthropic Academy "AI Capabilities and Limitations": public lesson pages on academy.claude.com
# (no login needed). Each page holds a summary, key takeaways and an embedded YouTube lesson video.
ACADEMY_BASE = "https://academy.claude.com/courses/ai-capabilities-and-limitations/"
ACADEMY_LESSONS = [
    "intro-to-ai-capabilities-and-limitations", "what-we-mean-by-ai", "how-ai-gets-its-character",
    "next-token-prediction", "try-it-out", "knowledge", "try-it-out-31vzkl2dgi907", "working-memory",
    "try-it-out-q7hdjm9twcbt", "steerability", "try-it-out-y02xgkpa6wa7", "when-properties-collide",
    "next-steps",
]

# Lesson videos load client-side, so their YouTube IDs are listed here (read from the rendered pages).
ACADEMY_VIDEOS = {
    "intro-to-ai-capabilities-and-limitations": "Sj1yynxA9hw", "what-we-mean-by-ai": "AiiiyYiEJa4",
    "how-ai-gets-its-character": "6jRk3nC4-xI", "next-token-prediction": "kl0gunXTvyk",
    "knowledge": "iSLdQXeKbHs", "working-memory": "QJjt4wF4iHM", "steerability": "M_RwSRmp220",
    "when-properties-collide": "SPkg5WRfnEE", "next-steps": "F7ciHDKAlCA",
}

RAW = Path(__file__).parent / "raw"


def via_api(vid):
    from youtube_transcript_api import YouTubeTranscriptApi
    fetched = YouTubeTranscriptApi().fetch(vid, languages=["en", "en-US", "en-GB"])
    return [(s.start, s.text) for s in fetched]


def via_ytdlp(vid):
    with tempfile.TemporaryDirectory() as tmp:
        subprocess.run(
            [sys.executable, "-m", "yt_dlp", "--skip-download", "--write-auto-subs", "--write-subs",
             "--sub-langs", "en.*,en", "--sub-format", "json3", "-o", f"{tmp}/%(id)s.%(ext)s",
             f"https://www.youtube.com/watch?v={vid}"],
            check=True, capture_output=True)
        files = list(Path(tmp).glob("*.json3"))
        if not files:
            raise RuntimeError("yt-dlp found no English subtitles")
        data = json.loads(files[0].read_text(encoding="utf-8"))
        out = []
        for ev in data.get("events", []):
            text = "".join(seg.get("utf8", "") for seg in ev.get("segs", [])).strip()
            if text:
                out.append((ev.get("tStartMs", 0) / 1000, text))
        return out


def to_markdown(title, vid, snippets):
    lines = [f"# {title}", "", f"URL: https://www.youtube.com/watch?v={vid}", ""]
    block_start, buf = None, []
    for start, text in snippets:
        if block_start is None:
            block_start = start
        if start - block_start >= 60 and buf:
            lines.append(f"[{int(block_start)//60:02d}:{int(block_start)%60:02d}] " + " ".join(buf))
            lines.append("")
            block_start, buf = start, []
        buf.append(text.replace("\n", " ").strip())
    if buf:
        lines.append(f"[{int(block_start)//60:02d}:{int(block_start)%60:02d}] " + " ".join(buf))
    return "\n".join(lines) + "\n"


def fetch(vid):
    for attempt in range(4):
        try:
            return via_api(vid), "youtube-transcript-api"
        except Exception as e:  # rate limits and blocks surface as varied exception types
            err = e
            if "TooManyRequests" in type(e).__name__ or "429" in str(e) or "IpBlocked" in type(e).__name__:
                time.sleep(10 * 2 ** attempt)
                continue
            break
    try:
        return via_ytdlp(vid), "yt-dlp"
    except Exception as e2:
        raise RuntimeError(f"api: {type(err).__name__}; yt-dlp: {e2}")


def academy_page(slug):
    import html
    import re
    import urllib.request
    req = urllib.request.Request(ACADEMY_BASE + slug, headers={"User-Agent": "Mozilla/5.0"})
    page = urllib.request.urlopen(req, timeout=30).read().decode("utf-8")
    vids = list(dict.fromkeys(re.findall(r"youtube(?:-nocookie)?\.com/(?:embed/|watch\?v=)([\w-]{11})", page)))
    body = page[page.find("<h1"):page.find("Was this helpful")]
    body = re.sub(r"<(script|style)[^>]*>.*?</\1>", "", body, flags=re.S)
    text = html.unescape(re.sub(r"<[^>]+>", "\n", body))
    text = re.sub(r"\n\s*\n+", "\n", text).strip()
    return text, vids


def fetch_academy(failed):
    out = RAW / "anthropic-academy"
    out.mkdir(exist_ok=True)
    for i, slug in enumerate(ACADEMY_LESSONS, 1):
        target = out / f"{i:02d}-{slug}.md"
        if target.exists() and target.stat().st_size > 500:
            print(f"skip  academy/{slug} (exists)")
            continue
        try:
            text, vids = academy_page(slug)
            if slug in ACADEMY_VIDEOS and ACADEMY_VIDEOS[slug] not in vids:
                vids.append(ACADEMY_VIDEOS[slug])
            parts = [f"# Anthropic Academy lesson {i}: {slug}", "", f"URL: {ACADEMY_BASE}{slug}", "",
                     "## Page text", "", text, ""]
            for vid in vids:
                try:
                    snippets, _ = fetch(vid)
                    parts += ["## Lesson video transcript", "", to_markdown(f"Video {vid}", vid, snippets)]
                except Exception as e:
                    parts += [f"(video {vid}: transcript unavailable: {e})", ""]
            target.write_text("\n".join(parts), encoding="utf-8")
            print(f"ok    academy/{slug} ({len(vids)} videos)")
        except Exception as e:
            failed.append(f"academy/{slug}")
            print(f"FAIL  academy/{slug}: {e}")
        time.sleep(2)


def main():
    RAW.mkdir(exist_ok=True)
    failed = []
    fetch_academy(failed)
    for slug, title, vid in VIDEOS:
        target = RAW / f"{slug}.md"
        if target.exists() and target.stat().st_size > 500:
            print(f"skip  {slug} (exists)")
            continue
        try:
            snippets, source = fetch(vid)
            target.write_text(to_markdown(title, vid, snippets), encoding="utf-8")
            print(f"ok    {slug} ({source}, {len(snippets)} snippets)")
        except Exception as e:
            failed.append(slug)
            print(f"FAIL  {slug}: {e}")
        time.sleep(2)
    if failed:
        print("Failed:", ", ".join(failed))
        sys.exit(1)


if __name__ == "__main__":
    main()
