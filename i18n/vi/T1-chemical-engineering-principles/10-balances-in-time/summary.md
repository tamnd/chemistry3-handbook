---
title: Tóm tắt
source: content/T1-chemical-engineering-principles/10-balances-in-time/summary.md
source_hash: 4922f466
translator: agent:vi-2026-12
reviewed_by: ""
---

Một phép cân bằng, và một chiếc đồng hồ bên cạnh nó. @fig:tim-summary-in-time gom cả chương vào một trang.

::: figure fig:tim-summary-in-time {fig=t1-10-summary-in-time width=1}
Cả chương thành một tấm thẻ: một cái hộp với hai mũi tên, và bốn câu bạn có thể hỏi nó.
:::

- *Nó thay đổi nhanh đến đâu?* Bằng phần vào trừ phần ra, ngay lúc này (@thm:tim-content).
- *Khi nào mực nước cao nhất?* Ở chỗ hai dòng cắt nhau, không phải ở chỗ dòng vào lớn nhất (@sec:tim-two-flows).
- *Phần tích lại* là diện tích giữa hai dòng chảy.
- *Mực chất lỏng không phải là khối lượng.* Một chất lỏng ấm lên thì dâng lên mà không thêm một kilôgam nào (@sec:tim-texas-city).
- *Thời gian lưu trung bình* trong một cái bể là lượng chứa chia cho dòng chảy (@def:tim-mean-time).
- *Một bể khuấy đều được rửa sạch dần* theo những phần bằng nhau trong những khoảng thời gian bằng nhau. Sau một thời gian lưu trung bình còn 37 phần trăm, sau ba lần còn 5 phần trăm (@thm:tim-washout).
- *Từng bước thì rửa sạch hơn* một bể khuấy đều có dòng chảy qua (@sec:tim-steps-or-smooth).
- *Cái đuôi của đường cong* nói rằng có một phần bể không được khuấy (@sec:tim-dead-corner).
- *Nó đứng yên ở đâu?* Hãy vẽ vào và ra theo lượng chứa, rồi tìm giao điểm (@sec:tim-crossing). Đôi khi không có giao điểm nào.
- *Nếu một phần cố định ra đi* thì chỗ dừng là dòng vào nhân thời gian lưu trung bình, và sau ba lần thời gian ấy bạn đã đến nơi (@thm:tim-to-rest).
- *Nhiệt cũng theo cách ấy.* Nhiệt độ là mực nước của nó, và $m\,c_p$ cho biết cái chậu rộng đến đâu (@thm:tim-energy).
- *Khởi động mất khoảng ba lần thời gian lưu trung bình,* và các hộp nối nhau thì phải chờ nhau (@sec:tim-start-up).
- *Đọc ngược:* độ dốc của lượng chứa là hiệu của các dòng (@sec:tim-slope).
- *Từ một đường cong* bạn được thời gian lưu trung bình, không được dòng chảy. Muốn có dòng chảy, bạn cần kích thước của cái hộp (@sec:tim-cannot-say).

## Kí hiệu và công thức

| Kí hiệu hoặc công thức | Ý nghĩa | Ở đâu |
| ------------------------------------- | ---------------------------------- | ---------------- |
| $\dfrac{\mathrm{d}m}{\mathrm{d}t} = \dot m_\mathrm{in} - \dot m_\mathrm{out}$ | lượng chứa thay đổi, không có phản ứng | @eq:tim-content |
| $\tau = V/\dot V$ | thời gian lưu trung bình | @eq:tim-tau |
| $c = c_0\,\mathrm{e}^{-t/\tau}$ | bể khuấy đều được rửa sạch dần | @eq:tim-washout |
| $h$, $k\sqrt{h_\infty} = \dot V_\mathrm{in}$ | mực nước, và chỗ bể bị rò đứng yên | @eq:tim-rest-level |
| $m = \dot m_\mathrm{in}\tau\,(1 - \mathrm{e}^{-t/\tau})$ | cái hộp đầy lên trong khi một phần cố định ra đi | @eq:tim-to-rest |
| $m\,c_p\,\dfrac{\mathrm{d}T}{\mathrm{d}t} = \dot Q_\mathrm{in} - \dot Q_\mathrm{out}$ | cái hộp khuấy đều nóng dần lên | @eq:tim-energy |

## Năm câu hỏi cho ngày mai

Hãy trả lời khi đã gấp sách, sau một ngày. Nếu câu nào không nhớ ra, hãy trở lại mục ghi trong ngoặc.

1. Dòng vào giảm mà mực nước lên. Làm sao có thể như vậy? (@sec:tim-two-flows)
2. Một cái bể có thời gian lưu trung bình 10 phút. Bạn nói gì với người muốn dùng bể sạch sau 10 phút? (@sec:tim-mean-time)
3. Làm thế nào để tìm một trạng thái dừng mà không giải phương trình, và làm sao thấy được nó bền? (@sec:tim-crossing)
4. Vì sao phòng rộng hơn rốt cuộc không làm cho không khí tốt hơn? (@sec:tim-fixed-share)
5. Một đường cong mỗi giờ giảm đi cùng một phần. Bây giờ bạn biết gì, và còn chưa biết gì? (@sec:tim-cannot-say)
