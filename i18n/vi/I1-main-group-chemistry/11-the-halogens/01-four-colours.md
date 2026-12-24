---
title: Bốn màu
source: content/I1-main-group-chemistry/11-the-halogens/01-four-colours.md
source_hash: 86b8ed54
translator: agent:vi-2026-12
reviewed_by: ""
---

Vì sao một chất khí lại có màu? Không khí không có màu nào. Hơi nước, helium và khí đốt cũng không. Trong các nguyên tố là chất khí ở nhiệt độ phòng, chỉ có hai nguyên tố có màu mà bạn nhìn thấy được trong một quả cầu thuỷ tinh, và cả hai đều ở trong chương này.

## Phần ánh sáng đã mất {#sec:hal-light-that-is-missing}

Ánh sáng trắng đi vào quả cầu, ánh sáng có màu đi ra. Chất khí không thêm gì vào. Nó lấy đi một phần, và bạn thấy phần còn lại. Vậy màu của một chất khí cho ta biết nó giữ lại thứ ánh sáng nào.

::: figure fig:hal-three-views-iodine {fig=i1-11-three-views-iodine width=1}
Iodine theo ba cách nhìn: hơi màu tím trong một quả cầu hàn kín, các nguyên tử đi từng đôi, và bước nhảy của một electron lấy đi ánh sáng xanh lục. Quả cầu và các hạt là hình vẽ.
:::

@fig:hal-three-views-iodine cho thấy iodine làm điều đó thế nào. Một photon gặp một phân tử $\ce{I2}$, và một electron của phân tử đi từ một orbital đã đầy sang một orbital trống. Việc này chỉ xảy ra khi photon mang đúng lượng năng lượng cần thiết. Sau đó photon không còn nữa.

::: definition def:hal-gap (Khe năng lượng) {lean="none: một định nghĩa, không có gì để chứng minh"}
*Khe năng lượng*, gọi tắt là khe, của một phân tử là năng lượng của bước nhảy từ orbital cao nhất đã đầy lên orbital thấp nhất còn trống. Trong chương này ta đọc nó từ quang phổ: đó là năng lượng của những photon mà phân tử lấy đi thường xuyên nhất.
:::

