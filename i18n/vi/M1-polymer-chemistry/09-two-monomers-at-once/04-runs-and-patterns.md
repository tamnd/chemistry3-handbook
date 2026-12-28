---
title: Các đoạn và các kiểu xếp
source: content/M1-polymer-chemistry/09-two-monomers-at-once/04-runs-and-patterns.md
source_hash: 98f910ee
translator: agent:vi-2026-12
reviewed_by: ""
---

Bây giờ bạn đã biết trong một mạch có *bao nhiêu* A. Nhưng nói số viên gạch đỏ thì chưa tả được một bức tường gạch đỏ và trắng. ABABABAB và AAAABBBB có cùng các lượng, và chúng là hai vật liệu khác nhau. Cái gì quyết định thứ tự?

## Một khúc dài bao nhiêu? {#sec:cop-how-long}

Một khúc mạch chỉ gồm các đơn vị cùng một loại gọi là một **đoạn.** Trong AABAAAB có hai đoạn A, dài hai và ba đơn vị.

Một đoạn A dài bao nhiêu? Một đoạn bắt đầu khi một A đến với một đầu B. Bây giờ đầu là A, và ta quay vòng quay của đầu A. Nếu A đến, đoạn ấy đi tiếp. Nếu B đến, nó hết. Vậy đây là trò tung đồng xu ở phần "Bạn đã sẵn sàng chưa?", với một đồng xu không cân. Số lần tung trung bình cho đến khi một việc xảy ra là *một chia cho khả năng của việc ấy*.

