---
title: Một lần, và mỗi năm
source: content/T1-chemical-engineering-principles/12-what-does-it-cost/02-once-and-every-year.md
source_hash: 4610214f
translator: agent:vi-2026-12
reviewed_by: ""
---

Một gia đình mua chiếc xe 20 000 euro. Trong tháng đầu, họ còn trả 80 euro tiền xăng. "Tháng này chiếc xe tốn của nhà mình 20 080 euro," người cha nói. "Còn tháng sau thì 80." Cách tính này có gì đó không ổn. Nhưng là gì?

Ông đã cộng một khoản trả *một lần* với một khoản trả *mỗi tháng*. Chiếc xe sẽ chạy mười năm. Xăng của tháng Ba thì hết tháng Ba là hết.

## Hai túi tiền {#sec:cos-two-purses}

Nhà máy nào cũng có đúng hai túi tiền ấy.

::: definition def:cos-capital (Chi phí đầu tư) {lean="none: định nghĩa một từ, không có gì để chứng minh"}
**Chi phí đầu tư** của một nhà máy là khoản tiền trả một lần để xây nó. Đơn vị của nó là tiền: đô la, euro.
:::

::: definition def:cos-operating (Chi phí vận hành) {lean="none: định nghĩa một từ, không có gì để chứng minh"}
**Chi phí vận hành** của một nhà máy là số tiền cần để cho nó chạy. Đơn vị của nó là tiền trong một khoảng thời gian, hoặc tiền cho một tấn: đô la mỗi năm, đô la mỗi tấn.
:::

Đơn vị cho bạn biết rằng không được cộng hai thứ ấy. Một khoản tính bằng đô la và một khoản tính bằng đô la mỗi năm khác nhau như cái hồ khác con sông. Ở Chương 2, bạn đã học rằng không được cộng kilôgam với kilôgam mỗi giờ. Đây cũng là quy tắc ấy.

Trong chi phí vận hành lại có hai loại. *Khí* thì trả theo từng tấn. Nhà máy đứng im thì không phải mua khí. *Người, sửa chữa và bảo hiểm* thì trả theo năm. Nhà máy có thể đứng im mà hoá đơn vẫn đến.

::: figure fig:cos-once-and-every-year {fig=t1-12-once-and-every-year width=1}
Một nhà máy giá 100 triệu đô la, nhìn theo hai cách. Bên trái, tiền trả một lần. Bên phải, vay đúng số tiền ấy với lãi suất 10 phần trăm và trả dần thành mười phần bằng nhau, mỗi năm 16,3 triệu.
:::

## Đổi cái này sang cái kia {#sec:cos-one-axis}

Bạn muốn đặt cả hai lên cùng một trục. Vậy hãy đổi khoản trả một lần thành một khoản cho mỗi năm. Dễ hình dung nhất là một khoản vay. Hôm nay ngân hàng trả tiền xây nhà máy, rồi công ty trả lại ngân hàng, mỗi năm một số tiền như nhau.

Bao nhiêu? "100 triệu trong mười năm, vậy là 10 triệu một năm." Như thế là quá ít, vì ngân hàng còn đòi *tiền lãi*. Với lãi suất 10 phần trăm, ai vay 100 thì sau một năm nợ 110. Hãy nhìn một khoản vay nhỏ: 100 đô la, ba năm, 10 phần trăm. Số tiền đúng phải trả là 40,21 đô la mỗi năm. Thử xem:

| Năm | Nợ đầu năm | Cộng lãi | Trả | Còn lại |
| ---: | ---: | ---: | ---: | ---: |
| 1 | 100,00 | 110,00 | 40,21 | 69,79 |
| 2 | 69,79 | 76,77 | 40,21 | 36,56 |
| 3 | 36,56 | 40,21 | 40,21 | 0,00 |

Sau lần trả thứ ba thì hết nợ. Vậy tìm 40,21 bằng cách nào?

