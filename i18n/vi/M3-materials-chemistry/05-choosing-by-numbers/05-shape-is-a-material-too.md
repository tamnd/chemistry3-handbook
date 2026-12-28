---
title: Hình dạng cũng là một vật liệu
source: content/M3-materials-chemistry/05-choosing-by-numbers/05-shape-is-a-material-too.md
source_hash: 870561b6
translator: agent:vi-2026-12
reviewed_by: ""
---
Cho đến giờ, cây sào nào cũng đặc và tròn. Thật ra thì vì sao? Có ai đòi thế đâu. Ta đã thấy rằng phần giữa của một cây sào bị uốn hầu như chẳng làm gì (@sec:idx-where). Nó chỉ đi theo, mà vẫn nặng đủ phần của mình. *Nếu ta bỏ nó đi thì sao?*

## Cây sào không có ruột {#sec:idx-tube}

Lấy phần bên trong đi, và bạn có một cái ống. Với ống có bán kính ngoài $r$ và bán kính trong $q$, mômen quán tính của tiết diện là của hình tròn đầy, trừ đi của cái lỗ:

$$
I = \frac{\pi}{4}\left(r^4 - q^4\right)
$$ {#eq:idx-tube}

Cái ống đã mất một thứ gì đó, nên với *cùng* bán kính ngoài, nó kém cứng vững hơn thanh đặc. Nhưng đó là một món hời. Cái lỗ rộng 0,9 bán kính lấy đi 81 phần trăm khối lượng mà chỉ lấy đi 66 phần trăm độ cứng vững. Bây giờ làm ống to ra một chút, và độ cứng vững đã mất trở lại.

::: figure fig:idx-rod-and-tube {fig=m3-05-rod-and-tube width=1}
Hai mặt cắt của cùng một hợp kim nhôm, đều vẽ to gấp 32 lần. Làm sào dài 0,50 m thì chúng cứng vững như nhau.
:::

::: example ex:idx-tube (Cuộc đánh cuộc với một cái ống)
*Cây sào hợp kim nhôm có đường kính 9,39 mm và nặng 93,8 g. Hãy thay nó bằng một cái ống có thành dày bằng một phần mười bán kính ngoài. Ống rộng bao nhiêu, nặng bao nhiêu, và ứng suất ở mặt ngoài là bao nhiêu?*

*Những gì đã biết.* Công việc như cũ và vật liệu như cũ. Vậy $I$ phải như cũ.

*Cách làm.* Viết $q = 0{,}9\,r$, rồi so $I$ và diện tích với của thanh đặc.

*Thực hiện.* $I = \dfrac{\pi r^4}{4}(1 - 0{,}9^4) = 0{,}344 \cdot \dfrac{\pi r^4}{4}$. Muốn có cùng $I$ thì bán kính phải tăng $0{,}344^{-1/4} = 1{,}306$ lần. Ống rộng 12,3 mm, và thành của nó dày 0,61 mm.

Diện tích bằng $1{,}306^2 \times (1 - 0{,}9^2) = 0{,}324$ diện tích của thanh. Vậy khối lượng là $0{,}324 \times 93{,}8 = 30{,}4$ g.

Để tìm ứng suất, đặt $F = 48EI\delta/L^3$ vào $\sigma = FLr/(4I)$. Mômen quán tính bị khử, và còn lại

$$
\sigma = \frac{12\,E\,\delta\,r}{L^2}.
$$ {#eq:idx-skin-bend}

Nó chỉ tăng theo bán kính. Vậy nó là $1{,}306 \times 154 = 201$ MPa. Hợp kim này chịu được 248 MPa.

*Nhìn lại.* Chưa đến một phần ba khối lượng, và nó nhẹ hơn cả cây sào đặc bằng sợi carbon trong nhựa với 34 g. Ứng suất đã tiến gần hơn đến giới hạn của nó, và đó là cái giá.
:::

Vậy đổi *hình dạng* đã làm được nhiều bằng đổi từ nhôm sang sợi carbon. Vì thế chúng tôi gọi hình dạng cũng là một vật liệu. Trên bản đồ, bạn có thể đối xử với nó như thế: một cái ống nhôm làm được việc của một chất rắn có khối lượng riêng nhỏ hơn.

Xương, cọng cỏ, khung xe đạp và cột buồm đều rỗng. Bạn có nói được bằng một câu cho mỗi thứ không? *Nó bị uốn, và phần giữa chỉ thêm nặng.* Với dây cáp của thang máy thì câu ấy vô nghĩa. Khi chịu kéo, thớ nào cũng làm việc như nhau, và phần giữa đáng giá bằng mặt ngoài.

## Đi được xa đến đâu? {#sec:idx-wall}

Nếu thành ống bằng một phần mười là tốt thì một phần trăm hẳn phải tuyệt vời. Theo @eq:idx-tube thì đúng thế. Khối lượng cứ giảm mãi khi ống rộng ra và mỏng đi. Trong bếp nhà bạn có một thứ cho thấy chuyện ấy kết thúc ở đâu: một lon nước ngọt đã uống hết. Đó là một cái ống rộng có thành mỏng, và hai ngón tay là bóp móp được.

::: figure fig:idx-wall {fig=m3-05-wall-that-folds width=1}
Hai cái ống bị uốn. Ở phía trên, thành ống bị ép dọc theo chiều dài. Khi quá mỏng, nó gập vào trong.
:::

Thành của một cái ống bị uốn tự nó cũng là một tấm, và ở phía trên thì tấm ấy bị ép. Một tấm mỏng bị ép không ngắn lại ngoan ngoãn như một khối dày. Nó né sang bên. Chỉ một chỗ móp, và mặt cắt ở đó dẹt xuống, mặt ngoài lọt vào giữa, và độ cứng vững mất hẳn. Chuyện xảy ra trong nháy mắt, và thường không báo trước.

Các công thức của ta không biết gì về điều đó, vì chúng coi mặt cắt là không đổi. Vì vậy ở đây chúng tôi không đưa ra quy tắc nào cho thành mỏng nhất. Ta chỉ giữ điều kiện thứ ba trong đầu: *đủ cứng vững, đủ bền, và thành không bị gập.*

## Một nếp gấp {#sec:idx-fold}

Một tờ giấy văn phòng không tự mang nổi mình qua khoảng trống 20 cm. Nó rũ xuống như mảnh vải. Gấp nó thành sóng, và nó đứng thẳng như tấm ván. Bạn chẳng thêm gì cả. Vậy chuyện gì đã xảy ra?

::: example ex:idx-fold (Gấp mười nghìn lần)
*Một dải giấy rộng $b = 100$ mm và dày $t = 0{,}1$ mm. Nó được gấp thành sóng cao $h = 10$ mm. Khi uốn dọc theo các nếp gấp, nó cứng vững hơn bao nhiêu lần?*

*Những gì đã biết.* Dải phẳng có $I = bt^3/12$. Trong sóng, vẫn chỗ giấy ấy nằm ở mọi độ cao từ $-h/2$ đến $+h/2$, chia đều nhau.

*Cách làm.* Mỗi mẩu diện tích được tính với bình phương khoảng cách của nó đến giữa. Trung bình của bình phương ấy, với các độ cao từ $-h/2$ đến $+h/2$, là $h^2/12$. Nhân với diện tích của giấy.

*Thực hiện.*

$$I_\text{phẳng} = \frac{100 \times \qty{0.1}{}^3}{12} = \qty{0.0083}{mm^4}, \qquad I_\text{sóng} = (100 \times \qty{0.1}{})\,\frac{10^2}{12} = \qty{83}{mm^4}$$

Số lần là $(h/t)^2 = (10/0{,}1)^2 = 10\,000$.

*Nhìn lại.* Khối lượng vẫn thế, đến sợi giấy cuối cùng. Chúng tôi lấy bề dày của giấy là 0,1 mm, và coi mỗi con sóng là một đường thẳng đi lên rồi một đường thẳng đi xuống. Vậy mười nghìn là số của một mô hình. Cỡ của nó thì đúng: không phải hai lần, cũng không phải mười lần.
:::

::: figure fig:idx-fold {fig=m3-05-fold-of-paper width=1}
Số lần cứng vững hơn, vẽ theo độ cao của sóng. Đường thẳng có độ dốc 2.
:::

Lớp sóng trong thùng các tông, tấm tôn lợp mái và chiếc lá cọ đều dùng cách này. Và bạn có thể cảm thấy con số ấy bằng chính tay mình, ở @lab:idx-folded-bridge.

## Lỗ có chủ ý {#sec:idx-foam}

Cái ống có một lỗ to. Khối xốp có hàng triệu lỗ nhỏ. Điều đó làm gì với một chất rắn trên bản đồ?

Hãy nhìn một ô của khối xốp như một cái khung nhỏ gồm những thanh dầm mảnh. Khi bạn ép khối xốp, các dầm không ngắn lại. Chúng *uốn cong*, vì như thế dễ hơn nhiều. Và ta đã biết bề dày làm gì với một vật bị uốn.

::: derivation der:idx-foam (Môđun của khối xốp giảm thế nào) {lean="none: một lập luận về tỉ lệ, cố ý bỏ các hệ số"}
Các dầm có chiều dài $l$ và bề dày $t$, và $t$ nhỏ so với $l$.

*Khối lượng riêng.* Một ô có thể tích $l^3$, và các dầm của nó có thể tích khoảng $t^2 l$. Vậy khối xốp có phần $(t/l)^2$ khối lượng riêng của chất đặc.

*Môđun.* Một dầm có $I \propto t^4$, nên độ cứng vững của nó là $S \propto E_\text{đặc}\,t^4/l^3$. Lực lên một ô bằng ứng suất nhân với $l^2$, và biến dạng bằng độ võng chia cho $l$. Vậy môđun của khối xốp là $S/l \propto E_\text{đặc}\,(t/l)^4$.

*Ghép lại.*

$$
\frac{E_\text{xốp}}{E_\text{đặc}} \approx \left(\frac{\rho_\text{xốp}}{\rho_\text{đặc}}\right)^2
$$ {#eq:idx-foam}
:::

Càng thêm lỗ, khối xốp càng đi xuống và sang trái trên bản đồ, theo một đường có độ dốc 2 (@fig:idx-foam-map).

::: figure fig:idx-foam-map {fig=m3-05-foam-goes-down-and-left width=1}
Hai khối xốp polystyrene, F1 và F2, và một khối xốp nhôm, F3 [@wikipediaspecificmodulus2026]. Các đường thẳng là mô hình.
:::

Mô hình tốt đến đâu? Với khối xốp polystyrene đặc hơn, mô hình nói 0,0068 GPa, còn đo được 0,0052. Với khối nhẹ hơn, nó nói 0,0008, còn đo được 0,0014. Với một lập luận thô mà khối lượng riêng trải ra sáu mươi lần, đó là kết quả tốt. Nhưng đừng tin nó quá xa. Với khối xốp nhôm, mô hình nói 0,43 GPa, còn giá trị đo là 0,10. Mô hình cao gấp bốn lần. Cũng trong bảng ấy còn hai loại xốp polystyrene nữa, làm theo cách khác, gọi là xốp đùn. Ở 0,029 và 0,048 g/cm³, chúng có 0,0138 và 0,0255 GPa, và ở đây mô hình lại quá thấp, thấp hơn 5,6 và 3,8 lần. Vậy khối lượng riêng chưa nói hết mọi điều về một khối xốp. Chúng tôi không biết lí do của ba trường hợp này.

Bây giờ hãy nghĩ về độ dốc. Nó là 2, và đó là độ dốc của cây sào. Vậy trong mô hình này, khối xốp *không* cho cây sào tốt hơn chất đặc làm ra nó: nó trượt dọc theo đường của cây thước. (Khối xốp nào cứng vững hơn mô hình thì làm tốt hơn thế.) Nhưng với một tấm thì đường thẳng có độ dốc 3, và ở đó khối xốp thắng. Với khối xốp polystyrene nhẹ, $M_3$ là 6,9, còn với chất đặc là 1,4. Một tấm rộng, dày và nhẹ là việc mà khối xốp làm giỏi. Gỗ là một khối xốp tự lớn lên, các ô xếp thành hàng dài, và dọc theo các hàng ấy nó giữ được độ cứng vững nhiều hơn hẳn.

::: check chk:idx-mass
::: figure fig:idx-check-mass {fig=m3-05-check-same-mass width=1}
Ba mặt cắt có cùng diện tích, đều làm từ một vật liệu. Tải ép từ trên xuống.
:::

1. Hãy xếp ba mặt cắt ở @fig:idx-check-mass từ cứng vững nhất đến kém cứng vững nhất.
2. Bạn làm gì với C để nó thành cứng vững nhất, mà không cắt đi hay thêm vào thứ gì? Và khi ấy điều gì có thể hỏng?
3. Có người nói: "Ống yếu hơn thanh đặc, vì nó thiếu một phần." Thêm mấy từ nào nữa thì câu này đúng?
:::
