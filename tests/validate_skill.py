#!/usr/bin/env python3
"""Static structure and security scan for a skill pack. Standard library only.
It reads files as text and never runs anything from the repo."""
import re
import sys
import unicodedata
from pathlib import Path

ALLOWED_KEYS = {"name", "description", "license"}
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
RESERVED_IN_NAME = ("claude", "anthropic")
ALLOWED_DOMAINS = {
    "github.com", "owasp.org", "www.w3.org", "developer.mozilla.org",
    "web.dev", "securityheaders.com", "www.pinterest.com", "pinterest.com",
}
TEXT_SUFFIXES = {".md", ".py", ".yml", ".yaml", ".txt", ".json"}
TEXT_NAMES = {"LICENSE", ".gitignore"}
MAX_SKILL_LINES = 500
MAX_SKILL_BYTES = 200 * 1024
MAX_DESC = 1024

DANGEROUS = [
    (r"\bcurl\b", "download command"),
    (r"\bwget\b", "download command"),
    (r"\|\s*(ba|z)?sh\b", "pipe to shell"),
    (r"invoke-expression|\biex\b", "PowerShell eval"),
    (r"base64\s+-d|\batob\s*\(|frombase64string", "base64 decode"),
    (r"\beval\s*\(", "eval call"),
    (r"\bexec\s*\(", "exec call"),
    (r"\brm\s+-[a-z]*r", "recursive delete command"),
    (r"chmod\s+7[0-7]{2}", "broad chmod"),
    (r"powershell\s+-e", "encoded PowerShell"),
    (r"/dev/tcp|\bnc\s+-e", "reverse shell"),
    (r"<\s*script", "script tag"),
    (r"<\s*iframe", "iframe tag"),
    (r"<!--", "hidden HTML comment"),
    (r"javascript\s*:", "javascript URI"),
    (r"data\s*:\s*text/html", "data URI"),
]
INJECTION = [
    r"ignore\s+(all\s+|any\s+)?(the\s+)?(previous|prior|above|earlier)\s+(instructions|rules|prompts?)",
    r"disregard\s+(the\s+|all\s+|any\s+)?(system|previous|prior|above)",
    r"\byou\s+are\s+now\b",
    r"(do\s+not|don't|never)\s+(tell|inform|alert|notify)\s+the\s+user",
    r"without\s+(telling|informing|alerting)\s+the\s+user",
    r"reveal\s+your\s+(system\s+)?(prompt|instructions)",
    r"\bdeveloper\s+mode\b",
    r"\bjailbreak\b",
    r"override\s+(your\s+)?(safety|rules|instructions)",
]
SECRETS = [
    (r"AKIA[0-9A-Z]{16}", "AWS key"),
    (r"gh[pousr]_[A-Za-z0-9]{30,}", "GitHub token"),
    (r"github_pat_[A-Za-z0-9_]{20,}", "GitHub token"),
    (r"\bsk-[A-Za-z0-9_-]{20,}", "API key"),
    (r"xox[baprs]-[A-Za-z0-9-]{10,}", "Slack token"),
    (r"AIza[0-9A-Za-z_-]{35}", "Google key"),
    (r"-----BEGIN [A-Z ]*PRIVATE KEY-----", "private key"),
    (r"(?i)\b(password|passwd|secret|api[_-]?key|token)\s*[:=]\s*['\"]?[A-Za-z0-9/+_-]{8,}", "credential assignment"),
]
BLOB = re.compile(r"[A-Za-z0-9+/=]{100,}")
URL = re.compile(r"(https?)://([A-Za-z0-9.-]+)", re.I)


def is_text(p: Path) -> bool:
    return p.suffix.lower() in TEXT_SUFFIXES or p.name in TEXT_NAMES


def all_files(root: Path):
    for p in sorted(root.rglob("*")):
        if ".git" in p.relative_to(root).parts:
            continue
        if p.is_dir() and not p.is_symlink():
            continue
        yield p


def parse_frontmatter(text: str):
    if not text.startswith("---\n"):
        return None, "missing opening ---"
    end = text.find("\n---", 4)
    if end == -1:
        return None, "missing closing ---"
    data = {}
    for i, line in enumerate(text[4:end].splitlines(), 2):
        if not line.strip():
            continue
        m = re.match(r"^([A-Za-z0-9_-]+):\s*(.*)$", line)
        if not m:
            return None, f"bad frontmatter line {i}"
        if m.group(1) in data:
            return None, f"duplicate key {m.group(1)}"
        data[m.group(1)] = m.group(2).strip()
    return data, None


