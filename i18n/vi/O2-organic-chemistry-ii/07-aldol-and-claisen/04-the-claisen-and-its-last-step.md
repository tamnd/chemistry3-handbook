---
title: Phản ứng Claisen và giai đoạn cuối của nó
source: content/O2-organic-chemistry-ii/07-aldol-and-claisen/04-the-claisen-and-its-last-step.md
source_hash: ef63e956
translator: agent:vi-2026-12
reviewed_by: ""
---

Năm 1887, Ludwig Claisen, một nhà hoá học người Đức, công bố công trình đầu tiên của mình về các ester nối với nhau trong base [@wikipediaclaisen2026]. Hai động tác đầu là của aldol. Rồi ester làm điều mà ester vẫn làm, và cuối cùng là một giai đoạn trông như một việc làm thêm cho có. Không có giai đoạn ấy thì sẽ không có phản ứng nào.

## Một ester gặp một ester {#sec:ald-claisen}

Lấy ethyl acetate và base ethoxide. Một ester cũng có hydrogen alpha, nhưng chúng là những acid kém, với số p$K_\mathrm{a}$ là 25,6, vì nguyên tử oxygen cạnh C=O đã đẩy sẵn rồi (@sec:alp-push). Dù vậy vẫn có vài phân tử thành enolate, và một trong số đó gặp một ester (@fig:ald-claisen-frames).

::: figure fig:ald-claisen-frames {fig=o2-07-claisen-frames width=1}
Hai phân tử ethyl acetate với ethoxide, trong bốn khung: H, E, L và thêm một lần H. Ở khung cuối, proton rời một nguyên tử carbon nằm giữa hai nhóm C=O.
:::

1. *Động tác H.* Ethoxide lấy một proton từ carbon alpha của bên cho.
2. *Động tác E.* Enolate cộng vào C=O của bên nhận. Ở giữa là một nguyên tử carbon có bốn liên kết đơn và một $\ce{O-}$.
3. *Động tác L.* Cặp electron trở xuống, và ethoxide rời đi. Bây giờ có một ketone ở chỗ mà bên nhận từng có ester, còn ester của bên cho vẫn ở đó.
4. *Động tác H.* Nhóm $\ce{CH2}$ giữa hai nhóm C=O cho ethoxide một proton.

::: definition def:ald-claisen-condensation (Phản ứng ngưng tụ Claisen) {lean="none: một định nghĩa, không có gì để chứng minh"}
Trong một **phản ứng ngưng tụ Claisen**, enolate của một ester tấn công C=O của một ester khác, và một ion alkoxide rời đi. Sản phẩm là một ester có một C=O thứ hai ở carbon beta, tức là một *3-oxo ester*.
:::

Từ ethyl acetate, ta được ethyl 3-oxobutanoate, một phân tử của Chương 6. Số 3 là carbon beta, chỗ mà aldol có OH.

## Hai phản ứng cạnh nhau {#sec:ald-side-by-side}

::: figure fig:ald-beside {fig=o2-07-aldol-beside-claisen width=1}
Hai khung đầu giống nhau. Ở khung thứ ba, aldehyde không có nhóm nào rời đi được, và nguyên tử oxygen của nó lấy một proton. Ester thì có một nhóm như thế.
:::

Vì sao chúng chia tay ở khung thứ ba (@fig:ald-beside)? Hãy nhìn vào giữa. Ở aldol, nguyên tử carbon giữ một H, một mạch carbon và liên kết mới, và không cái nào trong đó là nhóm rời. Vậy $\ce{O-}$ chỉ còn biết lấy một proton. Ở Claisen, nguyên tử ấy giữ một $\ce{OCH2CH3}$, và nhóm này đi được. Đó là chỗ khác nhau giữa Chương 2 và Chương 5, với bạn phản ứng là một enolate.

Chỗ của liên kết mới thì giống nhau ở cả hai. Nó nằm giữa carbon alpha và carbon beta, nên @mod:ald-cut-between-alpha-and-beta dùng được cả ở đây. Để cắt một 3-oxo ester, hãy tìm C=O của *ester*, đếm đến alpha và beta, rồi cắt giữa hai chỗ ấy. Phía beta nhận lại một $\ce{OR}$.

