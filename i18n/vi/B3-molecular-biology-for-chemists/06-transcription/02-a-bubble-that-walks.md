---
title: Một bong bóng biết đi
source: content/B3-molecular-biology-for-chemists/06-transcription/02-a-bubble-that-walks.md
source_hash: 222e34fe
translator: agent:vi-2026-12
reviewed_by: ""
---

Các chữ cần đọc nằm bên trong chuỗi xoắn, mặt đối mặt với chữ bạn của chúng. Từ bên ngoài, bạn thấy đường và phosphate, và chúng trông như nhau suốt cả dòng. Vậy phải có ai đó mở chuỗi xoắn ra. Và phải có ai đó khép nó lại, nếu không tế bào chẳng mấy chốc sẽ đầy những mạch rời.

Một cỗ máy làm cả hai việc, và ở giữa thì nó viết.

## Cỗ máy {#sec:trx-machine}

::: definition def:trx-rna-polymerase (RNA polymerase) {lean="none: một định nghĩa của một từ, không có gì để chứng minh"}
Một **RNA polymerase** là một enzyme làm ra một mạch RNA dọc theo một mạch DNA. Nó tự mở hai mạch ra, và nó đặt được chữ đầu tiên mà không cần [[primer>|đoạn mồi]].
:::

Cả hai nửa của câu thứ hai hẳn làm bạn hơi ngạc nhiên, nếu bạn còn nhớ Chương 4. Ở đó, cỗ máy cần một cỗ máy khác để mở chuỗi xoắn, và một cỗ máy thứ ba để khởi đầu. Cỗ máy này tự làm hết, không cần ai giúp. Nó trả giá bằng tốc độ: khoảng 40 đến 80 chữ mỗi giây trong *E. coli* [@milo2015faster], trong khi một cái chạc làm được đến một nghìn.

::: figure fig:trx-bubble {fig=b3-06-bubble width=1}
Bong bóng trong gen insulin, từ chữ 5 đến chữ 31. Mười ba cặp đang mở. Mười chữ cuối của lời nhắn nằm trên mạch được đọc, còn những chữ cũ hơn đã rời ra và treo ở phía sau. Cỗ máy đi về bên phải.
:::

Hãy dành một phút cho bức hình này, vì nó chứa cả mục này. Trong đó có ba mạch.

- **Mạch được đọc** nằm ở dưới. Lời nhắn được dựng trên nó, chữ đối chữ. Các cuốn sách khác gọi nó là *mạch khuôn*.
- **Mạch được in** nằm ở trên. Lúc này nó không có việc gì. Ở đây nó có tên như vậy vì các chữ của nó là những chữ mà bạn thấy in trong một ngân hàng dữ liệu. Các cuốn sách khác gọi nó là *mạch mã hoá*.
- **Lời nhắn** ghép đôi với mạch được đọc trên khoảng mười chữ cuối. Rồi nó buông ra và rời cỗ máy qua một cái kênh riêng.

Phần mở ra được gọi là *bong bóng*. Trong một tế bào sống thường có 12 đến 14 cặp mở [@wikipediabubble2026]. Con số ấy không giống nhau trong mọi bức hình về cỗ máy. Trong bức hình mà lát nữa ta sẽ xoay, mười chữ của mạch được đọc không có bạn trên mạch kia [@pdb6alh].

## Cùng một bước, với hai điểm khác {#sec:trx-same-step}

Một chữ được gắn thêm như thế nào? Bạn đã biết rồi. Nó giống với bước trong @sec:rpl-arrows đến mức bạn có thể che phần chữ đi và vẽ nó ra trước.

::: figure fig:trx-same-step {fig=b3-06-same-step-two-differences width=1}
Bước gắn thêm một chữ RNA. Các mũi tên là các mũi tên của Chương 4. Hai điểm khác được tô màu: một nhóm OH trên carbon 2′ của mỗi đường, và U, tức là T không có nhóm methyl.
:::

Oxygen trên carbon 3′ của chữ cuối cùng tấn công phosphorus thứ nhất của chữ mới. Ở phía bên kia, oxygen rời đi cùng với hai phosphate nữa. Hai ion magnesium đứng cạnh, một ở chỗ oxygen tấn công và một ở chỗ hàng phosphate.

Vậy điều gì khác?

