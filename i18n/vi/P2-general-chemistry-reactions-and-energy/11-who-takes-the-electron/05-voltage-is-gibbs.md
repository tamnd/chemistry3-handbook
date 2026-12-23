---
title: Quãng rơi, tính bằng jun
source: content/P2-general-chemistry-reactions-and-energy/11-who-takes-the-electron/05-voltage-is-gibbs.md
source_hash: 328639be
translator: agent:vi-2026-12
reviewed_by: ""
---

Khi một thầy giáo khuấy bột kẽm vào dung dịch copper(II) sulfate màu xanh lam, cốc nóng lên. Mỗi mol kẽm toả ra 218,7 kJ, và tất cả cuối cùng chỉ làm ấm căn phòng. Bây giờ hãy cho chính lượng kẽm ấy phản ứng trong một pin làm quay một động cơ nhỏ, như ở nửa bên phải của @fig:ele-work-and-heat. Kẽm vẫn đi vào nước và đồng vẫn ra như trước. Nhưng các cốc gần như vẫn ở nhiệt độ phòng, còn một quả nặng thì đi lên. Một mol kẽm nâng được nó lên cao bao nhiêu?

::: figure fig:ele-work-and-heat {fig=p2-11-work-and-heat width=1}
Một mol kẽm, hai cách. Trong cốc, cả 218,7 kJ thành nhiệt. Một pin hoàn hảo thì biến 212,6 kJ thành công, và chỉ phần nhỏ sẫm màu của cột làm ấm căn phòng.
:::

Các electron biết câu trả lời. Một vôn là một jun cho mỗi culông. Một mol kẽm đưa hai mol electron qua dây dẫn, tức là điện tích $2F$, hay 192 971 C. Đồng hồ đo ở @sec:the-cell chỉ gần 1,10 V, vậy các electron làm được một công khoảng 212 kJ. Chừng ấy đưa được một chiếc ô tô 1000 kg lên mái một ngôi nhà bảy tầng, cao 22 mét.

Bây giờ hãy xem các bảng của Chương 4. Năng lượng Gibbs chuẩn của phản ứng này là $\Delta G^\circ = -147{,}06 - 65{,}49 = -212{,}55$ kJ/mol. Vẫn là con số ấy, mà nó đến từ một cuốn sách không có lấy một sợi dây điện.

## Vì sao hai số ấy là một {#sec:ele-why-the-same}

Pin làm việc tốt nhất khi nó làm việc chậm. Hãy để động cơ hãm dòng điện lại cho đến khi gần như dừng hẳn. Khi đó không có gì mất đi trong dây dẫn nóng, và entropy tổng của pin với căn phòng không tăng. Đây là giới hạn mà không pin thật nào đạt tới, nhưng pin nào cũng đến gần được.

::: derivation der:ele-gibbs (Công của một pin hoàn hảo) {lean="none: một cân bằng năng lượng và một cân bằng entropy, lấy vật lí làm tiền đề"}
Cho một mol phản ứng diễn ra ở nhiệt độ và áp suất không đổi, và cho nó làm $z$ mol electron di chuyển. Điện tích $zF$ rơi qua sức điện động $E$, nên pin sinh công điện $zFE$.

*Năng lượng.* Phản ứng toả ra $-\Delta H$. Một phần đi ra dưới dạng công, nên phần còn lại, $-\Delta H - zFE$, đi vào căn phòng dưới dạng nhiệt.

