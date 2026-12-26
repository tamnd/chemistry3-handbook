---
title: Bài tập
source: content/A1-quantitative-analysis/14-quality/exercises.md
source_hash: 4e4c5ca7
translator: agent:vi-2026-12
reviewed_by: ""
---

Một sao là một bước đầu tiên. Hai sao cần hai ý, hoặc một hình vẽ, hoặc các con số của người khác. Ba sao có thể mất cả một buổi tối, và mỗi bài như thế có một gợi ý trong phần lời giải. Một cây bút chì và một máy tính bỏ túi là đủ. Tất cả đều là phép tính và kế hoạch trên giấy, và không ai phải chạm vào chất nào. Các con số do chúng tôi đặt ra, trừ khi có một nguồn đứng bên cạnh.

Bạn có thể dùng các phần sau đây của một cái chuông. Cao hơn chỗ giữa quá $1s$, $2s$ hoặc $3s$ có 15,9; 2,28 và 0,135 phần trăm.

## Những bước đầu tiên

::: exercise exr:qua-ten-mornings {level=1 kind=computation}
Một phòng thí nghiệm bắt đầu với mười kết quả của mẫu kiểm soát, tính bằng mg/L: 10,02; 9,98; 10,05; 9,95; 10,00; 10,03; 9,97; 10,04; 9,99 và 9,97.

1. Tính đường giữa và các giới hạn.
2. Ba ngày tiếp theo cho 10,06; 9,93 và 10,12. Mỗi ngày phòng thí nghiệm làm gì?
3. Các giới hạn của nó không chắc chắn đến mức nào, vì chỉ có mười kết quả?
:::

::: exercise exr:qua-hundred-days {level=1 kind=computation}
Một phương pháp chạy không có lỗi nào trong 100 ngày.

1. Xác suất có ít nhất một báo động giả ở ba độ lệch chuẩn là bao nhiêu?
2. Trung bình bạn chờ đợi bao nhiêu báo động giả trong 100 ngày ấy?
3. Làm lại cả hai việc cho các giới hạn ở hai độ lệch chuẩn. Bạn có muốn làm việc trong phòng thí nghiệm ấy không?
:::

::: exercise exr:qua-which-of-four {level=1 kind=context}
Với mỗi câu chuyện, hãy gọi tên tín hiệu của @fig:qua-signals mà bạn chờ đợi.

1. Cái đèn của một thiết bị mỗi tuần mất đi một chút ánh sáng, và các kết quả đi theo nó.
2. Một buổi sáng nọ, có người hút pipette đến sai vạch.
3. Phòng thí nghiệm đã chuyển đến một căn phòng cạnh một con phố đông xe. Trước đó nó ở trong một tầng hầm yên tĩnh.
4. Chai chất chỉ thị mới đổi màu muộn hơn chai cũ một chút.
:::

## Hai ý cùng một lúc

::: exercise exr:qua-third-sample {level=2 kind=data}
Một mẫu khác của cuộc so sánh, S38:3, cho các kết quả sau đây tính bằng µmol/L, theo thứ tự của bảng trong @sec:qua-nine-question [@duewer2014]: 30,2; 35,5; 31,1; 29,4; 38,3; 37,3; 31,2; 30,1; 28,3. Với S38:4 thì bạn đã có hình (@fig:qua-nine).

1. Tìm trung vị, trung bình và độ lệch chuẩn, bằng µmol/L và bằng phần trăm.
2. Bỏ MI và MJ ra. Trung vị và trung bình thay đổi bao nhiêu?
3. Đó có phải là một lí do tốt để loại MI và MJ khỏi báo cáo không?
4. Mẫu này nằm giữa hai mẫu kiểm soát. Hãy hiệu chỉnh MI bằng $a$ và $b$ của nó trong @sec:qua-nine-compare. Nó đến gần trung vị đến đâu?
:::

::: figure fig:qua-lie {fig=a1-14-problem-lie-fourteen width=1}
Dùng cho @exr:qua-find-the-lie. Một biểu đồ từ một báo cáo, với ghi chú bên dưới. Các con số do chúng tôi đặt ra.
:::

