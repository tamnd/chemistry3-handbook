---
title: Bài tập
source: content/F3-measurement-and-statistics-for-chemists/11-many-laboratories/exercises.md
source_hash: 341cab81
translator: agent:vi-2026-12
reviewed_by: ""
---

Số sao đếm số bước. Một sao cần một ý của chương trong một trường hợp mới. Hai sao cần hai ý, hoặc một ý và vài số liệu. Với ba sao, bạn phải tự tìm đường, và phần lời giải có một gợi ý. Trước khi tách hai phần, hãy nhìn các chấm và đoán phần nào lớn hơn. Tính xong, hãy thử xem $s_\mathrm{R}$ có lớn hơn từng phần và nhỏ hơn tổng của chúng không.

## Những bước đầu tiên

::: exercise exr:man-read-two-parts {level=1 kind=context views=true}
@fig:man-problem-two-parts có hai thí nghiệm với cùng một thứ bột. Trong thí nghiệm nào $s_\mathrm{r}$ lớn hơn, và trong thí nghiệm nào $s_\mathrm{L}$ lớn hơn? Bạn được đặt làm thêm. Với thí nghiệm nào bạn xin thêm phần mẫu, và với thí nghiệm nào bạn tìm thêm phòng? Với mỗi thí nghiệm, hãy kể một câu chuyện ngắn về điều có thể xảy ra với chất ấy trên đường từ bột đến máy đo.
:::

::: figure fig:man-problem-two-parts {fig=f3-11-problem-two-parts width=1}
Cho @exr:man-read-two-parts. Hai thí nghiệm, mỗi thí nghiệm có năm phòng và bốn kết quả từ mỗi phòng. Các con số do chúng tôi đặt ra.
:::

::: exercise exr:man-five-milligrams {level=1 kind=computation}
Một loại thực phẩm có 5 mg vitamin trong 1 kg. Theo quy tắc Horwitz, các phòng tốt lệch nhau bao nhiêu phần trăm? Một phòng báo cáo 4,1 mg/kg và một phòng khác 5,6. Hai kết quả ấy có trái nhau không?
:::

::: exercise exr:man-one-score {level=1 kind=data}
Năm phòng đã đo một mẫu có giá trị đã biết là 50,0 mg/kg. Trước thí nghiệm, người gửi mẫu đã định bề rộng $\sigma = 3{,}0$ mg/kg. Hãy đọc các kết quả từ @fig:man-problem-scores và cho mỗi phòng điểm số của nó. Phòng nào nhận được thư của người gửi mẫu?
:::

::: figure fig:man-problem-scores {fig=f3-11-problem-scores width=0.95}
Cho @exr:man-one-score. Kết quả của năm phòng thí nghiệm. Đường màu xanh lục là giá trị đã biết. Các con số do chúng tôi đặt ra.
:::

::: exercise exr:man-lead-in-paint {level=1 kind=computation}
Một người mua đồ chơi chỉ nhận sơn có nhiều nhất 90 mg chì trong 1 kg. Người bán có một báo cáo ghi 84 mg/kg, còn người mua có một báo cáo ghi 101 mg/kg cho cùng thứ sơn ấy. Mỗi báo cáo đến từ một phòng tốt. Quy tắc Horwitz cho độ phân tán bao nhiêu với lượng chất này? Hai báo cáo có trái nhau không? Bạn nói được gì về giới hạn?
:::

::: exercise exr:man-join-three {level=1 kind=computation}
Ba phương pháp cho 12,1(1); 12,4(2) và 11,9(2) g với cùng một vật. Hãy tìm trung bình có trọng số và độ không đảm bảo của nó. Rồi tính $\chi^2$ và tỉ số Birge. Bạn có in kết quả này không?
:::

## Hai ý cùng một lúc

::: exercise exr:man-hundred-percent {level=2 kind=derivation}
Từ @eq:man-horwitz, hãy chỉ ra rằng độ phân tán tăng gấp đôi mỗi lần lượng chất giảm 100 lần. Rồi tìm phần khối lượng mà ở đó quy tắc cho độ phân tán 100 phần trăm. Viết nó theo ng trong 1 kg. Một độ phân tán như thế có nghĩa gì đối với một báo cáo?
:::

