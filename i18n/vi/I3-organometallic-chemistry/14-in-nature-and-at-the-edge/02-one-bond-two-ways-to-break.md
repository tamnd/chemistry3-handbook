---
title: Một liên kết, hai cách đứt
source: content/I3-organometallic-chemistry/14-in-nature-and-at-the-edge/02-one-bond-two-ways-to-break.md
source_hash: 954761cb
translator: agent:vi-2026-12
reviewed_by: ""
---

Một liên kết giữ hai electron. Khi nó đứt, phải có ai đó lấy chúng. Có bao nhiêu cách chia hai vật cho hai bạn ghép?

## Đứt đều, hoặc đứt lệch {#sec:cbl-in-halves}

::: figure fig:cbl-ways {fig=i3-14-in-halves-or-to-one-side width=1}
Ba kết cục của một liên kết. Ở trên là đứt đều. Ở giữa, cả hai electron ở lại với kim loại, và carbon sang với một bạn ghép khác. Ở dưới, cả hai electron đi theo nguyên tử carbon. Cái vòng được vẽ thành một thanh dẹt.
:::

::: definition def:cbl-two-ways-to-break (Hai cách đứt của một liên kết kim loại với carbon) {lean="none: một định nghĩa, không có gì phải chứng minh"}
Một liên kết giữa một kim loại và một nguyên tử carbon *đứt đều* khi mỗi bạn ghép giữ một electron. Nó *đứt lệch* khi một bạn ghép giữ cả hai. Theo cách thứ hai, cặp electron có thể ở lại trên kim loại hoặc đi theo nguyên tử carbon.
:::

Cách thứ nhất là sự phân cắt đồng li của O1 (@def:rad-homolysis). Nó để lại một gốc tự do của carbon, và kim loại có thêm một electron so với trạng thái oxi hoá trước đó. Cách thứ hai có hai dạng, vậy có ba kết cục.

::: figure fig:cbl-three-numbers {fig=i3-14-three-oxidation-numbers width=1}
Cobalt sau mỗi kết cục trong ba kết cục: số oxi hoá, số electron d và số đếm của nó, khi base ở nguyên chỗ và khi base đi mất.
:::

Tế bào sống dùng hai cách đầu [@wikipediacobalamin2026]. Một enzyme có dạng mang đường làm liên kết đứt đều, và gốc tự do của carbon lấy một nguyên tử hydrogen từ một phân tử khác. Thế là bắt đầu một chuỗi giai đoạn mà một gốc tự do làm được, còn một acid hay một base thì khó khởi đầu hơn. Một enzyme có dạng methyl cho nhóm methyl đi như thể nó là $\ce{CH3+}$, và cả hai electron ở lại trên cobalt. Cách thứ ba, với $\ce{CH3-}$, là cách của các kim loại phân cực ở Chương 9. Chúng tôi không tìm thấy enzyme nào được cho là dùng nó.

Bạn đã gặp cách thứ hai từ phía bên kia. Đó là một phản ứng cộng oxi hoá chạy ngược (@def:oxa-oxidative-addition). Cobalt đi từ +3 về +1, và nguyên tử carbon tìm cặp electron của một bạn ghép mới.

## Nhiệt và lòng kiên nhẫn {#sec:cbl-heat}

Liên kết ấy mạnh bao nhiêu? Với dạng mang đường, trong nước, muốn làm nó đứt đều thì tốn 31,4 kcal/mol, tức là 131 kJ/mol [@tsybizova2023]. Bây giờ đến dự đoán.

::: example ex:cbl-heat-and-patience (Nó bền được bao lâu?)
*Cho biết.* 131 kJ/mol, 37 °C, tức là 310,15 K.

*Lần thử thứ nhất.* Hãy coi con số ấy là năng lượng tự do hoạt hoá. Định luật Eyring (@law:pas-eyring) cho

$$ k = \frac{k_\mathrm{B}T}{h}\,\mathrm{e}^{-\Delta G^{\ddagger}/RT} = 6.46 \times 10^{12}\ \mathrm{s^{-1}} \times \mathrm{e}^{-50.8} = 5.6 \times 10^{-10}\ \mathrm{s^{-1}} . $$

Chu kì bán huỷ là $0{,}693/k = 1{,}24 \times 10^{9}$ s, khoảng 39 năm.

*Nghĩ lại.* Độ mạnh của một liên kết là một lượng nhiệt. Nó không phải năng lượng tự do. Khi một liên kết đứt, hai mảnh trước đó bị buộc vào nhau nay được tự do, và điều đó giúp một tay. Giả sử entropy hoạt hoá là $+30$ J mol⁻¹ K⁻¹. Con số này do chúng tôi chọn, không ai đo nó cho trang này. Khi đó

