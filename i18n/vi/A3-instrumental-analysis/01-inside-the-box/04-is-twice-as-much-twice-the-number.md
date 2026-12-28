---
title: Gấp đôi thì con số có gấp đôi?
source: content/A3-instrumental-analysis/01-inside-the-box/04-is-twice-as-much-twice-the-number.md
source_hash: 92a74b2a
translator: agent:vi-2026-12
reviewed_by: ""
---

Điốt là một người làm việc trung thực. Photon gấp đôi thì dòng điện gấp đôi. Bộ số hoá cũng trung thực, chừng nào các bậc của nó còn mịn. Vậy ánh sáng gấp đôi thì ở cuối con số phải gấp đôi. Thế thì vì sao cái điện thoại ở phần mở đầu nói 255 cho nửa sáng của tờ giấy và 188 cho nửa tối?

## Điện thoại bẻ cong các con số {#sec:ins-phone-bends}

Chẳng có gì hỏng cả. Con số trong tệp ảnh được làm ra cho một *con mắt*, không phải để cân ánh sáng. Tệp chỉ có các giá trị từ 0 đến 255 cho mỗi màu. Mắt ta thấy rõ những bậc nhỏ trong vùng tối và thấy kém trong vùng sáng. Vì thế tệp dành nhiều giá trị hơn cho phần tối. Chương trình nào ghi hay đọc một tệp ảnh thông thường cũng dùng chung một quy tắc đã thoả thuận cho việc này, và quy tắc ấy tên là sRGB [@wikipediasrgb2026].

::: law law:ins-share-of-light (Phần ánh sáng tính từ giá trị) {evidence=lab:ins-stripes lean="none: một quy tắc do con người thoả thuận, không phải một định luật của tự nhiên"}

Gọi $V$ là giá trị trong tệp, từ 0 đến 255, và $v = V/255$. So với lượng ánh sáng lớn nhất mà tệp thể hiện được, phần ánh sáng $L$ là

