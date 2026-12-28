---
title: Hỏi cỗ máy
source: content/B3-molecular-biology-for-chemists/08-the-genetic-code/03-asking-the-machine.md
source_hash: 74bb2a5e
translator: agent:vi-2026-12
reviewed_by: ""
---

Một đứa trẻ học nói chỉ vào một vật và chờ người ta nói từ. Năm 1961, người ta có thể làm như vậy với cỗ máy của tế bào. Người ta đưa cho nó một văn bản và chờ chuỗi đi ra. Phần khó là văn bản. Không ai viết được một lời nhắn 300 chữ theo một thứ tự đã chọn. Thứ người ta làm được là những lời nhắn chỉ có một loại chữ, và những lời nhắn có hai hoặc ba loại chữ theo một thứ tự ngẫu nhiên.

## Chỉ có U {#sec:cdn-only-u}

Marshall Nirenberg và Heinrich Matthaei làm việc với một dịch chiết vi khuẩn. Trong đó các tế bào đã vỡ, nhưng ribosome của chúng vẫn làm việc. Vì vậy nó dựng protein từ lời nhắn mà bạn cho vào. Tháng Năm năm 1961, họ cho vào một RNA chỉ có chữ U. Họ làm việc ấy hai mươi lần. Lần nào cũng có đủ hai mươi amino acid, nhưng chỉ một trong số đó mang nguyên tử carbon phóng xạ. Rồi họ đếm xem bao nhiêu chất đánh dấu nằm trong protein [@nirenberg1961; @wikipedianirenbergmatthaei2026].

::: figure fig:cdn-only-u {fig=b3-08-only-u width=1}
Thí nghiệm với một chữ. Khi phenylalanine mang chất đánh dấu, số đếm trong protein tăng từ 70 lên 38 000 cho mỗi miligam. Các cột là số đo, còn chuỗi là hình vẽ.
:::

Một trong hai mươi ống sáng lên, ống có phenylalanine. Vậy chuỗi là phenylalanine lặp đi lặp lại, và một từ chỉ gồm U có nghĩa là phenylalanine. Cùng mẹo ấy cho proline với C và lysine với A. Với chỉ G thì không được, và về sau người ta tìm ra rằng các lời nhắn giàu G tự gấp lên chính mình [@nirenberg1968].

Vì sao họ cần hai mươi ống mà không phải một? Máy đếm chỉ nghe thấy chất đánh dấu. Nó không nói nó đang nghe amino acid *nào*. Vì vậy mỗi ống hỏi một câu: có phải bạn không?

## Hỗn hợp ngẫu nhiên {#sec:cdn-mixtures}

Một chữ cho nhiều nhất bốn từ. Với 60 từ còn lại, bạn cần hai hoặc ba loại chữ trong cùng một lời nhắn. Thời ấy, một enzyme nối các chữ theo thứ tự chúng tình cờ đến, nên thứ tự là ngẫu nhiên. Nhưng *tỉ lệ* của các chữ thì đã biết. Và từ tỉ lệ thì người ta tính được.

::: example ex:cdn-a-mixture (Ba phần U, một phần G)
Một lời nhắn được làm từ ba phần U và một phần G. Mỗi từ xuất hiện thường xuyên đến đâu?

Xác suất của một chữ U là 3/4 và của một chữ G là 1/4. Một từ ba chữ có tích của ba xác suất.
$$ P(\text{UUU}) = \left(\tfrac{3}{4}\right)^{3} = \qty{0.422}{} , \qquad P(\text{UUG}) = \left(\tfrac{3}{4}\right)^{2} \cdot \tfrac{1}{4} = \qty{0.141}{} . $$
Mỗi từ có một chữ G chiếm 14,1 %, mỗi từ có hai chữ G chiếm 4,7 %, và GGG chiếm 1,6 %.

*Tính ngược lại.* Có một từ không có G, ba từ có một, ba từ có hai, và một từ có ba. Tổng là $42{,}2 + 3 \times 14{,}1 + 3 \times 4{,}7 + 1{,}6 = 100{,}2$. Phần 0,2 đến từ việc làm tròn.
:::

::: figure fig:cdn-mixture {fig=b3-08-mixture-and-shares width=1}
Điều bảng nói về một lời nhắn gồm ba phần U và một phần G. Bên trái là tỉ lệ của các từ, bên phải là tỉ lệ của các amino acid.
:::

Bây giờ hãy lật ngược lại, như những người của năm 1961 đã phải làm. Bạn không biết bảng. Bạn đo phía bên phải của @fig:cdn-mixture, và bạn thấy cysteine có lượng bằng một phần ba phenylalanine. Vậy từ của nó có hai U và một G. Nhưng chữ G ở chỗ *nào*? UUG, UGU và GUU đều có cùng tỉ lệ. Một hỗn hợp cho bạn biết các chữ của một từ và giấu đi thứ tự của chúng.

Và hãy nhìn valine: 19 % không khớp với một từ đơn lẻ nào. Nó có hai từ, một từ có một G và một từ có hai, và $14{,}1 + 4{,}7 = 18{,}8$. Vậy người ta cũng thấy rằng một amino acid có thể có hơn một tên.

Bằng cách này, người ta tìm ra các chữ của khoảng 50 từ, mỗi từ đều không có thứ tự [@nirenberg1968]. Việc ấy giống như một câu đố mà bạn có đủ các chữ của mỗi từ trong một cái túi nhỏ.