*Entropy.* Căn phòng nhận thêm lượng nhiệt này chia cho $T$, còn chính pin thì thay đổi $\Delta S$. Với pin hoàn hảo, tổng trong @eq:why-total bằng không:
$$ \Delta S + \frac{-\Delta H - zFE}{T} = 0. $$
Nhân với $T$ rồi rút ra công: $zFE = -(\Delta H - T\Delta S)$. Biểu thức trong ngoặc là năng lượng Gibbs, vậy
$$ \Delta G = -zFE. $$ {#eq:ele-gibbs}
:::

Nếu pin làm việc nhanh thì entropy tổng tăng. Khi đó nhiều nhiệt hơn đi vào căn phòng và còn ít công hơn. Vậy $-\Delta G$ là nhiều nhất những gì một pin cho được, và một chiếc đèn hay một động cơ nhận được ít hơn thế.

Chúng tôi cũng làm ra cái thang theo cách này. Khi $\ce{Cu^2+}$ lấy electron của hydrogen, chỉ có một chất có năng lượng Gibbs tạo thành khác không, đó là ion đồng với 65,49 kJ/mol. Vậy $\Delta G^\circ = -65{,}49$ kJ/mol, và
$$ E^\circ = \frac{-\Delta G^\circ}{zF} = \frac{\qty{65490}{J/mol}}{2 \times \const[4]{F}} = \qty{0.339}{V}. $$

## Độ cao và diện tích {#sec:ele-heights-and-areas}

Giờ câu hỏi về hai ion bạc có câu trả lời. Trong @fig:ele-energy-is-an-area, sức điện động là chiều cao, điện tích là chiều rộng, và năng lượng là diện tích. Viết phương trình hai lần thì chiều rộng tăng gấp đôi. Diện tích cũng tăng gấp đôi. Chiều cao thì không có lí do gì để thay đổi.

::: figure fig:ele-energy-is-an-area {fig=p2-11-energy-is-an-area width=0.8}
Đồng nhường electron cho các ion bạc, với phương trình viết một lần và viết hai lần. Năng lượng là diện tích, nên nó tăng gấp đôi. Sức điện động là chiều cao, và nó giữ nguyên.
:::

Diện tích thì lúc nào cũng cộng được. Chiều cao chỉ cộng được khi chiều rộng bằng nhau. Trong một pin thì đúng như vậy, vì electron nào rời nửa bên trái cũng đi vào nửa bên phải. Nhưng hãy thử với sắt.

::: example ex:ele-iron-steps (Từ iron(III) đến kim loại)
Trên thang, $\ce{Fe^3+}$ thành $\ce{Fe^2+}$ ở 0,769 V, và $\ce{Fe^2+}$ thành $\ce{Fe}$ ở −0,409 V. Thế điện cực của $\ce{Fe^3+ + 3e- -> Fe}$ là bao nhiêu? Tổng của hai chiều cao, \qty{0.360}{V}, là sai. Bước thứ nhất có một electron và bước thứ hai có hai, vậy hãy cộng các diện tích rồi chia cho ba:
$$ E^\circ = \frac{1 \times \qty{0.769}{V} + 2 \times (\qty{-0.409}{V})}{3} = \qty{-0.016}{V}. $$
:::

@fig:ele-iron-areas cho thấy hai diện tích gần như triệt tiêu nhau. Từ đó bạn cũng thấy acid làm gì với một chiếc đinh sắt. Hai electron của một nguyên tử sắt rơi mỗi electron 0,409 V trên đường đến $\ce{H+}$. Electron thứ ba thì phải leo lên 0,769 V, nên acid không lấy được nó. Chiếc đinh thành $\ce{Fe^2+}$, còn muốn có màu nâu của gỉ sắt thì phải có thứ gì kéo mạnh hơn.

::: figure fig:ele-iron-areas {fig=p2-11-iron-areas width=1}
Hai bước và con đường thẳng. Số trong mỗi ô là chiều cao nhân với số electron, tính bằng vôn. Ở bên phải, vẫn tổng ấy trải ra trên ba electron, nên chiều cao gần như không còn gì.
:::

## Từ sức điện động đến K {#sec:ele-from-e-to-k}

Chương 5 đã đổi năng lượng Gibbs chuẩn thành hằng số cân bằng, với $\Delta G^\circ = -RT\ln K$. Bây giờ ta có biểu thức thứ hai cho cùng năng lượng ấy.

::: derivation der:ele-k (Hằng số cân bằng từ một sức điện động) {lean="none: cho hai biểu thức của cùng một năng lượng bằng nhau; mệnh đề về pin hết đến cùng với phương trình Nernst"}
Ở điều kiện chuẩn, @eq:ele-gibbs cho $\Delta G^\circ = -zFE^\circ$. Cho nó bằng $-RT\ln K$ rồi chia cho $-RT$:
$$ \ln K = \frac{zFE^\circ}{RT}. $$ {#eq:ele-k}
Ở 25 °C, khi có một electron di chuyển, $K$ tăng mười lần thì tốn $RT\ln 10/F = \qty{0.05916}{V}$. Vậy bạn tính được bằng các luỹ thừa của mười:
$$ \log K = \frac{z\,E^\circ}{\qty{0.05916}{V}}. $$ {#eq:ele-log-k}
:::

Sức điện động là những số nhỏ, còn hằng số cân bằng thì lớn rất nhanh. Với hai electron, chỉ một phần mười vôn đã cho $K = 2400$. Ba thang trong @fig:ele-volt-to-gibbs nằm song song với nhau, và từ điều kiện chuẩn, mọi thứ ở bên phải số không đều tự xảy ra.

::: figure fig:ele-volt-to-gibbs {fig=p2-11-volt-to-gibbs width=1 interactive=volt-to-gibbs}
Cùng một điều trên ba thang, cho các phản ứng có hai electron ở 25 °C. Trên trang web, bạn đổi sức điện động và số electron, và ba thang đi theo.
:::

::: example ex:ele-k (Màu xanh lam còn lại bao nhiêu?)
Với kẽm và đồng, \qty{1.1015}{V} cho
$$ \log K = \frac{2 \times \qty{1.1015}{V}}{\qty{0.05916}{V}} = \qty{37.24}{}, \qquad K = \qty{1.7}{} \times 10^{37}. $$
Hãy cho đủ kẽm vào một dung dịch có $\ce{Cu^2+}$, và giả sử cuối cùng nó có 1 mol/L $\ce{Zn^2+}$. Khi đó $[\ce{Cu^2+}]$ lúc cân bằng là $1/K$, tức \qty{5.8e-38}{mol/L}. Đó là một ion đồng trong 29 kilômét khối dung dịch. Với một cái cốc thì một nồng độ như thế chẳng có nghĩa gì. Nói cho dễ hiểu: hết sạch.
:::

Cách này cũng dùng được cho những phản ứng chẳng làm pin được. Bao nhiêu silver chloride tan trong nước? Ít đến mức bạn khó mà cân được. Nhưng hai bậc của cái thang biết điều đó.

::: example ex:ele-silver-chloride (Vôn kế cho một muối không tan)
Cho $\ce{AgCl}$ nhận một electron ở 0,222 V, và cho bạc nhường lại nó ở 0,799 V. Kim loại bạc triệt tiêu, và tổng là
$$ \ce{AgCl(s) -> Ag+ + Cl-} \qquad E^\circ = \qty{0.222}{V} - \qty{0.799}{V} = \qty{-0.577}{V}. $$
Với một electron, $\log K = -0{,}577/0{,}05916 = -9{,}75$, vậy $K = 1{,}8 \times 10^{-10}$. Trong nước tinh khiết, hai ion có cùng nồng độ, và bình phương của nồng độ ấy là $K$. Kết quả là \qty{1.3e-5}{mol/L}, tức 1,9 mg muối trong một lít. Chương 10 gọi $K$ này là tích số tan.
:::

## Nhiệt kế so với vôn kế {#sec:ele-two-tables}

Có phải chúng ta đã đi lòng vòng không? Cái thang của chúng tôi làm từ năng lượng Gibbs, nên nó trả lại đúng những năng lượng ấy thì không có gì lạ. Muốn thử thật sự thì phải có một sức điện động do ai đó đo và một năng lượng Gibbs không cần đến sức điện động nào. Năm 1954, Roger Bates và Vincent Bower đã đo rất cẩn thận một sức điện động như thế [@bates1954]. Trong pin của họ, hydrogen nhường electron cho silver chloride:

$$ \ce{1/2 H2(g) + AgCl(s) -> Ag(s) + H+ + Cl-} $$

::: example ex:ele-two-tables (Hai con đường đến một con số)
*Bằng nhiệt.* Bảng của uỷ ban CODATA cho enthalpy và entropy cùng với độ không đảm bảo của chúng [@cox1989]. Với phản ứng này, bảng cho enthalpy \qty{-40.07}{kJ/mol} và entropy \qty{-62.44}{J/(mol K)}. Năng lượng Gibbs là
$$ \qty{-40.07}{kJ/mol} + \qty{298.15}{K} \times \qty{0.06244}{kJ/(mol K)} = \qty{-21.45}{kJ/mol}, $$
với độ không đảm bảo 0,15 kJ/mol. Chia cho $-F$: pin phải chỉ 0,222 V, chênh nhiều nhất chừng 0,002 V.

*Bằng dây dẫn.* Bates và Bower tìm được 0,22234 V, từ 81 pin ở 25 °C.
:::

Hai con đường cùng đến một chỗ, và vôn kế chính xác hơn trăm lần. Có một điều phải dè dặt: chúng tôi không kiểm tra xem sức điện động của những pin như thế có góp phần làm nên bảng CODATA hay không. Nếu có thì sự trùng khớp này bớt lạ đi.

::: check chk:voltage-is-gibbs
1. Pin của đồng và bạc có $E^\circ = 0{,}460$ V. Nó sinh được nhiều nhất bao nhiêu công cho một mol đồng, và bao nhiêu cho một mol bạc?
2. Một phản ứng với $z = 1$ có $E^\circ = -0{,}059$ V. $K$ bằng bao nhiêu? Khi bạn trộn các chất ở vế trái thì có phải chẳng có gì xảy ra không?
3. Oxygen thành nước qua hai bước, với $\ce{H2O2}$ ở giữa. Thang cho 0,695 V ở bước thứ nhất và 1,763 V ở bước thứ hai, mỗi bước có hai electron. Hãy tính thế điện cực cho cả con đường và so với bậc của oxygen và nước.
4. "Pin của tôi ấm lên khi làm việc, vậy nó cho nhiều hơn $-\Delta G$." Sai ở đâu?
:::

Tất cả những điều này đúng khi mọi thứ là 1 mol/L. Một pin đang làm việc thì dùng dần $\ce{Cu^2+}$ và tạo ra $\ce{Zn^2+}$, nên chỉ sau một phút nó không còn ở điều kiện chuẩn nữa. Khi đó đồng hồ chỉ bao nhiêu?
