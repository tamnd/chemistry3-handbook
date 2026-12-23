---
title: Hai câu chuyện về những con số sai
source: content/F5-programming-and-data-for-chemists/02-tests/05-stories-of-wrong-numbers.md
source_hash: a60533fc
translator: agent:vi-2026-12
reviewed_by: ""
---

Cả hai câu chuyện đều có thật, và cả hai do chính những người tìm ra lỗi kể lại, viết ra cho mọi người đọc. Không chuyện nào có máy tính bị hỏng. Chương trình nào cũng làm đúng từng chữ những gì viết trong nó. Khi đọc, bạn hãy tìm chỗ mà một bài kiểm thử đáng lẽ đã đứng.

## Vẫn các tệp ấy, một máy tính khác {#sec:tst-files}

Một phân tử hữu cơ có thể uốn thành nhiều hình dạng. Muốn tính phổ NMR của nó, bạn tính các tín hiệu cho từng hình dạng. Rồi bạn lấy trung bình, trong đó hình dạng hay gặp được tính nhiều hơn hình dạng hiếm. Mỗi hình dạng có hai tệp: một tệp nói hình dạng ấy góp bao nhiêu phần, tệp kia chứa các tín hiệu của nó. Một chương trình nhỏ ghép hai danh sách với nhau. Những chương trình như thế được công bố cùng một bản hướng dẫn vào năm 2014, và nhiều nhóm đã dùng.

Sau đó một nhóm dùng chúng cho một chất lấy từ vi khuẩn lam. Các thành viên muốn ra lại đúng những con số ấy một lần nữa. Vẫn các tệp ấy đi qua vẫn các chương trình ấy trên những máy tính khác nhau, và kết quả không giống nhau. Với một nguyên tử carbon, câu trả lời là 172,4 trên máy chạy Linux và 173,2 trên máy chạy Windows. Với một nguyên tử khác, đó là 36,0 trên máy thứ nhất và 39,3 trên một máy Mac mới. Nhóm tìm nguyên nhân, tìm ra, và kể lại trong bài báo năm 2019 [@bhandari2019].

Chương trình hỏi máy tính tên của mọi tệp trong một thư mục và nhận chúng theo thứ tự máy đưa ra. Nó làm vậy hai lần, mỗi loại tệp một lần. Rồi nó ghép tệp đầu với tệp đầu, tệp thứ hai với tệp thứ hai. Nhưng không có quy tắc nào nói máy tính đưa các tên ra theo thứ tự nào. Hệ thống này thì sắp xếp chúng. Hệ thống kia thì đưa ra theo chỗ chúng nằm trên đĩa.

Sắp xếp cũng không đơn giản như ta tưởng. `shape-2` có đứng trước `shape-10` không? Với bạn thì có. Hãy hỏi Go, ngôn ngữ so hai dòng chữ từng kí tự một từ bên trái:

```go file=examples/F5/cmd/02-files/main.go region=order
fmt.Println("shape-2" < "shape-10")
```

Nó in ra `false`. Ở vị trí thứ bảy là một số `2` và một số `1`, mà `1` đứng trước. Vậy một máy tính có sắp xếp sẽ đặt `shape-10` trước `shape-2`.

::: figure fig:tst-files {fig=f5-02-order-of-files width=1}
Một trường hợp bịa ra với sáu hình dạng. Hai danh sách có thứ tự khác nhau, và một chương trình ghép chúng theo vị trí thì cho mỗi tỉ lệ một bạn ghép xa lạ.
:::

Hãy làm @fig:tst-files bằng bút chì. Ghép theo tên, giá trị trung bình là $0{,}40 \times 171 + 0{,}25 \times 176 + 0{,}15 \times 173 + 0{,}10 \times 169 + 0{,}06 \times 178 + 0{,}04 \times 174 = 172{,}89$. Ghép theo vị trí, các tỉ lệ gặp những độ dịch chuyển khác, và bạn được 172,23. Cả hai con số trông đều như tín hiệu của một nguyên tử carbon. Trong cả hai trường hợp, các tỉ lệ cộng lại bằng 1,00. Không có gì in màu đỏ.

Cái gì đáng lẽ đã giúp được? Chính các tác giả đưa ra câu trả lời. Một dòng mới sắp xếp các tệp, và một phép kiểm tra mới hỏi hai tệp có thuộc về nhau không. Đến lúc đó, bản hướng dẫn năm 2014 đã được trích dẫn hơn 130 lần, và từ bên ngoài không ai biết được bao nhiêu kết quả trong số ấy bị ảnh hưởng. Trong trường hợp của chính nhóm này, kết luận về chất ấy vẫn như nhau trên mọi máy. Những người đã viết các chương trình cảm ơn họ và đồng ý với chỗ sửa. Chuyện nên diễn ra như thế.

## Cái dấu đổi chiều {#sec:tst-sign}

Câu chuyện thứ hai nói về hình dạng của một protein. Khi tia X đi qua một tinh thể, chúng đi ra thành hàng nghìn vết. Các vết đi thành cặp, mạnh gần như nhau. Với một số tinh thể, chênh lệch nhỏ bên trong mỗi cặp nói lên một điều mà không gì khác trong bức ảnh nói được: cấu trúc là cái mà ta thấy, hay là ảnh của nó trong gương (@def:mir-chirality). Hãy gọi hai con số đo được là $I^+$ và $I^-$, và hai con số tính ra từ chúng là $F^+$ và $F^-$.

Một phòng thí nghiệm có chương trình nhỏ của riêng mình cho bước này. Trong danh sách mà nó viết ra, hai cột đã đổi chỗ cho nhau. Vậy hiệu nào cũng sai dấu. Phép tính đi tiếp với cái dấu ấy, và cho ra một protein có các vòng xoắn cuộn sai chiều.

