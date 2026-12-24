---
title: Chớp sáng
source: content/P4-chemical-kinetics/13-faster-than-mixing/04-the-flash.md
source_hash: af34b92b
translator: agent:vi-2026-12
reviewed_by: ""
---

Chương 6 gặp khó với những chất nấp bên trong, mà ở đây ta gọi gọn là *chất ẩn*. Chúng ít, vì mỗi phân tử vừa sinh ra đã rời đi. Lượng tồn bằng dòng nhân với thời gian ở lại (@eq:nev-stock), mà thời gian ở lại thì ngắn. Bạn không kéo dài thời gian ở lại được. Nhưng nếu cả dòng của một giờ đến trong một thoáng thì sao?

## Chớp thứ nhất tạo ra, chớp thứ hai nhìn {#sec:jum-two-flashes}

::: definition def:jum-flash-photolysis (Quang phân bằng chớp sáng) {lean="none: định nghĩa một phương pháp"}
Trong phương pháp **quang phân bằng chớp sáng**, một chớp sáng mạnh và ngắn tách ra hoặc kích thích nhiều phân tử cùng một lúc. Một ánh sáng thứ hai, yếu hơn và đến muộn một khoảng đã biết, cho thấy có những gì ở đó.
:::

Chữ *quang phân* nghĩa là cắt bằng ánh sáng. @fig:jum-two-flashes vẽ cả hai chớp. Trong một thoáng có nhiều chất ẩn hơn bao giờ hết, và trong thoáng ấy người ta ghi được phổ của nó.

::: figure fig:jum-two-flashes {fig=p4-13-two-flashes width=1}
Chớp thứ nhất tạo ra chất ẩn ở khắp cuvet. Chớp thứ hai đến sau một chút, đi qua cuvet, và một lăng kính trải nó ra thành các màu. Những dải tối cho biết có gì ở đó vào thời điểm ấy. Hình vẽ minh hoạ.
:::

Bạn có thể hỏi ánh sáng thứ hai hai loại câu hỏi, và người ta dùng cả hai [@porter1967].

- **Mọi màu ở một thời điểm.** Một bức ảnh cho thấy mọi chất lấy đi một màu của ánh sáng. Đó là một thời điểm. Muốn có thời điểm tiếp theo, bạn làm lại tất cả với một độ trễ khác.
- **Một màu ở mọi thời điểm.** Ánh sáng thứ hai để sáng liên tục, và đầu dò theo dõi chỉ một màu. Một chớp cho cả đường cong của một dải.

Loại thứ nhất nói cho bạn *ai* ở đó. Loại thứ hai nói *bao lâu*.

::: figure fig:jum-flash-delay {fig=p4-13-flash-delay width=1}
Một dãy phổ tự đặt ra. Cùng một hỗn hợp nhận cùng một chớp năm lần, và ánh sáng thứ hai lần nào cũng đến muộn hơn lần trước. Một dải thấp đi sau chớp rồi cứ thấp như thế. Một dải đến rồi đi. Một dải đến rồi ở lại.
:::

Hãy xem @fig:jum-flash-delay thong thả. Mỗi dòng là một thời điểm. Trên cùng là hỗn hợp trước khi chớp, với một dải. *Dải nào thuộc về chất ẩn?* Đừng tìm dải cao nhất. Hãy tìm dải vắng mặt ở dòng đầu *và* cả ở dòng cuối.

## Cuốn phim của một dải {#sec:jum-film-of-a-band}

Hãy đọc vẫn dãy ấy từ trên xuống theo một màu, và bạn có một đường cong theo thời gian. Với dải của chất ẩn, đó là đường cong mà bạn biết từ @fig:nev-hidden-curve: lên rồi xuống. Nhưng có một khác biệt. Ở đó, chất ấy đến từ từ, từ A. Ở đây, chớp tạo ra nó cùng một lúc, nên đường cong bắt đầu ở trên đỉnh.