::: exercise exr:qua-find-the-lie {level=2 kind=data}
Một phòng thí nghiệm cho bạn xem @fig:qua-lie và viết: "Cả hai mươi điểm đều nằm trong ba độ lệch chuẩn. Phương pháp được kiểm soát suốt cả tháng." Các điểm là, tính bằng mg/L: 10,02; 9,97; 10,05; 9,96; 10,00; 10,04; 9,95; 10,01; 9,98; 10,06; 9,94; 10,02; 10,19; 10,23; 10,17; 10,25; 10,20; 10,16; 10,22; 10,18.

1. Tính đường giữa và các giới hạn từ cả hai mươi điểm. Câu ấy có đúng không?
2. Tính chúng chỉ từ mười hai điểm đầu. Bây giờ bạn thấy gì?
3. Phán xét báo cáo. Nó đã phá quy tắc nào của chương này? Có con số nào trong đó sai không?
4. Viết câu mà lẽ ra báo cáo phải có.
:::

::: exercise exr:qua-mending-costs {level=2 kind=computation}
Hai mẫu kiểm soát chứa 15,4 và 46,2 µmol/L. Một phòng thí nghiệm không bị nghiêng và không bị dịch tìm được 57,0 cho một mẫu. Mỗi kết quả đơn lẻ, của mẫu kiểm soát hay của mẫu, phân tán với cùng một $s$.

1. Một phòng thí nghiệm thứ hai tìm được 17,4 và 51,3 cho hai mẫu kiểm soát và 63,2 cho mẫu. Hãy hiệu chỉnh kết quả của nó.
2. Nếu một trong hai kết quả của mẫu kiểm soát quá cao một lượng nhỏ $d$ thì kết quả đã hiệu chỉnh của mẫu ở 57,0 xê dịch $+0{,}35\,d$ với mẫu kiểm soát thấp và $-1{,}35\,d$ với mẫu kiểm soát cao. Hãy giải thích hai con số này bằng một hình vẽ của đường thẳng. (Gợi ý: 57,0 vượt quá 46,2 bao xa, so với khoảng cách giữa hai mẫu kiểm soát?)
3. Các sai lệch độc lập với nhau, và mẫu có $s$ của riêng nó. Độ phân tán của kết quả đã hiệu chỉnh lớn bao nhiêu?
4. Một mẫu nên nằm ở đâu, giữa hai mẫu kiểm soát hay bên ngoài chúng, để sự hiệu chỉnh tốn ít nhất?
:::

::: exercise exr:qua-draw-the-story {level=2 kind=context views=true}
Một phòng thí nghiệm đo chloride với một mẫu kiểm soát 50,0 mg/L và $s = 0{,}3$. Đây là mùa xuân của nó. *Tháng 3, ngày 1 đến 20: yên ổn. Ngày 21: một cái bình có thể tích sai, đã tìm ra và ghi lại. Ngày 22 đến 40: yên ổn. Đến ngày 41 chai mẫu kiểm soát đã hết, và người ta mở một chai mới từ một đợt đóng chai khác; nó chứa 50,4. Từ ngày 60 trở đi, nút của chai này không đóng kín, và mỗi ngày nó mất 0,1 phần trăm nước. Đến ngày 75 thì có người nhận ra.*

1. Vẽ biểu đồ của 80 ngày, với đường giữa và các giới hạn.
2. Vào ngày nào thì một điểm nằm ngoài giới hạn trở nên dễ xảy ra hơn là không xảy ra?
3. Hãy nói bằng một câu các phân tử trong cái chai cuối cùng làm gì, và bằng một câu biểu đồ cho thấy gì. Vì sao biểu đồ đi lên dù không có gì được thêm vào?
:::

::: figure fig:qua-new-bottle {fig=a1-14-problem-new-bottle width=1}
Dùng cho @exr:qua-new-bottle. Một mẫu kiểm soát có 50,0 mg/L chloride trong 24 ngày, với các giới hạn lấy từ mười ngày đầu. Các con số do chúng tôi đặt ra.
:::

