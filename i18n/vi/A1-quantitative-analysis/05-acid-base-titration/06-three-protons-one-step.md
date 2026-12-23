---
title: Ba proton, một bậc
source: content/A1-quantitative-analysis/05-acid-base-titration/06-three-protons-one-step.md
source_hash: ee948c88
translator: agent:vi-2026-12
reviewed_by: ""
---

## Đường cong của quả chanh {#sec:abt-citric}

Lúc mở đầu bạn đã vẽ một đường cong cho citric acid. Ba proton, vậy có mấy chỗ dốc đứng? @fig:abt-citric có câu trả lời. Hãy lấy hình bạn vẽ ra.

::: figure fig:abt-citric {fig=a1-05-citric-one-cliff width=1}
Citric acid, 25,00 mL với 0,100 mol/L, và base 0,100 mol/L. Các đường gạch đánh dấu chỗ một, hai và ba proton đã đi. Tính với các hằng số 3,128; 4,761 và 6,396 [@harveyacpka2026].
:::

Một. Đường cong leo lên một con dốc dài, đi qua 25 mL rồi 50 mL, và ở đó chẳng có gì xảy ra. Rồi một vách đứng hiện ra ở 75 mL, và cả ba proton đều ở phía sau nó.

Nếu bạn vẽ ba bậc thì bạn có nhiều bạn đồng hành. Công thức có ba proton, các phương trình được viết thành ba dòng, và mỗi dòng có hằng số của nó. Nhưng các dòng trên giấy có thứ tự, còn các phân tử trong bình thì không. Trong khi có phân tử mất proton thứ nhất, những phân tử khác đang mất proton thứ hai. Nếu các proton ra đi lần lượt thì ở 25 mL chỉ có $\mathrm{H_2Cit^-}$. Trên thực tế 77 phần trăm số phân tử ở dạng này. Phần còn lại chia ra giữa dạng trước nó và dạng sau nó.

::: example ex:abt-citric (Một bảng cho citric acid)
25,00 mL citric acid 0,100 mol/L và base 0,100 mol/L. Bây giờ điện tích trung bình có ba hằng số trong nó, còn @eq:abt-volume vẫn như cũ.

| V, mL | 0 | 12,5 | 25 | 37,5 | 50 | 62,5 | 74,8 | 75 | 75,2 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| pH | 2,08 | 3,12 | 3,95 | 4,76 | 5,58 | 6,42 | 8,48 | 9,40 | 10,31 |

Từ 12,5 đến 62,5 mL, cứ mỗi 12,5 mL thì pH tăng 0,8, gần đều như một cây thước. Hỗn hợp là một dung dịch đệm rộng. Vì thế citric acid và các muối của nó có trong rất nhiều thức ăn và thuốc: chúng giữ pH trong một khoảng rộng.
:::

(P2 dùng các hằng số khác cho citric acid, 2,96; 4,38 và 5,68. Hai bảng không cãi nhau. Một hằng số thay đổi một chút theo muối trong nước, và hằng số của các ion có điện tích lớn thay đổi nhiều nhất. Đó là đề tài của chương sau.)

Với phép phân tích, đây không phải là mất mát. Một vách đứng tốt là đủ, nếu bạn biết rằng nó đếm ba proton. Hãy chia lượng base cho ba, và bạn có lượng acid.

## Hai hằng số phải cách nhau bao xa? {#sec:abt-distance}

Phosphoric acid cũng có ba proton. Các hằng số của nó là 2,148; 7,199 và 12,35, cách nhau khoảng năm đơn vị. @fig:abt-phosphoric có hai vách đứng.

::: figure fig:abt-phosphoric {fig=a1-05-phosphoric-two-cliffs width=1}
Phosphoric acid, tính như trong @fig:abt-citric. Proton thứ ba ra đi muộn đến mức nước che mất bậc của nó.
:::

Ở 25 mL pH là 4,70, và ở 50 mL là 9,66. Ở 75 mL không thấy gì cả. Bậc thứ ba có $K_\mathrm{a} = 10^{-12{,}35}$, và từ @eq:abt-height bạn biết như thế là vô vọng.

