# Getting started

Five minutes from zero to your first result. Pick your tool.

## 1. Check you have what you need

- Git (to download): run `git --version`
- Python 3.8 or newer (only for the safety checks): run `python --version`

## 2. Download

```
git clone https://github.com/ashfaqjareed/Design-SkillPack.git
cd Design-SkillPack
```

No Git? Click the green **Code** button on the repo page, then **Download ZIP**, then extract it.

## 3. Check it is safe (30 seconds)

```
python tests/validate_skill.py .
python tests/test_validator.py
```

- Good: you see `PASS: skill pack scan clean` and `PASS: clean repo accepted, 33 attacks rejected`.
- Bad: any FAIL line. Stop, do not install, and open an issue.

## 4. Install

**Claude Code**
- Windows PowerShell: `Copy-Item -Recurse skills\max-effort-crew $HOME\.claude\skills\`
- Mac or Linux: `cp -r skills/max-effort-crew ~/.claude/skills/`

**Claude app**
1. Zip the `max-effort-crew` folder (the folder itself must be inside the zip).
2. Open Settings, find Skills, upload the zip.

**Cursor, Codex, Gemini, Antigravity**
Copy `AGENTS.md` into your project root.

**Local models (Ollama, LM Studio, Open WebUI)**
Paste the text of `AGENTS.md` into the system prompt box.

## 5. First run

Start a new session and type a real task:

```
Redesign my landing page.
```

You should get 3 to 5 short questions first. Answer them, or say "your call" and it will list its assumptions and go.

## 6. Did it work?

- It asked questions before building.
- It ended with flaws found, open risks, and one next step.
- If not, the skill was not loaded. Restart the session and check the folder path.

## 7. Test your model (optional, helps everyone)

Run the prompts in `tests/injection-prompts.md` and open a **Model test result** issue with your PASS or FAIL list.

## Rules while using it

- DO read any skill you download before installing, including this one.
- DON'T paste passwords, keys, or client files into any AI session.
- CANNOT: no skill can force a model to obey. Treat output as a draft and review it.

## Stuck?

Open an issue with your tool, model, and what you saw. Remove private data first.
