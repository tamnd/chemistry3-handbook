---
title: Khi ion lớn lại quá nhỏ
source: content/M2-solid-state-chemistry/13-perovskite-and-spinel/02-when-the-big-ion-is-too-small.md
source_hash: d55d6d12
translator: agent:vi-2026-12
reviewed_by: ""
---

Strontium thì vừa. Nhưng các nhà hoá học đã đặt calcium, barium, chì và nhiều ion khác vào cùng căn phòng ấy. Không thể nào ion nào cũng đúng cỡ. Nhìn vào một bảng bán kính, bạn có nói được ion nào vừa không? Và nếu một ion không vừa thì chuyện gì xảy ra?

## Hai khoảng cách phải khớp nhau {#sec:pvk-two-distances}

Khối lập phương có một cạnh và không có con số nào khác. Mọi khoảng cách trong nó đều theo cạnh này mà ra. Rắc rối nằm cả ở đó. Hai cặp hàng xóm đều muốn quyết định, B với X và A với X, mà chỉ có một cạnh để chọn.

Hãy nhìn @fig:pvk-two-diagonals. Dọc theo cạnh của ô mạng, các ion đứng theo thứ tự B, X, B. Dọc theo đường chéo của một mặt, cao hơn nửa ô mạng, chúng đứng theo thứ tự A, X, A.

::: figure fig:pvk-two-diagonals {fig=m2-13-two-diagonals width=1}
Hai tầng của khối lập phương. Bên trái: tầng của các ion B, nơi B và X chạm nhau dọc theo cạnh. Bên phải: tầng của các ion A, cao hơn nửa cạnh, nơi A và X chạm nhau dọc theo đường chéo.
:::

::: derivation der:pvk-factor (Căn bậc hai của 2 từ đâu ra) {lean="none: hai độ dài trong một hình vuông, so với nhau bằng một phép chia"}
**Dọc theo cạnh.** Nếu B và X chạm nhau, cạnh chứa hai khoảng cách như thế:
$$ a = 2\,(r_\mathrm{B}+r_\mathrm{X}) . $$

**Dọc theo đường chéo.** Nếu A và X chạm nhau, đường chéo của mặt, $\sqrt2\,a$, chứa hai khoảng cách kia:
$$ \sqrt2\,a = 2\,(r_\mathrm{A}+r_\mathrm{X}) . $$

**Cả hai cùng lúc.** Thay phương trình thứ nhất vào phương trình thứ hai. Cả hai chỉ cùng đúng nếu
$$ r_\mathrm{A}+r_\mathrm{X} = \sqrt2\,(r_\mathrm{B}+r_\mathrm{X}) . $$

**Nếu không phải thế.** Hãy chia vế trái cho vế phải. Con số bạn nhận được nói các ion còn cách chỗ vừa khít bao xa.
:::

