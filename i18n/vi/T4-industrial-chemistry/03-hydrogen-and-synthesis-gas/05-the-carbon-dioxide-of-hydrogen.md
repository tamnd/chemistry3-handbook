---
title: Carbon dioxide của hydrogen
source: content/T4-industrial-chemistry/03-hydrogen-and-synthesis-gas/05-the-carbon-dioxide-of-hydrogen.md
source_hash: fcfbd286
translator: agent:vi-2026-12
reviewed_by: ""
---

Hydrogen cháy thành nước, và không có gì khác đi ra từ ống xả. Điều đó đúng. Nhưng chỗ carbon từng giữ lượng hydrogen ấy đã đi đâu? Bây giờ ta cộng lại.

## Một dòng cho cả nhà máy {#sec:rfm-line}

::: figure fig:rfm-whole-line {fig=t4-03-whole-line width=1}
Con đường từ ống dẫn khí đến hydrogen. Hai ô làm ra hydrogen, tất cả các ô khác làm sạch.
:::

Hai trong sáu ô của @fig:rfm-whole-line là mới với bạn, một ô trước phản ứng và một ô sau.

*Trước đó, lưu huỳnh phải đi.* Khí thiên nhiên mang theo một ít hydrogen sulfide (hiđro sunfua), $\ce{H2S}$. Đó là một chất khí độc có mùi trứng thối. Mũi nhanh chóng quen với mùi ấy, nên mùi biến mất không có nghĩa là khí đã hết, và đủ nhiều thì nó giết người trong vài phút [@nioshh2s]. Với nhà máy, nó là chất độc theo một nghĩa thứ hai: nguyên tử lưu huỳnh của nó ngồi xuống trên nickel và không rời đi nữa [@wikipediasteamreforming2026].

::: figure fig:rfm-sulfur-first {fig=t4-03-sulfur-first width=1}
Bên trái, zinc oxide giữ lưu huỳnh lại trước khi nó đến được nickel. Bên phải, tầng này không có.
:::

Vì thế trước hết khí đi qua zinc oxide (kẽm oxit). Chất rắn này nhận lưu huỳnh và trả lại nước (@fig:rfm-sulfur-first). Nó bị dùng hết dần theo cách ấy, và sau một thời gian nhà máy thay chỗ mới vào. Theo nghĩa của @sec:rfm-tubes, tầng này không phải là chất xúc tác. Nó là một chất phản ứng bị ăn dần.

*Sau đó, carbon dioxide phải đi.* Khí rời phản ứng chuyển hoá với hydrogen, nhiều carbon dioxide và một ít nước. Nước thì được làm lạnh cho ngưng ra. Carbon dioxide thì được rửa ra bằng một chất lỏng nhận nó khi lạnh và trả lại khi ấm. Hoặc những hạt rắn giữ nó khi có áp suất và thả ra khi áp suất giảm [@wikipediasyngas2026]. Khi ấy carbon dioxide đi ra từ một cái ống, và nó gần như tinh khiết. Nếu hydrogen đi đến nhà máy ammonia thì nửa phần trăm carbon monoxide cuối cùng cũng phải biến mất. Nhà máy biến nó trở lại thành methane, bằng một ít hydrogen của chính mình. Đó là phản ứng thứ nhất chạy ngược, trong mát. Bây giờ bạn biết vì sao nó đi được.

## Carbon từ phương trình, carbon từ ngọn lửa {#sec:rfm-two-carbons}

