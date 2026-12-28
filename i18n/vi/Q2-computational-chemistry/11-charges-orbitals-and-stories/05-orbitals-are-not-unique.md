---
title: Orbital không phải chỉ có một bộ
source: content/Q2-computational-chemistry/11-charges-orbitals-and-stories/05-orbitals-are-not-unique.md
source_hash: "b00d250c"
translator: agent:vi-2026-12
reviewed_by: ""
---

Cho đến giờ chúng ta cắt một đám mây thành các nguyên tử. Một chương trình còn cắt nó theo cách khác, thành các orbital. Nó in ra hình của chúng với các thuỳ hai màu, và bên cạnh mỗi hình là một năng lượng. Những thứ này thuộc về các con số của tự nhiên, hay thuộc về các con số đi kèm một quy tắc?

## Cũng là nước ấy, hai lần {#sec:chg-same-water}

@fig:chg-levels có bốn orbital ngoài của nước như chương trình tìm ra. Mỗi orbital trải ra trên cả phân tử. Trong hàng này không có liên kết O-H nào, cũng không có đôi tai thỏ nào.

::: figure fig:chg-levels {fig=q2-11-levels-of-water width=1}
Bốn orbital ngoài đã đầy của nước bằng Hartree-Fock/STO-3G, với các mức của chúng tính bằng eV. Hai màu là hai dấu của hàm.
:::

::: figure fig:chg-pairs {fig=q2-11-same-pairs-other-picture width=1}
Cũng tám electron ấy sau một phép xoay các orbital: hai liên kết và hai cặp electron riêng. Hartree-Fock/STO-3G, xoay theo quy tắc Boys.
:::

Bây giờ hãy nhìn @fig:chg-pairs. Nó có đúng thứ mà một nhà hoá học sẽ vẽ: hai liên kết và hai cặp electron riêng. Cả hai hàng đến từ cùng một lần chạy. Không có phép tính mới nào. Các orbital của hàng thứ nhất chỉ được trộn với nhau, như khi bạn xoay các trục của một tấm bản đồ và để nguyên đất nước ở chỗ của nó.

Bạn biết vì sao được phép làm thế. Một định thức không quan tâm đến một phép xoay các cột đã đầy của nó (Q1, @der:mis-turn). Tập P1 đã làm đúng như vậy với bốn orbital của carbon (@fig:mag-same-total-density).

::: law law:chg-turn (Xoay các orbital đã đầy) {lean="none: các quy tắc của định thức, nhắc lại từ Q1"}
Hãy trộn các orbital *đã đầy* của một định thức với nhau, sao cho chúng giữ độ dài 1 và vẫn vuông góc với nhau. Khi ấy mật độ, năng lượng, moment lưỡng cực và mọi con số khác của cả định thức vẫn như cũ.
:::

::: example ex:chg-turn (Một chỗ trong phân tử)
*Ở một chỗ, hai orbital đã đầy có các giá trị 0,30 và −0,10. Hãy xoay chúng đi 30°. Điều gì xảy ra với mật độ ở đó?*

*Trước.* Hai electron trong mỗi orbital cho $2\,(0{,}30^2 + 0{,}10^2) = 0{,}200$.

