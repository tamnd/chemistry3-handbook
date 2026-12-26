---
title: Một tấm bản đồ thay cho ngọn đồi
source: content/P4-chemical-kinetics/08-over-the-pass/01-a-map-in-place-of-a-hill.md
source_hash: bb253641
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn biết bức hình vẽ một phản ứng như một ngọn đồi. Một đường cong đi lên từ bên trái rồi đi xuống ở bên phải, và độ cao ở đỉnh là cái giá của phản ứng (@sec:fas-energy-profile ở P2, @def:hil-energy-profile ở O1). Đó là một bức hình tốt. Nhưng hãy nhìn trục nằm ngang của nó. Phần lớn sách ghi ở đó "đường đi của phản ứng" hoặc "tiến trình", và trục ấy không có con số nào. Cái gì ở đó đi từ trái sang phải?

Một phân tử không có "tiến trình". Nó có các nguyên tử, và các nguyên tử có chỗ của chúng. Vậy chúng ta hãy bắt đầu từ các nguyên tử.

## Hai khoảng cách, một năng lượng {#sec:pas-two-distances}

Hãy lấy phản ứng nhỏ nhất có một liên kết đứt và một liên kết hình thành:
$$ \ce{H + H2 -> H2 + H}. $$
Một nguyên tử hydrogen đến gần một phân tử hydrogen và lấy đi một trong hai nguyên tử của nó. Sau đó mọi thứ trông y như trước. Dù vậy đây là một phản ứng thật, và bạn theo dõi được nó, như @sec:pas-against-the-flask cho thấy.

::: figure fig:pas-three-atoms-two-distances {fig=p4-08-three-atoms-two-distances width=0.9}
Ba nguyên tử hydrogen xếp thành hàng. Khoảng cách $a$ là liên kết đang hình thành, còn $b$ là liên kết đang đứt. Lúc đầu $a$ lớn và $b$ ngắn. Lúc cuối thì ngược lại.
:::

Hãy để ba nguyên tử đứng trên một đường thẳng. Khi ấy hai khoảng cách nói lên tất cả: $a$, từ nguyên tử đang đến tới nguyên tử ở giữa, và $b$, từ nguyên tử ở giữa tới nguyên tử cuối (@fig:pas-three-atoms-two-distances). Với mỗi cặp số $a$ và $b$, chúng ta có thể hỏi cơ học lượng tử một câu. Giữ yên ba hạt nhân ở các khoảng cách này. Năng lượng thấp nhất mà các electron có thể có là bao nhiêu?

Câu trả lời là một con số cho mỗi cặp. Hãy viết nó lên một tờ giấy ở điểm $(a, b)$, làm như vậy với mọi điểm khác, rồi nối các điểm có cùng năng lượng bằng những đường cong. Bạn có một tấm bản đồ (@fig:pas-surface-as-a-map).

::: definition def:pas-surface (Mặt thế năng) {lean="none: một định nghĩa"}
Một [mặt thế năng]{.idx} cho năng lượng của một nhóm nguyên tử ứng với mỗi cách sắp xếp các hạt nhân của chúng, khi các hạt nhân đứng yên và các electron ở trạng thái thấp nhất. Những vùng thấp nhất của nó, các thung lũng, là các chất. (Đây mới là lần nhìn đầu tiên. P14 là nhà của các mặt này.)
:::

::: figure fig:pas-surface-as-a-map {fig=p4-08-surface-as-a-map width=0.95}
Bản đồ của ba nguyên tử hydrogen xếp thành hàng. Các đường có cùng năng lượng, tính bằng kJ/mol so với $\ce{H + H2}$. Chúng tôi tính cho cuốn sách này ở 946 điểm, với năng lượng chính xác của ba electron trong một bộ 42 hàm.
:::

Hãy đọc tấm bản đồ một cách chậm rãi, như khi bạn đọc bản đồ một thành phố lạ.

- *Ở góc dưới bên phải*, $a$ lớn và $b$ là 74 pm. Đây là một nguyên tử tự do và một phân tử: lúc bắt đầu. Đáy thung lũng chạy mãi sang phải không dứt, vì năng lượng không đổi khi một nguyên tử đã ở xa lại đi xa thêm.
- *Ở góc trên bên trái*, hai chữ cái đã đổi chỗ cho nhau: lúc kết thúc. Tấm bản đồ là ảnh trong gương của chính nó, vì cả ba nguyên tử giống nhau.
- *Ở góc dưới bên trái*, mọi nguyên tử bị ép vào nhau, và năng lượng vọt lên như một bức tường.
- *Ở góc trên bên phải*, cả hai khoảng cách đều lớn. Ba nguyên tử riêng lẻ đứng ở đó trên một cao nguyên. Cao nguyên này nằm cao hơn thung lũng 453 kJ/mol: đó là cái giá để kéo $\ce{H2}$ ra làm hai.

