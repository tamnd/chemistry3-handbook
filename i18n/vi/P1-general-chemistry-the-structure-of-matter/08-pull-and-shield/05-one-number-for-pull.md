---
title: Một con số cho sức hút
source: content/P1-general-chemistry-the-structure-of-matter/08-pull-and-shield/05-one-number-for-pull.md
source_hash: 48c8902a
translator: agent:vi-2026-12
reviewed_by: ""
---

Hydrogen và fluorine dùng chung một cặp electron trong HF. Bên nào được nhiều hơn? Hai bảng giá không trả lời được. Năng lượng ion hoá và ái lực electron là của những nguyên tử riêng lẻ ở thể khí, còn ở đây hai nguyên tử đang ở cùng nhau. Bạn muốn mỗi nguyên tố có một con số cho biết nó hút các electron trong liên kết của mình mạnh đến đâu.

Không ai treo được lực kế vào một cặp electron dùng chung. Vậy con số như thế lấy từ đâu? Năm 1932, Linus Pauling tìm thấy dấu vết của nó ở một nơi mà có lẽ bạn chưa nghĩ đến: độ bền của các liên kết.

## Những liên kết bền quá mức {#sec:pul-too-strong}

Hãy đoán một cách đơn giản. Nếu hai nguyên tử A và B chia đều cặp electron, liên kết giữa chúng phải bền vào khoảng trung bình của hai liên kết trong $\ce{A2}$ và $\ce{B2}$. Với HF, hai liên kết thuần tuý này là 436,0 và 158,8 kJ/mol. Trung bình là 297,4. Liên kết đo được là 570,7 kJ/mol [@cox1989]. Lệch như thế không phải là nhỏ. Liên kết ấy bền gần gấp đôi so với khi chia đều.

@fig:pul-bond-too-strong làm như vậy với thêm ba liên kết nữa. Cả bốn đều có phần dư, và phần dư nhỏ dần từ HF đến HI.

::: figure fig:pul-bond-too-strong {fig=p1-08-bond-too-strong width=1}
Năng lượng liên kết của bốn phân tử [@cox1989]. Phần nhạt là trung bình của hai liên kết thuần tuý, chẳng hạn của $\ce{H2}$ và $\ce{F2}$. Phần nâu là những gì liên kết thật có thêm.
:::