Bước sóng của một photon như thế và năng lượng của nó đi với nhau theo @law:lin-photon. Trong các đơn vị của chương này:
$$ E = \frac{\qty{1239.84}{eV.nm}}{\lambda}. $$ {#eq:hal-gap}

::: example ex:hal-gap-of-iodine (Từ ánh sáng xanh lục đến một khe)
Hơi iodine lấy đi nhiều ánh sáng nhất ở 525 nm [@atkinson2007]. Đó là màu xanh lục. Khe là
$$ E = \frac{\qty{1239.84}{}}{525} = \qty{2.36}{eV}, $$
hay $2{,}36 \times 96{,}485 = \qty{228}{kJ/mol}$. Bây giờ đi ngược lại. Một khe 3,76 eV lấy đi ánh sáng nào? $1239{,}84/3{,}76 = \qty{330}{nm}$, và đó là tử ngoại. Mất nó đi bạn cũng không thấy.
:::

## Bốn khe trong một dãy {#sec:hal-four-gaps}

@fig:hal-colours-over-gaps có các dải đã đo của bốn chất khí, dải nọ dưới dải kia.

::: figure fig:hal-colours-over-gaps {fig=i1-11-colours-over-gaps width=1}
Bốn chất khí hấp thụ ánh sáng mạnh đến đâu. Mỗi đường cong được vẽ sao cho chỗ cao nhất của nó đều cao như nhau. Dải màu cho biết phần mà mắt nhìn thấy được. Số liệu: [@kellerrudek2013] cho fluorine và cho bromine ở trên 500 nm, [@atkinson2007] cho phần còn lại.
:::

| | mạnh nhất ở | khe | phần nhìn thấy bị lấy đi | phần còn lại |
| --- | --: | --: | --- | --- |
| $\ce{F2}$ | 284,5 nm | 4,36 eV | một chút tím | gần như không màu |
| $\ce{Cl2}$ | 330 nm | 3,76 eV | một ít tím và xanh lam | vàng lục nhạt |
| $\ce{Br2}$ | 415 nm | 2,99 eV | tím, xanh lam, nhiều xanh lục | nâu đỏ |
| $\ce{I2}$ | 525 nm | 2,36 eV | xanh lục và vàng | tím |

Từ fluorine đến iodine, khe hẹp dần, mỗi bước 0,6 đến 0,8 eV. Vì thế dải đi từ vùng tử ngoại vào vùng ánh sáng mà bạn thấy. Với chlorine, chỉ có chân của dải chạm tới vùng ấy. Ở 330 nm, chất khí này lấy đi ánh sáng nhiều gấp 27 lần ở 420 nm, và ở 460 nm thì gần như không còn gì. Vì vậy chlorine trông nhạt. Đỉnh của bromine đứng ở đầu tím, và cái chân dài của nó phủ lên phần xanh lam và xanh lục. Với iodine, đỉnh đứng ngay ở giữa.

Hai quả cầu bên trái nhạt còn vì một lí do nữa. Ở bước sóng tốt nhất của mình, một phân tử iodine lấy đi ánh sáng nhiều gấp chừng 100 lần một phân tử fluorine ở bước sóng tốt nhất của fluorine. Vậy màu không chỉ dời chỗ, nó còn đậm lên.

Với @fig:hal-gap-slider bạn tự làm được bước ấy: dời khe, và xem phần ánh sáng nào mất đi.

::: figure fig:hal-gap-slider {fig=i1-11-gap-slider width=1 interactive=gap-slider}
Từ một khe đến một màu, cho bốn khe. Dải ở đây là một mô hình, rộng như nhau cho cả bốn, nên các màu chỉ là ước tính. Trong bản web, bạn dời khe và quả cầu đổi màu theo.
:::

## Vì sao khe hẹp lại? {#sec:hal-why-the-gap}

Hãy trở lại bức tranh của P1: hai nguyên tử đến gần nhau, và các orbital của chúng làm ra những orbital thấp hơn và cao hơn (@sec:the-second-row). Lớp ngoài của hai nguyên tử halogen làm ra tám orbital, và trong phân tử tất cả đều đầy trừ một, orbital cao nhất. Nó nằm cao vì nó đẩy hai nguyên tử ra xa nhau. Cao bao nhiêu? Điều đó tuỳ ở chỗ hai orbital phía ngoài xen phủ nhau nhiều hay ít.

Đi xuống theo cột, các nguyên tử lớn dần. Hai tâm rời xa nhau, từ 141 pm trong $\ce{F2}$ đến 267 pm trong $\ce{I2}$, và các electron lớp ngoài trải ra trên một chỗ rộng hơn. Vì thế các orbital xen phủ ít hơn, và mức trống không còn nằm cao hơn mức đầy nhiều như trước. @fig:hal-levels-of-a-halogen vẽ điều này đúng tỉ lệ.

::: figure fig:hal-levels-of-a-halogen {fig=i1-11-levels-of-a-halogen width=0.95}
Mức cao nhất đã đầy và mức thấp nhất còn trống của bốn phân tử. Chỉ có khoảng cách giữa hai mức là đúng tỉ lệ. Các mức đầy được vẽ ở cùng một độ cao.
:::

Photon không chỉ nâng một electron lên. Orbital ở trên đẩy hai nguyên tử ra xa nhau, nên phân tử chlorine đứt đôi. Các con số cũng cho thấy điều đó. Kéo $\ce{Cl2}$ rời thành hai nguyên tử tốn 243 kJ/mol, và ánh sáng dưới 492 nm mang ít nhất chừng ấy. Ánh sáng của dải ở 330 nm mang 363. Phần dư trở thành tốc độ. P4 có một chương về những việc mà các nguyên tử như thế có thể khởi đầu.

## Một iodine, hai màu {#sec:hal-two-liquids}

Hơi iodine màu tím. Khi iodine tan ra thì màu lại tuỳ theo chất lỏng. Trong một chất lỏng như hexane (hexan) nó vẫn tím như trong quả cầu. Trong nước và trong các alcohol nó thành màu nâu [@wikipediaiodine2026]. Ở đây không có nguyên tố nào mới. Khi chất lỏng bay đi, vẫn những tinh thể sẫm màu ấy trở lại.

::: figure fig:hal-iodine-in-two-liquids {fig=i1-11-iodine-in-two-liquids width=0.95}
Cùng một phân tử trong hai chất lỏng. Bên trái, không có gì chạm vào orbital trống, và iodine tím như ở thể khí. Bên phải, một cặp electron riêng của oxygen tựa vào đó, bước nhảy dài ra, và màu là màu nâu. Đây là hình vẽ, không phải việc để làm thử: iodine để lại vết và gây hại.
:::

@fig:hal-iodine-in-two-liquids cho thấy lí do. Orbital trống của $\ce{I2}$ thò ra ở hai đầu phân tử. Một cặp electron riêng của nguyên tử oxygen có thể ghé vào đó. Không có electron nào chuyển hẳn đi, nhưng mức trống bị đẩy lên một chút. Khe rộng ra, dải dời từ xanh lục về phía xanh lam, và màu còn lại là nâu. Các chất khí trong quả cầu không có láng giềng nào, nên ở đó ta thấy các phân tử đúng như chúng vốn có.

## Nguyên tố thứ năm {#sec:hal-astatine}

Dưới iodine là astatine (astatin). Nó có màu gì? Không ai biết, vì chưa ai từng thấy một mẩu nào. Mọi nguyên tử của nó đều phân rã. Với đồng vị sống lâu nhất, sau 8,1 giờ đã mất một nửa. Cả Trái Đất lúc nào cũng chỉ có chừng 0,07 g, luôn mới sinh ra và luôn đang mất đi [@rothe2013].

Vậy mà hai con số của nó được biết đến sáu chữ số. Chỉ cần một chùm nguyên tử riêng lẻ và ba tia laser. Lấy một electron ra khỏi nguyên tử astatine tốn 9,31751 eV [@rothe2013]. Đưa cho nó một electron thì được trả 2,41578 eV [@leimbach2020]. Trước công trình ấy, tất cả những gì người ta biết về astatine và ánh sáng đến từ một mẫu duy nhất nặng 70 nanôgam, nhẹ hơn một hạt bụi [@rothe2013].

::: figure fig:hal-astatine {fig=i1-11-astatine width=0.95}
Những gì ta biết về halogen thứ năm. Bên trái: nó mất đi nhanh đến đâu. Bên phải: năng lượng để lấy một electron ra khỏi một nguyên tử riêng. Điểm cuối cùng là astatine, còn màu của nó thì chưa có điểm nào.
:::

@fig:hal-astatine cho thấy nguyên tử ấy khớp với cột của mình đến mức nào. Nhưng màu là chuyện của phân tử và của chất rắn, mà chưa ai có đủ nguyên tử cho một màu. Dù vậy bạn vẫn dự báo được, miễn là thành thật ghi kèm một khoảng nghi ngờ. Bài thực hành @lab:hal-gaps-and-colours nhờ bạn làm việc đó.

::: figure fig:hal-check-which-colour {fig=i1-11-check-which-colour width=0.9}
Dùng cho phần tự kiểm tra: dải của một chất khí không có thật.
:::

::: check chk:four-colours
1. Bạn đoán chất khí trong @fig:hal-check-which-colour có màu gì? Khe của nó là bao nhiêu?
2. Có người nói: "Fluorine lấy đi ánh sáng có năng lượng *cao hơn* iodine, vậy màu của nó phải đậm hơn." Sai ở đâu?
3. Ánh sáng 700 nm chiếu vào chlorine. Nó có làm đứt được phân tử không? Bromine cần 193 kJ/mol. Ánh sáng xanh lục 530 nm có làm đứt được không?
4. Iodine trong alcohol có màu nâu. Ở đó khe rộng hơn hay hẹp hơn ở thể hơi?
:::

Màu đi theo kích thước, từng bước một, không có gì bất ngờ. Trong một cột của bảng, gần như mọi thứ đều đi như vậy. Mục sau có con số không chịu đi theo.
