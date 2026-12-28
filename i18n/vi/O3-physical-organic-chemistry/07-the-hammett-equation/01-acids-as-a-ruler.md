---
title: Lấy acid làm thước
source: content/O3-physical-organic-chemistry/07-the-hammett-equation/01-acids-as-a-ruler.md
source_hash: b8c0cc79
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn muốn đo sức kéo của một vị khách. Cách thẳng nhất là nhìn các electron xem chúng đi đâu. Không ai đọc được điều đó từ một phân tử trong bình. Vậy hãy lấy một phản ứng cảm nhận được sức kéo ấy, để nó chạy đến cân bằng, rồi dùng cân bằng làm thang đo. Hammett chọn phản ứng đơn giản nhất mà ông tìm được: một acid cho nước một proton.

## Mười acid {#sec:ham-ten-acids}

*Benzoic acid* là một cái vòng mang nhóm COOH. Một phần nhỏ của nó cho nước proton, và để lại một ion mang dấu trừ. Bây giờ hãy đặt một vị khách lên vòng. Nếu khách kéo electron, nó giúp mang dấu trừ ấy, và acid mạnh hơn. Nếu khách đẩy electron, acid yếu hơn. Độ mạnh của acid là con số mà người ta đã đo rất nhiều lần, và đo rất cẩn thận. Vì thế nó là một cái thước tốt.

Đây là hằng số của mười acid như thế, mỗi acid có một vị khách, và của acid thường, trong nước ở 25 °C [@roberts1977]. Các số này nhỏ, nên bảng ghi chúng sau khi nhân với $10^5$.

| Khách | $10^5 K_\mathrm{a}$, khách ở *meta* | $10^5 K_\mathrm{a}$, khách ở *para* |
| ------ | ------- | ------- |
| không có | 6,27 | 6,27 |
| $\ce{OCH3}$ | 8,17 | 3,38 |
| $\ce{CH3}$ | 5,35 | 4,24 |
| $\ce{F}$ | 13,6 | 7,22 |
| $\ce{Cl}$ | 14,8 | 10,5 |
| $\ce{NO2}$ | 32,1 | 37,0 |

Acid mạnh nhất trong bảng mạnh gấp mười một lần acid yếu nhất. Tất cả đều là acid yếu, và tất cả làm cùng một việc. Các vị khách chỉ quyết định làm nhiều hay ít.

::: figure fig:ham-ten-acids {fig=o3-07-ten-acids-in-order width=1}
Các acid của bảng trên một đường. Ở đâu cũng vậy, cùng một khoảng cách là cùng một số lần. Vạch cao là chính benzoic acid.
:::

@fig:ham-ten-acids xếp chúng lên một đường. Hãy nhìn nhóm methoxy, $\ce{OCH3}$. Ở chỗ *meta* nó làm acid mạnh hơn, còn ở chỗ *para* nó làm acid yếu đi. Cùng một vị khách, ngồi ghế này thì kéo, ngồi ghế bên cạnh thì đẩy. Ta sẽ trở lại chuyện này.

## Một con số cho mỗi vị khách {#sec:ham-sigma}

Mạnh lên năm lần và yếu đi năm lần phải được tính ngang nhau. Vậy ta lấy logarit, như mọi khi điều quan trọng là số lần.

