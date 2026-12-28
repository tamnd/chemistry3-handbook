---
title: Một cỗ máy được dựng lại mỗi lần
source: content/B3-molecular-biology-for-chemists/07-rna-processing/04-a-machine-that-is-built-each-time.md
source_hash: 41e4c82f
translator: agent:vi-2026-12
reviewed_by: ""
---

Các intron của chính chúng ta không tự ra. Hãy cho bản chép RNA của gen insulin vào nước sạch, và nó vẫn y nguyên. Trong tế bào của bạn, một cỗ máy lấy các intron ra, và đó là một trong những cỗ máy lớn nhất mà tế bào có. Nó làm được gì mà chuỗi không làm được?

## Dựng ngay tại chỗ {#sec:rnp-built-on-the-spot}

::: definition def:rnp-spliceosome (Thể cắt nối) {lean="none: một định nghĩa, không có gì để chứng minh"}
Một **thể cắt nối** là cỗ máy bằng RNA và protein lấy các intron ra khỏi lời nhắn. Nó được dựng mới trên từng intron và rã ra khi xong việc.
:::

Nó có năm RNA ngắn và đến khoảng một trăm protein [@wikipediaspliceosome2026]. Các RNA ấy giàu chữ U, vì vậy chúng có tên là U1, U2, U4, U5 và U6. (Cũng có một U3, nhưng nó làm việc khác.) Không có cỗ máy hoàn chỉnh nào trôi quanh để chờ một intron. Các phần của nó đến lần lượt, và vài phần rời đi trước nhát cắt.

::: figure fig:rnp-parts {fig=b3-07-parts-come-and-go width=1}
Cuộc đời của một cỗ máy trong năm khung. Chỉ có năm RNA được vẽ, mỗi cái là một hình tròn. Mỗi cái mang theo những protein của nó.
:::

Hãy đi theo @fig:rnp-parts từ trái sang phải [@galej2016; @wikipediaspliceosome2026].

1. *U1 tìm ra ranh giới thứ nhất.* Nó có những chữ ghép đôi với các chữ quanh GU. U2 ghép đôi với các chữ quanh chữ A của điểm nhánh. Chính chữ A thì không tìm được bạn ở đó, và nó phồng ra ngoài. Vì vậy nhóm OH của nó đứng tự do, sẵn sàng tấn công.
2. *Ba cái cùng đến.* U4, U5 và U6 đến thành một khối. U5 giữ đoạn cuối của exon 1.
3. *U1 và U4 rời đi.* U4 đã giữ cho U6 khép lại, như một cái nắp giữ cây bút. Bây giờ U6 thế chỗ U1 ở ranh giới thứ nhất. Lưỡi dao đã sẵn sàng.
4. *Hai bước.* Trước tiên điểm nhánh hình thành, rồi cỗ máy dịch đi, và sau đó mối nối khép lại.
5. *Tất cả rã ra.* Lời nhắn được buông ra. Rồi phần còn lại được tháo thành từng mảnh, và thòng lọng được mở ra. Trong tế bào người, ba protein động cơ và một enzyme làm việc này [@boreikaite2026].

Vì sao phải đi đường dài như vậy? Vì các dấu hiệu ở ranh giới thì yếu (@sec:rnp-borders). Ở đây ranh giới thứ nhất được đọc hai lần, một lần bởi U1 và về sau bởi U6. Chữ A thì do U2 giữ. Một ranh giới giả khớp dở, và trước nhát cắt cỗ máy vẫn còn có thể rã ra. Đó là mẹo mà bạn đã biết từ sự đọc sửa của một bản chép: hỏi hai lần, với một việc không quay lại được ở giữa.

## ATP dùng để làm gì {#sec:rnp-what-atp-pays}

Ở @sec:rnp-close-the-books bạn đã thấy rằng phần hoá học không cần ATP. Nhưng không có ATP thì không intron nào của một lời nhắn ở người ra được. Vậy nó đi đâu?

::: figure fig:rnp-atp {fig=b3-07-what-atp-pays-for width=1}
Đường đi của một intron, với năng lượng Gibbs của RNA và cỗ máy. Hai bước của phần hoá học gần như bằng phẳng. Mỗi lần rơi là một bước mà ATP trả tiền. Đây là một phác hoạ, và chỉ hình dạng của nó là có nghĩa.
:::

Nó đi vào cỗ máy. Giữa các bước có những protein dùng ATP để kéo các chuỗi xoắn RNA ngắn tách ra. Ở nấm men, một cái lấy ranh giới thứ nhất khỏi tay U1. Một cái khác gỡ U4 khỏi U6. Cái thứ ba dịch cỗ máy đi sau bước thứ nhất. Cái thứ tư buông lời nhắn ra, và cái thứ năm tháo phần còn lại [@galej2016].