Con đường đầu tiên mà có lẽ bạn nghĩ tới là đi qua cao nguyên: làm đứt liên kết, rồi tạo liên kết mới. Nó tốn hơn 450 kJ/mol. Tấm bản đồ có một thứ tốt hơn.

## Nơi thấp nhất trên sống núi {#sec:pas-lowest-place}

Giữa hai thung lũng, một sống núi đi từ cao nguyên xuống rồi lại đi lên ở chỗ bức tường. Nó thấp nhất ở đâu? Do tính đối xứng gương, nơi ấy phải nằm trên đường $a = b$. Hãy đi dọc theo đường này và tìm điểm thấp nhất. Trong phép tính của chúng tôi, nó nằm ở 93 pm cho cả hai khoảng cách, và năng lượng của nó là 41,6 kJ/mol. Mặt tốt nhất đã được công bố, mà chúng ta dùng sau này, có cùng vị trí ấy và 40,2 kJ/mol [@boothroyd1996].

Hãy xem điều này có nghĩa gì. Ở đó cả hai liên kết đều dài 93 pm, dài hơn một phần tư so với liên kết trong $\ce{H2}$. Liên kết cũ chưa đứt, và liên kết mới chưa xong. Ba nguyên tử dùng chung các electron của chúng. Nhờ vậy chúng đi qua với cái giá chưa đến một phần mười của cao nguyên.

::: definition def:pas-pass (Con đèo, hay trạng thái chuyển tiếp) {lean="none: một định nghĩa"}
**Trạng thái chuyển tiếp** là con đèo của mặt thế năng: điểm có năng lượng cao nhất dọc theo đường đi từ thung lũng này sang thung lũng kia, và thấp nhất theo mọi hướng cắt ngang đường đi. Nó không dốc theo hướng nào cả, và theo đúng một hướng nó là một cái đỉnh. Các nguyên tử ở trên đèo được ghi bằng dấu chữ thập kép, $\ddagger$. Nhiều sách gọi nhóm nguyên tử ở đó là *phức chất hoạt hoá*.
:::

"Cao nhất và thấp nhất" nghe như mâu thuẫn. Không phải thế, và @fig:pas-pass-in-two-directions cho thấy vì sao. Hãy cắt tấm bản đồ qua con đèo dọc theo đường đi: đường cong có một cái đỉnh. Cắt nó theo chiều ngang: đường cong có một cái đáy. Yên của một con ngựa cũng có hình dạng ấy.

::: figure fig:pas-pass-in-two-directions {fig=p4-08-pass-in-two-directions width=1}
Hai lát cắt qua con đèo của $\ce{H3}$. Bên trái, một khoảng cách dài ra bao nhiêu thì khoảng cách kia ngắn lại bấy nhiêu: con đèo là đỉnh. Bên phải, cả hai khoảng cách cùng dài ra: con đèo là đáy. Chấm: phép tính của chúng tôi với một bộ hàm lớn hơn. Đường: những đường cong đi qua các chấm.
:::

::: figure fig:pas-three-views-pass {fig=p4-08-three-views-pass width=1}
Ba bức hình của một sự kiện: những người đi trên đèo, ba nguyên tử, và điểm trên một đường cong. Cả ba cho thấy cùng một khoảnh khắc.
:::

## Con đường trở thành cái trục {#sec:pas-way-becomes-axis}

Bây giờ hãy vẽ con đường tốt nhất lên bản đồ. Bắt đầu ở đèo và đi xuống theo chỗ dốc nhất, về cả hai phía, cho đến khi bạn ở trong thung lũng. Rồi cầm con đường ấy như một sợi dây và kéo cho thẳng. Chiều dài của nó trở thành trục nằm ngang, và năng lượng dọc theo nó trở thành đường cong. Đó là ngọn đồi mà bạn đã biết (@fig:pas-from-map-to-hill).

::: figure fig:pas-from-map-to-hill {fig=p4-08-from-map-to-hill width=1}
Bên trái, con đường tốt nhất trên bản đồ. Bên phải, chính con đường ấy được kéo thẳng, với năng lượng ở phía trên. Các chữ cái đánh dấu cùng những điểm ấy trong cả hai hình. Tính từ bản đồ của @fig:pas-surface-as-a-map.
:::

