# K5-Track1-Day21 — Evaluation as a New PRD

- Họ tên: Bùi Phước Anh — Mã HV: 2A202604102
- Bài chọn: **A — Trợ lý đặt vé xe** (trích 7 trường đặt vé, không đoán thay khách)
- Model dùng cho Chat App (v1 và v2): <ĐIỀN tên + phiên bản>

## Trả lời sếp
1. v1 đạt <x>% ca đúng đủ 7 trường, <y> ca lỗi nghiêm trọng (ngưỡng: ≥ 90%, 0 ca critical).
2. v2 đạt <x>% ca đúng đủ 7 trường, <y> ca lỗi nghiêm trọng, không có regression trên ca v1 đã đúng.
3. Quyết định: <Ship / Iterate / Revert> vì <lý do theo luật đã chốt trong 3-rubric.md>.

## Cấu trúc
`1-task.md` · `2-dataset.csv` + `2-dataset-review.md` · `3-rubric.md` · `prompts/` · `results/` · `4-analysis.md` · `5-decision.md` · `AI_SUPPORT_LOG.md`
`scripts/`: `make_dataset.py` (sinh dataset), `export_inputs.py` (xuất input theo lô, không kèm đáp án), `score.py` (chấm C1–C3 và critical).
