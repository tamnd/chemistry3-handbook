---
title: So với một chất chuẩn
source: content/P9-photochemistry/05-counting-the-photons/02-against-a-reference.md
source_hash: 39d2255a
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn muốn biết một cái bình đã nhận bao nhiêu photon. Bạn không nhìn thấy chúng, và cũng không thể dừng đèn lại để ngó vào trong. Làm gì bây giờ?

Bạn làm như một người nấu bếp mất quả cân nhưng vẫn còn một cái túi ghi "1 kg". Đặt cái túi lên một bên, và thứ chưa biết lên bên kia.

## Hai cái bình và một ngọn đèn {#sec:qyd-two-flasks}

::: figure fig:qyd-two-flasks {fig=p9-05-two-flasks-one-lamp width=1}
Ý của một chất chuẩn. Cùng một ngọn đèn chiếu trong cùng một thời gian, trước hết vào bình có chất chuẩn, rồi vào bình có chất chưa biết. Số photon chiếu tới như nhau, và nó biến khỏi kết quả.
:::

Hãy lấy một phản ứng với ánh sáng mà người khác đã đo rất cẩn thận. Hiệu suất $\Phi_\mathrm{ref}$ của nó đã biết. Ngọn đèn chiếu vào nó một lúc, và người ta tìm thấy $n_\mathrm{ref}$ mol sản phẩm. Khi ấy bạn biết nó đã *nhận* bao nhiêu photon:

$$ \text{số photon chất chuẩn đã nhận} = \frac{n_\mathrm{ref}}{\Phi_\mathrm{ref}} . $$

Độ hấp thụ của nó là $A_\mathrm{ref}$, vậy nó đã nhận phần $1 - 10^{-A_\mathrm{ref}}$ của số photon chiếu tới. Chia cho phần này, bạn có số photon *chiếu tới*:

$$ N_0 = \frac{n_\mathrm{ref}}{\Phi_\mathrm{ref}\,(1 - 10^{-A_\mathrm{ref}})} . $$

Bây giờ chất chưa biết đứng vào đúng chỗ ấy, và ngọn đèn chiếu trong cùng một thời gian. Cũng $N_0$ photon chiếu tới. Chất chưa biết nhận phần $1 - 10^{-A}$ của số đó và cho $n$ mol sản phẩm. Hiệu suất của nó là $n$ chia cho số photon nó đã nhận. Ghép hai dòng lại, và $N_0$ biến mất:

