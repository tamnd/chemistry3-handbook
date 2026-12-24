---
title: Đo trên một tấm ảnh
source: content/F2-laboratory-practice-and-safety/09-following-a-reaction/09-measure-a-photograph.md
source_hash: 62273b71
translator: agent:vi-2026-12
reviewed_by: ""
---

**Bài thực hành trên giấy.** Bạn cần trang này và một cái thước có milimét. Nếu thích, hãy dùng thêm một máy tính có bảng tính. Chưa có người nào làm thử trang này. Một chương trình đã đo các giá trị ở phần "So sánh".

## Câu hỏi

Độ không đảm bảo đo 0,012 mà chúng tôi gán cho cái thước là do tính ra. *Bạn* lệch với chính mình bao nhiêu khi đo cùng một bản năm lần? Và bạn lệch bao nhiêu với một chương trình nhìn cùng một tấm ảnh?

Hãy viết ra điều bạn đoán trước khi bắt đầu: năm giá trị của tôi cho một vết sẽ lệch nhau trong khoảng ______ .

::: lab lab:tlc-measure-a-photo (Đo trên một tấm ảnh) {kind=data data=tlc-photo}

@fig:tlc-lab-photo là bản mỏng bạn đã biết từ @sec:tlc-real-plate. Làn G là làn ở bên phải. Không ai nói cho chúng tôi biết đó là những chất nào, và với bài này thì điều ấy không quan trọng.

::: figure fig:tlc-lab-photo {fig=f2-09-lab-photo-to-measure width=0.8}
Một bản mỏng dưới đèn, để đo bằng thước. Ảnh: Minciw20, Wikimedia Commons, CC0 1.0.
:::

1. Trong làn G, đo từ vạch xuất phát đến mép trước, và từ vạch xuất phát đến giữa các vết a, b và c. Lấy hai vạch bút chì ở chỗ chúng cắt *làn này*. Đọc mỗi độ dài đến một phần mười milimét nếu được, nếu không thì đến nửa milimét.
2. Tính ba giá trị $R_\mathrm{f}$. Nếu bạn đọc sách này trên màn hình thì các độ dài của bạn là những con số khác, còn các thương số thì giữ nguyên.
3. Che các con số của bạn lại. Làm lại tất cả, cho đến khi có một bảng với năm lượt. Giữa hai lượt đừng nhìn lại.
4. Với mỗi vết, tính trung bình và hiệu giữa giá trị lớn nhất và giá trị nhỏ nhất.
5. Bây giờ đến một lỗi cố ý. Mép trước là một đường lệch. Hãy lấy quãng đường của mép trước ở chỗ nó cắt làn S, bên trái, rồi dùng nó tính lại vết a.
6. Nhờ một người khác làm một lượt, không cho họ xem các con số của bạn. Hai người lệch nhau có nhiều hơn độ phân tán của riêng bạn không?

:::

## So sánh

Hãy tự làm trước đã.

**Chương trình đã làm thế nào.** Các con số của nó nằm trong thư mục `data/F2/tlc-photo/` của sách này. Với mỗi vết, chương trình bỏ nền xanh lá đi và tính ra điểm giữa của phần tối. Còn các vạch bút chì cắt các làn ở hàng nào thì chúng tôi chọn bằng mắt.

| Làn | a | b | c |
| --- | --- | --- | --- |
| S | | | 0,301 |
| E | 0,722 | 0,401 | |
| S+E | 0,714 | 0,412 | 0,302 |
| G | 0,734 | 0,422 | 0,313 |

- **Bạn và chính bạn.** Trên trang in, mép trước của làn G cách vạch xuất phát khoảng 54 mm. Nếu bạn đọc mỗi độ dài đến nửa milimét thì độ không đảm bảo đo của một $R_\mathrm{f}$ vào khoảng 0,010 đến 0,012, và năm lượt phải nằm trong khoảng 0,03. Nếu các giá trị của bạn sát nhau hơn nhiều thì bạn đã đọc kĩ hơn nửa milimét, hoặc bạn đã nhớ lượt trước.
- **Bạn và chương trình.** Chương trình cũng gặp cái khó ấy, ở một chỗ khác: vết kết thúc ở đâu? Chúng tôi cho nó làm việc ba lần, với mép hẹp, mép vừa và mép rộng. Điểm giữa xê dịch nhiều nhất là 4 pixel, tức là 0,004. Như thế ít hơn cái thước của bạn, nhưng không phải bằng không.
- **Mép trước bị lệch.** Ở bên trái, mép trước nằm thấp hơn ở làn G 34 pixel. Nếu dùng mép trước của làn S thì vết a trong làn G nhận được 0,757 chứ không phải 0,734. Chỉ một cái lỡ tay này đã lớn gấp đôi sai số của thước, và đo lại bao nhiêu lần cũng không thấy nó. Trong @fig:tlc-lab-photo-result nó là cái vòng rỗng.
- **Các làn với nhau.** Vết a nằm ở 0,722; 0,714 và 0,734, và các thanh sai số chạm nhau. Với vết b và vết c, làn G cao hơn các làn khác từ 0,01 đến 0,02. Đó có phải là khác nhau không? Với một vết thì không ai nói thế. Nhưng cả ba vết của làn G đều cao hơn các vết bên cạnh, và điều ấy chỉ về một nguyên nhân chung. Có thể ở đó vạch bút chì hơi thấp quá, hoặc máy ảnh đã nhìn bản theo hướng nghiêng.

::: figure fig:tlc-lab-photo-result {fig=f2-09-lab-photo-result width=1}
Những gì chương trình đo được. Các thanh là phần mà một cái thước sẽ góp thêm trên trang in. Vòng rỗng trong ô của vết a là làn G tính với mép trước của làn S.
:::

**Bạn kết luận được gì?** Trong phạm vi đo được ở đây, các vết a, b và c trong làn G và làn S+E đứng ở cùng các độ cao. Vậy làn G *có thể* chứa đúng ba chất ấy. Một cái thước tốt hơn cũng không thay đổi được gì về điều này.

## Thay đổi một điều

- Hãy làm như thế với làn E. Vết nào khó đo nhất, và vì sao?
- Hãy chụp trang này bằng điện thoại, một lần từ thẳng phía trên và một lần từ phía nghiêng, rồi đo cả hai ảnh trên màn hình. $R_\mathrm{f}$ xê dịch bao nhiêu?
