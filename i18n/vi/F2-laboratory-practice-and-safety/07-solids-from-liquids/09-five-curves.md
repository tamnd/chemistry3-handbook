---
title: Năm đường cong trong bảng tính của bạn
source: content/F2-laboratory-practice-and-safety/07-solids-from-liquids/09-five-curves.md
source_hash: 78de9ec5
translator: agent:vi-2026-12
reviewed_by: ""
---

**Bài thực hành trên giấy.** Bạn cần một máy tính có phần mềm bảng tính, hoặc một cây bút chì và một máy tính bỏ túi. Chưa có người nào làm thử trang này. Các con số ở phần "So sánh" là do một chương trình tính ra.

## Câu hỏi

Có người đưa cho bạn năm chất rắn trắng, chất nào cũng lẫn một ít chất bẩn tan tốt. Bạn được làm nguội một dung dịch nóng, hoặc để cho nước bay đi vào không khí. Cách nào hợp với chất nào? Hãy viết ra điều bạn đoán cho cả năm chất trước khi nhìn một con số nào.

::: lab lab:cry-five-curves (Năm đường cong) {kind=data data=solubility-curves}

Đây là những hàng lấy từ cuốn sách của Seidell [@seidell1919]. Những người đo chúng đã làm việc trong khoảng từ năm 1878 đến năm 1914. Vậy các con số đã cũ, và đến cuối bài bạn sẽ thử xem điều đó làm gì với câu trả lời của mình.

| g trong 100 g nước | 0 °C | 20 °C | 50 °C | 80 °C | 100 °C |
| --- | --- | --- | --- | --- | --- |
| Đường | 179,2 | 203,9 | 260,4 | 362,1 | 487,2 |
| Muối ăn | 35,63 | 35,82 | 36,67 | 38,00 | 39,12 |
| Benzoic acid | 0,170 | 0,290 | 0,775 | 2,715 | 5,875 |
| Salicylic acid | 0,124 | 0,200 | 0,642 | 2,258 | 8,116 |

Chất rắn thứ năm là muối Epsom. Bảng của nó đếm theo cách khác: 100 g *dung dịch* bão hoà chứa 26,2 g $\ce{MgSO4}$ ở 20 °C và 38,6 g ở 80 °C. Thư mục `data/F2/solubility-curves/` của bộ sách này có đủ mọi hàng, từ 0 đến 100 °C.

**Việc của bạn.**

1. **Hình dạng.** Chia mỗi hàng cho giá trị của nó ở 80 °C, rồi vẽ bốn dãy tỉ lệ ấy theo nhiệt độ. Có hai đường gần như trùng nhau. Đó là hai đường nào?
2. **Hiệu suất tốt nhất.** Với mỗi chất trong bốn chất, một dung dịch đầy ở 80 °C rồi nguội xuống 20 °C. Bao nhiêu phần chất rắn trở lại, trong trường hợp tốt nhất? Hãy dùng @law:cry-stays-in-solution.
3. **Nước.** Bạn có 10 g mỗi chất. Chúng cần ít nhất bao nhiêu nước 80 °C, và ở 20 °C bao nhiêu gam trở lại?
4. **Chất thứ năm.** Bắt đầu với 100 g dung dịch muối Epsom đầy ở 80 °C. Các tinh thể tách ra ở 20 °C là $\ce{MgSO4.7H2O}$, và 48,8 phần trăm khối lượng của chúng là $\ce{MgSO4}$. Bao nhiêu gam tinh thể tách ra, tính như ở @ex:cry-epsom? Bao nhiêu phần $\ce{MgSO4}$ nằm trong đó?
5. **Xếp loại.** Viết "làm nguội" cho chất nào trở lại hơn hai phần ba, "lấy nước đi" cho chất nào trở lại chưa đến một phần mười, và "cách nào cũng khó" cho những chất còn lại.
6. **Số cũ.** Giá trị mới hơn của salicylic acid ở 25 °C là 2,24 g trong một lít [@pubchemsolubility2026], còn Seidell ghi 2,48 g trong 1000 g dung dịch. Giả sử mọi giá trị lúc lạnh của acid này đều cao quá một phần mười. Nó có đổi chỗ trong danh sách của bạn không?

