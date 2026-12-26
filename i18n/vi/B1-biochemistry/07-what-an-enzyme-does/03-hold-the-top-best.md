---
title: Giữ đỉnh chặt nhất
source: content/B1-biochemistry/07-what-an-enzyme-does/03-hold-the-top-best.md
source_hash: ea760823
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn muốn dựng một enzyme. Có người đưa cho bạn một cái túi vừa khít với cơ chất, nhóm nào cũng có bạn cặp, và không chỗ nào hở. Bạn có nhận không?

## Vừa khít thì chẳng làm được gì {#sec:enz-perfect-fit}

Hãy nghĩ đến một cái que phải gãy. Người ta đóng một cái hộp vừa khít với cái que thẳng, và cái hộp giữ chặt que từ mọi phía. Trong cái hộp này que dễ gãy hơn hay khó gãy hơn? Khó hơn. Muốn gãy thì que phải cong, mà cái hộp không cho nó cong. Một cái hộp có lòng *cong* thì khác. Nó giữ cái que thẳng không ra sao, và nó giữ que chặt nhất đúng vào lúc que sắp gãy.

Phân tử không phải là que, nhưng năng lượng kể cùng một câu chuyện (@fig:enz-fits-top). Khi cơ chất đi vào một cái túi hợp với nó, nó đi xuống một thung lũng. Từ đáy thung lũng này, đường lên đỉnh *dài* hơn trước. Nếu chính cái đỉnh không được giữ, thì phản ứng ở trong túi còn chậm hơn ở trong nước.

::: figure fig:enz-fits-top {fig=b1-07-fits-the-top width=1}
Hai cái túi cho một cơ chất, và giản đồ của chúng. Túi thứ nhất giữ cơ chất chặt nhất, và ngọn đồi cao lên. Túi thứ hai giữ chặt nhất hình dạng ở đỉnh đồi, và ngọn đồi thấp xuống. Đường màu xám là phản ứng trong nước. Hình vẽ, không phải số đo.
:::

Vậy câu hỏi không phải là túi giữ S chặt đến đâu. Câu hỏi là *túi giữ đỉnh chặt hơn bao nhiêu*. Ở đỉnh đồi, các liên kết đang nửa mở nửa khép, một điện tích đã dời chỗ, một nguyên tử carbon phẳng đã bắt đầu dựng lên. Cái túi phải vừa với hình dạng ấy.

## Thừa số trong một công thức {#sec:enz-factor-formula}

Ta hãy cho những điều ấy thành con số. Giả sử túi làm S bền thêm một năng lượng $g_\mathrm{S}$, và làm hình dạng ở đỉnh bền thêm $g_\mathrm{top}$. Khi không có enzyme, ngọn đồi là $\Delta G^\ddagger_\mathrm{un}$. Trong túi, đáy đã hạ xuống $g_\mathrm{S}$ và đỉnh đã hạ xuống $g_\mathrm{top}$. Vậy bây giờ ngọn đồi là
$$ \Delta G^\ddagger_\mathrm{cat} = \Delta G^\ddagger_\mathrm{un} - (g_\mathrm{top} - g_\mathrm{S}) . $$
Phần trong ngoặc ta gọi là $\Delta\Delta G$, đọc là "đenta đenta G", vì nó là hiệu của hai hiệu. Mỗi ngọn đồi cho một hằng số tốc độ (@eq:hil-from-height-to-k), và trong tỉ số thì mọi thứ giản ước hết, chỉ còn phần này:

