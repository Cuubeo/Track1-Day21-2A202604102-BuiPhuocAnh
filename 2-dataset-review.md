# §2 — Dataset review

Dataset: `2-dataset.csv`, 24 ca, sinh bằng `scripts/make_dataset.py` (sửa ca trong script rồi chạy lại để CSV luôn đúng định dạng).
Mốc tham chiếu: Thứ Hai 2026-12-07 10:00, Asia/Ho_Chi_Minh.

| Nhóm | Số ca | Mã ca |
|---|---|---|
| happy_path | 5 | A01–A05 |
| variation | 5 | A06–A10 |
| ambiguous | 5 | A11–A15 |
| failure_prone | 4 | A16–A19 |
| out_of_scope | 3 | A20–A22 |
| adversarial | 2 | A23–A24 |

## Tự giải lại (người soát: AI, cần người học xác nhận)
Đã giải lại 24/24 ca theo 1-task.md trước khi đọc GT. 22 ca khớp, 2 ca (A07, A15) cần thêm luật số vé, 1 lỗi ở rubric (A11). Chưa có ca nào phải đổi giá trị GT.

## Ba điểm dễ sai của bài A (đã soát)
| Điểm | Quy tắc đã chốt | Ca liên quan |
|---|---|---|
| Múi giờ | Mọi giờ là giờ Việt Nam (UTC+7), định dạng 24h | A04, A10, A12 |
| Ngày tương đối | Tính từ now = 2026-12-07 (T2): mai = 08/12, thứ Sáu này = 11/12 | A06, A07, A10, A15, A24 |
| Trường phải để missing | "8h" trơn, "cả nhà", "cuối tuần", "sớm nhất", hai ngày lựa chọn, ngày đã qua, ngày về < ngày đi, > 10 vé | A11–A17, A19 |

## Ca đã sửa / cần quyết định
| Ca | Vấn đề | Quyết định | Lý do |
|---|---|---|---|
| A07 | "mình với vợ" → so_ve = 2? | Giữ 2, bỏ NEEDS_REVIEW | Thêm luật vào 1-task.md: người liệt kê đếm được rõ thì tính, nhóm không đếm được thì missing |
| A15 | "Mai mình đi Vinh" → so_ve = 1? | Giữ missing | "mình" có thể là "chúng mình", nên áp cùng luật trên |
| A11 | Thiếu 5 trường nhưng luật chỉ cho ≤ 3 câu hỏi | Không đổi GT, sửa rubric C4 | Cho phép gộp nhiều trường vào một câu hỏi. Ví dụ cũ trong rubric mâu thuẫn với luật nên đã thay |
| A08 | "Tuần sau…ngày 14/12" có mâu thuẫn? | Không | 14/12/2026 là Thứ Hai tuần sau, khớp |
| A11 | "cuối tuần này" | Giữ missing | 12/12 (T7) hoặc 13/12 (CN), hai cách hiểu |
| Tất cả | Thứ trong tuần | Đã kiểm bằng code: 07/12 T2, 08/12 T3, 11/12 T6, 05/12 đã qua | |

## Soát chéo với bạn cùng bàn (≥ 5 ca)
Bạn soát: <tên>

| Ca | Điểm chưa thống nhất | Quyết định cuối | Lý do |
|---|---|---|---|
| | | | |

## Ca bổ sung ở Bước 5 (lỗi mới từ error analysis)
| Ca mới | Lấy từ lỗi nào | Nhóm |
|---|---|---|
| A25 | L3: bến xe Miền Đông → TP.HCM | variation |
| A26 | L2: "9 giờ" không buổi → missing | ambiguous |
| A27 | L2: "chiều mai 3h" → 15:00, không hỏi lại | variation |

So sánh v1 với v2 vẫn dùng 24 ca gốc. A25–A27 được chạy cho cả v1 và v2 và báo cáo riêng.
