---
title: Bảng số của Balmer
source: content/P1-general-chemistry-the-structure-of-matter/05-the-bar-code-of-light/07-balmers-table.md
source_hash: 7db830c8
translator: agent:vi-2026-12
reviewed_by: ""
---

**Một bài thực hành trên giấy.** Bạn cần các bảng dưới đây và một máy tính cầm tay, hoặc một bảng tính. Một chương trình đã đọc các con số từ một trang web có bản dịch tiếng Anh của bài báo [@balmer1885]. Chưa có người nào so chúng với bản in tiếng Đức.

## Câu hỏi

Balmer dựng quy tắc của mình trên bốn vạch của một người đo, Ångström. Nhưng bài báo của ông có một bảng ghi các vạch của sáu người nữa, và họ không khớp với nhau. Quy tắc có đúng với tất cả không? Và độ dài của ai mới đúng?

::: lab lab:lin-balmer (Bảy người đo và một quy tắc) {kind=data data=balmer-1885}

**Bốn người đo các vạch nhìn thấy.** Bước sóng tính bằng nanômét. Cột cuối là một vạch trong ánh sáng mặt trời không do hydrogen mà do calcium. Bốn người đo ghi nó cùng hàng với các vạch hydrogen của mình.

| Người đo | $n = 3$ | $n = 4$ | $n = 5$ | $n = 6$ | calcium |
| ------------------ | ------- | ------- | ------- | ------- | ------- |
| Van der Willigen | 656,56 | 486,394 | 434,280 | 410,38 | 397,13 |
| Ångström | 656,210 | 486,074 | 434,010 | 410,12 | 396,81 |
| Mascart | 656,07 | 485,98 | | | 396,72 |
| Ditscheiner | 655,95 | 485,974 | 433,860 | 410,00 | 396,68 |

Người thứ năm, Mendenhall, có 656,162 và 486,016 nm, không có vạch calcium.

**Hai người đo các vạch tím và tử ngoại.** Huggins tìm được các vạch của mình trong ánh sáng của những ngôi sao trắng.

| Người đo | $n = 7$ | $n = 8$ | $n = 9$ | $n = 10$ | $n = 11$ |
| ------------------ | ------- | ------- | ------- | ------- | ------- |
| Huggins | | 388,75 | 383,4 | 379,5 | 376,75 |
| Vogel | 396,9 | 388,7 | 383,4 | 379,5 | 376,9 |

**Việc của bạn.**

1. **Một độ dài.** Chia mỗi vạch của Ångström cho phân số $n^2/(n^2-4)$ của nó. Bạn được độ dài $\lambda_\infty$ bốn lần. Bốn giá trị ấy cách nhau bao xa, và trung bình của chúng là bao nhiêu?
2. **Một đối thủ.** Một người khác không nghĩ gì đến phân số, và vẽ một đường cong trơn qua bốn vạch. Đường cong đơn giản nhất đi qua cả bốn vạch cho vạch tiếp theo bằng $4\lambda_6 - 6\lambda_5 + 4\lambda_4 - \lambda_3$, trong đó số nhỏ ở dưới là $n$. Hãy tính nó cho Ångström. Cũng tính vạch thứ năm bằng giá trị trung bình ở bước 1. Rồi nhìn xem Vogel đo được bao nhiêu.
3. **Những người đo khác.** Làm bước 1 cho ba người còn lại trong bảng đầu. So sánh hai khoảng cách: từ vạch này sang vạch kia của cùng một người đo, và từ người đo này sang người đo kia.
4. **Một cây thước sai.** Giả sử thang đo của một người bị sai, nên mọi con số của người ấy đều lớn hơn cùng một hệ số. Điều đó làm gì với bốn giá trị $\lambda_\infty$ của người ấy? Nó làm gì với vạch calcium?
5. **Bỏ cây thước đi.** Chia trung bình $\lambda_\infty$ của mỗi người đo cho vạch calcium của chính người ấy. Rồi nhân với 396,847 nm, là vạch calcium theo số đo ngày nay [@sansonetti2005]. Các chênh lệch đã ra sao?
6. **Các ngôi sao.** Tìm $\lambda_\infty$ từ mỗi vạch của Huggins. Balmer nhận xét rằng các giá trị này lúc nào cũng hơi nhỏ. Hãy nêu hai lí do có thể có. Bảng này phân xử được lí do nào?

:::

## So sánh

Hãy tự làm trước. Chúng tôi tính các số dưới đây bằng một chương trình ngắn.

