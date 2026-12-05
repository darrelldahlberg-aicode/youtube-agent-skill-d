# Using this fork in ChatGPT

This repository remains the canonical source of its eleven YouTube skills and six Python helpers. Claude's `.claude-plugin` remains for upstream compatibility. ChatGPT/Codex users should follow `AGENTS.md` and `.agents/skills/youtube-production/SKILL.md`; there is no need for a Claude home directory, slash command or account.

## ChatGPT-ready skills

| Skill | Request example | Source tool (when applicable) |
| --- | --- | --- |
| yt-script | Write a YouTube script and compare five hooks | `skills/yt-script/hookscore.py` |
| yt-package | Give me titles and thumbnail concepts | `skills/yt-package/title.py` |
| yt-edit | Mark cuts from this timestamped transcript | `skills/yt-edit/deadair.py` |
| yt-plan | Plan next week's video workload | Narrative |
| yt-viral | Rank these public videos against channel medians | `skills/yt-viral/swipe.py` |
| yt-retention | Explain this Studio retention export | `skills/yt-retention/retention.py` |
| yt-shorts | Find five self-contained Shorts in this transcript | Transcript and hook scorer |
| yt-seo | Write video description and search queries | Narrative |
| yt-chapters | Validate timestamped chapters | `skills/yt-chapters/chapters.py` |
| yt-comment | Triage comments and draft replies | Narrative |
| yt-audit | Audit the last ten videos and pick one fix | Source evidence and helper tools |

A private ChatGPT plugin has been created separately from this public source repository. It adapts the eleven source procedures for ChatGPT as instructions. Its first version does not bundle the six Python executables. If a checked-out repository and permitted execution are not available, do not invent tool scores.

## Fit in the established Content Creation Engine

`Topic/source → Adley script/hooks → approved brief → Ai-Video edit/render → ElevenLabs for new speech → Kimberly QA → human approval through Otto → Blotato release, if the exact channel and account are supported and authorized → verified performance → Adley next test.`

- Adley owns messaging, platform-specific copy, short clips and creative planning.
- Ai-Video owns the production job, aspect ratios, technical QA, actual MP4 output and cost ceilings.
- Existing client-owned asset references and approval IDs carry across the handoff. Do not export private customer data or create a second campaign database.
- The plugin is a drafting interface, not a live publishing integration. Installing it does not activate the AI-Video worker or auto-publishing.
- Reviewed, rights-cleared creative patterns can enter the existing Content-Scaling Swipe Warehouse via its canonical import process. Keep raw source video with the authorized client.

## First acceptance exercise

Use a consented 90-second timestamped source transcript and a verified brand profile. Generate a hook and complete script, three standalone Shorts with real in/out points, title-thumbnail pair, draft edit decision list, captions and production brief. Have AI-Video create one reviewable local preview, then check brand, timing, audio rights and exact revision with Kimberly and the human owner. No live provider write or publishing during the rehearsal.

Original source: https://github.com/Jakeschincariol/youtube-agent-skill . License: MIT, Jake Schincariol.
