---
title: Biểu đồ
source: content/M1-polymer-chemistry/09-two-monomers-at-once/02-the-diagram.md
source_hash: cb762b9e
translator: agent:vi-2026-12
reviewed_by: ""
---

Ta muốn đoán trước những mạch đầu tiên từ hỗn hợp. Không phải một mạch với những tình cờ của nó, mà là trung bình của hàng triệu mạch. Muốn thế ta cần thêm một ý, và bạn đã gặp ý ấy: một sự cân đối.

## Ra bao nhiêu thì vào bấy nhiêu {#sec:cop-as-many}

Hãy chỉ nhìn các đầu mạch. Có đầu là A, có đầu là B. Một đầu A thành đầu B khi nó nhận một B. Một đầu B thành đầu A khi nó nhận một A. Bây giờ hãy cầm bút chì đi dọc một mạch đã xong và đánh dấu mỗi chỗ mà loại đơn vị thay đổi. Sau một lần đổi từ A sang B, lần đổi kế tiếp chỉ có thể là từ B sang A. Vậy hai kiểu đổi đến luân phiên. Trong một mạch dài, số lần đổi kiểu này bằng số lần đổi kiểu kia.

Ta chỉ cần có thế.

::: derivation der:cop-mayo-lewis (Từ hai loại đầu đến những mạch đầu tiên) {lean="none: sự cân đối của hai loại đầu là một phép gần đúng, còn phần đại số thì đã viết đầy đủ"}
*Ta giả thiết gì.* Chỉ đơn vị cuối cùng là đáng kể. Các mạch dài. Trong khi một mạch lớn lên, hỗn hợp không thay đổi.

*Đặt tên cho các số.* Trong một khoảng thời gian nào đó, các đầu A nhận $n_{11}$ đơn vị A và $n_{12}$ đơn vị B. Các đầu B nhận $n_{22}$ đơn vị B và $n_{21}$ đơn vị A.

*Các lần đổi đến luân phiên:*
$$ n_{12} = n_{21} . $$

*Mỗi đầu chia theo hằng số nhân với lượng:*
$$ \frac{n_{11}}{n_{12}} = r_1 \frac{f_1}{f_2} , \qquad \frac{n_{22}}{n_{21}} = r_2 \frac{f_2}{f_1} . $$

