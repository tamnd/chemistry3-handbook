---
title: Bài tập
source: content/B3-molecular-biology-for-chemists/06-transcription/exercises.md
source_hash: c720b15e
translator: agent:vi-2026-12
reviewed_by: ""
---

Mọi gen, tế bào và lời nhắn không có nguồn đều được đặt ra cho trang này. Hãy lấy 9,28 triệu chữ cho cả hai mạch của *E. coli*, 6,11 tỉ cho cả hai mạch của một bộ của người, 50 chữ mỗi giây cho cỗ máy, và $4{,}63 \times 10^{-5}$ chữ sai cho mỗi chữ của một lời nhắn.

## Những bước đầu tiên

::: exercise exr:trx-three-lines-six-ends {level=1 kind=context views=true}
Một ngân hàng dữ liệu in một mẩu của một gen: 5′-ATGCCATTGC-3′.

1. Vẽ mẩu này thành ba vạch, hai mạch DNA và lời nhắn nằm giữa chúng, với đủ sáu đầu. Đánh dấu đầu mà lời nhắn mọc ra.
2. Viết lời nhắn.
3. Trên một nhiễm sắc thể khác, cũng mười chữ ấy nằm trong mạch *được đọc*. Viết lời nhắn đó từ đầu 5′ của nó.
4. Trong trường hợp thứ nhất có bao nhiêu diphosphate đi ra?
:::

::: exercise exr:trx-longer-words {level=1 kind=computation}
1. Do ngẫu nhiên, có bao nhiêu chỗ trong *E. coli* mang một từ năm chữ nhất định? Với tám chữ, và với mười chữ thì bao nhiêu?
2. Một từ có tám chỗ, và ở một chỗ trong đó T cũng tốt như C. Bây giờ có bao nhiêu chỗ ngẫu nhiên?
3. Một người bạn nói: "Hai từ năm chữ cho số chỗ ngẫu nhiên gấp đôi một từ." Khi nào thì đúng, và khi nào thì sai đến hai nghìn lần?
:::

::: exercise exr:trx-one-gene-in-time {level=1 kind=computation}
Một gen có 3000 chữ.

1. Một cỗ máy cần bao lâu với 40 chữ mỗi giây, và với 80?
2. Cứ 6 s thì một cỗ máy mới khởi đầu. Có bao nhiêu cỗ máy trên gen cùng một lúc, nếu mỗi cỗ máy làm 50 chữ mỗi giây?
3. Từ cỗ máy này đến cỗ máy tiếp theo có bao nhiêu chữ?
4. Một nửa số lời nhắn biến mất sau 5 phút. Việc nào lâu hơn, làm ra lời nhắn này hay mất nó?
:::

::: exercise exr:trx-two-wrong-ends {level=1 kind=context views=true}
Một hình vẽ trong một tập vở ở trường, kể bằng lời: mạch được đọc nằm ở dưới, và từ trái sang phải nó là 3′-TACGGA-5′. Lời nhắn nằm trên nó, từ trái sang phải là 3′-AUGCCU-5′. Một mũi tên nói rằng cỗ máy đi về bên phải.

1. Vẽ nó đúng như lời kể, rồi vẽ lại cho đúng.
2. Có bao nhiêu đầu bị sai?
3. Các chữ có thể ở nguyên chỗ không?
4. Cỗ máy sẽ phải đi về chiều nào, nếu các đầu của lời nhắn đúng như trong vở? Vì sao không cỗ máy nào làm như vậy?
:::

## Hai ý cùng một lúc

::: exercise exr:trx-find-the-start {level=2 kind=data views=true}
::: figure fig:trx-problem-start {fig=b3-06-problem-find-the-start width=1}
Một văn bản 120 chữ, tự đặt ra. Đó là mạch được in. Một chỗ bắt đầu ẩn trong đó.
:::

1. Tìm mọi chỗ có một TATAAT hoàn hảo, và mọi chỗ có một TTGACA hoàn hảo.
2. Chỗ nào trong đó thuộc về một chỗ bắt đầu thật? Hãy thử cái hộp bạn ở khoảng cách 17 chữ.
3. Lời nhắn bắt đầu ở chữ thứ bảy sau chữ cuối của hộp −10. Chữ nào của văn bản là +1?
4. Viết mười chữ đầu tiên của lời nhắn.
5. Vì sao bạn không quyết định được điều này khi chỉ có hộp TATAAT?
:::

