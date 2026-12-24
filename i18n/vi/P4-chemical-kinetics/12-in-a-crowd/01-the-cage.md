---
title: Cái lồng
source: content/P4-chemical-kinetics/12-in-a-crowd/01-the-cage.md
source_hash: f67c859e
translator: agent:vi-2026-12
reviewed_by: ""
---

Nước đầy đến mức nào? Ở 25 °C, một lít nước có 55,3 mol phân tử, và chúng chiếm gần hết chỗ. Lúc nào mỗi phân tử cũng chạm vào vài phân tử khác. Trong đó không có chuyến bay tự do nào. Chữ "gặp" như Chương 7 đã dùng thậm chí không còn hợp: trong một chất lỏng, bạn luôn chạm vào *một ai đó*.

Cái mà bạn không phải lúc nào cũng chạm vào là bạn phản ứng mà bạn cần.

## Ghé thăm thì hiếm, va thì nhiều {#sec:cro-visits}

Hãy theo dõi một phân tử A trong nước có hoà tan chất B, 1 mol/L. Suốt những quãng dài, cạnh A chỉ có nước. Rồi một B đến bên nó. Trong chất khí, B sẽ bay tiếp sau nửa picôgiây. Ở đây thì không. Các phân tử nước quanh cặp ấy giữ cả hai tại chỗ, nên B va vào A, bị một láng giềng hất trở lại, rồi lại va vào A. Đôi khi nó lách ra được, đi một hai bước, rồi quay về. Một lúc sau thì nó đi hẳn (@fig:cro-visits).

::: figure fig:cro-visits {fig=p4-12-rare-visits-many-bumps width=1}
Các lần chạm của A với một bạn phản ứng B dọc theo thời gian, mỗi vạch là một lần. Ở trên, một chất khí: những vạch đơn lẻ. Ở dưới, một chất lỏng: chờ rất lâu, rồi nhiều vạch thành một nhóm. Mô phỏng với những khả năng tự đặt ra, để cho thấy kiểu mẫu.
:::

::: definition def:cro-cage (Cái lồng) {lean="none: một định nghĩa"}
*Cái lồng* của một phân tử trong chất lỏng là vòng láng giềng chạm vào nó và giữ nó tại chỗ. **Hiệu ứng lồng** là điều rút ra từ đó: hai bạn phản ứng đã gặp nhau trong một cái lồng thì chạm nhau nhiều lần trước khi rời nhau.
:::

@fig:cro-cage có một cặp như thế với các láng giềng của nó. Cái lồng không phải là một vật mà bạn có thể lấy ra khỏi nước. Vách của nó là những phân tử như mọi phân tử khác, và chúng đổi chỗ không ngừng. Nó tồn tại khoảng $10^{-11}$ giây [@wikipediacageeffect2026], rồi có một cái lồng khác.

::: figure fig:cro-cage {fig=p4-12-pair-in-the-cage width=0.85}
Hai bạn phản ứng trong một cái lồng. Vòng phân tử nước không để hở khe nào đủ rộng. Vì vậy hai bên cứ va vào nhau cho đến khi một láng giềng tình cờ dịch sang bên.
:::

Hai bạn phản ứng gặp nhau trong nước bao nhiêu lâu một lần, và mỗi lượt ghé có bao nhiêu cú va? Bạn ước lượng được cả hai.

::: example ex:cro-visits (Ít lần gặp hơn, nhiều cú va hơn)
B hoà tan trong nước, 1 mol/L. Một phân tử trong chất lỏng có khoảng mười hai chỗ bên cạnh. Với số lượt ghé, hãy lấy $\qty{7.4e9}{}$ trong mỗi giây, con số mà mục sau sẽ tính ra. Với thời gian giữa hai cú va trong lồng, hãy lấy 0,3 ps. Đó là một phỏng đoán, dựa vào việc các phân tử rung nhanh đến đâu.

