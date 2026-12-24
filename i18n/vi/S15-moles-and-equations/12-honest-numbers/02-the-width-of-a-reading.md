---
title: Bề rộng của một số đọc
source: content/S15-moles-and-equations/12-honest-numbers/02-the-width-of-a-reading.md
source_hash: c338f306
translator: agent:vi-2026-12
reviewed_by: ""
---

"5,0 g" trông như một điểm trên đường thẳng. Thật ra nó là một đoạn của đường ấy. Đoạn này dài bao nhiêu?

## Nửa độ chia về mỗi phía {#sec:sig-half-a-step}

Một cái cân có độ chia 0,1 g có thể hiện 4,9; 5,0 và 5,1, và không hiện được gì ở giữa. Vì thế nó lấy số gần nhất. Mọi khối lượng từ 4,95 g đến 5,05 g đều hiện ra là 5,0 g.

::: figure fig:sig-half-a-step {fig=s15-12-half-a-step width=1}
Những gì có thể nấp sau con số 5,0 g trên màn hình. Các chấm là ba thìa baking soda có khối lượng khác nhau, và cái cân gọi cả ba là 5,0 g.
:::

Đoạn ấy đi nửa độ chia xuống dưới và nửa độ chia lên trên. Một nửa của 0,1 g là 0,05 g. Ta viết như sau

$$ \qty{5.0}{g} \pm \qty{0.05}{g}, $$

và đọc là "năm phẩy không gam, cộng trừ 0,05 gam".

::: informal (Trong sách này ta nói)
*Cộng trừ* 0,05 g nghĩa là: khối lượng nằm trong khoảng từ thấp hơn con số ấy 0,05 g đến cao hơn nó 0,05 g. Ta gọi 0,05 g là *nửa bề rộng*, và vẽ cả đoạn thành một *dải*. Tập F3 làm việc với *độ không đảm bảo đo chuẩn*. Nó cũng viết bằng dấu ±, nhưng là một số nhỏ hơn, và Chương 1 của tập ấy cho biết cách tìm nó.
:::

Nửa độ chia là phần ít nhất mà bạn phải tính đến. Cái cân còn có thể chỉnh sai, đứng nghiêng, hoặc bị gió đẩy [@nist2019gmp10]. Màn hình không kể cho bạn những chuyện ấy.

## Cùng một độ hao trên ba cái cân {#sec:sig-three-scales}

Trong bài thực hành của cột mốc, số cần tìm là một hiệu. Bạn đọc cân trước khi có bọt, và đọc lần nữa sau đó. Mỗi lần đọc có nửa độ chia, nên độ hao có hai nửa độ chia, tức là một độ chia. Mục sau nói vì sao chúng cộng vào nhau.

::: example ex:sig-loss-on-three-scales (Cái cân nào thấy được khí?)
Một cái cốc mất đi 2,62 g. Ba cái cân nói gì?

**Bằng lời.** Độ hao là số này trên màn hình trừ số kia. Nửa bề rộng của nó là một độ chia của cân. Chia cho độ hao thì được số phần trăm.

| Độ chia của cân | Cân nói gì về độ hao | Nửa bề rộng tính bằng phần trăm |
| ---: | --- | ---: |
| 0,01 g | 2,62 g ± 0,01 g | 0,4 |
| 0,1 g | 2,6 g ± 0,1 g | 4 |
| 1 g | 3 g ± 1 g | 38 |

**Kiểm tra bằng ước lượng.** Mỗi cái cân thô gấp mười lần cái ở dòng trên. Số phần trăm cũng phải tăng gấp mười, và đúng như thế.
:::

::: figure fig:sig-bands-of-three-scales {fig=s15-12-bands-of-three-scales width=1}
Một độ hao, nhìn bằng ba cái cân. Đường đứt nét là độ hao 2,62 g.
:::

Cái cân nhà bếp có độ chia 1 g không phải là cái cân dở. Với 500 g bột mì thì nó rất tốt. Với khí trong cốc thì nó là dụng cụ không hợp, và @fig:sig-bands-of-three-scales cho thấy ngay điều đó.

## Cốc đong cũng có bề rộng {#sec:sig-jug}

Màn hình tự chia độ cho bạn. Với cốc đong thì mắt bạn làm việc ấy.

::: figure fig:sig-reading-a-jug {fig=s15-12-reading-a-jug width=1}
Một cốc đong cứ 50 mL có một vạch. Mặt nước gần 100 hơn gần 150. Con mắt ngang mặt nước đọc đúng nhất.
:::

Các vạch của cốc đong này cách nhau 50 mL. Mặt nước ở trên vạch 100 một chút. Với nửa độ chia, bạn nói 100 mL ± 25 mL. Nhiều người còn chia đôi được khoảng cách ấy bằng mắt một lần nữa, và khi đó họ có thể nói 110 mL ± 15 mL. Điều quan trọng là bạn nói rõ mình đã làm gì.

## Khi hai dải gặp nhau {#sec:sig-two-bands-meet}

Đây là câu hỏi ở trang đầu. Bạn nói trước 2,6 g, và cái cốc mất đi 2,5 g. Có gì sai không?

Hai điểm trên một đường thẳng gần như không bao giờ trùng nhau. Hai dải thì có thể gặp nhau. Tờ hướng dẫn với 5,0 g ± 0,05 g cho một dải từ 2,59 g đến 2,65 g. Độ hao trên cân của bạn cũng có một dải. Hãy cho dải ấy rộng ra và hẹp lại trong @fig:sig-two-bands-meet.

