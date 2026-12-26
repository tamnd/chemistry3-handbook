---
title: Dòng xả rẻ nhất
source: content/T1-chemical-engineering-principles/12-what-does-it-cost/04-the-cheapest-purge.md
source_hash: 4098a421
translator: agent:vi-2026-12
reviewed_by: ""
---

Nhà bạn bao lâu thì đi mua bánh mì một lần? Nếu ngày nào cũng đi, bạn mất nhiều công. Nếu hai tuần mới đi một lần, nửa số bánh bị mốc và vào thùng rác. Đường đi tốn thời gian, còn thùng rác tốn bánh. Cái này giảm thì cái kia tăng. Vậy số ngày tốt nhất nằm đâu đó ở giữa, và nhà nào cũng tìm ra nó mà chẳng cần công thức.

Một nhà máy có rất nhiều chỗ ở giữa như thế. Ta lấy một chỗ mà bạn đã biết.

## Lại cái vòng ấy {#sec:cos-loop-again}

Ở Chương 5, khí mới đi vào một cái vòng: 99 mol nitơ và hydrogen, cùng 1 mol argon. Argon chỉ có một lối ra là dòng xả, và khí tốt cũng theo đó mà đi mất. Bạn đã có một bảng nhiều hàng. Dòng xả nhỏ thì phí ít khí, nhưng vòng lớn lên, và một cái máy phải đẩy tất cả đi quanh. Dòng xả lớn thì vòng nhỏ lại mà phí nhiều khí. Phép cân bằng khớp ở mọi hàng. Nó không thể bảo bạn nên chọn hàng nào.

Bây giờ thì nó làm được, vì mỗi hàng có một cái giá. Ta cần hai giá:

- giá của một mol *khí mới*. Ta dùng nó làm đơn vị, nên gọi nó là 1.
- giá để *bơm* một mol đi một lượt quanh vòng. Ta lấy 0,01, tức là một phần trăm giá khí. Nó tính cả tiền điện lẫn tiền cho mọi thứ phải lớn hơn khi vòng lớn hơn. Đây là số tròn của chúng tôi.

Với 100 mol khí mới, cuốn sổ của Chương 5 cho mỗi hàng hai con số: lượng khí tốt mất đi và dòng tuần hoàn. Mỗi mol của số thứ nhất tốn 1, mỗi mol của số thứ hai tốn 0,01.

| Argon trong dòng xả, phần trăm | Khí tốt mất đi, mol | Dòng tuần hoàn, mol | Tiền khí mất | Tiền bơm | Tổng |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 5 | 19,0 | 317 | 19,0 | 3,2 | 22,2 |
| 10 | 9,0 | 390 | 9,0 | 3,9 | 12,9 |
| 15 | 5,7 | 433 | 5,7 | 4,3 | 10,0 |
| 20 | 4,0 | 470 | 4,0 | 4,7 | 8,7 |
| 25 | 3,0 | 508 | 3,0 | 5,1 | 8,1 |
| 33 | 2,0 | 576 | 2,0 | 5,8 | 7,8 |
| 41 | 1,4 | 659 | 1,4 | 6,6 | 8,0 |
| 50 | 1,0 | 782 | 1,0 | 7,8 | 8,8 |

Hãy dò cột cuối từ trên xuống. Nó giảm, gần như đứng yên, rồi lại tăng. Số nhỏ nhất ở gần 33 phần trăm (@fig:cos-two-costs-one-sum).

::: figure fig:cos-two-costs-one-sum {fig=t1-12-two-costs-one-sum width=1}
Hai khoản chi và tổng của chúng, cho 100 mol khí mới. Đơn vị là giá của một mol khí mới. Càng sang phải, tiền khí mất càng giảm, tiền bơm càng tăng, và tổng có một điểm thấp nhất.
:::

