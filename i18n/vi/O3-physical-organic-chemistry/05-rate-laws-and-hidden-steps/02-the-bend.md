---
title: Chỗ cong
source: content/O3-physical-organic-chemistry/05-rate-laws-and-hidden-steps/02-the-bend.md
source_hash: 62bc64f7
translator: agent:vi-2026-12
reviewed_by: ""
---

Bây giờ B tăng lên mãi, lúc nào cũng dư nhiều so với A. Lúc đầu $k_\mathrm{obs}$ tăng theo. Rồi nó tăng theo ít dần, và cuối cùng thì không tăng theo nữa.

::: figure fig:hid-from-one-to-zero {fig=o3-05-from-one-to-zero width=1 interactive=bend-slider}
Mô hình. Hằng số của một lần chạy theo nồng độ của chất tham gia có dư, cùng hai đầu thẳng của đường ấy. Ở bên trái, tốc độ tỉ lệ với B. Ở bên phải, nó không còn biết đến B nữa.
:::

Trước khi đọc tiếp, hãy nghĩ đến ô bán vé. Ở đây ai có thể là người bán vé? Mười giây có thể là cái gì? Phải có cái gì đó đã đầy.

## Một cặp được tạo thành trước {#sec:hid-pair}

Giả sử A và B trước hết làm thành một cặp, và chuyện ấy xảy ra nhanh, theo cả hai chiều. Sau đó cặp này biến thành sản phẩm, trong một giai đoạn riêng:
$$ \ce{A + B <=>[K] AB} \overset{k}{\longrightarrow} \mathrm{P}. $$ {#eq:hid-scheme}

*AB* là người bán vé đang bận. Khi có ít B, phần lớn các A còn tự do, và mỗi B mới đến đều tìm được một A. Khi có nhiều B, gần như A nào cũng đã ngồi trong một cặp. Thêm B chẳng giúp gì được cho chúng. Chúng chỉ cần thời gian, và thời gian ấy là $1/k$.

::: figure fig:hid-full-and-empty {fig=o3-05-full-and-empty width=1}
Mười hai phân tử A ở ba nồng độ của B, với $K$ = 20 L/mol. Số cặp đi từ hai lên sáu rồi lên mười. Các B tự do không được vẽ, vì có quá nhiều.
:::

::: definition def:hid-saturation (Sự bão hoà) {lean="none: đây là một định nghĩa, không có gì để chứng minh"}
Một tốc độ có *sự bão hoà* khi nó không còn tăng theo nồng độ của một chất tham gia, vì gần như toàn bộ chất kia đã bị gắn. Giá trị cao nhất là *trần*. Nồng độ cho một nửa của trần là *điểm nửa*. Phương trình tốc độ có hình dáng này được gọi là **động học bão hoà**.
:::

::: law law:hid-bend (Chỗ cong) {evidence=lab:hid-one-blind-hand lean="none: một cân bằng và một phép chia, chứng minh trong bài"}
Nếu A và B làm thành một cặp trong một cân bằng nhanh với hằng số $K$, và chỉ có cặp ấy phản ứng, với hằng số $k$, thì
$$ k_\mathrm{obs} = \frac{kK[\mathrm{B}]}{1 + K[\mathrm{B}]}. $$ {#eq:hid-bend}
Ở đây B dư nhiều so với A. Trần là $k$, và điểm nửa là $1/K$.
:::

Đường đến đó ngắn thôi, và bạn đã biết nó từ bề mặt của chất xúc tác (@der:cat-saturation). Gọi $c$ là toàn bộ A, tự do hay ở trong cặp: $c = [\ce{A}] + [\ce{AB}]$. Cân bằng nhanh nói rằng $[\ce{AB}] = K[\ce{A}][\ce{B}]$. Vậy phần A nằm trong cặp là
$$ \frac{[\ce{AB}]}{c} = \frac{K[\ce{B}]}{1 + K[\ce{B}]}. $$ {#eq:hid-share}

Chỉ các cặp phản ứng, nên tốc độ là $k[\ce{AB}]$, và chia cho $c$ ta được @eq:hid-bend. Hãy nhìn hai đầu. Khi $K[\ce{B}]$ nhỏ so với 1, phương trình thành $k_\mathrm{obs} = kK[\ce{B}]$, một đường thẳng qua gốc toạ độ. Khi nó lớn so với 1, phương trình thành $k_\mathrm{obs} = k$. Cả hai đầu được vẽ bằng đường mảnh trong @fig:hid-from-one-to-zero, và chúng cắt nhau ở điểm nửa.

Bạn đã gặp phân số này rồi. Một sợi dây nóng phủ đầy khí có nó (@eq:cat-saturation), và một enzyme cũng có nó (@law:hel-briggs-haldane). Các chữ cái thay đổi, còn người bán vé thì vẫn ở lại.

::: example ex:hid-half-point (Đọc một mô hình)
Trong một mô hình, $K = \qty{20}{L/mol}$ và $k = \qty{2.0}{s^{-1}}$. Điểm nửa ở đâu? Với 0,10 mol/L B thì phản ứng nhanh thế nào?

*Lời giải.* Điểm nửa là $1/K = 0{,}050$ mol/L. Ở đó $k_\mathrm{obs}$ bằng 1,0 mỗi giây. Ở 0,10 mol/L, $K[\ce{B}] = 2{,}0$, vậy phần nằm trong cặp là $2{,}0/3{,}0 = 67$ %, và $k_\mathrm{obs} = \qty{1.3}{s^{-1}}$.

*Kiểm tra.* Từ điểm nửa, bạn tăng B gấp đôi và đi từ 50 lên 67 %, chứ không lên 100 %. Muốn đạt 90 %, bạn cần chín lần điểm nửa, tức 0,45 mol/L. Trần ở xa lắm, và phần lớn mọi người dừng lại quá sớm.
:::

## Đọc ra hai hằng số {#sec:hid-reading}

::: figure fig:hid-half-point-reading {fig=o3-05-half-point-reading width=1}
Mô hình. Trước hết tìm trần. Rồi đi xuống một nửa của nó, rồi đi ngang đến đường cong, rồi đi thẳng xuống trục.
:::

@fig:hid-half-point-reading có đường đi trong bốn bước. Bước đầu là bước yếu, vì trần nằm ở nơi bạn không có điểm nào. Nếu lượng B lớn nhất của bạn mới đúng bằng điểm nửa thì bạn mới thấy một nửa đường cong, và trần nào cũng khớp gần tốt như trần bên cạnh. Một bộ lần chạy tốt có các điểm từ một phần năm đến năm lần điểm nửa. Ở đầu dưới, 17 % của A nằm trong cặp, còn ở đầu trên là 83 %.

::: example ex:hid-two-points (Nó đã cong chưa?)
B đi từ 0,005 lên 0,010 mol/L, với $K$ = 20 L/mol. Một phản ứng bậc một theo B sẽ nhanh gấp đôi. Phản ứng này nhanh lên bao nhiêu?

*Lời giải.* Các phần là $0{,}10/1{,}10 = 0{,}0909$ và $0{,}20/1{,}20 = 0{,}1667$. Tỉ số của chúng là 1,83, vậy là thấp hơn mức gấp đôi 8 %.

*Kiểm tra.* Nếu các hằng số tốc độ của bạn chỉ đúng đến 5 % thì bạn khó mà thấy điều ấy. Một đường thẳng ở một phần mười đầu tiên của đường cong không phải là bằng chứng chống lại một cặp. Nó chỉ nói rằng $K[\ce{B}]$ còn nhỏ.
:::

Làm sao bậc có thể là 1 ở đây và 0 ở kia? Bậc tại một điểm là độ dốc của $\ln k_\mathrm{obs}$ theo $\ln[\ce{B}]$. Với @eq:hid-bend, nó bằng
$$ n = \frac{1}{1 + K[\mathrm{B}]}, $$ {#eq:hid-order}
và đó chính là phần A còn tự do. Tập P4 đã tìm ra đúng điều ấy cho một sợi dây nóng: bậc là phần các chỗ còn trống (@sec:fad-empty-places). Ở điểm nửa, nó bằng một phần hai. Không phân tử nào phản ứng "với nửa phân tử B" cả. Một nửa số A đang chờ một B, còn nửa kia đang chờ thời gian.

::: figure fig:hid-order-along-the-bend {fig=o3-05-order-along-the-bend width=1}
Bậc theo B dọc theo chỗ cong, cho mô hình có $K$ = 20 L/mol. Nó giảm từ 1 xuống 0, và ở giữa thì không nơi nào nó là số nguyên.
:::

## Một thung lũng nông trước ngọn đèo cao {#sec:hid-valley}

::: figure fig:hid-hidden-valley {fig=o3-05-hidden-valley width=1}
Năng lượng dọc theo đường đi, vẽ tay chứ không đo. Cái cặp nằm trong một thung lũng nông. Từ đó, đường về dễ hơn đường đi tiếp.
:::

Trong @fig:hid-hidden-valley, cái cặp có thung lũng riêng. Ngọn đèo để về lại A và B thấp hơn nhiều so với ngọn đèo để đi tiếp đến P. Vậy cái cặp được tạo thành rồi rời ra nhiều lần trước khi có một lần đi tiếp, và vì thế ta mới được phép nói đến một cân bằng. Khi trong bình có nhiều B, các phân tử đứng chờ trong thung lũng chứ không còn ở phía bên trái nữa. Cuộc leo dốc bắt đầu từ một chỗ khác.

Nếu hai ngọn đèo cao bằng nhau thì sao? Khi ấy cân bằng không đủ nhanh, và $K$ trong @eq:hid-bend được thay bằng $k_1/(k_{-1} + k)$, hằng số của trạng thái dừng. Đường cong vẫn có hình dáng ấy. Vậy điểm nửa tìm được từ tốc độ chỉ là hằng số gắn kết khi $k$ nhỏ so với $k_{-1}$. Đó là câu chuyện về ba cặp nhà khoa học đã tìm ra cùng một đường cong (@sec:hel-three-stories).

## Nắn thẳng, nhưng cẩn thận {#sec:hid-straighten}

Khó mà đánh giá một chỗ cong bằng mắt. Suốt một trăm năm, người ta biến nó thành đường thẳng. Hãy lấy nghịch đảo hai vế của @eq:hid-bend:
$$ \frac{1}{k_\mathrm{obs}} = \frac{1}{k} + \frac{1}{kK}\cdot\frac{1}{[\ce{B}]}. $$ {#eq:hid-reciprocal}

Tung độ gốc là $1/k$, còn độ dốc chia cho tung độ gốc cho ta $1/K$. Trông như một món quà. Ta hãy thử nó trên một phản ứng mà người ta đã đo. Một enzyme của vi khuẩn mở một vòng trong một phẩm màu vàng. Enzyme là A, phẩm màu là B, và B dư rất nhiều. Mười tám lần chạy với năm lượng phẩm màu được để mở cho mọi người [@frere2023], và Tập P4 có dùng chúng. Chúng tôi lấy chín giây đầu của mỗi lần chạy.

::: figure fig:hid-straightened {fig=o3-05-straightened-with-care width=1}
Tốc độ đầu của một enzyme với năm lượng phẩm màu, lấy từ dữ liệu mở [@frere2023]. Các vạch sai số cho thấy độ phân tán của những lần chạy giống nhau. Bên trái: các tốc độ như chúng vốn có, với đường cong khớp nhất. Bên phải: các nghịch đảo với đường thẳng của chúng. Vạch sai số của lượng nhỏ nhất đã thành vạch dài nhất.
:::

| Cách khớp | Trần, µmol/(L min) | Điểm nửa, µmol/L |
| --- | --- | --- |
| đường cong qua các tốc độ | 34,1 | 32,5 |
| đường thẳng qua các nghịch đảo | 35,4 | 34,9 |
| đường cong, khi tốc độ thứ nhất thấp đi 10 % | 35,8 | 36,5 |
| đường thẳng, khi tốc độ thứ nhất thấp đi 10 % | 42,2 | 48,9 |

Ở hai dòng đầu, hai cách khớp nhau trong vòng vài phần trăm, và bài báo có $31 \pm 3$ µmol/L cho điểm nửa, lấy từ trọn các lần chạy. Bây giờ hãy mắc một lỗi 10 %, và chỉ ở tốc độ nhỏ nhất. Điểm nửa của đường cong dời đi 12 %. Điểm nửa của đường thẳng dời đi 40 %. Vì sao? Nghịch đảo của tốc độ nhỏ nhất là con số lớn nhất trong hình, và nó ngồi ở tận đầu xa, nơi nó xoay được cả đường thẳng như một cái đòn bẩy.

Vậy nếu thích thì bạn cứ vẽ các nghịch đảo để *xem* chúng có nằm trên một đường thẳng không. Nhưng hãy lấy các hằng số từ phép khớp với chính đường cong. Máy tính làm việc ấy trong nháy mắt, còn các bài tập chỉ cho bạn cách làm bằng tay.

::: check chk:the-bend
1. Một phản ứng có trần 0,60 mỗi giây và điểm nửa 0,020 mol/L. $k_\mathrm{obs}$ bằng bao nhiêu khi B là 0,020; 0,060 và 0,18 mol/L?
2. Hãy đọc trần và điểm nửa từ @fig:hid-check-read. Bạn ít tin con số nào hơn?
3. Một người bạn có năm điểm giữa 0,001 và 0,004 mol/L B, và một đường thẳng không chê vào đâu được. Bạn ấy nói: "Vậy là không có cặp nào." Nếu $K$ có thể là 20 L/mol, bạn trả lời thế nào?
4. Vì sao trần không thể đến từ một phản ứng có *ít* A?
:::

::: figure fig:hid-check-read {fig=o3-05-check-read-the-bend width=1}
Dành cho câu tự kiểm tra 2. Mô hình, với một vạch sai số trên mỗi điểm.
:::