Pauling đọc phần dư này là dấu hiệu của việc chia không đều. Khi cặp electron lệch về một bên, bên ấy hơi âm và bên kia hơi dương. Hai đầu hút nhau, và điều đó làm liên kết bền hơn. Sức hút của hai bên càng khác nhau thì phần dư $\Delta$ càng lớn. Sau đó ông tìm những con số $\chi$, mỗi nguyên tố một số, sao cho *hiệu* của chúng cho ra phần dư:
$$ \chi_\mathrm{A} - \chi_\mathrm{B} = \sqrt{\frac{\Delta}{\qty{1}{eV}}}. $$ {#eq:pul-pauling}
Ở đây $\Delta$ là phần dư của một liên kết, tính bằng eV. Quy tắc này chỉ cho các hiệu, nên phải có một nguyên tố nhận con số theo thoả thuận. Pauling cho fluorine 4,0 [@salem2026]. Trong bảng dùng ngày nay, fluorine có 3,98.

::: definition def:pul-electronegativity (Độ âm điện) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Độ âm điện** $\chi$ của một nguyên tố là con số cho biết nguyên tử của nó hút các electron trong liên kết của mình mạnh đến đâu so với các nguyên tố khác. Nó không có đơn vị. Trên [thang Pauling]{.idx}, nó được lấy từ năng lượng liên kết, theo @eq:pul-pauling. Trên [thang Allen]{.idx}, nó được lấy từ các nguyên tử riêng lẻ: đó là cái giá trung bình của tất cả electron ngoài cùng, chia cho 5,91 eV để các con số trông giống những con số của Pauling.
:::

::: example ex:pul-chi-two-ways (Một con số từ liên kết, một con số từ nguyên tử)
*Pauling, HF.* Phần dư là $570{,}7 - 297{,}4 = 273{,}3$ kJ/mol. Với một liên kết, đó là $273{,}3/96{,}485 = 2{,}83$ eV. Căn bậc hai là 1,68. Vậy fluorine đứng cao hơn hydrogen 1,68. Lấy 2,20 cho hydrogen, ta được 3,88. Bảng ghi 3,98. Bảng lấy trung bình trên nhiều liên kết của nguyên tố này, chứ không chỉ trên một.

*Allen, natri.* Có một electron ngoài cùng, với cái giá 5,139 eV. Vậy $\chi = 5{,}139/5{,}91 = 0{,}87$. Con số của Pauling là 0,93.

Hai cách tính không có gì chung, vậy mà với natri chúng vẫn cho kết quả gần nhau.
:::

@fig:pul-surplus-to-scale áp dụng cách thứ nhất cho cả bốn liên kết. Với HI thì kết quả kém. Phần dư 4,7 kJ/mol cho hiệu 0,22, còn bảng có 0,46. Với những phần dư nhỏ, phương pháp này yếu, vì nó lấy hiệu nhỏ của hai số lớn, và "trung bình của hai liên kết thuần tuý" ngay từ đầu đã là một phỏng đoán.

::: figure fig:pul-surplus-to-scale {fig=p1-08-surplus-to-scale width=1}
Từ hydrogen ở 2,20, mỗi mũi tên đi xa bằng căn bậc hai phần dư của một liên kết. Các vạch nâu là giá trị trong bảng [@pubchem2026], lấy từ nhiều liên kết.
:::

## Bảng số và hai thang đo {#sec:pul-two-scales}

@fig:pul-pull-table cho thấy các con số của Pauling trong các nhóm chính. Bạn đã biết bức tranh này. Nó lại là góc kim loại của @fig:pul-metal-corner, chỉ khác là bây giờ fluorine đứng đầu. Những nguyên tử nhỏ còn nhiều lực hút có màu đậm, ở phía trên bên phải. Những nguyên tử to còn ít lực hút có màu nhạt, ở phía dưới bên trái. Không có nguyên nhân mới nào cả. Độ âm điện vẫn là lực hút và tấm chắn, nhìn từ một liên kết.

::: figure fig:pul-pull-table {fig=p1-08-pull-table width=1}
Độ âm điện trên thang Pauling, màu đậm là hút mạnh. Helium, neon, argon và radon không có giá trị, vì không có liên kết nào để đo. Giá trị lấy từ [@pubchem2026].
:::

Ta tin những con số ấy được đến đâu? Hãy so sánh hai thang đo, như trong @fig:pul-two-scales. Một thang đến từ độ bền của các liên kết, thang kia đến từ ánh sáng của các nguyên tử riêng lẻ. Chúng hoàn toàn có thể không khớp nhau.

::: figure fig:pul-two-scales {fig=p1-08-two-scales width=0.85}
Con số của Allen theo con số của Pauling với 38 nguyên tố của các nhóm chính [@pubchem2026]. Trên đường đứt, hai số bằng nhau. Bốn chấm nâu lệch từ 0,25 trở lên.
:::

Phần lớn các chấm cách đường ấy không quá 0,2. Chlorine, bromine và iodine có số thấp hơn ở thang Allen. Trên thang Pauling, nitơ và chlorine gần bằng nhau, 3,04 và 3,16. Trên thang Allen, nitơ dẫn trước, 3,07 so với 2,87. Vậy đừng hỏi trong hai nguyên tố này, nguyên tố nào hút mạnh hơn. Hai thang đo không quyết định được. Chì là trường hợp tệ nhất, và ở đó ngay cả các bảng theo thang Pauling cũng không thống nhất: có bảng ghi 2,33, có bảng ghi 1,87.

Từ đó có hai quy tắc. Hãy dùng các con số này cho những hiệu lớn, và đừng bao giờ dựng một lập luận trên 0,1. Và đừng bao giờ trộn hai thang đo. Trong Chương 9 bạn sẽ gặp một danh sách mới hơn, làm từ năng lượng liên kết, trong đó chlorine có 2,98, và ở đó bạn chỉ dùng danh sách ấy thôi.

## Nó không phải là gì? {#sec:pul-chi-is-not}

Con số này tiện, nên người ta bắt nó gánh nhiều hơn sức của nó. Nó không phải là một lực. Nó không phải là một năng lượng, và bạn không đo được nó trên một nguyên tử riêng lẻ bằng một thí nghiệm. Nó là một thứ điểm số, giống như độ cứng của bút chì: có công thức để tính ra, có ích khi so sánh, và hơi khác đi khi dùng công thức khác. Một nguyên tử cũng không hút mạnh như nhau trong mọi liên kết của nó. Một con số cho mỗi nguyên tố là một giá trị trung bình.

::: misconception mis:pul-chi-is-affinity (Độ âm điện là một tên khác của ái lực electron)
*"Nguyên tử nào toả nhiều năng lượng nhất khi nhận thêm một electron thì có độ âm điện lớn nhất."* Nếu vậy chlorine phải đứng đầu, với 3,61 eV so với 3,40 eV của fluorine, còn nitơ phải đứng cuối, vì nó không nhận electron nào. Trong bảng, fluorine đứng đầu và nitơ đứng cạnh oxygen.

Ái lực electron nói về trọn một electron thêm vào một nguyên tử đứng riêng ở thể khí. Độ âm điện nói về một cặp electron thuộc về hai nguyên tử, và nó cũng tuỳ thuộc vào việc nguyên tử giữ những gì nó đang có chặt đến đâu. Nitơ giữ chặt các electron của mình. @sec:pul-two-scales cho thấy người ta làm một thang đo chỉ từ điều đó. Đây là lời cảnh báo của riêng chúng tôi, và chúng tôi không biết nghiên cứu nào đếm số người nhầm như thế.
:::

## Năm xu hướng ở cùng một chỗ {#sec:pul-five-trends}

Bây giờ mỗi nguyên tố có năm con số. @fig:pul-trend-explorer đặt chúng cạnh nhau cho chu kì 3. Trước khi đọc tiếp, hãy tìm các cột màu nâu và nêu lí do cho từng cột.

::: figure fig:pul-trend-explorer {fig=p1-08-trend-explorer width=1 interactive=trend-explorer}
Bán kính, điện tích hiệu dụng theo quy tắc Slater, năng lượng ion hoá, ái lực electron và độ âm điện từ natri đến argon. Màu nâu đánh dấu một bước đi ngược xu hướng.
:::

| Con số | Dọc theo một chu kì | Xuống theo một nhóm | Ngoại lệ cần nhớ |
|------|-----------|-------------|--------------------------|
| bán kính | giảm | tăng | Ga không to hơn Al; khí hiếm là trường hợp riêng |
| $Z_\mathrm{eff}$ | tăng | gần như không đổi | theo quy tắc Slater thì không có, nhưng quy tắc này thô |
| $E_\mathrm{i}$ | tăng | giảm | bậc xuống ở nhóm 13 và 16; Ga |
| $E_\mathrm{ea}$ | tăng, có nhiều chỗ hụt | giảm, nhưng không giảm từ chu kì 2 sang chu kì 3 | thấp hoặc không có ở các nhóm 2, 15 và 18; F thấp hơn Cl, O thấp hơn S |
| $\chi$ | tăng | giảm | Ga cao hơn Al, Ge cao hơn Si |

Cả năm có chung hai nguyên nhân. Dọc theo một chu kì, mỗi bước thêm một proton, và electron mới chỉ che một phần ba proton ấy. Xuống theo một nhóm, một lớp mới bắt đầu, và khoảng cách thắng. Các ngoại lệ cũng có nguyên nhân: một căn phòng ở cao hơn, một căn phòng ở chung, một lớp chật chội, hay mười electron 3d che kém. Nếu nhớ hai nguyên nhân, bạn dựng lại được cả bảng. Nếu chỉ nhớ các mũi tên, bạn sẽ mắc bẫy của gallium.

::: check chk:one-number-for-pull
1. Các liên kết trong $\ce{H2}$, $\ce{Cl2}$ và HCl có 436,0; 242,6 và 431,6 kJ/mol. @eq:pul-pauling cho hiệu độ âm điện bằng bao nhiêu?
2. Đầu nào của liên kết hơi âm: trong HF, trong NaH, trong $\ce{CH4}$?
3. Vì sao neon không có giá trị trên thang Pauling, mà lại có trên thang Allen?
4. Một người bạn thấy chlorine có 3,16 trong một bảng và 2,87 trong một bảng khác. Có phải một bảng sai không?
5. Trong năm xu hướng, xu hướng nào không có bước nào đi ngược trong chu kì 3?
:::
