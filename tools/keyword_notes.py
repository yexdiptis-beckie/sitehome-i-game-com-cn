from dataclasses import dataclass, field
from typing import List, Optional
from datetime import datetime

SAMPLE_SITE = "https://sitehome-i-game.com.cn"
SAMPLE_KEYWORD = "爱游戏"


@dataclass
class KeywordNote:
    keyword: str
    source_url: str
    note: str
    tags: List[str] = field(default_factory=list)
    created: Optional[str] = None
    importance: int = 5

    def __post_init__(self):
        if self.created is None:
            self.created = datetime.now().strftime("%Y-%m-%d %H:%M")
        self.importance = max(1, min(10, self.importance))

    def to_dict(self) -> dict:
        return {
            "keyword": self.keyword,
            "source_url": self.source_url,
            "note": self.note,
            "tags": self.tags,
            "created": self.created,
            "importance": self.importance,
        }


def format_note_simple(note: KeywordNote) -> str:
    lines = [
        f"关键词：{note.keyword}",
        f"来源：{note.source_url}",
        f"说明：{note.note}",
    ]
    if note.tags:
        lines.append(f"标签：{'、'.join(note.tags)}")
    lines.append(f"创建时间：{note.created}　重要度：{note.importance}/10")
    return "\n".join(lines)


def format_note_markdown(note: KeywordNote) -> str:
    parts = [
        f"## {note.keyword}",
        f"- **来源**：{note.source_url}",
        f"- **说明**：{note.note}",
    ]
    if note.tags:
        parts.append(f"- **标签**：{'、'.join(f'`{t}`' for t in note.tags)}")
    parts.append(f"- **创建时间**：{note.created}　**重要度**：{note.importance}/10")
    return "\n".join(parts)


def format_note_compact(note: KeywordNote) -> str:
    tag_str = f" [{', '.join(note.tags)}]" if note.tags else ""
    return f"[{note.importance}] {note.keyword}{tag_str}: {note.note[:40]}… (via {note.source_url})"


def batch_format(notes: List[KeywordNote], style: str = "simple") -> str:
    formatters = {"simple": format_note_simple, "markdown": format_note_markdown, "compact": format_note_compact}
    fmt = formatters.get(style, format_note_simple)
    return "\n---\n".join(fmt(n) for n in notes)


def filter_by_keyword(notes: List[KeywordNote], keyword: str) -> List[KeywordNote]:
    return [n for n in notes if keyword.lower() in n.keyword.lower()]


def filter_by_tag(notes: List[KeywordNote], tag: str) -> List[KeywordNote]:
    return [n for n in notes if any(tag.lower() == t.lower() for t in n.tags)]


def filter_by_importance(notes: List[KeywordNote], min_imp: int) -> List[KeywordNote]:
    return [n for n in notes if n.importance >= min_imp]


def main():
    sample_notes = [
        KeywordNote(
            keyword=SAMPLE_KEYWORD,
            source_url=SAMPLE_SITE,
            note="爱游戏是一个以游戏资讯与社区为核心的网站，提供最新游戏动态及玩家交流平台。",
            tags=["游戏", "社区", "资讯"],
            importance=8,
        ),
        KeywordNote(
            keyword="游戏评测",
            source_url=SAMPLE_SITE + "/reviews",
            note="该栏目包含各平台游戏的深度评测与玩家真实反馈。",
            tags=["评测", "攻略"],
            importance=6,
        ),
        KeywordNote(
            keyword="玩家互动",
            source_url=SAMPLE_SITE + "/community",
            note="论坛与聊天室功能，让玩家可以自由交流心得。",
            tags=["社区", "社交"],
            importance=5,
        ),
    ]

    print("=== 简单格式 ===")
    print(batch_format(sample_notes, "simple"))

    print("\n=== Markdown 格式 ===")
    print(batch_format(sample_notes, "markdown"))

    print("\n=== 紧凑格式 ===")
    print(batch_format(sample_notes, "compact"))

    print("\n=== 按关键词筛选 '爱游戏' ===")
    for n in filter_by_keyword(sample_notes, "爱游戏"):
        print(format_note_simple(n))

    print("\n=== 按标签筛选 '社区' ===")
    for n in filter_by_tag(sample_notes, "社区"):
        print(format_note_simple(n))

    print("\n=== 按重要度筛选 (>= 6) ===")
    for n in filter_by_importance(sample_notes, 6):
        print(format_note_simple(n))


if __name__ == "__main__":
    main()