*Lời giải.* Trong 55,3 chỗ ở trong nước, B chiếm một. Vậy khả năng để B ngồi ở một chỗ nhất định cạnh A là 1/55,3, và với mười hai chỗ thì đó là $12/55{,}3 = 0{,}22$. Trong 22 phần trăm thời gian của mình, A có một B ở bên. Nếu mỗi giây có $7{,}4 \times 10^9$ lượt ghé và chúng chiếm 0,22 của giây ấy thì một lượt ghé kéo dài $0{,}22/(7{,}4 \times 10^{9}) = 2{,}9 \times 10^{-11}$ s. Cứ 0,3 ps có một cú va, nên có *khoảng một trăm cú va trong một lượt ghé*.

*Kiểm tra.* Trong chất khí, mọi lần gặp cộng lại có $1{,}7 \times 10^{11}$ L/(mol s). Trong nước, những lần gặp đầu tiên *hiếm hơn* thế 23 lần. Nhưng số cú va, tức số lượt ghé nhân một trăm, là khoảng $7 \times 10^{11}$, nên *nhiều hơn* trong chất khí. Con số 100 dựa trên một phỏng đoán, và nó có thể sai ba lần. Kiểu mẫu thì không phụ thuộc vào nó.
:::

Một lượt ghé dài hơn một cái lồng. Mỗi cái lồng chỉ tồn tại khoảng $10^{-11}$ s. Nhưng một cặp vừa lách ra thì vẫn còn ở gần nhau, và nhiều khi rơi ngay vào một cái lồng mới. Lượt ghé tính cả những cái lồng ấy.

Vậy câu hỏi "các phân tử trong chất lỏng có gặp nhau ít hơn không?" có hai câu trả lời. Gặp bạn mới: đúng, ít hơn. Va vào nhau: không, nhiều hơn. *Với một phản ứng thì cái nào trong hai cái ấy đáng kể?* Điều đó tuỳ vào các bạn phản ứng. Nếu chúng phản ứng ngay ở lần chạm đầu tiên thì chỉ số lượt ghé là đáng kể, và mọi cú va về sau đều đến quá muộn. Nếu trong một triệu cú va chỉ có một cú thành công thì cú va nào cũng đáng như nhau, dù nó đến một mình hay trong một nhóm. Khi ấy đám đông không gây tổn thất gì. Hãy nhớ hai trường hợp này. Chương này đi qua đi lại giữa chúng.

Trong @fig:cro-two-in-a-cage, hãy cho hai người đi bắt đầu bước, rồi đếm.

::: figure fig:cro-two-in-a-cage {fig=p4-12-two-in-a-cage width=1 interactive=two-in-a-cage}
Hai người đi trên giấy kẻ ô, lúc đầu đứng cạnh nhau. Ba thời điểm của một lượt ghé: lúc đầu, sau vài bước, và khi họ đã rời nhau. Các dấu tô kín đếm số lần chạm. Kết quả mô phỏng. Trong bản đọc trên máy, bạn tự đi từng bước.
:::

## Ánh sáng đã cho thấy cái lồng ra sao {#sec:cro-light}

Làm sao thấy được một cái lồng chỉ tồn tại mười picôgiây? Năm 1934, James Franck và Eugene Rabinowitch có ý nghĩ là hãy nhìn vào những cặp được *sinh ra* cùng nhau [@franck1934]. Chúng tôi chỉ biết bài báo của họ qua nhan đề và qua các tài liệu về sau. Hãy lấy iodine, $\ce{I2}$. Ánh sáng mở phân tử ra, và hai nguyên tử iodine đứng ở chỗ trước đó là một phân tử. Trong một chất khí loãng, cả hai bay đi, và phân tử nào đã mở thì mở rất lâu. Trong một chất lỏng, hai nguyên tử thấy mình ở trong cùng một cái lồng. Chúng va vào nhau, và vì hai nguyên tử iodine chẳng có lí do gì để chờ, nhiều cặp nối lại ngay (@fig:cro-joined). Nhìn từ bên ngoài thì như thể một phần ánh sáng đã chẳng làm được gì.

