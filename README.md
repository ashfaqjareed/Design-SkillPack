# design-skillpack

Max Effort Crew: one skill that makes an AI model ask the right questions first, then work like a team of experts and attack its own result before it answers.

Roles inside: Skill Scout, Analyser, Researcher, Domain Expert, Designer, Creative UI, Code Reviewer, Security Tester, Counsellor, Mock Human Tester, Critic.

## What it does
- Asks 3 to 5 clear questions with options before big work. If nobody can answer, it states its assumptions and continues.
- Picks the roles the task needs and reviews the work once per role.
- Runs a flaw-finding pass and a pre-ship checklist (security, privacy, quality, release).
- Reports honestly: PASS, FAIL, or NOT RUN. No fake "tested" claims.
- Plain text only. No scripts, no network calls, no installs inside the skill.

## Install

### Claude Code
1. Clone or download this repo.
2. Copy the folder `skills/max-effort-crew` into your skills folder:
   - Windows PowerShell: `Copy-Item -Recurse skills\max-effort-crew $HOME\.claude\skills\`
   - Linux or Mac: `cp -r skills/max-effort-crew ~/.claude/skills/`
3. Start a new session. Ask for any task that needs quality, such as "redesign my landing page".

### Claude app (claude.ai)
1. Zip the `max-effort-crew` folder so the folder is inside the zip.
2. Open Settings, find the Skills section, and upload the zip. Menu names can change.

### Any other tool or model (Cursor, Codex, Gemini, Antigravity, local models in Ollama, LM Studio, Open WebUI, and others)
- Tools that read `AGENTS.md`: put the `AGENTS.md` file in your project root.
- Tools with a system prompt box: paste the text of `AGENTS.md`.
- Agents that can read repos: tell the agent, "Read skills/max-effort-crew/SKILL.md in this repo and follow it for this project."
- Not every tool supports skills the same way. If a tool ignores it, use the paste method.

## Security
Read SECURITY.md. Short version:
- A skill is text that steers a model. It is not a sandbox. It cannot stop a model that ignores it.
- Every change to this repo is scanned by `tests/validate_skill.py` and checked by `tests/test_validator.py`, which tries to sneak bad content in and confirms it is caught.
- `tests/injection-prompts.md` has attack prompts you can run against any model to see how it behaves.
- Always read a skill before you install it, including this one.

## Run the checks yourself
```
python3 tests/validate_skill.py .
python3 tests/test_validator.py
```

## Contributing
Open an issue first. Pull requests must pass the checks. No scripts, binaries, hidden text, or unlisted links inside `skills/`.

## License
MIT. See LICENSE.
