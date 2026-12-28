---
title: Một acid trong vài nanô giây
source: content/P9-photochemistry/08-excited-molecules-are-new-molecules/01-an-acid-for-nanoseconds.md
source_hash: 5d0feb1f
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy bắt đầu với một phân tử nhỏ hơn. 2-Naphthol là hai vòng carbon có chung một cạnh, với một nhóm OH gắn vào. Trong nước, nhóm OH có thể cho proton của mình đi, như mọi acid:

$$ \ce{ArOH + H2O <=> ArO- + H3O+} . $$

Ar thay cho hai cái vòng. Hằng số acid là của một acid yếu, p$K_\mathrm{a}$ = 9,5 [@hurley2021]. Trong nước có pH 6, chỉ 3 trong 10 000 phân tử đã mất proton.

## Một phân tử, hai màu phát sáng {#sec:nap-two-glows}

Cả hai dạng đều nhận ánh sáng tử ngoại, và cả hai đều phát sáng. Nhưng chúng làm việc ấy ở những bước sóng khác nhau. Chính điều này làm 2-naphthol có ích đến thế: *màu của sự phát sáng cho biết dạng nào có mặt lúc ánh sáng đi ra.*

| 2-Naphthol | nhận nhiều ánh sáng nhất ở | phát sáng mạnh nhất ở |
| --- | --- | --- |
| acid, ArOH | 329 nm | 360 nm |
| base của nó, ArO⁻ | 350 nm | 425 nm |

Bốn con số này lấy từ một bài tổng quan [@hurley2021]. Sự phát sáng của acid nằm trong vùng tử ngoại gần, nơi không ai nhìn thấy. Sự phát sáng của base có màu tím.

*Đèn tử ngoại và laser làm hại mắt và da trước khi người ta kịp nhận ra. Trong chương này chúng thuộc về những người khác, trong những căn phòng có tấm chắn và với người đã được đào tạo, còn bạn làm việc với các con số của họ.*

::: figure fig:nap-three-views {fig=p9-08-three-views-photoacid width=1}
2-Naphthol qua ba góc nhìn: một cốc đựng dung dịch, một phân tử vừa nhận một photon và đứng bên cạnh nước, và hai tấm bản đồ của acid và của base của nó. Base có những mũi tên ngắn hơn.
:::

Bây giờ hãy hình dung thí nghiệm đã làm người ta ngạc nhiên. Một dung dịch ở pH 6. Một ngọn đèn chiếu ánh sáng 329 nm vào đó. Ánh sáng này đến với acid, vì hầu như không có gì khác. Nếu phân tử kích thích là phân tử cũ có thêm năng lượng thì chỉ acid phát sáng được, ở 360 nm. Nhưng sự phát sáng ở 425 nm cũng xuất hiện. Một số phân tử đã nhận ánh sáng khi là acid và trả nó lại khi là base.

Proton đã rời đi *trong lúc phân tử đang bị kích thích*. Gần một trăm năm trước, Weber là người đầu tiên thấy rằng một phân tử trở thành một acid khác trong ánh sáng, và về sau Theodor Förster đã giải thích điều ấy [@yucknovsky2025]. Bạn sẽ đi con đường của Förster ở mục sau.

::: definition def:nap-photoacid (Acid quang) {lean="none: một định nghĩa, không có gì để chứng minh"}
Một **acid quang** (*photoacid*) là một acid trở nên mạnh hơn nhiều khi nhận một photon. Hằng số acid của dạng kích thích có thêm một dấu sao: $K_\mathrm{a}^*$, và p$K_\mathrm{a}^*$ < p$K_\mathrm{a}$.
:::

Từ này còn một nghĩa thứ hai. Trong việc làm chip, acid quang thường là một chất *vỡ ra* trong ánh sáng và để lại một acid, không trở về nữa. Cuốn sách này nói về loại thứ nhất, loại có quay về.

Với 2-naphthol, phân tử kích thích có p$K_\mathrm{a}^*$ = 2,8 [@hurley2021]. Một bài tổng quan khác viết 3,3 [@sulzner2025]. Bạn sẽ sớm thấy vì sao những con số như thế không khớp nhau đến chữ số cuối cùng.

