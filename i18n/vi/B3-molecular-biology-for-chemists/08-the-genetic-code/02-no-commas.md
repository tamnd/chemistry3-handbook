---
title: Không có dấu phẩy
source: content/B3-molecular-biology-for-chemists/08-the-genetic-code/02-no-commas.md
source_hash: 3532af9b
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy viết một câu không có khoảng trống: HAIANHBÁNCAMCHOBẠN. Bạn vẫn đọc được nó, vì bạn biết các từ và đi tìm chúng. Một cỗ máy mỗi lần lấy ba chữ thì không biết từ nào cả. Nó chỉ cần một điều: chỗ mà nó phải bắt đầu. Từ đó trở đi, văn bản tự rơi ra thành các từ. Nhưng điều gì xảy ra khi cỗ máy bắt đầu muộn một chữ?

## Ba cách đọc một văn bản {#sec:cdn-three-frames}

::: figure fig:cdn-frames {fig=b3-08-without-commas width=1}
Đoạn đầu của lời nhắn insulin, cắt thành từ theo ba cách. Chỉ cách thứ nhất cho insulin. Các chữ nhạt màu không thuộc từ trọn vẹn nào của đoạn này.
:::

::: definition def:cdn-reading-frame (Khung đọc) {lean="none: một định nghĩa, không có gì để chứng minh"}
Một **khung đọc** là một trong ba cách cắt lời nhắn thành những từ ba chữ nối tiếp nhau không có chỗ hở. Từ đầu tiên cố định nó.
:::

Vì sao có ba cách mà không phải bốn? Hãy bắt đầu ở chữ thứ nhất, thứ hai hoặc thứ ba. Nếu bạn bắt đầu ở chữ thứ tư, bạn bỏ qua một từ, và mọi từ khác vẫn như trước. Vậy đó lại là khung thứ nhất.

Các chữ trong @fig:cdn-frames giống nhau ở mọi hàng, thế mà các chuỗi chẳng liên quan gì với nhau. Một câu văn cũng cho thấy như vậy: AIA NHB ÁNC AMC HOB ẠN. Không có gì trong văn bản báo cho cỗ máy biết rằng có gì đó sai. Từ khung nào nó cũng xâu ra một chuỗi.

::: example ex:cdn-other-frames (Insulin, muộn một chữ)
Hãy đọc văn bản của gen chúng ta từ ATG đến chỗ kết thúc. Khung thứ nhất cho 110 amino acid. Hai khung kia cho gì?

Một chương trình đã đọc chúng giúp chúng tôi. Muộn một chữ thì chuỗi có 25 amino acid, rồi một từ kết thúc đến. Muộn hai chữ thì có 18, rồi cũng đến chỗ kết thúc. Không chuỗi nào có một phần chung với insulin mà đáng để nhắc tới.

*Tính ngược lại.* Hãy đếm từ kết thúc đầu tiên của khung thứ hai. Đó là từ số 26 của khung này. Vậy nó bắt đầu ở chữ $1 + 3 \times 25 + 1 = 77$. Hãy nhìn các chữ từ 77 đến 79 của văn bản trong @lab:cdn-read-insulin: chúng là TGA.
:::

## Chèn vào một, hai, ba chữ {#sec:cdn-one-two-three}

Phép tính ở @sec:cdn-count-words còn để ngỏ độ dài của một từ. Năm 1961, bốn người trả lời câu hỏi ấy mà không đọc một từ nào: Francis Crick, Leslie Barnett, Sydney Brenner và Richard Watts-Tobin. Họ làm việc với một gen của một virus sống trên vi khuẩn, phage T4. Trong gen này, một chữ có thể mất đi, hoặc một chữ có thể được chèn vào giữa. Họ không nhìn thấy các chữ. Họ chỉ nhìn thấy một điều: gen ấy còn làm được việc của nó hay không [@crick1961; @wikipediacrickbrenner2026].

Đây là điều họ tìm ra.

- Thêm hoặc bớt *một* chữ thì gen không chạy.
- Thêm *hai* chữ thì nó cũng không chạy.
- Thêm *ba* chữ, không cách xa nhau, thì nó lại chạy.
- Thêm một chữ ở một chỗ và bớt một chữ ở một chỗ gần đó: gen lại chạy.

::: figure fig:cdn-letters-in {fig=b3-08-one-two-three-in interactive=one-two-three-in width=1}
Các chữ được chèn vào lời nhắn insulin. Một vạch màu xanh lục đánh dấu những từ nói đúng điều chúng đã nói trước đó. Sau ba chữ, các từ cũ trở lại. Văn bản là của insulin, còn ba chữ mới thì tự đặt ra cho trang này.
:::