Còn phép đếm? Trong một aldol không mất gì. Trong một Claisen, một phân tử alcohol đi ra và mang theo các nguyên tử carbon của nó: $2\,\ce{C4H8O2} \rightarrow \ce{C6H10O3} + \ce{C2H6O}$.

## Giai đoạn cuối trả tiền {#sec:ald-last-step}

Bây giờ là câu hỏi về cân bằng. Giai đoạn đầu đi lên dốc, gần mười luỹ thừa của mười. Phần còn lại có lấy lại được chỗ ấy không?

Hãy so những gì bị phá và những gì được làm ra trong cả ba khung đầu. Một C=O của ester đã mất, nhóm được oxygen đẩy, và một C=O của ketone xuất hiện. Trên cái thang của Chương 5, ketone đứng cao hơn ester: C=O đã mất kẻ giúp việc giỏi nhất của nó. Đó không phải là một cuộc đổi chác có lợi. Chúng tôi không tìm được hằng số đo được nào cho cả ba giai đoạn này gộp lại, nên @fig:ald-pays vẽ chúng mà không ghi số. Nếu chỉ có thế, ta sẽ nghĩ trong bình có ester và ethoxide, và chẳng còn gì mấy.

Nhưng sản phẩm có một nguyên tử hydrogen mà lúc đầu chưa có. Nó nằm trên một nguyên tử carbon giữa *hai* nhóm C=O, và số p$K_\mathrm{a}$ của nó là 10,7 [@iupac2026].

::: figure fig:ald-pays {fig=o2-07-last-step-pays width=1}
Con đường qua phản ứng ngưng tụ Claisen vẽ thành một đường. Chỉ giai đoạn cuối có một con số, và nó đi xuống \qty{30}{kJ/mol}. Các độ cao trước đó không được đo ở đây nên vẽ bằng nét đứt.
:::

::: example ex:ald-last-step
**Giai đoạn cuối đi xuống bao xa?** *Ethyl 3-oxobutanoate có p$K_\mathrm{a}$ bằng 10,7 và ethanol có 15,9. Hãy tính hằng số của giai đoạn cuối, và năng lượng ở 25 °C.*

*Lời giải.* Proton đi từ acid mạnh hơn sang base của acid yếu hơn. Theo @eq:alp-constant,
$$K = 10^{\qty{15.9}{} - \qty{10.7}{}} = 10^{\qty{5.2}{}} = \qty{1.6e5}{}.$$
Năng lượng là $-RT \ln K = -2{,}479 \times 11{,}97 = \qty{-29.7}{kJ/mol}$.

*Kiểm tra.* Ở 25 °C, một luỹ thừa của mười đáng giá \qty{5.71}{kJ/mol}, và $5{,}2 \times 5{,}71 = 29{,}7$. Tốt. Nhiều cuốn sách lấy số tròn 11 cho mọi ester như thế. Khi ấy ta được $10^{4{,}9}$ và \qty{-28}{kJ/mol}, vậy không có gì thay đổi.
:::

Vậy proton cuối cùng kéo tất cả những proton khác theo sau. Mỗi phân tử sản phẩm vừa tạo thành thì bị giữ lại ở dạng enolate của nó, và cân bằng ở phía trước phải làm ra một phân tử mới. Đó là mẹo của @sec:acy-with-base: ở đó proton của acid kết thúc phản ứng, còn ở đây là một proton trên carbon.

Việc này có giá của nó. Giai đoạn cuối dùng hết base. Ở aldol, một ít base cứ đi vòng quanh. Ở Claisen, mỗi phân tử sản phẩm mới giữ lấy một ethoxide, nên phải có *một ethoxide cho mỗi phân tử sản phẩm*. Cuối cùng, có người thêm một acid yếu, và enolate nhận lại proton của mình.

Vì sao lại là ethoxide, mà không phải hydroxide, thứ rẻ hơn? Hydroxide sẽ cộng vào chính ester, và ester sẽ thành một carboxylate (@sec:acy-with-base). Ethoxide cũng làm được việc ấy, nhưng khi đó một ethoxide đi ra và một ethoxide đã vào, và không có gì thay đổi. Vì thế base và ester mang cùng một alcohol.

## Không có proton thì không có sản phẩm {#sec:ald-no-proton}