::: figure fig:pas-roll-over-the-pass {fig=p4-08-roll-over-the-pass width=0.9 interactive=roll-over-the-pass}
Vẫn mặt ấy dưới dạng một mô hình ba chiều, với con đường vẽ trên nó. Trên trang web bạn có thể xoay nó, nhìn dọc theo con đường và nhìn ngang qua con đường.
:::

Vậy trục nằm ngang ngay từ đầu đã là một con đường trên bản đồ, và "tiến trình" là một chiều dài dọc theo đường ấy. Ngọn đồi là hình thật thà, nhưng nó chỉ là một lát cắt. Nó giấu hai điều. Nó không cho thấy con đèo *rộng bao nhiêu*, và nó không cho thấy những con đường đi lệch khỏi đèo. Với câu hỏi thứ nhất của động học, "cao bao nhiêu?", lát cắt là đủ. Với câu thứ hai, "bao nhiêu người?", bạn cần tấm bản đồ.

::: figure fig:pas-stretch-while-you-push {fig=p4-08-stretch-while-you-push width=1 interactive=stretch-while-you-push}
Một điểm trên con đường, và ba nguyên tử ứng với nó. Trên trang web bạn di chuyển điểm ấy. Hãy quan sát liên kết cũ khi nguyên tử mới đến gần.
:::

::: example ex:pas-read-the-way (Trên đường đi lên có chuyện gì?)
Liên kết cũ nhường ra bao nhiêu trong khi nguyên tử đi đến? Hãy đọc con đường tốt nhất của @fig:pas-stretch-while-you-push ở vài chỗ.

| $a$, pm | $b$, pm | năng lượng, kJ/mol |
| --- | --- | --- |
| 200 | 74,5 | 4 |
| 150 | 75,6 | 17 |
| 120 | 79,2 | 32 |
| 110 | 82,2 | 37 |
| 100 | 87,3 | 40,5 |
| 93 | 93,0 | 41,6 |

Trên bản đồ này, phân tử tự do có liên kết dài 74,3 pm. Khi nguyên tử đã đến 150 pm, liên kết chỉ dài thêm 1 pm, mà 17 trong 42 kJ/mol đã được trả. Ở 120 pm, ba phần tư cái giá đã được trả, và liên kết dài thêm 5 pm. Phần lớn sự kéo dài đến vào lúc cuối: 10 kJ/mol sau cùng mang lại 14 pm. Vậy lúc đầu nguyên tử đẩy vào một phân tử cứng, và chỉ khi gần tới đỉnh thì liên kết cũ mới nhường ra.
:::

Một lời dặn cuối. Bản đồ này là của ba nguyên tử trên một đường thẳng. Ba nguyên tử còn có thể gập lại, và khi đó có ba khoảng cách và không tờ giấy nào đủ rộng. Với $\ce{H + H2}$ chúng ta không mất gì: gập kiểu nào cũng làm đèo cao thêm, nên con đèo thẳng cũng là con đèo của cả mặt đầy đủ. Một phân tử có $N$ nguyên tử thì có $3N - 6$ hướng như thế. Với ethane, con số này là 18. Không ai vẽ được bản đồ như vậy. Nhưng định nghĩa không cần hình vẽ: không dốc ở đâu cả, một cái đỉnh theo một hướng, một cái đáy theo mọi hướng khác. Một chương trình kiểm tra được điều này với bất kì số nguyên tử nào, và ngày nay người ta tìm các con đèo như thế.

::: check chk:a-map-in-place-of-a-hill
1. Trong @fig:pas-check-find-the-pass, chữ nào đánh dấu một thung lũng, chữ nào là con đèo, chữ nào là cao nguyên, và chữ nào là một nơi trên sống núi mà không phải đèo?
2. Trên bản đồ của $\ce{H3}$, bạn tìm ba nguyên tử có $a$ = 74 pm và $b$ = 250 pm ở đâu? Đó là chất nào?
3. Một điểm không dốc theo hướng nào và là đáy theo *mọi* hướng. Nó là gì?
4. Một điểm là đỉnh theo hai hướng. Vì sao con đường tốt nhất không đi qua nó?
:::

::: figure fig:pas-check-find-the-pass {fig=p4-08-check-find-the-pass width=0.8}
Dành cho câu hỏi 1 của phần tự kiểm tra. Các đường có cùng năng lượng trên một mặt tự đặt ra, với bốn chữ cái.
:::

Bản đồ cho bạn biết phải ngồi xuống ở đâu để đếm. Bây giờ chúng ta đếm.
