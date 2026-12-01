# Bộ luật nền cho AI coding agent (tiếng Việt)

Một file `CLAUDE.md` khoảng 1.500 từ mà mình dùng hằng ngày với Claude Code, và đồng bộ sang Codex, Gemini/Antigravity, opencode. Bộ luật viết cho người **không phải lập trình viên chuyên nghiệp** nhưng dùng AI agent để làm dự án thật: tự host dịch vụ, deploy lên VPS, có dịch vụ thu tiền.

## Khác gì các bộ skill/framework khác

- **Ngắn.** Không có quy trình nhiều bước, không có template, không có hook. Chỉ là các luật mà agent đọc ở đầu phiên.
- **Mỗi luật sinh ra từ một lỗi thật.** Ví dụ: agent tự spawn cả bầy sub-agent cho một việc sửa giao diện nhỏ, đốt sạch quota. Hay agent nhìn số dư ví còn tiền rồi kết luận "user không mất tiền", trong khi thật ra user bị trừ tiền mà không nhận được sản phẩm.
- **Bảo vệ người không đọc được code:** bắt agent kiểm tra thật trước khi khẳng định, đưa bằng chứng tự kiểm được, không tự xoá file, không tự commit/push, không in secret.

Nói thật: bộ luật này **chưa được đo hiệu quả bằng benchmark**. Lợi ích là trải nghiệm khi dùng hằng ngày. Vì ngắn nên tốn ít token, thử không mất gì nhiều.

## Cài đặt

1. Chép `CLAUDE.md` vào `~/.claude/CLAUDE.md` (Windows: `%USERPROFILE%\.claude\CLAUDE.md`). Nếu đã có file này thì **gộp tay**, đừng ghi đè.
2. Đọc qua và sửa cho hợp với bạn (xem mục dưới).

### Dùng chung cho Codex, Gemini/Antigravity, opencode (tuỳ chọn)

Chép `scripts/sync-agent-rules.py` vào `~/.claude/scripts/` rồi chạy:

```bash
python3 -I ~/.claude/scripts/sync-agent-rules.py              # macOS/Linux, Git Bash
```

```powershell
python -I "$HOME\.claude\scripts\sync-agent-rules.py"         # PowerShell
```

Script chép các mục từ "Giao tiếp" đến "An toàn" vào **một khối có đánh dấu** trong `~/.codex/AGENTS.md`, `~/.gemini/GEMINI.md` và `~/.config/opencode/AGENTS.md`. Phần ngoài khối giữ nguyên, agent nào chưa cài thì bỏ qua, chạy lại bao nhiêu lần cũng được. Dùng agent khác thì thêm đường dẫn file luật của nó vào `TARGETS`. Script chỉ cần Python 3, không cần cài thêm gì.

## Sửa cho hợp với bạn

- **Xưng hô:** luật đang gọi người dùng là "Anh", agent xưng "Em". Đổi theo ý bạn, nhớ đổi cả trong `HEADER` của script.
- **Tự cập nhật luật:** mặc định agent phải đề xuất và chờ bạn đồng ý mới sửa `CLAUDE.md`. Bản mình dùng cho agent tự sửa rồi báo lại; khi đã quen, bạn đổi dòng đó trong mục "Tự cập nhật file này".
- **Mục "Kết luận về tiền":** chỉ cần khi bạn có dịch vụ thu tiền hoặc có ví. Không có thì bỏ.
- **Mục "Kỷ luật dùng agent":** nhắc tới tính năng của Claude Code (sub-agent, Workflow, ultracode, `/code-review`). Agent khác sẽ tự hiểu đó là công cụ tương đương của nó.
- Chi tiết riêng từng dự án (đường dẫn, server, cấu hình) nên để ở memory hoặc `CLAUDE.md`/`AGENTS.md` của dự án đó, đừng nhồi vào file chung.

## Trong repo có gì

| File | Là gì |
|---|---|
| `CLAUDE.md` | Bộ luật nền, đặt ở `~/.claude/CLAUDE.md` |
| `scripts/sync-agent-rules.py` | Chép luật sang các agent khác |

## Giấy phép

MIT. Dùng, sửa, chia sẻ thoải mái.
