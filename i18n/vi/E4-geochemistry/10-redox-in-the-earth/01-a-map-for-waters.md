---
title: Một tấm bản đồ cho các thứ nước
source: content/E4-geochemistry/10-redox-in-the-earth/01-a-map-for-waters.md
source_hash: "d06cd6d3"
translator: agent:vi-2026-12
reviewed_by: ""
---

## Hai điện tích, hai số phận {#sec:rbd-two-charges}

Sắt trong lòng đất phần lớn là một trong hai ion. $\ce{Fe^2+}$ tan vào nước. $\ce{Fe^3+}$ giữ lấy các ion oxide và kết tủa thành chất rắn, trừ khi nước là một acid mạnh. Vậy chỉ một electron quyết định một nguyên tử sắt sẽ đi hay ở.

::: figure fig:rbd-three-views {fig=e4-10-three-views-red-skin width=1}
Một hạt đỏ theo ba cách nhìn: bạn thấy gì, các ion làm gì, và nhà hoá học viết thế nào. Lớp vỏ được vẽ dày hơn thật rất nhiều.
:::

Electron không biến mất. Cứ bốn ion sắt thì có một phân tử $\ce{O2}$ nhận bốn electron:
$$ \ce{4Fe^2+(aq) + O2(g) + 4H2O(l) -> 2Fe2O3(s) + 8H+(aq)}. $$ {#eq:rbd-red}
Hãy nhìn vế phải. Khi sắt tan thành gỉ, acid cũng sinh ra. Ta sẽ cần điều này ở @sec:rbd-yellow-stone.

Mỗi ion bền ở đâu? Bạn đã vẽ tấm bản đồ cho câu hỏi ấy ở Tập P7 (@def:pou-map). Ở đó, điểm trên bản đồ là một mẩu ống sắt. Ở đây nó là một thứ nước, cùng với mọi thứ tan trong nước. pH cho biết có bao nhiêu ion hydrogen. Điện thế $E$ cho biết nước kéo electron ra khỏi các chất mạnh đến đâu. $E$ cao nghĩa là trong nước có thứ nhận electron, và thứ ấy thường là oxygen.

::: figure fig:rbd-map-with-stones {fig=e4-10-map-with-stones width=1}
Bản đồ của sắt ở 25 °C với $10^{-6}$ mol/L sắt tan, tính từ [@wagman1968] như trong Tập P7, và mỗi vùng có một hòn đá. Kim loại cần một điện thế nằm dưới đường hydrogen, nên hầu hết các khối đá không có nó. Vòng xanh lục: ở đây sắt nằm dưới dạng $\ce{Fe^2+}$ trong khoáng vật xanh lục hoặc trong nước trong.
:::

Tấm bản đồ này chỉ biết sắt và nước. Cho nó thêm sulfur, và một vùng $\ce{FeS2}$ mở ra ở phần dưới. Cho nó carbonate, và một vùng $\ce{FeCO3}$ mở ra ở pH cao hơn [@hem1985]. Bản đồ chỉ cho thấy những quốc gia mà người vẽ đã đưa vào.

## Sắt thôi tan ở đâu {#sec:rbd-iron-stops}

Trong chương này, một đường biên của bản đồ làm phần lớn công việc: đường giữa sắt tan và chất rắn màu đỏ:
$$ \ce{Fe2O3(s) + 6H+(aq) + 2e- -> 2Fe^2+(aq) + 3H2O(l)}. $$
Hai electron đi qua và sáu ion hydrogen tham gia, nên đường này dốc. Bạn đã tìm ra một đường như thế ở @ex:pou-leaning-line. Với một lượng sắt tan bất kì, nó là
$$ E = \qty{0.658}{} - \qty{0.1775}{}\,\mathrm{pH} - \qty{0.0592}{}\,\log\,[\ce{Fe^2+}], $$ {#eq:rbd-iron-line}
tính theo vôn ở 25 °C, với nồng độ tính theo mol/L. Phía trên đường, chất rắn đỏ bền. Phía dưới, sắt đi vào nước.

::: example ex:rbd-iron-stops (Trong hay đỏ?)
Một thứ nước ở pH 7 có $10^{-6}$ mol/L sắt. Đó là 56 µg trong một lít. Ở điện thế nào thì sắt kết tủa?

*Đường biên.* $E = 0{,}658 - 0{,}1775 \times 7 + 0{,}0592 \times 6 = \qty{-0.23}{V}$.

*Không khí làm được gì.* Nước cân bằng với không khí nằm gần đường trên của nước, ở +0,81 V với pH 7 (@law:pou-water-lines). Chỗ ấy cao hơn đường biên hơn một vôn. Vậy trong nước có không khí, chất rắn đỏ thắng tuyệt đối.

*Xuống được đến đâu?* Đường hydrogen nằm ở −0,41 V. Giữa −0,41 và −0,23 V có một dải mà nước còn bền và ngần ấy sắt vẫn tan. Chỉ nước không có oxygen mới xuống đến đó.

*Người hàng xóm màu đen.* Trên bản đồ, một cái nêm magnetite bắt đầu từ pH 6,75. Ở pH 7 nó hạ mép trên của dải xuống 0,01 V, còn −0,24 V. Ở đây ta bỏ qua nó.
:::

(Các con số là của Tập P7. Một bảng mới hơn cho $\ce{Fe^2+}$ một năng lượng khác [@robie1995], và với bảng ấy đường biên nằm ở −0,13 V. Chữ số thứ hai của một tấm bản đồ như thế tuỳ vào bảng số.)

Một thứ nước được chứa bao nhiêu sắt? Hãy lật phương trình lại:
$$ \log\,[\ce{Fe^2+}] = \frac{\qty{0.658}{} - \qty{0.1775}{}\,\mathrm{pH} - E}{\qty{0.0592}{}}. $$ {#eq:rbd-how-much}
Mỗi lần bạn xuống 0,0592 V, nước chứa được nhiều gấp mười. Mỗi lần pH lùi một đơn vị sang trái, nước chứa được nhiều gấp một nghìn.

::: figure fig:rbd-how-much-iron {fig=e4-10-how-much-iron-may-dissolve width=1 interactive=how-much-iron-may-dissolve}
Lượng sắt mà nước chứa được, ở ba giá trị pH. Bên phải vòng tròn, mỗi đường thuộc về $\ce{Fe2O3}$ và giảm một luỹ thừa của mười cho mỗi 0,0592 V. Bên trái vòng tròn, magnetite là chất rắn bền, và đường đi lên chậm hơn. Vạch đứt ở đầu trái mỗi đường là chỗ nước cho ra hydrogen. Tính từ @eq:rbd-iron-line và, với magnetite, từ [@wagman1968].
:::

## Năm thứ nước {#sec:rbd-five-waters}

Bây giờ hãy đặt những thứ nước có thật lên bản đồ.

::: figure fig:rbd-waters-on-the-map {fig=e4-10-waters-on-the-map width=1}
Chỗ của năm thứ nước. Khung của nước ngầm có các giới hạn mà Hem nêu cho nước có nhiều sắt tan [@hem1985]. Khung của sông Río Tinto có các điện thế đo được, với pH trung bình [@amils2014]. Mưa và biển là các vòng hở: chúng tôi tính chúng cho nước cân bằng với không khí. Bùn đen chỉ là một hướng, vì nguồn của chúng tôi không cho con số nào. Vạch đứt là đường biên của bùn nâu mới, tính từ [@hem1985] và [@wagman1968].
:::

*Mưa và biển* chạm vào không khí. Chúng nằm ở trên cao, một thứ ở pH 5,6 và một thứ gần pH 8,1. Sắt không ở lại trong chúng được.

*Nước ngầm* là chuyện khác. Mưa ngấm vào đất, và dọc đường các sinh vật nhỏ dùng hết oxygen của nó. Sau đó điện thế giảm xuống. John Hem đã đọc các bản phân tích nước cho Hoa Kỳ trong nhiều năm. Ông viết rằng khi ấy nước có pH 6 đến 8 có thể chứa đến 50 mg sắt trong một lít, và 1 đến 10 mg là chuyện thường gặp [@hem1985].

Đây là câu trả lời của ông cho dự đoán của bạn. Ông nói rằng thứ nước ấy trong khi vừa lấy từ giếng lên, chẳng bao lâu thì đục, rồi ngả nâu vì sắt kết tủa. Vậy C đúng. Oxygen đi vào ở mặt cốc, nước leo lên trên bản đồ, và nó vượt qua đường biên. Không có chất lỏng đỏ trong suốt nào, vì $\ce{Fe^3+}$ không ở lại trong nước có pH 7.

*Bùn đen* dưới đáy hồ nằm thấp trên bản đồ. Lá và tảo chìm xuống đó rồi thối rữa, và thứ gì thối rữa thì lấy oxygen. Hem cho biết thứ nước như thế có nhiều miligam sắt tan trong một lít.

*Sông Río Tinto* ở Tây Ban Nha là kẻ lạc loài. Nước của nó có pH trung bình 2,3, và điện thế nằm giữa +0,28 và +0,65 V [@amils2014]. Ở xa về bên trái như thế, ngay cả $\ce{Fe^3+}$ cũng ở lại trong nước: bên cạnh bùn nâu mới, theo cùng hai bảng số ấy, có thể đến khoảng 45 mg trong một lít. Con sông màu đỏ. @sec:rbd-yellow-stone hỏi acid ở đó từ đâu ra.

## Điều tấm bản đồ không nói {#sec:rbd-map-silent}

Hãy nhìn lại khung của nước ngầm. Một phần của nó nằm trên đường biên của $\ce{Fe2O3}$, thế mà nước ở đó đầy sắt. Bản đồ có sai không?

Nó đúng về kết cục, và không nói gì về thời gian. Trong nước lạnh, những tinh thể $\ce{Fe2O3}$ hoàn chỉnh lớn rất chậm. Thứ kết tủa trước là một lớp bùn nâu xốp có nhiều nước, gần như $\ce{Fe(OH)3}$. Năng lượng của nó cao hơn tinh thể, nên nó dễ tan hơn. Đường biên của nó nằm cao hơn 0,34 V (vạch đứt), và nước giếng theo đường biên ấy.

Hem còn nhắc hai điều nữa. Một thứ nước có thể có hai cặp chất không thống nhất về một điện thế, vì phản ứng của chúng quá chậm. Khi ấy máy đo vẫn chỉ một con số, nhưng đó không phải là điện thế của thứ gì cả. Và điện thế cho biết nước kéo electron mạnh đến đâu. Nó không cho biết nước nhận được bao nhiêu electron. Một cốc nước có một chút oxygen đứng cao trên bản đồ, và chỉ một thìa bùn đủ kéo nó xuống.

::: figure fig:rbd-check-clear-or-red {fig=e4-10-check-clear-or-red width=1}
Dành cho câu tự kiểm tra bên dưới. Ba điểm trên bản đồ của sắt.
:::

::: check chk:rbd-clear-or-red
@fig:rbd-check-clear-or-red có ba thứ nước: A (pH 5; 0,0 V), B (pH 7,5; +0,30 V) và C (pH 9,5; −0,42 V).

1. Trong mỗi thứ, dạng nào của sắt bền? Bạn sẽ thấy màu gì?
2. Không khí đến với nước A, và pH của nó giữ nguyên. Nó vượt qua một đường biên ở điện thế nào?
3. Lá chìm vào nước B rồi thối rữa. Chuyện gì xảy ra với một hòn đá đỏ trong đó, và bắt đầu từ điện thế nào?
:::