- **Một độ dài.** 364,561; 364,556; 364,568 và 364,551 nm. Khoảng cách lớn nhất là 0,017 nm, và trung bình là 364,559 nm. Balmer viết 364,56.
- **Đối thủ.** Đường cong cho 324,5 nm, còn quy tắc cho 396,96 nm (@fig:lin-rival-curve). Vogel có 396,9. Cả hai đều đi qua bốn vạch đã biết, trong phạm vi sai số. Đường cong có bốn số chọn được tự do, nên bốn vạch không thể bác bỏ nó. Quy tắc chỉ có một số, và nó đã có thể thất bại ba lần trước khi vạch thứ năm đến.

::: figure fig:lin-rival-curve {fig=p1-05-rival-curve width=0.85}
Bốn vạch của Ångström, quy tắc (nét liền) và đối thủ của nó (nét đứt). Ở bốn số đầu, bạn không phân biệt được chúng. Vòng tròn rỗng là vạch mà Vogel đã đo.
:::
- **Những người đo khác.** Bốn giá trị trung bình là 364,782; 364,559; 364,484 và 364,446 nm. Từ giá trị đầu đến giá trị cuối là 0,34 nm. Các giá trị của cùng một người đo không bao giờ cách nhau quá 0,07 nm. Vậy ai cũng khớp với *quy tắc* tốt hơn là khớp với *đồng nghiệp* của mình.
- **Cây thước.** Một hệ số có trong mọi con số thì đi vào $\lambda_\infty$ và vào vạch calcium như nhau, và thương của hai số ấy không bị ảnh hưởng. Các phân số của Balmer cũng là thương. Vì thế ông tìm ra được chúng trong những con số mà số nào cũng hơi sai.
- **Khi không còn cây thước.** Bây giờ các trung bình là 364,52; 364,59; 364,60 và 364,60 nm (@fig:lin-each-ruler). Giá trị ngày nay là 364,60 nm. Ba trong bốn giá trị khớp nhau đến 0,01 nm, tức là một phần 40 000. Van der Willigen vẫn lệch 0,08 nm, vậy vạch calcium của ông không mang cùng sai số với các vạch khác của ông.

::: figure fig:lin-each-ruler {fig=p1-05-each-ruler width=1}
Mỗi chấm là $\lambda_\infty$ tính từ một vạch của hydrogen. Bên trái là các con số như đã in. Bên phải, mỗi người đo được sửa bằng vạch calcium của chính mình. Đường nét đứt là giá trị ngày nay, 364,60 nm.
:::

- **Các ngôi sao.** Huggins cho 364,45; 364,47; 364,32 và 364,30 nm. Có thể mọi con số của ông đều hơi nhỏ, như của Ditscheiner. Hoặc có thể quy tắc sai đi một chút khi $n$ lớn. Bảng không có vạch calcium của Huggins nên không phân xử được. Các vạch đo ngày nay thì được: với $n = 7$, 8 và 9, lần nào chúng cũng cho 364,60. Ở đó quy tắc không sai. Chúng tôi chưa tra $n = 10$ và 11, nơi số của Huggins thấp nhất. Một bảng số ngày nay sẽ lấp khoảng trống này, và bạn làm được việc đó.

Trong bảng này có hai loại sai số. Một loại làm từng vạch lệch riêng, và càng nhiều vạch thì nó càng nhỏ. Loại kia làm mọi vạch của một người đo lệch cùng nhau, và bao nhiêu vạch cũng không giúp được gì. Bạn cần một vạch mà bạn đã biết vị trí. Nhà hoá học chỉnh cân bằng một quả cân đã biết khối lượng, hay chỉnh máy quang phổ bằng một ngọn đèn đã biết, ngày nào cũng làm bước 5.

## Thay đổi một điều

- Lấy trung bình của *mọi* giá trị $\lambda_\infty$ trong bảng đầu, không dùng vạch calcium. Balmer tìm được 364,5 nm theo cách này, với cả bảy người đo. Trung bình của bảy cây thước có tốt hơn một cây thước tốt không?
- Bỏ vạch đầu tiên của Ångström đi, và tìm độ dài từ ba vạch còn lại. Nó có đoán đúng vạch bạn đã bỏ đi không?
- Thử quy tắc với 1 hoặc với 3 thay cho số 2, cho các vạch của Ångström và những số nguyên $n$ tuỳ bạn chọn. Bao lâu thì bạn thấy nó không khớp?
