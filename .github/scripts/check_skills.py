"""스킬과 서브에이전트의 기본 규칙을 점검한다 (Claude 없이 도는 정적 검사).

검사 항목
- .claude/skills/<이름>/SKILL.md: frontmatter, name = 폴더 이름, description 존재,
  본문이 언급하는 scripts/ 파일 존재
- .claude/agents/*.md: frontmatter, name·description 존재
- 모든 .py 파일 문법 검사
- .env 파일이나 토큰처럼 보이는 문자열이 커밋되지 않았는지

사용법: python3 .github/scripts/check_skills.py  (저장소 최상위에서)
문제가 있으면 종료 코드 1로 끝난다.
"""
import os
import re
import sys
from pathlib import Path

ROOT = Path.cwd()
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
SECRET_RE = re.compile(
    r"(\b\d{8,10}:[A-Za-z0-9_-]{35}\b"      # 텔레그램 봇 토큰
    r"|sk-ant-[A-Za-z0-9_-]{20,}"            # Anthropic API 키
    r"|gh[pousr]_[A-Za-z0-9]{30,}"           # GitHub 토큰
    r"|AIza[0-9A-Za-z_-]{35})"               # Google API 키
)

errors, warnings, ok = [], [], []


def rel(p):
    return str(Path(p).relative_to(ROOT))


def parse_frontmatter(path):
    text = path.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        return None, text
    fields = {}
    for line in m.group(1).splitlines():
        if ":" in line and not line.startswith((" ", "\t")):
            k, v = line.split(":", 1)
            fields[k.strip()] = v.strip()
    return fields, text[m.end():]


def check_skills():
    base = ROOT / ".claude" / "skills"
    if not base.is_dir():
        warnings.append(".claude/skills 폴더가 없습니다.")
        return
    for d in sorted(p for p in base.iterdir() if p.is_dir()):
        md = d / "SKILL.md"
        if not md.exists():
            errors.append(f"{rel(d)}: SKILL.md가 없습니다.")
            continue
        fm, body = parse_frontmatter(md)
        if fm is None:
            errors.append(f"{rel(md)}: 맨 위에 --- 로 감싼 frontmatter가 없습니다.")
            continue
        name = fm.get("name", "")
        if not name:
            errors.append(f"{rel(md)}: name이 없습니다.")
        elif name != d.name:
            errors.append(f"{rel(md)}: name '{name}'이 폴더 이름 '{d.name}'과 다릅니다.")
        elif not NAME_RE.match(name):
            errors.append(f"{rel(md)}: name은 영문 소문자·숫자·하이픈만 쓸 수 있습니다.")
        desc = fm.get("description", "")
        if not desc:
            errors.append(f"{rel(md)}: description이 없습니다.")
        elif len(desc) < 30:
            warnings.append(f"{rel(md)}: description이 너무 짧습니다. 언제 쓰는지까지 적어 주세요.")
        for ref in sorted(set(re.findall(r"scripts/[\w./-]+\.\w+", body))):
            if not (d / ref).exists():
                errors.append(f"{rel(md)}: 본문이 언급한 {ref} 파일이 없습니다.")
        ok.append(f"스킬 {d.name}")


def check_agents():
    base = ROOT / ".claude" / "agents"
    if not base.is_dir():
        return
    for md in sorted(base.glob("*.md")):
        fm, body = parse_frontmatter(md)
        if fm is None:
            errors.append(f"{rel(md)}: frontmatter가 없습니다.")
            continue
        if not fm.get("name"):
            errors.append(f"{rel(md)}: name이 없습니다.")
        elif not NAME_RE.match(fm["name"]):
            errors.append(f"{rel(md)}: name은 영문 소문자·숫자·하이픈만 쓸 수 있습니다.")
        if not fm.get("description"):
            errors.append(f"{rel(md)}: description이 없습니다.")
        if not body.strip():
            errors.append(f"{rel(md)}: 에이전트 지시 본문이 비어 있습니다.")
        ok.append(f"에이전트 {fm.get('name', md.stem)}")


def iter_files():
    for dirpath, dirnames, filenames in os.walk(ROOT):
        dirnames[:] = [x for x in dirnames if x not in (".git", "__pycache__", "node_modules")]
        for f in filenames:
            yield Path(dirpath) / f


def check_python_and_secrets():
    for p in iter_files():
        if p.name == ".env":
            errors.append(f"{rel(p)}: .env 파일이 저장소에 들어 있습니다. 비밀 정보를 지우고 .gitignore에 추가하세요.")
        if p.suffix == ".py":
            try:
                compile(p.read_bytes(), str(p), "exec")
            except SyntaxError as e:
                errors.append(f"{rel(p)}:{e.lineno}: 파이썬 문법 오류 - {e.msg}")
        if p.suffix in (".py", ".md", ".sh", ".js", ".json", ".yml", ".yaml", ".txt") or p.name.startswith(".env"):
            try:
                text = p.read_text(encoding="utf-8")
            except (UnicodeDecodeError, OSError):
                continue
            if SECRET_RE.search(text):
                errors.append(f"{rel(p)}: 토큰이나 API 키로 보이는 문자열이 있습니다.")


def main():
    check_skills()
    check_agents()
    check_python_and_secrets()

    lines = ["## 스킬·에이전트 기본 점검", ""]
    lines.append("점검 대상: " + (", ".join(ok) if ok else "없음"))
    lines.append("")
    lines += [f"- ❌ {e}" for e in errors] or ["- ✅ 오류 없음"]
    lines += [f"- ⚠️ {w}" for w in warnings]
    report = "\n".join(lines)
    print(report)

    summary = os.environ.get("GITHUB_STEP_SUMMARY")
    if summary:
        with open(summary, "a", encoding="utf-8") as f:
            f.write(report + "\n")
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
