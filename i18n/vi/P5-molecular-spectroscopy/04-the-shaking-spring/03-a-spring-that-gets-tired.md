---
title: Một lò xo biết mệt
source: content/P5-molecular-spectroscopy/04-the-shaking-spring/03-a-spring-that-gets-tired.md
source_hash: bfbf4f46
translator: agent:vi-2026-12
reviewed_by: ""
---

Một sợi dây cao su bị kéo quá xa thì đứt. Một parabol không bao giờ đứt. Nó cứ đi lên mãi, và năng lượng của lực kéo lên theo. Vì vậy parabol là một bức tranh tốt ở gần đáy thung lũng và là một bức tranh tồi ở xa hơn. Trong mục này, hai vạch của một phổ cho thấy nó tồi đến đâu.

## Các bậc ngắn dần {#sec:shk-shorter-steps}

Ở đầu chương bạn đã dự đoán. Đây là câu trả lời. Các vạch của hydrogen chloride ứng với một, hai, ba và bốn bậc từ trạng thái thấp nhất đứng ở 2885,98; 5667,98; 8346,78 và 10 922,83 cm⁻¹ [@exomolhcl]. Vạch thứ hai *thấp* hơn hai lần vạch thứ nhất, thấp hơn 104 cm⁻¹.

Hãy lấy các hiệu, và bạn có từng bậc của cái thang: 2886, 2782, 2679 và 2576 cm⁻¹. Bậc nào cũng ngắn hơn bậc trước, và lần nào cũng ngắn hơn gần như cùng một lượng, 103 đến 104 (@fig:shk-steps-shrink).

::: figure fig:shk-steps-shrink {fig=p5-04-steps-that-shrink width=1}
Năm thanh ngang thấp nhất của hydrogen chloride, và bên cạnh là cái thang của một lò xo hoàn hảo có cùng bậc đầu tiên. Các bậc là hiệu của bốn vạch.
:::

Q1 đã nêu lí do (@sec:vib-steps-shrink). Một liên kết bị kéo ra xa thì kéo lại yếu hơn một lò xo hoàn hảo. Vì vậy càng lên cao thung lũng càng mở rộng, và căn phòng rộng hơn thì có các bậc nhỏ hơn.

