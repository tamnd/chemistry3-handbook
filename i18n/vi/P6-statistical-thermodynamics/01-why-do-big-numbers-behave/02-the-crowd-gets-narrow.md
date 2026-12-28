---
title: Đám đông hẹp lại
source: content/P6-statistical-thermodynamics/01-why-do-big-numbers-behave/02-the-crowd-gets-narrow.md
source_hash: c8756b94
translator: agent:vi-2026-12
reviewed_by: ""
---

Trở lại hai cuộc đánh cuộc. Cả hai đều nói về "gần một nửa", và một cuộc có lợi hơn hẳn cuộc kia. Bạn tính được chúng mà chỉ cần các số trong tam giác Pascal.

::: example ex:thr-two-bets (Mười đồng xu hay một nghìn)
Mười đồng xu có $2^{10} = 1024$ cách, và 252 cách trong đó có năm mặt ngửa. Vậy xác suất thắng cuộc thứ nhất là
$$ \frac{252}{1024} = \qty{0.246}{}. $$
Với một nghìn đồng xu thì phải cộng số cách từ 450 đến 550 mặt ngửa. Một chương trình làm việc này chưa đến một giây, và câu trả lời là 0,9986. Cứ khoảng 720 lần đánh cuộc thì bạn thua một lần.

*Nhìn lại.* Hai cuộc không cùng một loại. "Đúng một nửa" là một con số trong 11 con số, còn "từ 450 đến 550" là cả một khoảng. So sánh như thế có công bằng không? Hãy hỏi cùng một khoảng của tỉ lệ, từ 45 % đến 55 %. Khi ấy mười đồng xu vẫn chỉ thắng khi có năm mặt ngửa, 0,246. Hai mươi đồng xu thắng với xác suất 0,497, một trăm đồng 0,729, một nghìn đồng 0,9986.
:::

::: figure fig:thr-two-bets {fig=p6-01-two-bets width=1}
Xác suất của mỗi số mặt ngửa, với 10 đồng xu và với 1000 đồng. Phần thắng cuộc có màu sẫm và gạch chéo. Với 1000 đồng xu, gần như cả cây kim đều thắng. Trục dưới của cả hai hình là tỉ lệ mặt ngửa.
:::

Trong @fig:thr-two-bets, cả hai trục dưới đều ghi *tỉ lệ* mặt ngửa. Vẽ như vậy thì một nghìn đồng xu là một cây kim. Xe đạp của bạn chưa an toàn, dù xác suất thắng là 0,9986. Với mười nghìn đồng xu, cũng cuộc ấy chỉ thua chưa đến một lần trong $10^{20}$ lần, và bạn đặt thêm cả ngôi nhà cũng được.

## Rộng bao nhiêu {#sec:thr-how-wide}

Có một con số cho bạn biết độ rộng trước khi tung. Bạn đã biết nó từ tập F1, ở đó nó chiếm nửa trang (@der:cha-spread).