Hãy đi theo @fig:cdn-letters-in từ trên xuống dưới. Một chữ đẩy mọi thứ phía sau nó ra khỏi khung. Chữ thứ hai đẩy chúng đi xa hơn. Chữ thứ ba làm một từ trở nên đủ, và từ đó trở đi mỗi từ cũ lại nguyên vẹn. Giữa chữ mới thứ nhất và chữ mới thứ ba, chuỗi bị sai, và nó có thêm một hạt. Nếu protein không cần đoạn này nhiều lắm, protein vẫn làm việc của nó.

::: law law:cdn-three-letters (Ba chữ, không dấu phẩy) {lean="none: một quy tắc từ thí nghiệm, với vài ngoại lệ trong thế giới sống"}
Một lời nhắn được đọc từ một chỗ bắt đầu cố định, theo từng từ ba chữ. Các từ nối tiếp nhau không có chỗ hở, và chúng không chồng lên nhau.
:::

*Điều này đến từ đâu?* Hãy đi qua từng phần của định luật. Nếu các từ có bốn chữ, thì ba chữ mới sẽ không chữa lành được văn bản, còn bốn chữ thì được. Nếu giữa các từ có một dấu như dấu phẩy, thì một chữ mới chỉ làm hỏng một từ, và văn bản phía sau dấu phẩy tiếp theo sẽ đúng. Vậy là không có dấu ấy.

Còn các từ có thể chồng lên nhau, sao cho mỗi chữ thuộc về ba từ không? Khi ấy, một chữ thay đổi sẽ làm thay đổi ba amino acid cạnh nhau. Trong những protein đã được xem xét, một chữ thay đổi thường chỉ làm thay đổi một amino acid [@nirenberg1968].

::: figure fig:cdn-open {fig=b3-08-long-open-frames width=1}
Xác suất để một văn bản ngẫu nhiên không có từ kết thúc nào trong những từ đầu tiên của một khung.
:::

Còn lại một mối ngờ. Không ai nhìn thấy mỗi lần có bao nhiêu chữ đi vào hoặc đi ra. Nếu mỗi thay đổi là *hai* chữ, thì ba thay đổi sẽ là sáu chữ, và các từ sáu chữ cũng sẽ khớp. Thí nghiệm cho thấy "ba, hoặc một bội số của ba". Câu trả lời đến sau, khi người ta có thể đưa cho cỗ máy những từ có độ dài đã biết (@sec:cdn-triplets).

## Khung của một văn bản lạ nằm ở đâu? {#sec:cdn-find-the-frame}

Giả sử bạn nhận được một văn bản và không ai nói cho bạn nó bắt đầu ở đâu. Khung nào là khung đúng? Có một dấu hiệu, và nó đến từ ba từ kết thúc. Trong một văn bản ngẫu nhiên, 3 trong 64 từ là từ kết thúc. Một gen thì không thể có từ nào như thế trước chỗ hết của nó.

::: example ex:cdn-open-by-chance (Một quãng dài không có từ kết thúc)
Các chữ đến ngẫu nhiên, và cả bốn chữ đều phổ biến như nhau. Một từ không phải là từ kết thúc với xác suất 61/64. Ta đi được bao xa?
$$ P_{n} = \left(\frac{61}{64}\right)^{n} , \qquad P_{20} = \qty{0.38}{} , \qquad P_{100} = \qty{0.0082}{} . $$
Vậy 100 từ không có từ kết thúc chỉ gặp trong 0,8 % số lần thử. Tính trung bình, từ kết thúc đầu tiên là từ thứ $64/3 = 21$. Với 110 từ của insulin, xác suất là 0,5 %.

*Tính ngược lại.* Hai khung kia của insulin dừng sau 25 và 18 từ. Đó là việc mà một văn bản ngẫu nhiên làm. Khung thứ nhất đi tiếp đến 110.
:::

Một đoạn từ chỗ bắt đầu đến chỗ kết thúc trong cùng một khung gọi là một *khung đọc mở*. Khi một chương trình đi tìm gen trong một bộ gen mới, các khung mở dài là một trong những thứ đầu tiên nó tìm. Nhưng 0,8 % không phải là không có gì. Một bộ gen có hàng triệu chỗ mà một khung có thể bắt đầu, vì vậy nhiều khung dài đến do ngẫu nhiên. Và trong tế bào chúng ta, các intron cắt khung ra từng mảnh (@sec:rnp-first-step). Một khung mở dài là một gợi ý. Bằng chứng là protein.

::: check chk:cdn-shift-and-repair
::: figure fig:cdn-check-shift {fig=b3-08-check-shift-and-repair width=1}
Một lời nhắn cũ và một lời nhắn mới, cả hai đều tự đặt ra cho trang này. Một chữ đã đi vào, và một chữ khác đã đi ra.
:::

1. Lời nhắn mới trong @fig:cdn-check-shift cho chuỗi nào?
2. Những hạt nào giống như trong chuỗi cũ, và vì sao lại là những hạt ấy?
3. Chữ C không bị lấy ra. Bây giờ điều gì xảy ra?
:::
