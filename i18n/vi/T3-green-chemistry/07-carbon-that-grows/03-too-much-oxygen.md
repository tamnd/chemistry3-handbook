---
title: Quá nhiều oxygen
source: content/T3-green-chemistry/07-carbon-that-grows/03-too-much-oxygen.md
source_hash: 7bca2d8a
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy liếm một thìa đường. Hơn một nửa của thứ đang tan trên lưỡi bạn là oxygen. Một nhà hoá học muốn làm túi nhựa từ nó thì phải bỏ đi gần như toàn bộ số oxygen này. Mà oxygen không tự ra đi một mình. Nó mang theo một thứ gì đó.

## Đường có gì mà dầu mỏ không có {#sec:cgr-too-much}

::: figure fig:cgr-map-of-oxygen {fig=t3-07-oxygen-in-and-out width=1}
Hydrogen và oxygen cho mỗi nguyên tử carbon. Đường nằm xa về bên phải, còn dầu mỏ và polyethylene ở mép trái. Muốn đi từ phải sang trái thì phải bỏ oxygen ra ngoài.
:::

Dầu mỏ là carbon với hydrogen và hầu như không có oxygen. Đường, C₆H₁₂O₆, có một oxygen cho mỗi carbon. Vì thế hoá học của dầu mỏ thường đưa oxygen *vào*, còn hoá học của đường thì phải đưa oxygen *ra*. Có hai cánh cửa.

- *Cùng với hydrogen*, ở dạng nước. Khi ấy mất hydrogen.
- *Cùng với carbon*, ở dạng carbon dioxide. Khi ấy mất carbon.

