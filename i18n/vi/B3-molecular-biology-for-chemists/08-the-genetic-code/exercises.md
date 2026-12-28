---
title: Bài tập
source: content/B3-molecular-biology-for-chemists/08-the-genetic-code/exercises.md
source_hash: dfcaa1dc
translator: agent:vi-2026-12
reviewed_by: ""
---

Mọi lời nhắn không có nguồn đều được đặt ra cho trang này. Văn bản của insulin nằm trong @lab:cdn-read-insulin. Ở bài nào bạn cũng được dùng hình vuông và bánh xe của @fig:cdn-two-forms.

## Những bước đầu tiên

::: exercise exr:cdn-four-letter-words {level=1 kind=computation}
Hãy nghĩ đến một sinh vật có các từ gồm bốn chữ. Nó dùng cùng bốn chữ, cùng hai mươi amino acid và một loại từ kết thúc.

1. Có bao nhiêu từ, và bao nhiêu từ còn thừa để làm tên thứ hai?
2. Một văn bản 330 chữ gọi tên được nhiều nhất bao nhiêu amino acid?
3. Bạn phải chèn vào bao nhiêu chữ, không cách xa nhau, thì các từ cũ trở lại?
4. Một tế bào có các từ ba chữ làm ra cùng protein ấy. Gen của ai dài hơn, và gấp bao nhiêu lần?
:::

::: exercise exr:cdn-twelve-letters {level=1 kind=context views=true}
Một lời nhắn ngắn là 5′-AUGAAACUGUGA-3′.

1. Hãy đọc nó từ chữ đầu tiên. Chuỗi nào đi ra?
2. Hãy vẽ lời nhắn thành các ô với một vạch dưới mỗi từ, và vẽ chuỗi thành các hạt ở bên dưới.
3. Cỗ máy bắt đầu muộn một chữ. Bây giờ cái gì đi ra?
4. Hãy viết hai mạch của DNA mà từ đó lời nhắn này được chép ra. Đánh dấu cả hai đầu của mỗi mạch.
:::

::: exercise exr:cdn-one-to-one {level=1 kind=computation}
Một lời nhắn được làm ngẫu nhiên từ U và G, mỗi loại một phần.

1. Mỗi từ trong tám từ chiếm tỉ lệ bao nhiêu?
2. Tỉ lệ của các amino acid là bao nhiêu?
3. Ở @ex:cdn-a-mixture có ba phần U và một phần G. Bạn đã kết luận được điều gì từ câu trả lời ấy mà không kết luận được từ câu trả lời này?
4. Tiếp theo bạn sẽ lấy hỗn hợp U và G nào?
:::

::: exercise exr:cdn-which-end {level=1 kind=context views=true}
Một codon là 5′-CAG-3′.

1. Hãy viết anticodon bên dưới nó, với cả hai đầu. Rồi viết nó một lần nữa từ 5′ đến 3′.
2. Amino acid nào treo trên RNA vận chuyển này?
3. Một sinh viên chỉ viết "GUC" và đưa mẩu giấy cho một người bạn. Người bạn đọc nó từ 5′ đến 3′. Người bạn tìm ra codon nào, và amino acid nào?
4. Hãy vẽ RNA vận chuyển thành chữ L với anticodon nằm trên codon. Đánh dấu đầu 3′ mang amino acid.
:::

## Hai ý cùng một lúc

::: exercise exr:cdn-find-the-frame {level=2 kind=context views=true}
Đây là một đoạn từ giữa một lời nhắn. Bạn không biết các từ bắt đầu ở đâu.

5′-GCUCGUAGUAUGCUUCAACGUUAGAAACA-3′

1. Hãy cắt nó thành từ theo cả ba cách và tìm các từ kết thúc. Vẽ ba hàng, hàng này dưới hàng kia.
2. Đoạn này nằm ở giữa một gen. Khung nào là khung đúng?
3. Khả năng một khung chín từ không có từ kết thúc nào do ngẫu nhiên là bao nhiêu? Bạn chắc chắn về câu trả lời của mình đến đâu?
4. Trong một khung khác có một AUG và sau đó một từ kết thúc. Chúng sẽ cho chuỗi ngắn nào? Vì sao bạn không nhận ngay chuỗi ấy?
:::

::: exercise exr:cdn-two-letters-a-c {level=2 kind=data}
::: figure fig:cdn-problem-two-letters {fig=b3-08-problem-two-letters width=1}
Điều bảng cho với một hỗn hợp gồm ba phần A và một phần C.
:::