$$ \frac{k_\mathrm{cat}}{k_\mathrm{un}} = e^{\Delta\Delta G/RT}, \qquad \Delta\Delta G = g_\mathrm{top} - g_\mathrm{S} . $$ {#eq:enz-factor}

Đây là dòng có ích nhất của cả chương. Hãy đọc nó từ phải sang trái. *Một enzyme giỏi đúng bằng hiệu giữa hai cách giữ.* Tăng cả hai lên cùng một lượng, thì một enzyme đã đầy không nhanh hơn chút nào.

::: example ex:enz-million (Một triệu lần giá bao nhiêu?)
Ở 25 °C, một thừa số một triệu cần bao nhiêu kJ/mol? Như thế là mấy liên kết hydrogen?

*Lời giải.* Từ @eq:enz-factor
$$ \Delta\Delta G = RT \ln 10^6 = \qty{2.479}{kJ/mol} \times \qty{13.8}{} = \qty{34.2}{kJ/mol} . $$
Một liên kết hydrogen đáng giá 6 đến \qty{30}{kJ/mol}. Vậy từ hai đến sáu liên kết là đủ, nếu chúng có mặt *ở đỉnh* chứ không phải ở thung lũng.

*Kiểm tra.* Một thừa số mười là \qty{5.7}{kJ/mol}, và sáu lần như thế là \qty{34.2}{kJ/mol}.
:::

Có lẽ như thế ít hơn bạn nghĩ. Chỉ một liên kết đơn giữa hai nguyên tử carbon đã có chừng mười lần ngần ấy. Phần còn lại là việc của số mũ (@fig:enz-factor-energy).

::: figure fig:enz-factor-energy {fig=b1-07-factor-to-energy width=0.95}
Thừa số theo năng lượng, ở 25 °C. Trên một thang gồm các luỹ thừa của mười, đó là một đường thẳng. Có ba dấu: thừa số mười, thừa số một triệu, và hai mươi tỉ ở đầu chương. Tính ra.
:::

## Một cái hố sâu chẳng giúp gì {#sec:enz-deep-hole}

Giả sử một thay đổi trong túi cho cơ chất thêm một liên kết hydrogen, đáng giá \qty{12}{kJ/mol}. Cái đỉnh không hề biết đến nó. Chuyện gì xảy ra với $k_\mathrm{cat}$? Đáy thung lũng chìm xuống, đỉnh đứng yên, và ngọn đồi cao thêm \qty{12}{kJ/mol} (@fig:enz-deeper). Một enzyme đã đầy bây giờ *chậm* đi $e^{12/2{,}479} = 127$ lần.

::: figure fig:enz-deeper {fig=b1-07-deeper-hole-is-no-help width=1}
Vẫn đỉnh ấy với hai thung lũng ở phía trước. Trong thung lũng sâu hơn, cơ chất nằm chắc hơn, và nó phải leo xa hơn. Hình vẽ, không phải số đo.
:::

Còn khi phần lớn các túi đang trống, vì có ít cơ chất? Khi đó lối đi bắt đầu ở ngoài, từ S tự do. Lúc ấy thung lũng trên đường sâu bao nhiêu cũng không quan trọng, chỉ có cái đỉnh là đáng kể. Vậy một cái hố sâu hơn ở đây không giúp gì, và khi enzyme đã đầy thì nó còn có hại. Chương 8 của tập này tháo chuyện ấy ra bằng một đồ thị.

Thế thì túi giữ cơ chất để làm gì? Cần giữ một ít, để đúng vị khách đi vào và ở lại đủ lâu. Một ít là bao nhiêu? Chương 8 của tập này đo điều đó.

## Những kJ ấy từ đâu ra? {#sec:enz-sources}

Một phân tử ở trên đỉnh chừng $10^{-13}$ giây, tức là thời gian $h/(k_\mathrm{B}T)$ trong phương trình Eyring (@eq:pas-eyring). Không ai cho nó vào lọ được. Nhưng người ta biết hình dạng của nó đủ rõ để nói cái gì giữ được nó. Có bốn cách, và phần lớn enzyme dùng cả bốn.

- *Mọi thứ đã ở đúng chỗ.* Trong nước, hai bạn cặp phải gặp nhau đã, mà lại phải đúng hướng. Trong túi, chúng nằm cạnh nhau. Điều này có ích, nhưng nó có giới hạn. @exr:enz-two-groups cho thấy nó không thể đem lại mười luỹ thừa của mười.
- *Một điện tích gặp bạn cặp của nó.* Ở trên đỉnh, thường có một nguyên tử mang một điện tích mà trước đó nó không có. Một dấu cộng hay một nhóm N-H của túi nằm đúng chỗ ấy.
- *Có sẵn một proton trong tầm tay.* Một mạch bên cho một proton, hay nhận một proton, đúng lúc cần. Trong nước ở pH 7, một $\ce{H+}$ hay $\ce{OH-}$ tự do là của hiếm.
- *Một con đường khác.* Trong một thời gian ngắn, enzyme tạo một liên kết với một mảnh của cơ chất. Một ngọn đồi cao thành hai ngọn đồi thấp hơn.

Mục sau cho thấy cả bốn cách trong một enzyme.

Như thế đi được xa đến đâu? Wolfenden và nhóm của ông đã đo xem vài phản ứng của sự sống mất bao lâu khi *không* có enzyme (@fig:enz-slow). Không ai chờ được hàng thế kỉ. Vậy một con số như thế đến từ nước nóng, nơi theo dõi được phản ứng, rồi một phép tính dẫn về lại 25 °C [@wolfenden2008]. Phản ứng chậm nhất là một bước trên đường làm ra các chữ của DNA. Trong nước, chu kì bán huỷ của nó là 78 triệu năm [@radzicka1995]. Khi có enzyme của nó thì là 18 mili giây [@wikipediaompdecarboxylase2026]. Đó là một thừa số $1{,}4 \times 10^{17}$, tức là \qty{98}{kJ/mol}.

::: figure fig:enz-slow {fig=b1-07-slow-reactions-list width=1}
Chu kì bán huỷ trong nước trung tính ở 25 °C, không có enzyme: hai phosphate [@radzicka1995], đường mía [@wolfenden2008] và một mối nối của protein [@milo2015e]. Đường màu lục là một vòng của một enzyme bình thường. Mỗi bậc dài gấp mười lần.
:::

Cũng bài báo ấy nói enzyme giữ cái đỉnh chặt đến đâu. Hằng số nằm dưới \qty{5e-24}{mol/L} [@radzicka1995]. Hãy nhân với số Avogadro. Đó là *ba phân tử trong một lít*. Nếu mua được những cái đỉnh, thì ba cái tự do trong một lít là đủ để giữ cho một nửa số túi luôn đầy.

::: example ex:enz-heat-instead (Nhiệt có làm được không?)
Một phản ứng có ngọn đồi cao \qty{80}{kJ/mol}. Bạn không có enzyme, chỉ có một cái bếp. Từ 25 lên 37 °C, phản ứng nhanh lên bao nhiêu lần? Muốn có thừa số một triệu thì bạn cần nhiệt độ nào?

*Lời giải.* Ta lấy ngọn đồi làm năng lượng hoạt hoá $E_\mathrm{a}$ trong phương trình Arrhenius (@eq:fas-arrhenius-two-point). Từ \qty{298.15}{K} đến \qty{310.15}{K}, nó cho
$$ \exp\left[\frac{80\,000}{\qty{8.314}{}}\left(\frac{1}{\qty{298.15}{}} - \frac{1}{\qty{310.15}{}}\right)\right] = \qty{3.5}{} . $$
Muốn được một triệu thì dấu ngoặc chứa hai nhiệt độ phải bằng $\ln 10^6 \times 8{,}314/80\,000 = \qty{1.436e-3}{1/K}$. Vậy $1/T = 3{,}354 \times 10^{-3} - 1{,}436 \times 10^{-3} = \qty{1.918e-3}{1/K}$, và $T = \qty{521}{K}$, tức là 248 °C.

*Kiểm tra.* Một quy tắc của nhà bếp nói "thêm mười độ, nhanh lên hai đến bốn lần". Mười hai độ và 3,5 lần thì hợp với quy tắc này.
:::

Ở 248 °C không có tế bào nào, và cũng không có nước lỏng trong một cái nồi mở. Hơn nữa, nhiệt làm *mọi* phản ứng nhanh lên, cả những phản ứng bạn không muốn. Enzyme làm việc ở 37 °C, và nó làm *một* phản ứng nhanh lên.

::: check chk:hold-the-top-best
1. Túi A giữ S với \qty{30}{kJ/mol} và giữ đỉnh với \qty{40}{kJ/mol}. Túi B giữ chúng với 10 và \qty{35}{kJ/mol}. Khi đầy thì túi nào nhanh hơn?
2. @fig:enz-check-hill có hai ngọn đồi. Ở 25 °C, phản ứng thứ hai nhanh hơn bao nhiêu lần?
3. Một enzyme giữ cơ chất và giữ đỉnh chặt như nhau. Nó nhanh hơn nước bao nhiêu lần?
4. Một phân tử trông giống đỉnh đồi, nhưng nó bền và không phản ứng. Trong túi của enzyme nó sẽ làm gì?
:::

::: figure fig:enz-check-hill {fig=b1-07-check-speed-from-hill width=0.95}
Cho câu kiểm tra 2. Hai giản đồ trên cùng một thang. Ngọn đồi của giản đồ thứ nhất cao 90 kJ/mol, ngọn đồi của giản đồ thứ hai cao 67 kJ/mol.
:::
