---
title: Gần nhau, nhưng không bằng nhau
source: content/F7-symmetry-and-group-theory-in-chemistry/12-symmetry-that-breaks/05-close-but-not-equal.md
source_hash: c91091c0
translator: agent:vi-2026-12
reviewed_by: ""
---

Cây bút chì trên đầu nhọn thì đổ, mà nó chẳng có mức bằng nhau nào và chẳng có electron nào để điền vào. Ta hãy nói cho chính xác về nó. Nó rời chỗ của mình, vậy mà nó không phải là một trường hợp của định lí.

## Bằng phẳng, mà vẫn trên đỉnh đồi {#sec:brk-top}

Trong định lí, đường cong có một độ dốc ở hình dạng đối xứng. Cây bút chì thì không có. Nếu đứng *đúng* thẳng, nó không biết phải đi đâu, và ở đó đường cong của nó phẳng. Nhưng chỗ phẳng ấy là một đỉnh đồi. Một cú đẩy nhỏ nhất cũng đủ, và rồi độ dốc lớn lên theo từng bước.

::: figure fig:brk-top-or-valley {fig=f7-12-top-or-valley width=1 interactive=top-or-valley}
Hai mặt có cùng đối xứng: sau mọi phép quay quanh điểm giữa, mỗi mặt trông vẫn như cũ. Ở mặt này quả bóng nằm trong thung lũng, ở mặt kia nó đứng trên đỉnh đồi.
:::

Vậy có hai cách rời một hình dạng đối xứng.

- *Có độ dốc ngay từ đầu.* Mức bằng nhau, điền không đều. Đó là định lí, và đối xứng cho bạn biết khi nào điều ấy xảy ra.
- *Từ một đỉnh đồi phẳng.* Mọi mức đều là mức đơn, và @prop:brk-flat-point đúng. Đối xứng nói rằng chỗ ấy phẳng. Nó không nói đó là thung lũng hay đỉnh đồi. Bạn cần các con số.

Ba trường hợp tiếp theo thuộc loại thứ hai, hoặc có thể thuộc loại ấy. Người ta dễ tưởng chúng thuộc loại thứ nhất, vì kết quả trông giống nhau.

## Hai mức giúp nhau {#sec:brk-help}

Làm sao một thung lũng phẳng trở thành đỉnh đồi? Hãy lấy một mức đầy và một mức trống nằm cao hơn một chút. Cả hai là mức đơn. Ở hình dạng đều, chúng thuộc hai hàng khác nhau nên không trộn. Bây giờ hãy dịch các nguyên tử một đoạn $q$. Một số phép mất đi, và hai mức có thể nhận cùng một hàng (@prop:brk-first-row-can-appear). Từ lúc ấy chúng trộn, và $q$ càng lớn thì trộn càng nhiều. Sự trộn đẩy mức thấp hơn xuống (@eq:eig-levels).

::: derivation der:brk-two-levels (Khi thung lũng trở thành đỉnh đồi) {lean="none: hai mức của một ma trận nhỏ, và một phép tính gần đúng cho một căn"}
**Đặt bài toán.** Hai mức nằm ở $-\Delta$ và $+\Delta$. Sự liên kết giữa chúng lớn lên theo độ dịch và bằng $\lambda q$. Lò xo tốn $\tfrac12kq^2$.

