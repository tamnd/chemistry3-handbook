---
title: Một electron đi qua ranh giới nhanh đến đâu?
source: content/P7-electrochemistry/07-how-fast-does-an-electron-cross/index.md
source_hash: 9a2b3d36
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:btv-opening-fuel-cell-curve {fig=p7-07-opening-fuel-cell-curve width=1}
Điện áp trung bình của mười pin nhiên liệu theo dòng điện qua mỗi xentimét vuông, ở khoảng 70 °C. Hai ô vẽ cùng mười lăm chấm. Bên trái: trục thường. Bên phải: trục mà mỗi nấc là một hệ số mười. Số liệu của [@fensterle2026], CC BY 4.0; mỗi chấm là trung bình của lượt đi xuống và lượt đi lên.
:::

Nối một sợi dây vào một điện áp thì có dòng điện chạy. Muốn dòng điện gấp mười thì cần điện áp gấp mười. Ta gọi một thứ như thế là một điện trở.

Bây giờ hãy nhìn chỗ kim loại chạm vào nước, nơi một electron phải đi qua. Thêm 0,1 V, và dòng điện có thể lớn gấp *bảy lần*. Thêm 0,1 V nữa, và nó lại lớn gấp bảy lần nữa. Sau cả một vôn, ta sẽ ở 280 triệu lần. Không sợi dây nào làm thế. Nếu bạn gọi ranh giới này là một điện trở, thì đó là một điện trở cứ mỗi lần bạn nhìn lại đổi giá trị.

Các chấm trong @fig:btv-opening-fuel-cell-curve đến từ một lần thử mười pin nhiên liệu, với những tấm lớn cỡ dùng cho xe tải nặng [@fensterle2026]. Hydrogen vào ở một phía và không khí vào ở phía kia. Từ chấm đầu đến chấm cuối, dòng điện tăng 54 lần. Trong một sợi dây, số vôn mất đi cũng sẽ tăng 54 lần. Ở đây, tất cả chỉ tốn một phần tư vôn. Bên trái, đường cong chẳng giống thứ gì bạn biết. Bên phải, với một trục tính bằng luỹ thừa của mười, nó bắt đầu gần như là một đường thẳng.

Một đường thẳng trên trục luỹ thừa của mười có nghĩa là những bước điện áp bằng nhau *nhân* dòng điện lên. Vậy ở ranh giới giữa kim loại và nước có một thứ không cộng. Nó nhân. Cái gì mà nhạy đến thế?

Trong hoá học, bạn đã gặp một thứ cư xử như vậy. Làm ấm một phản ứng lên vài độ thì nó có thể chạy nhanh gấp đôi, vì có một ngọn đồi năng lượng chắn lối, và chỉ một số ít cuộc gặp có đủ năng lượng để vượt qua. Trong chương này, một điện áp làm ngọn đồi xê dịch.

## Mục tiêu

Sau chương này, bạn có thể:

- nói vì sao dòng điện có thể chạy cả hai chiều ở một kim loại trong khi đồng hồ chỉ 0, và dòng trao đổi là gì;
- lập phương trình Butler-Volmer từ một ngọn đồi mà điện áp làm nghiêng;
- nói ở 5, 40 và 200 mV thì cần dạng nào trong ba dạng của nó;
- đọc hai con số từ một đường Tafel, và nói cái gì làm hỏng một đường như thế;
- nói con số $\alpha$ là gì, và không phải là gì;
- giải thích vì sao cùng một phản ứng cần một phần mười vôn trên kim loại này và cả một vôn trên kim loại kia.

## Bạn đã sẵn sàng chưa?

1. Đỉnh ngọn đồi của một phản ứng thấp đi 5,7 kJ/mol. Ở 25 °C, phản ứng nhanh lên bao nhiêu lần? Xem @eq:pas-height.
2. Điện thế của một kim loại tăng 0,10 V. Năng lượng của một mol electron trong nó đổi bao nhiêu, và theo chiều nào? Xem @def:sit-electrochemical-potential.
3. Một điện cực đang nghỉ. Khi đó hai tổng nào bằng nhau? Xem @law:sit-equal-at-rest.
4. Một cái chai đậy kín chứa nửa chai nước, và mực nước không đổi. Có chút nước nào bay hơi không?

Câu trả lời là: (1) $\mathrm{e}^{5{,}7/2{,}48} = 10$ lần. (2) $96{\,}485 \times 0{,}10 = 9650$ J/mol, tức là 9,65 kJ/mol. Electron mang điện tích âm, nên năng lượng của chúng *giảm*. (3) Tổng thế điện hoá của mọi thứ đi vào phản ứng và tổng thế điện hoá của mọi thứ đi ra. (4) Có, lúc nào cũng có, và cũng bấy nhiêu quay trở lại. Câu trả lời thứ tư này chính là mục đầu tiên.

## Dự đoán

Một điện cực đứng cách điện thế lúc nghỉ của nó 100 mV, và có dòng điện đi qua nó. Bạn tăng khoảng cách lên gấp đôi, thành 200 mV. Mọi thứ khác giữ nguyên, và trong nước có thừa mọi chất cần thiết. Dòng điện sẽ ra sao?

- **A.** Nó gấp đôi.
- **B.** Nó gấp bốn.
- **C.** Nó gấp bảy.

Hãy viết ra chữ bạn chọn và một lí do. Rồi viết ra bạn sẽ nói gì cho bước từ 5 mV lên 10 mV. @sec:btv-far-out sẽ trở lại cả hai câu.
