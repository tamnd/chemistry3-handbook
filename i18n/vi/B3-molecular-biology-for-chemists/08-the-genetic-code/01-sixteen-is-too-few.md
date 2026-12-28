---
title: Mười sáu là quá ít
source: content/B3-molecular-biology-for-chemists/08-the-genetic-code/01-sixteen-is-too-few.md
source_hash: f5664352
translator: agent:vi-2026-12
reviewed_by: ""
---

Một lời nhắn có bốn chữ, còn một protein có hai mươi amino acid. Vậy một chữ không thể là tên của một amino acid. Bốn cái tên không đủ cho hai mươi thứ. Các tên phải dài hơn. Dài bao nhiêu?

## Đếm các từ {#sec:cdn-count-words}

Đây là một phép tính mà trẻ con cũng làm được, thế nhưng vào năm 1954 nó là một ý nghĩ mới. George Gamow, một nhà vật lí, đọc bài báo về chuỗi xoắn kép và nhìn thấy trong đó một bài toán đếm. Hai chữ cho $4 \times 4 = 16$ từ, và như thế là quá ít. Ba chữ cho 64, và như thế là quá đủ [@wikipediatieclub2026; @wikipediageneticcode2026].

Một từ $n$ chữ có $n$ chỗ, và mỗi chỗ có bốn cách chọn. Vậy số từ là