::: exercise exr:man-how-many-laboratories {level=2 kind=computation}
Bạn muốn giá trị chung của một thí nghiệm có độ không đảm bảo đo chuẩn 2,5 phần trăm. Mỗi phòng gửi một kết quả, và chúng phân tán như quy tắc Horwitz nói. Bạn cần bao nhiêu phòng cho 1 phần trăm muối trong bánh mì? Bạn cần bao nhiêu phòng cho 1 mg một kim loại trong 1 kg bánh mì? Câu trả lời của bạn cần điều kiện nào?
:::

::: exercise exr:man-ten-laboratories {level=2 kind=data}
Trong @ex:man-iodine chúng ta đã bỏ phòng L103, vì phòng này chỉ báo cáo hai kết quả, 117 và 93 mg/kg. Hãy đưa nó trở lại. Chín phòng kia có các $s^2$ cộng lại được 373,3, mỗi phòng hai bậc tự do. Mười trung bình phân tán với độ lệch chuẩn 28,3 mg/kg, và tính trung bình thì mỗi phòng có 2,9 kết quả. Hãy tìm $s_\mathrm{r}$, $s_\mathrm{L}$ và $s_\mathrm{R}$ cho mười phòng. Điều gì thay đổi, và vì sao? Bạn có đưa được cả L152 trở lại không, phòng chỉ có một kết quả là 140?
:::

::: exercise exr:man-below-zero {level=2 kind=computation}
Bốn phòng báo cáo mỗi phòng hai kết quả, tính bằng mg/L: 10,1 và 10,7; 10,6 và 10,0; 10,2 và 10,9; 10,7 và 10,1. Hãy tìm $s_\mathrm{r}$ rồi $s_\mathrm{L}$. Dưới dấu căn có gì, và bạn viết gì trong báo cáo của thí nghiệm?
:::

::: exercise exr:man-draw-the-crowd {level=2 kind=estimation views=true}
Hãy vẽ bằng tay một thí nghiệm có bốn phòng, mỗi phòng bốn kết quả, với $s_\mathrm{r} = 1$ và $s_\mathrm{L} = 4$. Vẽ một thí nghiệm thứ hai với $s_\mathrm{r} = 4$ và $s_\mathrm{L} = 1$. Giá trị thật là 50 trong cả hai. Tính $s_\mathrm{R}$ cho mỗi thí nghiệm. Nếu có người xoá tên các phòng khỏi hai hình của bạn, bạn còn phân biệt được chúng không?
:::

::: exercise exr:man-medians {level=2 kind=data}
Mười hai phòng đo iodine trong một loại thức ăn khô cho mèo. Các trung bình của họ là 0,70; 2,82; 2,90; 3,18; 3,41; 3,43; 3,53; 3,90; 3,96; 4,04; 4,05 và 30,51 mg/kg (@fig:man-problem-medians). Hãy tìm trung bình và trung vị. Rồi bỏ hai phòng ở hai đầu và tìm lại cả hai. NIST có 3,23 mg/kg. Bạn sẽ in giá trị chung nào, và in gì bên cạnh nó?
:::

::: figure fig:man-problem-medians {fig=f3-11-problem-medians width=1}
Cho @exr:man-medians. Mười hai trung bình của iodine trong một loại thức ăn cho mèo. Trục bị cắt giữa 5 và 30. Dữ liệu: [@phillips2016, Table 2].
:::

::: exercise exr:man-equal-votes {level=2 kind=derivation}
Cả $N$ giá trị của một thí nghiệm có cùng độ không đảm bảo $u$. Hãy chỉ ra rằng khi ấy trung bình có trọng số là trung bình thường, độ không đảm bảo của nó là $u/\sqrt{N}$, và tỉ số Birge là $s/u$. Ở đây $s$ là độ lệch chuẩn của $N$ giá trị.
:::

::: exercise exr:man-too-good {level=2 kind=context}
Sáu phòng gửi các giá trị cùng độ không đảm bảo, và tỉ số Birge ra 0,4. Có người nói: "Tuyệt vời, họ hợp nhau hơn cả mức cần thiết." Hãy nêu ba lí do có thể có mà kém vui hơn. Làm sao tìm ra lí do nào là đúng?
:::