:::

## So sánh

Hãy tự làm trước đã.

- **Hình dạng.** Đó là hai acid, như ở @fig:cry-lab-five. Trong nước 20 °C, cả hai giữ được khoảng một phần mười những gì chúng giữ ở 80 °C. Đường cong của đường thì còn hơn một nửa, và của muối thì gần như nằm ngang. Vậy độ cao của một đường cong không nói gì về hình dạng của nó: đường tan nhiều gấp 1000 lần salicylic acid, mà lại là chất kém hơn khi làm nguội.

::: figure fig:cry-lab-five {fig=f2-07-lab-five-shapes width=0.9}
Bốn chất rắn, mỗi chất tính bằng phần của lượng mà nước 80 °C giữ được. Khoảng nằm giữa đầu một đường và mức 100 phần trăm là phần tách ra khi dung dịch nguội đi từ đó. Dữ liệu: [@seidell1919].
:::

- **Hiệu suất và nước.** Với 10 g mỗi chất:

| Chất rắn | Nước 80 °C, g | Trở lại ở 20 °C, g | Tỉ lệ |
| --- | --- | --- | --- |
| Đường | 2,8 | 4,4 | 44 % |
| Muối ăn | 26 | 0,6 | 6 % |
| Benzoic acid | 368 | 8,9 | 89 % |
| Salicylic acid | 443 | 9,1 | 91 % |

- **Muối Epsom.** Với $x$ gam tinh thể thì $38{,}6 - 0{,}488x = 0{,}262\,(100 - x)$. Vậy $x = 12{,}4/0{,}226 = \qty{55}{g}$, và chúng chứa 26,8 trong 38,6 g, tức 69 phần trăm. Nếu không có nước trong tinh thể thì tỉ lệ ấy chỉ là 44 phần trăm. Tinh thể mang nước theo, nên việc làm nguội và việc mất nước xảy ra trong cùng một bước.
- **Xếp loại.** Làm nguội: cả hai acid và muối Epsom. Lấy nước đi: muối ăn. Cách nào cũng khó: đường. Hơn một nửa số đường nằm lại trong si rô lạnh, còn nếu bạn lấy nước đi thì si rô đặc hơn, chậm hơn và giữ lại chất bẩn. Bạn có thể làm nguội, thu lấy, lấy bớt nước, rồi lại làm nguội. @exr:cry-second-crop làm đúng như vậy.
- **Số cũ.** Nếu lúc lạnh tan ít hơn một phần mười thì tỉ lệ tăng từ 91 lên 92 phần trăm. Câu trả lời không đổi. Một hiệu suất như thế là 1 trừ đi một số nhỏ, và sai số trong một số nhỏ thì ít gây hại. Với muối thì khác: ở đó hiệu suất là hiệu của hai số gần bằng nhau. Hai hàng của muối trong cuốn sách, từ hai phòng thí nghiệm, cho 5,7 và 6,3 phần trăm.

**Bạn kết luận được gì?** Câu "nó có tan tốt không?" là một câu hỏi sai. Hãy hỏi khi nóng thì tan nhiều gấp mấy lần. Với hai acid thì khoảng mười lần, còn với muối thì 1,06 lần. Mọi điều khác suy ra từ con số ấy.

## Thay đổi một điều

- Cho đầu lạnh là 0 °C và đầu nóng là 100 °C. Chất nào được lợi nhiều nhất? Chúng tôi được 63 phần trăm với đường và 9 phần trăm với muối.
- Nước phải ấm thêm bao nhiêu độ thì tan được gấp đôi? Hãy đọc trên các đường của bạn, bắt đầu từ 50 °C, cho cả hai acid. Chúng tôi được từ 15 đến 20 độ.
- Một chất rắn thứ sáu tan trong nước nóng *ít* hơn trong nước lạnh. Bạn lấy nó ra khỏi dung dịch bằng cách nào?