::: exercise exr:trx-five-hundred-messages {level=2 kind=computation}
Lời nhắn của insulin có 465 chữ sau khi bị cắt. Hãy lấy tỉ lệ lỗi của *E. coli*.

1. Tỉ lệ các lời nhắn này có ít nhất một chữ sai là bao nhiêu?
2. Một tế bào làm ra 500 lời nhắn như thế. Bao nhiêu trong số đó có lỗi?
3. Mỗi lời nhắn được đọc 40 lần. Có bao nhiêu protein đến từ những lời nhắn có lỗi? Có phải protein nào trong đó cũng có một amino acid sai không?
4. Trong một tế bào khác, *gen* có một chữ sai. Bao nhiêu trong 500 lời nhắn có chữ sai ấy?
:::

::: exercise exr:trx-who-pays {level=2 kind=context}
1. Cỗ máy đi qua một đoạn giàu G và C. Phía trước nó phải có một cặp mở ra, và việc đó khó. Nó lấy lại năng lượng ở đâu?
2. Vì sao phép tính này không dùng được cho bong bóng *đầu tiên*?
3. Một thay đổi trong gen biến TATAAT thành GCCGGC, và cỗ máy vẫn gắn vào đó tốt như trước. Bạn chờ đợi gì về số lời nhắn?
4. Khi đi, cỗ máy không cần ATP cho việc mở. Thế mà mỗi bước lại dùng ATP, CTP, GTP hoặc UTP. Chúng cần cho việc gì?
:::

::: exercise exr:trx-hands-that-help-each-other {level=2 kind=computation}
Ở nhiệt độ cơ thể, $RT$ là 2,58 kJ/mol. Ở một chỗ bắt đầu, cỗ máy có trọng số 0,01 so với 1 của chỗ trống. Mỗi trợ thủ trong hai trợ thủ chạm vào nó với chỉ 3,0 kJ/mol.

1. Một cái chạm thay đổi trọng số bao nhiêu lần?
2. Chỗ bắt đầu có khách trong phần nào của thời gian khi không có trợ thủ, có một và có hai trợ thủ?
3. Bây giờ hai trợ thủ còn giữ nhau khi cỗ máy có đó, và cái chạm này cũng đáng giá 3,0 kJ/mol. Khi ấy phần thời gian là bao nhiêu?
4. Cái chạm thứ ba làm phần thời gian thay đổi bao nhiêu? Hãy so nó với cái chạm thứ nhất.
:::

::: exercise exr:trx-books-of-five-hundred {level=2 kind=computation}
Một gen 1000 chữ được chép ra 500 lần.

1. Có bao nhiêu chữ được dùng, và bao nhiêu diphosphate đi ra?
2. Trước và sau đó có bao nhiêu chuỗi xoắn của gen này?
3. Một chữ nằm trong mạch chỉ còn một phosphate. Để nạp nó trở lại thành ba, phải tạo ra hai liên kết phosphate. 500 lời nhắn tốn bao nhiêu liên kết?
4. Mọi lời nhắn bị phân huỷ thành từng chữ rời, mỗi chữ có một phosphate. Những gì đã đếm ở trên, cái nào dùng lại được, và cái nào mất hẳn?
:::

::: exercise exr:trx-free-piece {level=2 kind=context views=true}
Một sợi có những hạt quấn 147 cặp, và giữa hai hạt có 50 cặp tự do. Một chỗ bắt đầu cần cả hai hộp và 17 chữ ở giữa, tổng cộng 29 chữ.

1. Vẽ ba hạt với sợi của chúng, một chỗ bắt đầu trong đoạn tự do và một chỗ trên một hạt.
2. Một gen được đặt ngẫu nhiên lên sợi này. Ở bao nhiêu trong 197 chỗ của một đoạn lặp thì cả 29 chữ đều nằm tự do? Đó là tỉ lệ bao nhiêu?
3. Một trợ thủ đẩy một hạt sang bên, để 200 chữ được tự do. Bây giờ chỗ bắt đầu vừa vào bao nhiêu chỗ?
4. Không chữ nào của văn bản bị thay đổi. Vậy cái gì đã thay đổi?
:::

