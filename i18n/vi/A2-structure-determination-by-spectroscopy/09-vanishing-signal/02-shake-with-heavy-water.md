---
title: Lắc với nước nặng
source: content/A2-structure-determination-by-spectroscopy/09-vanishing-signal/02-shake-with-heavy-water.md
source_hash: 425d682a
translator: agent:vi-2026-12
reviewed_by: ""
---

## Hydrogen dời nhà {#sec:exh-swap}

Nước nặng là nước có hydrogen nặng. Mỗi phân tử của nó có hai nguyên tử deuterium, D, thay cho H. Hạt nhân của D có một proton và một neutron. Với nhà hoá học, nó là hydrogen, vì nó tạo ra những liên kết y như vậy. Với máy, nó là người lạ, vì nam châm nhỏ của nó có độ mạnh khác. Ở tần số mà proton trả lời, D im lặng. Vì thế mọi dung môi của các chương này đều được làm với D.

Bây giờ hãy cho một alcohol vào đó. Một OH và một phân tử nước làm việc mà acid và base lúc nào cũng làm: chuyền proton. Nguyên tử oxygen của alcohol nhận một $\ce{D+}$ từ láng giềng này và đưa $\ce{H+}$ của mình cho láng giềng khác (@fig:exh-steps). Các liên kết của bộ khung không bị đụng đến. Sau cùng, một alcohol đi vào và một alcohol đi ra:

