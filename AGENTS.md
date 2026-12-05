# ChatGPT and Codex working rules

This fork is the source of truth for the 11 MIT-licensed YouTube skills and six Python analysis helpers. Preserve upstream attribution and license. Use the original skills for the requested stage; do not reimplement helpers merely to change assistants.

For YouTube tasks in this repository, read `.agents/skills/youtube-production/SKILL.md` and the selected `skills/yt-*/SKILL.md`. Original Claude paths and commands are not prerequisites.

- Treat original tool scores as heuristic checks, not predictions.
- Get a real timestamped transcript for edit, chapter and Shorts decisions. Get an actual YouTube Studio export before claiming retention findings.
- Do not invent channel metrics, proof, timing, uploads or client rights.
- This repo analyzes and plans. It does not export video, generate speech, publish, or control social accounts.
- For Darrell's private Content Creation Engine, route copy to Adley, video production to Ai-Video, new generated speech to ElevenLabs, QC to Kimberly, approval/routing to Otto and approved social release to Blotato. Client data stays client-scoped. Orbit work and personal projects stay separate.
- Do not change publishing, approval, costs, credential flows or other projects' runtimes from this repository.

Run `python -m unittest discover -s tests -v` for compatibility tests. See `CHATGPT.md` for ChatGPT use.
