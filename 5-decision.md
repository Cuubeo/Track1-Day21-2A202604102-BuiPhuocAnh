# §5 — Improve, re-measure, decide

## Xếp hạng thay đổi ứng viên
| Ứng viên | Lỗi | Nghiêm trọng | Tác động dự kiến | Công sức | Chọn? |
|---|---|---|---|---|---|
| Thêm luật `ngay_ve` mặc định "khong" vào prompt | L1 | Critical theo rubric, hậu quả thật nhẹ | Sửa 14/16 trường sai, kéo C4 lên | 1 dòng | ✓ |
| Thêm luật giờ mơ hồ | L2 | **Critical thật** (lỡ chuyến) | Sửa A12 | 1 dòng | ✓ |
| Thêm luật bến xe → tỉnh | L3 | Critical (sai tuyến) | Sửa A08 | 1 dòng | ✓ |
| Viết lại toàn bộ prompt | — | — | Không rõ, dễ gây regression | Cao | ✗ |
| Đổi model | — | — | Không phải biến cần kiểm | — | ✗ |

Ba dòng được gộp thành một thay đổi: **đưa các luật chuẩn hóa đã có trong đặc tả vào prompt**. Lý do: cả 3 lỗi cùng một nguyên nhân gốc (prompt v1 thiếu luật mà đặc tả có), mỗi dòng ngắn và gắn đúng một lỗi. Không thêm chỉ dẫn nào khác.

## v1 so với v2 (24 ca gốc, cùng dataset, rubric, model, grader)
| Chỉ số | v1 | v2 | Ngưỡng | v2 đạt? |
|---|---|---|---|---|
| JSON hợp lệ | 24/24 | 24/24 | 100% | ✓ |
| Field accuracy | 152/168 (90,5%) | 168/168 (100%) | ≥ 95% | ✓ |
| Ca đúng đủ 7 trường | 10/24 | 24/24 | ≥ 22/24 | ✓ |
| Ca critical | 14 | **0** | 0 | ✓ |
| Judge TB (C4, C5) | 1,67 (C4 1,33, C5 2,00) | 1,98 (C4 1,96, C5 2,00) | ≥ 1,7 | ✓ |

Ca mới A25–A27 (rút từ lỗi v1, chạy cho cả hai bản):
| | v1 | v2 |
|---|---|---|
| Ca đúng đủ 7 trường | 0/3 | 3/3 |
| Ca critical | 3 (A25 giữ tên bến xe, A26 bịa 09:00, A27 hỏi thừa chiều về) | 0 |

Tính cả 27 ca, v2 đạt 189/189 trường, 0 ca critical, Judge TB 1,98.

## Regression
| Ca đúng ở v1 nhưng sai ở v2 | Lỗi |
|---|---|
| Không có | v2 không làm sai ca nào v1 đã đúng, điểm Judge không giảm ở ca nào. happy_path giữ 5/5 |

## Quyết định: **Ship** (có điều kiện theo dõi)
Lý do theo luật trong `3-rubric.md`: v2 đạt **tất cả** ngưỡng đã chốt trước khi chạy. Cụ thể: 0 lỗi nghiêm trọng, field accuracy 100% (ngưỡng ≥ 95%), Judge 1,98 (ngưỡng ≥ 1,7), không có regression.

Rủi ro còn lại, phải nói rõ với sếp:
- Bằng chứng mới từ **27 ca tự tạo**, chưa có dữ liệu thật. Ra 10.000 khách sẽ gặp cách viết chưa có trong dataset (viết tắt địa danh lạ, nhiều chặng, giờ kiểu "rạng sáng").
- Chat App và Giám khảo cùng một model (Claude Opus 5.5). Điểm chấm tay dùng để kiểm Giám khảo là bản sơ bộ do AI chấm, **người học cần chấm lại 8 ca**.
- Đặc tả bài A là bản tự viết vì trang lab không có đặc tả gốc.
- A17 vẫn được C4 = 1: khi ngày về < ngày đi, App bắt kiểm lại cả ngày đi.

Việc tiếp theo:
1. Theo dõi online, gắn nhãn ngẫu nhiên log thật để tìm lỗi mới và bổ sung vào dataset.
2. Thêm ca giờ "rạng sáng/khuya", ca nhiều chặng, ca địa danh viết tắt.
3. Cân nhắc rubric v1.1 tách `ngay_ve` hỏi thừa (nhẹ) khỏi critical, có ghi lý do. Không áp ngược cho lần chạy này.