::: exercise exr:qua-new-bottle {level=2 kind=data}
Các điểm của @fig:qua-new-bottle là 50,2; 49,7; 50,4; 49,9; 50,1; 49,5; 50,3; 49,8; 50,0; 50,5; 49,6; 50,0 và sau đó là 51,2; 50,8; 51,5; 50,9; 51,0; 51,6; 50,7; 51,3; 51,1; 50,6; 51,4; 51,1 mg/L.

1. Có chuyện xảy ra vào ngày nào, và đó là tín hiệu nào?
2. Tính hai trung bình và độ không đảm bảo đo chuẩn của chúng. Bước nhảy lớn bao nhiêu, và nó chắc chắn đến đâu?
3. Cuốn sổ nói rằng vào ngày 13 có một chai chất chuẩn mới được mở. Nếu nhãn của chai *cũ* đúng thì chai mới sai ở chỗ nào? Hãy nghĩ đến một phép chuẩn độ.
4. Có chắc chắn chai mới là chai sai không? Hãy lập kế hoạch cho một phép đo quyết định được điều đó.
:::

::: exercise exr:qua-good-for-whom {level=2 kind=context}
Một mỏ đo đồng bằng một phương pháp có độ phân tán 11 phần trăm. Các con số của mỏ này do chúng tôi đặt ra.

1. Đá được chở đến nhà máy nghiền khi nó có hơn 4,0 g đồng trong một kilôgam, và ra bãi thải khi nó có ít hơn. Phương pháp tìm được 1,0 g trong một xe và 3,8 g trong xe tiếp theo. Bạn có cho cả hai xe ra bãi thải không?
2. Nhà máy bán một thứ bột có 250 g đồng trong một kilôgam, và người mua chấp nhận từ 245 đến 255 g. Có người muốn kiểm tra nó bằng phương pháp này. Bạn nói gì?
3. Bao nhiêu lần lặp lại sẽ đưa độ phân tán của trung bình xuống 1 phần trăm? Sau tất cả những lần ấy, sai lệch nào vẫn còn đó?
4. Cái kèn của Horwitz chờ đợi bao nhiêu với đồng trong thứ bột ấy, và bao nhiêu với một phần khối lượng $10^{-8}$? (@eq:man-horwitz)
:::

## Cho một buổi tối dài

::: exercise exr:qua-memory-derive {level=3 kind=derivation}
Trung bình có trí nhớ là $z_i = \lambda x_i + (1-\lambda) z_{i-1}$, và trong chương này $\lambda = 0{,}2$. Các $x_i$ độc lập với nhau, và mỗi $x_i$ có trung bình $\mu$ và độ lệch chuẩn $s$.

1. Viết $z_i$ thành một tổng của mọi kết quả cũ. $x_{i-k}$ có trọng số nào?
2. Chứng tỏ rằng mọi trọng số của một quá khứ vô tận cộng lại bằng 1.
3. Hãy suy ra rằng sau một thời gian dài, phương sai của $z$ là $s^2\,\lambda/(2-\lambda)$. Với $\lambda = 0{,}2$ nó bằng bao nhiêu?
4. Vào ngày đầu tiên, khi $z_0$ được cố định, phương sai lớn bao nhiêu? Điều này có nghĩa gì với những giới hạn giống nhau cho mọi ngày?
5. Điều gì xảy ra khi $\lambda = 1$ và khi $\lambda$ gần 0? Bạn sẽ chọn giá trị nào cho một bước nhảy nhanh, và giá trị nào cho một sự trôi chậm?
:::

::: exercise exr:qua-days-to-the-alarm {level=3 kind=derivation}
Mỗi ngày một điểm nằm ngoài với xác suất $p$, và các ngày không phụ thuộc vào nhau.

1. Xác suất để báo động đầu tiên đến vào ngày $n$ là bao nhiêu?
2. Hãy suy ra rằng ngày trung bình của báo động đầu tiên là $1/p$.
3. Dùng nó cho một phương pháp đang yên ổn, và cho những độ dịch bằng một và bằng hai độ lệch chuẩn.
4. Đến ngày nào thì một nửa số phòng thí nghiệm bị dịch một độ lệch chuẩn đã có báo động? Vì sao ngày này sớm hơn ngày trung bình?
:::