Reforming và phản ứng chuyển hoá gộp lại thành một phương trình ngắn:
$$ \ce{CH4 + 2 H2O -> CO2 + 4 H2} , \qquad \Delta H^\circ = +\qty{206.1}{} - \qty{41.2}{} = \qty{+164.9}{kJ/mol} . $$ {#eq:rfm-sum-of-both}
Ứng với 4 mol hydrogen, tức 8,064 g, là 1 mol carbon dioxide, tức 44,01 g. Vậy cho một tấn thì
$$ \frac{\qty{44.01}{}}{\qty{8.064}{}} = \qty{5.46}{} \ \text{tấn carbon dioxide}. $$
Đây là con số ở trang đầu. Không kĩ sư nào làm nó nhỏ đi được, chừng nào nguồn còn là methane. Nó nằm trong phương trình.

Nhưng phương trình còn cần nhiệt, và trong một nhà máy thông thường, chỗ nhiệt này có được nhờ đốt methane.

::: example ex:rfm-one-tonne (Hoá đơn cho một tấn hydrogen)
*Câu hỏi.* Ngọn lửa thêm vào bao nhiêu carbon dioxide, nếu không mất chút nhiệt nào?

*Nhiệt.* Một tấn hydrogen là $10^6/2{,}016 = 496{\,}000$ mol. Cứ 4 mol thì nhà máy cần 164,9 kJ. Tất cả là $496{\,}000/4 \times 164{,}9 = 2{,}045 \times 10^7$ kJ, tức 20,4 GJ.

*Methane cho ngọn lửa.* Một mol cho 802,3 kJ. Vậy $2{,}045 \times 10^7/802{,}3 = 25{\,}490$ mol phải cháy, và đó là 0,41 t.

*Carbon dioxide của nó.* 25 490 mol nhân 44,01 g/mol là 1,12 t.

*Tổng.* $5{,}46 + 1{,}12 = 6{,}58$ t carbon dioxide cho một tấn hydrogen.

*Nhìn lại.* Các nhà máy thật cho 6,6 đến 9,3 t [@wikipediahydrogenproduction2026]. Con số của chúng ta là đầu dưới của khoảng này, và nó phải như thế, vì ta không để mất chút nhiệt nào. Khi con số của bạn *đẹp hơn* mọi con số thật thì đó là dấu hiệu tốt cho một giới hạn. Nếu nó ra xấu hơn thì trong đó đã có một lỗi.
:::

::: figure fig:rfm-carbon-of-one-tonne {fig=t4-03-carbon-of-one-tonne width=1}
Con đường của carbon. Các dải được vẽ đúng tỉ lệ theo lượng carbon trong đó.
:::

::: figure fig:rfm-one-tonne {fig=t4-03-one-tonne-of-hydrogen width=1}
Chiếc hộp một tấn, điền cho chương này.
:::

Hãy nhìn dòng cuối cùng bên trái của @fig:rfm-one-tonne: 120 GJ đi vào cùng methane. Và một tấn hydrogen khi cháy cũng cho 120 GJ. Có phải tình cờ không? Không. Ta lấy methane và nước ở 25 °C, không để mất gì, và kết thúc ở 25 °C. Năng lượng không có chỗ nào khác để đi. Vậy về năng lượng thì chẳng được gì và cũng chẳng mất gì. Điều đã thay đổi là chỗ của carbon: trước kia nó ở trong nhiên liệu, còn bây giờ nó ở trong ống khói của nhà máy chứ không ở ống khói của khách hàng.

Các nhà máy thật cần nhiều hơn. Năm 2025 thế giới làm ra hơn một trăm triệu tấn hydrogen khá nhiều [@wikipediahydrogenproduction2026], và lượng carbon dioxide của hydrogen năm 2021 được ước tính là 915 Mt [@wikipediahydrogeneconomy2026]. Hydrogen từ khí thiên nhiên chiếm 1,8 phần trăm toàn bộ khí nhà kính mà con người thải vào không khí trong năm ấy [@wikipediahydrogeneconomy2026].

## Có bắt nó lại được không? {#sec:rfm-catch}

Hãy nhìn @fig:rfm-carbon-of-one-tonne một lần nữa. Hai dải khác nhau không chỉ ở bề rộng. Dải rộng đi ra gần như tinh khiết. Nó *đằng nào cũng* được rửa ra, dù có ai cần hay không. Dải hẹp thì ở trong khói lò, lẫn với rất nhiều nitơ của không khí, và muốn lấy nó ra phải rửa thêm một lần và tốn thêm nhiệt.

Vậy "một nhà máy thu giữ carbon dioxide của mình" có thể có hai nghĩa. Nếu chỉ lấy dải rộng, nó lấy được nhiều nhất là $5{,}46/6{,}58 = 83$ phần trăm, và ít hơn thế trong một nhà máy thật có nhiều lửa hơn. Nếu lấy cả hai, người ta nói có thể đến 90 phần trăm, và bách khoa toàn thư thêm rằng việc này hoá ra vừa khó vừa đắt [@wikipediasteamreforming2026]. Sau đó, khí phải đi đến một nơi nào đó mãi mãi, sâu dưới lòng đất, và phải ở yên đó.

Lửa ở bên trong (@sec:rfm-sum) tỏ rõ thế mạnh ở đây. Nó không có luồng khói thứ hai. Toàn bộ carbon của nó đi ra trong một ống duy nhất.

Một phần của khí tinh khiết ngày nay đã có người mua: nhà máy urea ngay bên cạnh (Chương 5), và các thứ nước có ga. Nhưng nước ngọt trả lại carbon dioxide khi có người mở chai, còn urea trả lại nó trên cánh đồng. Đó là cho mượn, không phải cất giữ.

::: check chk:rfm-carbon
1. Một tờ rơi viết: "Hydrogen của chúng tôi sạch, vì nó cháy thành nước tinh khiết." Con số nào bị thiếu?
2. Một nhà máy khác nói rằng họ thu giữ 80 phần trăm carbon dioxide của mình. Bạn hỏi gì trước tiên?
3. Một nhà máy tìm được cách giảm một nửa lượng nhiệt bị mất. Dải nào trong hai dải hẹp lại?
4. Vì sao zinc oxide đứng trước lò mà không đứng sau?
:::