::: law law:shk-two-constants (Hai hằng số cho mọi vạch từ trạng thái thấp nhất) {evidence=lab:shk-four-lines-one-valley lean="none: một đường khớp với các vạch đo được, không phải định luật của tự nhiên"}
Gần đáy thung lũng, các thanh ngang của một liên kết thật giữa hai nguyên tử đứng gần $\tilde G(v) = \tilde\omega_\mathrm e(v + \tfrac12) - \tilde\omega_\mathrm ex_\mathrm e(v + \tfrac12)^2$ (@eq:vib-anharmonic). Vậy vạch ứng với $n$ bậc từ trạng thái thấp nhất đứng ở
$$ \tilde\nu_n = \tilde G(n) - \tilde G(0) = n\,\tilde\omega_\mathrm e - n(n+1)\,\tilde\omega_\mathrm ex_\mathrm e. $$ {#eq:shk-line-n}
:::

Hãy chia cho $n$, và một điều gọn gàng xảy ra:
$$ \frac{\tilde\nu_n}{n} = \tilde\omega_\mathrm e - (n+1)\,\tilde\omega_\mathrm ex_\mathrm e. $$ {#eq:shk-per-step}
Đây là một đường thẳng theo $n + 1$. Mọi vạch của một liên kết nằm trên đường ấy, và bạn có thể đặt thước qua chúng. @lab:shk-four-lines-one-valley làm việc này.

::: derivation der:shk-two-lines-give-the-valley (Hai vạch cho cả hai hằng số) {lean="none: hai dòng đại số ở trường"}
Viết @eq:shk-line-n cho $n = 1$ và cho $n = 2$:
$$ \tilde\nu_1 = \tilde\omega_\mathrm e - 2\,\tilde\omega_\mathrm ex_\mathrm e, \qquad \tilde\nu_2 = 2\,\tilde\omega_\mathrm e - 6\,\tilde\omega_\mathrm ex_\mathrm e. $$
Lấy hai lần dòng thứ nhất trừ đi dòng thứ hai. Hằng số thứ nhất mất đi, và còn lại $2\,\tilde\omega_\mathrm ex_\mathrm e$. Vậy
$$ \tilde\omega_\mathrm ex_\mathrm e = \tilde\nu_1 - \tfrac12\tilde\nu_2, \qquad \tilde\omega_\mathrm e = \tilde\nu_1 + 2\,\tilde\omega_\mathrm ex_\mathrm e = 3\tilde\nu_1 - \tilde\nu_2. $$ {#eq:shk-two-lines}
:::

::: example ex:shk-two-lines (Từ hai vạch đến bốn vạch)
*Các hằng số.* Với $\ce{HCl}$, @eq:shk-two-lines cho $\tilde\omega_\mathrm ex_\mathrm e = 2885{,}98 - 2833{,}99 = 51{,}99$ và $\tilde\omega_\mathrm e = 2989{,}96$ cm⁻¹.

*Một dự báo.* Vạch ứng với ba bậc phải đứng ở $3 \cdot 2989{,}96 - 12 \cdot 51{,}99 = 8346{,}0$. Vạch ứng với bốn bậc phải đứng ở $4 \cdot 2989{,}96 - 20 \cdot 51{,}99 = 10\,920{,}0$ cm⁻¹.

*Kết quả tìm thấy.* Chúng đứng ở 8346,8 và 10 922,8. Dự báo lệch một phần vạn cho ba bậc và ba phần vạn cho bốn bậc.

*Nhìn lại.* Một công thức có hai hằng số khớp với bốn vạch. Nó hoàn toàn có thể hỏng, vậy mà không hỏng. Lên cao hơn thì nó hỏng, như bạn sẽ thấy.
:::

::: figure fig:shk-forecast {fig=p5-04-forecast-and-finding width=1}
Lấy hai vạch, rồi báo trước hai vạch tiếp theo. Cho hydrogen chloride và carbon monoxide, tính bằng cm⁻¹. Chỗ của các vạch lấy từ các danh sách của ExoMol.
:::

Khi dùng hằng số $\tilde\omega_\mathrm e$ thay cho vạch thứ nhất, lò xo cứng hơn: ở đáy thung lũng, $\ce{HCl}$ có 516 N/m. Làm như thế với $\ce{DCl}$, và bạn lại được 516. Câu đố của @sec:shk-one-line-is-silent đã giải xong. Chỉ có một lò xo, và vạch của nguyên tử nhẹ đã cảm thấy phần mệt mỏi của nó.

## Một thung lũng có công thức {#sec:shk-morse}

Hai hằng số không thể mô tả từng chi tiết của một thung lũng. Nhưng chúng đủ cho một đường cong có hình dạng đúng. Năm 1929, Philip Morse viết ra một đường cong mà các thanh ngang theo đúng hoàn toàn công thức có hai hằng số [@wikipediamorse2026].

::: definition def:shk-morse (Đường cong Morse) {lean="none: một định nghĩa"}
**Đường cong Morse** là thung lũng
$$ V(R) = D_\mathrm e\left(1 - \mathrm e^{-a(R - R_\mathrm e)}\right)^2. $$ {#eq:shk-morse}
$R_\mathrm e$ là độ dài ở điểm thấp nhất, $D_\mathrm e$ là độ sâu, và $a$ nói thung lũng hẹp đến đâu.
:::

Hãy thử xem. Ở $R = R_\mathrm e$, dấu ngoặc bằng 0, và năng lượng cũng vậy. Khi $R$ lớn, hàm mũ không còn, và năng lượng là $D_\mathrm e$, một đồng bằng phẳng. Khi $R$ nhỏ, hàm mũ tăng không giới hạn, một bức tường dốc. Gần điểm thấp nhất, dấu ngoặc gần bằng $a(R - R_\mathrm e)$, nên thung lũng là một parabol với $k_\mathrm f = 2D_\mathrm ea^2$ (@fig:shk-parabola).

::: figure fig:shk-parabola {fig=p5-04-parabola-and-valley width=1}
Đường cong Morse của hydrogen chloride, và parabol có cùng độ cong ở đáy. Các thanh ngang bên trái là của parabol, các thanh ngang bên phải là của đường cong. Tính ra từ hai vạch.
:::

Độ sâu suy ra từ hai hằng số. Các mức của đường cong cho (chúng tôi lấy điều này từ tác giả của nó, không suy ra ở đây)
$$ D_\mathrm e = \frac{\tilde\omega_\mathrm e^2}{4\,\tilde\omega_\mathrm ex_\mathrm e}, \qquad a = \sqrt{\frac{k_\mathrm f}{2D_\mathrm e}}. $$ {#eq:shk-depth}
Công thức thứ nhất cho độ sâu tính bằng cm⁻¹. Với công thức thứ hai, hãy đổi độ sâu ra jun.

Trong @fig:shk-two-lines-valley, bạn có thể tự tay thử. Đưa vạch thứ hai lại gần hai lần vạch thứ nhất, và thung lũng sâu xuống. Đưa nó ra xa, và thung lũng nông đi, phân tử vỡ sớm. Hai vết trong phổ, ở rất xa phía dưới năng lượng cắt đứt liên kết, vậy mà kể được đôi điều về việc cắt đứt ấy.

::: figure fig:shk-two-lines-valley {fig=p5-04-two-lines-draw-a-valley width=1 interactive=two-lines-draw-a-valley}
Hai vạch và thung lũng suy ra từ chúng, cho các khối lượng của hydrogen chloride. Đường liền ứng với các vạch đo được. Trên trang web, bạn dời hai vạch.
:::

Một thung lũng méo còn làm một việc nữa. Phía ngoài thoải hơn phía trong, nên phân tử ở phía ngoài lâu hơn. Độ dài *trung bình* lớn lên theo từng thanh ngang. Với đường cong Morse, mỗi bậc nó dài thêm khoảng $3a(\Delta R)^2$. Đó là 3,0 pm với $\ce{HCl}$ và 0,8 pm với $\ce{CO}$, và đây là các độ dài trong bảng của @sec:shk-which-way. Bây giờ bạn cũng biết vì sao đồ vật dài ra khi ấm lên.

## Nó sâu bao nhiêu? {#sec:shk-how-deep}

::: example ex:shk-depth-that-is-too-deep (Giá của một liên kết từ hai vạch)
*Độ sâu.* Với $\ce{HCl}$, @eq:shk-depth cho
$$ D_\mathrm e = \frac{\qty{2989.96}{}^2}{4 \cdot \qty{51.99}{}} = \qty{42990}{}\;\mathrm{cm^{-1}}, $$
tức 514 kJ/mol. (Một cm⁻¹ là 0,0119627 kJ/mol.)

*Từ thanh ngang thấp nhất.* Phân tử xuất phát ở nửa bậc phía trên đáy, ở $\tfrac12 \cdot 2990 - \tfrac14 \cdot 52 = 1482$ cm⁻¹, tức 17,7 kJ/mol. Vậy dự báo cho năng lượng cắt đứt nó là $514{,}3 - 17{,}7 = 497$ kJ/mol.

*Từ nhiệt.* Các bảng cho biết ở 0 K phải trả bao nhiêu để làm ra một mol nguyên tử H và một mol nguyên tử Cl từ các đơn chất, 216,0 và 119,6 kJ/mol, và một mol $\ce{HCl}$ trả lại bao nhiêu, 92,1 kJ/mol [@janaf1998]. Vậy liên kết có giá $216{,}0 + 119{,}6 + 92{,}1 = 427{,}8$ kJ/mol.

*Nhìn lại.* Hai vạch hứa 497, còn liên kết có giá 428. Dự báo cao hơn 16 phần trăm.
:::

Sai ở đâu? Không phải ở các vạch: chúng đúng đến một phần triệu. Chúng ta đã đo một phần sáu thấp nhất của thung lũng và vẽ phần còn lại bằng một công thức. Ở gần cuối, lực kéo giữa hai nguyên tử tắt dần theo cách riêng của nó, nhanh hơn công thức nói (@fig:shk-why-too-deep). Các nguyên tử không biết gì về Morse.

::: figure fig:shk-how-deep {fig=p5-04-how-deep-is-it width=1}
Ba câu trả lời cho năng lượng cắt đứt hydrogen chloride từ trạng thái thấp nhất: từ bậc cuối trong bốn bậc đo được, từ hai vạch với đường cong Morse, và từ nhiệt.
:::

::: figure fig:shk-why-too-deep {fig=p5-04-why-too-deep width=1}
Hai thung lũng có cùng một đáy. Đường nét đứt là đường cong Morse, đường liền thoải ra sớm hơn. Bốn bậc đo được nằm trong phần tô xám, và ở đó không ai phân biệt được hai đường. Đường liền được vẽ sao cho kết thúc ở đúng độ cao, nó không phải là đường đo được.
:::

Người ta có thể nghĩ rằng con đường qua hai vạch lúc nào cũng cho quá nhiều. Nhiều sách nói thế. Carbon monoxide không nghe theo. Các vạch của nó cho 1050 kJ/mol, còn cắt đứt nó tốn 1072 [@koput2024]. Ở đây ước lượng lại quá *thấp*, thấp hơn 2 phần trăm. Vậy hãy coi một độ sâu như thế là ước lượng có sai số mười hoặc hai mươi phần trăm, về cả hai phía. Một cách tốt hơn dùng nhiều bậc, lên đến gần cuối. Chương 8 đi theo cách ấy.

::: check chk:shk-which-curve
@fig:shk-check-curve cho thấy hai cái thang, vẽ từ dưới lên, và hai thung lũng.

1. Cái thang nào là của thung lũng nào?
2. Phân tử nào trong hai phân tử có vạch hai bậc gần với hai lần vạch thứ nhất hơn?
3. Một người bạn nói: "Bậc đầu tiên của A lớn hơn, nên A khó cắt đứt hơn." Bạn trả lời thế nào?
:::

::: figure fig:shk-check-curve {fig=p5-04-check-which-curve width=1}
Cho câu hỏi trên. Hai phân tử tự nghĩ ra có cùng một khối lượng rút gọn.
:::