::: exercise exr:qua-bottles-a-year {level=3 kind=estimation}
Phòng thí nghiệm của một thị trấn nhỏ dùng bao nhiêu mẫu kiểm soát trong một năm? Nó kiểm tra nước uống, vài loại thực phẩm, và nước của bể bơi. Hãy đoán từng con số bạn cần, và nói bạn chắc về nó đến đâu. Rồi tìm xem cái can của @sec:qua-control-sample phải lớn bao nhiêu. Các mẫu kiểm soát chiếm phần nào trong mọi phép đo của phòng thí nghiệm?
:::

::: exercise exr:qua-plan-for-a-well {level=3 kind=context}
Gia đình trong @sec:qua-one-page nhờ xem lại lần thứ hai sau một tuần mưa. Hãy viết kế hoạch của phép phân tích trên một trang. Đây là một kế hoạch trên giấy: không ai phải lấy mẫu nào.

1. Điền đủ cả bảy động từ. Với mỗi động từ, hãy viết người ta làm gì và làm sao bạn biết là việc ấy đã thành công.
2. Bạn có một phương pháp với độ không đảm bảo đo chuẩn 2 mg/L. Một kết quả đơn lẻ phải nằm dưới 50 mg/L bao xa để bạn được nói "dưới giới hạn" mà chỉ sai không quá một trong hai mươi trường hợp ở ngay giới hạn? (Một phần hai mươi của cái chuông nằm thấp hơn chỗ giữa quá $1{,}64\,s$.)
3. Bạn có tiền cho bốn phép đo. Bạn đo một chai bốn lần, hay bốn chai của bốn ngày? Mỗi kế hoạch trả lời câu hỏi nào?
4. Viết ba câu cho trường hợp kết quả là 48 mg/L.
:::

::: exercise exr:qua-last-digit {level=3 kind=data views=true}
Một cái cân hiện từng bước 0,1 g. Một hòn đá được cân trong mười buổi sáng, và lần nào cân cũng hiện 50,2 g. Đến buổi sáng thứ mười một nó hiện 50,3 g.

1. Tính $s$ và các giới hạn từ mười buổi sáng ấy. Vào ngày 11 biểu đồ nói gì?
2. Độ phân tán thật của cái cân là 0,02 g. Hãy vẽ hai hàng điểm, hàng này dưới hàng kia: cái cân cảm thấy gì, và nó hiện gì. Giá trị thật phải nằm ở đâu để màn hình không đổi suốt mười ngày rồi sau đó lại đổi?
3. Độ dịch lớn nhất có thể ẩn trong màn hình này là bao nhiêu? Độ dịch nhỏ nhất có thể làm nó thay đổi là bao nhiêu?
4. Một người bạn nói: "Hãy cân hòn đá cùng với một cái cốc mà mỗi ngày bạn nhỏ vào từng giọt, và ghi lại màn hình nhảy ở giọt thứ mấy." Vì sao khi ấy cái cân này thấy được những lượng nhỏ hơn 0,1 g nhiều?
:::

::: exercise exr:qua-house-and-street {level=3 kind=context}
Một phòng thí nghiệm đã giữ một biểu đồ kiểm soát hoàn hảo suốt năm năm. Trong cuộc so sánh đầu tiên với những phòng khác, nó cao hơn 15 phần trăm.

1. Giải thích vì sao không quy tắc nào của biểu đồ có thể tìm ra điều này.
2. Kể ba nguyên nhân có mặt ngay từ ngày đầu tiên.
3. Giả sử mọi phòng thí nghiệm của cuộc so sánh dùng cùng một bộ kit của cùng một nhà sản xuất. Khi ấy cuộc so sánh không tìm ra điều gì? Cái gì sẽ tìm ra nó?
4. Phòng thí nghiệm MJ quá cao khoảng chín đơn vị trong mọi mẫu. Trên dải bảy động từ, bạn sẽ nhìn vào chỗ nào trước?
:::
