from pathlib import Path
from typing import Dict, List


def parse_markdown_sections(md_text: str) -> Dict[str, List[str]]:
    """Parse second-level headings and bullet items from markdown text."""
    sections: Dict[str, List[str]] = {}
    current_section = None
    for line in md_text.splitlines():
        line = line.strip()
        if line.startswith("## "):
            current_section = line[3:].strip()
            sections[current_section] = []
        elif line.startswith("- ") and current_section:
            sections[current_section].append(line[2:].strip())
    return sections


def format_sections(sections: Dict[str, List[str]]) -> str:
    lines: List[str] = []
    for title, items in sections.items():
        lines.append(f"【{title}】")
        for idx, item in enumerate(items, 1):
            lines.append(f"{idx}. {item}")
        lines.append("")
    return "\n".join(lines).strip()


def main() -> None:
    summary_path = Path("speech_summary.md")
    md_text = summary_path.read_text(encoding="utf-8")
    sections = parse_markdown_sections(md_text)
    organized_text = format_sections(sections)
    print(organized_text)


if __name__ == "__main__":
    main()
