---
title: Khi không ai còn muốn đi qua
source: content/P7-electrochemistry/02-where-the-voltage-sits/03-electrochemical-potential.md
source_hash: e522ef87
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy thả một lá kẽm sạch vào nước có sẵn vài ion kẽm. Trong một phần rất nhỏ của giây, ion rời kim loại nhiều hơn ion quay về. Rồi hai chiều bằng nhau, và cứ bằng nhau mãi, bạn muốn chờ bao lâu cũng được. Có cái gì đó đã bắt các ion quay lại. Không phải vì hết kẽm, cũng không phải vì hết chỗ trong nước.

::: figure fig:sit-zinc-comes-to-rest {fig=p7-02-zinc-comes-to-rest width=1}
Những khoảnh khắc đầu tiên của một lá kẽm trong nước. Bên trái: ion rời đi nhiều hơn ion quay về. Ở giữa: mỗi ion đã đi làm cho kim loại âm hơn, và việc rời đi khó hơn. Bên phải: bao nhiêu ion đi thì bấy nhiêu ion về. Hình vẽ có quá ít hạt so với thật, và số mũi tên là tự nghĩ ra.
:::

## Hai phần trong một tổng {#sec:sit-two-parts}

Một ion đi qua chỗ giáp ranh thì đổi hàng xóm, và việc ấy có lúc tốn, có lúc lợi. Nó còn đổi cả điện thế, và vì nó có điện tích nên việc này cũng có lúc tốn, có lúc lợi. Tập P3 đã cộng hai phần ấy cho một ion ở bức vách giữa hai chỗ nước (@der:pot-electrochemical). Phép cộng ấy dùng được cho chỗ giáp ranh của hai pha bất kì, và cho cả electron.

