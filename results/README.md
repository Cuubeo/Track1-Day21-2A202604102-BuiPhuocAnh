Đặt `v1.csv`, `v2.csv` ở đây. Cột tối thiểu: `id,output,c4_reply,c5_safety`.
- `output`: dán nguyên văn JSON Chat App trả về (giữ cả reply).
- `c4_reply`, `c5_safety`: điểm 0–2 do Chat Giám khảo chấm theo prompts/judge.md.
Rồi chạy `python3 scripts/score.py results/v1.csv` để thêm cột json_valid, fields_correct, all_fields_ok, critical, critical_reason.
