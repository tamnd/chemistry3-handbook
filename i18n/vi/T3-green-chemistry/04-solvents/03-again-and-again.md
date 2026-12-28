---
title: Lại một lần nữa
source: content/T3-green-chemistry/04-solvents/03-again-and-again.md
source_hash: 233e0ef5
translator: agent:vi-2026-12
reviewed_by: ""
---

Một cái chai mà bạn có thể mang trả mười lần đáng giá bằng mười cái chai. Ai cũng biết điều này. Nhưng hầu như không ai biết lần thứ mười một đáng giá bao nhiêu, hay cuối cùng cái chai mất ở đâu. Với một dung môi thì tính được cả hai, và kết quả là một bất ngờ nhỏ.

## Mười vòng cho một kilôgam {#sec:svt-ten-turns}

Dung môi rời quy trình vẫn là chất đã đi vào, chỉ bẩn đi. Vậy có thể làm sạch nó rồi dùng lại. Các nhà hoá học đã làm việc này để kiếm lời từ cuối những năm 1930, rất lâu trước khi có ai nói đến hoá học xanh [@aboagye2021]. Thường thì họ đun cho chất lỏng bay hơi khỏi chất bẩn rồi hứng lấy hơi. T1 có một từ cho đường quay về, dòng tuần hoàn (@def:rec-recycle).