$$ L = \left(\frac{v + \qty{0.055}{}}{\qty{1.055}{}}\right)^{\qty{2.4}{}} , $$ {#eq:ins-share}

còn với những giá trị tối nhất, $V \le 10$, thì $L = v/\qty{12.92}{}$.

:::

Bạn không phải tính công thức này mỗi lần. Vài giá trị là đủ cho phần lớn câu hỏi:

| Phần ánh sáng $L$ | Giá trị $V$ | | Giá trị $V$ | Phần ánh sáng $L$ |
| ---: | ---: | --- | ---: | ---: |
| 1 % | 25 | | 50 | 0,032 |
| 5 % | 63 | | 100 | 0,127 |
| 1/8 | 99 | | 128 | 0,216 |
| 1/4 | 137 | | 186 | 0,491 |
| 1/2 | 188 | | 200 | 0,578 |
| 3/4 | 225 | | 230 | 0,791 |
| 1 | 255 | | 250 | 0,956 |

Hãy nhìn vào giữa thang. Giá trị 128 trông như một nửa của 255, vậy mà nó chỉ ứng với 22 phần trăm ánh sáng (@fig:ins-value-light và @fig:ins-half).

::: figure fig:ins-value-light {fig=a3-01-value-against-light width=1}

Giá trị trong tệp ảnh theo phần ánh sáng. Đường thẳng là điều một người làm việc trung thực sẽ cho.

:::

::: figure fig:ins-half {fig=a3-01-half-is-not-half width=1}

Hai hàng thẻ màu xám. Ở hàng trên, ánh sáng tăng từng bậc bằng nhau. Ở hàng dưới, giá trị tăng từng bậc bằng nhau. Bạn thấy hàng nào đều hơn?

:::

::: example ex:ins-two-hundred (Hai trăm và một trăm)

Hai mảng trong một bức ảnh có giá trị 200 và 100. Ánh sáng đến từ mảng thứ nhất nhiều gấp mấy lần?

*Lời giải.* Theo bảng: 0,578 và 0,127. Tỉ số là $0{,}578/0{,}127 = 4{,}5$.

*Kiểm tra.* Đây là câu hỏi ở đầu chương, và phần lớn mọi người trả lời "gấp đôi". Ở phần mở đầu, điện thoại cho 255 và 188. Hai phần ánh sáng là 1 và 0,503, nên tỉ số là 1,99. Ở đó ánh sáng gấp đôi, và khi bạn hỏi quy tắc thì các giá trị cũng nói như vậy.

:::

*Vậy không bao giờ được đem chia thẳng một giá trị trong bức ảnh.* Trước hết hãy đổi nó thành phần ánh sáng, rồi mới chia. Thứ tự này đúng cho mọi chương của tập có dùng điện thoại làm đầu dò. Nhân tiện, đây là quy tắc cho cái tệp. Một chiếc điện thoại còn làm nhiều hơn quy tắc đòi hỏi (@fig:ins-phone-draws), và vì thế bài thực hành của chương này đo đường cong của chính điện thoại *bạn*.

::: figure fig:ins-phone-draws {fig=a3-01-phone-draws-what-it-likes width=1}

Những gì điện thoại tự ý thay đổi trước khi ghi tệp, và cách đối phó với từng thay đổi.

:::

## Thẳng, cong, phẳng {#sec:ins-straight-bent-flat}

Điện thoại bẻ cong có chủ ý. Các máy đo khác thì cong vì không tránh được. Hãy đưa vào một máy bất kì những dung dịch có ngày càng nhiều chất màu, và vẽ số đọc theo nồng độ. Hầu như lần nào bạn cũng được ba phần giống nhau (@fig:ins-roof).

::: figure fig:ins-roof {fig=a3-01-straight-part-and-roof width=1}

Số đọc theo nồng độ, với một đầu dò mô hình. Đầu tiên là phần thẳng, rồi một chỗ cong, rồi đến trần.

:::

Ở *phần thẳng*, mỗi miligam thêm vào làm số đọc tăng như nhau. Ở đây, đường chuẩn được phép là đường thẳng. Rồi đến một *chỗ cong*: mỗi miligam thêm vào làm số đọc tăng ít hơn miligam trước. Cuối cùng là *trần*. Chất cho vào ngày càng nhiều, mà con số đứng yên.

::: definition def:ins-sensitivity (Độ nhạy) {lean="none: một định nghĩa"}

**Độ nhạy** của một phương pháp là độ dốc của số đọc theo nồng độ, tại nơi bạn làm việc,

$$ b_1 = \frac{\Delta y}{\Delta c} . $$ {#eq:ins-sensitivity}

Ở phần thẳng, nó có một giá trị duy nhất. Trên trần, nó bằng 0.

:::

Trong lời nói hằng ngày, "nhạy" có nghĩa là "thấy được những lượng nhỏ". Hãy cẩn thận, vì đây không phải cùng một điều. Một bộ khuếch đại làm độ dốc lớn gấp mười, và nó cũng làm độ run lớn gấp mười. Lượng nhỏ nhất mà bạn thấy được vẫn ở nguyên chỗ cũ. Điều quyết định lượng ấy là độ dốc *chia cho độ run*, và Chương 3 của tập này nói về chuyện đó.

::: definition def:ins-dynamic-range (Khoảng động và khoảng tuyến tính) {lean="none: một định nghĩa"}

**Khoảng động** của một đầu dò đi từ tín hiệu nhỏ nhất mà nó phân biệt được với không có gì, đến trần. Người ta hay cho khoảng này bằng số bậc luỹ thừa của mười. **Khoảng tuyến tính** là phần của khoảng động trong đó số đọc tăng theo một đường thẳng.

:::

::: example ex:ins-tens (Luỹ thừa của mười)

Một bộ số hoá có 65 536 bậc. Giả sử một bậc là thứ nhỏ nhất bạn thấy được, và tất cả các bậc cộng lại là trần. Đó là bao nhiêu bậc luỹ thừa của mười?

*Lời giải.* $\log_{10} \qty{65536}{} = 4{,}8$. Vậy khoảng này có nhiều nhất 4,8 bậc luỹ thừa của mười. Với 1024 bậc thì là 3,0, và với 256 giá trị của một bức ảnh thì là 2,4.

*Kiểm tra.* Trong một cái hồ, có kim loại nhiều gấp một triệu lần kim loại khác. Đó là 6 bậc luỹ thừa của mười, và không bộ nào trong ba bộ số hoá trên chứa được cả hai trong một lần đọc. Ta phải pha loãng, hoặc đổi hệ số khuếch đại, hoặc đo hai lần.

:::

## Trần trông ra sao trong một bản ghi {#sec:ins-roof-in-record}

Trần không tự xưng tên. Máy cho một con số, và con số ấy sai. Làm sao bạn bắt được nó?

@fig:ins-real-top là một bản ghi thật. Một cái máy đẩy một chất lỏng qua một cái ống, ở cuối ống có đầu dò cho tia tử ngoại, và máy ghi số đọc nhiều lần mỗi phút [@fischer2023]. Ở phần đầu bản ghi có một tín hiệu lớn. Hãy nhìn đỉnh của nó.

::: figure fig:ins-real-top {fig=a3-01-real-flat-top width=1}

Bốn phút đầu của một sắc kí đồ đo thật, và đỉnh của nó vẽ to hơn. Tín hiệu dùng đơn vị của tệp số liệu.

:::

::: example ex:ins-flat-top (Năm mươi mốt con số bằng nhau)

Trong bản ghi này, 51 số đọc liền nhau đúng bằng 3 820 516, từ 2,35 đến \qty{2.88}{min}. Ở phần cuối bản ghi, khi không có gì ra khỏi ống, các số đọc run khoảng 11 đơn vị. Bạn nói gì về 51 số kia?

*Lời giải.* Một chất lỏng đang chảy không thể giữ nguyên đến một phần bốn triệu trong suốt nửa phút. Nếu các số đọc run 11 đơn vị khi chẳng có gì xảy ra, thì trong một pic chúng cũng phải run. Những con số bằng nhau có nghĩa là đầu dò đã chạm trần. Tín hiệu thật còn lên cao hơn, và không ai biết cao đến đâu.

*Kiểm tra.* Cũng dịp ấy, chính đầu dò này đã ghi thêm bốn bản ghi nữa. Đỉnh của chúng phẳng, với 48 đến 51 số đọc bằng nhau, quanh 3 820 217 đến 3 820 587. Chất mà các tác giả cần ra ở \qty{4.9}{min}, cách xa trần, nên kết quả của họ không bị ảnh hưởng.

:::

*Hộp nào có cái trần?* Nếu là bộ số hoá, ta dự đoán một số bậc tròn, và lần nào đỉnh cũng như nhau. Ở đây các đỉnh hơi khác nhau từ bản ghi này sang bản ghi khác, nên ta nghĩ đến đầu dò đứng trước nó. Tệp số liệu không nói điều này, và ta không thể biết chắc.

Hãy tự thử trong @fig:ins-find-roof. Khi bạn tăng hệ số khuếch đại, pic nhỏ nhô lên khỏi nhiễu, còn pic lớn thì mất đầu. Với một hệ số khuếch đại duy nhất, bạn không thể có cả hai.

::: figure fig:ins-find-roof {fig=a3-01-find-the-roof interactive=find-the-roof width=1}

Một pic lớn và một pic nhỏ, với một cái trần. Bạn chọn hệ số khuếch đại. Dòng kết quả cho chiều cao của pic lớn, trước là chiều cao thật, sau là chiều cao trên màn hình. Một mô hình.

:::

Có một phép thử rẻ tiền để tìm trần, và nó dùng được với mọi máy đo. **Hãy pha loãng mẫu còn một nửa rồi đọc lại.** Ở phần thẳng, số đọc của chất giảm còn một nửa. Nếu nó giảm ít hơn thế thì lúc đầu bạn đã ở chỗ cong hoặc ở trên trần.

::: check chk:is-twice-as-much-twice-the-number

1. Trong @fig:ins-check-straight có tám điểm. Những điểm nào được phép đưa vào đường chuẩn?
2. Một mảng có giá trị 188 và một mảng khác có giá trị 137. Ánh sáng đến từ mảng thứ nhất nhiều gấp mấy lần?
3. Một mẫu cho 0,92. Cũng mẫu ấy, pha loãng còn một nửa, cho 0,71. Mẫu trắng cho 0. Bạn làm gì?
4. Người bán nói: "Đời máy này có độ nhạy gấp mười lần." Bạn còn muốn biết thêm điều gì?

:::

::: figure fig:ins-check-straight {fig=a3-01-check-straight-or-not width=1}

Tám dung dịch và số đọc của chúng. Dùng cho phần tự kiểm tra.

:::