Ở Chương 5, ta lấy 10 phần trăm. Con số ấy tiện để tính, nhưng chạy nhà máy với nó thì đắt: 12,9 so với 7,8. Với nhà máy 1000 t mỗi ngày của ta, và một kilômol khí mới giá 1,15 đô la, chênh lệch là khoảng 8,5 đô la cho mỗi tấn. Đó là gần 3 triệu đô la một năm, chỉ vì một cái van mở quá rộng.

## Phần thêm cuối cùng {#sec:cos-last-bit}

Hãy nhìn lại hàng có tổng nhỏ nhất. Ở đó tiền khí mất là 2,0, còn tiền bơm là 5,8. Hai số không bằng nhau. Nhiều người nghĩ rằng điểm tốt nhất là chỗ hai đường cong cắt nhau. Không phải, và bạn thấy điều đó trên hình. Vậy ở đó cái gì *bằng nhau*?

Hãy đi một bước nhỏ sang phải, từ 25 đến 33 phần trăm. Bạn tiết kiệm 0,97 tiền khí và trả thêm 0,68 tiền bơm. Bước ấy đáng đi. Đi bước tiếp, từ 33 đến 41 phần trăm. Bạn chỉ tiết kiệm 0,59 mà phải trả 0,83. Bước này là bước thừa. Giữa hai bước ấy có một chỗ mà thêm một bước nhỏ nữa thì tiết kiệm đúng bằng số phải trả. Bạn dừng ở đó.

::: theorem thm:cos-best (Điểm tốt nhất)
Hai khoản chi phụ thuộc vào cùng một lựa chọn. Một khoản tăng theo nó, khoản kia giảm, cả hai đều không có bước nhảy hay chỗ gãy. Nếu tổng của chúng đạt giá trị nhỏ nhất ở một điểm không nằm ở đầu mút, thì tại điểm ấy, phần thêm cuối cùng mà khoản này tiết kiệm lớn bằng phần thêm cuối cùng mà khoản kia phải trả. Độ dốc của hai đường cong bằng nhau về độ lớn và ngược dấu.
:::

::: lean thm:cos-best
**Máy tính đã kiểm tra điều này.** Lean kiểm tra rằng tại một điểm thấp nhất của tổng, khi mỗi đường cong có một độ dốc ở đó, hai độ dốc bằng nhau về độ lớn và ngược dấu. Nó không kiểm tra chiều ngược lại. Hai độ dốc cân bằng nhau cũng có thể thuộc về một điểm cao nhất.
:::

*Vì sao phải như thế.* Giả sử một bước nhỏ sang phải tiết kiệm nhiều hơn số phải trả. Vậy thì cứ đi, và bạn trả ít hơn. Nghĩa là chỗ bạn vừa đứng chưa phải chỗ tốt nhất. Nếu bước ấy tiết kiệm ít hơn, hãy bước sang trái. Chỉ ở nơi hai phần bằng nhau thì không bước nào có ích.

Chỉ có thế. Quy tắc không hỏi hai khoản chi *lớn bao nhiêu*. Nó hỏi chúng *thay đổi* thế nào. Và nó không chỉ đúng cho dòng xả: lớp bông quanh một ống nóng nên dày bao nhiêu, ống nên rộng bao nhiêu, một cái tháp nên có mấy bậc? Lần nào cũng là trả thứ này để tiết kiệm thứ kia, và lần nào bạn cũng hỏi về phần thêm cuối cùng.

::: example ex:cos-best-purge (Khí đắt, điện đắt)
*Câu hỏi.* Bơm một mol tốn 0,5, 1 hay 2 phần trăm giá của một mol khí. Trong mỗi trường hợp, dòng xả nên có bao nhiêu argon?

