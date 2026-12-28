---
title: Còn dùng được bao lâu?
source: content/T4-industrial-chemistry/08-phosphorus-potash-and-titanium-white/04-how-long-will-it-last.md
source_hash: 30a77f1f
translator: agent:vi-2026-12
reviewed_by: ""
---

"80 năm nữa là hết phosphorus." Bạn gặp được câu này, hoặc một câu với con số khác, trên rất nhiều trang. Ở @sec:pho-years và @sec:cri-runs-out, bạn đã thấy rằng con số như thế là một phép chia, và nó không phải là một ngày tháng. Bây giờ chúng ta xem điều gì làm nó xê dịch.

## Giá cả làm được gì với một thứ đá {#sec:ore-reserve}

Hãy nghĩ đến toàn bộ đá phosphate trong lòng đất, và xếp nó theo chi phí đào lên. Bên trái là thứ đá lộ ra và giàu. Bên phải là thứ đá nghèo dưới đáy biển. Rồi hãy kẻ một đường ở mức giá hôm nay. Phần ở bên trái đường ấy là *trữ lượng*: bán nó thì có lãi. Phần ở bên phải cũng có thật. Nó thuộc về *tài nguyên*. Chỉ là đào nó thì không bõ.

::: figure fig:ore-price {fig=t4-08-reserve-over-use width=1 interactive=reserve-over-use}
Một mô hình về đá của thế giới, xếp theo chi phí. Chỉ hai điểm của nó lấy từ một nguồn: 74 tỉ tấn ở khoảng 100 đô la, và hơn 300 tỉ tính tất cả [@usgsphosphate2025]. Đường cong ở giữa là của chúng tôi. Trên trang web, bạn có thể dời mức giá và tìm thêm đá mới.
:::

Hãy đẩy giá lên trong @fig:ore-price, và trữ lượng tăng, dù chẳng ai tìm ra thêm hòn đá nào. Hãy đẩy giá xuống, và thứ đá hôm qua còn là trữ lượng thì nay chỉ là đá. Trong lòng đất không có gì thay đổi.

Vậy con số năm do ba điều sinh ra: người ta biết được bao nhiêu, nó tốn bao nhiêu, và chúng ta dùng nó nhanh đến đâu. Hai điều đầu thường giúp ta. Khi một thứ thành hiếm, giá của nó tăng, và khi ấy đào thêm cũng bõ. Nhưng điều thứ ba thì có thể gây hại, và người ta hay quên nó.

::: example ex:ore-growth (Cũng chỗ đá ấy, nhanh gấp ba)
Năm 2024, trữ lượng là 74 000 Mt, và người ta đào 240 Mt [@usgsphosphate2025]. Phép chia cho 308 năm. Nó chỉ đúng nếu mức dùng giữ nguyên. Nhưng từ năm 1999 đến 2024, mức dùng đã tăng từ 138 lên 240 Mt, tức là 2,2 phần trăm mỗi năm. Nếu cứ như thế, ta lấy 2 phần trăm chẳng hạn, thì cũng trữ lượng ấy đủ được bao lâu?

Gọi trữ lượng là $S$, mức dùng của năm đầu là $u$ và mức tăng trong một năm là $g$. Sau thời gian $t$, mức dùng là $u\,\mathrm{e}^{gt}$. Tất cả những gì đã đào đến lúc đó là diện tích dưới đường cong này:

$$ \int_0^t u\,\mathrm{e}^{g t'}\,\mathrm{d}t' = \frac{u}{g}\left(\mathrm{e}^{gt} - 1\right) = S, \qquad\text{nên}\qquad t = \frac{1}{g}\,\ln\!\left(1 + \frac{gS}{u}\right). $$ {#eq:ore-growth}

Với $S/u = 308$ năm và $g = 0{,}02$ mỗi năm, ta được $\ln(7{,}17)/0{,}02 = 98$ năm.

*Nhìn lại.* Khi $g$ nhỏ, logarit thành $gS/u$, và ta lại có phép chia đơn giản, đúng như phải thế. Còn đây là phép thử xem có hợp lí không: mức dùng tăng 2 phần trăm mỗi năm thì sau 98 năm lớn gấp bảy lần. Có ai rải nhiều gấp bảy lần như thế lên đồng không? Khó mà có. Vậy 98 cũng không phải là một ngày tháng. Nó cho thấy câu trả lời phụ thuộc vào một điều phỏng đoán nhiều đến đâu.
:::

::: figure fig:ore-went-up {fig=t4-08-reserves-went-up width=1}
Trữ lượng như đã in trong bốn năm, và bên cạnh là toàn bộ chỗ đá đã đào từ năm đầu đến năm cuối. Số liệu: [@usgsphosphate2000; @usgsphosphate2020; @usgsphosphate2022; @usgsphosphate2025]. Chỗ đá đã đào là tổng do chúng tôi cộng từ các con số từng năm.
:::

::: check chk:ore-end-dates (Một ngày tháng cứ chạy xa ra)
Trong @fig:ore-check-end, mỗi tờ số liệu của cơ quan địa chất đã được đổi thành một "năm cuối cùng của đá".

1. Nếu con số năm là một phép đếm ngược thật sự thì các điểm sẽ nằm thế nào?
2. Giữa hai tờ, ngày tháng ấy nhảy hơn 250 năm. Từ @sec:pho-years, bạn biết gì về cú nhảy này?
3. Một ngày tháng như thế có thể đến gần hơn không? Hãy kể hai cách.
:::

::: figure fig:ore-check-end {fig=t4-08-check-date-of-the-end width=1}
Cái năm mà đá sẽ hết, tính từ mỗi tờ bằng cách chia trữ lượng của nó cho mức dùng của nó. Số liệu: các tờ của Cục Khảo sát Địa chất Hoa Kỳ từ năm 2000 đến 2025, trong bộ dữ liệu của @sec:pho-years.
:::

## Một con đường một chiều {#sec:ore-one-way}

Câu hỏi hay hơn là một câu khác. Sau đó phosphorus ở đâu?

Một nguyên tử phosphorus không bị dùng hết (@sec:cri-not-used-up). Từ mỏ, nó đi đến cánh đồng, vào cây, lên đĩa ăn, qua cơ thể, vào cống, ra sông rồi ra biển. Ở đó nó chìm vào bùn, và sau nhiều triệu năm, có thể nó lại thành đá. Bước nào cũng là hoá học bạn đã biết. Không có gì trên con đường này đưa nó trở về trong thời gian của một đời người.

::: figure fig:ore-one-way {fig=t4-08-phosphorus-one-way width=1}
Phosphorus trên đường đi, tính theo triệu tấn trong một năm. Trong 17,5 được đào lên, con người ăn 3. Các con số: [@cordell2010], người gọi một số trong đó là không chắc chắn. Ở chỗ nào có ghi số thì bề rộng của dải theo đúng tỉ lệ.
:::

Hãy nhìn các dải. Một phần lớn không bao giờ đến được đĩa ăn. Nó nằm trong đống của nhà máy, nó ở lại trong đất, hoặc mưa rửa nó khỏi đồng xuống hồ, và ở đó nó gây hại (@sec:pho-lake). Vì thế một người nông dân chỉ bón cho đồng đúng phần cây lấy đi thì vừa tiết kiệm đá vừa giúp cái hồ. Không có cái mỏ nào rẻ hơn thế.

## Một cái mỏ trong cống {#sec:ore-sewage}

Con người ăn vào bao nhiêu thì trả lại bấy nhiêu. Ở mỗi thành phố, toàn bộ chỗ phosphorus này đến cùng một nơi, nhà máy xử lí nước thải. Nó có phải là quặng không?

Có khi nó tự lên tiếng. Trong các đường ống của nhà máy xử lí nước thải mọc lên một lớp cặn trắng cứng, có thể bít kín cả ống. Đó là *struvite*, $\ce{MgNH4PO4.6H2O}$: magnesium (magie), ammonium và phosphate, mỗi thứ một [@wikipediastruvite2026]. Nếu người ta để nó mọc trong một cái bể chứ không phải trong ống, thì thay cho một lần sửa chữa, người ta có một thứ phân bón. Một cách khác là đốt bùn thải rồi lấy phosphorus ra từ tro.

Phosphorus có ở đó. Vậy vì sao người ta không thu lại hết? Đá giá 100 đô la một tấn ở mỏ [@usgsphosphate2025], và với giá này thì cống nước chưa cạnh tranh nổi [@wikipediaphosphorus2026]. Bạn đã biết bức tranh này. Cống nước đứng ở bên phải đường kẻ trong @fig:ore-price. Nó là tài nguyên, không phải trữ lượng.

Giá cả dời được đường ấy, và một đạo luật cũng dời được. Ở Đức, từ năm 2029, bùn thải có từ 20 g phosphorus trở lên trong mỗi kilôgam chất khô phải trả lại phosphorus [@ubasludge2026]. Và người ta có thể giữ nó ở ngoài ngay từ đầu. Từ năm 2013, ở Liên minh châu Âu, bột giặt gia dụng chỉ được có nhiều nhất nửa gam phosphorus cho một lần giặt chính [@euphosphorus2012].