1. Hãy tính tỉ lệ của một từ có ba A, có hai A, có một A và không có A nào.
2. Từ @fig:cdn-problem-two-letters, bạn gọi tên được ngay từ nào?
3. Với mỗi amino acid trong năm amino acid còn lại, hãy nói từ hoặc các từ của nó có bao nhiêu A và bao nhiêu C.
4. Một lời nhắn gồm A và C lần lượt cho threonine và histidine lần lượt. Bây giờ bạn biết hai từ nào?
5. Những từ nào với A và C vẫn còn để ngỏ?
:::

::: exercise exr:cdn-thousand-words {level=2 kind=computation}
Một chương trình làm ra 1000 từ ngẫu nhiên, với bốn chữ phổ biến như nhau.

1. Bạn chờ đợi bao nhiêu từ kết thúc?
2. Một số đếm $N$ loại này phân tán khoảng $\sqrt{N}$. Phần lớn các lần thử nằm giữa những con số nào?
3. Một văn bản thật dài 1000 từ, đọc trong một khung, có 12 từ kết thúc. Bạn nghĩ gì về nó?
4. Trong một bộ gen có nhiều G và C, các từ kết thúc hiếm hơn. Hãy nói vì sao, và điều này có nghĩa gì với một chương trình đi tìm những khung mở dài.
:::

::: exercise exr:cdn-price-of-loading {level=2 kind=computation}
Cứ một RNA vận chuyển được nạp thì một ATP thành AMP.

1. Bao nhiêu liên kết giữa các phosphate bị cắt để nạp RNA vận chuyển cho 110 amino acid của chuỗi insulin?
2. Tế bào làm ra ADP từ AMP bằng một ATP thứ hai: AMP + ATP → 2 ADP. Tổng cộng bao nhiêu ATP thành ADP?
3. Enzyme dành cho isoleucine dùng 1,5 ATP cho mỗi món hàng đúng rời khỏi nó [@hopfield1976]. Phần nào của ATP đã mất cho lần nhìn thứ hai?
4. Với mỗi món hàng valine, nó dùng 270 ATP. Trong 270 lần thử, bao nhiêu lần valine bị chặn lại?
5. Cái túi thứ nhất phải làm được gì thì không cần đến cái túi thứ hai?
:::

::: exercise exr:cdn-two-changes-heal {level=2 kind=context views=true}
Một lời nhắn là 5′-AUGGCUGAACUUGGCAAAUAA-3′.

1. Nó cho chuỗi nào?
2. Chữ số 5 bị mất. Hãy viết lời nhắn mới và chuỗi của nó. Điều gì xảy ra ở cuối?
3. Trong lời nhắn của phần 2, một chữ C chen vào giữa chữ 11 và chữ 12. Hãy viết lời nhắn và chuỗi.
4. Vẽ ba hàng, hàng này dưới hàng kia, và đánh dấu những từ của hàng thứ ba là từ cũ.
5. Gen của phần 3 chạy được. Điều này nói gì về amino acid thứ hai, thứ ba và thứ tư?
:::

::: exercise exr:cdn-size-of-the-third {level=2 kind=context}
C và U có một vòng, còn A và G có hai.

1. Hãy viết ra mọi từ của hình vuông có C hoặc U ở chỗ thứ ba. Trong bao nhiêu cặp trong số 16 cặp thì việc đổi từ C sang U làm đổi nghĩa?
2. Hãy làm như thế cho A và G. Những cặp nào là ngoại lệ?
3. Hãy giải thích kết quả thứ nhất bằng các cặp trong @fig:cdn-wobble.
4. Giả sử một cỗ máy chép nhận nhầm U thay cho C thường xuyên hơn A thay cho C. Vì sao đó là một sự may mắn cho tế bào?
:::

::: exercise exr:cdn-six-words-and-one {level=2 kind=data}
Chúng tôi đã đếm các từ trong văn bản của insulin bằng một chương trình. Leucine xuất hiện 20 lần và tryptophan hai lần.

| Từ | CTG | CTC | CTA | CTT | TTG | TTA | TGG |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Số lần | 14 | 4 | 1 | 0 | 1 | 0 | 2 |