*Hai khoản chi.* Ta viết $q$ cho số mol khí tốt mất đi, và $r$ cho giá bơm một mol chia cho giá một mol khí. Phép cân bằng của vòng cho dòng tuần hoàn là $391 - 5q + 396/q$ (@exr:cos-derive-best chỉ ra điều đó). Vậy tổng là
$$ c(q) = q + r\left(391 - 5q + \frac{396}{q}\right) . $$ {#eq:cos-purge-cost}

*Phần thêm cuối cùng.* Khi $q$ tăng một chút, tiền khí mất tăng đúng chút ấy. Tiền bơm giảm $r\,(5 + 396/q^2)$ lần chút ấy. Cho hai phần bằng nhau: $1 = r\,(5 + 396/q^2)$. Vậy
$$ q = \sqrt{\frac{396\,r}{1 - 5r}} . $$

*Các con số.* Dòng xả có $q$ mol khí tốt và 1 mol argon, nên phần argon trong đó là $1/(q+1)$.

| $r$ | $q$, mol | Argon trong dòng xả, phần trăm |
| ---: | ---: | ---: |
| 0,005 | 1,43 | 41 |
| 0,01 | 2,04 | 33 |
| 0,02 | 2,97 | 25 |

*Trả lời.* Khí đắt nghĩa là $r$ nhỏ, và nó khép dòng xả lại. Điện đắt nghĩa là $r$ lớn, và nó mở dòng xả ra.

*Nhìn lại.* Trong công thức chỉ có *tỉ số* của hai giá. Nếu cả hai giá tăng gấp đôi, nhà máy trả gấp đôi, còn dòng xả tốt nhất vẫn ở chỗ cũ.
:::

Trong @fig:cos-best-purge-slider, bạn có thể tự đặt hai giá.

::: figure fig:cos-best-purge-slider {fig=t1-12-best-purge-slider width=1 interactive=cos-purge}
Tổng của hai khoản chi, lần này tính bằng đô la cho 100 kmol khí mới. Hãy thay đổi giá khí và giá bơm, rồi xem điểm thấp nhất chạy đi đâu.
:::

## Thung lũng bằng phẳng {#sec:cos-flat-valley}

Phải vặn van chính xác đến đâu? Hãy tính $c$ ở hai bên điểm tốt nhất. Trong khoảng từ 24 đến 43 phần trăm argon, tổng không bao giờ cao hơn giá trị nhỏ nhất quá 5 phần trăm (@fig:cos-flat-valley). Vậy chẳng ai phải đi tìm chữ số thứ ba. Ở điểm thấp nhất, hai độ dốc triệt tiêu nhau, và vì thế mặt đất ở đó bằng phẳng.

::: figure fig:cos-flat-valley {fig=t1-12-flat-valley width=1}
Bạn trả thêm bao nhiêu khi dòng xả không ở điểm tốt nhất. Dải màu chỉ chỗ phần trả thêm chưa đến 5 phần trăm. Sườn bên trái dốc hơn sườn bên phải nhiều.
:::

Đó là tin tốt, vì cuốn sổ của ta đã bỏ qua vài điều. Nhiều argon trong vòng hơn thì còn ít chỗ hơn cho khí cần phản ứng, nên thiết bị phản ứng thật sẽ chậm lại. Ta thì giữ nguyên 20 phần trăm mỗi lượt. Máy và các bình phải xây xong trước khi có ai biết giá khí của mười năm sau. Và nhiều nhà máy đã tìm được lối thoát khỏi cả câu hỏi này: họ tách hydrogen ra khỏi dòng xả rồi gửi nó về, như ở Chương 5. Khi thung lũng bằng phẳng, bạn có thể chọn phía mà *những thứ khác* dễ hơn. Ở đây, đó là phía ít argon.

Nhưng sườn trái thì dốc. Ở 10 phần trăm, bạn trả gấp 1,66 lần tổng nhỏ nhất.

## Nồi thứ hai {#sec:cos-second-pan}

Bây giờ đến một lời hứa cũ. Trong @sec:enf-second-pan, nồi thứ hai sôi nhờ hơi nước của nồi thứ nhất, và hơi nước mới giảm từ 823 xuống 416 kg mỗi giờ. Nồi thứ ba và nồi thứ tư tiết kiệm ngày càng ít. Ở đó chúng ta đã nói: "Dừng ở nồi thứ mấy là chuyện tiền." Vậy hãy đặt giá cho nó.

::: example ex:cos-second-pan (Mấy nồi?)
*Câu hỏi.* Hơi nước giá 30 đô la một tấn. Thêm một nồi thì tốn 60 000 đô la, trả trong mười năm với 10 phần trăm. Đây là các số tròn của chúng tôi. Mỗi năm phải chạy từ bao nhiêu giờ thì nồi thứ hai mới đáng mua? Còn nồi thứ ba và thứ tư?

*Một nồi trong một năm.* Theo @eq:cos-yearly-share, đó là 16,27 phần trăm của 60 000, tức là 9760 đô la mỗi năm.

*Hơi nước trong một giờ.* Nồi thứ hai tiết kiệm $823 - 416 = 407$ kg, đáng giá $0{,}407 \times 30 = 12{,}2$ đô la.

*Số giờ.* $9760/12{,}2 = 800$ giờ.

*Các nồi khác.* Bảng của @sec:enf-second-pan cho 280 kg với ba nồi và 210 kg với bốn nồi.

| Nồi | Hơi nước tiết kiệm mỗi giờ, kg | Đáng giá mỗi giờ, đô la | Đáng mua từ, giờ mỗi năm |
| --- | ---: | ---: | ---: |
| thứ hai | 407 | 12,2 | 800 |
| thứ ba | 136 | 4,1 | 2390 |
| thứ tư | 70 | 2,1 | 4650 |

*Trả lời.* Tuỳ vào đồng hồ. Một bếp nhỏ nấu si-rô 300 giờ mỗi năm thì cứ giữ một nồi. Một nhà máy đường làm 2000 giờ trong mùa thu và mùa đông thì lấy hai nồi. Một nhà máy chạy ngày đêm quanh năm thì lấy bốn nồi hoặc hơn.

*Nhìn lại.* Vẫn là điểm tốt nhất, lần này đi theo từng bậc. Bạn thêm nồi chừng nào nồi *tiếp theo* còn tiết kiệm nhiều hơn số nó tốn. Tất cả các nồi gộp lại tiết kiệm bao nhiêu thì không tính.
:::

::: figure fig:cos-second-pan-pays {fig=t1-12-second-pan-pays width=1}
Mỗi nồi thêm vào tiết kiệm bao nhiêu trong một năm, theo số giờ làm việc. Đường màu xám là chi phí của một nồi trong một năm. Đường nào cắt nó ở đâu thì từ đó nồi ấy bắt đầu đáng mua.
:::

Bạn có để ý phép cân bằng đã làm gì trong mục này không? Nó chẳng thay đổi chút nào. 407 kg là của Chương 8, dòng tuần hoàn là của Chương 5. Tiền đến sau cùng, và nó chỉ làm phép nhân.

::: figure fig:cos-check-lowest {fig=t1-12-check-lowest width=1}
Cho câu hỏi 1 ở dưới. Tổng của hai khoản chi trước khi thay đổi, và sau hai thay đổi khác nhau.
:::

::: check chk:cos-purge
1. Trong @fig:cos-check-lowest, một giá đã tăng gấp đôi ở A và giá kia tăng gấp đôi ở B. A là giá nào, B là giá nào? Nhờ đâu bạn thấy?
2. Giá khí và giá bơm đều tăng thêm một nửa. Dòng xả tốt nhất ra sao, và hoá đơn ra sao?
3. Ở điểm tốt nhất, khí mất tốn 2,0 và bơm tốn 5,8. Một người bạn nói: "Vậy nên để mất thêm khí, cho đến khi cả hai đều là 3,9." Bạn trả lời thế nào?
4. Một tiệm bánh làm 300 ngày mỗi năm, mỗi ngày 10 giờ. Với các con số của @ex:cos-second-pan, bạn có khuyên họ mua nồi thứ hai để nấu si-rô không? Còn nồi thứ ba?
:::