Câu chuyện này có thật không? Ta thử được nó. Nó nói rằng cần có H cuối cùng. Vậy hãy lấy một ester mà sản phẩm sẽ không có H như thế (@fig:ald-no-proton).

::: figure fig:ald-no-proton {fig=o2-07-no-proton-no-product width=1}
Ba ester, và những gì đứng giữa hai nhóm C=O trong sản phẩm của chúng. Chất thứ nhất có hai H, chất thứ hai có một, và chất thứ ba không có.
:::

Ethyl propanoate cho ethyl 2-methyl-3-oxopentanoate. Giữa hai nhóm C=O có một H, và một là đủ. Ethyl 2-methylpropanoate chỉ có một hydrogen alpha. Nó mất nguyên tử ấy ở giai đoạn đầu, và sản phẩm sẽ có hai nhóm $\ce{CH3}$ ở giữa và không có H. Với ethoxide, ester này không cho sản phẩm ấy [@wikipediaclaisen2026]. Ba giai đoạn đầu có thể xảy ra, nhưng chúng dẫn lên dốc, và không gì kéo.

Nếu bạn làm ra sản phẩm ấy bằng cách khác rồi cho nó gặp ethoxide, bạn nghĩ sẽ thấy gì? Đường *về*. Ethoxide cộng vào ketone, liên kết giữa alpha và beta đứt, và còn lại hai ester. Một chuỗi cân bằng thì đọc được từ cả hai đầu.

## Hai ester khác nhau {#sec:ald-crossed-claisen}

Hai ester vừa cho vừa nhận được thì làm ra bốn sản phẩm, như trong @der:ald-count. Lối thoát cũng thế: một bạn phản ứng không có hydrogen alpha. Ethyl 2,2-dimethylpropanoate không có nguyên tử nào, và ethyl formate, $\ce{H-CO-OCH2CH3}$, không có carbon alpha. Chất thứ nhất là một bên nhận chậm, vì ba nhóm $\ce{CH3}$ của nó đứng chắn đường.

::: example ex:ald-crossed
**Một chất nhận, một chất cho.** *Ethyl acetate và ethyl 2,2-dimethylpropanoate gặp nhau trong base. Có thể có sản phẩm chéo nào, và nó có proton cuối cùng không?*

*Lời giải.* Chỉ ethyl acetate cho được. Carbon alpha của nó nối với carbon C=O của ester kia, và một ethoxide rời đi:
$$\ce{(CH3)3C-CO-CH2-CO-OCH2CH3}$$
Đó là ethyl 4,4-dimethyl-3-oxopentanoate. Nhóm $\ce{CH2}$ giữa hai nhóm C=O vẫn còn hai nguyên tử H, nên giai đoạn cuối trả tiền được.

*Kiểm tra.* Số nguyên tử carbon: $7 + 4 = 11$, và hai nguyên tử đi ra cùng ethanol, còn lại 9. Công thức trong hình vẽ có $3 + 1 + 1 + 1 + 1 + 2 = 9$. Tốt. Sản phẩm thứ hai là của ethyl acetate với chính nó.
:::

Khi cả hai nhóm ester nằm trong một phân tử thì một vòng khép lại. Quy tắc là quy tắc của @sec:ald-ring: năm và sáu là tốt. Việc khép vòng này có tên riêng, phản ứng ngưng tụ Dieckmann.

::: figure fig:ald-check-claisen {fig=o2-07-check-claisen-product width=1}
Ba ester cho @chk:ald-claisen. Mỗi ester gặp một phân tử thứ hai cùng loại với mình và ethoxide.
:::

::: check chk:ald-claisen
1. Vẽ 3-oxo ester mà mỗi ester trong @fig:ald-check-claisen sẽ cho, và đếm các nguyên tử carbon của nó.
2. Với ester nào trong ba ester ấy, giai đoạn cuối không xảy ra được?
3. Vì sao aldol chỉ cần một ít base còn Claisen cần trọn một lượng?
4. Có người dùng *methoxide*, $\ce{CH3O-}$, với ethyl acetate. Ngoài phản ứng ngưng tụ Claisen, điều gì khác có thể xảy ra với ester?
5. Giai đoạn nào của phản ứng ngưng tụ Claisen đi lên dốc gần mười luỹ thừa của mười? Hãy chỉ ra điều đó bằng hai con số.
:::
