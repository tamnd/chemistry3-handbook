---
title: Đó có phải là một bảng tốt không?
source: content/B3-molecular-biology-for-chemists/08-the-genetic-code/05-is-it-a-good-table.md
source_hash: 79daee82
translator: agent:vi-2026-12
reviewed_by: ""
---

Một danh sách tên có thể được lập theo thứ tự bất kì. Hãy lấy 20 amino acid, viết chúng lên các lá bài, rồi chia chúng cho các từ. Cỗ máy cũng sẽ chạy với danh sách này, nếu mọi enzyme nạp cũng được đổi theo. Vậy bảng có thể là một bảng khác, thế mà nó lại là bảng này. Nó có gì tốt không? Để trả lời, chúng ta hãy làm điều mà tự nhiên làm suốt: đổi ngẫu nhiên một chữ.

## Đổi một chữ {#sec:cdn-change-one-letter}

Một từ có ba chữ, và mỗi chữ có thể thành một trong ba chữ khác. Như vậy là chín thay đổi cho một từ. Có ba điều có thể xảy ra: nghĩa giữ nguyên, nó thành một amino acid khác, hoặc nó thành "hết".

::: example ex:cdn-one-letter (Chín thay đổi, rồi tất cả)
Hãy lấy từ CUG, leucine. Chín thay đổi của nó cho gì?

- Chữ thứ nhất: AUG là Met, GUG là Val, UUG là Leu.
- Chữ thứ hai: CAG là Gln, CCG là Pro, CGG là Arg.
- Chữ thứ ba: CUA, CUC và CUU là Leu.

Vậy bốn trong chín thay đổi không làm gì, và năm thay đổi cho một amino acid khác. Bây giờ hãy làm như thế cho cả 61 từ gọi tên một amino acid. Có $61 \times 9 = 549$ thay đổi. Chúng tôi đã đếm chúng bằng một chương trình: 134 không làm gì, 392 cho một amino acid khác, và 23 cho một từ kết thúc.
$$ \frac{134}{549} = \qty{0.24}{} , \qquad \frac{392}{549} = \qty{0.71}{} , \qquad \frac{23}{549} = \qty{0.04}{} . $$

*Tính ngược lại.* Con số 134 phải là số chẵn. Nếu một thay đổi từ một từ sang một từ thứ hai không làm gì, thì đường về cũng không làm gì, và chúng ta đếm cả hai. Còn một văn bản riêng lẻ thì không nhất thiết giống bảng, vì nó dùng vài từ nhiều hơn những từ khác. Trong văn bản của insulin, 254 trong 990 thay đổi không làm gì. Đó là 26 %, gần như bằng nhau.
:::

Đây là câu trả lời cho câu hỏi ở đầu chương. *Khoảng một phần tư số thay đổi để protein y hệt như cũ.* Chúng ta nói rằng một thay đổi như thế là *câm*. Bạn đã viết "không bao giờ" chăng? Vậy là bạn quên rằng phần lớn amino acid có nhiều tên.

::: figure fig:cdn-changes {fig=b3-08-549-changes width=1}
Cả 549 thay đổi, xếp theo chữ bị thay đổi. Mỗi thanh có 183 thay đổi.
:::

Bây giờ hãy xếp các thay đổi theo chỗ của chúng, như trong @fig:cdn-changes. Khác biệt thật lớn. Ở chữ thứ ba, hai phần ba số thay đổi là câm. Ở chữ thứ nhất chỉ có tám, và tất cả đều thuộc về leucine và arginine. Ở chữ thứ hai thì không có thay đổi câm nào.

Một thay đổi thành từ kết thúc là hiếm, và nó là loại tệ nhất. Chuỗi kết thúc ở đó, và mọi thứ đáng lẽ đi tiếp thì thiếu. Cứ 25 thay đổi thì có một thay đổi làm điều này.

## Láng giềng trong bảng {#sec:cdn-neighbours}

