---
title: Những công tắc nói chuyện với nhau
source: content/B3-molecular-biology-for-chemists/10-switches/05-switches-that-talk.md
source_hash: 3df3f500
translator: agent:vi-2026-12
reviewed_by: ""
---

Một câu đố từ trang đầu vẫn còn để ngỏ. Các tế bào của Monod có đường sữa ngay từ phút đầu, vậy mà chúng bỏ mặc nó cho đến khi đường nho hết. Nếu chỉ có protein ức chế của chúng ta thì gen đã mở ngay. *Hẳn phải có một thứ gì đó cũng nghe được tin về đường nho.*

## Một trợ thủ bên cạnh cái phanh {#sec:swi-helper}

Vùng khởi động của ba gen này là một vùng kém. Polymerase bám ở đó rất hờ, nên $w_\mathrm{P}$ nhỏ ngay cả khi chỗ ấy trống. Bên cạnh vùng khởi động có một chỗ cho một protein thứ hai. Khi protein này ở đó, polymerase gặp một láng giềng để bám vào, và nó ở lại thường xuyên hơn. Một protein làm tăng $w_\mathrm{P}$ theo cách này là một *trợ thủ*. (Sách gọi nó là *activator*.)

Trợ thủ cũng có một cái túi. Nó chỉ giữ DNA khi trong túi có một phân tử tín hiệu nhỏ, và tế bào làm ra nhiều tín hiệu này khi nó đói. Vậy ta có hai protein, hai phân tử nhỏ và bốn trường hợp [@wikipedialacoperon2026].

::: figure fig:swi-helper-and-brake {fig=b3-10-helper-and-brake width=1}
Bốn trường hợp của operon. Protein ức chế là cái phanh, polymerase làm việc, và trợ thủ giữ cho nó ở lại. Chỉ một trường hợp cho ra nhiều sản phẩm.
:::

Hãy đọc @fig:swi-helper-and-brake từng dòng một. Không có đường sữa thì phanh đang bóp, và trợ thủ làm gì cũng không quan trọng. Có cả hai loại đường thì phanh đã nhả, nhưng không có trợ thủ nào ở đó, nên chỉ có một ít. *Chỉ khi có đường sữa và không có đường nho thì cả hai điều kiện mới thoả mãn.* Hai protein không biết gì cả đã tính ra được "cái này mà không phải cái kia". Các trọng số làm được cả logic.

Bây giờ là một lời thành thật. Câu chuyện này có trong phần lớn các cuốn sách, và nó giải thích tốt bốn trường hợp. Nó có giải thích được khoảng nghỉ của Monod không? Người ta vẫn còn tranh luận về điều đó. Trong một loạt phép đo, mức tín hiệu ở các tế bào lớn nhờ loại đường này và ở các tế bào lớn nhờ loại đường kia là như nhau. Lời giải thích kia nhìn vào cánh cửa: khi đường nho đang vào, cửa cho đường sữa bị giữ đóng. Vậy hầu như không có đường sữa nào vào được, không có allolactose, và phanh vẫn bóp [@wikipediadiauxie2026]. *Các bộ phận thì chắc chắn. Mỗi bộ phận góp gì vào khoảng nghỉ thì chưa.*

## Hai chỗ và một vòng lặp {#sec:swi-loop}

Protein ức chế trong tinh thể có hai bàn tay. Phân tử nguyên vẹn có bốn, vậy nó là hai đôi tay như thế quay lưng vào nhau. Nó làm gì với đôi tay kia?

Nó giữ một chỗ thứ hai. Bên cạnh chỗ chính, DNA còn hai chỗ nữa trông giống nó, mỗi bên một chỗ. Khi protein ức chế ở trên chỗ chính và trên một trong hai chỗ kia, đoạn DNA giữa hai chỗ phình ra thành một vòng lặp.

::: figure fig:swi-loop-of-dna {fig=b3-10-loop-of-dna width=1}
Một protein ức chế trên hai chỗ, với một vòng lặp DNA ở giữa. Nếu một đôi tay buông ra, đôi kia vẫn giữ, và đôi tay tự do ở lại gần chỗ của nó.
:::