## Cho một buổi tối dài

::: exercise exr:man-one-in-a-trillion {level=3 kind=estimation}
Một chất chiếm một phần trong một triệu triệu phần của một loại thực phẩm, $C = 10^{-12}$. Quy tắc Horwitz cho độ phân tán bao nhiêu? Trong @fig:man-problem-trillion, một hình chuông rộng như thế được vẽ quanh giá trị thật. Hình này sai ở đâu? Kết quả của một trăm phòng sẽ trông như thế nào, và bạn sẽ nêu giá trị chung cùng độ phân tán của nó ra sao?
:::

::: figure fig:man-problem-trillion {fig=f3-11-problem-trillion width=0.85}
Cho @exr:man-one-in-a-trillion. Hình chuông ứng với quy tắc ở một phần trong một triệu triệu phần.
:::

::: exercise exr:man-above-the-limit {level=3 kind=estimation}
Một quy định cho phép nhiều nhất 10 µg một chất độc từ nấm mốc trong 1 kg bột mì. Một phòng tốt tìm được 13 µg/kg trong một phần mẫu. Hãy lấy độ phân tán từ quy tắc Horwitz. Với loại bột có đúng 10, một phòng sẽ tìm được 13 trở lên thường xuyên đến đâu? Từ kết quả nào trở lên bạn nói được, với độ tin cậy 95 phần trăm, rằng bột có hơn 10? Còn nếu trung bình của bốn phòng là 13 thì sao? Hãy nghĩ đến người xay bột, rồi nghĩ đến người ăn bánh mì. Ai trong hai người nên trả giá cho chỗ nghi ngờ?
:::

::: exercise exr:man-repeat-or-second-house {level=3 kind=derivation}
Phân tích mỗi phần mẫu tốn 50 đô la, và mỗi phòng mới tốn thêm 100 đô la cho gói hàng và giấy tờ. Bạn có 1200 đô la. Bạn gửi đến $p$ phòng, và mỗi phòng làm $N$ kết quả. Hãy chỉ ra rằng độ không đảm bảo của giá trị chung là $\sqrt{(s_\mathrm{L}^2 + s_\mathrm{r}^2/N)/p}$. Tìm kế hoạch tốt nhất cho iodine, với $s_\mathrm{L} = 12{,}9$ và $s_\mathrm{r} = 6{,}8$ mg/kg. Rồi tìm kế hoạch cho một phương pháp có hai con số đổi chỗ cho nhau. Bạn có tìm được công thức cho $N$ tốt nhất không?
:::

::: exercise exr:man-changed-method {level=3 kind=data views=true}
Sáu phòng đã đo hai mẫu đã biết bằng một phương pháp cũ và một phương pháp mới. Đây là kết quả của họ, tính bằng mg/kg.

| Phòng thí nghiệm | 1 | 2 | 3 | 4 | 5 | 6 |
| --------------------------- | ---- | ---- | ---- | ---- | ---- | ---- |
| Đã biết 80,0, phương pháp cũ | 78 | 83 | 75 | 85 | 81 | 79 |
| Đã biết 80,0, phương pháp mới | 74,5 | 76,0 | 73,8 | 76,4 | 75,3 | 74,8 |
| Đã biết 40,0, phương pháp cũ | 39,2 | 41,1 | 37,4 | 42,6 | 40,8 | 39,5 |
| Đã biết 40,0, phương pháp mới | 34,9 | 35,6 | 34,6 | 36,0 | 35,2 | 34,9 |

Hãy so hai phương pháp. Bạn dùng phương pháp nào để nói mẫu này có nhiều hơn mẫu kia hay không, và phương pháp nào để nói có bao nhiêu chất? Phương pháp mới làm gì với chất ấy: nó làm mất một phần theo tỉ lệ, hay một lượng cố định? Hãy vẽ điều có thể xảy ra trong bình. Bạn có được phép hiệu chính các kết quả mới không, và hiệu chính bao nhiêu?
:::