::: figure fig:jum-band-that-comes-and-goes {fig=p4-13-band-that-comes-and-goes width=1}
Hai màu của dãy phổ theo thời gian. Dải của chất ẩn giảm với thời gian 2,0 µs, và dải của sản phẩm tăng cũng với thời gian ấy. Đó là một dấu hiệu rằng chất này biến thành chất kia. Kết quả tính toán.
:::

Hãy nhìn hai đường cong trong @fig:jum-band-that-comes-and-goes. Dải của chất ẩn giảm với thời gian 2,0 µs, còn sản phẩm tăng với 2,0 µs. *Nếu X biến thành P và không thành gì khác thì cả hai phải có cùng một thời gian.* Vậy cái bạn cần tìm là một thời gian chung, và đó là một lí lẽ tốt hơn một bức hình đẹp. Nó vẫn chưa phải là chứng minh. Hai thứ có thể tình cờ nhanh bằng nhau, hoặc cả hai cùng chờ một thứ thứ ba.

::: figure fig:jum-slide-the-delay {fig=p4-13-slide-the-delay width=1 interactive=slide-the-delay}
Bốn thời điểm sau chớp. Trong bản đọc trên máy, bạn dời chớp thứ hai dọc theo thời gian, và thấy ba dải thay đổi, còn các điểm của mỗi dải lớn dần thành một đường cong.
:::

::: example ex:jum-flash (Từ năm con số đến một hằng số)
Độ cao của dải một chất ẩn sau một chớp là 64, 39, 24, 14 và 5 ở 1, 2, 3, 4 và 6 µs. (Tự đặt ra.) Đó có phải là một giai đoạn bậc 1 không, và chất ấy sống bao lâu?

*Các logarit* là 4,16; 3,66; 3,18; 2,64 và 1,61. Mỗi micrôgiây chúng giảm 0,50; 0,48; 0,54, và ở đoạn cuối dài hai micrôgiây là 0,52. Đó là một đường thẳng trong phạm vi sai số đọc.

*Hằng số.* Từ điểm đầu đến điểm cuối: $(4{,}16 - 1{,}61)/5{,}0$ = 0,51 mỗi µs. Vậy $k = \qty{5.1e5}{s^{-1}}$, và thời gian sống trung bình là 2,0 µs.

*Một phép thử.* Một chớp mạnh gấp đôi tạo ra X nhiều gấp đôi. Nếu X tự rã ra thì thời gian vẫn là 2,0 µs. Nếu phải có hai X gặp nhau thì chớp mạnh hơn làm cho thời gian *ngắn hơn*. Độ mạnh của chớp là cái núm phân biệt hai trường hợp ấy.
:::

## Norrish và Porter {#sec:jum-norrish-and-porter}

Năm 1947, Hội Faraday họp để bàn về những chất chỉ sống trong thời gian ngắn. Một diễn giả nói rằng các phương pháp trực tiếp "đơn giản là không thể với tới" những lượng nhỏ như thế, và "lại càng không" đo được chúng trong một phần nghìn của một giây [@porter1967]. Hai năm sau, bài báo đầu tiên về chớp sáng được in ra [@norrish1949].

George Porter và Ronald Norrish ở Cambridge muốn nhìn thấy các gốc tự do, và để làm việc ấy họ dựng một nguồn chớp mạnh. Bạn bè trong hải quân cho họ những thứ cần để tích điện. Sau chớp thì các gốc có đó, và chúng rời đi trong vài miligiây. Ánh sáng nào sẽ cho thấy chúng? *Một chớp thứ hai, muộn hơn một chút.* Ngày nay việc này trông như chuyện hiển nhiên phải làm, "nhưng phải nhiều tháng sau nó mới trở nên hiển nhiên với tôi", Porter nói trong bài giảng Nobel của mình [@porter1967]. Một ý hay thường trông như chẳng có gì khi đã có người nghĩ ra.