Vậy một bậc hiện ra nếu có đủ hai điều. Hằng số phải đủ lớn để có một vách đứng trước *nước*, và nó phải đủ xa *hằng số kế tiếp*. Thế nào là đủ xa? Hãy nhìn dạng ở giữa của một acid có hai proton. Ở điểm tương đương thứ nhất, đáng lẽ chỉ có mình nó. Tỉ phần của nó ở đó chỉ phụ thuộc vào khoảng cách $d = \mathrm{p}K_{\mathrm{a}2} - \mathrm{p}K_{\mathrm{a}1}$.

::: derivation der:abt-middle (Tỉ phần của dạng ở giữa) {lean="none: đại số sơ cấp với tỉ phần của các dạng"}
Một acid có hai proton có các dạng $\ce{H2A}$, $\ce{HA-}$ và $\ce{A^2-}$. Hãy so hai dạng ngoài với dạng ở giữa: $[\ce{H2A}]/[\ce{HA-}] = h/K_1$ và $[\ce{A^2-}]/[\ce{HA-}] = K_2/h$. Tỉ phần của dạng ở giữa là
$$ \alpha_1 = \frac{1}{1 + h/K_1 + K_2/h} . $$
Nó lớn nhất khi tổng của hai số hạng cuối nhỏ nhất. Tích của chúng, $K_2/K_1$, là cố định, và hai số có tích cố định thì có tổng nhỏ nhất khi chúng bằng nhau. Vậy $h = \sqrt{K_1K_2}$, và
$$ \alpha_1 = \frac{1}{1 + 2\sqrt{K_2/K_1}} = \frac{1}{1 + 2 \cdot 10^{-d/2}} . $$ {#eq:abt-middle}
:::

| Khoảng cách $d$ của hai hằng số | Gấp nhau bao nhiêu lần | Tỉ phần lớn nhất của dạng ở giữa | Một acid |
| --- | --- | --- | --- |
| 0,6 | 4 | 50 % | hai chỗ như nhau, không cảm thấy nhau |
| 1,3 | 21 | 70 % | tartaric acid, trong quả nho |
| 1,6 | 43 | 77 % | citric acid, hai hằng số đầu |
| 2,7 | 500 | 92 % | một bậc bắt đầu hiện ra |
| 4,0 | 9600 | 98 % | carbonic acid |
| 5,1 | 112 000 | 99,4 % | phosphoric acid |

Tỉ phần 92 phần trăm ở khoảng cách 2,7 là chỗ một bậc nhỏ bắt đầu hiện ra, và Harvey cho 500 lần làm ranh giới [@harveyac92]. *Hiện ra* thì chưa đủ cho một phép đo. Với khoảng cách 5, như ở phosphoric acid, pH tăng 1,1 đơn vị trong khoảng ± 1 phần trăm thể tích, nhưng chỉ 0,14 đơn vị trong khoảng ± 0,1 phần trăm. Vậy bậc này tốt cho một kết quả đúng đến khoảng 1 phần trăm. Ranh giới cho một cái máy và 0,1 phần trăm là độ cao khoảng 0,4 đơn vị (@sec:abt-will-it-work), và như thế cần khoảng cách 6. Một con mắt với chất màu cần hai đơn vị, và như thế cần khoảng cách 8. Bạn có thể dịch các hằng số trong @fig:abt-distance.

::: figure fig:abt-distance {fig=a1-05-distance-of-constants interactive=distance-of-constants width=1}
Đường cong của một acid có hai proton. Hằng số thứ nhất ở yên tại 3, và hằng số thứ hai đi ra xa. Trên giấy bạn thấy ba khoảng cách. Trong bản web bạn dời nó.
:::

Hàng đầu của bảng là một điều bất ngờ. Giả sử một phân tử có hai nhóm acid ở hai đầu, giống hệt nhau, và xa nhau đến mức nhóm này không cảm thấy nhóm kia. Khi ấy vẫn có hai hằng số, và số này gấp bốn lần số kia. Vì sao? Vì phép đếm. Phân tử còn nguyên có hai proton để cho, mỗi đầu một proton, nên có hai cách để cho đi một. Dạng ở giữa chỉ còn một proton để cho, nhưng có hai chỗ để nhận lại một proton. Cơ hội ra đi gấp đôi và cơ hội trở về còn một nửa, thành ra bốn lần.

## Hai acid trong một bình {#sec:abt-mixture}

Một hỗn hợp cư xử như một acid có nhiều hằng số. Nếu trong bình có một acid mạnh và một acid yếu, acid mạnh đi trước, còn acid yếu đợi.

::: example ex:abt-mixture (Hydrochloric acid trong giấm)
25,00 mL có 0,060 mol/L hydrochloric acid và 0,040 mol/L acetic acid. Base 0,100 mol/L chảy vào. Ở 15 mL acid mạnh đã hết, và ở 25 mL cả hai đã hết. Đường cong cho thấy gì?

| V, mL | 0 | 14,9 | 15,0 | 15,1 | 20,0 | 24,9 | 25,0 | 25,1 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| pH | 1,22 | 3,10 | 3,19 | 3,27 | 4,76 | 6,75 | 8,53 | 10,30 |

Ở 15 mL chỉ có một chỗ cong nhẹ. Không đọc được chỗ kết thúc của acid mạnh chính xác hơn nửa mililít, vì một acid mạnh và acetic acid quá gần nhau. Chỗ kết thúc thứ hai thì sắc nét và cho *tổng* của hai acid. pH ở 20 mL là 4,76, và nó cho bạn biết đó là acid yếu nào.
:::

Với ammonium thay cho acetic acid thì ngược lại. Vách thứ nhất tốt, còn vách thứ hai không tồn tại. Vậy trước khi chuẩn độ một hỗn hợp, hãy viết các hằng số của nó thành một hàng, từ acid mạnh ở bên trái đến nước ở bên phải. Mỗi khoảng trống rộng là một vách đứng bạn dùng được. Mỗi khoảng hẹp là một con dốc.

## Những điểm từ năm 1955 {#sec:abt-real}

Mọi đường cong trong chương này đều được tính ra. Một cái bình thật có nghe theo chúng không? Năm 1955, Vincent Bower và Roger Bates ở Cục Tiêu chuẩn Quốc gia (National Bureau of Standards) tại Washington công bố những bảng cho người cần một dung dịch có pH cho trước. Các bảng ấy cho biết phải thêm bao nhiêu sodium hydroxide vào 50 mL dung dịch 0,1 mol/L của một muối acid, hoặc của boric acid với potassium chloride, rồi tất cả được pha đến 100 mL [@bower1955]. Hãy đọc chúng theo chiều ngược lại, và chúng là các đường cong chuẩn độ (@fig:abt-real).

::: figure fig:abt-real {fig=a1-05-real-curve-1955 width=1}
Potassium hydrogen phthalate, potassium dihydrogen phosphate và boric acid với sodium hydroxide. Các chấm là giá trị trong các bảng năm 1955. Các đường được tính bằng những hằng số trong bảng của ta. Số liệu: [@bower1955].
:::

Hình dạng thì đúng, suốt cả con đường, và chỗ kết thúc của phthalate đến ở 50 mL như nó phải thế. Nhưng các chấm không nằm trên các đường. pH đo được thấp hơn pH tính ra, 0,2 đến 0,35 với phthalate và phosphate, và ít hơn thế với boric acid. Máy đo năm 1955 tốt hơn mức ấy, vì các tác giả cho độ không đảm bảo là 0,02. Vậy phương trình của ta thiếu một cái gì đó. Không phải phép tính sai. Bài thực hành với số liệu cho bạn nhìn kĩ vào nó, và Chương 6 nói nó là gì.

::: check chk:abt-how-many-cliffs
@fig:abt-check-cliffs cho thấy ba đường cong. Mỗi đường thuộc về 25 mL của một acid có hai proton, 0,100 mol/L.

1. Các hằng số là 3,0 và 4,4 cho một acid, 2,0 và 7,2 cho một acid khác, và 6,4 và 10,3 cho acid thứ ba. Đường nào của acid nào?
2. Với acid nào trong ba acid, bạn dừng được ở chỗ kết thúc thứ nhất mà vẫn có kết quả tốt?
3. Một acid có hai proton, và các hằng số là 2,0 và 11,5. Bạn thấy mấy vách đứng?
:::

::: figure fig:abt-check-cliffs {fig=a1-05-check-how-many-cliffs width=1}
Cho phần tự kiểm tra. Ba acid, mỗi acid có hai proton.
:::
