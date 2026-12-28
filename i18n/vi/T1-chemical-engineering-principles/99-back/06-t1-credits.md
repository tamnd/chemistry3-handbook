---
title: Hình ảnh, dữ liệu và đi tiếp đến đâu
source: content/T1-chemical-engineering-principles/99-back/06-t1-credits.md
source_hash: 72fe3e9e
translator: agent:vi-2026-12
reviewed_by: ""
---

## Các hình

Trong tập này có hai hình là ảnh chụp, và do người khác chụp. Mỗi ảnh có một trang trong thư mục `photos` của kho mã nguồn, kèm nguồn của nó.

| Ảnh | Ai làm ra | Giấy phép | Ở đâu |
| ------------------------------ | -------------------- | ---------------- | ------------------ |
| Một nhà máy đường ở Alma, Louisiana, 2008, đã cắt bớt và thu nhỏ | Sf46 | phạm vi công cộng | @fig:pla-opening-mill |
| Nhà máy đường Bryant ở Florida, 1963, đã cắt bớt và thu nhỏ | USDA-ARS Sugarcane Field Station | phạm vi công cộng | @fig:pla-photo-with-outlines |

Các chương trình của sách vẽ ra mọi hình khác, và mỗi chương trình nằm trong thư mục `figs/T1`. Chỗ nào lời chú thích nói "hình vẽ" hoặc "tự nghĩ ra" thì hình ở đó chỉ để cho bạn ý tưởng. Các chương trình có giấy phép MIT, và bạn được sửa chúng.

Phần chữ có giấy phép CC BY-NC-SA 4.0: bạn được chia sẻ và sửa đổi, với điều kiện ghi rõ nguồn, không bán, và khi đưa cho người khác thì giữ nguyên các điều kiện này.

## Dữ liệu

Mỗi bộ số liệu nằm trong `data/T1`, kèm một chương trình lấy nó về hoặc làm ra nó, một ghi chú về giấy phép và một ghi chú về các sai số của nó. Cột giữa nói các con số do người ta đo hay do một chương trình làm ra.

| Thư mục | Trong đó có gì | Nguồn |
| ------------------------ | ---------------------------------------- | ---------------------------- |
| `ammonia-and-gas` | giá ammonia và giá khí thiên nhiên, từ 2015 đến 2025, do các cơ quan thu thập | [@usgsnitrogen2026; @eurostatgas2026] |
| `boiler-days` | 120 ngày của một nồi hơi | của chúng tôi, tự nghĩ ra |
| `cement-countries` | xi măng và lượng carbon dioxide của nó năm 2024, theo từng nước, do người khác ước tính | [@andrew2026; @usgscement2025] |
| `kettle` | khối lượng của một ấm nước, từng phút một | của chúng tôi, tự nghĩ ra |
| `mill-day` | một ngày của một nhà máy đường | của chúng tôi, tự nghĩ ra |
| `room-co2` | carbon dioxide trong một văn phòng, đo từng phút | [@candanedo2016] |
| `two-stations` | một ngày không khí ấm và ẩm ở hai trạm thời tiết, đo từng giờ | [@dwdcdc2026] |
| `water-steam` | nước và hơi nước, từ 5 đến 200 °C | của chúng tôi, tính bằng [@iapws2012] |

Giá khí, xi măng, văn phòng và hai trạm thời tiết có giấy phép CC BY 4.0. Vì vậy ai đưa các số liệu ấy cho người khác thì phải ghi nguồn. Các con số của Cục Khảo sát Địa chất Hoa Kỳ thuộc phạm vi công cộng. Có một bộ số liệu cũ nằm trong thư mục của Tập P3: `zawidzki-1900`, áp suất của một hỗn hợp mà Jan von Zawidzki đã đo vào năm 1900.

Chúng tôi chịu ơn nhiều người đã đọc đồng hồ đo từng giờ, rồi đặt các con số ở nơi ai cũng xem được.

## Lời văn

Chương nào cũng kết thúc bằng phần ghi chú riêng, nơi một lời khẳng định hay một câu chuyện có nguồn của nó, và bằng danh sách các tài liệu mà chương trích dẫn. Những quan niệm sai trong các khung lấy từ các nghiên cứu với người học, nếu có nghiên cứu như vậy. Khung nào không có thì nói rõ là không có.

## Đi tiếp đến đâu

Không phải tập nào ở sau những cánh cửa này cũng đã viết xong. Kế hoạch của bộ sách nằm ở github.com/tamnd/chemistry3-handbook, và ở đó có ghi tập nào đã sẵn sàng.

- *Trong các hộp có gì, và chúng phải lớn bao nhiêu?* Tập T2, về các hiện tượng truyền và các quá trình đơn vị, mở chúng ra.
- *Lò phản ứng phải lớn bao nhiêu?* Tập T6, về kĩ thuật phản ứng hoá học, hỏi mọi chuyện đi nhanh đến đâu.
- *Ai giữ các con số ở đúng chỗ của chúng?* Tập T8, về thiết kế, điều khiển và an toàn của quy trình, có các bộ điều khiển và nhiều điều mà sách này đã bỏ qua.
- *Một sản phẩm làm thế giới tốn những gì, từ quặng đến thùng rác?* Tập T3, về hoá học xanh, đi theo nó suốt cả đời.
- *Người ta làm phân bón, acid và chất dẻo đến hàng triệu tấn bằng cách nào?* Tập T4, về hoá học công nghiệp, đi qua các quy trình lớn.
- *Có làm được ammonia mà không cần khí thiên nhiên không?* Tập T20, về ammonia xanh và phân bón ít carbon, làm các phép tính ấy. Tập T21 cũng hỏi như vậy về việc thu giữ carbon dioxide.
- *Nếu cái bể là một cái hồ, hay lớp không khí trên một thành phố thì sao?* Tập E1 và Tập E2 làm cùng những phép cân bằng ấy ở ngoài trời.
- *Vì sao một chất lỏng sôi ở nhiệt độ này mà không ở nhiệt độ khác?* Tập P3 có các lí do.

Hoặc hãy cầm bút chì và bắt đầu ngay ở nhà. Vẽ một đường bao quanh căn bếp, rồi tìm mũi tên mà bạn đã quên.
