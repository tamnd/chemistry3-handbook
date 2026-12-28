---
title: Những chớp sáng trong bóng tối
source: content/P6-statistical-thermodynamics/01-why-do-big-numbers-behave/07-flashes-in-the-dark.md
source_hash: 28f40523
translator: agent:vi-2026-12
reviewed_by: ""
---

Các mảnh giấy là do ta làm ra cho chương này. Nguyên tử thì không. Năm 1910, Ernest Rutherford và Hans Geiger đếm những chớp sáng trên một màn nhỏ, mỗi chớp là một hạt từ một nguồn yếu. Họ muốn biết các nguyên tử phân rã có phải chỉ do ngẫu nhiên hay không [@rutherford1910]. Tập F1 kể chuyện ấy và có bảng của họ (@xp:cha-rutherford-geiger). Bây giờ bạn hỏi bảng ấy một câu sắc hơn.

::: lab lab:thr-flashes (Có phải chỉ là ngẫu nhiên?) {kind=data data=F1/rutherford-geiger-1910}

**Bài thực hành trên giấy.** Mọi việc ở đây chỉ làm với các con số. Không có nguồn nào, và cũng không cần nguồn nào.

Nếu một chớp sáng đến hoàn toàn ngẫu nhiên thì số đếm phân tán rộng bao nhiêu? Có rất nhiều nguyên tử, và mỗi nguyên tử chỉ có một xác suất bé tí để phân rã trong vài giây tới. F1 đã tìm ra quy tắc cho trường hợp này (@der:cha-rare): phương sai, tức là bình phương của độ phân tán, bằng trung bình. Vậy chỉ một con số là đủ để kiểm tra ý ấy:
$$ \text{tỉ số} = \frac{\text{phương sai của các số đếm}}{\text{trung bình của các số đếm}}. $$

Ngẫu nhiên thuần tuý thì cho 1. Nếu các nguyên tử lần lượt đến phiên, như người ta xếp hàng ở quầy, thì các số đếm sẽ quá đều, và tỉ số sẽ nhỏ hơn 1. Nếu một nguyên tử kích được các nguyên tử bên cạnh, thì các chớp sáng sẽ đến từng loạt, và tỉ số sẽ lớn hơn 1.

**Các con số.** Trong 2608 khoảng, mỗi khoảng 7,5 giây, họ đếm được 10 097 chớp sáng. Bài báo đưa bảng ra thành bốn phần, ứng với bốn đoạn băng giấy.

| Phần | Số khoảng | Số chớp sáng | Trung bình | Phương sai | Tỉ số |
| ---- | --------: | ------: | ---: | -------: | ----: |
| 1 | 792 | 3179 | 4,014 | 3,794 | |
| 2 | 596 | 2334 | 3,916 | 3,778 | |
| 3 | 632 | 2373 | 3,755 | 3,676 | |
| 4 | 588 | 2211 | 3,760 | 3,441 | |
| Tất cả | 2608 | 10 097 | 3,872 | 3,695 | |

**Việc của bạn.**

1. Tính năm tỉ số.
2. Một tỉ số tính từ ít khoảng thì tự nó đã lệch. Với $n$ khoảng, nó lệch chừng $\sqrt{2/n}$ (cùng một lí do như ở @der:sca-s-of-s). Hãy tính con số này cho từng phần và cho tất cả.
3. Vẽ các tỉ số thành chấm, và vẽ một vạch dài một độ phân tán về mỗi phía. Bao nhiêu vạch chạm vào mức 1?
4. Có dấu hiệu nào cho thấy các nguyên tử lần lượt đến phiên, hay chúng kích lẫn nhau không?

:::

Hãy làm rồi mới đọc tiếp. @fig:thr-flashes-ratio có hình vẽ.

::: figure fig:thr-flashes-ratio {fig=p6-01-flashes-ratio width=1}
Phương sai chia cho trung bình, cho bốn phần và cho tất cả các khoảng. Chấm: tính từ các số đếm năm 1910. Vạch: một độ phân tán, $\sqrt{2/n}$, về mỗi phía. Mức 1 là ngẫu nhiên thuần tuý. Số liệu: Rutherford và Geiger 1910, chúng tôi tính.
:::

::: example ex:thr-flashes (Cả 2608 khoảng)
Trung bình là $m = 10\,097/2608 = \qty{3.872}{}$, và phương sai là $\sigma^2 = \qty{3.695}{}$. Vậy tỉ số là
$$ \frac{\sigma^2}{m} = \qty{0.954}{}, $$
và với $n = \qty{2608}{}$ khoảng thì nó có thể lệch chừng
$$ \sqrt{\frac{2}{n}} = \qty{0.028}{}. $$
Khoảng cách đến 1 là 0,046, tức là 1,7 độ phân tán. Do ngẫu nhiên, một độ lệch cỡ ấy trở lên xảy ra khoảng một lần trong mười lần.

*Nhìn lại.* Cả năm tỉ số đều hơi thấp hơn 1. Trong năm vạch, chỉ hai vạch chạm đến mức 1, là vạch của phần 2 và phần 3. Bốn phần độc lập với nhau, và với ngẫu nhiên thuần tuý thì cứ 16 lần có một lần cả bốn cùng rơi về phía thấp. Đó là một dấu hiệu, chưa phải một chứng minh. Có một lí do tẻ nhạt cho dấu hiệu như thế: hai chớp sáng đến gần như cùng một lúc thì trông như một, nên những số đếm lớn nhất bị cắt bớt một chút. Chính các tác giả cũng nói đến những chớp sáng mà mắt có thể bỏ sót.
:::

Bài kiểm tra này đã cho thấy điều gì? Không phải là các nguyên tử tuân theo một định luật về số lớn. Chúng chẳng có định luật nào như thế để tuân theo. Nó cho thấy không có chuyện gì khác xảy ra: không đến phiên, không từng loạt, và không trí nhớ. Mà nó làm được điều đó với những số đếm vào khoảng bốn, trong khi không ai đoán trước được một khoảng riêng lẻ nào.

Ngày nay nhà hoá học cũng đếm như thế. Máy dò tia X đếm các xung, và căn của số đếm là sai số trung thực của nó. Nếu tỉ số giữa phương sai và trung bình lớn hơn 1 rất nhiều, hãy tìm lỗi của dụng cụ trước khi đi tìm định luật mới cho nguyên tử.