1. Giả sử cả 61 từ đều phổ biến như nhau. Bạn chờ đợi leucine và tryptophan xuất hiện bao nhiêu lần trong 110 amino acid?
2. Số tên có giải thích được vì sao có nhiều leucine đến thế không?
3. CTG chiếm tỉ lệ nào trong các từ của leucine? Trong mọi gen của người gộp lại, CTG chiếm 40 phần trăm, CTC chiếm 20, CTT và TTG mỗi từ chiếm 13, TTA chiếm 8 và CTA chiếm 7 [@wikipediageneticcode2026]. Hãy so sánh.
4. Cả sáu từ cho cùng một protein. Hãy nêu một điều trong tế bào vẫn có thể làm cho chúng khác nhau.
5. Vì sao bạn không nên kết luận nhiều từ 20 từ?
:::

## Cho một buổi tối dài

::: exercise exr:cdn-mean-to-the-stop {level=3 kind=derivation}
Các từ đến ngẫu nhiên, và mỗi từ là từ kết thúc với xác suất $p$. Gọi $L$ là số thứ tự của từ mà ở đó từ kết thúc đầu tiên đứng.

1. Hãy chỉ ra rằng $L = n$ có xác suất $(1-p)^{n-1}p$.
2. Hãy chỉ ra rằng trung bình của $L$ là $1/p$. (Có một cách không cần một tổng dài.)
3. Hãy đặt $p = 3/64$ vào. Trong chương này bạn đã gặp kết quả ấy ở đâu?
4. Sau bao nhiêu từ thì xác suất không có từ kết thúc nào là một nửa? Vì sao con số này nhỏ hơn trung bình?
5. Một tế bào đọc UGA như một amino acid, như ti thể làm, nhưng chỉ có hai từ kết thúc còn lại. Trung bình thành bao nhiêu?
:::

::: exercise exr:cdn-two-letters-only {level=3 kind=derivation}
Một bộ mã chỉ có hai chữ, ghép đôi với nhau, và các từ có cùng một độ dài cố định $n$.

1. $n$ phải lớn bao nhiêu cho 21 nghĩa? Hãy nêu công thức cho $a$ chữ và $M$ nghĩa.
2. Một từ có bao nhiêu thay đổi một chữ? Hãy so sánh với mã của chúng ta.
3. Một gen cho 110 amino acid và một chỗ dừng dài bao nhiêu? Hãy so sánh với 333 chữ của chúng ta.
4. Cỗ máy phải tiến lên đúng một từ. Bao nhiêu chữ phải chen vào thì các từ cũ trở lại?
5. Hai chữ tạo thành một cặp, vậy trong mạch kép chỉ có một loại bậc thang. Hãy nêu một lí do ủng hộ và một lí do chống lại một gen như thế trong một sinh vật. Phần nào trong câu trả lời của bạn là chứng minh, và phần nào là lời đoán?
:::

::: exercise exr:cdn-alien-code {level=3 kind=computation}
Trên một hành tinh khác, các protein có 30 amino acid, và các lời nhắn có 6 chữ. Mọi từ dài bằng nhau, và có một nghĩa "hết".

1. Một từ phải dài bao nhiêu?
2. Bao nhiêu từ còn thừa?
3. Giả sử mọi từ còn thừa là tên thứ hai của các amino acid. Tính trung bình, sau bao nhiêu từ thì một văn bản ngẫu nhiên dừng lại?
4. Có thể có bao nhiêu thay đổi một chữ trong một từ, và bao nhiêu trong cả bảng không kể từ kết thúc?
5. Một thay đổi chỉ câm khi hai từ có một chữ chung mang cùng một nghĩa. Nhiều nhất bao nhiêu trong số các thay đổi ở phần 4 có thể là câm? Hãy so sánh tỉ lệ ấy với 24 phần trăm của chúng ta.
:::

::: exercise exr:cdn-better-than-most {level=3 kind=context}
Có người nói với bạn: "Tôi đã làm ra một triệu bảng ngẫu nhiên, và chỉ 3011 bảng tốt bằng bảng của chúng ta. Vậy mã di truyền là do chọn lọc mà có."

1. Chính xác thì người ấy đã tính cái gì? Hãy nêu ba lựa chọn mà người ấy phải đưa ra.
2. Con số 3011 phân tán khoảng căn bậc hai của nó. Đó có phải là mối ngờ lớn nhất không?
3. Khi dùng bình phương của thay đổi thay cho chính thay đổi, con số là 7739. Điều này cho bạn biết gì?
4. Hãy nêu một cách khác mà qua đó các láng giềng trong bảng có thể đã trở nên giống nhau.
5. Hãy nghĩ ra một quan sát sẽ ủng hộ một trong hai câu chuyện và chống lại câu chuyện kia. Bạn không cần biết liệu quan sát ấy đã được làm hay chưa.
:::
