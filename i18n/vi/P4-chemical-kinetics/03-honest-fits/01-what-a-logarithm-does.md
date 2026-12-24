---
title: Logarit làm gì
source: content/P4-chemical-kinetics/03-honest-fits/01-what-a-logarithm-does.md
source_hash: cf7630a0
translator: agent:vi-2026-12
reviewed_by: ""
---

Mẩu giấy thứ nhất là của một người đã làm điều mà phần lớn chúng ta được học. Lấy lượng còn lại $c$, lấy logarit của nó, vẽ theo thời gian, rồi đọc độ dốc. Với bậc một, các điểm nằm trên một đường thẳng, và độ dốc của nó là $-k$ (@eq:fas-first-order-line).

Mẩu giấy thứ hai là của một người đã khớp chính đường cong và không hề lấy logarit. Cùng các số đọc, cùng định luật. Làm sao hai người lại khác nhau được?

::: example ex:hon-four-ways (Bốn cách đi qua một tờ số liệu)
Cả bốn đều dùng lần chạy 26 ở 55 °C [@daniels1921]. Lượng còn lại là $c = p_0 - x$. Ở đây $x$ là lượng đã phản ứng, như bài báo in ra, và $p_0$ = 331,3 mmHg là lượng lúc đầu của bài báo, nên nó cũng là giá trị cuối của $x$.

- *Mẩu 1.* Một đường thẳng qua $\ln c$, cả 16 điểm có cùng một phiếu: $k$ = 0,0900 ± 0,0003 mỗi phút.
- *Mẩu 2.* Đường cong $c = c_0\,\mathrm{e}^{-kt}$ qua chính $c$, không có logarit, giá trị cuối lấy từ bài báo: $k$ = 0,0914 ± 0,0002 mỗi phút.
- *Mẩu 3.* Lại là đường cong, nhưng giá trị cuối là một con số mà phép khớp phải tìm: $k$ = 0,0923 ± 0,0003 mỗi phút, với giá trị cuối ở 330,2 ± 0,3 mmHg.
- *Mẩu 4.* Một đường thẳng qua logarit của áp suất thô, $\ln(P_\infty - P)$, cho 12 điểm từ 3 đến 18 phút: $k$ = 0,0973 ± 0,0007 mỗi phút.

Mỗi số ± là độ không đảm bảo đo chuẩn tính từ độ phân tán quanh đường khớp (@eq:fit-scatter và @eq:fit-slope-error).
:::

::: figure fig:hon-four-answers {fig=p4-03-four-answers width=1}
Bốn hằng số cùng thanh sai số của chúng. Không thanh nào chạm vào thanh khác. Dải xám là nơi chương này đi tới cho lần chạy này.
:::

Một trong bốn mẩu thì bạn đã giải thích được rồi. Mẩu 4 có các cặp $\ce{NO2}$ trong đó, mà áp kế đếm mỗi cặp là một phân tử (@sec:rat-pair). Đó là một lỗi về hoá học, và không môn thống kê nào sửa được nó. Ba mẩu kia thì đúng về hoá học. Chúng khác nhau vì cách khớp, và mục này xét chỗ khác nhau đầu tiên.

## Cùng một sai số, hai lần {#sec:hon-same-error-twice}

Hãy nghĩ về áp kế. Các tác giả nói rằng họ đọc nó đến khoảng 1 mmHg (trang 65). Điều đó đúng lúc bắt đầu cũng như lúc kết thúc lần chạy, vì áp kế không biết còn lại bao nhiêu $\ce{N2O5}$. Vậy hãy cho mỗi giá trị của $c$ một độ không đảm bảo đo $u$ bằng 1 mmHg.

Ở phút 3 còn lại 258,4 mmHg. Sai số 1 mmHg là 0,4 phần trăm của số ấy. Ở phút 38 còn lại 11,3 mmHg, và cũng 1 mmHg ấy là 9 phần trăm. Mà logarit thì đếm theo phần trăm: khi một con số tăng 1 phần trăm, logarit của nó tăng 0,01, dù bạn đang ở đâu.

::: figure fig:hon-error-through-a-log {fig=p4-03-error-through-a-log width=1}
Một dải, nhìn hai lần. Bên trái là một dải rộng 4 mmHg về mỗi phía của đường cong lần chạy 26, ở đâu cũng rộng như nhau. Bên phải là chính dải ấy sau khi lấy logarit. Nó loe ra như một chiếc kèn. Chúng tôi vẽ nó rộng gấp bốn lần mức của áp kế, để bạn nhìn thấy nó ở lúc đầu.
:::