1. *Thêm một oxygen.* Mỗi chữ có một nhóm OH trên carbon 2′. Nó không tham gia vào bước này. Nhưng về sau nó có thể quay sang chống lại chính mạch của mình và cắt mạch ấy (@sec:dna-rna-breaks). Với một mảnh giấy để vứt đi thì đó không phải là khuyết điểm.
2. *Bớt một nhóm methyl.* U ghép đôi với A cũng y như T, vì nhóm methyl nằm ở phía xa và không chạm vào chữ bạn. Vì sao DNA lại chịu tốn công dùng T là câu hỏi của @sec:dmg-why-t.

Mọi thứ khác lại là Chương 4: chữ mới chỉ đến ở đầu 3′, một cú đẩy mà chữ mang theo, và một cái túi kiểm tra hình dạng.

## Nhìn nó từ mọi phía {#sec:trx-turn}

Có phải bong bóng chỉ là một hình vẽ? Hãy nhìn một bong bóng đã được đo. Năm 2017, cỗ máy của *E. coli* được cho dừng lại trên những mạch DNA ngắn, được làm đông lạnh, và được nhìn bằng kính hiển vi điện tử. Vị trí các nguyên tử của nó nằm trong bản ghi 6ALH của Ngân hàng Dữ liệu Protein [@pdb6alh].

::: figure fig:trx-turn-machine {fig=b3-06-turn-the-machine interactive=turn-the-machine width=1}
Các mạch bên trong cỗ máy, bản ghi 6ALH. Protein được vẽ như một đám mây, cứ năm amino acid thì có một chấm. Bảy chữ của mạch được in ở trong bong bóng không nhìn thấy được, vì vậy ở đó có một khoảng trống.
:::

Hãy bắt đầu ở bên phải, nơi chuỗi xoắn đi vào. Đi theo mạch đậm về bên trái. Nó rời bạn của nó, gập một góc gắt ở ion màu xanh lục, và ở đây lời nhắn bắt đầu nằm lên nó. Chín cặp DNA với RNA nối tiếp. Rồi hai mạch DNA tìm lại nhau, và chuỗi xoắn đi ra ở phía trên.

Bạn có nghĩ rằng chuỗi xoắn sẽ đi thẳng qua không? Không phải thế. Nó vào từ một phía và đi ra ở phía trên. Chỗ gập đặt đầu của lời nhắn đúng ngay ion magnesium: đường cuối cùng của lời nhắn cách nó 5,6 Å.

## Mạch nào được đọc? {#sec:trx-which-strand}

Đây là nơi xảy ra nhiều lỗi nhất, và chúng xảy ra với cả những người hiểu hết phần còn lại. Vậy hãy đi chậm. Đây là mười hai chữ đầu tiên của gen insulin, với cả hai mạch.

::: figure fig:trx-two-strands {fig=b3-06-two-strands-one-message width=1}
Mười hai chữ đầu tiên của gen insulin. Phía trên là hai mạch DNA. Phía dưới là mạch được đọc với lời nhắn nằm trên nó. Hãy so lời nhắn với mạch được in.
:::

Lời nhắn mọc từ đầu 5′ đến đầu 3′, như mọi mạch. Nó nằm trên mạch được đọc theo chiều ngược lại, vậy *mạch được đọc thì được đọc từ đầu 3′ đến đầu 5′ của nó*. Và hãy xem cái gì đi ra. Lời nhắn có cùng các chữ với mạch *kia*, mạch không được đọc. Chỉ có T đã thành U.

Có lạ không? Không. Hãy lấy một con dấu và ấn nó lên giấy. Vết in trông giống bức vẽ mà người ta theo đó để khắc con dấu, chứ không giống con dấu.

::: example ex:trx-from-either-strand (Một lời nhắn từ mạch nào cũng được)
Một cuốn sách giáo khoa cho bạn một mẩu của một gen. Nó có thể in mạch này hoặc mạch kia. Bạn tìm lời nhắn như thế nào?

*Bạn có mạch được in,* 5′-AGCCCTCCAGGA-3′. Viết U thay cho T là xong: 5′-AGCCCUCCAGGA-3′.

*Bạn có mạch được đọc,* và nó được viết từ đầu 5′ của chính nó: 5′-TCCTGGAGGGCT-3′. Bây giờ bạn phải làm hai việc. Quay nó lại để đọc từ 3′ đến 5′: 3′-TCGGGAGGTCCT-5′. Rồi viết bạn của từng chữ, với U đối diện A: 5′-AGCCCUCCAGGA-3′.