::: figure fig:tst-sign {fig=f5-02-sign-that-turned width=1}
Hai cột, đi thẳng và đi chéo. Trong cả hai trường hợp, mọi con số đều là số tốt, chỉ có tên của chúng sai.
:::

Cấu trúc ấy được công bố năm 2004. Ba năm sau, chính các tác giả rút bài báo lại, và thông báo của họ dài một đoạn văn. Thông báo nói rằng một chương trình viết trong phòng thí nghiệm của họ đã gây ra việc đổi dấu. Chương trình này không thuộc bộ phần mềm thông thường. Vì thế cấu trúc đã được công bố với chiều sai. Họ cũng nói rằng họ lấy làm tiếc về công sức mà người khác có thể đã bỏ ra vô ích vì nó [@machang2007].

Hãy nhìn những gì *không* giúp được. Chương trình chạy. Các con số có độ lớn hợp lí. Suốt ba năm, bài báo nằm đó như mọi bài khác. Và một bài kiểm thử về cái tổng phải giữ nguyên thì cũng sẽ có đèn xanh: khi hai cột đổi chỗ, tổng của chúng vẫn như cũ.

Điều đáng lẽ đã giúp được là câu hỏi thứ ba trong @fig:tst-four: ở đâu tôi biết đáp án? Lấy một protein mà từ lâu người ta đã biết nó xoắn chiều nào, cho dữ liệu của nó đi qua chương trình nhỏ ấy, rồi nhìn xem vòng xoắn cuộn về phía nào. Việc đó mất vài giờ, còn cấu trúc sai đã đứng đó ba năm.

::: figure fig:tst-where {fig=f5-02-where-a-test-would-stand width=1}
Cả hai câu chuyện vẽ thành chuỗi, với chỗ mà một bài kiểm thử đáng lẽ đã đứng: ngay sau bước do người trong nhà tự viết.
:::

## Hai chuyện giống nhau ở đâu {#sec:tst-common}

Trong cả hai chuyện, lỗi nằm trong một chương trình nhỏ đứng giữa hai chương trình lớn. Các chương trình lớn đã qua tay hàng nghìn người dùng. Chương trình nhỏ thì được viết để biến một danh sách thành một danh sách khác, và ai lại đi kiểm thử cái đó? Đây chính là loại chương trình mà bạn sẽ viết nhiều nhất.

::: algorithm alg:tst-five (Trước khi bạn tin một con số)
1. Nếu một quy tắc sai thì đầu vào nhỏ nào sẽ cho kết quả sai?
2. Gần đến mức nào là đủ gần, và vì sao?
3. Cái gì phải giữ nguyên?
4. Đã có lỗi cài vào nào làm đèn đỏ chưa?
5. Tên của các dữ liệu có khớp nhau không, hay chỉ có vị trí là khớp?
:::

Và trong cả hai chuyện, đã có người nhìn vào các con số. Nhìn là tốt, và nhìn thì không đủ. Bạn thấy gì khi nhìn vào 172,23?

::: misconception mis:tst-i-looked (Tôi đã xem lại, nên nó đúng)
*Ý nghĩ:* bảng tính của tôi đúng, vì tôi làm nó cẩn thận và cuối cùng đã xem lại hết. Nó chỉ là một bảng nhỏ, không cần kiểm thử.

*Sự thật:* cứ một trăm ô thì người ta làm sai vài ô, kể cả người cẩn thận. Raymond Panko đã tập hợp các thí nghiệm về chuyện này. Trong 14 thí nghiệm với 967 người, 3,9 phần trăm số ô bị sai. Trong 85 bảng tính đang được dùng ở đâu đó và đã được rà soát, 94 phần trăm có lỗi. Một người dò lỗi trong một bảng tìm thấy 63 phần trăm số lỗi, một nhóm ba người tìm thấy 83 phần trăm [@panko2016]. Và những người làm ra các bảng ấy đã quá tin vào chúng.

Bảng tính cũng là một chương trình. Hãy đưa cho nó một đầu vào mà bạn biết đáp án, như ở @sec:tst-limit. (Bạn đã gặp người anh em của ý nghĩ này, "nó chạy, vậy nó đúng", ở @mis:hlo-it-runs.)
:::

::: figure fig:tst-it-runs {fig=f5-02-error-it-runs width=1}
Hai câu nghe giống nhau. Ở bên trái, không có gì cho bạn biết rằng con số ở bên phải tồn tại.
:::

Nếu một ngày nào đó bạn tìm thấy một lỗi trong công việc của chính mình, bạn đứng cùng hàng với những người tốt. Hãy báo cho những người đã dùng nó, nói rõ sai chỗ nào, và sửa lại. Cả hai nhóm trong phần này đã làm thế, và nhờ họ mà bạn học được từ chuyện ấy.

::: check chk:stories-of-wrong-numbers
1. Có các tệp tên là `run-1`, `run-2` và cứ thế đến `run-12`. Một máy tính sắp xếp theo kí tự sẽ liệt kê chúng theo thứ tự nào? Bạn đặt tên thế nào để thứ tự ấy cũng là thứ tự của bạn?
2. Vì sao tổng các tỉ lệ không cho thấy lỗi trong @fig:tst-files? Bài kiểm thử nào thì cho thấy?
3. Trong một bảng, hai cột khối lượng "trước" và "sau" đổi chỗ cho nhau. Kết quả nào sẽ làm nhà hoá học thấy lạ, và kết quả nào thì không?
4. Bạn phát hiện một chương trình mà bạn đã đưa cho ba người bạn có một dấu sai. Hãy viết tin nhắn cho họ trong ba câu.
:::
