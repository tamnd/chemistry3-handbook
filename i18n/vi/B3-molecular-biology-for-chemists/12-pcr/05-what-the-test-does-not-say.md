---
title: Phép thử không nói điều gì
source: content/B3-molecular-biology-for-chemists/12-pcr/05-what-the-test-does-not-say.md
source_hash: 2c4c5dbf
translator: agent:vi-2026-12
reviewed_by: ""
---

Đường cong đã vượt vạch. Bây giờ bạn biết gì? Đúng một câu: *trong ống này đã có ít nhất một mảnh DNA mà cả hai đoạn mồi bám vào được, quay mặt vào nhau, không cách nhau quá xa.* Đó là một câu mạnh, và nó ngắn. Người ta thích kéo nó dài ra.

## Bốn câu không có trong đó {#sec:pcr-four-sentences}

::: figure fig:pcr-four-things {fig=b3-12-four-things-not-said width=1}
Một điểm vượt vạch nói điều gì, và bốn điều nó không nói.
:::

*Sống hay chết.* DNA là một phân tử bền chắc (@sec:dna-rna-breaks). Nó còn lại khi tế bào làm ra nó đã mất từ lâu. Các đoạn mồi vẫn bám vào nó y như thế. Phép thử tìm ra một văn bản, không phải một sự sống.

*Nhiều hay ít.* "Có" là một từ không có độ lớn. Điểm vượt vạch nói thêm được một chút, nhưng chỉ khi đặt cạnh một cái thang hoặc một ống thứ hai với cùng hỗn hợp (@sec:pcr-crossing-point).

*Ở đây hay ở nơi khác.* Phép thử tìm thấy cái có trong ống. Nó đã đến đó bằng cách nào là một câu hỏi khác. Một giọt từ một ống cũ đã chạy xong chứa hàng triệu bản chép có các đầu đúng. Nếu một dấu vết của nó rơi vào mẫu tiếp theo, nó cũng được chép như thứ thật. Vì thế các phòng thí nghiệm tách công việc trước các chu kì và công việc sau chúng vào những phòng riêng [@wikipediapcr2026].

*Cả bài hay một đoạn.* Hai đoạn mồi của chúng ta nói đôi điều về 1024 chữ của một gen dài 1431 chữ. Những gì đứng bên trái và bên phải chúng có thể bị thiếu, mà đường cong vẫn như vậy.

Một kết quả như thế có ý nghĩa gì với một con người thì không có trong cuốn sách này. Muốn biết điều đó phải biết mẫu đến từ đâu, được lấy lúc nào và người ta còn thấy gì khác nữa. Có những người được đào tạo cho việc này, và một đường cong chỉ là một trong những thứ họ xem.

## Còn một tiếng "không" thì nói gì? {#sec:pcr-what-a-no-says}

Một đường cong cứ nằm phẳng có nhiều hơn một lí do. Văn bản không có ở đó. Hoặc một thành phần đã bị quên, hoặc có gì đó trong mẫu đã cản enzyme. Vì thế một phòng thí nghiệm thêm các ống đối chứng: một ống biết chắc có văn bản ấy, nó phải nói "có", và một ống có nước thay cho mẫu, nó phải nói "không". Khi một ống đối chứng hỏng, mọi ống khác không nói gì cả.

Còn một lí do nữa, và không đối chứng nào tìm ra nó. Đó là sự ngẫu nhiên.

::: example ex:pcr-three-in-four (Ba phân tử, bốn ống)
Một mẫu có ba phân tử của văn bản. Người ta khuấy đều và chia nó vào bốn ống như nhau. Một ống nhất định không nhận được phân tử nào thường xuyên đến mức nào?

Mỗi phân tử đi vào một ống khác với xác suất 3/4. Cả ba cùng làm thế với xác suất
$$ \left(\frac{3}{4}\right)^3 = \qty{0.42}{} . $$
Vậy cứ năm lần thì hai lần cái ống ấy nói "không", và nó nói đúng: trong nó không có gì. Còn mẫu thì có.
:::

::: figure fig:pcr-one-in-two {fig=b3-12-one-in-two-glasses width=1}
Ba phân tử được chia cho bốn ống, sáu lần. Mô phỏng với một hạt giống cố định. Một ống rỗng cứ rỗng, dù nó chạy bao nhiêu chu kì.
:::

Thêm chu kì có giúp gì không? Không. *Không nhân một tỉ là không.* Cái giúp được là thêm ống hoặc thêm mẫu. Trong 64 cách chia ba phân tử cho bốn ống, 24 cách cho ba ống nói "có", 36 cách cho hai ống, và 4 cách cho một ống. Không cách nào cho không ống, miễn là bạn chạy cả bốn.

Sự ngẫu nhiên này cũng có mặt tốt. Hãy hình dung một mẫu được chia vào hàng nghìn giọt nhỏ, mỗi giọt nói có hoặc không, rồi người ta đếm. Từ tỉ lệ các giọt rỗng, ta tính được đã có bao nhiêu phân tử, *không cần cái thang và không cần hiệu suất.* Phương pháp này gọi là PCR kĩ thuật số, và bài tập @exr:pcr-mean-of-one có công thức của nó.

## Hãy kể cho một người bạn {#sec:pcr-tell-a-friend}

Một người bạn nói: "Họ đã làm PCR với 40 chu kì, nên họ tìm ra hết." Bây giờ bạn gỡ được câu này. Một mẩu văn bản có trong ống thì rất có thể sẽ được tìm thấy, dù chỉ là một phân tử. Một mẩu không có trong giọt thì bốn trăm chu kì cũng không tìm ra. Và nhiều chu kì có cái giá của nó: bất cứ thứ gì khác nhân đôi được, một dấu vết từ phòng bên cạnh hay hai đoạn mồi đã gặp nhau, đều có thời gian để làm việc ấy.

Rồi hãy nói điều mà cái ống nói được. "Trong giọt này đã có một văn bản nằm giữa hai mũi tên này." Mọi điều còn lại là công việc của những người đặt nhiều hơn một câu hỏi.
