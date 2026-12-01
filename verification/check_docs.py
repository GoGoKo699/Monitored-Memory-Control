"""Check reader navigation and the milestone sequence using the standard library."""

import re
from pathlib import Path
from urllib.parse import unquote, urlsplit


ROOT = Path(__file__).resolve().parents[1]
FENCE = re.compile(r"^\s{0,3}(`{3,}|~{3,})")
HEADING = re.compile(r"^\s{0,3}#{1,6}\s+(.+?)\s*#*\s*$")
LINK = re.compile(r"!?\[[^\]\n]+\]\(<?([^<>\s)]+)>?(?:\s+\"[^\"]*\")?\)")
INLINE_TAG = re.compile(r"<[^>]+>")
HTML_ANCHOR = re.compile(r"\b(?:id|name)=[\"']([^\"']+)[\"']")
MILESTONE = re.compile(r"^### (M\d{2}) · ")


def prose_lines(path):
    fence = None
    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        match = FENCE.match(line)
        if match:
            marker = match[1]
            if fence is None:
                fence = marker
            elif marker[0] == fence[0] and len(marker) >= len(fence):
                fence = None
            continue
        if fence is None:
            yield number, line


def anchors(lines):
    result = set()
    occurrences = {}
    for _, line in lines:
        result.update(HTML_ANCHOR.findall(line))
        heading = HEADING.match(line)
        if heading:
            title = INLINE_TAG.sub("", heading[1]).lower()
            slug = re.sub(r"[^\w\- ]", "", title).replace(" ", "-")
            count = occurrences.get(slug, 0)
            occurrences[slug] = count + 1
            result.add(f"{slug}-{count}" if count else slug)
    return result


def main():
    paths = sorted(
        path for path in ROOT.rglob("*.md")
        if ".git" not in path.relative_to(ROOT).parts
    )
    lines = {path: list(prose_lines(path)) for path in paths}
    headings = {path: anchors(content) for path, content in lines.items()}
    errors = []
    link_count = 0
    for path, content in lines.items():
        for number, line in content:
            for target in LINK.findall(line):
                parts = urlsplit(target)
                if parts.scheme or parts.netloc:
                    continue
                link_count += 1
                target_path = (path.parent / unquote(parts.path)).resolve() if parts.path else path
                if not target_path.is_relative_to(ROOT) or not target_path.exists():
                    errors.append(f"{path.relative_to(ROOT)}:{number}: missing target {target}")
                elif (
                    parts.fragment and target_path in headings
                    and unquote(parts.fragment) not in headings[target_path]
                ):
                    errors.append(f"{path.relative_to(ROOT)}:{number}: missing heading {target}")

    milestones = []
    for number, line in lines.get(ROOT / "learning" / "milestones.md", []):
        match = MILESTONE.match(line)
        if match:
            milestones.append(match[1])
        if milestones and "Depends on " in line:
            dependencies = line.split("Depends on ", 1)[1].split(".", 1)[0]
            for dependency in re.findall(r"\bM\d{2}\b", dependencies):
                if dependency not in milestones[:-1]:
                    errors.append(f"learning/milestones.md:{number}: unordered dependency {dependency}")
    if milestones != [f"M{number:02d}" for number in range(1, 31)]:
        errors.append("learning/milestones.md must contain M01 through M30 in order")

    if errors:
        raise SystemExit("\n".join(errors))
    print(
        f"Verified {link_count} local links across {len(paths)} Markdown files "
        f"and {len(milestones)} milestones."
    )


if __name__ == "__main__":
    main()
