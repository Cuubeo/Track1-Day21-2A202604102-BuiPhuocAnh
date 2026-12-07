# K5-Track1-Day21 — Evaluation as a New PRD

- Họ tên: Bùi Phước Anh — Mã HV: 2A202604102
- Bài chọn: **A — Trợ lý đặt vé xe** (trích 7 trường đặt vé, không đoán thay khách)
- Model dùng cho Chat App (v1 và v2): **Claude Opus 5.5** (`claude-opus-5-5`), mỗi phiên bản chạy trong một agent mới chỉ nhận prompt + input. Giám khảo là agent riêng cùng model.

## Trả lời sếp
1. v1 đúng đủ 7 trường ở 10/24 ca (41,7%), có 14 ca lỗi nghiêm trọng, chủ yếu vì không mặc định một chiều, kèm 1 ca bịa giờ "8h" → 08:00.
2. v2 (thêm 3 luật điền trường vào prompt) đúng 24/24 ca gốc và 3/3 ca mới, 0 lỗi nghiêm trọng, Judge 1,98/2, không có regression.
3. Quyết định: **Ship** vì v2 đạt mọi ngưỡng chốt trước trong 3-rubric.md. Kèm điều kiện theo dõi log thật, vì bằng chứng mới từ 27 ca tự tạo.

## Cấu trúc
`1-task.md` · `2-dataset.csv` + `2-dataset-review.md` · `3-rubric.md` · `prompts/` · `results/` · `4-analysis.md` · `5-decision.md` · `AI_SUPPORT_LOG.md`
`scripts/`: `make_dataset.py` (sinh dataset), `export_inputs.py` (xuất input theo lô, không kèm đáp án), `score.py` (chấm C1–C3 và critical).
