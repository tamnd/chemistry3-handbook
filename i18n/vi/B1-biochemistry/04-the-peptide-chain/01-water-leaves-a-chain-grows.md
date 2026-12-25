---
title: Nước rời đi, chuỗi dài ra
source: content/B1-biochemistry/04-the-peptide-chain/01-water-leaves-a-chain-grows.md
source_hash: 9ce7b0b1
translator: agent:vi-2026-12
reviewed_by: ""
---

Một amino acid có một đầu dương và một đầu âm. Đặt hai amino acid thành một hàng, thì đầu âm của phân tử thứ nhất gặp đầu dương của phân tử thứ hai. Làm thế nào để hai phân tử ấy thành *một*?

## Mối nối {#sec:pep-link}

Hãy nhìn @fig:pep-join. Bên trái là glycine và alanine như chúng có trong nước. Nhóm $\ce{COO-}$ của glycine và nhóm $\ce{NH3+}$ của alanine có ba nguyên tử oxygen và hydrogen chắn đường: một O ở bên trái và hai H ở bên phải. Lấy chúng ra, thì chúng là một phân tử nước. Bây giờ carbon và nitơ đã rảnh để liên kết với nhau.

::: figure fig:pep-join {fig=b1-04-join-two width=1}
Hai amino acid thành một phân tử. Ba nguyên tử trong vòng khoanh rời đi dưới dạng nước. Hai điện tích ở giữa đã mất, còn hai điện tích ở hai đầu thì ở lại.
:::

Viết bằng kí hiệu thì là
$$ \ce{^+H3N-CH2-COO- + ^+H3N-CH(CH3)-COO- -> ^+H3N-CH2-CO-NH-CH(CH3)-COO- + H2O}. $$

Hãy đếm nguyên tử, như mọi khi. Glycine có 10, alanine có 13, và phân tử ở bên phải có 20. Ba nguyên tử nằm trong nước. Điện tích cũng khớp: hai ion lưỡng cực đi vào, một đi ra.

::: definition def:pep-peptide-bond (Liên kết peptide) {lean="none: một định nghĩa"}
**Liên kết peptide** là liên kết giữa C thuộc nhóm acid của một amino acid và N thuộc nhóm amino của amino acid tiếp theo. Trong các ngành hoá học khác, nhóm CO-NH quanh liên kết ấy tên là *amide*.
:::

Khuấy hai amino acid vào một cốc nước thì chuyện này có xảy ra không? Không. Chiều ngược lại mới là chiều xuống dốc: khi nước cắt một liên kết peptide, khoảng 8 đến 16 kJ/mol năng lượng Gibbs toả ra [@wikipediapeptidebond2026]. Vì thế tế bào phải trả giá cho từng mối nối, và nó trả ở một cỗ máy bạn đã gặp trong Chương 1, ribosome. Nó trả bằng cách nào là chuyện của Chương 14. Nhà hoá học chủ động nối như thế nào thì Tập O4 và O11 kể.

## Phần còn lại của một amino acid {#sec:pep-residue}

Trong chuỗi, một amino acid không còn nguyên vẹn. Nó đã mất một O ở bên này, hoặc một H ở bên kia, hoặc cả hai. Nó cần một cái tên mới.

::: definition def:pep-residue (Gốc amino acid và mạch chính) {lean="none: một định nghĩa"}
Phần còn lại của một amino acid ở trong chuỗi là **gốc amino acid**, gọi gọn là *gốc*. Dãy N, carbon α, C, rồi lại N, carbon α, C, là *mạch chính* của chuỗi. Các mạch bên chìa ra từ đó, sang trái và sang phải.
:::

@fig:pep-four có bốn gốc. Hãy lấy ngón tay đi theo nét sẫm từ trái sang phải. Vẫn ba nguyên tử ấy cứ lặp lại, dù mạch bên nào treo trên chúng. Vậy protein là một đường thẳng tẻ nhạt có đường viền thú vị.

::: figure fig:pep-four {fig=b1-04-field-chain-of-four width=1}
Bốn gốc trong một chuỗi, His-Glu-Lys-Ala, ở pH 7,4. Nét sẫm là mạch chính. Đầu amino ở bên trái, đầu acid ở bên phải.
:::

