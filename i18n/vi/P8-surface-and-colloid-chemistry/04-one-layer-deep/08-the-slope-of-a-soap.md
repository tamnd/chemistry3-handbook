---
title: Độ dốc của một xà phòng
source: content/P8-surface-and-colloid-chemistry/04-one-layer-deep/08-the-slope-of-a-soap.md
source_hash: 4e551df9
translator: agent:vi-2026-12
reviewed_by: ""
---

**Bài thực hành trên giấy.** Bạn cần bảng dưới đây, hoặc tệp `data/E1/sds-cmc`, và một máy tính bỏ túi hay một bảng tính. Các giá trị lấy từ một bảng của một viện quốc gia, nơi đã tập hợp và đánh giá các phép đo của nhiều người [@mukerjee1971].

## Câu hỏi {#sec:lyr-which-window}

Một phân tử sodium dodecyl sulfate có bao nhiêu chỗ ở mặt nước? @ex:lyr-gibbs cho 0,49 nm². Nhưng phải có người chọn những điểm cho đường thẳng ấy. **Kết quả phụ thuộc vào sự lựa chọn này đến đâu?**

Trước hết hãy viết một lời đoán. Nếu hai người tự chọn điểm riêng, hai diện tích của họ sẽ khác nhau khoảng ______ phần trăm.

::: lab lab:lyr-slope-of-sds (Độ dốc của một xà phòng) {kind=data data=E1/sds-cmc materials=none}

| $c$, mmol/L | $\gamma$, mN/m | $c$, mmol/L | $\gamma$, mN/m | $c$, mmol/L | $\gamma$, mN/m |
| -------- | -------- | -------- | -------- | -------- | -------- |
| 4,91 | 48,8 | 7,50 | 41,5 | 9,85 | 39,6 |
| 4,91 | 48,7 | 7,77 | 40,8 | 11,6 | 39,3 |
| 5,74 | 46,2 | 8,08 | 40,3 | 14,1 | 39,0 |
| 6,37 | 44,4 | 8,40 | 40,0 | 18,1 | 38,9 |
| 7,05 | 42,9 | 8,63 | 40,0 | 27,3 | 38,4 |
| 7,22 | 42,3 | 9,01 | 39,8 | 48,1 | 37,5 |
| 7,42 | 41,7 | | | 75,8 | 36,8 |

Table: Sức căng của sodium dodecyl sulfate trong nước ở 25 °C [@mukerjee1971]. Đây là 20 trong 30 giá trị. Mười giá trị còn lại nằm giữa 12 và 41 mmol/L.

**Việc của bạn.**

1. Vẽ $\gamma$ theo $\ln c$. Đánh dấu những điểm bạn sẽ dùng cho một đường thẳng, và viết ra vì sao bạn dừng ở chỗ bạn dừng.
2. Tìm độ dốc, trước hết bằng thước, rồi bằng một đường bình phương tối thiểu.
3. Tính lượng dư bề mặt và diện tích cho mỗi phân tử theo @eq:lyr-gibbs với $m=2$.
4. Thêm điểm kế tiếp nằm ngoài cửa sổ của bạn, rồi ba điểm kế tiếp, rồi tất cả cho đến 10 mmol/L. Diện tích thay đổi thế nào?
5. Bây giờ chỉ lấy những điểm trên 8,3 mmol/L. Diện tích nào hiện ra? Nó có thể đúng không?
6. Cho biết diện tích của bạn kèm một sai số. Nói xem sai số ấy chứa gì và bỏ qua gì.
7. Kéo dài đường thẳng của bạn về bên trái đến khi nó gặp 72 mN/m, sức căng của nước sạch. Điều đó xảy ra ở nồng độ nào? Trước chỗ ấy, đường cong thật phải làm gì?

:::

Hãy tự làm trước. Phần còn lại của trang có kết quả của chúng tôi.

## So sánh {#sec:lyr-compare-the-slope}