$$ N = 4^{n} . $$ {#eq:cdn-words}

::: figure fig:cdn-two-three-four {fig=b3-08-two-three-four-letters width=1}
Có bao nhiêu từ gồm một, hai, ba và bốn chữ. Vạch ngang đứng ở 21: hai mươi amino acid và một dấu cho chỗ kết thúc.
:::

::: example ex:cdn-count-words (Từ ngắn nhất)
Một bộ mã phải gọi tên 20 amino acid, và nó phải nói chuỗi kết thúc ở đâu. Như vậy là 21 nghĩa.
$$ 4^{1} = 4 , \qquad 4^{2} = 16 , \qquad 4^{3} = 64 . $$
Hai chữ thì thiếu năm từ. Ba chữ thì thừa $64 - 21 = 43$ từ.

*Tính ngược lại.* Hãy hỏi theo chiều kia. Với $n$ nào thì $4^{n} = 21$? Câu trả lời là $n = \log 21/\log 4 = 2{,}2$. Một từ không thể có 2,2 chữ, vậy số nguyên tiếp theo là 3.
:::

Hãy xem phép tính này chỉ ra điều gì, và không chỉ ra điều gì. Nó chỉ ra rằng *hai là quá ít*, nếu mọi từ dài bằng nhau. Nó không chỉ ra rằng tế bào dùng ba. Một bộ mã với các từ bốn chữ cũng chạy tốt như thế. Một bộ mã có từ ngắn cho vài amino acid và từ dài cho những amino acid khác cũng vậy, như các kí hiệu của máy điện báo ngày xưa. Một phép tính có thể loại bỏ một điều. Còn điều ấy có đúng như thế không thì bạn phải hỏi tự nhiên. Việc đó đến ở @sec:cdn-one-two-three.

Và 43 từ còn thừa ra. Tế bào làm gì với chúng? Có hai cách đoán đơn giản. Phần lớn trong 43 từ ấy có thể chẳng có nghĩa gì. Hoặc nhiều amino acid có thể có hơn một tên. Hãy giữ lời đoán của bạn trong đầu khi đọc hình tiếp theo.

## Cả danh sách {#sec:cdn-the-list}

::: definition def:cdn-codon (Codon) {lean="none: một định nghĩa, không có gì để chứng minh"}
Một **codon** là một nhóm ba chữ của lời nhắn được đọc như một từ. Chúng tôi thường nói gọn là "từ".
:::

::: definition def:cdn-genetic-code (Mã di truyền) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Mã di truyền** là danh sách cho mỗi codon trong 64 codon một nghĩa: một trong hai mươi amino acid, hoặc chỗ kết thúc của chuỗi.
:::

Danh sách ở đây. Nó được in hai lần, với cùng các mục và cùng các màu.

::: figure fig:cdn-two-forms {fig=b3-08-code-in-two-forms width=1}
Mã di truyền ở dạng hình vuông và ở dạng bánh xe. Màu cho biết loại của mạch bên, như trong tập về protein. Từ luôn được đọc từ 5′ đến 3′. Ở bánh xe, đó là từ giữa ra mép.
:::

Trước hết hãy lấy hình vuông. Mọi từ bắt đầu bằng cùng một chữ nằm trong một hàng khối. Mọi từ có cùng chữ ở giữa nằm trong một cột. Trong một khối chỉ có chữ thứ ba thay đổi. Bây giờ đến bánh xe: bắt đầu ở giữa với chữ thứ nhất, đi ra ngoài đến chữ thứ hai rồi chữ thứ ba, và đọc tên ở mép. Hãy thử cả hai cách với từ AUG. Bạn phải đi đến methionine, Met.

Bạn thấy gì? Không từ nào để trống. Sáu mươi mốt từ gọi tên một amino acid, và ba từ, UAA, UAG và UGA, có nghĩa là hết. Chúng là các *từ kết thúc*. Vậy lời đoán thứ hai đúng: phần lớn amino acid có nhiều tên. Leucine, serine và arginine mỗi chất có sáu. Chỉ methionine và tryptophan có một.

Và các tên của một amino acid không nằm rải rác đây đó trong bảng. Chúng là láng giềng. Ở tám trong 16 khối, chữ thứ ba muốn đổi thế nào thì đổi, nghĩa vẫn giữ nguyên. Chúng ta sẽ trở lại với trật tự này ở @sec:cdn-neighbours, vì nó làm được một việc có ích.

::: figure fig:cdn-wheel {fig=b3-08-wheel-with-side-chains interactive=wheel-with-side-chains width=1}
Bánh xe cùng với mạch bên của mỗi amino acid. Trên màn hình, bạn chọn lần lượt ba chữ, và sau mỗi chữ bạn thấy còn những khả năng nào.
:::

Hãy chọn từng chữ một trong @fig:cdn-wheel. Sau chữ thứ nhất vẫn còn nhiều amino acid, và sau chữ thứ hai còn một hoặc hai. Chữ thứ ba thường không thêm gì. Chữ nào cho bạn biết nhiều nhất về *loại* của mạch bên? Hãy đi một vòng quanh bánh xe và nhìn các màu. Mọi từ có U ở giữa đều như dầu.

## Một danh sách tên gọi, không hơn {#sec:cdn-names}

Người ta nói nhiều điều về từ "mã", vì vậy ở đây chúng tôi nói rõ mình hiểu nó thế nào. Một bộ mã thuộc loại này không phải là chữ viết bí mật. Không ai giấu giếm gì. Nó là một danh sách trong đó một kí hiệu đứng thay cho một thứ, như trong danh sách kí hiệu các nguyên tố. Nó cũng không giống với *văn bản*. Văn bản của bộ gen bạn là của riêng bạn, và nó khác một chút với văn bản của người hàng xóm. Danh sách 64 từ thì như nhau cho bạn, cho người hàng xóm, cho một cây sồi và cho một vi khuẩn, với vài ngoại lệ nhỏ (@sec:cdn-dialects). Bộ gen của bạn là một cuốn sách, còn mã di truyền là cuốn từ điển của mọi cuốn sách.

::: example ex:cdn-read-insulin (Những từ đầu tiên của insulin)
Văn bản của gen chúng ta bắt đầu ở ATG (@fig:tfp-gene-of-insulin). Lời nhắn của nó là AUG GCC CUG UGG AUG CGC và cứ thế. Nó nói gì?

Hãy đi từng từ một qua @fig:cdn-two-forms: AUG là Met, GCC là Ala, CUG là Leu, UGG là Trp, AUG lại là Met, và CGC là Arg. Với kí hiệu một chữ, đó là M A L W M R.

*Tính ngược lại.* Cơ sở dữ liệu protein liệt kê 110 amino acid của chuỗi này, và nó bắt đầu bằng MALWMR [@uniprotinsulinhuman2026]. Một chương trình đã đọc cả văn bản của chúng ta theo cùng cách ấy, và cả 110 đều khớp. Với sáu amino acid đầu, đây là một phép thử yếu, vì danh sách có chúng từ một gen, đọc bằng chính bảng này. Nhưng 82 trong số 110 còn được tìm ra bằng cách tháo rời chính protein ấy, không cần gen nào, và chúng cũng khớp. Từ đứng sau từ cuối cùng là UAG, một từ kết thúc.
:::

::: check chk:cdn-read-three-words
::: figure fig:cdn-check-read {fig=b3-08-check-read-three-words width=1}
Một lời nhắn ngắn gồm ba từ, tự đặt ra cho trang này, và một phần của hình vuông.
:::

1. Lời nhắn trong @fig:cdn-check-read cho chuỗi nào?
2. Có người đọc từ đầu tiên từ phải sang trái. Người ấy được amino acid nào?
3. Hãy đổi chữ cuối của từ thứ hai tuỳ ý bạn. Khi nào thì chuỗi thay đổi?
:::