$$ \Delta G^{\ddagger} = 131 - 310.15 \times 0.030 = 121.7\ \mathrm{kJ/mol} , $$

và chu kì bán huỷ là khoảng 1,1 năm.

*Ta được phép nói gì.* Tính bằng năm. Không phải bằng giờ, và không phải một triệu năm. Thừa số gần bốn mươi giữa hai kết quả là cái giá của một con số mà ta không biết.
:::

Nếu bạn viết "vài năm", bạn đã đúng. Nếu bạn viết "vài giờ", bạn có nhiều bạn đồng hành, vì "một phần ba của một liên kết C−C" nghe như là ít. Nhưng tốc độ đi theo số mũ, và 131 gấp năm mươi lần $RT$ của cơ thể. (Còn ở 100 °C, cách tính thứ nhất cho 2,2 ngày.)

::: figure fig:cbl-slide {fig=i3-14-slide-the-strength width=1 interactive=slide-the-strength}
Chu kì bán huỷ ở 37 °C theo độ mạnh của liên kết, khi độ mạnh được coi là năng lượng tự do hoạt hoá. Trục bên trái tăng theo luỹ thừa của mười. Trên màn hình, bạn dời độ mạnh và đọc chu kì bán huỷ cùng bước sóng dài nhất của ánh sáng còn đủ năng lượng.
:::

Trong chất khí, không có chút nước nào, một dạng họ hàng không có base giữ chặt hơn, với 41 kcal/mol hay 172 kJ/mol. Bên trong một enzyme, liên kết đứt nhanh đến mức ở đó nó chỉ có thể có giá dưới 16 kcal/mol, hay 67 kJ/mol [@tsybizova2023].

::: figure fig:cbl-water-gas {fig=i3-14-water-gas-enzyme width=1}
Một loại liên kết trong ba môi trường. Với enzyme, đó là một giới hạn trên suy từ tốc độ, và vạch mảnh là một giá trị tính ra [@tsybizova2023; @marsh2012]. Phân tử trong chất khí không có base ở dưới.
:::

::: example ex:cbl-what-the-enzyme-does (Một liên kết rẻ hơn đáng giá bao nhiêu?)
*Cho biết.* 131 kJ/mol trong nước, 67 kJ/mol trong enzyme, 37 °C.

*Tỉ số của các tốc độ,* nếu cả hai con số là năng lượng tự do hoạt hoá và mọi thứ khác như nhau:

$$ \frac{k_\text{enzyme}}{k_\text{nước}} = \mathrm{e}^{(131 - 67) \times 1000/(8.314 \times 310.15)} = \mathrm{e}^{24.8} \approx 6 \times 10^{10} . $$

*Tính theo thời gian.* Việc mất 39 năm trong nước thì mất 0,02 s trong enzyme.

*So sánh.* Bài báo mà chúng tôi lấy hai con số ấy nói đến khoảng $10^{12}$ cho các enzyme này [@tsybizova2023]. Ước lượng của chúng ta nhỏ hơn. Con số 67 là một giới hạn trên, vậy thừa số thật có thể lớn hơn của chúng ta.
:::

Làm sao một protein có thể làm cho một liên kết rẻ đi? Nó không thay đổi được cobalt và carbon là gì. Nhưng nó có thể giữ *cả* phân tử trong một hình dạng căng trước khi đứt, và sau khi đứt thì sức căng không còn. Các phép tính cho một enzyme trao phần lớn nhất cho protein, nó bẻ cong phân tử đường ở chỗ nối với cobalt [@marsh2012]. Trong phép tính ấy, việc đứt chỉ tốn khoảng 4 kcal/mol. Còn các phép đo nói rằng trong enzyme này, liên kết và hai nửa của nó ở trong cân bằng, gần như một với một [@marsh2012]. Cho đến lúc đó chưa ai thấy gốc tự do của phân tử đường trong một enzyme, cũng bài tổng quan năm 2012 ấy nói. Nó có mặt trong một khoảng thời gian quá ngắn.

## Cái nút bần và cái chai {#sec:cbl-cork}

::: figure fig:cbl-cork {fig=i3-14-cork-in-a-bottle width=1}
Chuyện gì xảy ra với hai nửa. Ở chỗ thoáng, chúng có thể rời nhau. Trong một cái túi hẹp, chúng ở cạnh nhau và có thể nối lại, hoặc gốc tự do lấy một nguyên tử hydrogen từ vị khách.
:::