Bạn có thể so nó với một cửa soát vé. Cái cửa không cõng bạn. Nhưng nó chỉ cho bạn qua theo một chiều, và nó có thể giữ bạn lại cho đến khi vé của bạn được đọc. Với mỗi ATP, một trạng thái bị bỏ lại phía sau hẳn. Thứ mà năng lượng mua là *thứ tự trong thời gian* và một lần nhìn thứ hai, chứ không phải một liên kết.

## Trái tim của cỗ máy {#sec:rnp-heart}

Bây giờ là câu hỏi đã bỏ ngỏ suốt ba mươi năm. Cỗ máy có một trăm protein và năm RNA. Cái nào trong số đó cắt? Bạn có thể đặt cược vào các protein, và nhiều người đã làm thế.

::: figure fig:rnp-heart {fig=b3-07-heart-of-the-machine width=1}
Trái tim của một thể cắt nối ở nấm men sau bước thứ nhất. Các dải là RNA, hai quả cầu là magnesium, và các chấm xám là những amino acid trong vòng 40 Å. Vị trí lấy từ bản ghi 5LJ3 [@pdb5lj3].
:::

Năm 2013, một nhóm đã thử từng chỗ một của U6. Họ thấy rằng U6 giữ các ion kim loại giúp nhóm rời đi, ở cả hai bước [@fica2013]. Rồi các bức hình đến. Trong bản ghi 5LJ3, cỗ máy đứng ở sau bước thứ nhất, với điểm nhánh đã xong và mối nối còn mở [@galej2016]. Chúng tôi dùng một chương trình nhỏ để hỏi về láng giềng của hai ion magnesium. Nguyên tử gần nhất của một RNA cách 2,3 Å. *Nguyên tử gần nhất của một protein cách 8,1 Å.*

Vậy con dao là RNA. Các protein giữ nó, đưa nó đến, mở nó ra và tháo nó đi. Thể cắt nối là một ribozyme với một đội giúp việc lớn. Và bây giờ bạn thấy vì sao intron năm 1982 và cái thòng lọng của @fig:rnp-lariat quan trọng đến thế. Chúng làm cùng một việc với hai ion, và chúng mang con dao ngay trong chuỗi của mình. Ở các intron của chúng ta, con dao đã thành một vật riêng. Nhờ vậy intron có thể có gần như bất kì độ dài nào và bất kì văn bản nào, miễn là hai đầu của nó đúng.

Hãy mang theo một lời nhắc. Ở 3,8 Å, một bản đồ không cho thấy từng nguyên tử. Các vị trí là một mô hình khớp với bản đồ, và 2,3 Å có thể là 2,1. Nhưng không sai số nào của bản đồ này biến 8 Å thành 2 được.

## Nó sai bao nhiêu lần? {#sec:rnp-how-often-wrong}

Một mối nối lệch một chữ làm hỏng mọi thứ phía sau nó, vì văn bản được đọc theo từ ba chữ. Chuyện ấy xảy ra bao nhiêu lần? Trong điều kiện tốt nhất, có thể một mối nối trong 100 000 là sai. Ở các gen thật, người ta nói con số không dưới một intron trong một nghìn, và với cả một gen thì đến 2 hoặc 3 trong 100 [@wikipediarnasplicing2026]. Hãy so với sự sao chép DNA ở Chương 4, với chưa đến một lỗi trong một tỉ chữ. Đứng cạnh nó, cỗ máy của chương này là một người thợ vụng.

Một tế bào sống được với điều này. Một lời nhắn sai là một trong nhiều lời nhắn, và tế bào có một bộ phận kiểm soát tìm ra nhiều cái sai và phá chúng đi. Chỉ khi chính *gen* có một chữ sai ở ranh giới thì mọi lời nhắn mới đều sai, và vài bệnh di truyền đến từ một chữ như thế. Đó là tất cả những gì chúng tôi nói về bệnh ở đây.

::: check chk:rnp-one-letter-off
::: figure fig:rnp-check-off {fig=b3-07-check-one-letter-off width=1}
Đoạn cuối của exon 2 và đoạn đầu của exon 3 trong gen insulin. Ở trên là mối nối đúng, ở dưới là một mối nối mà nhát cắt thứ nhất đến muộn một chữ.
:::

Các từ ba chữ được đánh dấu ở hàng trên. Từ ở bên trái mối nối kết thúc như trong lời nhắn thật.

1. Trong @fig:rnp-check-off, hãy đánh dấu các từ ba chữ ở hàng dưới. Từ nào là từ đầu tiên thay đổi?
2. Mối nối lệch một chữ. Vì sao một lỗi ba chữ thường đỡ tệ hơn?
3. Exon 1 của gen insulin không có văn bản cho protein. Một lỗi một chữ ở cuối *exon 1* làm gì với protein?
:::
