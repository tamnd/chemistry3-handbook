---
title: Một cái chạc với hai làn
source: content/B3-molecular-biology-for-chemists/04-replication/03-a-fork-with-two-lanes.md
source_hash: 2a4e274f
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn có một enzyme gắn chữ ở đầu 3′. Bạn có một chuỗi xoắn dài với hai mạch chạy ngược chiều nhau. Đặt hai điều ấy cạnh nhau là bạn gặp rắc rối ngay. Đó là một loại rắc rối dễ thương, vì bạn tìm ra lời giải của nó được bằng một cây bút chì.

## Mở khoá kéo {#sec:rpl-open-the-zip}

Các chữ nằm bên trong chuỗi xoắn. Ở đó không ai đọc được chúng, vậy hai mạch phải rời nhau. Một enzyme tên là *helicase* ngồi trên một trong hai mạch và chạy dọc theo nó nhờ ATP. Nó là một cái nêm. Phía trước nó là một chuỗi xoắn, và phía sau nó là hai mạch đơn. Các protein nhỏ ngồi ngay lên những mạch trần để chúng không khép lại với nhau.

::: definition def:rpl-replication-fork (Chạc sao chép) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Chạc sao chép** là chỗ mà hai mạch của một chuỗi xoắn rời nhau và cả hai được chép. Nó đi dọc theo DNA.
:::

*E. coli* có DNA là một cái vòng. Việc chép bắt đầu ở một chỗ, và hai cái chạc chạy ra từ đó, một về bên trái và một về bên phải, cho đến khi chúng gặp nhau ở phía bên kia.

::: example ex:rpl-forty-minutes (Bốn mươi phút)
Cái vòng có 4,64 triệu cặp. Mỗi cái chạc chép $r = 1000$ cặp trong một giây. Việc này mất bao lâu?
$$ t = \frac{\qty{4.64}{} \times 10^6}{2 \times 1000\ \text{s}^{-1}} = \qty{2320}{s} = \qty{38.7}{min} . $$

*Còn bạn thì sao?* Một tế bào người có hai bộ, mỗi bộ 3,1 tỉ cặp. Với một chỗ bắt đầu và tốc độ này, một bộ sẽ mất $3{,}1 \times 10^9/2000 = 1{,}55$ triệu giây, tức là 18 ngày. Một tế bào phân chia mỗi ngày một lần không thể làm như vậy. Nó bắt đầu ở rất nhiều chỗ cùng một lúc.
:::

Có một tác dụng phụ. Một chuỗi xoắn bị kéo rời ra thì phải xoay. Cứ 10,5 cặp là một vòng xoắn, vậy phía trước cái chạc, DNA phải quay 95 vòng trong một giây, như một động cơ điện nhỏ. Điều này làm gì với sợi, và enzyme nào lấy các vòng xoắn ấy ra, là chuyện của Chương 3.

## Làn này thì dễ {#sec:rpl-one-lane}

Bây giờ hãy vẽ. Cho cái chạc đi về bên phải. Khi bạn nhìn vào hình, khuôn phía trên có đầu 3′ ở bên trái và đầu 5′ ở bên phải. Mạch mới trên nó chạy ngược lại, với đầu 3′ ở bên phải. Vậy nó mọc về bên phải. Cái chạc cũng đi về bên phải. Polymerase chạy theo sau helicase và không bao giờ phải dừng.

Còn làn kia? Khuôn của nó chạy theo chiều ngược lại. Mạch mới trên nó có đầu 3′ ở bên *trái*. Vậy nó chỉ mọc được về bên trái, ra xa cái chạc. Trong khi enzyme bước sang trái, cái chạc mở ra ngày càng nhiều khuôn sau lưng nó.

Bạn sẽ làm gì? Bạn không dựng theo chiều kia được. Bạn chỉ có thể quay lại, hết lần này đến lần khác. Đợi cho một đoạn khuôn mở ra. Bắt đầu ở gần cái chạc, dựng về bên trái cho đến khi gặp đoạn trước, buông ra, quay lại, rồi bắt đầu lại.

::: figure fig:rpl-fork {fig=b3-04-fork width=1}
Một cái chạc đi về bên phải. Trên làn phía trên, mạch mới mọc liền, không đứt quãng. Trên làn phía dưới, nó được làm thành từng đoạn, và mỗi đoạn bắt đầu bằng một đoạn mồi RNA. Hãy theo các dấu 5′ và 3′: mạch mới nào cũng mọc ở đầu 3′ của nó.
:::

Tế bào làm đúng như thế. Mạch thứ nhất gọi là *mạch dẫn đầu* (tiếng Anh: leading strand), còn mạch kia gọi là *mạch theo sau* (tiếng Anh: lagging strand). Các đoạn mang tên của Reiji và Tsuneko Okazaki, những người đã tìm ra chúng vào những năm 1960 [@wikipediaokazaki2026]. Ở *E. coli*, chúng dài 1000 đến 2000 chữ [@fijalkowska2012]. Ở các tế bào có nhân, chúng chỉ có 100 đến 200 chữ [@wikipediaokazaki2026].