::: example ex:nap-naphthol (Mạnh hơn bao nhiêu?)
*Câu hỏi.* 2-Naphthol đi từ p$K_\mathrm{a}$ = 9,5 xuống 2,8. Acid mạnh lên bao nhiêu lần? Đó là bao nhiêu năng lượng? Và phần nào *sẽ* mất proton ở pH 6 nếu các phân tử kích thích có bao nhiêu thời gian cũng được?

*Đoán trước đã.* Chênh lệch là 6,7 đơn vị, và mỗi đơn vị là một thừa số mười. Vậy thừa số nằm giữa một triệu và mười triệu.

*Tính.* Thừa số là $10^{9{,}5 - 2{,}8} = 10^{6{,}7} = 5{,}0 \times 10^{6}$. Một đơn vị p$K_\mathrm{a}$ đáng giá $RT\ln 10$ = 5,708 kJ/mol ở 25 °C, nên sự thay đổi là $6{,}7 \times 5{,}708$ = 38 kJ/mol. Để có các phần, hãy lấy @eq:buf-ratio. Trong tối
$$ \frac{[\ce{ArO-}]}{[\ce{ArOH}]} = 10^{6 - \qty{9.5}{}} = \qty{3.2}{} \times 10^{-4}, $$
tức 0,03 phần trăm. Trong ánh sáng, nó là $10^{6 - 2{,}8} = 1600$, tức 99,9 phần trăm.

*Nhìn lại.* Một acid với 2,8 mạnh bằng các acid chua trong bếp, hoặc hơn một chút. Và 38 kJ/mol là một phần nhỏ của thứ mà photon đem đến: ở 329 nm, đó là 364 kJ cho một mol.
:::

Hãy nhìn lại dòng cuối. Photon đem đến 364, còn acid mạnh lên một lượng ứng với 38. Phần còn lại ở đâu? Nó vẫn ở trong phân tử, cho đến khi nó đi ra thành ánh sáng hoặc đi vào nước thành nhiệt. Proton rời một *acid kích thích*, và thứ ở lại là một *base kích thích*. Cả hai đều ở trên cao.

## Photon đã dời thứ gì {#sec:nap-what-moved}

Vì sao proton rời đi? Hãy nhìn nguyên tử oxygen. Trong tối, một cặp electron của nó ngả một chút vào các vòng, như ở phenol (@sec:whe-phenol). Khi một photon nâng một electron lên, đám mây có một hình khác. Ở hình này, trên oxygen có ít mây hơn, và ở ngoài các vòng có nhiều mây hơn. Các phép tính cho 2-naphthol cho thấy điều đó: mật độ electron dời ra xa nhóm OH [@hurley2021].

::: figure fig:nap-charge {fig=p9-08-where-the-charge-goes width=1}
Những chỗ đám mây của 2-naphthol dày lên và những chỗ nó mỏng đi sau photon. Đây là một hình vẽ, không phải một phép tính. Oxygen đã mất một phần đám mây của mình, và nó giữ proton lỏng hơn.
:::

Một oxygen có ít mây hơn thì giữ proton kém hơn. Và nếu proton rời đi, điện tích ở lại có thể trải ra trên các vòng, nơi phân tử kích thích có chỗ cho nó. Cả hai điều đều giúp. Bạn đã biết lí do thứ hai từ hoá học trong tối: một base là yếu khi điện tích của nó có chỗ để trải ra.

Vậy độ mạnh của một acid không được viết trong công thức. Nó được viết trong đám mây, và ánh sáng thay đổi đám mây.

## Không nóng hơn mà là khác đi {#sec:nap-not-hotter}

Có một cách nghĩ về ánh sáng nghe thì đúng mà dẫn ta đi lạc. *Ánh sáng là năng lượng. Nhiệt là năng lượng. Vậy một phân tử kích thích là một phân tử nóng.* Hãy thử điều đó bằng các con số.

Giả sử photon chỉ làm phân tử nóng lên. Phân tử tối giữ chặt proton của mình: ở 25 °C, bước ấy tốn $9{,}5 \times 5{,}708$ = 54 kJ/mol. Một phân tử nóng sẽ lắc liên kết OH của mình mạnh hơn. Nó sẽ ném proton ra thường xuyên hơn một chút, và cũng nhận lại thường xuyên hơn một chút. Nó vẫn là một acid yếu, chỉ vội vàng hơn. Và trong khoảng mười picô giây, các phân tử bên cạnh trong chất lỏng đã lấy hết nhiệt đi (@sec:jab-stairs), rất lâu trước khi ánh sáng đi ra.

