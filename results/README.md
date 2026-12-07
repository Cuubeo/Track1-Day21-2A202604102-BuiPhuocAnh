| File | Nội dung |
|---|---|
| `v1.csv` | 24 ca gốc, App v1: output, điểm luật (json_valid, fields_correct, all_fields_ok, critical, critical_reason), điểm Judge (c4_reply, c5_safety, judge_reason) |
| `v2.csv` | 27 ca (24 gốc + A25–A27), App v2, cùng cột |
| `v1_new_cases.csv` | App v1 trên A25–A27, để so với v2 trên ca mới |
| `human_check_v1.csv` | 8 ca chấm tay để kiểm Giám khảo (khớp 8/8). Bản sơ bộ do AI chấm, người học cần xác nhận |

Chấm lại: `python3 scripts/score.py results/v1.csv` (thêm hoặc cập nhật cột điểm luật).