Các thay đổi câm chỉ là một nửa câu chuyện. Còn 392 thay đổi cho một amino acid khác thì sao? Một valine ở chỗ của một isoleucine có thể không gây hại gì, vì cả hai đều như dầu. Một lysine ở cùng chỗ ấy thì mang một điện tích vào phần giữa khô ráo của protein. Vậy chúng ta cần một thước đo cho "khác nhau đến đâu".

Có một thước đo mà bạn đã biết từ tấm bản đồ của hai mươi amino acid (@sec:ami-map). *Chỉ số kị nước* là một con số cho mỗi amino acid. Nó cao khi mạch bên tránh nước, và thấp khi mạch bên ưa nước. Isoleucine có 4,5, valine 4,2 và lysine $-3{,}9$ [@wikipediaaminoacid2026]. Từ isoleucine sang valine, chỉ số dịch đi 0,3, và từ isoleucine sang lysine thì dịch đi 8,4.

Chúng tôi đã tính bước này cho mọi thay đổi không dẫn đến một từ kết thúc. Một thay đổi câm được tính là không. Phần bên trái của @fig:cdn-neighbours cho thấy trung bình cho mỗi chữ.

::: figure fig:cdn-neighbours {fig=b3-08-neighbours-in-the-table width=1}
Bên trái: chỉ số kị nước dịch đi bao xa khi một chữ thay đổi. Bên phải: cũng trung bình ấy cho một triệu bảng ngẫu nhiên. Cả hai phần được tính cho cuốn sách này.
:::

Chữ thứ ba làm chỉ số dịch đi 0,4, chữ thứ nhất 1,7 và chữ thứ hai 4,0. Đó không phải là chuyện tình cờ của riêng một khối. Trong cột có U ở giữa, mọi mạch bên đều như dầu. Trong cột có A ở giữa, tất cả đều ưa nước. Chừng nào chữ giữa còn nguyên, bạn còn ở giữa những mạch bên giống nhau.

Bây giờ hãy nhớ đến chữ thứ ba và chỗ xê dịch của nó ở @sec:cdn-wobble. Chỗ mà ribosome đọc kém cẩn thận nhất chính là chỗ mà một lỗi tốn ít nhất. Marshall Nirenberg đã nói cả hai điều trong bài giảng năm 1968 của ông. Khi một từ bị đọc sai, thường thì hai trong ba chữ của nó vẫn được đọc đúng. Và bảng được sắp xếp sao cho tác hại của một lỗi như thế thường nhỏ [@nirenberg1968].

Trật tự này có tốt hơn ngẫu nhiên không? Hãy chia lại 20 cái tên, như chia bài, và giữ nguyên các nhóm từ. Hãy tính lại bước trung bình. Hãy làm một triệu lần. Chúng tôi đã làm, và phần bên phải của @fig:cdn-neighbours là kết quả. Bảng của chúng ta có 2,03, còn trung bình của các bảng ngẫu nhiên là 2,58. Chỉ 3011 trong một triệu bảng tốt bằng bảng của chúng ta hoặc tốt hơn, tức là 3 trong 1000 ($3 \times 10^{-3}$).

Những người khác đã hỏi cùng câu hỏi trước chúng tôi, với những thước đo khác. Năm 1991, David Haig và Laurence Hurst dùng một con số cho biết một amino acid ưa một chất lỏng phân cực đến đâu. Chỉ 2 bảng trong 10 000 là tốt hơn ($2 \times 10^{-4}$) [@haighurst1991]. Năm 1998, Stephen Freeland và Laurence Hurst còn tính đến việc một số lỗi phổ biến hơn những lỗi khác. Khi ấy chỉ còn một bảng trong một triệu ($10^{-6}$) [@freeland1998].

Vì sao ba con số khác nhau nhiều đến thế? Vì "tốt" là một sự lựa chọn. Bạn phải nói lỗi nào được tính, mỗi lỗi được tính bao nhiêu, và tính chất nào của mạch bên là đáng kể. Cả ba câu trả lời đều chỉ về một hướng: *bảng này tốt hơn hẳn phần lớn các bảng khác.* Không câu nào nói rằng nó là bảng tốt nhất. Trong một triệu bảng của chính chúng tôi có một bảng với 1,69.