Hãy rút cái nút bần khỏi một cái chai nằm trong ngăn kéo đầy những thứ khác. Nó sẽ không đi xa, và thường rơi trở lại. Một gốc tự do trong chất lỏng cũng gặp phiền toái như thế. Các phân tử dung môi đứng quanh nó như một cái lồng. Trong túi của một enzyme, các bức vách còn ở gần hơn nữa [@marsh2012].

Vậy "liên kết đứt" và "các mảnh đã đi mất" là hai biến cố. Liên kết có thể đứt nhiều lần trước khi một gốc tự do thoát ra hoặc tìm được một bạn ghép. Ai đếm những mảnh đã thoát được thì chỉ thấy biến cố thứ hai.

## Ánh sáng có đủ {#sec:cbl-light}

Các tinh thể đỏ của Hodgkin không chịu được ánh sáng. Một tia đỏ hay một tia lục có phá được liên kết này không?

::: example ex:cbl-light-is-enough (Ánh sáng nào có đủ năng lượng?)
*Cho biết.* 131 kJ cho một mol liên kết.

*Cho một liên kết:* $131\,000 / (6{,}022 \times 10^{23}) = 2{,}18 \times 10^{-19}$ J.

*Sóng dài nhất* còn mang được chừng ấy:

$$ \lambda = \frac{hc}{E} = \frac{6.626 \times 10^{-34} \times 2.998 \times 10^{8}}{2.18 \times 10^{-19}} = 9.1 \times 10^{-7}\ \mathrm{m} . $$

*Bằng lời.* 910 nm là ánh sáng hồng ngoại mà mắt bạn không thấy. *Mọi* photon nhìn thấy được đều có thừa đủ.
:::

::: figure fig:cbl-light {fig=i3-14-light-breaks-it width=1}
Một mol photon mang bao nhiêu, cho từng màu, bên cạnh độ mạnh của liên kết trong nước. Hai vạch là các màu của những thí nghiệm trong bài.
:::

Bây giờ hãy cẩn thận. *Có đủ là một điều kiện. Nó không phải một lời hứa.* Trước hết phân tử phải nhận lấy photon, rồi năng lượng phải tìm được đường vào đúng liên kết này. Nó có những lối khác: thành nhiệt, hoặc trở ra thành ánh sáng.

Các thí nghiệm cho thấy điều này quan trọng đến đâu. Người ta chiếu vào methylcobalamin trong nước một chớp sáng tím ngắn, 400 nm. Trong 27 phần trăm sản phẩm, liên kết đã đứt đều, và cobalt có số oxi hoá +2. Trong 73 phần trăm còn lại, nó vẫn là +3. Với ánh sáng lục 520 nm, chớp sáng chỉ làm ra dạng thứ hai này [@liuhui2014].

Đó là gì? Một bài báo gọi nó là một lần đứt lệch [@liuhui2014]. Nhóm đã đo nó bằng ánh sáng lục viết về một trạng thái sống ngắn, trong đó nhóm methyl vẫn còn liên kết. Từ trạng thái này, sau đó liên kết mới đứt đều [@cole2002]. Vậy một mol photon lục mang 230 kJ/mol, gần gấp đôi cái mà việc đứt đều cần, thế mà phân tử vẫn đi đường vòng. Ở người chị em mang đường, cả hai màu dẫn đến cùng những sản phẩm [@liuhui2014].

Vậy màu chọn *con đường*, chứ không chỉ quyết định có gì xảy ra hay không. Những người tìm ra điều này không giải thích nó bằng độ mạnh của liên kết. Họ hỏi ánh sáng đã nâng electron nào lên, và vào đám mây nào.

::: check chk:cbl-which-way
::: figure fig:cbl-check-way {fig=i3-14-check-which-way width=1}
Ba lần đứt của một liên kết giữa một kim loại và một nguyên tử carbon. Các mũi tên đã vẽ, các sản phẩm đã có tên, còn các con số trên kim loại thì thiếu.
:::

1. Lần nào trong ba lần là đứt đều?
2. Trước khi đứt, kim loại có số oxi hoá +3. Hãy cho biết số ấy sau khi đứt trong từng trường hợp.
3. Trong trường hợp nào mảnh carbon có thể bị một phân tử có cặp electron tự do bắt lấy?
4. Một chớp sáng 700 nm mang 171 kJ/mol. Có người viết: "Con số đó lớn hơn 131, vậy liên kết đứt." Câu này thiếu điều gì?
:::