Nấm men đi qua cửa thứ hai khi nó biến đường thành ethanol:
$$ \mathrm{C_6H_{12}O_6 \rightarrow 2\,C_2H_6O + 2\,CO_2}. $$ {#eq:cgr-to-ethanol}
Từ ethanol đến ethene thì dùng cửa thứ nhất, $\mathrm{C_2H_6O \rightarrow C_2H_4 + H_2O}$. Cộng hai dòng lại, bạn có cả con đường từ đường ăn đến monomer của polyethylene:
$$ \mathrm{C_6H_{12}O_6 \rightarrow 2\,C_2H_4 + 2\,CO_2 + 2\,H_2O}. $$ {#eq:cgr-to-ethene}
Cả sáu nguyên tử oxygen đều ở vế phải, trong những thứ không ai muốn có.

::: theorem thm:cgr-best-mass-yield (Hiệu suất tốt nhất theo khối lượng) {lean="none: hai dòng số học với một phương trình đã cân bằng"}
Giả sử $n_\mathrm{S}$ mol nguyên liệu S cho $n_\mathrm{P}$ mol sản phẩm P trong một phương trình đã cân bằng. Khi ấy một kilôgam S cho được nhiều nhất
$$ w = \frac{n_\mathrm{P} M_\mathrm{P}}{n_\mathrm{S} M_\mathrm{S}} $$ {#eq:cgr-best-yield}
kilôgam P. Phần còn lại ra đi, dù nhà máy tốt đến đâu. Nếu S là tác nhân duy nhất thì $w$ chính là mức tiết kiệm nguyên tử.
:::

::: proof
Một kilôgam S là $1/M_\mathrm{S}$ mol. Phương trình cho $n_\mathrm{P}/n_\mathrm{S}$ mol P với mỗi mol S, và không thể nhiều hơn, nếu không thì hai vế không có cùng các nguyên tử. Vậy nhiều nhất $n_\mathrm{P}/(n_\mathrm{S} M_\mathrm{S})$ mol P đi ra được, với khối lượng $w$. Nếu vế trái chỉ có S, không có công thức nào khác, thì $n_\mathrm{S} M_\mathrm{S}$ là khối lượng của mọi tác nhân. Đó là công thức của mức tiết kiệm nguyên tử, @eq:cta-atom-economy.
:::

Đây là một người bạn cũ mặc áo mới. Ở Chương 3, mức tiết kiệm nguyên tử cho biết bao nhiêu phần của một *chai tác nhân* thành sản phẩm. Ở đây nó cho biết bao nhiêu phần của một *vụ mùa* thành sản phẩm.

::: example ex:cgr-sugar-to-ethene (Từ một kilôgam đường)
Glucose có khối lượng mol 180,16 g/mol. Một kilôgam cho được bao nhiêu ethanol, ethene và polylactide?

Hãy đoán trước đã. Nhựa của một cái túi nhẹ đến thế. Có lẽ là một nửa?

*Ethanol*, theo @eq:cgr-to-ethanol: $2 \times 46{,}07/180{,}16 = 0{,}511$.

*Ethene*, theo @eq:cgr-to-ethene: $2 \times 28{,}05/180{,}16 = 0{,}311$.

*Polylactide.* Có những vi sinh vật làm ra hai phân tử lactic acid, C₃H₆O₃, từ một glucose, và không có gì ra đi. Khi các acid nối thành mạch, mỗi phân tử mất một phân tử nước. Mắt xích của mạch là C₃H₄O₂ với 72,06 g/mol: $2 \times 72{,}06/180{,}16 = 0{,}800$.

*Từ đường ăn.* Trong mía không có glucose mà có sucrose, C₁₂H₂₂O₁₁. Nó nhận một phân tử nước và cho hai phân tử đường sáu nguyên tử carbon. Vậy một sucrose cho bốn ethene:
$$ w = \frac{4 \times \qty{28.05}{}}{\qty{342.3}{}} = \qty{0.328}{}. $$
Một tấn ethene cần ít nhất $1/0{,}328 = 3{,}05$ t đường.

*Nhìn lại.* Cứ ba tấn thì hai tấn ra đi ở dạng carbon dioxide và nước. Riêng chất khí đã gần bằng nửa số glucose, 48,9 phần trăm. Không kĩ sư nào thay đổi được điều này. Họ chỉ có thể chọn một sản phẩm khác.
:::

::: figure fig:cgr-where-mass-goes {fig=t3-07-cgr-where-the-mass-goes width=1 interactive=cgr-where-the-mass-goes}
Một kilôgam glucose trên đường đến bốn sản phẩm. Trong sách, bạn thấy điểm cuối của mỗi con đường. Trên màn hình, bạn chọn sản phẩm và đi từng bước một.
:::

## Giữ lại oxygen {#sec:cgr-keep-oxygen}

::: figure fig:cgr-keep {fig=t3-07-keep-the-oxygen width=1}
Hai mạch từ cùng một loại đường. Polylactide đã giữ bốn trong sáu nguyên tử oxygen. Polyethylene đã bỏ cả sáu, và cùng với chúng là hai trong sáu nguyên tử carbon.
:::

Bây giờ bạn thấy một ý đã trở đi trở lại nhiều lần trong những năm gần đây. Nếu đường có oxygen bên trong thì hãy làm một thứ cũng có oxygen bên trong: một ester, một acid, một glycol. Khi ấy bạn không phải trả tiền cho quãng đường đến mép trái của tấm bản đồ. Polyethylene làm từ dầu mỏ thì mất ít, vì dầu mỏ đã ở sẵn mép trái. Từ đường thì đó là con đường dài nhất.

Đây không phải là định luật về điều gì là tốt. Một kilôgam nhựa này không làm được đúng việc của một kilôgam nhựa kia. Nếu một cái chai polylactide phải dày hơn thì phần được lợi nhỏ đi. Nhưng tấm bản đồ cho bạn biết ngay mong muốn nào là đắt.

## Những phân tử ở giữa {#sec:cgr-platforms}

Một nhà máy lọc dầu làm ra vài phân tử đơn giản từ dầu mỏ: ethene, propene, benzene. Gần như mọi loại nhựa bắt đầu từ một trong số đó. Một nhà máy bắt đầu từ đường có làm được như thế không?

::: definition def:cgr-platform-molecule (Phân tử nền) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Phân tử nền** là một phân tử nhỏ có thể làm ra từ một nguyên liệu sinh khối qua ít bước và với lượng lớn, và từ đó làm ra được nhiều sản phẩm khác.
:::

::: figure fig:cgr-platforms {fig=t3-07-platforms width=1}
Một phân tử ở giữa và các sản phẩm quanh nó. Ethanol dẫn đến thế giới cũ của ethene. Lactic acid dẫn đến những thứ đã giữ lại oxygen của mình.
:::

Năm 2004, bộ năng lượng của Hoa Kỳ lập một danh sách mười hai phân tử như thế [@wikipedialevulinic2026]. Phần lớn có nhóm acid hoặc nhóm alcohol ở cả hai đầu, và tất cả đều giữ lại một phần oxygen của mình. Danh sách thì cũng chỉ là danh sách. Một phân tử thành phân tử nền khi có người xây một nhà máy lớn cho nó. Với ethanol, điều đó đã xảy ra, và từ năm 2010 người ta làm polyethylene từ mía ở quy mô lớn [@siracusa2020].

::: figure fig:cgr-check-yield {fig=t3-07-check-best-yield width=1}
Ba sản phẩm có thể làm từ glucose, với công thức của chúng. Chỉ carbon dioxide và nước ra đi.
:::

::: check chk:cgr-yield
1. Hãy xếp ba sản phẩm của @fig:cgr-check-yield theo hiệu suất tốt nhất từ một kilôgam glucose. Số phân tử ghi trong hình.
2. Trong sản phẩm nào không mất nguyên tử carbon nào?
3. Một nhà máy đạt 90 phần trăm của hiệu suất tốt nhất cho ethene. Để có một tấn, nó lấy bao nhiêu glucose?
4. "Quy trình của chúng tôi biến 60 phần trăm lượng đường thành ethanol." Bạn trả lời gì?
:::