Mạch chính có chiều. Một đầu vẫn còn $\ce{NH3+}$, và đó là *đầu amino*. Sách cũng gọi là đầu N. Đầu kia vẫn còn $\ce{COO-}$, và đó là *đầu acid*, hay đầu C. Ai cũng viết và đếm một chuỗi từ đầu amino đến đầu acid, và tế bào cũng dựng chuỗi theo chiều ấy. Vì thế Gly-Ala và Ala-Gly là *hai phân tử khác nhau*. Xoay ngược tờ giấy lại thì phân tử này không biến thành phân tử kia.

Ở giữa chuỗi, mọi điện tích của phần chung đã mất. Chỉ còn hai đầu và các mạch bên. Vì thế điện tích của một protein tuỳ thuộc vào các mạch bên của nó, như bạn đã tính ở @sec:ami-add-shares.

Một chuỗi nặng bao nhiêu? Cộng các amino acid lại, rồi cứ mỗi mối nối thì bớt đi một phân tử nước. Với Gly-Ala, đó là $75{,}07 + 89{,}09 - 18{,}02 = 146{,}14$ g/mol. Với một chuỗi dài thì dùng các gốc dễ hơn, vì ngay từ đầu chúng đã nhẹ đi một phân tử nước. Một gốc trung bình có khoảng 110 g/mol, nên một chuỗi 300 gốc có khoảng 33 000 g/mol. Đó là protein trung bình của Chương 1.

## Có bao nhiêu chuỗi? {#sec:pep-count}

Ở mỗi chỗ của chuỗi có hai mươi lựa chọn. Lựa chọn ở chỗ thứ hai không tuỳ thuộc vào chỗ thứ nhất. Vì thế bạn nhân.

::: law law:pep-chain-count (Số chuỗi) {lean="none: đếm bằng phép nhân, kể trong bài"}
Một chuỗi $N$ gốc với hai mươi loại mạch bên có thể dựng theo
$$ 20^{N} $$ {#eq:pep-chain-count}
cách khác nhau. Hai đầu của chuỗi là khác nhau, nên một chuỗi và cũng những chữ cái ấy xếp từ cuối lên là hai chuỗi.
:::

::: example ex:pep-count-five (Năm, và bảy mươi sáu)
Có bao nhiêu chuỗi dài năm gốc? Có bao nhiêu chuỗi dài 76 gốc, bằng độ dài của *ubiquitin*, một protein nhỏ sẽ đi cùng chúng ta suốt chương này?

*Lời giải.* Với năm gốc, đó là $20^5 = 3{\,}200{\,}000$. Với 76 gốc, hãy lấy logarit: $76 \times \log_{10} 20 = 76 \times 1{,}3010 = 98{,}9$. Vậy $20^{76} = 10^{98{,}9}$, một số có 99 chữ số.

*Kiểm tra.* Lấy mỗi chuỗi năm gốc một phân tử thì được một nhúm $3{,}2 \times 10^{6}$ phân tử. Với 570 g/mol, nhúm ấy nặng $3 \times 10^{-15}$ g, và không ai nhìn thấy được. Lấy mỗi chuỗi 76 gốc một phân tử thì khối lượng là khoảng $10^{79}$ g. Trái Đất có $6 \times 10^{27}$ g.
:::

Đường trong @fig:pep-chains thẳng vì thang đo đi lên theo các luỹ thừa của mười. Thêm mỗi gốc thì con số lớn lên gấp hai mươi lần. Một tế bào dùng vài nghìn trong số những chuỗi ấy. Tất cả sinh vật cộng lại mới thử một phần nhỏ nhất của những gì có thể có, và phần còn lại chưa ai từng thấy.

::: figure fig:pep-chains {fig=b1-04-count-of-chains width=0.9}
Số chuỗi khác nhau theo độ dài của chuỗi. Mỗi nấc đi lên trên thang là một hệ số $10^{20}$. Tính từ @eq:pep-chain-count.
:::

::: check chk:water-leaves-a-chain-grows
1. Đọc chuỗi trong @fig:pep-check-read từ đầu amino của nó và viết ra bằng tên ngắn. Cẩn thận: chuỗi vẽ từ phải sang trái.
2. Bao nhiêu phân tử nước rời đi khi 76 amino acid thành một chuỗi?
3. Từ *một* glycine, *một* alanine và *một* serine, bạn dựng được bao nhiêu chuỗi khác nhau, nếu dùng cả ba?
4. Một chuỗi có các chữ cái GAG. Một người bạn lật nó lại và nói: "Bây giờ nó là chuỗi khác." Có đúng không?
:::

::: figure fig:pep-check-read {fig=b1-04-check-read-sequence width=0.95}
Cho câu kiểm tra 1. Một chuỗi bốn gốc ở pH 7,4.
:::
