---
title: Một cán cân nhỏ
source: content/B1-biochemistry/05-folding/03-a-small-balance.md
source_hash: 5364f5ce
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn đã viết ra một phỏng đoán: 40, 400 hay 4000 kJ cho một mol protein cuộn gấp. Nếu nghĩ đến một vật chắc, như một viên sỏi, hẳn bạn đã chọn số lớn. Bây giờ ta làm phép tính.

## Hai tổng lớn {#sec:fld-two-sums}

Điều gì *ủng hộ* hình cuộn gấp, và điều gì chống lại nó? Hãy lấy ribonuclease và đi hết danh sách cùng với @fig:fld-balance.

*Ủng hộ: bề mặt như dầu.* Bạn đã gặp quy tắc này ở Chương 2. Cứ mỗi nanômét vuông bề mặt như dầu rời khỏi nước thì được khoảng 10 kJ/mol [@bionumbershydrophobic2026]. Chúng tôi tính bề mặt của ribonuclease từ tinh thể của nó. Chuỗi mở sẽ để lộ khoảng 102 nm² carbon và lưu huỳnh ra nước, còn chuỗi cuộn gấp để lộ 33 nm². Vậy khoảng 69 nm² được giấu đi, tức khoảng 690 kJ/mol.

*Chống lại: sự tự do của chuỗi.* Một chuỗi mở xoay được ở hai chỗ trên mỗi gốc, và lúc nào cũng có hình mới. Chuỗi cuộn gấp chỉ có một hình. Giả sử mỗi gốc có khoảng mười vị trí khác nhau trong chuỗi mở và một vị trí trong chuỗi cuộn gấp. Khi đó sự cuộn gấp mất một lần mười cho mỗi gốc, và một lần mười đáng giá 5,7 kJ/mol. Với 124 gốc, đó là khoảng 710 kJ/mol.

Hãy nhìn hai con số. *Chúng gần bằng nhau.* Từ phép tính này, ta thậm chí không nói được số nào lớn hơn, vì cả hai đều là ước lượng thô. Phần còn lại là những gì sót lại của hai lượng lớn gần bằng nhau.

*Còn các liên kết hydrogen?* Một xoắn có rất nhiều, và mỗi liên kết đáng giá 6 đến 30 kJ/mol. Nhưng hãy đếm xem điều gì xảy ra. Trong chuỗi mở, các nhóm C=O và N-H cũng có liên kết hydrogen, với nước. Khi chuỗi cuộn gấp, chúng bỏ những liên kết ấy và tạo liên kết mới ở bên trong. Hiệu thì nhỏ, và mang dấu nào cũng có thể. Vậy các liên kết hydrogen không nói nhiều về việc chuỗi *có* cuộn gấp hay không. Chúng nói rất nhiều về việc nó cuộn gấp *ra sao*: một nhóm đã rời nước mà không tìm được bạn là một khoản lỗ, nên bên trong phải là xoắn và phiến.

::: figure fig:fld-balance {fig=b1-05-small-balance width=1}
Cán cân của ribonuclease ở 25 °C. Hai thanh dài là ước lượng thô của chúng tôi, mỗi thanh có thể sai một trăm kilôjun hoặc hơn. Thanh ngắn là số đo được.
:::

Phần còn lại đã được đo. Với ribonuclease ở 25 °C, nó khoảng *42 kJ/mol* (chúng tôi tính từ các số liệu nóng chảy [@klink2000]). Những bộ số liệu về nhiều protein cho cùng độ lớn, khoảng 40 kJ/mol [@manrubia2021]. Vậy câu trả lời gần nhất cho câu hỏi ở đầu chương là *40 kJ*. Nó lớn bằng hai hay ba liên kết hydrogen, cho một phân tử có khoảng 1900 nguyên tử.

## Bên trong như dầu {#sec:fld-inside}

Bạn không cần phải tin phép tính ấy. Nếu bề mặt như dầu thúc đẩy sự cuộn gấp thì các mạch bên như dầu phải ở *bên trong*, và điều đó ta đếm được.

