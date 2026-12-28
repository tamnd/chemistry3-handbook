---
title: Một gen, nhiều lời nhắn
source: content/B3-molecular-biology-for-chemists/07-rna-processing/05-one-gene-many-messages.md
source_hash: 339aad28
translator: agent:vi-2026-12
reviewed_by: ""
---

Nếu một gen đến thành từng mảnh, người ta có thể ghép các mảnh theo hơn một cách. Điều này cũng được thấy năm 1977, ở cùng con virus có những cái vòng. Đó là một tai nạn, hay nó có ích?

## Giữ hay bỏ {#sec:rnp-keep-or-leave}

::: definition def:rnp-alternative-splicing (Sự cắt nối thay thế) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Sự cắt nối thay thế** nghĩa là các bản chép của một gen được cắt nối theo hơn một cách, vì vậy một gen cho nhiều lời nhắn khác nhau.
:::

Có vài cách để làm việc này. Một exon có thể bị bỏ ra. Một exon có thể bắt đầu hoặc kết thúc ở một ranh giới khác. Hoặc một intron có thể ở lại. Ở động vật có vú, cách đầu tiên thường gặp nhất và cách cuối cùng hiếm nhất [@wikipediaalternativesplicing2026].

::: figure fig:rnp-keep {fig=b3-07-keep-or-leave interactive=keep-or-leave width=1}
Một gen có năm exon. Exon đầu và exon cuối luôn ở lại, còn mỗi exon trong ba exon ở giữa có thể ở lại hoặc ra đi. Trên màn hình, bạn là người chọn.
:::

::: example ex:rnp-how-many-messages (Ba cái công tắc)
Trong @fig:rnp-keep có ba exon có thể ở lại hoặc ra đi. Mỗi lựa chọn không phụ thuộc vào các lựa chọn kia. Có thể có bao nhiêu lời nhắn?
$$ 2 \times 2 \times 2 = 2^{3} = 8 . $$
Với mười exon như thế thì có $2^{10} = 1024$. Trong một cách sắp xếp khác, một trong nhiều exon được chọn. Một gen của ruồi giấm có bốn nhóm như vậy, với 12, 48, 33 và 2 exon [@schmucker2000; @wikipediaalternativesplicing2026]. Nó có thể cho
$$ 12 \times 48 \times 33 \times 2 = \qty{38016}{} $$
lời nhắn. Con số ấy lớn hơn số gen của con ruồi.
:::

Với protein thì chuyện này có đáng kể không? Hãy nhìn một trường hợp đã biết rõ. Ở ruồi giấm, một gen có sáu exon cho hai lời nhắn. Ở con đực, các exon 1, 2, 3, 5 và 6 được nối lại, còn ở con cái là các exon 1, 2, 3 và 4. Hai protein ấy bật và tắt những gen khác nhau, và một cái dẫn đến ruồi đực, cái kia dẫn đến ruồi cái [@wikipediaalternativesplicing2026]. Một gen, hai protein, và hai cơ thể.

Ai chọn? Không ai cả. Một ranh giới có một dấu hiệu yếu. Trong một loại tế bào, có một protein ngồi xuống bên cạnh nó và giúp U1 hoặc U2 bám chắc. Trong một loại tế bào khác, protein ấy không có, hoặc một protein khác che mất chỗ đó. Vì vậy cùng một RNA gặp những bạn khác nhau ở những tế bào khác nhau.

## Còn gen của chính chúng ta? {#sec:rnp-three-messages}

::: figure fig:rnp-three-messages {fig=b3-07-three-messages-one-gene width=1}
Ba lời nhắn của gen insulin có trong danh sách của Ensembl, vẽ đúng tỉ lệ. Phần đậm là văn bản cho protein, và nó giống nhau ở cả ba.
:::

Ensembl liệt kê sáu lời nhắn cho gen insulin [@ensemblinsulin2026]. Ba trong số đó nằm trong @fig:rnp-three-messages. INS-202 là lời nhắn mà cuốn sách này dùng. INS-201 bắt đầu ở một chỗ khác, với exon 1 dài hơn. Ở INS-203, cỗ máy đã để intron 1 lại, và vì vậy lời nhắn có 639 chữ thay cho 465. Còn ba protein khác nhau ở đâu? Không ở đâu cả. Cả ba có cùng 110 amino acid, vì intron 1 nằm trước văn bản.

Vậy "nhiều lời nhắn" không có nghĩa là "nhiều protein". Bạn sẽ gặp ba lời nhắn còn lại trong @lab:rnp-messages-of-insulin, và ở đó bạn cũng sẽ thấy một danh sách như thế không nói điều gì.

