---
title: Ai là trọng tài?
source: content/Q2-computational-chemistry/12-how-wrong-is-it/01-who-is-the-judge.md
source_hash: "d97fe7a5"
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn có một con số tính được và một con số lấy từ bảng, và giữa chúng có một khoảng chênh. Trong mục này bạn học cách hỏi bốn câu trước khi đổ lỗi cho chương trình.

## Bốn cách để không khớp nhau {#sec:err-four-ways}

Lea đo nhiệt độ nồi súp và được 61 °C. Người đầu bếp nói là 74 °C. Có thể đã xảy ra một trong bốn chuyện. Nhiệt kế của Lea hỏng. Nhiệt kế của người đầu bếp hỏng. Lea cắm nhiệt kế vào nồi súp, còn người đầu bếp thì để nó trong lò nướng. Hoặc hai người đo hai cái nồi khác nhau.

Trong nghề này cả bốn chuyện đều xảy ra, và @fig:err-judge có mỗi thứ một ví dụ.

::: figure fig:err-judge {fig=q2-12-who-is-the-judge width=1}
Bốn lí do làm cho con số tính được lệch với con số trong bảng: phương pháp kém, giá trị quy chiếu kém, hai đại lượng khác nhau, và hai phân tử khác nhau. Chỉ lí do thứ nhất mới là sai số của phương pháp.
:::

- *Phương pháp kém.* Chương trình trả lời đúng câu bạn hỏi, nhưng trả lời dở. Đây là điều mà ai cũng nghĩ đến.
- *Giá trị quy chiếu kém.* Con số trong bảng sai. Dòng ở @fig:err-opening là một trường hợp như thế.
- *Một đại lượng khác.* Hai con số có cùng đơn vị và tên gần như nhau, nhưng chúng không nói về cùng một thứ.
- *Một phân tử khác.* Chương trình có một hình dạng của phân tử trong pha khí, còn phép đo có tất cả các hình dạng cùng một lúc, hoặc có một chất lỏng.

Chúng ta cần một tên gọi cho con số ngồi ở ghế trọng tài. Đó là *giá trị quy chiếu*. Khi ấy *sai số* của một phép tính là