Người ta không thấy như thế. Phân tử kích thích nằm ở bậc thấp nhất của S₁, mát như nước quanh nó, và nó là một acid *mạnh*.

::: figure fig:nap-not-hotter {fig=p9-08-not-hotter-but-other width=1}
Một phân tử nóng ở bên trái và một phân tử kích thích ở bên phải. Phân tử nóng có đám mây cũ và rung lắc. Phân tử kích thích thì yên và có một đám mây mới.
:::

*Nhiệt thay đổi việc xảy ra thường đến đâu. Ánh sáng thay đổi chính cái gì đang ở đó.* Nhiệt cho cùng một phân tử nhiều cú đẩy hơn, và phân tử đến cùng những chỗ cũ sớm hơn. Ánh sáng đặt một phân tử khác vào chỗ ấy, trong một lúc, với những đối tác khác. Nếu nóng mãi lên, 2-naphthol sẽ vỡ ra từng mảnh trước khi trở thành một acid mạnh.

::: misconception mis:nap-hot (Phân tử kích thích là phân tử nóng)
*Vì sao người ta nghĩ vậy.* Cả hai có nhiều năng lượng hơn phân tử lúc trước, và cuối cùng thì năng lượng của phần lớn photon đúng là trở thành nhiệt.

*Sai ở đâu* (@sec:nap-not-hotter). Năng lượng của nhiệt nằm trong chuyển động của các nguyên tử. Năng lượng của một phân tử kích thích nằm trong đám mây của nó, còn các nguyên tử có thể yên. Hai bên có hằng số acid khác nhau, thế khác nhau và đối tác khác nhau.

*Một phép thử.* Hãy đòi một điều mà nhiệt không làm được. Nhiệt dời p$K_\mathrm{a}$ đi một bước nhỏ cho mỗi mười độ. Một photon dời nó đi bảy đơn vị, trong một chất lỏng vẫn ở 25 °C.
:::

::: figure fig:nap-error-hot {fig=p9-08-error-a-hot-molecule width=1}
Hai câu về cùng một phân tử, và mỗi câu làm bạn dự đoán điều gì.
:::

## Kéo con trượt pH {#sec:nap-slide}

Ở pH nào bạn sẽ thấy màu nào? Hãy nghĩ về hai hằng số như hai vạch trên thang pH. Trên 9,5 thì base đã có mặt trước khi ánh sáng đến, nên base phát sáng. Dưới 2,8 thì ngay cả acid kích thích cũng giữ proton, nên acid phát sáng. Giữa hai vạch, ánh sáng gặp một acid và có thể để lại một base.

::: figure fig:nap-two-glows {fig=p9-08-two-glows-of-naphthol width=1 interactive=two-glows-of-naphthol}
Dạng nào nhận ánh sáng và dạng nào cho ra ánh sáng, theo pH: một mô hình cho 2-naphthol, không phải một phép đo. Giữa hai vạch, câu trả lời tuỳ vào việc proton rời đi bao nhiêu lần trong một thời gian sống. Trên trang web, bạn thay đổi con số ấy và pH.
:::

Đường cong có một đoạn phẳng ở giữa, và độ cao của đoạn ấy không do các hằng số acid cho biết. Nó nói bao nhiêu phân tử kích thích mất proton *kịp lúc*. Hãy nhớ điều này cho đến mục 3.

::: check chk:nap-which-form-shone
@fig:nap-check-form cho thấy sự phát sáng của một acid quang tự nghĩ ra trong ba cái cốc. Acid phát sáng ở 400 nm và base ở 500 nm. Trong tối, p$K_\mathrm{a}$ là 8. Cả ba cốc nhận thứ ánh sáng mà chỉ acid nhận được.

1. Trong cốc nào, mọi phân tử kích thích đều giữ proton?
2. Trong cốc nào, phần lớn chúng mất proton, và bạn thấy điều gì cho biết việc ấy xảy ra sau photon?
3. Trong cốc C có cả hai dải. Hãy nêu hai lí do khác nhau có thể làm cuộc đua kết thúc ngang nhau đến thế.
:::

::: figure fig:nap-check-form {fig=p9-08-check-which-form-shone width=1}
Cho @chk:nap-which-form-shone. Các đường cong là tự nghĩ ra.
:::
