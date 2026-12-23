---
title: Trong lúc pin làm việc
source: content/P2-general-chemistry-reactions-and-energy/11-who-takes-the-electron/06-while-it-runs.md
source_hash: 0331f230
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy hình dung hai cốc, mỗi cốc 50 mL, bên trái có 1 mol/L $\ce{Zn^2+}$, bên phải có 1 mol/L $\ce{Cu^2+}$. Một chiếc đèn nhỏ nối hai kim loại, và không ai đụng vào chúng suốt một tuần. Hết tuần, đèn vẫn sáng, và màu xanh lam đã nhạt. Lúc này hơn một nửa số ion đồng đã thành kim loại, đúng ra là 62 phần trăm. Vậy chắc đồng hồ phải chỉ chừng một nửa của 1,10 V.

Nó chỉ 1,08 V.

Bốn ngày sau, cốc gần như không còn màu, chỉ còn 3 phần trăm số ion, mà đồng hồ vẫn chỉ 1,05 V. Thêm tám giờ nữa thì đèn tắt. Chúng tôi không ngồi canh pin này. Một chương trình đã làm việc đó, và @fig:ele-battery-runs-down cho thấy những gì nó ghi lại.

::: figure fig:ele-battery-runs-down {fig=p2-11-battery-runs-down width=1}
Một pin mô phỏng đang thắp sáng một chiếc đèn. Màu của cốc đồng nhạt dần ngay từ ngày đầu. Sức điện động hầu như không nhúc nhích, rồi rơi về không trong một đêm.
:::

Có hai điều cần giải thích. Vì sao sức điện động giữ được lâu như thế? Và cái gì báo cho phản ứng dừng lại?

## Thêm một ion thì mất bao nhiêu {#sec:ele-nernst}

Sức điện động là năng lượng Gibbs cho mỗi điện tích, vậy hãy nhìn năng lượng Gibbs. Chương 5 đã tìm ra nó thay đổi theo hỗn hợp thế nào: $\Delta G = \Delta G^\circ + RT\ln Q_\mathrm{r}$. Với pin của ta, $Q_\mathrm{r} = [\ce{Zn^2+}]/[\ce{Cu^2+}]$, và nó lớn lên với mỗi ion đồng bám vào lá.

::: derivation der:ele-nernst (Sức điện động của một hỗn hợp bất kì) {lean="none: ghép hai phương trình lại rồi chia cho một số"}
Trong @der:ele-gibbs không chỗ nào cần đến 1 mol/L. Vậy $\Delta G = -zFE$ đúng cho mọi hỗn hợp trên đường đi, và $\Delta G^\circ = -zFE^\circ$ cũng là câu ấy cho hỗn hợp chuẩn. Thay cả hai vào phương trình của Chương 5:
$$ -zFE = -zFE^\circ + RT\ln Q_\mathrm{r}. $$
Chia cho $-zF$, và ta có ngay định luật dưới đây.
:::