| Cửa sổ, mmol/L | Số điểm | Độ dốc, mN/m | Diện tích với $m=2$, nm² |
| ---------------- | -------- | ---------------- | ---------------- |
| dưới 6,5 | 4 | −16,6 ± 0,3 | 0,50 |
| dưới 7,6 | 8 | −16,9 ± 0,3 | 0,49 |
| dưới 8,1 | 10 | −17,1 ± 0,2 | 0,48 |
| dưới 8,5 | 11 | −16,8 ± 0,3 | 0,49 |
| 6 đến 7,6 | 5 | −17,7 ± 1,2 | 0,46 |
| dưới 10 | 14 | −14,8 ± 0,8 | 0,56 |
| trên 8,3 | 20 | −1,3 ± 0,04 | 6,2 |

Table: Các đường thẳng của chúng tôi qua cả 30 giá trị. Sai số là sai số chuẩn của độ dốc.

**Cửa sổ hầu như không quan trọng, miễn là nó kết thúc ở chỗ gập.** Khi đầu trên đi từ 6,5 đến 8,5 mmol/L, diện tích vẫn ở giữa 0,48 và 0,50. Thêm ba điểm nữa thì nó nhảy lên 0,56. Hãy nhìn các điểm quanh đường thẳng ấy: chúng lệch khỏi đường đến 1,6 mN/m, còn với đường tốt thì chỉ lệch trong vòng 0,3. *Đồ thị của những phần dư cho thấy một cửa sổ sai rõ hơn $R^2$.*

**Cửa sổ phía trên chỗ gập cho kết quả vô lí.** Một diện tích 6 nm² cho mỗi phân tử sẽ là một khí phẳng có áp suất màng 0,7 mN/m. Áp suất màng đo được ở đó là 32. Vậy ở đó không dùng @eq:lyr-gibbs theo cách này được. Phương trình ấy cần nồng độ của các phân tử đơn lẻ, mà phía trên chỗ gập, xà phòng mới đi vào nơi khác. Chương 8 kể nó đi đâu (@sec:mcl-below).

**Sai số.** Tám điểm cho 0,49 nm² với sai số chuẩn 0,01. Việc chọn cửa sổ thêm vào khoảng 0,02. Câu trả lời của chúng tôi là $0{,}49\pm0{,}02\ \text{nm}^2$. Nó bỏ qua những gì sai ở chính công thức. Các ion trong nước cảm thấy nhau, nên thế hoá học không theo đúng $\ln c$. Với phép hiệu chỉnh thường dùng cho một muối loãng, cũng tám điểm ấy cho 0,47 nm². Hệ số 2 là một quyết định lớn hơn hẳn: thiếu nó, kết quả chỉ còn một nửa.

**Về bên trái.** Đường thẳng gặp 72 mN/m ở 1,2 mmol/L. Dưới nồng độ ấy, nó sẽ nói rằng nước xà phòng kéo mạnh hơn nước. Vậy đường cong thật phải uốn đi và nối vào từ phía trên một cách thoải. Ở đó nó bớt dốc, và điều này nghĩa là đám đông nhỏ hơn. Bề mặt không còn đầy nữa. Bảng không có giá trị nào dưới 4,9 mmol/L, nên không cho thấy chỗ uốn ấy.

## Nếu số của bạn lạ

| Bạn thấy gì | Có thể là do đâu |
| ------------------------------ | ---------------------------------------- |
| diện tích 0,21 nm² | bạn đã lấy độ dốc cho một bước gấp mười, −38,9 mN/m, chứ không phải cho $\ln c$ |
| diện tích 0,24 nm² | thiếu hệ số 2 |
| diện tích 490 hoặc 0,00049 nm² | mN/m chưa được đổi thành N/m |
| các điểm nằm trên một đường cong chứ không trên một đường thẳng | trục là $c$ chứ không phải $\ln c$ |

## Thay đổi một điều

Một người bạn chỉ đo hai dung dịch, dung dịch thứ nhất có 4,91 và 48,75, dung dịch thứ hai có 7,50 và 41,5. Bạn ấy tìm được diện tích nào? (Bạn phải được 0,48 nm².) Vậy là hai điểm đã đủ. Vì sao bạn vẫn không tin hai điểm ấy?