::: definition def:pvk-tolerance (Thừa số dung sai) {lean="none: một định nghĩa; phép chia đã được suy ra ở trên"}
**Thừa số dung sai** của Goldschmidt là
$$ t_\mathrm{G} = \frac{r_\mathrm{A}+r_\mathrm{X}}{\sqrt2\,(r_\mathrm{B}+r_\mathrm{X})} . $$ {#eq:pvk-tolerance}
Nó bằng 1 nếu cả hai cặp ion cùng chạm nhau trong một khối lập phương. Nó nhỏ hơn 1 nếu ion A quá nhỏ so với căn phòng, và lớn hơn 1 nếu ion A quá lớn.
:::

Victor Goldschmidt đưa ra con số này năm 1926 [@goldschmidt1926]. Ông không cần tinh thể nào để tính nó, chỉ cần một bảng bán kính. Các bài báo viết nó là $t$. Trong sách này $t$ vẫn là thời gian, nên thừa số mang chữ cái của ông.

::: example ex:pvk-three-factors (Ba chất titanate)
*Câu hỏi.* Calcium, strontium và barium vừa với bộ khung titanium và oxygen đến mức nào?

*Các bán kính.* Khi có mười hai hàng xóm, Ca²⁺ có 134, Sr²⁺ có 144 và Ba²⁺ có 161 pm. Ti⁴⁺ với sáu hàng xóm có 60,5, và oxide có 140 pm.

*Mẫu số* giống nhau cho cả ba: $\sqrt2\,(60{,}5+140) = 283{,}5$ pm.

*Các thừa số.*
$$ \frac{134+140}{\qty{283.5}{}} = \qty{0.966}{}\text{; }\qquad \frac{144+140}{\qty{283.5}{}} = \qty{1.002}{}\text{; }\qquad \frac{161+140}{\qty{283.5}{}} = \qty{1.062}{} . $$

*Kết quả nói gì.* Strontium vừa gần như hoàn hảo. Calcium nhỏ hơn 3 phần trăm và barium lớn hơn 6 phần trăm. Nghe thì không nhiều. Trong hai mục tới, bạn sẽ thấy 3 phần trăm và 6 phần trăm ấy làm được gì.
:::

## Một ion nhỏ làm được gì? {#sec:pvk-lean}

Calcium muốn các ion oxide của nó ở $134+140 = 274$ pm. Một khối lập phương thẳng dựng từ titanium và oxygen lại cho 283,5 pm. Ở trang đầu, bạn đã chọn giữa ba lối ra.

*Ion lắc lư.* Khi đó nó ở quá xa cả mười hai hàng xóm. Với hai ion trái dấu, xa nhau là tốn năng lượng. Không tinh thể nào chịu trả nếu còn lối khác.

*Mọi liên kết ngắn lại.* Khi đó các hình bát diện cũng phải co lại. Nhưng titanium và oxygen đã chạm nhau rồi. Ép hai ion vào nhau thì tốn năng lượng ngay, và tăng rất dốc (@sec:hld-three-terms).

*Các hình bát diện nghiêng đi.* Hãy cầm một hình bát diện và xoay nó một chút. Nó giữ các hàng xóm ở những đỉnh chung, nên chúng cũng phải xoay, mỗi hình ngược chiều với hình bên cạnh. Trong hình bát diện không có gì bị bẻ cong, và không liên kết nào dài ra. Chỉ những *chỗ nối* giữa hai hình bát diện là không còn thẳng. Và căn phòng giữa chúng hẹp lại.

::: figure fig:pvk-lean-until-it-fits {fig=m2-13-lean-until-it-fits width=1 interactive=lean-until-it-fits}
Một tầng của bộ khung nhìn từ trên xuống, vẽ cho ba cỡ của ion lớn. Các hình bát diện giữ nguyên cỡ. Ion càng nhỏ thì chúng càng nghiêng: bốn bức tường lại gần, còn bốn bức khác đi ra xa.
:::

::: definition def:pvk-tilt (Sự nghiêng) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Sự nghiêng bát diện** là phép xoay các hình bát diện trong một bộ khung, mỗi hình ngược chiều với hàng xóm, mà các đỉnh vẫn là đỉnh chung. Góc B-X-B ở một đỉnh chung là 180° trong bộ khung thẳng, và nhỏ hơn trong bộ khung nghiêng.
:::

Với các hình bát diện, nghiêng đi gần như không tốn gì, còn ion lớn thì được lợi. Vì thế cách này thắng. Chúng phải nghiêng bao nhiêu? Bạn tính được cho kiểu nghiêng đơn giản nhất, khi mọi hình bát diện xoay quanh một trục.

::: derivation der:pvk-lean (Các hình bát diện nghiêng bao nhiêu) {lean="none: một khoảng cách trong mặt phẳng, và công thức sin của góc nhân đôi"}
**Bày ra.** Nhìn từ trên xuống như trong @fig:pvk-lean-until-it-fits. Gọi $d$ là khoảng cách từ B đến X. Mỗi hình bát diện xoay một góc $\theta$, các hàng xóm của nó xoay $-\theta$. Tâm của hai hàng xóm giờ cách nhau $2d\cos\theta$.

**Các bức tường gần nhất.** Ion A ngồi cao hơn nửa tầng, ở độ cao $d$. Nhìn từ trên xuống, các ion oxide gần nhất của tầng cách nó $d\,(\cos\theta-\sin\theta)$, và các ion kế tiếp cách $d\,(\cos\theta+\sin\theta)$.

**Khoảng cách.** Theo định lí Pythagoras, các ion X gần nhất ở
$$ L = d\,\sqrt{1+(\cos\theta-\sin\theta)^2} = d\,\sqrt{2-\sin2\theta} . $$

**Đọc ra góc.** Giải phương trình ấy:
$$ \sin 2\theta = 2-\left(\frac Ld\right)^2 . $$ {#eq:pvk-lean}

**Đưa thừa số vào.** Nếu các ion chạm nhau thì $L = r_\mathrm{A}+r_\mathrm{X}$ và $d = r_\mathrm{B}+r_\mathrm{X}$, nên $L/d = \sqrt2\,t_\mathrm{G}$, và $\sin2\theta = 2\,(1-t_\mathrm{G}^2)$. Với $t_\mathrm{G} = 1$ thì không nghiêng.
:::

Thay $t_\mathrm{G} = 0{,}966$: $\sin2\theta = 0{,}134$, và $\theta = 3{,}8°$. Vậy ta dự đoán một độ nghiêng nhỏ, khoảng 4 độ. Có đúng thế không?

## Đo được: calcium có tám người bạn {#sec:pvk-measured}

Hai nhà nghiên cứu đã đo vị trí của mọi ion trong calcium titanate [@cod1567488]. Ô mạng là cái hộp có các cạnh 537,89; 543,61 và 763,88 pm, và chứa bốn đơn vị công thức. Vậy nó không phải là một khối lập phương đơn giản.

::: example ex:pvk-tilt (Độ nghiêng trong một danh sách khoảng cách)
*Câu hỏi.* Các khoảng cách nói gì về dáng của bộ khung?

*Từ titanium:* mỗi khoảng cách 195,1; 195,3 và 196,1 pm có hai ion oxide. Hình bát diện đều, sai không quá nửa phần trăm. Nó không bị bẻ cong.

*Chỗ nối.* Góc Ti-O-Ti là 155,6° với một loại oxygen và 156,0° với loại kia. Trong bộ khung thẳng, nó sẽ là 180°. Với kiểu nghiêng đơn giản, góc ở chỗ nối là $180°-2\theta$, nên độ nghiêng là khoảng 12° chứ không phải 4°.

*Từ calcium,* tính bằng pm:

| Gần | Xa |
| ------------------------------ | --------------- |
| 235,3; 237,2 (hai); 247,0; 261,1 (hai); 266,8 (hai) | 303,7; 305,7; 323,9 (hai) |

*So sánh.* Trong một khối lập phương thẳng có cùng những hình bát diện ấy, cả mười hai sẽ ở $\sqrt2\cdot195{,}5 = 276{,}5$ pm.

*Kết quả nói gì.* Tám ion oxide đã lại gần, và bốn ion đã đi ra xa. Calcium không còn mười hai hàng xóm nữa. Nó có tám.
:::

::: figure fig:pvk-distances-of-calcium {fig=m2-13-distances-of-calcium width=1}
Mười hai ion oxide quanh calcium. Trên: khối lập phương thẳng có cùng những hình bát diện ấy. Dưới: tinh thể đo được [@cod1567488]. Con số dưới mỗi vạch cho biết bao nhiêu ion có khoảng cách ấy.
:::

Vì sao ta đoán trước 4 độ mà lại thấy 12? Vì ta đã lấy bán kính cho mười hai hàng xóm, còn calcium thì không giữ được mười hai. Khi có tám, nó chỉ còn 112 pm, và nó muốn các ion oxide ở 252 pm. Đặt $L = 252$ và $d = 195{,}5$ vào @eq:pvk-lean: $\sin2\theta = 0{,}338$, nên $\theta = 9{,}9°$. Thế là gần hơn nhiều. Phần còn lại là chuyện của tinh thể thật, vốn nghiêng quanh nhiều hơn một trục.

Ở đây có một điều đáng nhớ. Một thay đổi nhỏ tự kéo mình đi tiếp. Ion lại gần vài hàng xóm, mất những hàng xóm kia, và khi ít hàng xóm hơn, nó lại bằng lòng với một khoảng cách còn ngắn hơn nữa.

Còn lối ra thứ hai ở trang đầu? Các liên kết từ titanium đến oxygen không ngắn lại. Nhưng tinh thể thì có nhỏ lại. Mỗi đơn vị chiếm 55,84 triệu pm³, còn khối lập phương thẳng sẽ cần 59,78 triệu. Vậy nghiêng đi thì tiết kiệm được 7 phần trăm chỗ. (Nếu bạn chọn nghiêng, bạn đã đúng. Nếu bạn nói tinh thể nhỏ lại, bạn đã thấy kết quả nhưng chưa thấy con đường.)

## Thừa số có đoán trước được perovskite không? {#sec:pvk-how-good}

Goldschmidt dùng con số của mình cho một câu hỏi táo bạo. Cho tôi ba ion, và tôi nói cho bạn biết chúng có tạo thành perovskite không. Suốt chín mươi năm, người ta dùng quy tắc này với vài ví dụ. Năm 2019, bảy nhà nghiên cứu đem nó ra thử [@bartel2019]. Họ gom 576 chất rắn ABX₃ mà cấu trúc đã có người đo. Trong đó 313 chất là perovskite và 263 chất thì không. Mỗi chất có ba bán kính trong một bảng, và ai cũng mở được bảng này. Vì thế chúng tôi đếm lại được.

::: figure fig:pvk-factor-of-many {fig=m2-13-factor-of-many width=1}
Cả 576 chất rắn trên thang của thừa số dung sai, xếp thành năm hàng cho năm loại ion âm. Phía trên vạch của mỗi hàng: các perovskite. Phía dưới: các chất có cấu trúc khác. Hai đường chấm là hai giới hạn tốt nhất của bài báo, 0,825 và 1,059.
:::

::: example ex:pvk-how-good (Nó đúng được bao nhiêu lần?)
*Câu hỏi.* Một quy tắc nói: là perovskite, nếu thừa số nằm giữa 0,825 và 1,059. Quy tắc này tốt đến mức nào?

*Đếm.* Chúng tôi tính thừa số của cả 576 chất và phân loại chúng.

| | Perovskite | Cấu trúc khác |
| ------------------- | -----: | -----: |
| thừa số trong giới hạn | 295 | 133 |
| thừa số ngoài giới hạn | 18 | 130 |

*Số lần trúng.* $295+130 = 425$ trong 576, tức là 74 phần trăm.

*Thế có nhiều không?* Hãy so với một quy tắc không cần bán kính nào cả: "lúc nào cũng là perovskite". Nó sẽ đúng 313 trong 576 lần, tức là 54 phần trăm. Vậy thừa số có biết chút gì đó, nhưng nó biết chưa đủ.

*Một lần trật nổi tiếng.* Barium titanate có thừa số 1,06 và nằm ngay ngoài giới hạn. Quy tắc nói không. Vậy mà nó là một trong những perovskite được biết đến nhiều nhất.
:::

Bây giờ hãy nhìn từng hàng một (@fig:pvk-right-and-wrong). Với các oxide, quy tắc đúng 83 phần trăm. Với các iodide (iođua), nó đúng 33 phần trăm, và tung đồng xu còn tốt hơn. Số trung bình của tất cả che mất điều này.

::: figure fig:pvk-right-and-wrong {fig=m2-13-right-and-wrong width=1}
Hai quy tắc đúng được bao nhiêu lần: thừa số của năm 1926 với hai giới hạn tốt nhất của nó, và một con số mới hơn, của năm 2019, mang chữ τ [@bartel2019]. Chúng tôi đếm từ bảng 576 chất rắn.
:::

Sai ở chỗ nào? Hãy lấy 48 oxide có thừa số tốt mà không phải perovskite. Ở 37 chất trong số đó, ion B nhỏ hơn 58 pm. Đó là ion nhỏ nhất còn chạm được sáu ion oxide cùng lúc (@der:hol-sizes). Carbon (cacbon) trong $\ce{MgCO3}$, boron (bo) trong $\ce{YBO3}$ và silicon (silic) trong $\ce{ZnSiO3}$ sẽ lắc lư trong một hình bát diện. Chúng lấy ba hoặc bốn hàng xóm, và khi đó chẳng có bộ khung bát diện nào để mà nghiêng. Thừa số không thấy được điều này, vì nó chỉ hỏi A và B có vừa *với nhau* không.

Vậy thừa số tốt là một điều kiện chứ không phải một chứng minh. Hãy lấy 72 chất có thừa số từ 0,97 đến 1,03, tất cả đều vừa gần như hoàn hảo. Trong đó 25 chất không phải perovskite. $\ce{CsCrCl3}$ có thừa số đúng 1,00, và nó không phải.

Còn dưới giới hạn thì sao? Nếu A nhỏ như B, nó không cần căn phòng rộng. Khi đó cả hai ion ngồi trong những hình bát diện. Lithium niobate (liti niobat), $\ce{LiNbO3}$, có thừa số 0,80 và một cấu trúc khác. Trên giới hạn, ion lớn đẩy bộ khung giãn ra, và các hình bát diện thường có chung mặt thay vì chung đỉnh [@wikipediatolerancefactor2026].

::: figure fig:pvk-check-which-leans {fig=m2-13-check-which-leans width=1}
Dành cho phần tự kiểm tra: ba chất rắn với các bán kính của chúng. Ion oxide có 140 pm.
:::

::: check chk:when-the-big-ion-is-too-small
1. Tính thừa số của ba chất rắn trong @fig:pvk-check-which-leans. Bộ khung nào nghiêng nhiều nhất, và bộ khung nào gần như thẳng?
2. Trong một perovskite, góc B-X-B là 164°. Độ nghiêng lớn bao nhiêu, nếu mọi hình bát diện xoay quanh một trục?
3. Một người bạn nói: "Thừa số của nó là 0,99, vậy nó phải là perovskite." Bạn trả lời gì, và bạn hỏi gì về ion B?
:::
