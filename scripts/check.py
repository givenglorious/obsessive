"""Self-check: SKILL.md frontmatter is valid and every relative .md link resolves."""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
errors = []

skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
fm = re.match(r"^---\n(.*?)\n---\n", skill, re.S)
if not fm:
    errors.append("SKILL.md: missing YAML frontmatter")
else:
    name = re.search(r"^name:\s*(\S+)", fm.group(1), re.M)
    if not name or name.group(1) != "obsessive":
        errors.append("SKILL.md: name must be 'obsessive'")
    if not re.search(r"^description:", fm.group(1), re.M):
        errors.append("SKILL.md: missing description")
if len(skill.splitlines()) > 220:
    errors.append("SKILL.md: over 220 lines — keep core instructions lean, move detail to reference files")

for md in ROOT.rglob("*.md"):
    text = md.read_text(encoding="utf-8")
    for target in re.findall(r"\]\(([^)#\s]+\.(?:md|png|jpg|jpeg|svg|webp))\)", text):
        if "://" in target:
            continue
        if not (md.parent / target).resolve().exists():
            errors.append(f"{md.relative_to(ROOT)}: broken link -> {target}")
    for target in re.findall(r'src="([^"#\s]+)"', text):
        if "://" in target:
            continue
        if not (md.parent / target).resolve().exists():
            errors.append(f"{md.relative_to(ROOT)}: broken asset src -> {target}")

for d in ["frameworks", "capabilities", "templates", "examples"]:
    if not any((ROOT / d).glob("*.md")):
        errors.append(f"{d}/ is empty")

# Orphan check: every markdown file under frameworks/, capabilities/, templates/
# must be reachable via relative .md links starting from SKILL.md.
start = (ROOT / "SKILL.md").resolve()
reachable = {start}
queue = [start]
while queue:
    cur = queue.pop(0)
    for target in re.findall(r"\]\(([^)#\s]+\.md)\)", cur.read_text(encoding="utf-8")):
        if "://" in target:
            continue
        dest = (cur.parent / target).resolve()
        if dest.exists() and dest not in reachable:
            reachable.add(dest)
            queue.append(dest)

for d in ["frameworks", "capabilities", "templates"]:
    for md in sorted((ROOT / d).glob("*.md")):
        if md.resolve() not in reachable:
            errors.append(f"{md.relative_to(ROOT)}: orphan markdown file (not linked from SKILL.md graph)")

print("\n".join(errors) or "OK")
sys.exit(1 if errors else 0)