## Ba chữ trên một màng lọc {#sec:cdn-triplets}

Năm 1964, Marshall Nirenberg và Philip Leder tìm ra một câu hỏi cho thấy thứ tự. Bạn hoàn toàn không cần một chuỗi. Bạn chỉ cần bước đầu tiên của việc làm ra nó: ribosome giữ một lời nhắn, và lời nhắn giữ bạn của nó. Người bạn ấy là một RNA nhỏ mang amino acid đến. Mục tiếp theo của chương này nói về nó.

Một ribosome thì to, và nó bám vào một loại màng lọc nhất định. Các RNA nhỏ cùng amino acid của chúng thì đi qua. Bây giờ hãy đưa cho ribosome một lời nhắn ba chữ, một *bộ ba*. Nếu nó giữ được một người bạn, người bạn này cũng ở lại trên màng lọc, và cùng với nó là chất đánh dấu [@nirenbergleder1964; @wikipedianirenbergleder2026].

::: figure fig:cdn-filter {fig=b3-08-triplet-holds-its-partner width=1}
Câu hỏi của năm 1964. Thứ ở lại trên màng lọc là thứ được ba chữ giữ lại. RNA nhỏ đứng với ba chữ của nó quay xuống dưới, và hình vẽ làm ribosome nhỏ đi quá nhiều.
:::

Ba chữ là đủ. Bộ ba AAA giữ người bạn dành cho lysine tốt ngang với bốn hoặc năm chữ A. Cặp AA không giữ gì [@nirenberg1968]. Điều này giải quyết mối ngờ ở @sec:cdn-one-two-three: một từ có ba chữ, không phải sáu.

Một bộ ba có thứ tự đã biết. Vậy một màng lọc cho một từ, không cần phép tính nào. GUU giữ valine, UGU giữ cysteine và UUG giữ leucine. Hỗn hợp đã để ngỏ ba từ này, vì mỗi từ có hai U và một G. Với màng lọc, đó là ba câu hỏi khác nhau.

::: figure fig:cdn-years {fig=b3-08-words-found-by-year width=1}
Danh sách đã lớn lên như thế nào. Chúng tôi chỉ tìm được số cho ba mốc này, nên không có đường nào nối các điểm. Với năm 1966, nguồn nói rằng gần như cả danh sách đã được đọc [@wikipedianirenbergleder2026]. Nguồn không cho con số chính xác.
:::

## Những lời nhắn lặp lại {#sec:cdn-repeats}

Không phải bộ ba nào cũng giữ chắc bạn của nó. Khoảng 50 từ có thể đọc được trên màng lọc mà không còn nghi ngờ. Những từ khác được tìm ra theo cách thứ ba. Har Gobind Khorana là một nhà hoá học, và nhóm của ông nối được các chữ theo một thứ tự đã chọn. Nhóm đã làm ra cả 64 bộ ba [@nirenberg1968]. Nhóm cũng làm ra những lời nhắn dài trong đó một đoạn ngắn lặp đi lặp lại [@wikipediakhorana2026].

Hãy lấy UCUCUCUC. Đọc nó thành từ: UCU, CUC, UCU, CUC. Trong khung nào thì cũng hai từ ấy đến lần lượt. Và chuỗi có hai amino acid lần lượt, serine và leucine. Vậy một trong hai từ là serine và từ kia là leucine.

Bây giờ hãy lấy một đoạn ba chữ, UAC UAC UAC. Trong một phép thử ngắn như thế không có chỗ bắt đầu cố định, nên cỗ máy bắt đầu ở bất kì khung nào trong ba khung. Ở khung thứ nhất nó chỉ đọc UAC, ở khung thứ hai chỉ ACU, và ở khung thứ ba chỉ CUA. Đi ra là ba chuỗi khác nhau, và mỗi chuỗi chỉ có một amino acid.

Còn một đoạn bốn chữ? Hãy lấy GUAA, lặp đi lặp lại, và cắt nó thành từ: GUA, AGU, AAG, UAA, rồi lại GUA. Khung nào cũng chạy qua bốn từ ấy, nên không khung nào tránh được UAA. Những đoạn lặp bốn chữ có chứa UAG, UAA hoặc UGA chỉ cho những mẩu hai hoặc ba amino acid. Vậy ba từ này kết thúc chuỗi [@wikipediakhorana2026].

Năm 1968, Nirenberg và Khorana nhận giải Nobel, cùng với Robert Holley, người đã tìm ra cấu trúc của một RNA vận chuyển [@wikipediageneticcode2026]. Từ từ đầu tiên đến giải thưởng mất bảy năm.

::: check chk:cdn-solve-a-word
::: figure fig:cdn-check-solve {fig=b3-08-check-solve-a-word width=1}
Hai lời nhắn lặp lại, và thứ mà cỗ máy làm ra từ chúng.
:::

1. Hai từ nào có trong lời nhắn 1 của @fig:cdn-check-solve? Cỗ máy có thể đọc ba từ nào trong lời nhắn 2?
2. Cả hai lời nhắn đều có từ nào? Cả hai câu trả lời đều có amino acid nào?
3. Bây giờ bạn biết chắc điều gì, và điều gì còn để ngỏ?
:::