*Kiểm tra.* Cả hai cách cho cùng một lời nhắn, và phải như thế.

*Nhìn lại.* Một phép thử nhanh cho hình vẽ của chính bạn: lời nhắn phải trông giống một mạch và ghép đôi với mạch kia. Nếu nó làm cả hai điều với cùng một mạch thì có chỗ sai.
:::

Trong hai mạch, mạch nào là mạch được đọc? Điều đó tuỳ vào gen. Gen này nằm trên dòng theo chiều này, gen tiếp theo nằm theo chiều kia. Vậy "mạch được đọc" không phải là tên cho cả một mạch của nhiễm sắc thể. Nó được quyết định lại với từng gen, và được quyết định bởi chỗ mà cỗ máy ngồi xuống. Ta sẽ đến đó ở mục sau.

## Mười chữ sau đó {#sec:trx-walk}

Bây giờ hãy cho cỗ máy đi. Nó mở một cặp ở phía trước, gắn thêm một chữ, thả một chữ của lời nhắn ở phía sau, và khép một cặp ở sau lưng. Rồi nó lại làm đúng như vậy.

::: figure fig:trx-walk {fig=b3-06-walk-along-the-gene interactive=walk-along-the-gene width=1}
Cùng một mẩu của gen sau 12 chữ và sau 22 chữ. Bong bóng đã đi mười chữ và vẫn dài như trước. Phía sau nó, DNA đã khép lại.
:::

Hãy nhìn DNA ở bên trái trong bức hình dưới. Nó là một chuỗi xoắn bình thường, với mọi chữ theo thứ tự cũ. Nếu bạn đến muộn hơn, bạn sẽ không thấy rằng đã có ai ở đây. *Đó* là điều mà trang đầu muốn nói bằng câu "nó không bị dùng hết".

Và ai trả giá cho việc mở? Cứ một cặp mở ở phía trước thì một cặp khép ở phía sau. Một cặp DNA với RNA sinh ra ở phía trước, và một cặp mất đi ở phía sau. Vậy tính gộp lại, bong bóng đi mà không tốn gì. Chỉ có lần mở *đầu tiên* phải trả giá, và ở @sec:trx-open ta sẽ thấy ai trả. Sức đẩy để đi tiếp đến từ các chữ, với ba phosphate của chúng.

::: example ex:trx-time-for-insulin (Một gen mất bao lâu?)
Một cỗ máy của *E. coli* làm khoảng 50 chữ mỗi giây. Nó cần bao lâu cho một gen 1431 chữ?

$$ t = \frac{1431}{\qty{50}{s^{-1}}} = \qty{29}{s} . $$

*Kiểm tra.* Với 40 chữ mỗi giây thì là 36 s, và với 80 thì là 18 s. Nửa phút là một câu trả lời thoả đáng.

*Nhìn lại.* Gen insulin là một gen của người, và cỗ máy của người không chạy với tốc độ của vi khuẩn. Trong một dòng tế bào người thường dùng, người ta đo được từ 30 đến 100 chữ mỗi giây, và 60 nằm ở giữa. Nhưng một số cỗ máy dừng lại nghỉ dọc đường, và tính cả những lúc nghỉ thì trung bình có thể thấp hơn nhiều [@milo2015faster]. Vậy hãy nói "nửa phút nếu không nghỉ" và không nói hơn.
:::

Một gen không cần chờ một cỗ máy làm xong. Cỗ máy thứ nhất vừa rời chỗ bắt đầu thì cỗ máy tiếp theo có thể khởi đầu. Trên một gen bận rộn, nhiều cỗ máy đi nối đuôi nhau, mỗi cỗ máy có bong bóng riêng và lời nhắn riêng.

::: check chk:trx-write-the-message
::: figure fig:trx-check-write {fig=b3-06-check-write-the-message width=1}
Một cỗ máy đến từ bên trái. Mạch dưới được đọc.
:::

1. Viết năm chữ đầu tiên của lời nhắn, cùng với các đầu của nó.
2. Một cỗ máy thứ hai đến từ bên phải và đọc mạch *trên*. Năm chữ đầu tiên của nó là gì?
3. Cả hai cỗ máy chạy đến hết mười chữ. Hai lời nhắn đầy đủ có phải là bạn của nhau không?
:::