$$ \Phi = \Phi_\mathrm{ref}\;\frac{n/(1 - 10^{-A})}{n_\mathrm{ref}/(1 - 10^{-A_\mathrm{ref}})} . $$ {#eq:qyd-relative}

Hãy đọc to nó lên: sản phẩm cho mỗi phần ánh sáng ở đây, chia cho sản phẩm cho mỗi phần ánh sáng ở kia, nhân với cái đã biết. Trong đó không có gì hỏi ngọn đèn sáng đến đâu. Bạn cần hai cái bình, một ngọn đèn không thay đổi, và con số của một người khác.

::: example ex:qyd-unknown-yield (Một phản ứng chưa biết)
*Câu hỏi.* Một chất chuẩn có hiệu suất 0,50 và độ hấp thụ 2,0. Sau mười phút, người ta tìm thấy 2,00 µmol sản phẩm của nó. Một phản ứng chưa biết có độ hấp thụ 0,30 cho 0,90 µmol trong cùng mười phút, dưới cùng ngọn đèn. Hiệu suất của nó là bao nhiêu? (Các con số là tự nghĩ ra.)

*Các photon.* Chất chuẩn đã nhận $2{,}00/0{,}50 = 4{,}00$ µmol. Đó là phần $1 - 10^{-2{,}0} = 0{,}990$ của số chiếu tới, vậy có $4{,}04$ µmol chiếu tới.

*Chất chưa biết.* Nó nhận phần $1 - 10^{-0{,}30} = 0{,}499$ của số ấy, tức 2,015 µmol. Hiệu suất của nó là $0{,}90/2{,}015 = 0{,}447$.

*Nhìn lại.* Ta đã cho chất chuẩn hai chữ số, nên kết quả không có nhiều hơn hai: 0,45. Còn nếu bạn quên hai phần kia thì sao? Khi ấy bạn tìm được $0{,}50 \times 0{,}90/2{,}00 = 0{,}23$, khoảng một nửa của giá trị đúng. Chất chưa biết sẽ bị đổ lỗi vì mọi ánh sáng đã đi qua nó.
:::

Hai cái bình phải gặp *cùng một* thứ ánh sáng. Cùng một ngọn đèn thì chưa đủ. Màu phải như nhau, vệt sáng phải to như nhau, và ngọn đèn không được yếu đi ở giữa chừng. Nếu chất chuẩn được đo ở một bước sóng khác, bạn còn phải biết ở đó ngọn đèn cho bao nhiêu photon.

## Bao nhiêu bị hấp thụ {#sec:qyd-how-much}

::: figure fig:qyd-absorbed-not-sent {fig=p9-05-absorbed-not-sent width=0.9}
Phần ánh sáng mà một dung dịch nhận. Đường nét đứt là $2{,}303\,A$, và nó chỉ khớp ở đoạn đầu. Ở $A = 1$, dung dịch nhận 90 phần trăm, và dù đặc đến đâu cũng không dung dịch nào nhận được nhiều hơn tất cả.
:::

Phần $1 - 10^{-A}$ giấu một cái bẫy. Với $A$ nhỏ, nó gần bằng $2{,}303\,A$, vì $10^{-A} = \mathrm{e}^{-2{,}303A}$ và $\mathrm{e}^{-x}$ vào khoảng $1 - x$. Ở vùng này, độ hấp thụ gấp đôi thì nhận ánh sáng gấp đôi. Nhiều người nhớ điều đó như một quy tắc, rồi dùng nó ở nơi nó không còn đúng nữa.

| Độ hấp thụ $A$ | 0,02 | 0,05 | 0,10 | 0,30 | 0,50 | 1,0 | 2,0 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Phần bị hấp thụ | 0,045 | 0,109 | 0,206 | 0,499 | 0,684 | 0,900 | 0,990 |
| $2{,}303\,A$ | 0,046 | 0,115 | 0,230 | 0,691 | 1,15 | 2,30 | 4,61 |

Table: Phần ánh sáng mà một dung dịch nhận, và đường thẳng.

Ở $A = 0{,}10$, đường thẳng sai 12 phần trăm. Ở $A = 0{,}50$, nó nói rằng số ánh sáng bị hấp thụ nhiều hơn số đang có.

Vậy có hai chỗ an toàn. Trong một dung dịch đặc, từ $A = 2$ trở lên, gần như tất cả bị hấp thụ, và $A$ đúng bằng bao nhiêu thì không quan trọng lắm. Đó là chỗ tốt cho một phản ứng. Trong một dung dịch loãng, dưới $A = 0{,}05$, mọi lớp của chất lỏng nhận ánh sáng như nhau. Đó là chỗ tốt cho sự phát sáng, vì một dung dịch chất màu đặc tự nuốt ánh sáng của mình trên đường ra.

## Hai sự phát sáng cạnh nhau {#sec:qyd-two-glows}

Với sự phát sáng, các sự kiện là những photon đi ra. Đầu dò chỉ thấy những photon bay vào cửa sổ của nó, một phần nhỏ của tất cả. Nhưng nếu chất chuẩn đứng vào đúng chỗ ấy, nó mất đi một phần y như thế, và phần mất biến khỏi kết quả, giống như ngọn đèn.

::: figure fig:qyd-two-dyes {fig=p9-05-area-against-absorbance width=0.95}
Hai chất màu, mỗi chất ở bốn nồng độ, các điểm tự nghĩ ra. Trục ngang: phần ánh sáng bị hấp thụ. Trục đứng: số photon mà đầu dò đếm, theo đơn vị riêng của nó. Mỗi chất màu có một đường thẳng đi qua số 0, và độ dốc đi với hiệu suất của nó.
:::

Mỗi chất màu một nồng độ là đủ. Vì sao lại lấy bốn? Vì bốn điểm có thể không đồng ý với nhau. Nếu chúng nằm trên một đường thẳng qua số 0 thì không có gì lạ đang xảy ra: không có chất bẩn nào tự phát sáng, không có dung dịch nào nuốt ánh sáng của mình, không có độ hấp thụ nào bị đọc sai. Một điểm đơn độc không bao giờ cho bạn biết rằng nó sai.

Độ dốc là "số photon đếm được cho mỗi phần ánh sáng bị hấp thụ". Vậy các hiệu suất tỉ lệ với nhau như các độ dốc:

$$ \frac{\Phi}{\Phi_\mathrm{ref}} = \frac{\text{độ dốc}}{\text{độ dốc}_\mathrm{ref}} . $$

(Điều này đúng khi cả hai chất màu ở trong cùng một dung môi. Ánh sáng gãy khúc khi ra khỏi chất lỏng, và từ một dung môi khác thì đầu dò bắt được nhiều hơn hay ít hơn một chút. Hệ số hiệu chỉnh là bình phương của tỉ số hai chiết suất [@wikipediaquantumyield2026].)

::: example ex:qyd-two-slopes (Một hiệu suất từ hai độ dốc)
*Câu hỏi.* Trong @fig:qyd-two-dyes, chất chuẩn là fluorescein trong một base yếu. Hiệu suất của nó là 0,90 ± 0,02 [@gaigalas2008]. Các độ dốc là tự nghĩ ra: 4,50 cho chất chuẩn và 2,75 cho chất chưa biết, mỗi số có độ không đảm bảo 2 phần trăm. Cả hai ở trong cùng một dung môi. Hiệu suất là bao nhiêu, và nó chắc đến đâu?

*Tính.* $0{,}90 \times 2{,}75/4{,}50 = 0{,}55$.

*Độ không đảm bảo.* Chất chuẩn có $0{,}02/0{,}90 = 2{,}2$ phần trăm, và mỗi độ dốc có 2 phần trăm. Các độ không đảm bảo độc lập cộng theo bình phương: $\sqrt{2{,}2^2 + 2{,}0^2 + 2{,}0^2} = 3{,}6$ phần trăm. Tức là 0,02.

*Viết đầy đủ.* "Hiệu suất của sự phát sáng là 0,55 ± 0,02 với ánh sáng 490 nm, đo so với fluorescein có 0,90." Bây giờ người khác có thể dùng nó, và người khác có thể sửa nó.
:::

Hãy nhìn lại độ không đảm bảo. Hai độ dốc có thể tốt lên nhờ kiên nhẫn. Còn 2,2 phần trăm của chất chuẩn thì không. Dù phòng thí nghiệm của bạn cẩn thận đến đâu, kết quả của bạn cũng không tốt hơn chất chuẩn của bạn.

::: figure fig:qyd-check-unknown {fig=p9-05-check-unknown-dye width=0.85}
Cho @chk:qyd-unknown. Các điểm tự nghĩ ra cho hai chất màu trong cùng một dung môi. Đường ở trên thuộc về chất chuẩn.
:::

::: check chk:qyd-unknown
1. Chất chuẩn trong @fig:qyd-check-unknown có hiệu suất 0,60. Hãy đọc hai độ dốc và tìm hiệu suất của chất màu kia.
2. Bốn điểm của một chất màu thứ ba nằm trên một đường thẳng không đi qua số 0. Nó cắt trục ở phía trên số 0. Lí do có thể là gì?
3. Bạn làm lại mọi thứ với một ngọn đèn sáng gấp đôi. Chuyện gì xảy ra với các độ dốc, và với hiệu suất?
:::