Và không câu nào nói vì sao. Có thể ngày xưa có nhiều bảng được dùng, và những bảng chịu ít tác hại từ lỗi đã ở lại. Có thể bộ mã đầu tiên có ít amino acid hơn, và những amino acid mới đến sau [@wikipediageneticcode2026]. Nếu một amino acid mới nhận lại vài từ của một amino acid cũ giống nó, thì các láng giềng là một gia đình. Khi ấy tác hại nhỏ là món quà thêm vào. Bản thân bảng không thể phân biệt hai câu chuyện, và ngày nay không ai nói được câu chuyện nào là thật.

## Những phương ngữ khác {#sec:cdn-dialects}

Một khi tế bào đã dùng một bảng cho hàng nghìn protein, thì khó mà đổi nó. Một nghĩa mới cho một từ làm thay đổi cùng lúc mọi protein có từ ấy. Vì vậy gần như mọi sinh vật có cùng một danh sách.

Nhưng chỉ là gần như. Ngoại lệ đầu tiên được tìm thấy năm 1979, trong các gen của ti thể người [@wikipediageneticcode2026]. Ti thể là những thể nhỏ trong tế bào của bạn, chúng làm ra phần lớn ATP. Chúng có một DNA ngắn của riêng mình, và chúng đọc bốn từ theo cách khác [@wikipediamitocode2026].

::: figure fig:cdn-dialects {fig=b3-08-other-dialects width=1}
Ba khối của hình vuông, trong mã thông thường và trong ti thể của những động vật có xương sống. Những từ có khung bao quanh có nghĩa khác ở đó.
:::

Hãy nhìn xem điều gì đã thay đổi trong @fig:cdn-dialects. Không từ nào có một nghĩa mới xa lạ. AUA đi sang láng giềng của nó trong khối, và UGA cũng vậy. Bây giờ cả hai khối bị cắt thành hai nửa đều nhau. Một ti thể có một DNA nhỏ với ít protein, vì vậy một thay đổi ở đó có thể gây ít hại hơn ở nơi khác.

Còn có những ngoại lệ khác, và mọi bộ mã tự nhiên đã biết đều rất giống nhau [@wikipediageneticcode2026]. Trong vài protein, UGA không có nghĩa là "hết" mà là một amino acid thứ 21, selenocysteine, nếu một dấu hiệu trong lời nhắn nói thế [@wikipediageneticcode2026]. Và trong phòng thí nghiệm, người ta đã cố ý đổi danh sách, bằng một enzyme nạp mới. Đó là chuyện của tập *Synthetic Biology and Engineered Metabolism* (B21).

Vậy mã di truyền không phải là một định luật của tự nhiên. Nó là một thoả thuận cũ. Nếu các từ phải vừa khít với amino acid của chúng, thì đã không có phương ngữ nào.

::: check chk:cdn-harmless-or-not
::: figure fig:cdn-check-harmless {fig=b3-08-check-harmless-or-not width=1}
Một lời nhắn ngắn, tự đặt ra cho trang này, với bốn thay đổi. Mỗi thay đổi xảy ra trong một bản chép riêng.
:::

1. Mỗi thay đổi trong bốn thay đổi ở @fig:cdn-check-harmless làm gì với chuỗi?
2. Hãy xếp chúng theo thứ tự, từ thay đổi mà bạn cho là gây ra ít nhất đến thay đổi mà bạn cho là gây ra nhiều nhất.
3. Thứ tự của bạn là một lời đoán từ bảng. Hãy nêu một điều mà bạn cần biết về protein để chắc chắn về thay đổi B.
:::

Bây giờ bạn đọc được mọi lời nhắn, và bạn biết những phân tử nào làm việc đọc ấy. Nhưng chúng ta đã bỏ ra ngoài phân tử to nhất. Phải có thứ gì đó giữ lời nhắn, đưa RNA vận chuyển đã nạp đến đúng từ, nối các amino acid và tiến lên đúng ba chữ. Đó là ribosome, và nó là chuyện của chương sau.