**Mức thấp hơn.** Theo @eq:eig-levels, hai mức là $\pm\sqrt{\Delta^2 + \lambda^2q^2}$. Một electron ở mức thấp hơn cho
$$ E(q) = \tfrac12kq^2 - \sqrt{\Delta^2 + \lambda^2q^2} . $$ {#eq:brk-help}

**Nhìn lúc bắt đầu.** Với $q$ nhỏ, căn ấy gần bằng $\Delta + \dfrac{\lambda^2q^2}{2\Delta}$. Vậy
$$ E(q) \approx -\Delta + \tfrac12\left(k - \frac{\lambda^2}{\Delta}\right)q^2 . $$

**Đọc kết quả.** Không có số hạng nào chứa $q$ mũ một: lúc bắt đầu đường cong phẳng, đúng như phải thế. Ngoặc là phần còn lại của lò xo. Sự trộn làm nó mềm đi. Nếu $\lambda^2 > k\Delta$ thì ngoặc âm, và thung lũng đã trở thành đỉnh đồi.

**Khi ấy hình dạng đi đến đâu?** Đến $q^2 = \dfrac{\lambda^2}{k^2} - \dfrac{\Delta^2}{\lambda^2}$, ở cả hai phía. Bạn tìm được nó khi cho độ dốc của @eq:brk-help bằng 0.
:::

::: figure fig:brk-help {fig=f7-12-two-levels-that-help-each-other width=1 interactive=two-levels-that-help-each-other}
Năng lượng của @eq:brk-help với ba khoảng cách giữa hai mức, cho $\lambda = 1$ và $k = 1$. Xa nhau: một thung lũng. Gần hơn: đáy trở nên phẳng. Gần hơn nữa: một đỉnh đồi có thung lũng ở mỗi bên.
:::

Hãy đưa hai mức lại gần nhau cho đến khi $\Delta = 0$. Khi ấy căn trở thành $\lambda|q|$, và bạn có lại đỉnh nhọn của @fig:brk-spring. Vậy định lí nằm ở cuối một con đường, còn những cặp mức cách nhau một khoảng nhỏ nằm bên con đường ấy. Vì thế các kết quả trông giống nhau. Sách vở gọi trường hợp này là hiệu ứng Jahn-Teller *bậc hai* hoặc *giả* Jahn-Teller.

*Chỗ khác nhau nằm ở điều bạn đoán trước được.* Trong định lí, chỉ cần cách điền là đủ. Ở đây bạn cần ba con số, $\Delta$, $\lambda$ và $k$, mà đối xứng không cho con số nào. Trong phân tử nào cũng có một mức trống ở phía trên, và bạn luôn có thể kể một câu chuyện với nó [@ceulemans2023]. Không có con số thì đó chỉ là một câu chuyện.

## Bốn nguyên tử carbon, và sáu {#sec:brk-square}

Vòng $\ce{C4H4}$ không phải là hình vuông. Nó là hình chữ nhật, với hai liên kết ngắn và hai liên kết dài [@wikipediacyclobutadiene2026].

::: figure fig:brk-rectangle {fig=f7-12-square-or-rectangle width=1 interactive=square-or-rectangle}
Bốn nguyên tử carbon trong một hình vuông, và hai hình chữ nhật có thể sinh ra từ đó. Phép quay một phần tư vòng đưa hình chữ nhật này thành hình kia.
:::

Một hình vuông gồm bốn đám mây p có một mức thấp, một cặp và một mức cao (@sec:cmb-square). Bốn electron điền đầy mức thấp, và còn hai electron cho cặp. *Bây giờ trông nó giống như định lí.* Có đúng vậy không?

::: misconception mis:brk-square-theorem (Hình vuông rời hình dạng của nó vì định lí)
**Ý nghĩ ấy:** hình vuông có một cặp mức bằng nhau với chỗ cho bốn electron, mà trong đó chỉ có hai. Vậy theo định lí Jahn-Teller, nó phải rời hình dạng của mình.

**Sự thật:** định lí đòi hỏi những *trạng thái* bằng nhau của tất cả các electron gộp lại (@sec:brk-theorem). Hai electron trong cặp của một hình vuông không có những trạng thái như thế. Mỗi trạng thái của chúng đều đứng một mình. Chúng tôi không biết nghiên cứu nào về ý nghĩ này, nên hãy coi nó là một chỗ dễ nhầm.
:::

Bạn có thể kiểm tra bằng một tích. Hai electron trong cặp $\mathrm{E_g}$ của hình vuông cho tích $\mathrm{E_g} \times \mathrm{E_g}$. Các đặc biểu của $\mathrm E$ cho năm loại phép quay là 2; 0; −2; 0; 0, và bình phương của chúng là 4; 0; 4; 0; 0. Hãy tách dãy này ra: mỗi hàng đơn trong bốn hàng có mặt một lần, còn cặp thì không có mặt, vì $(8 + 0 - 8)/8 = 0$. Vậy
$$ \mathrm{E_g} \times \mathrm{E_g} = \mathrm{A_{1g}} + \mathrm{A_{2g}} + \mathrm{B_{1g}} + \mathrm{B_{2g}} . $$
Bốn hàng đơn. Không phép nào đưa một trạng thái này thành một trạng thái khác, và không có gì buộc hai trạng thái phải bằng nhau. Đường cong của hình vuông lúc đầu phẳng.

Hãy so với hình bát diện. Ở đó $\mathrm{E}\times\mathrm{E}$ là $\mathrm{A_1} + \mathrm{A_2} + \mathrm{E}$, có một cặp bên trong. Trong hình vuông, cặp không cho cặp nào. Vì thế hình vuông là một trường hợp đặc biệt.

*Vậy vì sao cái vòng vẫn rời hình vuông?* Bốn trạng thái nằm gần nhau, vì chúng đều là hai electron ấy trong hai mức ấy. Chỉ có cách mà hai electron tránh nhau là làm nên khác biệt. Vậy $\Delta$ nhỏ, và hai trạng thái giúp nhau như trong @der:brk-two-levels. Trang mà chúng tôi đã đọc cũng gọi đó là một hiệu ứng bậc hai [@wikipediacyclobutadiene2026].

::: remark
Quy tắc đơn giản nhất cho các vòng tách hai mức của cặp ra xa nhau tỉ lệ với $q$ và để cả hai electron rơi vào mức thấp hơn. Khi ấy năng lượng có một đỉnh nhọn, như trong định lí. Quy tắc này bỏ qua việc hai electron đẩy nhau. Nó cho kết cục đúng với một lí do sai.
:::

*Còn benzene?* Sáu đám mây p trên một hình lục giác làm thành các mức ở $\alpha + 2\beta$, một cặp ở $\alpha + \beta$, một cặp ở $\alpha - \beta$ và một mức ở $\alpha - 2\beta$ (@sec:cmb-six). Sáu electron điền đầy mức thấp nhất và cặp thứ nhất. Cặp ấy đầy, nên không có độ dốc. Mức kế tiếp nằm cao hơn $2|\beta|$, và như thế là xa. Benzene *có thể* tách thành ba liên kết ngắn và ba liên kết dài. Sự trộn giúp một chút, các liên kết đẩy lại nhiều hơn, và benzene giữ được hình lục giác đều.

::: figure fig:brk-benzene {fig=f7-12-benzene-stays width=1}
Năng lượng trên đường đi từ ba liên kết đôi đến sáu liên kết bằng nhau, rồi tiếp đến ba liên kết đôi ở những chỗ kia, cho một vòng sáu và cho một vòng bốn. Đó là quy tắc đơn giản nhất cho các vòng, với cùng một lò xo cho mỗi liên kết. Chúng tôi đã chọn lò xo sao cho benzene giữ được hình dạng. Quy tắc không đoán trước điều đó.
:::

Trong hình, vòng sáu có một thung lũng tròn ở giữa, còn vòng bốn có một đỉnh nhọn. Đỉnh nhọn ấy là lỗi của quy tắc đơn giản nói ở phần nhận xét. Nhưng sự so sánh thì đúng: khoảng cách đến mức kế tiếp quyết định.

## Một tinh thể mất tâm {#sec:brk-crystal}

Ví dụ cuối cùng không phải là một phân tử. Barium titanate, $\ce{BaTiO3}$, là một tinh thể gồm những hình lập phương nhỏ. Các ion barium đứng ở các đỉnh của hình lập phương, các ion oxygen ở điểm giữa của các mặt và một ion titanium ở tâm. Trên khoảng 120 °C, ô mạng là một hình lập phương có cạnh 401 pm. Dưới nhiệt độ này, một cạnh dài hơn hai cạnh kia: ở 25 °C, các cạnh là 399, 399 và 404 pm [@wikipediabariumtitanate2026].

::: figure fig:brk-leans {fig=f7-12-crystal-that-leans width=1 interactive=crystal-that-leans}
Một ô mạng của barium titanate. Ion titanium rời điểm giữa, đi về phía một trong sáu láng giềng oxygen của nó. Độ dịch được vẽ lớn hơn thực tế.
:::

Ion titanium không còn ngồi ở điểm giữa của ô mạng. Tâm mất đi, và cùng với nó mất cả quy tắc cấm moment lưỡng cực (@sec:fbd-five). Bây giờ mỗi ô mạng có một moment, dọc theo cạnh dài.

*Đó có phải là định lí không?* Hãy đếm số electron d của titanium có bốn điện tích dương: không có electron nào. Cả hai ngăn đều trống. Không có gì để điền không đều. Vậy đó phải là loại thứ hai, một đỉnh đồi phẳng. Một lí do có thể có là sự trộn như trong @der:brk-two-levels, giữa những mức đầy của oxygen và những mức d trống của titanium. Chương này không có con số nào để kiểm tra điều ấy.

*Có bao nhiêu cách?* Chỗ của ion titanium trước đây có 48 phép. Dịch về phía một mặt thì còn lại 8. Vậy có $48/8 = 6$ cách, mỗi mặt một cách (@prop:brk-number-of-ways). Một tinh thể có thể chọn một cách ở vùng này và một cách khác ở vùng bên cạnh. Người ta làm gì với những tinh thể như thế là chuyện của một tập về vật liệu, Tập M2.

::: check chk:brk-close
1. Chóp nhọn ở @fig:brk-hat và đỉnh đồi ở @fig:brk-top-or-valley khác nhau ở chỗ nào, khi bạn nhìn độ dốc ngay bên cạnh điểm giữa?
2. Hai mức của @der:brk-two-levels có $\Delta = 2$, $\lambda = 1$ và $k = 1$. Vật có giữ được hình dạng đều không? Còn với $\Delta = 0{,}5$?
3. Một vòng bốn nguyên tử carbon mất một electron, và còn ba. Khi ấy cặp chứa một electron. Bây giờ định lí có nói gì không?
4. Một cây bút chì trên đầu nhọn và barium titanate giống nhau ở điểm nào? Một ion đồng khác cả hai ở điểm nào?
:::