::: law law:cop-mean-run (Đoạn trung bình) {lean="none: trung bình của một khả năng giữ nguyên ở mỗi bước"}
Trong một hỗn hợp có $f_1$ và $f_2$, đoạn trung bình của monomer 1 có
$$ 1 + r_1 \frac{f_1}{f_2} $$ {#eq:cop-mean-run}
đơn vị, và đoạn trung bình của monomer 2 có $1 + r_2 f_2 / f_1$ đơn vị.
:::

Nó đến từ @eq:cop-chance-a. Khả năng để đoạn kết thúc là $f_2 / (r_1 f_1 + f_2)$. Hãy lật ngược nó lại rồi chia cho $f_2$. Số 1 là cái A đã mở ra đoạn, phần còn lại là những A theo sau. Đó là hai tổng trong @eq:cop-quotient. Phương trình của Mayo và Lewis không nói gì hơn thế: *mạch gồm các đoạn luân phiên, nên thành phần của nó là độ dài của đoạn này chia cho độ dài của đoạn kia.*

::: figure fig:cop-runs {fig=m1-09-runs-of-one-kind width=1}
Cặp mô hình với lượng bằng nhau: bao nhiêu đoạn A có một đơn vị, hai đơn vị, v.v. Trung bình là 5, nhưng đoạn một đơn vị lại hay gặp nhất.
:::

Với cặp mô hình và lượng bằng nhau, các đoạn trung bình là 5 đơn vị A và 1,25 đơn vị B. Trung bình không phải là cái điển hình (@fig:cop-runs). Cứ năm đoạn thì một đoạn chỉ có một đơn vị. Cứ mười đoạn thì một đoạn có hơn mười đơn vị. Ngẫu nhiên hay làm ra những cụm, xưa nay vẫn thế.

Với methyl methacrylate và itaconate, các đoạn là 4,5 và 1,4; với styrene và methyl methacrylate là 1,4 và 1,4.

## Ba mạch có cùng thành phần {#sec:cop-three-orders}

Hãy trở lại với dự đoán của bạn. Hai loại đầu, và cả hai phần lớn nhận loại *kia*. Hoặc cả hai phần lớn nhận loại *của mình*. Hoặc không đầu nào để ý. Trong cả ba trường hợp, nếu hai tỉ số bằng nhau và các lượng bằng nhau thì mạch có A nhiều bằng B. Các lượng không phân biệt được ba trường hợp. Thứ tự thì được.

::: figure fig:cop-three-orders {fig=m1-09-three-chains-by-chance width=1}
Ba mạch, mỗi mạch 60 đơn vị, bốc thăm từ lượng bằng nhau. Các đoạn trung bình là 1,02, 2 và 11 đơn vị.
:::

- **Cả hai thấp hơn 1 rất nhiều.** Sau A là B, và sau B là A. Đó là một copolymer *luân phiên*. Maleic anhydride với styrene gần như thế.
- **Cả hai gần 1.** Không có thứ tự. Đơn vị tiếp theo không tuỳ vào đơn vị trước. Hãy nhìn mạch ở giữa của @fig:cop-three-orders, nó vẫn có một khúc sáu đơn vị giống nhau liền nhau. Đó là ngẫu nhiên chứ không phải ý định.
- **Cả hai cao hơn 1 rất nhiều.** Những khúc dài cùng một loại. Bạn có thể gọi chúng là các khối.

Câu trả lời của bạn cho câu hỏi thứ nhất có phải là "A và B luân phiên" không? Nếu thế thì bạn đúng. Nếu bạn nói "không có thứ tự" thì bạn có nhiều bạn đồng hành: người ta nghe chữ "hỗn hợp" và nghĩ đến mạch ở giữa.

Trường hợp thứ ba là để trên bảng vẽ. Với gốc tự do, những cặp như thế ít gặp. Nếu cả hai loại đầu chỉ nhận loại của mình, ta được hai chất dẻo cạnh nhau trong cùng một bình và hầu như không có copolymer. Ai muốn có các khối thật sự thì viết khối này rồi mới đến khối kia. Đó là nghệ thuật của Chương 10.

## Một tích nói lên thứ tự {#sec:cop-product}

::: figure fig:cop-product {fig=m1-09-product-of-the-ratios width=1}
Tích của hai tỉ số như một thang đo thứ tự.
:::

Còn cặp mô hình của chúng ta? Một tỉ số ở trên 1 và một tỉ số ở dưới. Với những cặp như thế, hãy nhìn tích $r_1 r_2$ (@fig:cop-product).

Nếu tích là 1 thì $r_2 = 1/r_1$. Đặt vào @eq:cop-chance-b, bạn được @eq:cop-chance-a. Hai vòng quay giống nhau. Loại đầu nào cũng thế, và mỗi đơn vị được bốc như từ cùng một chiếc túi. Mạch không có trí nhớ. Vì vậy mà 4 và 1/4 tính dễ đến thế, và vì vậy mà hơi ở trên một chất lỏng lí tưởng có cùng đường cong: một phân tử bay hơi không hỏi ai đã bay hơi trước nó.

Nếu tích dưới 1, A và B đổi chỗ cho nhau thường xuyên hơn ngẫu nhiên. Nếu nó bằng 0, chúng đổi ở mỗi bước. Nếu nó trên 1, các loại tụ lại thành cụm.

| cặp | $r_1$ | $r_2$ | tích | thứ tự |
| --- | ---: | ---: | ---: | --- |
| maleic anhydride, styrene | 0,01 | 0,02 | 0,0002 | luân phiên |
| styrene, methyl methacrylate, 80 °C | 0,44 | 0,44 | 0,19 | luân phiên thường xuyên hơn ngẫu nhiên |
| cặp mô hình của chúng ta | 4 | 0,25 | 1 | không có trí nhớ |
| methyl methacrylate, dibutyl itaconate | 3,53 | 0,38 | 1,3 | gần như không có trí nhớ |

Vì sao một đầu lại nhận loại kia? Một monomer có liên kết đôi giàu electron, còn monomer kia có liên kết đôi nghèo electron. Gốc nghèo tìm đến liên kết đôi giàu, và gốc giàu tìm đến liên kết đôi nghèo. Ở đây styrene là bên giàu và maleic anhydride là bên nghèo [@smith2025]. Những chỗ giàu và chỗ nghèo của một phân tử có trong Tập O1 (@def:whe-electron-rich).

## Lùi lại một đơn vị {#sec:cop-one-unit-back}

Ta đã nói rằng chỉ đơn vị cuối cùng là đáng kể. Có đúng không? Với styrene và maleic anhydride thì không. Nếu đầu là một styrene, thì cái đứng *sau* nó là quan trọng. Có thêm một styrene ở sau, tỉ số của đầu này là 0,023. Có một maleic anhydride ở sau, tỉ số là 0,15 [@smith2025]. Gấp sáu lần. (Những con số này thuộc về 60 °C và một dung môi nhất định.)

Như thế vẫn là nhỏ. Trong cả hai trường hợp, styrene phần lớn nhận loại kia, và mạch vẫn là A, B, A, B như trước. Vì vậy mà bức tranh đơn giản rất ít khi bị lộ: nó báo trước *thành phần* rất tốt, kể cả khi nó sai về các *bước*. Khớp tốt chưa chứng minh được rằng bức tranh đằng sau là đúng. Hãy nhớ điều này cho trang sau.

## Vì sao một chiếc chai có hai monomer {#sec:cop-why-two}

Bây giờ là câu hỏi lúc đầu. Việc ấy để làm gì?

::: figure fig:cop-why-a-bottle {fig=m1-09-why-a-bottle-has-two-monomers width=1}
Hình vẽ, không phải số đo. Bên trái, các mạch chỉ có một loại đơn vị nằm cạnh nhau. Bên phải, vài đơn vị có hình dạng khác tạo ra những chỗ cong.
:::

Hãy lấy chiếc chai trong suốt. Polyester của nó được làm bằng sự lớn lên từng bước (Chương 4), nên hai tỉ số của ta không thuộc về nó, nhưng ý tưởng thì có. Mạch của nó có những đơn vị thẳng. Các mạch gồm đơn vị thẳng nằm cạnh nhau và kết tinh, và nhiều tinh thể nhỏ làm một chất dẻo trắng đục. Cho vào vài đơn vị có góc, và các mạch khớp với nhau kém đi. Các tinh thể đến chậm hơn, và chiếc chai vẫn trong [@wikipediapolyester2026]. Vài kẻ lạ trong mạch là đủ.

| thứ bạn mua | các đơn vị | đơn vị thứ hai làm gì |
| --- | --- | --- |
| cao su lốp xe hơi | butadiene (butađien), styrene | nhiều styrene hơn thì cứng hơn [@wikipediasbr2026] |
| đế giày mềm và thảm xốp | ethylene (etilen), 1 đến 40 % vinyl acetate (vinyl axetat) theo khối lượng | càng nhiều nó thì chất dẻo càng mềm [@wikipediaeva2026] |
| gạch đồ chơi và vỏ máy | styrene, acrylonitrile (acrilonitrin), butadiene | ba đơn vị, việc rõ ràng: cứng, bền, dai [@wikipediaabs2026] |

Một lời về các monomer trong bảng này, từ hồ sơ của PubChem [@pubchem2026]. Butadiene là một chất khí dễ cháy và có thể gây ung thư. Acrylonitrile là chất độc qua da, qua miệng và qua không khí, và có thể gây ung thư. Vinyl acetate dễ bắt lửa và bị nghi là gây ung thư. Chúng là chất độc ở trong nhà máy. Trong chất dẻo đã làm xong, các liên kết đôi của chúng không còn nữa, và nó là một chất khác.

::: check chk:cop-pattern
::: figure fig:cop-check-pattern {fig=m1-09-check-pattern width=1}
Một khúc mạch có 24 đơn vị. Hỗn hợp có A nhiều bằng B.
:::

1. Bạn đếm được bao nhiêu đoạn, và đoạn trung bình dài bao nhiêu?
2. Bạn nói được gì về hai tỉ số?
3. Có người chỉ cho bạn xem các con số "12 A và 12 B" của @fig:cop-check-pattern. Chúng không cho bạn biết điều gì?
:::