::: law law:thr-width (Độ rộng của một lần tung cân đối) {lean="none: phát biểu chính xác là suy dẫn về độ phân tán ở F1, ở đây chỉ đọc lại nó cho một tỉ lệ"}
Tung $N$ vật cân đối, mỗi vật có hai mặt. Số chấm có độ lệch chuẩn $\sigma$, còn *tỉ lệ* chấm có độ lệch chuẩn $\sigma/N$:
$$ \sigma = \tfrac12\sqrt N, \qquad \frac{\sigma}{N} = \frac{1}{2\sqrt N}. $$ {#eq:thr-width}
:::

Vì sao lại là căn? Mỗi mảnh giấy góp độ phân tán nhỏ của mình, ½. Các mảnh không biết gì về nhau, nên các độ phân tán không cộng với nhau. *Bình phương* của chúng thì cộng, như hai cạnh góc vuông của một tam giác vuông (@der:sca-sum). Vậy $\sigma^2 = N\times\tfrac14$.

Hai nửa của @eq:thr-width đi về hai phía ngược nhau. Nhiều vật hơn thì *số* chấm kém chắc chắn *hơn*: lên xuống 5 chấm với một trăm mảnh giấy, 16 chấm với một nghìn. Còn *tỉ lệ* thì chắc chắn *hơn*: 5 % với một trăm mảnh, 1,6 % với một nghìn. Lẫn hai điều này là một lỗi có từ lâu, nên hãy nói to lên bạn đang nói về cái nào.

::: figure fig:thr-throw-more-squares {fig=p6-01-throw-more-squares width=1 interactive=throw-more-squares}
Xác suất của mỗi tỉ lệ chấm với 10, 40, 200 và 1000 mảnh giấy. Trong mỗi hình, các cột cộng lại bằng 1. Ở hình động, bạn chọn số mảnh giấy.
:::

Hãy chơi với @fig:thr-throw-more-squares đến khi các cột nằm gọn giữa 45 % và 55 %. Cần bao nhiêu mảnh giấy thì hai lần độ rộng về mỗi phía nằm vừa trong đó? Quy tắc cho bạn biết: $2/(2\sqrt N) = 0{,}05$, nên $N = 400$. Khi ấy khoảng 95 trong 100 lần tung rơi vào trong.

## Không phải chuyện một nửa {#sec:thr-not-about-halves}

Xúc xắc thì không có nửa nọ nửa kia. Với chúng, đám đông có hẹp lại không? Một con xúc xắc có trung bình 3,5 và độ phân tán 1,71. Đó là 49 % của trung bình, nên một con xúc xắc gần như chẳng cho bạn biết gì. Hãy lấy trung bình của nhiều con, và độ phân tán của trung bình ấy giảm theo căn của số con xúc xắc (@law:sca-mean-of-many).

::: figure fig:thr-mean-of-many-dice {fig=p6-01-mean-of-many-dice width=1}
Xác suất của mỗi giá trị trung bình với 1, 2, 10 và 100 con xúc xắc, đếm đầy đủ. Độ phân tán là 49 %, 35 %, 15 % và 4,9 % của trung bình.
:::

@fig:thr-mean-of-many-dice bắt đầu bằng một hàng phẳng và kết thúc bằng một ngọn đồi hẹp. Trên các mặt xúc xắc có thể ghi số gì cũng được. Ngọn đồi sẽ đứng ở chỗ khác, nhưng nó vẫn hẹp lại y như thế. Với $N$ phần không biết gì về nhau, độ phân tán tương đối là một hằng số chia cho $\sqrt N$. Hãy nhớ điều này. Phân tử là một con xúc xắc có hàng nghìn mặt, và năng lượng của nó là con số ở mặt trên.

Bây giờ đặt $N$ của hoá học vào. Một xentimét khối khí ở 25 °C và 1 bar có $2{,}4\times10^{19}$ phân tử, và một chia cho căn của số ấy là $2\times10^{-10}$. Không áp kế nào đọc được mười chữ số. Kim đứng yên vì đám đông lớn, chứ không phải vì các phân tử nằm im.

::: figure fig:thr-needle-stands-still {fig=p6-01-needle-that-stands-still width=1}
Số phân tử trong một hình lập phương nhỏ, để hở, của một chất khí lên xuống bao nhiêu, ở 25 °C và 1 bar. Tính bằng một chia cho căn của số phân tử trung bình.
:::

@fig:thr-needle-stands-still đi theo chiều ngược lại, về phía các mẫu nhỏ. Một hình lập phương cạnh 0,1 µm chứa khoảng 24 000 phân tử, và mỗi lần nhìn lại, số ấy khác đi 0,6 %. Hình lập phương cạnh 10 nm chỉ có 24 phân tử, và ở đó "khối lượng riêng của chất khí" là một cụm từ không có giá trị cố định. Các định luật của P3 là định luật cho đám đông. Chúng không nói đám đông bắt đầu từ đâu, nhưng hình này thì nói.

## Cái giá của một độ lệch {#sec:thr-price}

Một kết quả lệch đi chừng ấy thì khó gặp đến đâu? Gọi tỉ lệ chấm là $\tfrac12 + \delta$. F1 đã thấy rằng logarit của xác suất là một parabol (@der:cha-gauss). Đọc cho số cách thay vì cho xác suất, kết quả ấy nói lên một điều mới.

::: law law:thr-price (Cái giá của một độ lệch) {lean="none: một phép gần đúng cho độ lệch nhỏ, đã đối chiếu với phép đếm"}
Gọi $W(\delta)$ là số cách có tỉ lệ chấm $\tfrac12 + \delta$. Khi độ lệch $\delta$ nhỏ so với ½ và $N$ lớn,
$$ \frac{W(\delta)}{W(0)} \approx \mathrm{e}^{-2N\delta^2}. $$ {#eq:thr-price}
:::

::: example ex:thr-sixty (Sáu mươi chấm trong một trăm)
Độ lệch là $\delta = \qty{0.10}{}$ và có $N = \qty{100}{}$ mảnh giấy. Quy tắc cho
$$ \mathrm{e}^{-2N\delta^2} = \qty{0.135}{}. $$
Đếm đầy đủ thì $W(60)/W(50) = 0{,}136$. Vậy lần tung có đúng 60 chấm hiếm gấp khoảng bảy lần so với lần tung có đúng 50 chấm.

Hãy làm lại với một nghìn mảnh giấy và cùng tỉ lệ ấy, 60 %. Bây giờ số mũ là $-20$, và thừa số là $2\times10^{-9}$.
:::

Hãy xem $N$ đứng ở đâu trong @eq:thr-price. Nó nằm trên số mũ. Độ lệch vẫn thế, 10 %, vậy mà cứ thêm một mảnh giấy là cái giá lại bị nhân lên một lần nữa. "Hiếm" khác "không bao giờ" là ở chỗ đó, và giữa hai bên không có ranh giới rõ. Chỉ có một con số $N$.

::: check chk:thr-how-wide
Một trong ba đường cong ở @fig:thr-check-how-wide là của 400 mảnh giấy. Hai đường kia là của 100 mảnh và 1600 mảnh. Đường nào của số nào? Hãy dùng quy tắc trước khi quyết định bằng cảm giác.
:::

::: figure fig:thr-check-how-wide {fig=p6-01-check-how-wide width=1}
Ba đường cong cho tỉ lệ chấm. Cả ba được vẽ cao bằng nhau, nên chỉ có độ rộng là đáng xem.
:::
