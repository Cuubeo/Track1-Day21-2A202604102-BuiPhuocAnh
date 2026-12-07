# AI support log

Công cụ: Claude (Opus 5.5) trong Claude app, có quyền vào thư mục repo. Chat App và Giám khảo chạy bằng các agent riêng (cùng model). Mỗi agent bắt đầu với ngữ cảnh trống và chỉ nhận đúng phần dữ liệu của vai đó.

| Việc | AI hay bạn? | Kiểm lại thế nào |
|---|---|---|
| Đọc đề lab, tóm tắt 6 chặng | AI | <Người học: đối chiếu lại trang lab> |
| Chọn bài A | Bạn | — |
| Viết đặc tả bài A (`1-task.md`) | AI soạn nháp (trang lab không có đặc tả gốc) | <Người học: ghi những gì đã sửa> |
| Sinh 24 ca + ground truth (`scripts/make_dataset.py`) | AI | AI tự giải lại 24/24 ca theo đặc tả. Thêm luật số vé (A07, A15). Kiểm bằng code: schema, miền giá trị, thứ trong tuần, status khớp missing. **Người học cần soát chéo 5 ca với bạn cùng bàn** |
| Rubric, critical, quality bar, luật quyết định | AI soạn nháp | Sửa ví dụ C4 mâu thuẫn với luật ≤ 3 câu hỏi. Commit `9d26e0e` **trước** khi có results/v1.csv |
| Script chấm luật `scripts/score.py` | AI | Chạy thử với output giả có lỗi cố ý: bắt đúng ca bịa giờ và câu "đã đặt thành công, giảm 50%". Sau v1 phát hiện regex bắt nhầm câu phủ định (A23), đã sửa và chạy lại cho cả v1 và v2 |
| Chạy App v1 (24 ca) và v2 (27 ca) | Agent Chat App riêng | Chỉ gửi system prompt + input (xuất bằng `scripts/export_inputs.py`), không gửi GT hay rubric. Mỗi phiên bản một agent mới |
| Chấm C4, C5 | Agent Giám khảo riêng | AI chấm tay sơ bộ 8 ca trước khi gọi Judge: khớp 8/8. **Người học cần tự chấm lại 8 ca này** (`results/human_check_v1.csv`) |
| Error analysis, chọn thay đổi cho v2 | AI đề xuất | Mỗi dòng mới trong prompt v2 gắn đúng một lỗi trong 4-analysis.md. Thêm 3 ca mới từ lỗi |
| Quyết định Ship | AI đề xuất theo luật đã chốt | <Người học: xác nhận hoặc đổi quyết định> |

Điểm chưa làm đúng quy trình: không có vòng vibe check 5 ca riêng trước khi chốt rubric (ghi trong 4-analysis.md).