*Đếm những gì đã vào mạch.* A đã vào $n_{11} + n_{21}$ lần và B đã vào $n_{22} + n_{12}$ lần. Chia cả hai cho $n_{12}$:
$$ \frac{\text{A trong mạch}}{\text{B trong mạch}} = \frac{1 + r_1 f_1/f_2}{1 + r_2 f_2/f_1} . $$ {#eq:cop-quotient}
:::

Hãy đọc @eq:cop-quotient như một câu văn. Ở trên có số 1, cho cái A đến với một đầu B, cộng với những A theo sau nó. Ở dưới có số 1, cho cái B đến với một đầu A, cộng với những B theo sau nó. Ta sẽ gặp lại hai tổng này ở @sec:cop-how-long, vì chúng chính là độ dài trung bình của các khúc.

Phần lớn sách viết theo phần thay vì theo thương. Phần của monomer 1 trong khúc mạch đang được tạo ra lúc này gọi là $F_1$.

::: law law:cop-mayo-lewis (Phương trình copolymer) {lean="none: một mô hình cho các phần đo được"}
Từ một hỗn hợp có phần $f_1$ của monomer 1, mạch lớn lên có phần
$$ F_1 = \frac{r_1 f_1^2 + f_1 f_2}{r_1 f_1^2 + 2 f_1 f_2 + r_2 f_2^2} , \qquad f_2 = 1 - f_1 . $$ {#eq:cop-mayo-lewis}
Nó đúng cho các mạch dài, cho một hỗn hợp giữ nguyên trong khi mạch lớn lên, và khi chỉ đơn vị cuối cùng của mạch là đáng kể.
:::

Nó mang tên Frank Mayo và Frederick Lewis, hai người đã công bố nó năm 1944 [@mayolewis1944; @wikipediamayolewis2026]. Chữ f nhỏ cho hỗn hợp trong bình, chữ F lớn cho cái đã xong. Nếu bạn lẫn hai chữ ấy, cả chương sẽ lộn ngược.

::: example ex:cop-first-chains (Những mạch đầu tiên của trang mở đầu)
Lượng bằng nhau, vậy $f_1 = f_2 = 0{,}5$, với $r_1 = 4$ và $r_2 = 0{,}25$. Mọi bình phương đều là 0,25, và thừa số 0,25 triệt tiêu:
$$ F_1 = \frac{4 + 1}{4 + 2 + \qty{0.25}{}} = \frac{5}{\qty{6.25}{}} = \qty{0.80}{} . $$
Bốn A trong năm đơn vị. Đó là điều ta đã đọc từ hai tỉ số mà không cần phương trình.

*Bây giờ là một hỗn hợp có ít A,* $f_1 = 0{,}1$: ở trên $4 \times 0{,}01 + 0{,}09 = 0{,}13$, ở dưới $0{,}04 + 0{,}18 + 0{,}25 \times 0{,}81 = 0{,}4225$. Vậy $F_1 = 0{,}31$. Từ một A trong mười đi ra một mạch có gần một A trong ba.
:::

## Hình vuông {#sec:cop-square}

Một phương trình cho thấy mỗi lần một hỗn hợp. Một hình vẽ cho thấy tất cả. Hãy đặt hỗn hợp theo chiều sang phải và mạch theo chiều lên trên. Cả hai đi từ 0 đến 1, nên ta được một hình vuông.

::: figure fig:cop-the-diagonal {fig=m1-09-the-diagonal width=1}
Cách đọc biểu đồ. Bắt đầu từ hỗn hợp ở dưới, đi lên đến đường cong, rồi sang trái đến mạch. Đường cong là của cặp mô hình.
:::

Thứ đầu tiên cần tìm là đường chéo nét đứt. Trên đó mạch giống hệt hỗn hợp. Nếu $r_1 = r_2 = 1$ thì cả hai loại đầu nhận bất cứ cái gì đến, và đường cong *chính là* đường chéo. Mọi cặp khác đều rời khỏi nó. Trên đường chéo, mạch có nhiều monomer 1 hơn hỗn hợp; dưới đường chéo, mạch có ít hơn (@fig:cop-the-diagonal).

::: figure fig:cop-three-pairs {fig=m1-09-three-pairs width=1}
Ba cặp có thật. Các tỉ số là số đo, các đường cong được tính từ chúng bằng @law:cop-mayo-lewis.
:::

@fig:cop-three-pairs có ba cặp có thật, và chúng khác nhau hết mức mà ba cặp có thể khác nhau. Đây là các chất đứng sau chúng. Các mối nguy hiểm lấy từ hồ sơ của PubChem [@pubchem2026], các tỉ số lấy từ những bài báo nêu ở dưới.

- **Styrene.** Nó cháy được, gây kích ứng da và mắt, và làm hại các cơ quan trong cơ thể khi hít phải trong thời gian dài.
- **Methyl methacrylate.** Nó dễ bắt lửa, gây kích ứng da và đường thở, và có thể gây dị ứng da.
- **Dibutyl itaconate (đibutyl itaconat).** Đây là một ester (este) của itaconic acid (axit itaconic), và acid (axit) này đến từ sự lên men tinh bột [@gupta2025]. Chúng tôi chưa mở một hồ sơ nguy hiểm nào của nó, nên coi nó là hoá chất chỉ dành cho người đã qua đào tạo.
- **Maleic anhydride (anhiđrit maleic).** Nó gây bỏng nặng cho da và mắt, và bụi của nó có thể gây hen.

::: example ex:cop-styrene-mma (Styrene với methyl methacrylate)
Ở 80 °C cả hai tỉ số đều là 0,44 [@wakiuchi2026]. Mỗi đầu sẵn sàng với loại kia hơn chừng hai lần. Phương trình cho

| phần của styrene trong hỗn hợp | 0,10 | 0,25 | 0,50 | 0,75 | 0,90 |
| --- | ---: | ---: | ---: | ---: | ---: |
| phần của styrene trong mạch | 0,175 | 0,331 | 0,500 | 0,669 | 0,825 |

Đường cong ở gần đường chéo và cắt nó. Loại nào hiếm thì mạch có loại ấy nhiều hơn phần của nó một chút. Với phần lớn các đầu, monomer hiếm chính là "loại kia".
:::

::: example ex:cop-itaconate (Methyl methacrylate với một itaconate)
Ở 70 °C, các tỉ số là 3,53 cho methyl methacrylate và 0,38 cho dibutyl itaconate [@gupta2025].

| phần của methyl methacrylate trong hỗn hợp | 0,10 | 0,25 | 0,50 | 0,75 | 0,90 |
| --- | ---: | ---: | ---: | ---: | ---: |
| phần của nó trong mạch | 0,240 | 0,504 | 0,766 | 0,911 | 0,969 |

Ở đây *cả hai* loại đầu đều thích cùng một monomer hơn. Đường cong ở trên đường chéo suốt từ đầu đến cuối. Cặp mô hình 4 và 1/4 gần như là anh em sinh đôi của cặp có thật này.
:::

::: example ex:cop-alternate (Maleic anhydride với styrene)
Các tỉ số là 0,01 cho maleic anhydride và 0,02 cho styrene [@wikipediamayolewis2026]. Không đầu nào nhận loại của chính nó.

| phần của maleic anhydride trong hỗn hợp | 0,10 | 0,25 | 0,50 | 0,75 | 0,90 |
| --- | ---: | ---: | ---: | ---: | ---: |
| phần của nó trong mạch | 0,459 | 0,486 | 0,498 | 0,506 | 0,521 |

Bạn cho vào thế nào cũng được, mạch đi ra vẫn là nửa nọ nửa kia. Đường cong là một cao nguyên. Hỗn hợp gần như không có tiếng nói nào.
:::

## Các điểm có thật có nằm trên đó không? {#sec:cop-real-points}

::: figure fig:cop-points-of-one-paper {fig=m1-09-points-of-one-paper width=1}
Mười lần chạy với styrene và methyl methacrylate ở 90 °C, từ một bài báo năm 2026. Các điểm do chúng tôi tự tính từ bảng khối lượng của bài ấy. Mỗi điểm là trung bình của mọi mạch đã ra đời cho đến lúc 10 đến 34 phần trăm monomer phản ứng xong. Đường cong có hai tỉ số mà các tác giả đưa ra, và nó nói về những mạch đầu tiên.
:::

Một đường cong là một lời hứa. @fig:cop-points-of-one-paper là một cái nhìn vào sự thật [@wakiuchi2026]. Các tác giả cho hai chất lỏng chảy qua một ống ấm và thay đổi hỗn hợp trên đường đi, để các lần chạy ra nối tiếp nhau. Bảng của họ có khối lượng của những gì đi vào và những gì đi ra, và từ các khối lượng ấy chúng tôi tính ra các phần. Một lời cảnh báo: từ 10 đến 34 phần trăm lượng monomer đã phản ứng. Vậy một điểm là trung bình của mọi mạch cho đến lúc ấy, chứ không phải những mạch đầu tiên mà đường cong được vẽ cho.

Các điểm đi theo đường cong. Chúng cũng tản ra, vài phần trăm. Nếu bạn tìm cặp tốt nhất với mười điểm này và @eq:cop-mayo-lewis, bạn được 0,54 và 0,62. Nếu bạn tính cả việc hỗn hợp thay đổi trên đường đi (@sec:cop-goes-first), bạn được 0,51 và 0,59. Các tác giả cũng tính đến thay đổi này, nhưng họ dựng lại thêm nhiều điểm nữa từ phổ hồng ngoại, và họ được 0,485 và 0,418. Hãy nhớ điều này cho @sec:cop-large-error. Các điểm trông đẹp, vậy mà tỉ số thứ hai vẫn không giống nhau.

## Chỗ đường cong cắt đường chéo {#sec:cop-crossing}

Ở chỗ cắt đường chéo, mạch lấy từ hỗn hợp đúng những gì đang có ở đó. Khi ấy không có gì thay đổi, dù phản ứng chạy lâu đến đâu. Điểm này ở đâu?

::: derivation der:cop-azeotrope (Hỗn hợp giữ nguyên) {lean="none: ba dòng đại số"}
*Ta đòi hỏi* $F_1 = f_1$. Khi đó thương của các đơn vị trong mạch là thương trong hỗn hợp:
$$ \frac{1 + r_1 f_1/f_2}{1 + r_2 f_2/f_1} = \frac{f_1}{f_2} . $$

*Nhân cả hai vế* với tổng ở dưới. Vế phải là $\frac{f_1}{f_2} \left( 1 + r_2 \frac{f_2}{f_1} \right) = \frac{f_1}{f_2} + r_2$. Vậy
$$ 1 + r_1 \frac{f_1}{f_2} = \frac{f_1}{f_2} + r_2 , \qquad \frac{f_1}{f_2} = \frac{1 - r_2}{1 - r_1} . $$

*Viết thành phần:*
$$ f_1 = \frac{1 - r_2}{2 - r_1 - r_2} . $$ {#eq:cop-azeotrope}
:::

Hãy nhìn thương $(1 - r_2)/(1 - r_1)$. Các phần không thể âm. Vậy chỉ có chỗ cắt khi cả hai tỉ số đều dưới 1, hoặc cả hai đều trên 1. Với methyl methacrylate và itaconate, một số ở trên và một số ở dưới, nên không có chỗ cắt nào.

::: figure fig:cop-azeotrope {fig=m1-09-azeotrope width=1}
Một cặp mô hình có 0,2 và 0,6. Thương là $0{,}4/0{,}8 = 1/2$, một phần của loại thứ nhất cho hai phần của loại thứ hai, và như thế là một phần ba. Các mũi tên cho thấy hỗn hợp đi về đâu khi nó không bắt đầu ở đó.
:::

Còn nếu bạn không bắt đầu ở chỗ cắt? Hãy lấy @fig:cop-azeotrope, và bắt đầu chếch sang phải một chút. Ở đó đường cong nằm *dưới* đường chéo. Mạch lấy ít monomer 1 hơn phần của nó, nên monomer này ở lại càng lúc càng nhiều, và hỗn hợp đi sang phải, xa dần chỗ cắt. Ở phía bên kia, nó đi sang trái. Chỗ cắt là một sống núi chứ không phải một thung lũng. Một quả bóng chỉ nằm yên trên sống núi nếu bạn đặt nó vào thật đúng chỗ. (Khi cả hai tỉ số đều trên 1 thì các mũi tên quay ngược lại, và chỗ cắt là một thung lũng. Những cặp như thế ít gặp.)

## Bạn đã thấy đường cong này rồi {#sec:cop-seen-before}

::: figure fig:cop-like-a-boiling-diagram {fig=m1-09-like-a-boiling-diagram width=1}
Bên trái là hơi ở trên một hỗn hợp lí tưởng của hai chất lỏng, một chất có áp suất hơi gấp bốn lần chất kia. Bên phải là cặp mô hình của chúng ta. Đó là cùng một đường cong.
:::

Trong Tập P3, một hỗn hợp hai chất lỏng nằm dưới hơi của chính nó, và hơi thì giàu hơn về chất dễ bay hơi hơn (@law:mix-raoult). Hãy vẽ hơi theo chất lỏng, và bạn được phía bên trái của @fig:cop-like-a-boiling-diagram. Đường cong của chúng ta ở bên phải. Chúng không chỉ giống nhau. Với một chất lỏng có áp suất hơi gấp bốn lần, và với các tỉ số 4 và 1/4, hai công thức là một.

Chuyện còn đi xa hơn. Vài hỗn hợp chất lỏng sôi mà không thay đổi, vì hơi và chất lỏng giống nhau (@sec:mix-azeotrope). Một hỗn hợp như thế gọi là hỗn hợp đẳng phí, và các nhà hoá học polymer đã mượn từ ấy: chỗ cắt của chúng ta là **hỗn hợp đẳng phí,** và các mạch từ nó cũng gọi là mạch đẳng phí. Ở đây chẳng có gì sôi cả. Cái giống nhau là *phép tính*: có một thứ được lấy ra khỏi một hỗn hợp, và thứ được lấy ra không giống hỗn hợp.

::: check chk:cop-read-the-diagram
::: figure fig:cop-check-read-the-diagram {fig=m1-09-check-read-the-diagram width=1}
Một cặp mô hình có $r_1 = 2$ và $r_2 = 0{,}5$.
:::

1. Đọc từ @fig:cop-check-read-the-diagram: từ một hỗn hợp có 0,6 A, những mạch đầu tiên có phần A là bao nhiêu?
2. Kiểm tra bằng @eq:cop-quotient.
3. Có hỗn hợp nào không thay đổi không?
4. Hỗn hợp nào cho những mạch nửa nọ nửa kia?
:::