::: example ex:fld-core (Ai ở giữa ubiquitin?)
Ubiquitin có 76 gốc. Ở 28 gốc trong đó, mạch bên như dầu, tức 37 phần trăm. Lấy tệp 1UBQ, tìm tâm của phân tử, và lập danh sách 17 mạch bên nằm gần tâm nhất [@vijaykumar1987]. Bao nhiêu trong số đó như dầu?

*Lời giải.* Từ tâm ra ngoài, danh sách là Leu 43, Leu 67, Val 26, Val 5, Ile 30, Lys 27, Leu 69, Leu 50, Gln 41, Ile 23, Leu 15, Ile 3, Leu 56, Val 17, Ile 61, Ile 13 và Ile 44. Chỉ lysine 27 và glutamine 41 là không như dầu. Vậy là 15 trên 17, tức 88 phần trăm.

*Kiểm tra.* Nếu các chỗ được bốc thăm, ta sẽ có khoảng $17 \times 0{,}37 = 6{,}3$ mạch bên như dầu. Khả năng bốc thăm được 15 hoặc hơn là khoảng một phần triệu.
:::

@fig:fld-inside cho thấy phần lõi này. Còn lysine 27? Mạch dài của nó như dầu cho đến tận nguyên tử cuối cùng. NH₃⁺ ở đầu mạch cách một nguyên tử oxygen của aspartate 52 có 2,9 Å, dấu cộng nằm cạnh dấu trừ. Một điện tích có thể ở bên trong, nếu ở đó có bạn của nó.

::: figure fig:fld-inside {fig=b1-05-oily-inside width=0.97 interactive=oily-inside}
Ubiquitin vẽ từ tệp 1UBQ. Lối đi của chuỗi màu xám. Các mạch bên như dầu gần tâm được vẽ thành những quả cầu màu vàng đất.
:::

## Lúc này có bao nhiêu chuỗi đang mở? {#sec:fld-share}

Một cán cân 42 kJ/mol không phải là số không, nhưng cũng chẳng nhiều. Với một ống nghiệm protein, nó nghĩa là gì? Cuộn gấp là một phản ứng như các phản ứng khác, có cân bằng:
$$ \text{mở} \rightleftharpoons \text{cuộn gấp}. $$

::: derivation der:fld-share (Từ cán cân đến phần đang mở) {lean="none: đại số với một hàm mũ"}
Gọi $K$ là hằng số cân bằng của sự cuộn gấp, vậy $K = [\text{cuộn gấp}]/[\text{mở}]$. Từ @eq:far-gibbs-constant ta có $K = e^{-\Delta G/RT}$, trong đó $\Delta G$ là năng lượng Gibbs của *sự cuộn gấp*. Với một protein bền, nó âm và $K$ lớn.

Phần đang mở là lượng mở chia cho tổng của cả hai. Hãy chia cả trên lẫn dưới cho lượng mở:
$$ f = \frac{[\text{mở}]}{[\text{mở}] + [\text{cuộn gấp}]} = \frac{1}{1 + K}. $$
:::