::: law law:ele-nernst (Phương trình Nernst) {evidence=lab:ele-bates-bower lean="none: một định luật tự nhiên; phép suy ra bắt đầu từ năng lượng Gibbs của một hỗn hợp"}
Một pin có phản ứng làm $z$ electron di chuyển và có thương số $Q_\mathrm{r}$ thì, khi không có dòng điện chạy, cho
$$ E = E^\circ - \frac{RT}{zF}\ln Q_\mathrm{r}. $$ {#eq:ele-nernst}
Ở 25 °C, phương trình này là $E = E^\circ - \dfrac{\qty{0.05916}{V}}{z}\log Q_\mathrm{r}$.
:::

Phương trình mang tên Walther Nernst. Khi $z = 1$, thương số tăng mười lần thì mất 59,2 mV, và khi $z = 2$ thì mất một nửa.

::: example ex:ele-nernst (Ít đồng, nhiều kẽm)
Trong câu hỏi thứ ba của mục "Bạn đã sẵn sàng chưa?", pin có 0,010 mol/L $\ce{Cu^2+}$ và 1,0 mol/L $\ce{Zn^2+}$, vậy $Q_\mathrm{r} = 100$ và $\log Q_\mathrm{r} = 2$:
$$ E = \qty{1.1015}{V} - \frac{\qty{0.05916}{V}}{2} \times 2 = \qty{1.042}{V}. $$
:::

Vì thế mà sức điện động giữ được lâu. Logarit hầu như không để ý đến cái mà mắt bạn thấy. Khi một nửa số ion đồng đã hết, thương số là 3 và đồng hồ mất 14 mV. Khi 99 phần trăm đã hết, thương số là 199 và nó mất 68 mV. Ở nửa bên trái của @fig:ele-nernst-line, đó là một con dốc thoai thoải. Muốn mất trọn 1,10 V thì thương số phải tăng mười lần, 37 lượt như thế.

::: figure fig:ele-nernst-line {fig=p2-11-nernst-line width=1}
Phương trình Nernst cho kẽm và đồng, tính ra. Theo logarit thì nó là một đường thẳng. Khung đứt nét ở bên phải là phần bạn thấy ở bên trái.
:::

Còn vì sao đoạn cuối lại đột ngột như vậy? 90 phần trăm số ion đầu tiên giữ cho đèn sáng mười ngày, và chúng chỉ làm $[\ce{Cu^2+}]$ giảm mười lần. 9 phần trăm tiếp theo làm nó giảm mười lần nữa, chỉ trong một ngày. Lượt giảm mười lần sau đó mất hai giờ rưỡi, và lượt kế tiếp mất mười lăm phút. Các lượt đến mỗi lúc một nhanh, và lượt nào cũng tốn 30 mV như nhau.

::: simulation sim:ele-run-down (Một pin cho đến khi hết) {sim=run-down}
Chương trình biết phương trình Nernst và định luật Ohm, $I = E/R$, với 110 ôm cho đèn và phần còn lại của mạch. Điện tích đi qua làm thay đổi hai nồng độ, hai nồng độ làm thay đổi sức điện động, và sức điện động làm thay đổi dòng điện. Nó đi từng bước nhỏ cho đến khi sức điện động bằng không. Hãy đổi điện trở, các nồng độ hoặc một kim loại, và xem cái nào làm điểm cuối dời chỗ.
:::

Đừng tin đoạn cuối của đường cong từng chữ một. Lúc đầu trong cốc có $3{,}0 \times 10^{22}$ ion đồng. Khi chỉ còn ion cuối cùng, thương số đã tăng mười lần 23 lượt, và phương trình vẫn cho 0,43 V. Dưới mức ấy không còn ion nào để phương trình nói đến. Một pin thật thì tối đi trước đó rất lâu. Các ion ở gần lá kim loại cạn trước, và chính chất lỏng cũng cản dòng điện. Vì vậy một cục pin thật yếu dần đi ở chỗ mà pin của chúng tôi vẫn đứng vững.

## Hết pin {#sec:ele-flat}

Khi nào sức điện động về đến không? Có một cách rất gọn để thấy điều đó.

::: derivation der:ele-flat (Pin hết là pin ở trạng thái cân bằng)
Theo @eq:ele-k, sức điện động chuẩn là $E^\circ = \dfrac{RT}{zF}\ln K$. Thay vào @eq:ele-nernst:
$$ E = \frac{RT}{zF}\left(\ln K - \ln Q_\mathrm{r}\right). $$ {#eq:ele-distance}
Hệ số đứng trước khác không. Vậy $E = 0$ khi và chỉ khi $\ln Q_\mathrm{r} = \ln K$, và vì không có hai số nào cùng một logarit nên đó cũng chính là khi $Q_\mathrm{r} = K$.
:::

::: lean der:ele-flat
**Máy tính đã kiểm tra điều này.** Lean đã kiểm tra cả ba trường hợp: $E$ bằng không khi và chỉ khi $Q_\mathrm{r} = K$, dương khi và chỉ khi $Q_\mathrm{r}$ nhỏ hơn, và âm khi và chỉ khi nó lớn hơn. Nó coi @eq:ele-nernst và @eq:ele-k là đã cho. Hai phương trình ấy do vôn kế kiểm tra, và khi đo, vôn kế phải gần như không lấy dòng điện.
:::

Hãy đọc phương trình thêm một lần. Đồng hồ cho biết hỗn hợp cách trạng thái cân bằng bao xa, trên một thang logarit. Một cục pin mới là một phản ứng chưa đến được cân bằng chỉ vì thiếu một sợi dây. Một cục pin hết là phản ứng đã đến nơi. Nếu $Q_\mathrm{r}$ lớn hơn $K$ thì sức điện động âm, và electron đi theo chiều ngược lại.

::: pitfall pit:ele-no-electrons-lost (Pin hết không phải là pin mất electron)
"Pin cạn rồi, electron của nó đã dùng hết." Hãy đếm chúng. Mỗi electron rời kẽm đã đi qua đèn và giờ nằm trong một nguyên tử đồng ở lá bên kia. Pin có đúng số electron của ngày đầu tiên, và khối lượng của nó cũng y như cũ. Đèn không ăn electron. Nó lấy năng lượng của chúng.
:::

## Một pin từ một kim loại {#sec:ele-one-metal}

Phương trình đưa ra một lời mời lạ lùng. Lấy cùng một kim loại hai lần. Khi đó $E^\circ$ bằng không, vậy mà vẫn phải có một sức điện động, miễn là hai dung dịch khác nhau. @fig:ele-concentration-cell cho thấy điều đó với đồng.

::: figure fig:ele-concentration-cell {fig=p2-11-concentration-cell width=1}
Đồng với đồng. Bên nhạt được thêm ion và bên đậm mất ion, nên hai dung dịch tiến lại gần nhau. Thay đổi của hai lá đồng được vẽ lớn hơn thật rất nhiều.
:::

::: example ex:ele-concentration-cell (59 milivôn chỉ nhờ thêm nước)
Bên trái có 0,010 mol/L $\ce{Cu^2+}$, bên phải có 1,0 mol/L. Phản ứng lấy một ion ở bên phải và cho bên trái một ion, vậy $Q_\mathrm{r} = 0{,}010/1{,}0$ và $\log Q_\mathrm{r} = -2$:
$$ E = 0 - \frac{\qty{0.05916}{V}}{2} \times (-2) = \qty{0.0592}{V}. $$
Nó dừng khi cả hai cốc có nồng độ trung bình, 0,505 mol/L.
:::

Cái gì làm pin này hoạt động? Không có chất mới nào sinh ra. Cứ một nguyên tử đồng tan ở bên này thì có một nguyên tử đồng sinh ra ở bên kia. Bạn có thể đổ hai dung dịch vào nhau và được đúng kết quả cuối cùng ấy mà chẳng cần dây. Đó là sự trộn lẫn, và không có gì khác. Trộn lẫn làm các ion trải ra nhiều chỗ hơn, và entropy của Chương 4 tăng. Ở đây, trên đường đi, nó phải qua một sợi dây, và nó làm quay được một động cơ tí hon.

## Đồng hồ đo acid {#sec:ele-ph-meter}

Bây giờ hãy dùng hydrogen thay cho đồng. Nửa $\ce{2H+ + 2e- -> H2}$ với khí ở 1 bar có thế điện cực 0 khi $\ce{H+}$ là 1 mol/L. Ở mọi nồng độ khác, @eq:ele-nernst cho

$$ E = \qty{0.05916}{V} \times \log\frac{[\ce{H+}]}{\qty{1}{mol/L}} = -\qty{0.05916}{V} \times \mathrm{pH}. $$

Vậy một vôn kế đọc được pH của Chương 8, và 59 mV là một đơn vị. Nhưng chẳng ai mang bình hydrogen ra bể bơi cả. Dụng cụ trong @fig:ele-ph-meter dùng một cái bầu bằng thuỷ tinh mỏng thay cho nó. Hai mặt của bầu bắt lấy $\ce{H+}$ từ chất lỏng mà chúng chạm vào. Nếu bên trong có pH 7 còn bên ngoài thì không, giữa hai mặt thuỷ tinh có một điện áp. Nó theo đúng định luật này, với gần đúng 59 mV ấy.

::: figure fig:ele-ph-meter {fig=p2-11-ph-meter width=1}
Một máy đo pH vẽ cắt dọc, và điện áp lí tưởng của nó ở 25 °C. Các dây bằng bạc, phủ một lớp silver chloride. Ở cửa hàng, hai ống thường lồng vào nhau, và dụng cụ trông như một cây bút.
:::

Trong hệ số $RT/F$ có nhiệt độ. Ở 37 °C, một đơn vị pH là 61,5 mV, nên một máy đo tốt có cả nhiệt kế. Và sai một milivôn là sai 0,017 đơn vị pH, còn sai một đơn vị pH là $[\ce{H+}]$ lệch mười lần. Logarit tha thứ cho dụng cụ, nhưng không tha thứ cho nhà hoá học.

## Trở lại những đồng xu {#sec:ele-coins}

Ở đầu chương, một lớp gồm kẽm, bìa ướt và đồng cho hơn 0,6 V một chút, và @sec:the-potential-table chưa nói được vì sao. Miếng bìa không phải là một dung dịch chuẩn. Bây giờ ta hiệu chỉnh được điều đó.

::: estimate est:ele-coins (Các bậc thang trong một miếng bìa ướt)
Hãy lấy pH 3 cho nước muối có pha chút giấm. Ion kẽm chỉ đến từ chính đồng xu, nên cứ đoán có $10^{-4}$ mol/L. Khi đó nửa của hydrogen đứng ở
$$ \qty{-0.05916}{V} \times 3 = \qty{-0.177}{V}, $$
và nửa của kẽm ở
$$ \qty{-0.762}{V} + \frac{\qty{0.05916}{V}}{2} \times (-4) = \qty{-0.880}{V}. $$
Hiệu của chúng là \qty{0.70}{V}.
:::

Ở đây đoán như vậy có đủ tốt không? Nồng độ ion kẽm lệch mười lần thì kết quả đổi 30 mV, còn $\ce{H+}$ lệch mười lần thì kết quả đổi 59 mV. Còn một điều đoán thứ ba nằm khuất bên trong: ta đã lấy hydrogen ở 1 bar tại mặt đồng, như thể bọt khí của nó đã đẩy hết không khí đi. Dù vậy, $\ce{H+}$ giải thích được một lớp 0,6 V, với chút mất mát dọc đường. Oxygen thì có thể cho 1,93 V, như @fig:ele-coin-rungs cho thấy, và những đồng xu chẳng bao giờ đến gần số ấy. Điều đó không có nghĩa là oxygen không lấy electron nào. Ở bề mặt đồng nó phản ứng chậm, và một nửa chậm chạp thì một mình không nuôi nổi chiếc đèn. Đồng hồ đo lấy dòng điện nhỏ hơn đèn rất nhiều, nên @lab:ele-four-cups sẽ kiểm tra xem có đúng là $\ce{H+}$ không.

::: figure fig:ele-coin-rungs {fig=p2-11-coin-rungs width=0.8}
Ba bậc của cái thang, cho 1 mol/L và cho miếng bìa ướt có pH 3 với số đoán $10^{-4}$ mol/L ion kẽm. Phía âm ở trên.
:::

Còn lại một manh mối của bảo tàng. Đèn mờ dần khi bìa khô đi, và sáng lại khi bạn làm ướt bìa. Chuyện này không phải tại các bậc thang. Ion cần nước để di chuyển, và một miếng bìa khô là một pin không có cầu muối.

::: check chk:while-it-runs
1. Một pin gồm đồng với 1,0 mol/L $\ce{Cu^2+}$ và bạc với 0,10 mol/L $\ce{Ag+}$ hoạt động theo $\ce{Cu + 2Ag+ -> Cu^2+ + 2Ag}$, với $E^\circ = 0{,}460$ V. Đồng hồ chỉ bao nhiêu?
2. Bạn cần 2,0 V và chỉ có kẽm với đồng. Pha loãng dung dịch $\ce{Zn^2+}$ thì có đạt được số ấy trong một pin không?
3. Hai lá đồng đứng trong $\ce{Cu^2+}$ nồng độ 0,10 mol/L và 0,0010 mol/L. Sức điện động lớn bao nhiêu, và lá nào nặng thêm?
4. Pin đã hết. Các nguyên tử kẽm còn đi vào dung dịch nữa không?
:::

Vậy một sức điện động trong bảng và một sức điện động trên đồng hồ khác nhau một logarit. Ta có thể lật ngược điều này lại: đo ở nhiều nồng độ, bỏ phần logarit đi, và bạn được con số để đưa vào bảng. Bates và Bower đã làm như thế, và bạn làm lại được với các số đo của họ trong @lab:ele-bates-bower.