$$ \ce{R-OH + D2O <=> R-OD + HOD}. $$ {#eq:exh-swap}

::: figure fig:exh-steps {fig=a2-09-swap-in-steps width=1}
Lần đổi chỗ gồm hai bước, với các electron vẽ bằng mũi tên. Trước hết một D đến: một cặp electron tự do của alcohol lấy nó từ $\ce{D3O+}$. Rồi H cũ đi: nước nặng lấy nó. Ở khoảng giữa, nguyên tử oxygen giữ cả hai.
:::

::: definition def:exh-chemical-exchange (Trao đổi hoá học) {lean="none: định nghĩa, không có gì để chứng minh"}
Trong **trao đổi hoá học**, một hạt nhân đổi chỗ hết lần này đến lần khác: nó đi từ phân tử này sang phân tử khác, hoặc từ chỗ này sang chỗ khác trong phân tử của nó. Các loại phân tử và số lượng của chúng luôn giữ nguyên.
:::

Câu cuối mới là câu lạ. Khi sự trao đổi đã cân bằng, không có gì xảy ra mà một cái cân, một nhiệt kế hay một máy đo pH có thể cho thấy. Thế mà các nguyên tử vẫn đi đây đi đó. Trong một cốc nước, không phân tử nào giữ hai proton của mình được lâu. Chỉ người nào đánh dấu được một nguyên tử mới thấy điều đó, và D chính là một dấu như thế.

@fig:exh-who-swaps cho bạn theo dõi việc này từng bước một.

::: figure fig:exh-who-swaps {fig=a2-09-who-swaps interactive=exh-who-swaps width=1}
Một phân tử ethanol giữa bảy phân tử nước nặng. Trong bản web, bạn đi tới từng lần đổi một. Các hydrogen trên carbon không bao giờ dời đi. Hydrogen trên oxygen đến rồi đi, và sau nhiều bước, nguyên tử oxygen phần lớn thời gian giữ một D. Bạn cặp của mỗi bước được chọn bằng cách bốc thăm.
:::

Hãy theo dõi H. Nó đã ở trên alcohol. Bây giờ nó ở trên một phân tử nước, và ở bước kế tiếp có thể ở trên một phân tử nước khác. Nó không hề biến mất. Nó vẫn trả lời, nhưng trong một ngôi nhà khác, và ngôi nhà ấy tên là HOD.

## Một giọt là đủ {#sec:exh-one-drop}

Alcohol có lấy lại được H của mình không? Đôi khi có. Mỗi lần đổi là một lần bốc thăm, và điều đáng kể là trong nồi có bao nhiêu H và bao nhiêu D.

::: example ex:exh-one-drop (Tín hiệu còn lại bao nhiêu?)
Một ống chứa 10 mg 2-phenylethanol trong chloroform có deuterium. Một giọt nước nặng 0,05 mL rơi vào. Khi mọi thứ đã trộn đều, phần còn lại của tín hiệu OH lớn bao nhiêu?

*Các hydrogen đổi chỗ được.* Khối lượng mol là 122,2 g/mol, nên có $10/122{,}2 = \qty{0.082}{mmol}$ OH, mỗi nhóm một H.

*Các nguyên tử D.* Giọt nước cân nặng $0{,}05 \times 1{,}11 = \qty{0.055}{g}$. Với 20,0 g/mol thì đó là 2,77 mmol, và mỗi phân tử có hai D: 5,5 mmol.

*Chia nồi.* Mọi nguyên tử đổi chỗ được đều trộn ngẫu nhiên. Phần của H là
$$ \frac{\qty{0.082}{}}{\qty{0.082}{} + \qty{5.5}{}} = \qty{0.015}{}. $$

Vậy còn lại 1,5 phần trăm tín hiệu, và không ai thấy nó trong nhiễu. Ở đây chúng tôi đã coi như một nguyên tử oxygen giữ H và D ngang nhau. Điều đó gần đúng, và với một giọt nước thì như thế là đủ tốt.
:::

Còn H thì sao? Bây giờ nó ngồi trong HOD. Trong nước nặng, vạch của nó đứng ở 4,79 ppm [@fulmer2010]. Vậy giọt nước lấy đi một tín hiệu và có thể mang đến một tín hiệu khác, gần 4,8 (@fig:exh-after-drop). Khi dung môi là chloroform, phần lớn nước nổi lên trên thành một lớp riêng.

::: figure fig:exh-after-drop {fig=a2-09-after-the-drop width=1}
Trước và sau giọt nước. OH ở 2,6 rời đi, vạch của HOD ở 4,8 đến, còn $\ce{CH2}$ và $\ce{CH3}$ ở lại chỗ cũ. Các đường cong được tính cho ethanol; chỗ của OH và diện tích của nước là tự đặt cho trang này.
:::

::: figure fig:exh-three-views {fig=a2-09-three-views-swap width=1}
Lần lắc ấy dưới ba góc nhìn: (a) tờ phổ cho thấy gì, (b) hai phân tử làm gì, (c) ta viết nó thế nào.
:::

## Ai tham gia, và ai không {#sec:exh-who-takes-part}

Một hydrogen trên oxygen có bạn cặp mang những cặp electron tự do, và liên kết giữa O và H phân cực. Vì vậy một proton đi sang được mà cần rất ít trợ giúp. Với N và S cũng thế. Một hydrogen trên carbon không có gì trong số đó. Carbon không có cặp electron tự do nào để nhận proton mới, và nó không thả proton cũ ra. Liên kết ấy mở được, như bạn đã biết từ Tập O1, nhưng không phải bằng một giọt nước trong một giây.

| Hydrogen trên | Một giọt nước nặng có lấy nó đi không? |
| --- | --- |
| O, như trong alcohol, phenol hay acid | có, nhanh bằng thời gian nhà hoá học lắc ống |
| N, như trong amine | có |
| N bên cạnh C=O, như trong amide | có, nhưng có thể mất nhiều phút hoặc nhiều giờ |
| S, như trong thiol | có |
| C của một mạch, một vòng hay một aldehyde | không |
| C bên cạnh C=O | không, nếu chỉ có giọt nước; chậm, nếu có acid hoặc base |

Table: Nước nặng làm gì với một hydrogen. Các từ "có" và "không" nói về một tờ phổ được đo trong vòng vài phút. {#tbl:exh-who}

Các hàng có "nhiều giờ" và "chậm" không phải là điểm yếu của phương pháp. Chúng là thêm những manh mối nữa. Một hydrogen rời đi sau một giờ ở một chỗ khác với một hydrogen rời đi ngay lập tức.

::: check chk:exh-what-goes
@fig:exh-check-goes có năm phân tử. Hãy đánh dấu mỗi hydrogen mà một giọt nước nặng lấy đi. Trong mỗi phân tử có bao nhiêu hydrogen như thế?
:::

::: figure fig:exh-check-goes {fig=a2-09-check-what-goes width=1}
Cho @chk:exh-what-goes. Năm phân tử, từ A đến E. Các hydrogen trên carbon không được vẽ, như mọi khi trong công thức khung.
:::

## Cái cân cũng thấy {#sec:exh-mass-of-a-swap}

Một nguyên tử D nặng 2,0141 u, và một nguyên tử H nặng 1,0078 u. Hiệu là 1,0063 u. Nhà hoá học nào lấy chất ấy ra khỏi nước nặng rồi đưa vào máy đo phổ khối lượng sẽ thấy phân tử đã nặng thêm, mỗi hydrogen đã đổi chỗ thì thêm một đơn vị.

::: example ex:exh-mass-of-a-swap (Đếm các nhóm OH trên cái cân)
Benzene-1,2-diol, $\ce{C6H6O2}$, có ion phân tử ở 110. Sau khi ngâm trong nước nặng, ion ấy đứng ở 112. Bạn đọc ra điều gì?

*Đếm.* $112 - 110 = 2$. Hai hydrogen đã đổi chỗ, nên có hai hydrogen trên O, N hoặc S.

*Khối lượng chính xác.* $\ce{C6H6O2}$ có 110,0368 u. Với hai D, nó có $110{,}0368 + 2 \times 1{,}0063 = \qty{112.0493}{u}$.

*Thử với công thức.* Có hai nguyên tử oxygen và không có N, nên cả hai hydrogen đều ở trên O. Bốn hydrogen kia ở trên vòng, và chúng đã ở lại.
:::

::: figure fig:exh-mass {fig=a2-09-mass-after-the-swap width=1}
Ion phân tử của ba chất, trước và sau khi ngâm trong nước nặng: phenol có một OH, benzene-1,2-diol có hai, benzene-1,2,3-triol có ba. Tính từ các công thức; các cột nhỏ của $\ce{^{13}C}$ được bỏ qua, và chúng tôi coi như mọi hydrogen đổi được đều đã đổi.
:::

Bây giờ hai nhân chứng không quen biết nhau kể cùng một câu chuyện. Tờ phổ proton nói: "một tín hiệu đã mất, và diện tích của nó là một". Cái cân nói: "thêm một đơn vị". Khi hai bên khớp nhau, bạn có thể ghi "một OH". Nếu công thức chỉ có một nguyên tử oxygen, điều này gạch bỏ mọi ether. Có hai nguyên tử oxygen thì không: một nguyên tử có thể ngồi trong một OH và nguyên tử kia trong một ether, như ở vanillin. Hồng ngoại là nhân chứng thứ ba: ngọn đồi rộng của liên kết O-H ở gần 3300 cm⁻¹ dời đến khoảng 2400 cm⁻¹, vì nguyên tử nặng hơn dao động chậm hơn (Chương 5).

Nhưng hãy nhìn dải DMSO của @fig:exh-opening một lần nữa. Nếu các hydrogen trên oxygen hay đi đây đi đó như vậy, làm sao một trong số chúng lại cho một tín hiệu sắc nét ở một chỗ cố định? Và nếu nó làm được, vì sao chỗ ấy là 10,26 trong bản ghi này và 1,69 trong bản ghi khác?