::: exercise exr:trx-a-queue {level=2 kind=estimation}
Trên một gen bận rộn dài 3000 chữ, các cỗ máy đi cách nhau 100 chữ.

1. Có bao nhiêu cỗ máy trên gen?
2. Mỗi phút có bao nhiêu lời nhắn đầy đủ rời ra, với 50 chữ mỗi giây?
3. Sẽ có bao nhiêu lời nhắn rời ra nếu một cỗ máy phải chờ đến khi cỗ máy phía trước làm xong?
4. Độ dài của gen có quan trọng cho câu trả lời của bạn ở câu 2 không? Còn ở câu 3?
:::

## Cho một buổi tối dài

::: exercise exr:trx-how-many-letters {level=3 kind=derivation}
Một tín hiệu $n$ chữ cần đứng chưa đến một lần do ngẫu nhiên trong một văn bản có $G$ chữ trên cả hai mạch.

1. Chứng tỏ rằng $n$ phải lớn hơn $\log G / \log 4$.
2. Tính giới hạn cho *E. coli* và cho một bộ của người.
3. Bây giờ một chữ của tín hiệu được phép sai. Chứng tỏ rằng có $1 + 3n$ từ được tính là "đúng".
4. Bây giờ bộ của người cần bao nhiêu chữ? Thử với 18, 19 và 20.
5. Hai hộp của *E. coli* có mười hai chữ. Có bao nhiêu chỗ ngẫu nhiên nếu hai trong mười hai chữ được phép sai? Điều đó nói gì với bạn về cỗ máy thật?
:::

::: exercise exr:trx-price-of-a-slip {level=3 kind=estimation}
Nạp một chữ từ một phosphate lên ba thì tốn hai liên kết phosphate.

1. Một lời nhắn 1431 chữ tốn bao nhiêu?
2. Các intron bị cắt ra, và còn lại 465 chữ. Bao nhiêu phần trăm của cái giá đã trả cho những chữ bị vứt đi?
3. Một chỗ bắt đầu được dùng 10 s một lần, suốt một ngày. Như thế là bao nhiêu lời nhắn, và bao nhiêu liên kết?
4. Một gen trong DNA được chép một lần, với hai mạch. Hãy so cái giá của bản chép này với cái giá của các lời nhắn trong một ngày.
5. Một tế bào có tiết kiệm được nhiều không nếu nó làm ra lời nhắn ít lỗi hơn? Hãy nêu những điều phải biết để trả lời.
:::

::: exercise exr:trx-small-mistakes {level=3 kind=derivation}
Mỗi chữ của một lời nhắn sai với xác suất $e$, và $N$ là số chữ.

1. Viết tỉ lệ $S$ của các lời nhắn lành lặn, rồi lấy lôgarit của nó.
2. Với $e$ nhỏ, lôgarit tự nhiên của $1 - e$ gần bằng $-e$. Chứng tỏ rằng $S$ gần bằng $2{,}718^{-eN}$.
3. Với $eN$ bằng bao nhiêu thì một nửa số lời nhắn lành lặn? Đó là độ dài nào với $4{,}63 \times 10^{-5}$ và với $2{,}69 \times 10^{-5}$?
4. Nhiều người tính $S = 1 - eN$. Hãy thử nó với 1000 và với 10 000 chữ. Khi nào thì nó đủ tốt?
5. $1 - eN$ cho ra gì với 30 000 chữ, và vì sao điều đó không thể đúng?
:::

::: exercise exr:trx-a-larger-library {level=3 kind=context}
1. Một thư viện có số chữ tăng gấp đôi. Một tín hiệu phải dài thêm bao nhiêu để vẫn chắc chắn như trước?
2. Bộ của người có số chữ gấp 658 lần *E. coli*. Một tín hiệu cần thêm bao nhiêu chữ?
3. Một tế bào có thể có một từ dài 17 chữ cho mỗi gen, và một người đọc cho mỗi từ. Hãy nêu hai chỗ rắc rối của kế hoạch này.
4. Với những trợ thủ mà mỗi cái đọc một từ ngắn, 1600 protein phục vụ chừng 20 000 gen. Mánh ở đây là gì?
5. Cái giá của mánh ấy là gì? Hãy nghĩ đến một gen tình cờ có đúng các từ.
:::