Chuyện này phổ biến đến đâu? Năm 2008, hai nhóm đã đọc hàng triệu mẩu ngắn của các lời nhắn từ mô người. Họ thấy rằng 92 đến 95 phần trăm các gen người có nhiều exon cho hơn một lời nhắn [@pan2008; @wang2008]. Con số ấy có trong phần lớn sách ngày nay. Nhưng hãy đọc nó cùng với mối nghi của bạn từ @sec:rnp-how-often-wrong. Một cỗ máy sai ở một trong một nghìn intron thì cũng cho hơn một lời nhắn từ mỗi gen. Nếu bạn đọc đủ nhiều mẩu, bạn tìm ra mọi lần trượt tay.

Một số lời nhắn là những lựa chọn có ích, và một số khác là nhiễu. Mỗi phần lớn bao nhiêu thì những người nghiên cứu chuyện này còn tranh cãi. Có người nói rằng phần lớn lời nhắn hiếm là lỗi, và ai cho rằng một lời nhắn có ích thì phải chứng tỏ điều đó [@wikipediaalternativesplicing2026]. Trong nghiên cứu năm 2008, ở 86 phần trăm các gen, lời nhắn thứ hai có tỉ lệ từ 15 phần trăm trở lên [@wang2008]. Đó không phải là một lần trượt tay. Nhưng đó cũng không phải là chứng minh rằng một tế bào cần nó.

## Một cái mũ và một cái đuôi {#sec:rnp-cap-and-tail}

Một lời nhắn còn có hai thay đổi nữa, và chúng nằm ở hai đầu của nó. Một chuỗi RNA có những điểm yếu như mọi chuỗi: enzyme đến một đầu tự do và ăn nó, từng chữ một. Một lời nhắn che chở cả hai đầu của mình.

::: figure fig:rnp-cap-tail {fig=b3-07-cap-and-tail width=1}
Hai đầu của một lời nhắn. Ở phía trước, một chữ G ngồi ngược chiều, do ba phosphate giữ, từ 5′ đến 5′. Ở cuối là một cái đuôi gồm nhiều chữ A.
:::

*Cái mũ.* Khi vài chữ của chuỗi đã ra khỏi cỗ máy chép, một enzyme đặt một chữ G vào phía trước chúng. Nó làm việc này ngược chiều, từ 5′ đến 5′, với ba phosphate giữa hai đường (@fig:rnp-cap-tail). Rồi chữ G nhận một nhóm $\ce{CH3}$ ở nguyên tử nitơ số 7 của nó. Phía trước của lời nhắn bây giờ trông như một đầu loại 3′. Một enzyme chuyên ăn từ đầu 5′ không thấy gì mà nó nhận ra. Và về sau, ribosome dùng cái mũ làm tay nắm [@wikipediafiveprimecap2026].

*Cái đuôi.* Cỗ máy chép chạy quá chỗ kết thúc của gen. Các protein tìm thấy một tín hiệu trong RNA mới và cắt chuỗi ở đó. Rồi một enzyme gắn thêm các chữ A, hết chữ này đến chữ khác, khoảng 250 chữ. Nó dùng ATP, và nó không cần khuôn [@wikipediapolyadenylation2026]. Vậy cái đuôi không được viết trong gen nào cả. Trong tế bào nó ngắn dần theo thời gian, và khi nó đã ngắn, lời nhắn bị phá đi. Nó là một cây nến cháy lụi dần.

Cả ba thứ, cái mũ, các mối nối và cái đuôi, được làm ra trong lúc bản chép còn đang mọc hoặc ngay sau đó. Chỉ khi ấy lời nhắn mới rời nhân. Chúng ta đếm các chữ của lời nhắn từ chữ đầu đến chữ cuối của các exon, 465 chữ, và không tính mũ và đuôi.

Vậy tất cả những thứ này để làm gì? Quay lại câu hỏi ở trang đầu: vì sao lại viết một văn bản mà hai phần ba của nó để cắt bỏ? Bây giờ chúng ta có thể nói các mảnh *có ích cho việc gì*. Chúng để cho một gen cho nhiều protein. Một số intron chứa tín hiệu, hoặc chứa những mẩu RNA có việc riêng [@wikipediaintron2026]. Nhưng "có ích cho" không phải là "sinh ra vì". Với phần lớn intron, không ai biết chúng có nhiệm vụ gì. Có lẽ chúng là những vị khách tốn ít đến mức được ở lại. Chúng tốn bao nhiêu? Bạn có thể tính ở @exr:rnp-price-of-letters.
