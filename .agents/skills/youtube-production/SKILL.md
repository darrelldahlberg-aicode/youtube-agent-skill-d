---
name: youtube-production
description: Use for YouTube scripts, hooks, packaging, Shorts, edit decisions, audience retention, descriptions, chapters, comment triage, channel audits and video planning in this repository. Routes to the 11 original source skills and six Python helpers.
---

# YouTube Production for ChatGPT and Codex

1. Identify the requested stage and open exactly the matching skill in `skills/yt-*/SKILL.md`.
2. Read the approved user- or brand-specific voice profile when one is provided. If none exists, draft in the requested tone and flag it as provisional instead of requiring a Claude home directory.
3. Use the existing six Python helpers from the repository root when applicable. Exact paths:
   - `python skills/yt-script/hookscore.py --hook "example"`
   - `python skills/yt-package/title.py --title "example" --thumb "DIFFERENT ANGLE"`
   - `python skills/yt-edit/deadair.py source.srt --json`
   - `python skills/yt-chapters/chapters.py source.srt --json`
   - `python skills/yt-retention/retention.py retention.csv --duration 600 --json`
   - `python skills/yt-viral/swipe.py collected.json --min 2.0 --json`
4. Keep tool scores labeled as heuristics. No invented evidence, performance figures or clip timecodes. Skills with unavailable inputs provide a held state or explicitly limited qualitative notes.
5. For long video to Shorts: `yt-audit/yt-viral → yt-plan → yt-script → yt-package → yt-edit → yt-shorts → yt-chapters/yt-seo → yt-retention` as relevant, not every step for every task.
6. Send content briefs, ranked edits and packaging references to Adley and Ai-Video. Do not duplicate the AI-Video render engine or the Content Creation Engine workspace. ElevenLabs is the sole generated audio provider for private projects.
7. Return a review-ready package: source, goal, audience, task, voice, proof references, outputs, missing evidence, suggested next route, human approval status.

Do not present analysis-only outputs as finished MP4s, posted YouTube videos or scheduled social placements. Preserve source license attribution.