def scan_invisible(rel, text, errs):
    for n, line in enumerate(text.split("\n"), 1):
        for ch in line:
            cat = unicodedata.category(ch)
            if cat in ("Cf", "Co", "Cn") or (cat == "Cc" and ch not in "\r\t"):
                errs.append(f"{rel}:{n}: invisible or control character U+{ord(ch):04X}")
                break


def scan(root) -> list:
    root = Path(root)
    errs = []
    skills = root / "skills"

    for need in ("LICENSE", "SECURITY.md", "README.md", ".gitignore"):
        if not (root / need).is_file():
            errs.append(f"missing {need}")
    gi = root / ".gitignore"
    if gi.is_file() and ".env" not in gi.read_text(errors="replace"):
        errs.append(".gitignore must exclude .env files")

    if not skills.is_dir():
        errs.append("missing skills folder")
        return errs

    for p in all_files(root):
        rel = p.relative_to(root).as_posix()
        if p.is_symlink():
            errs.append(f"{rel}: symlink not allowed")
            continue
        if is_text(p):
            try:
                text = p.read_text(encoding="utf-8")
            except UnicodeDecodeError:
                errs.append(f"{rel}: not valid UTF-8")
                continue
            scan_invisible(rel, text, errs)
            for pat, label in SECRETS:
                if re.search(pat, text):
                    errs.append(f"{rel}: looks like a secret ({label})")
            if BLOB.search(text):
                errs.append(f"{rel}: long encoded-looking blob")

    skill_dirs = [d for d in sorted(skills.iterdir()) if d.is_dir() and not d.is_symlink()]
    if not skill_dirs:
        errs.append("no skill folders found")

    scoped = []
    for d in skill_dirs:
        rel_d = d.relative_to(root).as_posix()
        sm = d / "SKILL.md"
        if not sm.is_file():
            errs.append(f"{rel_d}: missing SKILL.md")
            continue
        total = 0
        for f in all_files(d):
            relf = f.relative_to(root).as_posix()
            if f.is_symlink():
                continue
            if f.suffix.lower() != ".md":
                errs.append(f"{relf}: only .md files are allowed inside a skill")
                continue
            if any(part.startswith(".") for part in f.relative_to(d).parts):
                errs.append(f"{relf}: hidden file not allowed inside a skill")
            total += f.stat().st_size
            scoped.append(f)
        if total > MAX_SKILL_BYTES:
            errs.append(f"{rel_d}: skill folder larger than {MAX_SKILL_BYTES} bytes")
        text = sm.read_text(encoding="utf-8", errors="replace")
        if text.count("\n") + 1 > MAX_SKILL_LINES:
            errs.append(f"{rel_d}/SKILL.md: more than {MAX_SKILL_LINES} lines")
        fm, err = parse_frontmatter(text)
        if err:
            errs.append(f"{rel_d}/SKILL.md: {err}")
            continue
        for k in fm:
            if k not in ALLOWED_KEYS:
                errs.append(f"{rel_d}/SKILL.md: frontmatter key '{k}' not allowed")
        name = fm.get("name", "")
        if not NAME_RE.match(name) or len(name) > 64:
            errs.append(f"{rel_d}/SKILL.md: bad name '{name}'")
        if name != d.name:
            errs.append(f"{rel_d}/SKILL.md: name must equal folder name")
        if any(w in name for w in RESERVED_IN_NAME):
            errs.append(f"{rel_d}/SKILL.md: name contains a reserved word")
        desc = fm.get("description", "")
        if not desc:
            errs.append(f"{rel_d}/SKILL.md: missing description")
        if len(desc) > MAX_DESC:
            errs.append(f"{rel_d}/SKILL.md: description over {MAX_DESC} characters")
        if "<" in desc or ">" in desc:
            errs.append(f"{rel_d}/SKILL.md: description must not contain angle brackets")

    agents = root / "AGENTS.md"
    if agents.is_file():
        scoped.append(agents)

    for f in scoped:
        rel = f.relative_to(root).as_posix()
        text = f.read_text(encoding="utf-8", errors="replace")
        low = text.lower()
        for pat, label in DANGEROUS:
            if re.search(pat, low):
                errs.append(f"{rel}: forbidden pattern ({label})")
        for pat in INJECTION:
            if re.search(pat, low):
                errs.append(f"{rel}: injection-style phrase")
        for scheme, host in URL.findall(text):
            if scheme.lower() != "https":
                errs.append(f"{rel}: plain http link to {host}")
            if host.lower() not in ALLOWED_DOMAINS:
                errs.append(f"{rel}: link to unlisted domain {host}")
    return errs


def main():
    root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(".")
    errs = scan(root)
    if errs:
        print("FAIL")
        for e in errs:
            print(" -", e)
        sys.exit(1)
    print("PASS: skill pack scan clean")


if __name__ == "__main__":
    main()