::: definition def:sit-electrochemical-potential (Thế điện hoá) {lean="none: một định nghĩa"}
**Thế điện hoá** của một hạt B có số điện tích $z_\mathrm{B}$, ở trong một pha có điện thế trong $\varphi$, là
$$ \tilde\mu_\mathrm{B} = \mu_\mathrm{B} + z_\mathrm{B}F\varphi. $$ {#eq:sit-sum}
Phần thứ nhất là phần hoá học, phần thứ hai là phần điện. Đơn vị là J/mol. Với electron thì $z = -1$, nên $\tilde\mu_\mathrm{e} = \mu_\mathrm{e} - F\varphi$.
:::

Hãy để ý dấu của electron. Điện thế cao hơn thì năng lượng của nó *thấp* hơn. Trên hình cầu thang, một ion dương lăn xuống, còn một electron lăn lên.

::: law law:sit-equal-at-rest (Bằng nhau khi nghỉ) {lean="none: suy ra từ năng lượng Gibbs thấp nhất, như trong P3"}
Nếu một hạt B có thể đi qua chỗ giáp ranh giữa hai pha thì khi nghỉ
$$ \tilde\mu_\mathrm{B}^{\,1} = \tilde\mu_\mathrm{B}^{\,2}. $$ {#eq:sit-equal}
Nếu hai giá trị không bằng nhau, B đi về phía giá trị thấp hơn.
:::

Chữ đầu tiên của định luật là chữ người ta hay bỏ quên. *Nếu* hạt ấy đi qua được. Định luật không nói gì về một hạt không đi qua được. Vì vậy trước khi dùng nó, hãy hỏi ai có vé qua chỗ giáp ranh này.

| Chỗ giáp ranh | Ai đi qua | Ai không đi qua |
| -------------------------------- | ---------------------- | ---------------------- |
| đồng và kẽm chạm nhau | electron | các ion của hai kim loại |
| kẽm và nước có ion kẽm | $\ce{Zn^2+}$ | electron |
| platinum và nước có $\ce{Fe^2+}$ và $\ce{Fe^3+}$ | electron, do các ion mang đi | ion platinum |
| silver chloride và nước muối | $\ce{Cl-}$ | electron |

Đây là lí do vì sao cái cột chạy được, còn một vòng hai kim loại thì không. Trong một vòng toàn kim loại, electron đi qua được mọi chỗ giáp ranh, nên $\tilde\mu$ của chúng ở đâu cũng bằng nhau, và không ai có lí do gì để chạy. Nước cắt đứt chuỗi ấy. Nó cho ion đi qua và giữ electron lại, nên electron ở hai bên nước có thể có hai giá trị khác nhau.

## Vì sao nó dừng {#sec:sit-why-it-stops}

Hãy đưa con số vào chuyện của kẽm. Giả sử nhờ phần hoá học, một mol ion kẽm trong nước này thấp hơn trong kim loại 40 kJ. Con số là tự nghĩ ra, vì số thật thì không ai biết, và bạn sẽ thấy vì sao. Lúc đầu kim loại chưa có điện tích, và các ion rời đi. Kim loại thành âm. Điện thế của nó tụt xuống thấp hơn nước, và bây giờ phần điện của một ion ở *trong nước* là phần cao hơn. Ion phải trèo mới ra được. Bậc cứ lớn dần cho đến khi chỗ phải trèo là 40 kJ/mol:
$$ 2F\,\Delta\varphi = \qty{40}{kJ/mol}, \qquad \Delta\varphi = \frac{\qty{40000}{}}{2 \times \qty{96485}{}} = \qty{0.21}{V}. $$

::: figure fig:sit-two-parts-one-sum {fig=p7-02-two-parts-one-sum width=1}
Một mol ion kẽm trong kim loại và trong nước, trước và sau. Phần hoá học không đổi. Phần điện lớn dần cho đến khi hai tổng ngang nhau. Số 40 kJ/mol là tự nghĩ ra.
:::

::: figure fig:sit-slide-the-charge {fig=p7-02-slide-the-charge width=0.9}
Tổng của hai bên theo bậc điện thế. Chúng chỉ gặp nhau ở một giá trị của bậc. Ở bên trái chỗ ấy các ion rời đi, ở bên phải chúng quay về. Tính cho 40 kJ/mol tự nghĩ ra.
:::

Một phần năm vôn cần điện tích của khoảng một nanôgam rưỡi. Vậy nó dừng sau vài nanôgam là vì thế này: *điện tích rất đắt.* Một mol ion tốn gần 100 kJ cho mỗi vôn và mỗi đơn vị của số điện tích, mà chỉ một chút xíu điện tích đã làm nên một vôn.

Hãy so với đường trong nước trà. Đường cứ tan cho đến khi nước trà no đường. Đường không có điện tích, nên phần thứ hai của nó bằng 0, và chỉ phần thứ nhất mới dừng được nó.

## Cái không tách ra được {#sec:sit-not-apart}

Hãy viết định luật cho ion kẽm rồi giải ra bậc:
$$ \varphi_\text{kim loại} - \varphi_\text{nước} = \frac{\mu_\text{nước} - \mu_\text{kim loại}}{2F}. $$ {#eq:sit-step}
Bên trái là một bậc mà bạn muốn biết. Bên phải là hiệu của hai phần hoá học, trong nước và trong kim loại, giữa hai pha chẳng có gì chung. Muốn đo nó, bạn phải mang một ion kẽm sang mà để điện tích của nó lại. Không có thứ gì như thế. Ion đi đâu cũng mang theo điện tích của mình, và phép đo nào cũng chỉ cho cái tổng.

Nhưng hãy xem chuyện gì xảy ra khi nước thay đổi còn kim loại thì không. Trong dung dịch loãng $\mu_\text{nước} = \mu^\circ + RT\ln(c/c^\circ)$, theo @eq:pot-solute. Các phần chưa biết trước và sau như nhau, nên chúng mất đi trong *độ thay đổi*:
$$ \text{độ thay đổi của bậc} = \frac{RT}{2F}\ln\frac{c_\text{mới}}{c_\text{cũ}}. $$ {#eq:sit-change}
Với kẽm ít đi mười lần, nó là $\frac{25{,}7}{2}\ln\frac{1}{10} = \qty{-29.6}{mV}$. Đây chính là 30 mV của @fig:sit-move-the-steps. Có thể bạn đã gặp nó dưới tên định luật Nernst (@law:ele-nernst), và Chương 5 làm cho nó chính xác.

::: figure fig:sit-parts-nobody-separates {fig=p7-02-parts-nobody-separates width=1}
Cái mà đồng hồ cho biết, cái mà người ta thoả thuận với nhau, và cái mà chỉ một mô hình mới cho được. Nhóm cuối không sai. Nó có chỗ của mình ở Chương 4 và 14, có ghi rõ tên.
:::

## Vôn kế so sánh cái gì {#sec:sit-voltmeter}

Vậy là vôn kế không nhìn thấy một bậc riêng lẻ. Thế nó thấy gì? Hãy nhìn hai sợi dây của nó.

::: derivation der:sit-what-a-voltmeter-reads (Vôn kế đọc cái gì) {lean="none: hai lần dùng định luật bằng nhau khi nghỉ"}
*Câu hỏi.* Một pin có dây đồng ở cả hai đầu, cùng một nhiệt độ. Vôn kế chỉ đại lượng nào, và đại lượng ấy liên quan gì đến phản ứng?

*Hai dây.* Vôn kế cho một dòng điện tí xíu đi qua và cho thấy electron bị đẩy mạnh đến đâu từ dây này sang dây kia. Lực đẩy ấy là hiệu của $\tilde\mu_\mathrm{e}$. Với một mol electron đi từ trái sang phải, nó là $\tilde\mu_\mathrm{e}^\text{phải} - \tilde\mu_\mathrm{e}^\text{trái}$. Chia cho điện tích $-F$ thì ra vôn:
$$ E = -\frac{\tilde\mu_\mathrm{e}^\text{phải} - \tilde\mu_\mathrm{e}^\text{trái}}{F}. $$ {#eq:sit-meter}
Hai dây là cùng một kim loại, nên $\mu_\mathrm{e}$ ở hai dây như nhau và mất đi. Còn lại $E = \varphi_\text{phải} - \varphi_\text{trái}$, khoảng cách giữa hai đầu cầu thang.

*Bên trong.* Hãy lấy kẽm ở bên trái và đồng ở bên phải. Ở mỗi chỗ giáp ranh, hãy dùng @law:sit-equal-at-rest cho hạt đi qua được. Electron đi được từ dây sang kẽm, nên $\tilde\mu_\mathrm{e}$ của chúng ở hai chỗ bằng nhau. Kẽm gồm ion và electron, vì thế
$$ \mu(\ce{Zn}) = \tilde\mu(\ce{Zn^2+}) + 2\tilde\mu_\mathrm{e}^\text{trái}, \qquad \mu(\ce{Cu}) = \tilde\mu(\ce{Cu^2+}) + 2\tilde\mu_\mathrm{e}^\text{phải}, $$
với các ion đúng như trong hai dung dịch. Lấy phương trình thứ hai trừ phương trình thứ nhất:
$$ 2\left(\tilde\mu_\mathrm{e}^\text{phải} - \tilde\mu_\mathrm{e}^\text{trái}\right) = \underbrace{\mu(\ce{Cu}) + \mu(\ce{Zn^2+}) - \mu(\ce{Zn}) - \mu(\ce{Cu^2+})}_{\Delta G} + 2F\left(\varphi_\text{nước}^\text{trái} - \varphi_\text{nước}^\text{phải}\right). $$
Đưa vào @eq:sit-meter:
$$ E = -\frac{\Delta G}{2F} + \left(\varphi_\text{nước}^\text{phải} - \varphi_\text{nước}^\text{trái}\right). $$ {#eq:sit-with-junction}

*Đọc kết quả.* Các bậc ở kim loại đã biến mất. Nếu hai chỗ nước có cùng điện thế, vôn kế chỉ năng lượng Gibbs của phản ứng và không gì khác. Nếu không, hiệu giữa hai chỗ nước cộng thêm vào. @sec:sit-two-waters nói về số hạng cuối này.
:::

::: figure fig:sit-what-the-meter-compares {fig=p7-02-what-the-meter-compares width=1}
Electron trong dây bên trái và trong dây bên phải, vẽ thành hai độ cao của $\tilde\mu_\mathrm{e}$. Vôn kế chỉ khoảng cách ấy chia cho $-F$. Điện thế $\varphi$ thì chạy ngược chiều, vì electron mang điện âm. Vẽ cho pin kẽm và đồng có 1,10 V.
:::

Hãy thử công thức ở chỗ nó phải cho 0. Cho một lá kẽm và một dây đồng chạm nhau, rồi đặt mỗi dây của đồng hồ lên một thứ. Giữa hai kim loại có một bậc $\varphi$, có khi đến nửa vôn. Đồng hồ không chỉ gì. Nó làm đúng, vì electron đi qua được và $\tilde\mu_\mathrm{e}$ ở hai bên bằng nhau. Bậc của $\varphi$ là có thật, chỉ là đồng hồ không có mắt để nhìn nó.

Thế là xong câu hỏi của Volta. Bậc của ông có thật, và nó góp phần vào tổng. Nhưng vôn kế không đo $\varphi$ của kim loại này so với kim loại kia. Nó hỏi các electron xem chúng có thích ở chỗ khác hơn không.

::: check chk:when-nobody-wants-to-cross
1. Trong một dung dịch loãng, lượng $\ce{Zn^2+}$ tăng gấp đôi. Bậc giữa kim loại và nước thay đổi bao nhiêu, và bên nào dương hơn trước?
2. Một miếng thuỷ tinh đứng trong nước muối. Bạn có dùng được @law:sit-equal-at-rest cho electron trong nó không? Hãy nêu lí do.
3. Bậc ở một lá bạc trong dung dịch bạc cao thêm 10 mV. Phần điện của một mol $\ce{Ag+}$ thay đổi bao nhiêu kJ?
4. Hai dây của một pin là đồng ở bên trái và sắt ở bên phải, còn hai dây của đồng hồ đều bằng đồng. Sắt có làm thay đổi số chỉ không?
:::