$$ d = \text{tính được} - \text{quy chiếu} . $$ {#eq:err-d}

Thứ tự ở đây quan trọng. Theo thứ tự này, $d$ dương luôn có nghĩa là "tính ra cao quá". Bạn sẽ gặp những bài báo dùng thứ tự ngược lại, nên hãy xem điều đó trước tiên. Định nghĩa này cũng khiêm tốn. Trong F3, sai số là khoảng cách đến giá trị thật, thứ mà không ai biết (@def:val-error). Ở đây nó là khoảng cách đến một con số do ai đó đã chọn.

## Cùng một thứ ở cả hai bên {#sec:err-same-thing}

Cách thứ ba trong bốn cách là cách hay gặp nhất, và nó giấu mình rất khéo. Hãy lấy dao động của carbon monoxide. Hít phải khí này thì bị ngộ độc [@nhscarbonmonoxide2025], còn ở đây nó chỉ là hai quả cầu gắn với một lò xo. Sách tra cứu ghi cho nó hai con số: 2143 cm⁻¹ và 2170 cm⁻¹. Bạn đặt số nào bên cạnh kết quả tính của mình?

Cả hai đều từ phép đo mà ra. Số thứ nhất là dải trong phổ, tức là bước nhảy từ mức thấp nhất lên mức kế tiếp. Số thứ hai là bước nhảy ấy nếu lò xo là lí tưởng. Nó được rút ra từ nhiều dải cùng một lúc [@huberherzberg2026]:

$$ \tilde\nu_\text{dải} = \tilde\nu_\mathrm{e} - 2\,\tilde\nu_\mathrm{e}x_\mathrm{e} = \qty{2169.81}{} - 2 \times \qty{13.288}{} = \qty{2143.23}{}\ \mathrm{cm^{-1}} . $$

Chương trình của bạn tính độ cong ở đáy thung lũng và coi liên kết là một lò xo lí tưởng. Vậy con số của nó phải đứng cạnh 2170, còn đứng cạnh 2143 thì nó trông tệ hơn, hoặc tốt hơn, so với thực chất. Khoảng chênh giữa hai trọng tài là 27 cm⁻¹, và không phương pháp nào gây ra nó.

::: figure fig:err-band-or-wave {fig=q2-12-band-or-wave width=1}
Một liên kết, hai giá trị quy chiếu, và bốn phương pháp với bộ hàm cc-pVTZ. Nét liền là dải trong phổ, nét đứt là sóng của lò xo lí tưởng. Hai cột ghi số tính được trừ đi giá trị quy chiếu, tính bằng cm⁻¹.
:::

Hãy xem một trọng tài sai làm nên chuyện gì (@fig:err-band-or-wave). Bốn sóng tính được lấy từ một cơ sở dữ liệu công khai [@cccbdbenergy2022]. Đặt cạnh dải phổ, PBE trông tốt gấp bốn lần B3LYP, −16 so với +69. Đặt cạnh con số đúng thì cả hai lệch như nhau, một bên thấp quá 43 và một bên cao quá 42. Vậy là trọng tài sai đã xướng tên một người thắng ở nơi không có ai thắng.

CCSD(T), phương pháp đắt nhất trong bốn phương pháp, lệch với dải phổ 10 và lệch với con số đúng 17. Với bộ lớn hơn là cc-pVQZ, nó cho 2165. Số này thấp hơn lò xo lí tưởng 5, và cao hơn dải phổ 22. Phép tính tốt hơn thì tiến lại gần trọng tài đúng và đi xa khỏi trọng tài sai.

Bạn đã gặp những cặp khác thuộc loại này. Năng lượng $E$ khi các hạt nhân đứng yên không phải là nhiệt của phản ứng ở 298 K. Độ dài ở điểm thấp nhất không phải là độ dài trung bình của một phân tử đang quay. Năng lượng Gibbs trong pha khí không phải là năng lượng Gibbs trong nước. Lần nào hai thứ cũng có cùng đơn vị, và không có gì trong kết quả in ra nhắc bạn.

::: law law:err-same-thing (So cái giống nhau với nhau) {lean="none: một quy tắc làm việc, không phải một mệnh đề toán học"}
Khoảng chênh giữa một con số tính được và một giá trị quy chiếu chỉ là sai số của phương pháp nếu cả hai con số nói về cùng một phân tử, ở cùng trạng thái, cùng nhiệt độ, và là cùng một đại lượng. Nếu một trong bốn điều ấy khác nhau, hãy hiệu chỉnh nó trước, hoặc nói rõ là bạn chưa làm.
:::

## Hai loại trọng tài {#sec:err-two-judges}

*Phép đo* biết thiên nhiên. Trong nó có mọi electron, mọi dao động và mọi hình dạng, dù bạn có muốn hay không. Muốn so sánh, bạn phải thêm những thứ này vào phép tính của mình hoặc bớt chúng ra khỏi số đo. Và phép đo có độ không đảm bảo của riêng nó.

*Một phép tính tốt hơn* thì không vướng chuyện ấy. Nó có thể có cùng một phân tử đứng yên, cùng cấu trúc và cùng đại lượng. Khi đó khoảng chênh là sai số của phương pháp rẻ hơn và không là gì khác. Phần lớn các phép thử lớn ngày nay được làm như vậy. Có một bộ tên là W4-11, ghi năng lượng để tách những phân tử nhỏ thành các nguyên tử, lấy từ một công thức tính dài và tốn kém [@karton2011]. Chúng ta sẽ dùng nó ở @sec:err-three-ways. Nhưng trọng tài này chưa bao giờ nhìn thấy thiên nhiên. Nếu công thức ấy bỏ sót điều gì, thì ai được thử với nó cũng thừa hưởng lỗ hổng ấy.

Vậy hãy dùng phép tính để biết một phương pháp tốt đến đâu, và dùng phép đo để biết cả chuỗi có đứng vững không.

## Trọng tài cũng có thanh sai số {#sec:err-judges-bar}

Từ đây trở đi chúng ta cần một danh sách có số thật. Chúng ta lấy 74 phân tử từ cái bảng ở phần mở đầu. Chúng thuộc sáu loại: alkane, alkene, benzene mang mạch nhánh, alcohol, ketone và ester. Với mỗi phân tử, tệp ghi năng lượng Gibbs đo được cho bước đi từ pha khí vào nước, và cũng năng lượng ấy tính bằng quả cầu, lò xo và điện tích, theo loại mô hình của Chương 9 [@freesolvfile2017]. Chương trình không biết các giá trị đo được. Chúng tôi đã đổi đơn vị sang kJ/mol.

Với ethanol, tệp ghi −20,9 đo được và −14,2 tính được. Ethanol là chất lỏng dễ cháy, hơi của nó cũng dễ cháy [@cameoethanol2026], còn ở đây chúng ta chỉ cần con số của nó. Sai số là $d = -14{,}2 - (-20{,}9) = +6{,}7$ kJ/mol. Với ethane thì là $10{,}3 - 7{,}7 = +2{,}6$ kJ/mol. Hai số này có phải là sai số của chương trình không?

::: figure fig:err-reference-bar {fig=q2-12-reference-with-its-own-bar width=1}
Bốn phân tử với năng lượng đo được và tính được. Thanh dọc là độ không đảm bảo ghi trong tệp. Với methanol, giá trị tính được nằm xa ngoài thanh. Với acetone, nó nằm bên trong, và không ai nói được là chương trình hay cái bảng bị lệch.
:::

Với 67 trong 74 phân tử của chúng ta, tệp ghi độ không đảm bảo của phép đo là 0,6 kcal/mol, tức là 2,5 kJ/mol. Với hệ số hai như thường lệ, chỉ khoảng chênh lớn hơn 5 kJ/mol mới nhìn thấy được ở một phân tử riêng lẻ. Ethanol vượt qua mốc này, ethane thì không. Trong @fig:err-reference-bar, những phân tử có sai số nhỏ là những phân tử mà hình không nói được gì.

::: example ex:err-default (Một độ không đảm bảo mà không ai đo)
*Bên cạnh 62 trong 74 phân tử, tệp có cùng một lời chú: không tìm được độ không đảm bảo, nên đã điền vào một giá trị mặc định. Vậy 2,5 kJ/mol là lớn quá hay nhỏ quá?*

*Hỏi danh sách.* Mười alkene có các sai số 4,4; 4,2; 4,1; 3,6; 4,4; 4,4; 4,6; 4,6; 4,1 và 3,9 kJ/mol. Chúng phân tán quanh trung bình 4,24 với $s = 0{,}32$ kJ/mol.

*Nghĩ.* Sai số của chương trình và sai số của phép đo đều đi vào $d$. Nếu mỗi phép đo có một sai số riêng cỡ 2,5 thì mười giá trị $d$ phải phân tán ít nhất là 2,5, dù chương trình có làm gì. Chúng chỉ phân tán 0,32.

*Vậy* các phép đo của mười chất này không có sai số riêng rẽ lớn đến thế. Giá trị mặc định là lớn quá đối với độ phân tán. Nó vẫn có thể đúng cho một sai số mà cả mười chất cùng có, chẳng hạn do dùng chung một thiết bị. Danh sách không nhìn thấy điều đó.

*So sánh.* Dấu ± trong một bảng cũng là một lời khẳng định như mọi lời khẳng định khác. Ở đây một cây bút chì là đủ để kiểm tra nó.
:::

Hãy nhớ mẹo này. Khi nhiều sai số khớp nhau hơn mức mà các thanh sai số cho phép, thì các thanh ấy không phải như vẻ ngoài của chúng.

::: check chk:err-judge
1. Trong @fig:err-fair-check có sáu phép so sánh. Những phép nào công bằng? Với các phép còn lại, hãy chỉ ra chỗ khác nhau.
2. Một đồng nghiệp định nghĩa sai số là "đo được trừ tính được" và được +3. Trong chương này $d$ là bao nhiêu?
3. Dải của nitrogen trong phổ nằm ở 2329,9 cm⁻¹, còn giá trị đã hiệu chỉnh cho lò xo lí tưởng là 2358,6 cm⁻¹. Một chương trình cho 2450 cm⁻¹ với lò xo lí tưởng. Sai số của nó là bao nhiêu?
4. Hãy nêu một điều mà giá trị quy chiếu đo được làm được còn giá trị tính được thì không, và một điều ngược lại.
:::

::: figure fig:err-fair-check {fig=q2-12-check-is-it-fair width=1}
Sáu phép so sánh. Bên trái là một con số tính được, bên phải là giá trị quy chiếu mà ai đó đã đặt bên cạnh.
:::