*Phép xoay.* Các orbital mới là
$$ \varphi_1' = \cos\theta\,\varphi_1 + \sin\theta\,\varphi_2, \qquad \varphi_2' = -\sin\theta\,\varphi_1 + \cos\theta\,\varphi_2 . $$ {#eq:chg-turn}
Với 30°, chúng có các giá trị $0{,}866\cdot0{,}30 - 0{,}500\cdot0{,}10 = 0{,}210$ và $-0{,}500\cdot0{,}30 - 0{,}866\cdot0{,}10 = -0{,}237$.

*Sau.* $2\,(0{,}210^2 + 0{,}237^2) = 0{,}200$. Hai phần đã thay đổi, còn tổng thì không.
:::

Ở @fig:chg-turn-moving bạn có thể làm điều này cho cả mặt phẳng của nước.

::: figure fig:chg-turn-moving {fig=q2-11-turn-the-orbitals width=1 interactive=turn-the-orbitals-of-water}
Hãy xoay hai mức riêng của nước vào nhau. Hai hình bên trái thay đổi. Hình thứ ba, mật độ của cả hai cộng lại, đứng yên. Hartree-Fock/STO-3G.
:::

Hãy đặt góc ở 0°, 45° và 90°. Ở 45° bạn có hai cái tai bằng nhau. Ở 90° hàng thứ nhất trở lại, với hai mức đổi chỗ cho nhau. Chỉ hình thứ ba có thể đem thử bằng tia X, và đó chính là hình không nhúc nhích.

## Ánh sáng nói gì {#sec:chg-light-says}

Nếu cả hai hàng đều đúng, vì sao Tập P5 nói rằng một trong hai khớp với các vạch của nước hơn? Ở đó, ánh sáng đánh bật các electron ra, và có hai vạch ở 12,62 và 14,8 eV (@fig:pes-water). Hai cái tai bằng nhau phải cho một vạch, có phải không?

::: figure fig:chg-ears {fig=q2-11-rabbit-ears-or-two-kinds width=1}
Hai mức ngoài cùng của nước. Trái: như chương trình cho ra. Giữa: sau khi xoay 45°, cả hai có năng lượng trung bình, và một sự ghép buộc chúng lại với nhau. Phải: các vạch đo được (P5). Cột trái và cột giữa chứa cùng một thông tin.
:::

@fig:chg-ears có câu trả lời bằng con số. Chương trình có hai mức ở −10,64 và −12,33 eV. Sau phép xoay, mỗi cái tai có trung bình của hai mức, −11,49 eV, và một sự ghép bằng 0,85 eV đứng giữa chúng. Lấy trung bình, cộng sự ghép vào rồi trừ nó đi, và bạn trở lại hai mức ban đầu. Vậy các tai cũng cho hai vạch. Các vạch đo được nằm thấp hơn các mức của bộ nhỏ này từ 2 đến 2,5 eV, nhưng chúng cũng là hai vạch.

Hãy nhìn điều vừa xảy ra. Khi xoay, bạn không làm mất hiệu số của hai mức. Nó chuyển vào *sự ghép* giữa hai cái tai. Một cái tai đơn lẻ không có năng lượng riêng mà một ngọn đèn đo được, vì electron bị mất đi là của chung hai tai. Bộ orbital không còn sự ghép nào như thế chính là hàng thứ nhất. Vì vậy, đó là bộ tiện dùng khi một electron ra đi. Nhưng "tiện cho câu hỏi này" là tất cả những gì có thể nói về nó. Định luật về phép xoay nói về phân tử với *tất cả* các electron của nó, còn ngọn đèn thì so nó với một ion.

## Mức cao nhất và electron đầu tiên {#sec:chg-highest}

Hartree-Fock có một cây cầu từ các mức đến một phép đo: mức cao nhất đã đầy, đổi dấu, gần bằng giá của electron đầu tiên (Q1, @law:scf-koopmans). Với nước trong bộ STO-3G, mức ấy ở −10,64 eV, và giá đo được là 12,62 eV [@linstrom2026]. Dấu và cỡ độ lớn thì đúng, còn thiếu 2 eV. B3LYP cũng in ra các mức. Nhưng định luật được tìm ra cho Hartree-Fock, nên với B3LYP cây cầu ấy cần một phép thử riêng.

@fig:chg-highest-level có phép thử cho mười phân tử trong một bộ tốt. Những người khác đã tính các mức này [@cccbdblevels2022].

::: figure fig:chg-highest-level {fig=q2-11-highest-level-and-price width=1}
Mức cao nhất đã đầy, đổi dấu, và giá đo được của electron đầu tiên. Hình tam giác: do người khác tính trong bộ aug-cc-pVTZ, màu xám cho Hartree-Fock và màu xanh cho B3LYP [@cccbdblevels2022]. Vòng tròn đặc: đo được với các hạt nhân đứng yên. Với H₂, nguồn chỉ có giá thấp nhất.
:::

*Hartree-Fock.* Ở tám trong mười phân tử, mức này đòi giá quá cao. Sai số trung bình là +0,84 eV, và từng sai số riêng đi từ −0,31 đến +1,51 eV. Đây là định luật của Q1 đang làm việc, với hai sai số gần triệt tiêu nhau.

*B3LYP.* Cả mười con số đều quá nhỏ, từ 2,8 đến 3,8 eV, và sai số trung bình là −3,35 eV. Vậy đừng in một mức của B3LYP như giá của một electron. Nhưng sai số gần như bằng nhau ở mọi chỗ. Hãy lấy cả 45 cặp của mười phân tử và hỏi phân tử nào giữ electron của nó chặt hơn. B3LYP có thứ tự đúng ở 41 cặp, và Hartree-Fock ở 42 cặp. Với một thứ tự thì các mức có ích, với một cái giá thì không.

Nếu bạn muốn có cái giá, hãy chạy hai lần, một cho phân tử và một cho ion của nó, rồi trừ hai năng lượng cho nhau. Khi ấy bạn so hai phân tử trọn vẹn, và không cần đến mức nào.

Vậy "HOMO của phân tử này ở −7 eV" là một câu cần có một phương pháp đi kèm. Với nước, trong cùng một bộ hàm, Hartree-Fock in ra −13,9 eV và B3LYP in ra −8,8 eV. Trong phân tử chẳng có gì thay đổi.

## Khoảng chênh không phải là màu {#sec:chg-gap}

Bạn hay đọc thấy rằng một phân tử hấp thụ ánh sáng có năng lượng bằng khoảng chênh của nó, tức là khoảng cách từ mức cao nhất đã đầy đến mức thấp nhất còn trống. Ánh sáng là thứ đo được. Ethene có dải mạnh nhất ở 171 nm [@clark2023], và một photon của ánh sáng này có 7,25 eV. Khoảng chênh thì đến từ hai mức của một chương trình, và nó dời đi khi bạn đổi phương pháp.

::: example ex:chg-five-gaps (Năm khoảng chênh và một ánh sáng)
*Ethene trong bộ aug-cc-pVTZ. Khoảng chênh nào là ánh sáng?*

| Phương pháp | PBE | B3LYP | PBE0 | ωB97X-D | Hartree-Fock |
| ------------ | ---: | ---: | ---: | ---: | ---: |
| khoảng chênh, eV | 5,67 | 7,38 | 7,90 | 10,76 | 11,26 |

Những người khác đã tính các con số này [@cccbdblevels2022]. Photon có 7,25 eV.

*Sai số.* Khoảng chênh trừ photon: −1,6; +0,1; +0,6; +3,5 và +4,0 eV.

*Vậy B3LYP là phương pháp dành cho màu sắc chăng?* Bảng không nói thế. Năm con số trải ra trên 5,6 eV, và thế nào cũng có một con số gần ánh sáng nhất. Một lần trúng chỉ được tính khi bạn nêu tên phương pháp trước rồi mới thử nhiều phân tử.
:::

Vì sao khoảng chênh không thể là màu? Ánh sáng không lấy một electron đi rồi trao cho phân tử một electron khác. Nó nâng một electron lên, và lỗ hổng mà electron này để lại thì kéo nó. Một khoảng chênh của Hartree-Fock không biết gì về lỗ hổng ấy. Và mức trên của nó thậm chí còn không vững. Với nước, nó hạ xuống 3,0 eV khi bộ hàm đi từ cc-pVTZ sang aug-cc-pVTZ, trong khi mức cao nhất đã đầy dời đi 0,2 eV. Hãy cho chương trình các hàm rộng hơn, và orbital trống trải ra khoảng không quanh phân tử. Bạn đã gặp lời cảnh báo này ở Q1 (@sec:scf-levels-do-not-add-up). Tính ánh sáng cho đúng là chuyện của cả một chương trong Tập Q3.

::: remark rem:chg-light-to-come (Những con số còn chưa đến)
Các lần chạy của chúng tôi cho những trạng thái kích thích đầu tiên của nước, ethene và formaldehyde còn chưa xong. Khi chúng xong, mục này sẽ đặt một phép tính về ánh sáng bên cạnh khoảng chênh. Cho đến lúc ấy, bạn không thấy con số nào của chúng tôi cho những việc này. Chúng tôi để trống các chỗ ấy và không điền gì vào.
:::

::: check chk:chg-which-survives
@fig:chg-check-sentences có sáu câu về nước. Hãy xoay các orbital đã đầy trong đầu bạn. Những câu nào sống sót?
:::

::: figure fig:chg-check-sentences {fig=q2-11-check-which-sentence-survives width=1}
Sáu câu lấy từ các buổi nói chuyện về nước.
:::

## Viết thế nào {#sec:chg-write}

Bạn không cần bỏ các từ ấy. Điện tích và orbital là những cách ngắn gọn để nói những điều dài dòng. Nhưng hãy viết sao cho một đồng nghiệp dùng chương trình khác vẫn đồng ý được với bạn (@fig:chg-sentences).

::: figure fig:chg-sentences {fig=q2-11-sentences-that-stay-true width=1}
Những câu kém, và nên viết gì thay vào đó.
:::

Công thức thì lúc nào cũng thế. Hãy nói thứ gì đã được tính, theo quy tắc nào, bằng phương pháp nào và bộ hàm nào. Chỉ so những thứ được làm ra theo một quy tắc. Và nếu đằng sau câu chuyện có một con số đo được, hãy cho cả con số ấy. "Nguyên tử oxygen của nước mang điện âm" là một câu chuyện. "Moment lưỡng cực chỉ từ nguyên tử oxygen về phía các nguyên tử hydrogen, và nó bằng 1,86 D" là một sự thật.

## Tin nó đến đâu {#sec:chg-trust}

Hãy chia các con số của chương này thành hai đống.

*Những gì một phép đo phán xét được.* Moment lưỡng cực của nước nhỏ hơn 0,19 D trong STO-3G và lớn hơn 0,23 D trong 6-31G*. Cả hai bộ đều quá nhỏ cho con số này. Các mức của nước trong Hartree-Fock/STO-3G lệch khỏi các vạch đo được từ 2 đến 2,5 eV. Trong một bộ lớn, mức cao nhất lệch khỏi giá đầu tiên 0,8 eV với Hartree-Fock và 3,3 eV với B3LYP, tính trung bình trên mười phân tử. Còn các bản đồ của đám mây và của các orbital thì đến từ bộ nhỏ nhất này. Chúng cho thấy ý tưởng, và chỉ vậy thôi.

*Những gì không thứ nào phán xét được.* Điện tích của nguyên tử oxygen trong nước đi từ −0,23 đến −0,79 với năm quy tắc và hai bộ hàm. Trong các lần chạy của người khác, chỉ riêng một quy tắc đã đi từ −0,80 đến +0,62.

Với các điện tích thì không có sai số nào để in, vì không có giá trị quy chiếu. Một bài báo gọi quy tắc này là "chính xác hơn" quy tắc kia hẳn phải muốn nói điều khác: một điện thế tốt hơn, ít thay đổi hơn theo bộ hàm, hoặc khớp tốt hơn với một xu hướng nào đó. Hãy hỏi là điều nào.

Những người khác đã tìm thấy gì với nhiều phân tử hơn? Năm 2026, Jorge Vega Martín và các đồng tác giả so sáu quy tắc trên 37 phân tử [@vegamartin2026]. Chúng tôi chỉ đọc một phần bài báo. Họ gọi phép thử của mình là để minh hoạ, và họ dùng một phiếm hàm thuộc loại đơn giản. Trong các bảng của họ, các điện tích từ một phép khớp cho moment lưỡng cực tốt, nhưng các nguyên tử carbon nhận những điện tích trải trên một khoảng rộng. Ở propane, nguyên tử carbon ở giữa ra +0,20 và các nguyên tử carbon ở hai đầu ra −0,40 $e$. Giữa hai bộ hàm, quy tắc Löwdin dời nhiều nhất, rồi đến phép khớp và quy tắc Mulliken. Hai lần chạy của chúng tôi cho nước đồng ý ở một điểm: quy tắc Löwdin dời nhiều. Trong các lần chạy của chúng tôi, quy tắc Mulliken còn dời nhiều hơn nữa. Nhưng bộ nhỏ của chúng tôi nhỏ hơn mọi bộ mà bạn sẽ dùng để làm việc, và một phân tử không phải là 37.
