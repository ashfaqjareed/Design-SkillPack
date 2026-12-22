# Contributing

Thanks for helping. This repo steers AI models, so every change gets reviewed for safety as well as quality.

## Fork and send a change

1. Click **Fork** on the repo page.
2. Clone your fork and make a branch:
   ```
   git clone https://github.com/YOUR-USERNAME/Design-SkillPack.git
   cd Design-SkillPack
   git checkout -b my-change
   ```
3. Make your change.
4. Run both checks. They must pass:
   ```
   python tests/validate_skill.py .
   python tests/test_validator.py
   ```
5. Commit, push your branch, and open a pull request. Fill in the template.

## Rules for anything inside `skills/`

- Markdown files only. No scripts, binaries, images, or symlinks.
- No hidden text, HTML comments, or invisible characters.
- Links must use https and a domain already on the allow-list in `tests/validate_skill.py`. Adding a domain needs a clear reason in the pull request.
- No instructions that tell a model to hide actions from the user, skip confirmation, pre-approve tools, or ignore its rules.
- No secrets, personal data, or private prompts. Everything here is public.
- Keep `SKILL.md` under 500 lines. Put detail in `references/`.
- Do not claim results you did not measure.

## Changing the scanner

If you change `tests/validate_skill.py`, add an attack case to `tests/test_validator.py` that proves the new rule works.

## Reporting a vulnerability

Do not open a public issue. Use private vulnerability reporting on this repo. See [SECURITY.md](SECURITY.md).

## Review

Every pull request is read line by line, including whitespace and links. Passing checks is required but not enough.