::: figure fig:sig-two-bands-meet {fig=s15-12-two-bands-meet width=1 interactive=two-bands-meet}
Trên cùng là một dự đoán, bên dưới là ba kết quả 2,50 g với ba bề rộng. Với ±0,01 g, hai dải tách rời nhau. Với ±0,10 g, chúng gặp nhau. Với ±0,50 g chúng cũng gặp nhau, nhưng một dải rộng như thế thì gặp gần như mọi thứ.
:::

- **Hai dải gặp nhau.** Hai con số khớp nhau trong chừng mực người ta biết được. Bạn không có lí do gì để đi tìm lỗi. Điều này không chứng tỏ rằng phép tính đúng.
- **Hai dải tách rời nhau.** Ở đó có một điều bạn chưa tính đến. Có thể là một lần sơ ý, một ý sai, hoặc một thứ trong cốc mà bạn đã quên.
- **Hai dải gặp nhau, và một dải rộng hơn dải kia rất nhiều.** Khi đó bạn học được ít. Hãy dùng một cái cân có độ chia nhỏ hơn. Thêm baking soda không phải là cách ở đây, vì 5 g là nhiều nhất cho cái cốc này.

Vậy chỗ chưa chắc là một sự giúp đỡ. Không có hai bề rộng thì bạn còn không nói được 2,5 và 2,6 có khớp nhau hay không.

::: misconception mis:sig-doubt-is-a-mistake (Chưa chắc nghĩa là có lỗi)
*"Cộng trừ 0,1 g? Vậy là bạn làm sai rồi. Nhà khoa học giỏi thì phải ra con số chính xác."* Nửa bề rộng cho biết dụng cụ nhìn được đến đâu (@sec:sig-half-a-step). Dụng cụ tốt nhất cũng có nó, chỉ là nhỏ hơn. Mười chín sinh viên vật lí ở hai trường đại học của Hoa Kỳ đã được hỏi chỗ chưa chắc của một phép đo từ đâu mà có [@stump2020]. Các tác giả nói rằng những câu trả lời khớp với điều các nghiên cứu trước đã tìm thấy: sinh viên hay lẫn chỗ chưa chắc với lỗi. Trong lời nói hằng ngày, "sai" là làm hỏng, còn "sai số" trong phòng thí nghiệm thì không phải vậy. @fig:sig-misconception-doubt-is-a-mistake cho thấy ai trung thực hơn.
:::

::: figure fig:sig-misconception-doubt-is-a-mistake {fig=s15-12-misconception-doubt-is-a-mistake width=1}
Hai bản báo cáo về cùng một cái cốc. Lan đưa ra một dải, và dải ấy chứa độ hao thật. Minh đưa ra một điểm, không chút nghi ngờ, và điểm ấy sai. Các con số là tưởng tượng.
:::

## Đi thêm một bước: mười số đọc {#sec:sig-spread}

Mười lớp làm bài thực hành của cột mốc, lớp nào cũng dùng cân có độ chia 0,01 g. Chúng tôi tưởng tượng ra kết quả của họ cho @fig:sig-spread-of-ten-readings.

::: figure fig:sig-spread-of-ten-readings {fig=s15-12-spread-of-ten-readings width=1}
Mười độ hao tưởng tượng, mỗi độ hao từ 5,0 g baking soda. Đường liền là trung bình, và dải đi từ số nhỏ nhất đến số lớn nhất. Đường đứt nét là khối lượng mà phép tính cho.
:::

Mỗi số đọc trong mười số ấy đúng đến 0,01 g. Nhưng chúng nằm giữa 2,41 g và 2,52 g. Vậy không phải cái cân làm chúng khác nhau. Có lớp lắc xoay lâu hơn, có lớp dùng cốc cao hơn. Khi bạn làm một việc nhiều lần, độ phân tán kể cho bạn về tất cả những gì thay đổi từ lần này sang lần khác.

Trung bình là 2,47 g. Nó còn nói một điều thứ hai. Nó thấp hơn 2,62 g của phép tính 0,15 g, và không lớp nào đến gần được số ấy. Nếu lần nào cũng có một phần khí ở lại trong chất lỏng, thì độ hao nào cũng quá nhỏ. Có bao nhiêu số đọc cũng không chữa được điều đó. Nhiều số đọc giúp chống lại sự ngẫu nhiên, và không giúp gì trước một điều lúc nào cũng có mặt.

Tập F3 cho biết ở Chương 3 cách đổi một độ phân tán như thế thành một con số.

::: check chk:the-width-of-a-reading
1. Một cái cân có độ chia 0,2 g và hiện 7,4 g. Khối lượng thật có thể nằm giữa hai khối lượng nào?
2. Trong @fig:sig-check-band, kết quả nào trong A, B và C khớp với dự đoán? Kết quả nào cho bạn biết ít nhất?
3. Một kết quả ở xa dự đoán, và cả hai dải đều hẹp. Một người bạn nói: "Vậy thì cứ cho dải rộng ra đến khi chúng gặp nhau." Vì sao làm thế không phải là lối ra?
:::

::: figure fig:sig-check-band {fig=s15-12-check-band width=0.95}
Một dự đoán và ba kết quả cho câu hỏi thứ hai.
:::