::: definition def:ham-sigma (Hằng số nhóm thế) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Hằng số nhóm thế** σ của một vị khách là
$$\sigma = \lg\frac{K_\mathrm{a}(\text{benzoic acid có khách})}{K_\mathrm{a}(\text{benzoic acid})},$$ {#eq:ham-sigma}
đo trong nước ở 25 °C. Nó có một giá trị cho chỗ *meta*, $\sigma_m$, và một giá trị khác cho chỗ *para*, $\sigma_p$. Hydrogen có $\sigma = 0$.
:::

Vị khách kéo electron có σ dương. Vị khách đẩy electron có σ âm. Dấu ở đây là dấu của *độ mạnh acid*, nên hãy nhớ câu "cộng nghĩa là acid mạnh hơn", và bạn sẽ không nhầm.

Trong bộ sách này, chữ σ còn hai việc khác. Nó là tên của một loại liên kết, và ở Tập F3 nó là độ phân tán của một bộ số đo. Trong chương này nó luôn là con số của một vị khách. Sai số thì được viết với dấu ±.

::: example ex:ham-sigma-nitro
**Nhóm nitro.** *Benzoic acid có $10^5 K_\mathrm{a} = 6{,}27$, còn 4-nitrobenzoic acid có 37,0. $\sigma_p$ của nhóm nitro bằng bao nhiêu? Tính ra năng lượng thì tác dụng này lớn đến đâu?*

*Lời giải.* $\sigma_p = \lg(37{,}0/6{,}27) = \lg 5{,}90 = 0{,}77$. Ở 25 °C, một đơn vị của logarit ứng với $RT\ln 10 = 5{,}71$ kJ/mol, nên dấu trừ của acid nằm thấp hơn so với khi không có khách, và khoảng cách là $0{,}77 \times 5{,}71 = 4{,}4$ kJ/mol.

*Kiểm tra.* Nhóm nitro kéo, nên dấu phải là cộng. Còn 4,4 kJ/mol là khoảng một phần năm của một liên kết hydrogen trong nước. Những năng lượng nhỏ như thế làm một cân bằng dời đi sáu lần.
:::

Bảng trong các sách giáo khoa có nhiều khách hơn bảng của ta, và số trong đó có thể khác số của bạn 0,01, vì người ta đã đo lại các acid hoặc lấy trung bình. Bảng dưới đây lấy từ cùng cuốn sách với các acid [@roberts1977]. Với bromine, các con số lấy từ một bài viết chung, bài ấy dẫn chúng từ bài báo của Hammett năm 1937 [@wikipediahammett2026]. Chúng tôi chưa thấy bài báo ấy. Nhưng một danh sách acid hiện đại cho p$K_\mathrm{a}$ của benzoic acid là 4,204, của hai bromo acid là 3,813 và 3,963 [@iupac2026], và từ đó bạn được +0,39 và +0,24. Với nhóm cyano, $\ce{CN}$, chúng tôi tính σ từ ba acid ở 30 °C trong cùng cuốn sách: $10^5 K_\mathrm{a}$ là 6,76 khi không có khách, 25,1 khi cyano ở *meta* và 28,2 khi cyano ở *para* [@roberts1977].

| Khách | $\sigma_m$ | $\sigma_p$ | Khách | $\sigma_m$ | $\sigma_p$ |
| ------ | ---- | ---- | ------ | ---- | ---- |
| $\ce{NH2}$ | −0,16 | −0,66 | $\ce{F}$ | +0,34 | +0,06 |
| $\ce{OH}$ | +0,12 | −0,37 | $\ce{Cl}$ | +0,37 | +0,23 |
| $\ce{OCH3}$ | +0,12 | −0,27 | $\ce{Br}$ | +0,39 | +0,23 |
| $\ce{CH3}$ | −0,07 | −0,17 | $\ce{COCH3}$ | +0,38 | +0,50 |
| $\ce{Si(CH3)3}$ | −0,04 | −0,07 | $\ce{CF3}$ | +0,43 | +0,54 |
| $\ce{H}$ | 0 | 0 | $\ce{NO2}$ | +0,71 | +0,78 |
| $\ce{CN}$ | +0,57 | +0,62 | | | |

::: figure fig:ham-sigma-ruler {fig=o3-07-sigma-ruler width=1}
Cái thước. Khách ở *meta* đứng phía trên đường, khách ở *para* đứng phía dưới. Một nét mảnh dẫn từ mỗi vị khách đến chỗ của nó.
:::

## Cùng một vị khách trên hai chiếc ghế {#sec:ham-two-chairs}

Nhìn một lần vào @fig:ham-sigma-ruler là thấy: nhiều vị khách có hai chỗ nằm cách xa nhau. Hai chỗ của methoxy thậm chí nằm ở hai phía của số 0. Làm sao một nhóm có thể kéo từ *meta* mà lại đẩy từ *para*?

::: figure fig:ham-meta-para {fig=o3-07-why-meta-and-para-differ width=1}
Hai con đường từ một vị khách đến nhóm acid. Phía trên là sức kéo dọc theo các liên kết và xuyên qua khoảng không: nó tác dụng từ cả hai chỗ. Phía dưới, một cặp electron của nguyên tử oxygen lan ra vòng: nó làm các nguyên tử carbon *ortho* và *para* so với khách giàu thêm, còn các nguyên tử *meta* thì không.
:::

Có hai con đường (@fig:ham-meta-para).

1. **Sức kéo dọc theo các liên kết và xuyên qua khoảng không.** Oxygen giữ electron chặt hơn carbon. Vậy nguyên tử carbon cạnh nó hơi nghèo đi, và nguyên tử kế tiếp cũng nghèo đi, nhưng ít hơn. Đó là hiệu ứng cảm ứng (@def:whe-inductive-effect). Một phần của sức kéo thậm chí không đi theo liên kết. Vị khách là một lưỡng cực nhỏ, và trường của nó đi thẳng qua khoảng không đến nhóm acid. Con đường này mở từ cả hai chỗ, và từ *meta* thì nó ngắn hơn một chút.
2. **Sự lan ra vòng.** Nguyên tử oxygen của nhóm methoxy có những cặp electron đứng cạnh đám mây π của vòng. Một cặp có thể đi vào vòng. Khi bạn vẽ các mũi tên, dấu trừ rơi vào các nguyên tử carbon *ortho* và *para* so với khách, và không bao giờ rơi vào các nguyên tử *meta*. Vậy con đường này chỉ kết thúc cạnh nhóm COOH khi khách ngồi ở *para*.

Methoxy kéo theo con đường thứ nhất và đẩy theo con đường thứ hai. Từ chỗ *meta*, bạn thấy sức kéo: +0,12. Từ chỗ *para*, bạn thấy tổng của cả hai, và sức đẩy thắng: −0,27. Fluorine cũng là câu chuyện ấy, nhưng nặng nhẹ khác đi. Nó kéo nhiều hơn, đẩy ít hơn, và ở *para* hai thứ gần như triệt tiêu nhau: +0,06. Nhóm nitro thì kéo theo cả hai con đường.

Làm sao ta biết con đường thứ nhất vẫn có đó khi không có vòng? Người ta đã thử. Họ lấy những acid và ester trong đó cái vòng được thay bằng một cái khung cứng không có đám mây π. Khách ngồi ở đầu này, nhóm acid ở đầu kia. Sức kéo vẫn đến nơi, và nó lớn gần bằng khi đi qua một cái vòng [@wikipediahammett2026]. Vậy với một vị khách kéo electron, đám mây π không phải con đường chính. Chưa có một mô hình gọn gàng nào giải thích được từng con số. Với chương này, chỉ cần khách có một con số, và đã có người đo nó.

## Vị khách ngồi ngay bên cạnh {#sec:ham-next-door}

Còn *ortho*, chỗ ngay cạnh nhóm acid, thì sao? Đo acid ấy thì dễ. Nhưng bây giờ khách đứng gần đến mức nó xô nhóm COOH ra khỏi mặt phẳng của vòng, chắn lối của các phân tử nước, hoặc giữ proton bằng một liên kết hydrogen của riêng nó.

::: figure fig:ham-no-ortho {fig=o3-07-no-sigma-for-ortho width=1}
Ba lần cùng một vị khách, nhóm nitro, vẽ với cỡ thật của các nguyên tử. Ở *para* và *meta* nó không với tới. Ở *ortho* nó chạm vào nhóm acid.
:::

Những chuyện ấy không dính gì đến các electron của vòng, và trong một phản ứng khác chúng nặng nhẹ khác đi. Vì thế khách ở *ortho* không được phát σ. Đó không phải một lỗ hổng của bảng. Chính nhờ vậy mà bảng có ích: mỗi con số trong đó nói về electron, và hầu như không nói về gì khác. Trong phần bài tập, bạn sẽ gặp bốn ester *ortho* và thấy chuyện gì xảy ra khi có người quên điều này (@exr:ham-ortho-leaves).

::: figure fig:ham-check-sign {fig=o3-07-check-sign-of-sigma width=1}
Bốn vị khách cho @chk:ham-signs. Những con số nào là dương?
:::

::: check chk:ham-signs
1. Hãy cho biết dấu của σ với mỗi vị khách trong @fig:ham-check-sign, không nhìn vào bảng.
2. Nhóm trimethylammonium, $\ce{N(CH3)3^+}$, có $\sigma_m = +0{,}88$ và $\sigma_p = +0{,}82$. Vì sao số ở *meta* lớn hơn, trong khi với nhóm nitro thì số ở *para* lớn hơn?
3. Một acid có khách có p$K_\mathrm{a}$ là 4,50, còn benzoic acid có 4,20. σ của vị khách ấy bằng bao nhiêu?
4. Có người đo lại mười acid ấy trong một hỗn hợp nước và alcohol. Ông thấy acid mạnh nhất bây giờ mạnh gấp hai mươi lần acid yếu nhất, chứ không phải mười một lần. σ có thay đổi không?
:::
