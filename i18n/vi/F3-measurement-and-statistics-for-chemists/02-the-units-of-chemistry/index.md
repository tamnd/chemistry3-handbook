---
title: Đơn vị trong hoá học
source: content/F3-measurement-and-statistics-for-chemists/02-the-units-of-chemistry/index.md
source_hash: 9bf65851
translator: agent:vi-2026-12
reviewed_by: ""
---

Tối 23 tháng 7 năm 1983, một chiếc Boeing 767 của hãng Air Canada đang bay cao trên miền trung Canada, trên đường đến Edmonton. Bỗng một đồng hồ báo áp suất nhiên liệu ở bên trái xuống thấp. Vài phút sau, động cơ trái tắt, rồi đến động cơ phải. Chiếc máy bay giờ chỉ còn là một chiếc tàu lượn, ở độ cao gần 11 km, chở 69 người.

Cơ trưởng cũng là người lái tàu lượn. Ông đưa máy bay xuống một căn cứ không quân cũ gần thị trấn Gimli, và không ai bị thương nặng. Cả hai thùng nhiên liệu đều cạn khô [@lockwood1985, pages 28 and 29].

Làm sao một chiếc máy bay mới lại hết nhiên liệu giữa chuyến bay? Khi rời Montreal, các đồng hồ nhiên liệu trong buồng lái không hiện gì. Theo quy định thì máy bay phải ở lại mặt đất, nhưng một chuỗi hiểu lầm đã để nó cất cánh. Vì vậy phi hành đoàn và thợ máy ở Montreal đo nhiên liệu bằng tay, với những cây que nhúng trong thùng. Sau đó họ làm một phép tính, và uỷ ban điều tra đã ghi lại từng bước [@lockwood1985, pages 41 and 42]:

| Bước | Các con số |
| --------------------------------- | --------------------------- |
| Nhiên liệu trong hai thùng | 3924 + 3758 = 7682 |
| Nhân với hệ số của ngày hôm đó | 7682 × 1,77 = 13 597 |
| Cần cho chuyến bay | 22 300 |
| Vậy còn thiếu | 22 300 − 13 597 = 8703 |
| Chia cho hệ số của ngày hôm đó | 8703 ÷ 1,77 = 4917 |

Họ làm tròn con số cuối lên và yêu cầu bơm 5000 lít. Hãy bấm máy tính kiểm tra lại. Phép tính không sai chỗ nào, và các cây que cũng đọc đúng. @fig:usi-opening cho thấy chuyện gì đã xảy ra.

::: figure fig:usi-opening {fig=f3-02-opening width=0.85}
Nhiên liệu khi máy bay rời Montreal. Cột thứ nhất là lượng chuyến bay cần, cột thứ hai là lượng mà phép tính nói, cột thứ ba là lượng có thật trong thùng. Số liệu từ [@lockwood1985, pages 41 and 42].
:::

Trong thùng chưa có đến một nửa số nhiên liệu cần thiết. Cái gì đã sai?

1. Hệ số 1,77 sai. Không chất lỏng nào như thế lại có con số ấy.
2. Cách tính sai. Không thể từ thể tích mà ra khối lượng.
3. Trong bảng thiếu một thứ, và thiếu nó thì không ai nói được phép tính đúng hay sai.

Trước khi chọn, hãy nhìn lại bảng một lần nữa. Con số nào trong đó cũng đúng, và bước nào cũng là phép tính bạn đã học ở trường. Nhưng không có chỗ nào trong bảng nói 7682, 13 597 hay 22 300 là 7682, 13 597 hay 22 300 *cái gì*.

Hoá học đầy những phép tính như vậy. Dược sĩ đi từ số gam muối đến một túi dịch truyền 0,9 phần trăm. Bác sĩ này đọc lượng đường trong máu theo một đơn vị, bác sĩ kia theo đơn vị khác. Một thị trấn đo nitrate trong nước máy, rồi so với một giới hạn chỉ tính riêng phần nitơ. Trong chương này bạn học cách để cho đơn vị nghĩ giúp mình một phần. Đơn vị cho biết phải chia theo chiều nào, chỉ ra chỗ còn thiếu, và nhiều khi nói ngay rằng một kết quả không thể đúng.

## Mục tiêu

Sau chương này bạn có thể:

- mang đơn vị theo suốt một phép tính và để chúng tìm ra chỗ sai;
- nói hệ số nào giữa các đơn vị là chính xác, hệ số nào thuộc về một chất trong một ngày;
- nói từ năm 2019 mỗi đơn vị cơ bản được ấn định bằng gì, và một chiếc cân nhận ra điều gì của sự thay đổi ấy;
- đổi qua lại giữa phần khối lượng, mg/L, mmol/L và "nitơ trong nitrate" mà không cần học thuộc quy tắc nào;
- thử một công thức bằng thứ nguyên, và thử một kết quả bằng độ lớn của nó.

## Bạn đã sẵn sàng chưa?

1. Một món nước uống 200 g có 3 g muối. Đó là bao nhiêu phần trăm?
2. 90 g nước là bao nhiêu mol, nếu khối lượng mol là 18,0 g/mol? Tập S15 nói về mol.
3. Tính $(2\times10^{-3})\times(5\times10^{-4})$.
4. Viết 12,4 mm theo xentimét, và nói cái gì lớn lên, cái gì nhỏ đi. @sec:a-number-times-a-unit có câu trả lời.

Đáp án: 1,5 phần trăm; 5,0 mol; $1\times10^{-6}$; 1,24 cm, đơn vị lớn lên mười lần còn con số nhỏ đi mười lần.

## Dự đoán

Một máy đo cho biết lượng đường trong một giọt máu: 100. Ở nước khác, một máy thứ hai nhận một giọt từ chính ngón tay ấy và hiện 5,6. Cả hai máy đều tốt. Có phải một trong hai giọt ngọt hơn không? Trước khi trả lời, bạn sẽ hỏi gì? Hãy viết ra. Ta sẽ trở lại chuyện này ở @sec:usi-grams-or-moles.
