"""Chép phần luật chung trong ~/.claude/CLAUDE.md sang file luật toàn cục của các agent khác.

Chạy: python -I ~/.claude/scripts/sync-agent-rules.py
- Lấy các mục từ "## Giao tiếp" đến trước "## Tự cập nhật file này" (phần riêng của Claude Code không chép).
- Ở mỗi file đích: thay nội dung giữa 2 dấu BEGIN/END; chưa có dấu thì thêm vào cuối; chưa có file thì tạo mới.
- Agent chưa cài (chưa có thư mục cấu hình) thì bỏ qua, không tạo thư mục mới.
- Phần ngoài 2 dấu (luật riêng của từng agent) giữ nguyên.
Cài agent mới: thêm đường dẫn file luật toàn cục của nó vào TARGETS.
"""
import re
from pathlib import Path

HOME = Path.home()
SOURCE = HOME / ".claude" / "CLAUDE.md"
START_HEADING = "## Giao tiếp"
STOP_HEADING = "## Tự cập nhật file này"

TARGETS = [
    HOME / ".codex" / "AGENTS.md",              # Codex (app ChatGPT/Codex + codex CLI)
    HOME / ".gemini" / "GEMINI.md",             # Antigravity IDE / Gemini
    HOME / ".config" / "opencode" / "AGENTS.md",  # opencode
]

BEGIN = "<!-- BEGIN AGENT-RULES-SYNC: chép tự động từ ~/.claude/CLAUDE.md, đừng sửa tay trong khối này -->"
END = "<!-- END AGENT-RULES-SYNC -->"

HEADER = """# Bộ luật nền chung của Anh (đồng bộ từ Claude Code)

Khối này được chép tự động từ `~/.claude/CLAUDE.md`, bản gốc mà mọi agent trên máy Anh học theo. Áp dụng như luật của chính em.

- Chỗ nào nhắc công cụ riêng của Claude Code (sub-agent, Workflow, skill `/code-review`, ultracode...) thì hiểu là công cụ tương đương của em.
- Không sửa tay khối này và không sửa file `CLAUDE.md` (chỉ Claude Code sửa). Muốn đổi luật thì báo Anh.
- Luật riêng của dự án (`AGENTS.md` trong thư mục dự án) nói cụ thể hơn thì theo luật dự án.
- Kinh nghiệm theo dự án của Claude Code nằm ở `~/.claude/projects/<dự-án>/memory/MEMORY.md`: đọc khi việc liên quan, chỉ đọc không sửa, coi là có thể đã cũ và kiểm tra thật trước khi kết luận.
"""


def find_heading(text: str, heading: str) -> int:
    m = re.search(r"^" + re.escape(heading) + r"[ \t]*$", text, re.MULTILINE)  # chịu dấu cách thừa cuối dòng
    return m.start() if m else -1


def extract_rules(text: str) -> str:
    start = find_heading(text, START_HEADING)
    stop = find_heading(text, STOP_HEADING)
    if start < 0 or stop < 0 or stop < start:
        raise SystemExit(f"LỖI: không tìm thấy '{START_HEADING}' hoặc '{STOP_HEADING}' trong {SOURCE}. Không sửa file nào.")
    return text[start:stop].strip() + "\n"


def build_block(rules: str) -> str:
    return f"{BEGIN}\n\n{HEADER}\n{rules}\n{END}"


def apply(target: Path, block: str) -> str:
    if not target.parent.is_dir():
        return "bỏ qua (chưa cài agent này)"
    if not target.exists():
        target.write_text(block + "\n", encoding="utf-8", newline="\n")
        return "tạo mới"
    old = target.read_text(encoding="utf-8")
    b, e = old.find(BEGIN), old.find(END)
    if b >= 0 and e > b:
        new = old[:b] + block + old[e + len(END):]
    elif b < 0 and e < 0:
        new = old.rstrip("\n") + "\n\n" + block + "\n"
    else:
        return "BỎ QUA (dấu BEGIN/END bị hỏng, cần sửa tay)"
    if new == old:
        return "không đổi"
    target.write_text(new, encoding="utf-8", newline="\n")
    return "đã cập nhật"


def main() -> None:
    block = build_block(extract_rules(SOURCE.read_text(encoding="utf-8")))
    for t in TARGETS:
        print(f"{apply(t, block):>12}  {t}")


if __name__ == "__main__":
    main()