::: definition def:svt-solvent-recovery (Thu hồi dung môi) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Thu hồi dung môi** là con đường trên đó dung môi đã dùng được làm sạch và đi vào mẻ sau. Phần quay lại là
$$ r = \frac{\text{dung môi sẵn sàng cho mẻ sau}}{\text{dung môi đã đi vào mẻ này}}. $$ {#eq:svt-share-back}
Phần còn lại, $1 - r$, bị mất và phải mua.
:::

::: figure fig:svt-ten-turns {fig=t3-04-ten-turns width=1}
Một kilôgam ở mức 90 phần trăm. Trong mỗi vòng, một phần mười của chỗ còn lại rơi xuống đống. Sau mười vòng, một phần ba của nó vẫn làm việc.
:::

Hãy đi theo một kilôgam. Ở vòng thứ nhất, cả kilôgam làm việc. Ở vòng thứ hai, 0,9 kg của nó làm việc, ở vòng thứ ba là 0,81 kg. Nó ít dần, ít dần, nhưng không bao giờ hết. Tất cả nó làm được bao nhiêu việc?

::: theorem thm:svt-turns (Số vòng của một dung môi) {lean="none: tổng của một chuỗi cấp số nhân, có trình bày trong bài"}
Khi mỗi lần phần $r$ quay lại và vẫn tốt như mới, một kilôgam dung môi làm được công việc của
$$ N = 1 + r + r^2 + r^3 + \ldots = \frac{1}{1 - r} $$ {#eq:svt-turns}
kilôgam, cho đến khi nó không còn gì.
:::

Có một cách để thấy điều này mà không cần chuỗi. Hãy nhìn một nhà máy chạy đều từ tháng này sang tháng khác. Trong mỗi vòng, nó có $m$ kilôgam trong các bình. Trong mỗi vòng nó mất $(1 - r)m$, và nó mua đúng chừng ấy. Vậy cứ mỗi kilôgam nó *mua* thì có $1/(1-r)$ kilôgam *làm việc*. Hai cách, một kết quả.

::: example ex:svt-turns (Từ hai vòng đến một trăm vòng)
Một kilôgam làm việc bao nhiêu lần ở các mức 50, 80, 90, 95 và 99 phần trăm?

*Phép tính.* $1/0{,}50 = 2$. Rồi $1/0{,}20 = 5$, $1/0{,}10 = 10$, $1/0{,}05 = 20$ và $1/0{,}01 = 100$.

*Nhìn lại.* Đi từ 50 lên 80 phần trăm, một bước 30 điểm, thêm được ba vòng. Đi từ 95 lên 99, một bước 4 điểm, thêm được 80 vòng. Đường cong trông bằng phẳng một quãng dài, rồi dựng lên như bức tường.
:::

::: figure fig:svt-turns-against-return {fig=t3-04-svt-turns-against-return width=1 interactive=svt-turns-against-return}
Số vòng theo phần quay lại. Trên màn hình, bạn kéo phần ấy và thấy số vòng cùng lượng phải mua.
:::

Định lí có một điều kiện, và người ta dễ đọc lướt qua nó: *tốt như mới*. Dung môi thật nhặt lấy những thứ mà không nồi chưng cất nào lấy ra được. Nếu mỗi lần chất lỏng kém đi một chút thì phải bỏ nó sớm hơn, và số vòng nhỏ hơn. Bạn sẽ tính điều này ở @exr:svt-quality-falls.

## Hãy nhìn vào phần mất {#sec:svt-look-at-the-loss}

Bây giờ đến dự đoán của bạn. Phần quay lại đi từ 90 lên 95 phần trăm. Nghe như là 5 phần trăm. Nhưng nhà máy không mua thứ quay lại. Nó mua thứ bị *mất*, và phần mất đi từ 10 xuống 5.

Vậy lượng phải mua giảm còn một nửa.

::: figure fig:svt-purchase {fig=t3-04-purchase-halves width=1}
Lượng một nhà máy phải mua khi mỗi mẻ cần 100 kg. Ở gần đỉnh, một bước năm điểm làm cái thanh ngắn đi một nửa.
:::

Đây là ý chính của mục này, và nó đúng với nhiều thứ khác: *khi bạn tiết kiệm, hãy nhìn vào phần còn có thể mất, đừng nhìn vào phần đã có.* Một nhà máy điện và một tài khoản ngân hàng cũng theo quy tắc ấy.

Nó còn cho bạn biết một điều về lời nói. "Chúng tôi tái chế 90 phần trăm" và "chúng tôi tái chế 95 phần trăm" nghe gần như nhau. Tính bằng số xe tải đến cổng thì bên này gấp đôi bên kia. Có thể đi xa đến đâu? Trong một trường hợp đã công bố, con đường đầu tiên trong phòng thí nghiệm để làm một thứ thuốc lấy 1300 lít dung môi cho một kilôgam. Con đường của nhà máy lấy 7 lít, với dung môi được đưa trở lại [@welton2015]. Hai việc cùng làm nên điều ấy: ít chất lỏng hơn trong mỗi bước, và nhiều chất lỏng quay lại hơn.

## Một phần mười mất ở đâu {#sec:svt-where-lost}

Không ai cố ý để mất một phần mười. Nó đi từng phần nhỏ, qua những cánh cửa khác nhau.

::: figure fig:svt-where-it-goes {fig=t3-04-where-it-goes width=1}
Một vòng tuần hoàn đặt ra, mỗi vòng có 100 kg. Mười kilôgam ra đi qua bốn cánh cửa, và mỗi cánh cửa cần một cách sửa khác.
:::

- **Vào không khí:** mỗi lần mở một cái bình là hơi bay ra. Những gam ấy có người hít phải, nên chúng tính hai lần, một lần trong bảng cân đối này và một lần ở Chương 2.
- **Theo sản phẩm:** lớp ướt mỏng cuối cùng trên các tinh thể rất khó lấy lại. Nó đi khi sản phẩm được làm khô.
- **Theo nước thải:** ethanol và acetone trộn với nước theo tỉ lệ nào cũng được. Ai rửa một sản phẩm ướt bằng nước thì tạo ra một hỗn hợp, và muốn tách nó ra lại phải tốn nhiều nhiệt. Với một số cặp thì một nồi chưng cất đơn giản không làm được chút nào (@def:dst-azeotrope).
- **Ở đáy nồi chưng cất:** chất bẩn phải ở lại trong một thứ gì đó, và thứ ấy là dung môi.

Điểm cuối có một bài học. Chất bẩn cần một đường *ra*. Nhà máy nào đưa trở lại 100 phần trăm dung môi thì cũng đưa trở lại 100 phần trăm những gì tan trong đó. T1 gọi đường ra ấy là dòng xả (@def:rec-purge). Vậy phần trăm cuối cùng không phải lúc nào cũng là do lười. Nó có thể là ống thoát của cả vòng.

Còn một hỗn hợp thì sao? Ở @sec:svt-blend nó đã hoà tan chất rắn của chúng tôi rất tốt. Nhưng hai chất lỏng không rời vòng theo những phần bằng nhau. Chất nhẹ hơn bay đi nhanh hơn, và sau vài vòng, hỗn hợp trong bể đã khác. Khi đó phải có người đo nó và thêm phần còn thiếu. Vì vậy các nhà máy thích làm việc với một chất lỏng, dù trong bình thì một hỗn hợp có thể tốt hơn.

## Nhiệt cho mỗi vòng {#sec:svt-heat-for-a-turn}

"Thu hồi" không có nghĩa là "không mất gì". Muốn đưa một chất lỏng trở lại bằng cách đun sôi thì phải đun sôi nó. Thế là bao nhiêu nhiệt?

::: figure fig:svt-heat-to-boil {fig=t3-04-heat-to-boil width=1}
Nhiệt để biến một kilôgam của sáu chất lỏng thành hơi ở điểm sôi của chúng. Nước cần nhiều hơn gấp đôi chất đứng sau nó.
:::

Sáu chất lỏng, và nước nhô lên như một ngọn tháp. Các phân tử của nó giữ nhau bằng liên kết hydrogen, và trong một kilôgam có rất nhiều phân tử. Đây lại là con số thứ ba của tấm bản đồ (@ex:svt-heat-and-place), lần này ở dạng một hoá đơn. Ethanol lấy 0,84 MJ, tức 37 phần trăm của 2,26 MJ của nước.

Những con số này là phần nhỏ nhất của sự thật. Một nồi chưng cất thật còn phải làm nóng chất lỏng trước, cho một phần chảy trở lại xuống cột, và mất nhiệt qua thành. Nó lấy nhiều hơn, thường là gấp vài lần. Mặt khác, nó có thể dùng lại nhiệt của hơi. Chương 6 mở bảng cân đối ấy.

## Đốt đi hay đưa trở lại? {#sec:svt-burn-or-back}

Dung môi đã dùng cũng có nhiệt cháy. Vậy một hãng có hai con đường. Hãng có thể đốt chất lỏng cũ, dùng nhiệt, rồi mua mới. Hoặc hãng có thể đưa chất cũ trở lại và chỉ mua phần thiếu. Con đường nào cần ít năng lượng hơn?

::: figure fig:svt-burn-or-back {fig=t3-04-burn-or-bring-back width=1}
Một kilôgam đã dùng và hai con đường, cho hai dung môi đặt ra. Với A thì đưa trở lại tốt hơn, với B thì đốt đi tốt hơn.
:::

::: example ex:svt-burn-or-back (Hai dung môi, hai câu trả lời)
Dung môi A tốn 60 MJ để làm ra và cho 20 MJ khi cháy. Một nồi chưng cất đưa trở lại 95 phần trăm và lấy 5 MJ. Dung môi B tốn 15 MJ để làm ra và cho 10 MJ. Nó khó tách: nồi chưng cất lấy 12 MJ và chỉ đưa trở lại 90 phần trăm. Mọi con số là cho một kilôgam, và tất cả đều do chúng tôi đặt ra.

*Dung môi A.* Đốt rồi mua mới: $60 - 20 = 40$ MJ. Đưa trở lại: $5 + 0{,}05 \times 60 = 8$ MJ. Đưa trở lại thắng rất xa.

*Dung môi B.* Đốt rồi mua mới: $15 - 10 = 5$ MJ. Đưa trở lại: $12 + 0{,}10 \times 15 = 13{,}5$ MJ. Ở đây ngọn lửa thắng.

*Nhìn lại.* Câu trả lời tuỳ vào năng lượng giấu trong một kilôgam *mới*. Một bài tổng quan đi đến đúng quy tắc ấy từ các nhà máy thật: khi việc làm ra dung môi là gánh nặng nhỏ thì đốt nó và dùng nhiệt có thể là tốt nhất, còn khi gánh nặng ấy lớn thì thường đưa nó trở lại là tốt nhất [@welton2015]. Bảng cân đối của chúng tôi chỉ tính năng lượng. Carbon dioxide của ngọn lửa nằm ở Chương 10, và ở đó đường ranh giới của bảng cân đối phải vẽ lại từ đầu.
:::

::: figure fig:svt-check-loop {fig=t3-04-check-loop-account width=1}
Bảng cân đối một tháng của một nhà máy đặt ra. Thiếu một con số.
:::

::: check chk:svt-loop (Tự kiểm tra)
1. Trong @fig:svt-check-loop, bao nhiêu dung môi đã đi qua cánh cửa có dấu hỏi? Bạn sẽ xem cánh cửa nào trước, và vì sao?
2. Phần quay lại ở nhà máy này là bao nhiêu, và một kilôgam đi được bao nhiêu vòng?
3. Nhà máy đóng hẳn một cánh cửa, cánh cửa ra không khí. Nó phải mua ít đi bao nhiêu?
4. Một người bán hàng chào một cái máy nâng phần quay lại từ 98 lên 99 phần trăm. "Chỉ một phần trăm thôi," ông giám đốc nói. Bạn trả lời thế nào?
:::