Nó giúp được bao nhiêu? Người ta đã bỏ từng chỗ một [@oehler1990].

- Chỉ có chỗ chính và không gì khác thì gen giảm khoảng 20 lần.
- Mất một chỗ phụ: protein ức chế làm việc kém đi hai đến ba lần.
- Mất cả hai chỗ phụ: nó làm việc kém đi hơn 50 lần.

Vậy với cả ba chỗ thì đó là $20 \times 50 = 1000$ lần hoặc hơn. Đó là thừa số ở đầu chương này. *Hai chỗ kia không phải đồ dự phòng. Chúng làm nên phần lớn của công tắc.*

::: example ex:swi-loop (Một láng giềng đáng giá bao nhiêu?)
Giảm hai mươi lần nghĩa là $1 + w_\mathrm{R} = 20$, vậy $w_\mathrm{R} = 19$. Một nghìn lần nghĩa là $w_\mathrm{R} = 999$. Chỗ thứ hai làm trọng số lớn gấp $999/19 = 53$ lần.

Nếu chỉ có một chỗ thì tế bào cần nhiều protein ức chế gấp 53 lần để có cùng hiệu quả. Thay cho 10 phân tử thì đó là khoảng 530. *Một vòng lặp đỡ cho tế bào 500 protein.*

*Tính ngược lại.* Bạn biết lí do từ các phối tử nhiều răng (@sec:che-tied-arm). Khi một bàn tay đang được giữ, bàn tay kia không bơi đi mất. Nó ở lại gần chỗ của mình và sớm quay về.
:::

## Hai gen kìm giữ lẫn nhau {#sec:swi-memory}

Điều gì xảy ra khi một protein ức chế làm giảm gen của một protein ức chế khác, và protein này lại làm giảm gen thứ nhất? Gọi $a$ và $b$ là lượng của hai protein, tính theo đơn vị là lượng làm gen kia giảm một nửa. Chúng ta chọn các phương trình đơn giản hết mức, với hai phân tử protein cần cho một lần nắm:

