---
title: Một hằng số xê dịch
source: content/A1-quantitative-analysis/06-activity/01-a-constant-that-moved.md
source_hash: ed3d19c6
translator: agent:vi-2026-12
reviewed_by: ""
---

Một hằng số mà xê dịch thì thật lạ. Trong mục này ta xem nó xê dịch bao xa, bằng những con số từ phòng thí nghiệm của người khác. Ta chưa giải thích vội.

## Ba hàng cho một acid {#sec:act-three-rows}

Citric acid cho ba proton, lần lượt từng cái. Một bộ sưu tập hằng số rất lớn, nay do IUPAC giữ, có nhiều mục về nó, và mỗi mục ghi rõ người ta đã đo trong dung dịch nào [@iupac2026]. Đây là ba mục trong số đó.

| Muối trong dung dịch | $\mathrm{p}K_1$ | $\mathrm{p}K_2$ | $\mathrm{p}K_3$ |
| --- | --- | --- | --- |
| không có (tính cho một dung dịch không có ion nào cả) | 3,13 | 4,76 | 6,40 |
| 0,1 mol/L | 2,87 | 4,35 | 5,68 |
| 1,0 mol/L | 2,63 | 4,11 | 5,34 |

Acid ở hàng nào cũng là một. Hằng số thứ ba giảm trọn một đơn vị từ hàng đầu đến hàng cuối, nghĩa là khi có nhiều muối thì proton cuối cùng rời đi dễ hơn mười lần. Hãy nhìn cả các cột. Ở 0,1 mol/L, hằng số thứ nhất xê dịch 0,26, hằng số thứ hai 0,41 và hằng số thứ ba 0,72. Ion ở lại càng mang nhiều điện tích thì hằng số xê dịch càng xa (@fig:act-three-salts).

::: figure fig:act-three-salts {fig=a1-06-three-salts-three-constants width=0.98}
Ba hằng số của citric acid trong ba dung dịch. Các đường chỉ nối những điểm thuộc về nhau. Số liệu: [@iupac2026].
:::

Các con số này là của những người khác nhau, với những muối khác nhau, và một trong ba hàng là cho 20 °C. Vậy đừng tin chữ số cuối của các hiệu. Nhưng không có sự khác nhau nào giữa các phòng thí nghiệm lại làm một hằng số lớn gấp mười lần.

## Những điểm của năm 1955 {#sec:act-half-way}

Dấu vết thứ hai là đường cong của Chương 5. Vincent Bower và Roger Bates ở Cục Tiêu chuẩn Quốc gia (National Bureau of Standards) trộn 50 mL potassium hydrogen phthalate 0,1 mol/L với sodium hydroxide cùng nồng độ. Họ thêm nước cho đủ 100 mL và đo pH bằng một điện cực hydrogen [@bower1955]. Ở 25,0 mL, một nửa dạng acid đã được dùng hết. Bạn chờ đợi $\mathrm{p}K_\mathrm{a}$ của bảng, 5,41, còn họ được 5,08 (@fig:act-half-way).

::: figure fig:act-half-way {fig=a1-06-half-way-points width=0.98}
Các chấm: pH đo được của phthalate với sodium hydroxide, từ bảng năm 1955. Đường: đường cong bạn được nếu dùng các hằng số của bảng. Cả đường cong nằm quá thấp, chứ không chỉ một điểm. Số liệu: [@bower1955].
:::

Các tác giả nói rằng những giá trị pH của họ đúng đến 0,02. Khoảng lệch ở nửa đường là 0,33. Và nó có mặt dọc cả đường cong, lúc nào cũng về cùng một phía. Khi một sai lệch luôn có cùng một dấu, hãy đi tìm một nguyên nhân chứ đừng đổ cho một ngày xui.

Trong bình không có muối ăn. Nhưng có ion potassium, ion sodium và các ion phthalate, một số mang hai điện tích. Một dung dịch đệm mang theo đám đông của chính nó.

## Cái gì xê dịch và cái gì không {#sec:act-what-moves}

Bây giờ ta có phải bỏ định luật về hằng số cân bằng không? Không. Ta phải xem lại mình đã đặt gì vào nó. Trong các tập trước, ta viết
$$ K' = \frac{[\ce{H3O+}]\,[\ce{A-}]}{[\ce{HA}]} $$
với các nồng độ: ta đếm số ion trong một lít. Tỉ số này xê dịch theo muối. Ta đánh dấu nó bằng một dấu phẩy ở trên, $K'$, và gọi nó là hằng số *trong dung dịch này*. Nó là một con số có ích, và Chương 7 sẽ có cả một bảng những con số như thế cho 0,1 mol/L muối. Nhưng nó chỉ là hằng số chừng nào chưa ai thay đổi lượng muối.

Bây giờ hãy giả sử rằng một ion trong đám đông được tính ít hơn một. Có lẽ 100 ion trong đám đông chỉ làm được trong một phản ứng việc mà 78 ion đơn độc làm được. Số ion đơn độc làm được cùng một việc ấy gọi là *hoạt độ*, và một định nghĩa đúng nghĩa của nó sẽ đến trong P3, Chương 10. Nếu ta đặt những con số nhỏ hơn này vào tỉ số, thay cho các nồng độ, thì có một con số $K$ giữ nguyên trong mọi lượng muối (@fig:act-what-moves). Các thí nghiệm đã cho thấy điều đó hết lần này đến lần khác, và nhờ thế mà một bảng có thể có hàng "không có ion nào cả". Chưa ai từng đo trong nước không có ion. Hàng đầu của bảng là cái bạn được khi đã hiệu chỉnh cho đám đông.

::: figure fig:act-what-moves {fig=a1-06-what-moves width=1}
Proton cuối cùng của citric acid ở ba lượng muối. Hằng số của các nồng độ xê dịch, và ion mang ba điện tích được tính ngày càng ít. Hằng số của các hoạt độ đứng yên.
:::

Vậy có hai cách làm việc với một cân bằng trong một dung dịch mặn. Bạn có thể tìm một bảng được lập cho lượng muối của mình. Hoặc bạn lấy bảng không có ion nào và tự hiệu chỉnh nó. Với cách thứ hai, bạn cần một con số cho "đông đến đâu" và một quy tắc cho "ít đi bao nhiêu". Đó là hai mục tiếp theo.

::: check chk:act-which-way
1. Hằng số $\mathrm{p}K_3$ của citric acid giảm khi thêm muối. Ở pH 5,7, tỉ phần của dạng cuối, $\mathrm{Cit^{3-}}$, tăng hay giảm? @fig:act-check-which-way có hai hình có thể đúng. Hình nào đúng?
2. Trong @fig:act-half-way, khoảng lệch là 0,19 ở chấm đầu tiên và 0,35 ở chấm cuối cùng. Từ chấm đầu đến chấm cuối, cái gì đi vào bình? Hãy liệt kê các ion.
3. Một máy đo pH đọc hoạt độ của ion oxonium. Một người bạn tính từ đó $[\ce{H3O+}] = 10^{-5{,}08}$ mol/L. Nồng độ thật lớn hơn hay nhỏ hơn?
:::

::: figure fig:act-check-which-way {fig=a1-06-check-which-way width=1}
Cho câu hỏi 1. Tỉ phần của dạng cuối của citric acid theo pH. Nét liền: không có muối. Nét đứt: có nhiều muối. Ở một trong hai hình, đường nét đứt nằm sai phía.
:::