$$ f = \frac{1}{1 + e^{-\Delta G/RT}} $$ {#eq:fld-unfolded-share}

Công thức này đúng cho một protein chỉ có hai trạng thái, cuộn gấp và mở, không có gì ở giữa. Nhiều protein nhỏ cư xử như vậy. Với một protein bền, $\Delta G$ âm, nên số mũ dương và $f$ nhỏ.

::: example ex:fld-share (Các chuỗi mở ở 25 °C)
Ở 25 °C, bao nhiêu phần số chuỗi đang mở nếu cán cân là −20, −30 hay −40 kJ/mol?

*Lời giải.* Ở 25 °C, $RT = 2{,}479$ kJ/mol. Với −30 kJ/mol, số mũ là $30/2{,}479 = 12{,}1$, và $e^{12{,}1} = 1{,}8 \times 10^5$. Vậy $f = 5{,}5 \times 10^{-6}$: năm hay sáu chuỗi trong một triệu. Cũng theo cách ấy, −20 kJ/mol cho 310 trong một triệu, còn −40 kJ/mol cho một trong mười triệu.

*Kiểm tra.* Một lần mười là 5,7 kJ/mol. Từ 30 đến 40 kJ/mol có $10/5{,}7 = 1{,}75$ lần mười, tức là 57 lần. Và 5,5 trong một triệu chia cho 57 là 0,1 trong một triệu. Khớp.
:::

::: figure fig:fld-share-curve {fig=b1-05-share-against-stability width=0.97}
Phần số chuỗi đang mở ở 25 °C theo cán cân, tính bằng @eq:fld-unfolded-share. Mỗi vạch của lưới thấp hơn vạch ở trên một trăm lần. Chấm tròn là ribonuclease.
:::

Với ribonuclease ở 25 °C, phần ấy là một trên 27 triệu. Nghe như chẳng có gì. Nhưng một miligam của nó có $4 \times 10^{16}$ phân tử, nên hơn một tỉ phân tử đang mở *ngay lúc này*. Và không phải lúc nào cũng là những phân tử ấy. Phân tử nào cũng thỉnh thoảng mở ra, rồi cuộn gấp lại. Một protein cuộn gấp không phải là viên sỏi. Đó là một thứ cứ trở về mãi cùng một hình (@fig:fld-breathe).

::: figure fig:fld-breathe {fig=b1-05-two-states-breathe width=0.97}
Một nghìn phân tử của một protein yếu ở hai thời điểm (mô phỏng). Cán cân là −10 kJ/mol, nên trung bình có 17 phân tử đang mở. Ở thời điểm thứ hai, đó là những phân tử khác.
:::

## Nóng chảy {#sec:fld-melting}

Vì sao nhiệt mở protein ra? Sự cuộn gấp toả nhiệt, nên $\Delta H$ âm. Nó cũng lấy đi tự do, nên $\Delta S$ âm. Đây đúng là loại phản ứng ở câu đầu tiên của phần chuẩn bị: lạnh giúp nó, nóng chống lại nó. Trong $\Delta G = \Delta H - T\,\Delta S$, số hạng thứ hai lớn lên theo $T$, và ở một nhiệt độ nào đó hai số hạng bằng nhau.

Nhiệt độ này gọi là *nhiệt độ nóng chảy* $T_\mathrm{m}$ của protein. Ở đây không có gì hoá lỏng. Từ ấy có nghĩa là một nửa số chuỗi đang mở. Bây giờ hãy thay $\Delta S = \Delta H/T_\mathrm{m}$ vào công thức, như bạn đã làm ở @der:why-turning-temperature:

$$ \Delta G = \Delta H \left(1 - \frac{T}{T_\mathrm{m}}\right) $$ {#eq:fld-stability}

*Một lời về dấu.* $\Delta G$ và $\Delta H$ là của sự cuộn gấp, từ chuỗi mở đến chuỗi gấp, và cả hai đều âm với một protein bền. Còn máy thì đun nóng protein và đo lượng nhiệt mà *sự mở ra* thu vào. Lượng ấy có cùng độ lớn và mang dấu cộng. Sách và bài báo thường nêu số thứ hai, nên hãy nhìn kĩ hai lần.

*Và một lời về giới hạn.* Công thức coi $\Delta H$ là như nhau ở mọi nhiệt độ. Với protein, trên một khoảng rộng thì điều này sai, vì chuỗi mở cần nhiều nhiệt cho mỗi độ hơn chuỗi gấp. Hãy dùng công thức trong khoảng chừng mười độ quanh $T_\mathrm{m}$. Với ribonuclease ở 25 °C, thấp hơn $T_\mathrm{m}$ đến 37 độ, nó cho −52 kJ/mol thay vì −42.

::: example ex:fld-melt (Ribonuclease ở gần nhiệt độ nóng chảy của nó)
Ở pH 6, ribonuclease có $T_\mathrm{m} = 335$ K (62 °C), và sự mở ra thu vào 476 kJ/mol [@klink2000]. Bao nhiêu phần số chuỗi đang mở ở 325 K, 330 K và 340 K?

*Lời giải.* Với sự cuộn gấp, $\Delta H = -476$ kJ/mol. Ở 330 K,
$$ \Delta G = -476\left(1 - \tfrac{330}{335}\right) = -476 \times \qty{0.0149}{} = -\qty{7.1}{}\ \text{kJ/mol}. $$
Với $RT = 8{,}314 \times 330 = 2744$ J/mol, số mũ là 2,59, và $f = 1/(1 + 13{,}3) = 7{,}0$ phần trăm. Cũng theo cách ấy, 325 K cho −14,2 kJ/mol và 0,5 phần trăm, còn 340 K cho +7,1 kJ/mol và 92 phần trăm.

*Kiểm tra.* Ở 330 K và 340 K, cán cân có cùng độ lớn và ngược dấu. Vậy phần đang mở ở 340 K phải gần bằng phần cuộn gấp ở 330 K, tức 93 phần trăm. Đúng thế.
:::

Hãy xem đường cong dốc đến mức nào (@fig:fld-melt). Thấp hơn $T_\mathrm{m}$ mười độ, gần như chuỗi nào cũng cuộn gấp, và cao hơn mười độ, gần như chuỗi nào cũng mở. Một liên kết hydrogen riêng lẻ sẽ yếu đi từ từ trong khoảng hàng trăm độ. Protein thì nóng chảy trong một khoảng hẹp, vì mọi chỗ giữ của nó làm việc cùng nhau. Nếu một phần mở ra, phần còn lại mất láng giềng và cũng mở theo. $\Delta H$ lớn là dấu hiệu của điều đó: đấy là nhiệt của *cả* phân tử trong một bước.

::: figure fig:fld-melt {fig=b1-05-melting-curve width=0.97}
Đường cong nóng chảy của ribonuclease, tính theo ví dụ trên. Ở 335 K, một nửa số chuỗi đang mở. Từ 10 đến 90 phần trăm chỉ cách nhau khoảng 9 độ.
:::

Bây giờ hãy chơi với nó. Trong @fig:fld-slide, bạn thay đổi nhiệt và nhiệt độ nóng chảy. Trước khi kéo thứ gì, hãy đoán: $\Delta H$ lớn hơn có đẩy đường cong sang phải không, hay nó làm việc khác?

::: figure fig:fld-slide {fig=b1-05-slide-the-stability width=0.97 interactive=slide-the-stability}
Ba đường cong nóng chảy có cùng nhiệt độ nóng chảy và khác nhau về nhiệt: 200, 400 và 600 kJ/mol. Nhiệt càng lớn, đường cong càng dốc.
:::

Nhiệt lớn hơn làm đường cong dốc hơn và để điểm giữa của nó ở nguyên chỗ cũ. $T_\mathrm{m}$ cao hơn thì dời nó sang phải.

Vì sao protein lại yếu đến thế, khi cả tế bào sống nhờ chúng? Người ta vẫn tranh luận về điều này. Một câu trả lời là protein phải cử động thì mới làm được việc, và một protein cứng đờ thì không thể. Câu trả lời khác là một phép đếm. Trong mọi trình tự có thể có, số trình tự cho một protein yếu nhiều hơn hẳn số trình tự cho một protein chắc. Những thay đổi ngẫu nhiên trong các chữ cái dẫn đến đống lớn hơn, và chọn lọc chỉ chặn chúng ở chỗ protein hỏng việc [@manrubia2021]. Vậy một protein sẽ vừa đủ chắc, và hầu như không hơn.

::: figure fig:fld-check-climate {fig=b1-05-check-warm-climate width=0.97}
Cho câu kiểm tra 1. Các đường cong nóng chảy của cùng một protein lấy từ hai sinh vật (tính từ những số tự đặt ra). Một sống trong nước biển lạnh, một sống trong suối nước nóng.
:::

::: check chk:a-small-balance
1. Đường cong nào ở @fig:fld-check-climate là của sinh vật trong suối nước nóng? Ở 60 °C, bao nhiêu phần số chuỗi của protein kia đang mở?
2. Một thay đổi ở một gốc làm cán cân yếu đi, từ −30 thành −24 kJ/mol. Phần đang mở tăng lên mấy lần?
3. Có người nói: "Protein giữ được hình là nhờ các liên kết hydrogen, ở nơi không còn nước." Ở đây điều gì đúng, và còn thiếu điều gì?
4. Vì sao đường cong nóng chảy của một protein lại dốc đến thế?
:::