::: figure fig:cro-joined {fig=p4-12-joined-again width=1}
Ánh sáng mở một phân tử trong chất lỏng. Hai nguyên tử ngồi trong một cái lồng. Có những cặp nối lại, và coi như chưa có gì xảy ra. Có những cặp rời nhau, và mỗi nguyên tử đi một ngả.
:::

Điều này đếm được. Bạn chiếu vào một lượng ánh sáng đã biết, và đo xem một chất khác bắt được bao nhiêu nguyên tử. Trong các chất lỏng thường gặp, 30 đến 80 phần trăm số cặp thoát ra. Trong một chất dẻo rắn, nơi các vách hầu như không nhúc nhích, chỉ có 1 đến 10 phần trăm thoát được [@wikipediacageeffect2026]. Chất lỏng càng sánh thì số cặp thoát ra càng ít. Và nhờ đó người ta biết rằng các vách gây ra chuyện này, chứ không phải phân tử.

Bạn có nói được khả năng ấy phụ thuộc vào cái gì không? Hãy đặt hai bạn phản ứng cách nhau $r_0$ (tính giữa hai tâm) trong một chất lỏng, và gọi $d$ là khoảng cách ở đó chúng chạm nhau và nối lại. Khi ấy khả năng để chúng *không bao giờ* gặp nhau là
$$ p_\text{thoát} = 1 - \frac{d}{r_0}. $$ {#eq:cro-escape}
Bài @exr:cro-chance-to-escape chứng minh công thức này. Nó đúng cho hai bạn trung hoà trong một chất lỏng hoàn toàn mịn, không có hạt, nên với một cặp còn đang chạm nhau thì nó thô. Nhưng hãy đọc nó. Hai bạn ở cách nhau gấp đôi khoảng chạm thì một nửa số lần rời nhau hẳn. Ở cách nhau *gấp mười* khoảng ấy, trong mười cặp vẫn có một cặp tìm lại được nhau (@fig:cro-escape). Giữa đám đông, người ta lạc nhau từ từ.

::: figure fig:cro-escape {fig=p4-12-chance-to-escape width=0.8}
Khả năng rời nhau mãi mãi theo khoảng cách lúc xuất phát, tính bằng bội số của khoảng cách $d$ ở đó hai bạn chạm nhau. Tính từ @eq:cro-escape.
:::

Ở đây có một cái bẫy cho mọi người vẽ cơ chế. Nếu một phân tử vỡ thành hai phần A và B trong chất lỏng, rồi sau đó bạn lại tìm thấy AB, bạn có thể nghĩ rằng chẳng có gì vỡ cả. Có thể nó đã vỡ và nối lại trong lồng của nó. Có một mẹo để biết. Bạn trộn hai loại phân tử, AA và BB, rồi để cả hai rã ra. Nếu các phần bơi tự do trước khi nối lại thì bạn cũng tìm thấy AB. Nếu chúng nối lại trong lồng thì bạn *không* tìm thấy phân tử AB nào.

::: check chk:the-cage
1. Hãy nhìn hai hàng lần chạm trong @fig:cro-check-cage. Hàng nào là của một chất lỏng?
2. A phản ứng với B ở một trong mười triệu cú va. Trong chất lỏng, các lượt ghé hiếm. Với phản ứng này, đó có phải là một bất lợi không?
3. Hai nguyên tử từ một phân tử ở cách nhau 1,2 nm, và chúng chạm nhau ở 0,4 nm. Trong một trăm trường hợp, có bao nhiêu trường hợp chúng rời nhau mãi mãi?
4. Cùng một phân tử được ánh sáng mở ra trong một thứ dầu loãng và trong một thứ dầu sánh. Ở đâu bạn bắt được nhiều nguyên tử tự do hơn?
:::

::: figure fig:cro-check-cage {fig=p4-12-check-cage width=1}
Dùng cho câu 1 của phần tự kiểm tra. Hai hàng lần chạm của một phân tử với một bạn phản ứng, có cùng số vạch.
:::