::: figure fig:jum-norrish-and-porter {fig=p4-13-norrish-and-porter width=1}
Hai chớp sáng và một bánh xe. Trong dụng cụ đầu tiên, một bánh xe quay đóng lần lượt từng tiếp điểm, và như thế nó định độ trễ giữa hai chớp. Một tấm kính ảnh ghi hình. Hình vẽ theo các bài giảng của [@norrish1967; @porter1967].
:::

Những chớp đầu tiên thì dài, hai đến ba phần nghìn của một giây [@norrish1967]. Độ trễ do một bánh xe quay có hai tiếp điểm tạo ra, như trong @fig:jum-norrish-and-porter. Đèn thì mạnh, và những chiếc đèn sau này còn mạnh hơn. Người đọc diễn văn trong buổi lễ ước tính chúng ở mức 600 000 kilôoát, nhiều hơn cả thành phố Stockholm dùng trong một buổi chiều mùa đông, và như thế trong khoảng một phần triệu của một giây [@nobelchemistry1967]. (Chớp như thế làm hại mắt, và những người làm việc với nó không bao giờ nhìn vào ánh sáng của nó.)

Họ thấy gì? Trong khí chlorine, các dải của phân tử biến mất sau chớp, rồi trở lại sau vài miligiây, khi các nguyên tử lại tìm thấy nhau [@norrish1967]. Và có một lần hiện ra một phổ mà không ai hỏi đến. Nó thuộc về $\ce{ClO}$. Một phép đo bình thường sẽ không thấy gì cả, vì vài miligiây sau mọi thứ đã trở về như lúc đầu [@porter1967]. *Một chiếc bình trong đó không có gì xảy ra có thể là một chiếc bình trong đó đã xảy ra nhiều chuyện, và bạn đến muộn.*

::: figure fig:jum-nobel-1967 {fig=p4-13-nobel-1967 width=1}
Giải thưởng năm 1967, trong ba cái tên: Eigen, Norrish và Porter. Dưới mỗi tên là điều từ đó người ta thấy được.
:::

## Cái gì giới hạn một chớp sáng {#sec:jum-what-limits-a-flash}

Chính chớp sáng cũng mất thời gian. Chừng nào nó còn sáng, nó còn tạo ra X mới trong khi X cũ rời đi. Vậy một chớp 10 µs không dùng được cho một đời sống 1 µs: bạn thấy hình dạng của ngọn đèn chứ không thấy hoá học. Đó vẫn là cái bẫy của cảm biến chậm trong Chương 1 (@sec:rat-whose-tail), chỉ khác là nằm ở đầu kia của thí nghiệm.

Những chớp đầu tiên dài cỡ miligiây. Đèn tốt hơn xuống đến micrôgiây, rồi laser đưa xuống nanôgiây và xa hơn nữa. Nhưng khi ấy *độ trễ* lại thành nỗi phiền. Một bánh xe không tạo được độ trễ một nanôgiây, và dưới mức đó thì dây dẫn và công tắc cũng chậm. Cái gì đủ nhanh để làm cho ánh sáng đến trễ?

::: check chk:the-flash
1. Trong @fig:jum-check-delay, dải nào thuộc về chất ẩn, dải nào thuộc về chất đầu, dải nào thuộc về sản phẩm?
2. Bạn muốn biết một chất ẩn *là gì*. Bạn lấy mọi màu ở một thời điểm, hay một màu ở mọi thời điểm?
3. Một dải giảm sau chớp với thời gian 5 µs. Bạn làm cho chớp mạnh gấp đôi, và dải giảm còn một nửa trong một nửa thời gian. Chất ấy làm gì?
4. Một ngọn đèn sáng trong 20 µs. Với nó, bạn đo tốt được những đời sống nào: 1 µs, 20 µs hay 1 ms?
:::

::: figure fig:jum-check-delay {fig=p4-13-check-delay width=0.8}
Cho câu 1 của phần tự kiểm tra. Độ cao của ba dải sau một chớp ở thời điểm không. Tự đặt ra.
:::