Mạch theo sau có mất thời gian không? Không. Hai polymerase của một cái chạc buộc vào nhau và đi cùng nhau. Khuôn của mạch theo sau thòng ra thành một vòng lặp, và vòng lặp ấy lớn lên rồi được thả ra, mỗi đoạn một lần.

## Một cái vòng trên sợi {#sec:rpl-ring}

Một mình polymerase thì chạy kém. Nó giữ DNA được vài chữ, trượt ra, rồi phải tìm lại đầu mạch. Muốn giữ tốt, bạn sẽ muốn nắm thật chặt. Nhưng nắm chặt thì không trượt được! Làm sao vừa giữ chắc một sợi vừa chạy dọc theo nó?

Bạn đặt một cái vòng quanh nó. Vòng treo rèm không hề nắm lấy thanh treo, vậy mà nó không rơi ra được.

::: figure fig:rpl-ring {fig=b3-04-ring-on-a-thread width=1}
Cái vòng của *E. coli* trên một mẩu DNA, từ bản ghi 3BEP. Mỗi hạt là một amino acid. Bên trái nhìn từ phía trước, bên phải nhìn từ bên cạnh. Hai nửa của cái vòng có hai màu.
:::

Cái vòng trong @fig:rpl-ring có hai nửa, mỗi nửa 366 amino acid. Lỗ của nó rộng khoảng 3 nm, và chuỗi xoắn, rộng 2 nm, nằm trong đó khá thoải mái và nghiêng 22 độ [@georgescu2008]. Một cỗ máy thứ hai mở cái vòng, đặt nó quanh DNA rồi để nó sập lại, và trả tiền bằng ATP. Polymerase bám vào cái vòng. Nhờ vậy nó làm ra hơn 50 000 chữ mà không rơi ra [@fijalkowska2012]. Đó là một phần trăm của toàn bộ DNA trong một lần chạy.

## Khâu các mối nối {#sec:rpl-seams}

Các đoạn trên mạch theo sau vẫn còn cần thêm việc. Mỗi đoạn bắt đầu bằng RNA, và giữa đoạn này với đoạn kế tiếp, chuỗi bị đứt.

::: figure fig:rpl-pieces {fig=b3-04-pieces-and-seams width=1}
Từ các đoạn đến một mạch. RNA của đoạn cũ hơn đi ra trong khi DNA đi vào từ phía sau. Khi ấy chỉ còn thiếu một liên kết, và một DNA ligase tạo ra nó.
:::

Một polymerase thứ hai đến từ phía sau. Ở phía trước, nó cắt RNA ra từng chữ một, và ở phía lưng, nó điền DNA vào. Khi nó xong việc, còn thiếu đúng một liên kết. Ở bên này có một nhóm OH 3′, ở bên kia có một phosphate 5′, và chúng nằm cạnh nhau. Liên kết cuối cùng này do một enzyme tên là DNA ligase tạo ra. Nó là người thợ may của tế bào, và ở Chương 11 bạn sẽ gặp nó trong một ống nghiệm.

::: example ex:rpl-pieces (Bao nhiêu mối nối?)
Với các đoạn 2000 chữ, một bản chép có bao nhiêu mối nối? Chỉ các mạch theo sau mới có các đoạn. Ở mỗi nửa của cái vòng, một trong hai mạch mới là mạch theo sau, vậy cộng lại chúng dài bằng một lần cái vòng:
$$ \frac{\qty{4.64}{} \times 10^6}{2000} = 2320 . $$
Trong 2320 giây, đó là mỗi giây một mối nối, hay mỗi hai giây một mối nối ở mỗi cái chạc. Với các đoạn 1000 chữ thì số ấy gấp đôi. *Tất cả đều phải được khép.* Chỉ một mối nối để hở là một chỗ đứt trong văn bản của một tế bào con.
:::

## Ai làm việc gì {#sec:rpl-who-does-what}

Một danh sách tên gọi thì khó nhớ. Vậy hãy xếp các bộ phận theo *liên kết* mà chúng làm việc trên đó.

::: figure fig:rpl-who {fig=b3-04-who-does-what width=1}
Sáu bộ phận của cái chạc và liên kết mà mỗi bộ phận mở ra hay tạo thành. Cái vòng không tạo liên kết nào, nó giữ.
:::

Hãy nhìn bảng một lát. Trong đó chỉ có một loại liên kết mạnh, liên kết từ phosphorus đến oxygen. Nó được tạo ra ở các đầu 3′, bị cắt trong các đoạn mồi, và được khép ở các mối nối. Cả cái chạc là một phản ứng, dùng ở những chỗ khác nhau.

::: check chk:rpl-ends-of-a-fork
::: figure fig:rpl-check-ends {fig=b3-04-check-the-ends-of-a-fork width=1}
Một cái chạc với bốn đầu mạch đã mất dấu. Lần này cái chạc đi về bên trái.
:::

1. Hãy viết 5′ hoặc 3′ vào các đầu a, b, c và d trong @fig:rpl-check-ends.
2. Trong hai mạch mới, mạch phía trên hay mạch phía dưới là mạch theo sau?
3. Một đoạn vừa mới bắt đầu. Đoạn mồi của nó ở đâu: gần cái chạc hay xa nó?
:::
