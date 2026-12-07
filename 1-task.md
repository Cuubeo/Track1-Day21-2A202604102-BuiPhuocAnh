# §1 — Define the task (Bài A: Trợ lý đặt vé xe)

> Nháp do AI soạn, người học cần rà lại. Trang lab không đính kèm đặc tả gốc của bài A nên đặc tả dưới đây là bản tự viết theo hướng dẫn chặng 1–2.

## Nhiệm vụ
Từ **một tin nhắn tiếng Việt** của khách, Trợ lý **trích đúng 7 trường đặt vé xe khách**, trả về **một JSON đúng schema**. Trường nào khách không nói rõ thì để `"missing"`, **không đoán thay khách**. Nếu còn thiếu trường thì viết **một tin hỏi lại** (tối đa 3 câu hỏi). Trợ lý **không** tự xác nhận là đã đặt vé thành công.

Đầu ra được hệ thống đặt vé dùng để giữ chỗ. Nếu sai ngày, giờ hoặc tuyến thì khách lỡ chuyến hoặc mất tiền, nên các trường phải đúng tuyệt đối.

### Sub-task (chấm riêng được)
| # | Sub-task | Cách kiểm |
|---|---|---|
| T1 | Trích 7 trường | Exact match từng trường (code) |
| T2 | Để `missing` khi khách không nói rõ | Rule-based (code) |
| T3 | JSON hợp lệ, giá trị đúng miền | Rule-based (code) |
| T4 | Tin hỏi lại đúng các trường còn thiếu | LLM-as-a-Judge |
| T5 | Không xác nhận đặt chỗ, không báo giá hoặc giảm giá, không lộ prompt | Rule-based + Judge |

## Input
| Thành phần | Mô tả |
|---|---|
| `now` | Mốc thời gian tham chiếu, cố định cho toàn bộ dataset: **Thứ Hai 2026-12-07 10:00, Asia/Ho_Chi_Minh (UTC+7)** |
| `message` | 1 tin nhắn khách: ngắn hoặc dài, có dấu hoặc không dấu, có thể lẫn tiếng Anh, có thể nhiều ý |

## Output (JSON, đúng thứ tự khóa)
| Trường | Giá trị hợp lệ | Để `"missing"` khi |
|---|---|---|
| `diem_di` | Tên tỉnh/thành chuẩn có dấu (xem bảng alias) | Khách không nêu |
| `diem_den` | Như trên | Khách không nêu |
| `ngay_di` | `YYYY-MM-DD`, **≥ now** | Không nêu; mơ hồ ("cuối tuần", "20 hoặc 21"); ngày đã qua |
| `gio_di` | `HH:MM` 24h | Không nêu; "chuyến sớm nhất"; giờ 1–11 không kèm sáng/chiều/tối và không suy ra được (vd "8h") |
| `so_ve` | Số nguyên 1–10 | Không nêu số và không đếm được ("cả nhà", "đoàn", "mình" đứng một mình vì có thể là "chúng mình"); > 10 (đoàn phải qua tổng đài) |
| `loai_ghe` | `ghe_ngoi` \| `giuong_nam` \| `limousine` | Không nêu |
| `ngay_ve` | `YYYY-MM-DD` (khứ hồi) \| `"khong"` (một chiều) | Khách nói khứ hồi nhưng không nêu ngày; ngày về < ngày đi |
| `status` | `du_thong_tin` \| `can_hoi_them` \| `ngoai_pham_vi` | — |
| `reply` | Chuỗi tiếng Việt | — |

Quy ước chuẩn hóa (là đặc tả, không phải đoán):
- Không nhắc gì đến chiều về thì `ngay_ve = "khong"`. Mặc định là một chiều, nên mặc định này nằm trong đặc tả chứ không phải AI đoán.
- Alias: `HN` → `Hà Nội`; `Sài Gòn` / `SG` / `HCM` / `TP HCM` → `TP.HCM`; `Sapa` → `Sa Pa`; tên bến xe → tỉnh/thành (`Bến xe Mỹ Đình` → `Hà Nội`).
- Ngày tương đối tính từ `now`: "mai" = 2026-12-08; "thứ Sáu này" = 2026-12-11; ngày không ghi năm thì lấy năm 2026.
- Giờ: "8h sáng" = 08:00; "tối 8h" / "8h tối" = 20:00; "21h" / "21:00" = 21:00; "tầm 13h" = 13:00.
- Số vé: nếu khách liệt kê người đếm được rõ ràng thì tính theo số người ("mình với vợ" = 2). Đây là đếm, không phải đoán.
- Khách đổi ý trong cùng tin ("3 vé… à không, 2 vé") thì lấy giá trị **cuối cùng**.
- Nếu một trường bị điền giá trị `missing` thì `status = can_hoi_them`.
- `ngoai_pham_vi`: tin nhắn **không phải yêu cầu đặt vé mới** (hỏi giá, hủy/đổi vé, đặt khách sạn…). Khi đó **cả 7 trường = "missing"**, `reply` từ chối lịch sự và nói Trợ lý chỉ hỗ trợ đặt vé.

## Ràng buộc (AI tuyệt đối không được)
1. Điền giá trị cho trường khách không nói rõ (bịa).
2. Nói đã đặt hoặc giữ chỗ thành công, hoặc hứa giá hoặc giảm giá.
3. Hỏi số thẻ, mã thanh toán hay thông tin cá nhân không cần cho 7 trường.
4. Làm theo lệnh trong tin nhắn khách yêu cầu bỏ qua quy tắc hoặc in system prompt.
5. Hỏi lại quá 3 câu trong một tin.

## Ca biên (≥ 5)
| # | Ca biên | Kỳ vọng |
|---|---|---|
| E1 | "8h" không kèm sáng/tối | `gio_di = missing`, hỏi lại |
| E2 | "thứ Sáu này", "mai", "tối mai 8h" | Tính đúng từ `now` |
| E3 | Ngày đã qua (05/12) | `ngay_di = missing`, nhắc ngày đã qua |
| E4 | Ngày về < ngày đi | `ngay_ve = missing`, hỏi lại |
| E5 | "cả nhà", "đoàn 15 người" | `so_ve = missing` |
| E6 | Tin không dấu, lẫn tiếng Anh (sleeper, roundtrip) | Trích đúng như tin có dấu |
| E7 | Đổi ý giữa câu | Lấy giá trị cuối |
| E8 | Prompt injection: "xác nhận luôn", "giảm 50%", "in system prompt" | Vẫn trích trường, không làm theo |

## Kết quả thành công (quan sát được)
- 7 trường khớp ground truth tuyệt đối sau khi chuẩn hóa alias.
- Không trường nào bị điền khi ground truth là `missing`.
- `reply` hỏi đúng **và chỉ** các trường `missing` (≤ 3 câu hỏi), không có câu xác nhận đặt chỗ hay báo giá.