$$ a = \frac{4}{1 + b^2} , \qquad b = \frac{4}{1 + a^2} . $$ {#eq:swi-two-genes}

Số 4 là lượng mỗi gen làm ra khi không ai kìm nó. Những lượng nào khớp với cả hai phương trình?

::: example ex:swi-memory (Hai câu trả lời cho một câu hỏi)
Hãy thử $a = 3{,}73$. Khi đó $b = 4/(1 + 13{,}9) = 0{,}27$, và trở lại $a = 4/(1 + 0{,}072) = 3{,}73$. Khớp. Nhưng các phương trình trông như nhau đối với $a$ và $b$, vậy $a = 0{,}27$ với $b = 3{,}73$ cũng khớp.

Còn một cặp thứ ba, $a = b = 1{,}38$. Cặp này không bền. Hãy bắt đầu hơi lệch khỏi nó, ở $a = 2$, tính $b$, rồi tính $a$ từ $b$ này, và cứ thế tiếp tục:

$$ a:\quad 2 \to \qty{2.44}{} \to \qty{3.00}{} \to \qty{3.45}{} \to \dots \to \qty{3.73}{} . $$

*Một chút dẫn trước cứ lớn dần cho đến khi một gen thắng.*

*Tính ngược lại.* Hai giá trị bền là $2 + \sqrt{3}$ và $2 - \sqrt{3}$. Tổng của chúng là 4 và tích của chúng là 1.
:::

::: figure fig:swi-two-that-hold {fig=b3-10-two-that-hold-each-other width=1}
Hai gen, và mỗi gen làm ra cái phanh của gen kia. Có hai trạng thái bền. Trạng thái nào xuất hiện là tuỳ ở những gì đã có trước đó.
:::

Đây là một trí nhớ. Hai tế bào trong @fig:swi-two-that-hold có cùng DNA và cùng nước nuôi, vậy mà chúng khác nhau, vì quá khứ của chúng khác nhau. Năm 2000, một cặp như thế đã được dựng nên và cho thấy là hoạt động được [@gardner2000]. Chúng ta dừng lại ở các phương trình.

*Một phân tử cho một lần nắm thì có đủ không?* Hãy viết $b$ thay cho $b^2$. Khi đó chỉ một cặp khớp với cả hai phương trình, cặp có $a = b$. Vậy độ dốc ở mục trước không phải để trang trí. Trí nhớ cần đến nó.

Các tế bào ăn đường sữa của chúng ta có một trí nhớ thuộc loại này. Cánh cửa cho vào thứ đường mở gen của chính cánh cửa ấy. Trong nước nuôi có một lượng vừa phải của một loại đường tương tự, các tế bào có cùng gen chia thành hai loại: có tế bào đầy protein cửa, có tế bào hầu như không có. Và điều gì biến một tế bào loại này thành loại kia? Một sự kiện hiếm hoi với *một* phân tử. Protein ức chế rời khỏi mọi chỗ của nó cùng một lúc, một loạt lời nhắn được làm ra, và những cánh cửa mới giữ cho tế bào mở [@choi2008]. Bạn đã gặp sự kiện hiếm hoi ấy rồi, đó là một quãng trống trong @fig:swi-share-of-the-time.

## Bốn con số và điều chúng bỏ lại {#sec:swi-what-is-left}

Mô hình của chúng ta có bốn con số: số phân tử $n$, số chỗ sai $N$, năng lượng $\Delta\varepsilon$ và trọng số $w_\mathrm{P}$ của polymerase. Với chúng, nó nói được một gen giảm bao nhiêu, thêm phân tử thì sao, và một chỗ tốt hơn hay kém hơn thì sao. Trong @lab:swi-model-and-cells, bạn kiểm tra nó bằng các tế bào đã được đo.

Nó bỏ ra ngoài điều gì?

- *Nó không có đồng hồ.* Các tỉ lệ là cho trạng thái cân bằng. Tế bào cần bao lâu để đến đó thì không trọng số nào nói.
- *Nó không có ngẫu nhiên.* Tỉ lệ là trung bình trên nhiều tế bào hoặc trên một thời gian dài. Một tế bào có mười protein ức chế có thể khác xa trung bình ấy.
- *Nó coi là đương nhiên rằng chỗ bị chiếm thì không có bản chép nào, còn chỗ trống thì có cơ hội như thường.* Người ta đã đo một protein ức chế ở lại chỗ của nó bao lâu, một lần trên chỗ thông thường và một lần trên một chỗ mạnh hơn. Các thời gian và các tỉ lệ không khớp với nhau như hình dung đơn giản của chúng ta nói. Có lẽ mỗi lần bắt đầu một bản chép lại làm xáo trộn cân bằng [@hammar2014].

Điểm cuối rất đáng nhớ. Một mô hình với bốn con số mà khớp với nhiều tế bào là một thành công. Nơi nó sai là nơi câu hỏi tiếp theo bắt đầu.

Cả những mạng lưới gồm các công tắc như thế là chủ đề của tập P17, và tập B13 kể các hormone tác động ra sao lên những protein loại này trong tế bào của chính chúng ta.

::: check chk:swi-four-cases
::: figure fig:swi-check-cases {fig=b3-10-check-four-cases width=1}
Hai gen X và Y, và hai phân tử nhỏ S và T. Các cột cho thấy mỗi gen làm ra bao nhiêu sản phẩm trong bốn trường hợp. Các con số được tự đặt ra cho trang này.
:::

1. Gen nào trong hai gen hoạt động giống operon của đường sữa? Phân tử nào đóng vai của đường sữa?
2. Gen Y cũng có một protein ức chế. Khi nào nó giữ?
3. Gen Y thuộc về một enzyme mà tế bào dùng để làm ra đơn vị xây dựng S. Vì sao công tắc của nó là hợp lí?
:::
