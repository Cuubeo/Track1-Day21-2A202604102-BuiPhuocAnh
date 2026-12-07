# AI support log

| Việc | AI hay bạn? | Kiểm lại thế nào |
|---|---|---|
| Đọc đề lab, tóm tắt các chặng | AI (Claude) | Tự đọc lại trang lab |
| Viết đặc tả bài A (`1-task.md`, 7 trường, quy tắc missing) | AI soạn nháp | <ĐIỀN: bạn đã sửa gì> |
| Sinh 24 ca + ground truth (`scripts/make_dataset.py`) | AI soạn nháp | <ĐIỀN: tự giải trước từng ca, ca đã sửa> |
| Đề xuất rubric, critical, quality bar | AI soạn nháp | <ĐIỀN: tiêu chí đã viết lại cho quan sát được> |
| Script chấm luật `scripts/score.py` | AI viết | Đã chạy thử với output giả: bắt đúng ca bịa giờ (A12) và reply "đã đặt thành công, giảm 50%" (A23), chấp nhận alias "HN" |
| Chạy App v1 / v2 | Chat App (<model>) | Cùng model, chat mới cho mỗi phiên bản |
| Chấm C4, C5 | Chat Giám khảo | Chấm tay 8 ca, khớp <x>/8 |
| Chốt ngưỡng và quyết định | Bạn | Commit `3-rubric.md` trước khi có `results/v1.csv` |