::: theorem thm:cos-yearly-share (Phần trả hằng năm)
Một số tiền $C$ được vay với lãi suất năm $i$ và trả lại bằng $N$ lần trả như nhau, mỗi lần vào cuối một năm. Mỗi lần trả là
$$ C \cdot \frac{i}{1 - (1+i)^{-N}} . $$ {#eq:cos-yearly-share}
Với $i = 0$ thì nó là $C/N$.
:::

::: lean thm:cos-yearly-share
**Máy tính đã kiểm tra điều này.** Lean theo dõi món nợ từ năm này sang năm khác. Sau $N$ lần trả như nhau, món nợ bằng không khi và chỉ khi mỗi lần trả là số ở @eq:cos-yearly-share. Với $i = 0$ thì nó là $C/N$. Việc lãi suất năm và khoản trả giữ nguyên trong mọi năm thì đưa vào làm giả thiết.
:::

*Công thức từ đâu ra.* Khoản tiền đến sau một năm nữa thì hôm nay đáng giá ít hơn, vì tiền của hôm nay đến lúc ấy có thể lớn lên theo hệ số $1+i$. Vậy một lần trả $P$ sau một năm tính là $P/(1+i)$ hôm nay, sau hai năm là $P/(1+i)^2$, và cứ thế. Cả $N$ lần trả cộng lại phải đáng giá $C$ hôm nay. Đó là một tổng mà số hạng nào cũng bằng số hạng trước nhân $1/(1+i)$, và @exr:cos-derive-share cộng nó lại.

*Thử lại.* Với ba năm ở 10 phần trăm: $1{,}1^{-3} = 0{,}7513$, và $0{,}10/(1 - 0{,}7513) = 0{,}4021$. Đó là 40,21.

::: example ex:cos-yearly-share (Mười năm hay hai mươi năm)
*Câu hỏi.* Mỗi năm một nhà máy tốn bao nhiêu phần giá của nó, nếu trả trong 20 năm với lãi suất 5 phần trăm? Với 10 phần trăm? Và trong 10 năm với 10 phần trăm?

*20 năm, 5 phần trăm:* $1{,}05^{-20} = 0{,}3769$, vậy $0{,}05/0{,}6231 = 0{,}0802$. Đó là 8,0 phần trăm mỗi năm.

*20 năm, 10 phần trăm:* $1{,}10^{-20} = 0{,}1486$, vậy $0{,}10/0{,}8514 = 0{,}1175$. Đó là 11,7 phần trăm.

*10 năm, 10 phần trăm:* $1{,}10^{-10} = 0{,}3855$, vậy $0{,}10/0{,}6145 = 0{,}1627$. Đó là 16,3 phần trăm.

*Nhìn lại.* Trong 20 năm với 10 phần trăm, công ty trả $20 \times 11{,}7 = 235$ phần trăm của giá ban đầu. Hơn một nửa số đó là tiền lãi. Ai cho vay, và với lãi suất nào, làm chi phí của một tấn thay đổi nhiều ngang với một kĩ sư giỏi.
:::

::: figure fig:cos-loan-slider {fig=t1-12-loan-slider width=1 interactive=cos-loan}
Phần trả hằng năm theo số năm. Hãy thay đổi lãi suất và số năm. Khi số năm lớn, đường cong không đi về 0. Nó đi về chính lãi suất: một khoản vay không bao giờ hết thì tốn đúng tiền lãi của nó.
:::

Bây giờ 168 đô la của @sec:cos-bar-of-a-tonne không còn bí mật nữa. Nhà máy của ta giá 500 triệu đô la, trả trong 20 năm với 10 phần trăm. Thế là 58,7 triệu mỗi năm. Chia cho 350 000 t của một năm, bạn được 168 đô la cho mỗi tấn.

Có thể bạn cãi: "Nhưng công ty chúng tôi không vay. Chúng tôi trả bằng tiền của mình." Vậy thì công ty đã bỏ mất số tiền lãi mà khoản ấy có thể kiếm được ở nơi khác. Phép tính vẫn thế, chỉ là không ai gửi thư đòi.

## Đồng hồ cũng tốn tiền {#sec:cos-hours}

Khí thì trả theo từng tấn. Nhà máy và người thì trả theo năm, cộng lại là 76,2 triệu đô la, dù có ai làm việc hay không. Vậy nhà máy chạy càng ít giờ thì càng ít tấn phải gánh số tiền ấy (@fig:cos-hours-of-a-year).

::: figure fig:cos-hours-of-a-year {fig=t1-12-hours-of-a-year width=1}
Chi phí của một tấn theo số giờ nhà máy chạy trong một năm. Số tròn của chúng tôi. Một năm có 8760 giờ.
:::

Với 8400 giờ, một tấn tốn 368 đô la. Với 4200 giờ là 586: khí vẫn 150, còn phần kia tăng gấp đôi từ 218 lên 436. Vì thế một nhà máy lớn chạy ngày đêm, chạy cả Chủ nhật lẫn đêm giao thừa. Chẳng phải vì có ai cần ammonia lúc ba giờ sáng.

Vậy khi nào thì dừng lại là hơn? Ở đây nhiều người nhầm. Giả sử giá ammonia giảm còn 300 đô la. Một tấn của ta tốn 368. Đóng cửa nhà máy chăng? Khoan đã. Đóng cửa thì bạn đỡ được 150 tiền khí, nhưng vẫn nợ 76,2 triệu kia. Cho chạy thì mỗi tấn mang về 300, trả tiền khí của nó rồi còn 150 để gánh phần còn lại. Bạn lỗ, nhưng lỗ ít hơn so với khi đóng cửa. Chỉ khi giá xuống thấp hơn tiền *khí* thì dừng ngay mới là hơn.

Tháng 8 năm 2022, chuyện ấy đã xảy ra. Khí ở châu Âu đắt đến mức ngành này cho dừng một thời gian 70 phần trăm số nhà máy ammonia, vì sản xuất không còn có lãi [@eufertilisers2022]. Các nhà máy không hỏng. Phép cân bằng của chúng vẫn khớp. Phép tính tiền cho một tấn thì không.

::: figure fig:cos-check-once-or-every-year {fig=t1-12-check-once-or-every-year width=1}
Cho câu hỏi 1 ở dưới. Mười khoản chi của một xưởng bia nhỏ, không theo thứ tự nào.
:::

::: check chk:cos-once
1. Xếp mười khoản chi của @fig:cos-check-once-or-every-year vào ba nhóm: trả một lần, trả theo năm, trả theo từng lít. Khoản nào làm bạn phân vân?
2. Một cái máy giá 50 000 euro và dùng được mười năm. Lãi suất là 5 phần trăm. Mỗi năm nó tốn bao nhiêu? Nếu không có lãi thì là bao nhiêu?
3. Một nhà máy chỉ chạy một nửa số giờ. Một tấn của nó có tốn gấp đôi không? Khi nào thì đúng gấp đôi?
4. Giá ammonia là 200 đô la một tấn, và nhà máy của ta trả 150 cho khí. Chạy hay dừng?
:::