::: law law:hon-weight-of-a-log (Sai số và trọng số của một logarit) {evidence=lab:hon-one-table-three-answers lean="none: độ dốc của logarit, và trọng số ở F3"}
Một số đọc $c$ có độ không đảm bảo đo $u$, và $u$ nhỏ so với $c$. Khi đó logarit của nó có độ không đảm bảo đo
$$ u(\ln c) = \frac{u}{c}, $$ {#eq:hon-error-of-a-log}
và trên đường thẳng của logarit, điểm ấy xứng đáng với trọng số
$$ w = \frac{c^2}{u^2}. $$ {#eq:hon-weight-of-a-log}
:::

::: derivation der:hon-weight-of-a-log (Bình phương từ đâu mà ra) {lean="none: một đạo hàm và một định nghĩa"}
Một thay đổi nhỏ $\delta$ của $c$ làm $\ln c$ thay đổi một lượng bằng độ dốc của logarit nhân với $\delta$, và độ dốc ấy là $1/c$. Vậy $u$ trở thành $u/c$. Trong một phép khớp, điểm có độ không đảm bảo đo $u_i$ có trọng số $1/u_i^2$ (@eq:fit-weights). Đặt $u/c$ vào chỗ của $u_i$ thì trọng số là $c^2/u^2$.
:::

Điều này làm gì trong lần chạy 26? Từ phút 3 đến phút 38, $c$ giảm từ 258,4 xuống 11,3 mmHg, tức là giảm 23 lần. Trọng số giảm theo bình phương của số ấy, tức là 523 lần. Ở mẩu thứ nhất, điểm cuối có một phiếu, bằng điểm đầu. Nó chỉ xứng đáng với một phần năm trăm lá phiếu.

## Ai xoay đường thẳng? {#sec:hon-who-turns-the-line}

Bạn có thể nói: một điểm trong mười sáu điểm thì làm hại được gì? Hãy nhìn chỗ nó đứng. Trong một đường bình phương tối thiểu, độ dốc là một tổng của các số đọc, và phiếu của mỗi số đọc tăng theo khoảng cách từ nó đến chỗ giữa của các thời điểm (@eq:fit-votes). Chỗ giữa của 16 thời điểm của ta là 14,25 phút. Điểm cuối cách đó 23,75 phút, xa hơn mọi điểm khác. Vậy nó cầm cánh tay đòn dài nhất.

Mỗi đơn vị của logarit ở điểm ấy làm độ dốc dời đi 0,0153 mỗi phút. Sai số 1 mmHg làm logarit của nó đổi 0,0885. Nhân hai số với nhau: $k$ đổi 0,00135 mỗi phút, tức là 1,5 phần trăm, chỉ vì *một* số đọc sai bằng bề rộng một vạch trên áp kế. Điểm đầu tiên cũng có sai số 1 mmHg. Nó làm $k$ dời đi 0,00003.

Vậy câu trả lời cho câu hỏi ở phần mở đầu là: quá nhiều phiếu, nhiều quá mức. Các điểm gần lúc cuối hét to. Chúng có cánh tay đòn dài và sai số lớn nhất, mà đường thẳng đơn giản của logarit thì không hỏi ai xem người ấy chắc chắn đến đâu.

::: figure fig:hon-last-points-shout {fig=p4-03-last-points-shout width=1}
Phần dư của hai đường thẳng qua các logarit của lần chạy 26. Bên trái, phiếu bằng nhau: $k$ = 0,0900, và đường thẳng ngả về phía điểm cuối, bất chấp các điểm bên cạnh. Bên phải, phiếu theo mức xứng đáng: $k$ = 0,0914. Đường thẳng đi qua các điểm đầu, và điểm cuối được phép nằm ở chỗ nó nằm.
:::

Cách chữa rất ngắn. Cho mỗi điểm trọng số $c^2$ rồi kẻ lại đường thẳng. ($u$ như nhau cho mọi điểm, và một thừa số chung không làm đường thẳng dời chỗ.) Độ dốc trở thành 0,0914 ± 0,0002 mỗi phút. Đó là con số của mẩu 2, đúng đến mọi chữ số được in ra. Hai người ấy không bất đồng về phản ứng. Họ bất đồng về các lá phiếu, và chưa ai nói với họ rằng đang có một cuộc bầu cử.

::: figure fig:hon-weight-by-hand {fig=p4-03-weight-by-hand width=1 interactive=weight-by-hand}
Hãy cho các điểm về sau nhiều phiếu hơn hoặc ít phiếu hơn, và nhìn hằng số. Ở luỹ thừa 0, mọi điểm có cùng trọng số. Ở luỹ thừa 2, mỗi điểm có trọng số $c^2$ mà nó xứng đáng. Quá 2 thì vài điểm đầu quyết định tất cả.
:::

## Nhìn độ lớn của một điểm {#sec:hon-size-of-a-point}

Có một thói quen giúp ích cho bạn. Hãy vẽ mỗi điểm to bằng trọng số của nó. Khi đó mắt bạn thấy điều mà phép khớp thấy.

::: figure fig:hon-weights-as-size {fig=p4-03-weights-as-size width=1}
Logarit của lượng còn lại trong lần chạy 26. Diện tích của mỗi chấm là trọng số mà nó xứng đáng. Sáu chấm đầu có 78 phần trăm của toàn bộ trọng số, và bốn chấm cuối cộng lại có 1 phần trăm. Chấm cuối cùng chỉ là một hạt bụi, và chúng tôi vẽ một vòng tròn quanh nó.
:::

Đừng hiểu điều này là "các điểm về sau vô dụng". Trên một đường thẳng của logarit với giá trị cuối *đã biết*, chúng nói rất ít về $k$. Chúng nói nhiều về một thứ khác, và đó là chính giá trị cuối. Ta sẽ trở lại với chúng ở @sec:an-end-that-nobody-knows.

## Khi đường thẳng đơn giản là đúng {#sec:hon-plain-line-right}

Không có gì ở đây chống lại bản thân logarit. Nó chống lại việc chia phiếu bằng nhau cho những sai số không bằng nhau. Vậy trước hết hãy hỏi: dụng cụ của tôi có loại sai số nào?

Có những sai số tính theo phần trăm. Bạn đo thể tích bằng một ống tiêm sai 2 phần trăm của lượng nó chứa, hoặc bạn pha loãng từng mẫu và mỗi lần mất một phần nhỏ của mẫu. Khi đó $u = a\,c$ với $a$ không đổi, và @eq:hon-error-of-a-log cho $u(\ln c) = a$, như nhau cho mọi điểm. Bây giờ đường thẳng đơn giản của logarit với phiếu bằng nhau mới là đường trung thực, còn một đường cong qua $c$ với phiếu bằng nhau thì sai.

::: figure fig:hon-when-the-log-is-right {fig=p4-03-when-the-log-is-right width=1}
Hai dụng cụ và hai cách khớp. Câu hỏi ở trên cùng quyết định, và chỉ bạn trả lời được, vì bạn biết dụng cụ ấy.
:::

Nhiều dụng cụ có cả hai loại. Một quang kế có một mức nhiễu lúc nào cũng có, và một phần thứ hai tăng theo tín hiệu. Với chúng, F3 có một quy tắc gồm hai số hạng, và @exr:hon-error-in-percent tìm ra trọng số.

::: pitfall pit:hon-log-of-noise (Logarit của nhiễu)
Gần lúc cuối của một lần chạy, số đọc có thể nhảy xuống dưới 0. Số âm không có logarit, và bảng tính báo lỗi. Có người xoá hàng ấy đi. Nhưng những hàng nhảy *lên* thì ở lại, nên phần đuôi còn lại nằm quá cao, và $k$ ra quá nhỏ. Ở đây logarit không chỉ giấu một sai số. Nó đã chọn điểm thay bạn.
:::

::: check chk:what-a-logarithm-does
1. Một số đọc 50 có độ không đảm bảo đo 1. Độ không đảm bảo đo của logarit của nó là bao nhiêu, và với số đọc 5 thì là bao nhiêu?
2. Trong một lần chạy có $u$ như nhau cho mọi điểm, một điểm có $c$ gấp đôi điểm khác. Trên đường thẳng của logarit, trọng số của chúng so với nhau thế nào?
3. Một cái cân cho mỗi khối lượng với sai số 3 phần trăm. Bạn chọn cách khớp nào?
4. @fig:hon-check-which-weights cho một lần chạy với ba bộ trọng số, vẽ bằng độ lớn. Sai số của tín hiệu như nhau cho mọi điểm. Hình nào đúng?
:::

::: figure fig:hon-check-which-weights {fig=p4-03-check-which-weights width=1}
Cho câu hỏi 4 của phần kiểm tra. Cùng sáu điểm trên một đường thẳng của logarit, với ba ý kiến về trọng số của chúng. Các số tự đặt ra.
:::

Nếu các trọng số xoá đi điều mà logarit đã làm, thì lấy logarit để làm gì?
