---
title: Chất khí cứ mỗi phút còn một nửa
source: content/F1-mathematics-for-chemists/02-powers-and-logarithms/06-the-gas-that-halves.md
source_hash: 3f80b1c2
translator: agent:vi-2026-12
reviewed_by: ""
---

**Bài thực hành trên giấy.** Bạn cần bảng số trong mục này, giấy kẻ ô và một máy tính bỏ túi, hoặc một bảng tính trên máy tính. Các con số lấy từ một bản in lại của bài báo trên mạng, và chưa ai so chúng với trang in năm 1900.

## Câu hỏi

Thorium oxide là một chất bột trắng, và nó phóng xạ. Năm 1899 Ernest Rutherford đo bức xạ của nó, và các con số không chịu đứng yên. Chỉ cần có người mở một cánh cửa ở đầu kia căn phòng là đủ [@rutherford1900]. Có cái gì đó rời khỏi chất bột và trôi đi theo không khí. Ông gọi nó là xạ khí. Ngày nay ta biết đó là một chất khí, radon-220.

@fig:lgs-emanation-setup cho thấy ông theo dõi nó như thế nào. Một luồng không khí chậm đưa xạ khí vào một ống trụ kim loại. Bức xạ của nó làm cho không khí trong đó dẫn điện, nên một dòng điện nhỏ chạy được đến cái que ở giữa. Sau vài phút dòng điện ổn định. Khi ấy ông cho không khí dừng lại. Không có gì mới đi vào nữa, và phần đang có thì phân rã. Ông đọc dòng điện hết lần này đến lần khác, và ghi nó bằng một phần của dòng điện ổn định lúc trước.

::: figure fig:lgs-emanation-setup {fig=f1-02-emanation-setup width=1}
Thí nghiệm năm 1900, vẽ theo lời của bài báo và không theo đúng tỉ lệ. Hộp giấy giữ chất bột lại và để chất khí đi qua. Dòng điện giữa ống trụ và que cho biết còn lại bao nhiêu chất khí.
:::

Chu kì bán rã của chất khí này là bao nhiêu? Các bảng ngày nay cho 55,8 s, với độ không đảm bảo 0,3 s [@lnhb]. Tám điểm kia có khớp với con số ấy không? Nếu không, đó là do các điểm phân tán, hay do một ảnh hưởng chung cho mọi điểm?

::: lab lab:lgs-emanation (Xạ khí năm 1900) {kind=data data=rutherford-1900}

Đây là công việc chỉ với các con số. Thorium oxide và chất khí của nó là chất phóng xạ, và không phần nào của thí nghiệm này được làm ở nhà.

| Thời gian, s | 0 | 28 | 62 | 118 | 155 | 210 | 272 | 360 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Dòng điện | 1 | 0,69 | 0,51 | 0,23 | 0,14 | 0,067 | 0,041 | 0,018 |

@fig:lgs-emanation-1900 vẽ bảng này thành hình.

::: figure fig:lgs-emanation-1900 {fig=f1-02-emanation-1900 width=1 interactive=emanation-1900}
Tám điểm của năm 1900 trên hai tờ giấy, với một phỏng đoán đầu tiên là chu kì bán rã 50 s. Phỏng đoán ấy đi xuống quá nhanh. Trên trang web bạn có thể thay đổi nó.
:::

**Việc của bạn.**

1. **Phỏng đoán.** Hãy vẽ các điểm lên giấy thường. Đọc thời điểm dòng điện còn một nửa, và thời điểm nó còn một phần tư. Chu kì bán rã đầu tiên của bạn là bao nhiêu?
2. **Tờ giấy kia.** Hãy tính $\ln$ của mỗi dòng điện, rồi vẽ theo thời gian. Đặt một cây thước dọc theo các điểm. Phần dư làm thành hình vòm, hay các điểm nhảy lên nhảy xuống?
3. **Hai điểm.** Chỉ lấy điểm đầu và điểm cuối, rồi tính chu kì bán rã từ chúng.
4. **Mọi điểm.** Hãy tìm đường thẳng tốt nhất và lấy $k$ cùng độ không đảm bảo của nó. Đổi ra chu kì bán rã. Độ không đảm bảo tương đối của chu kì bán rã bằng độ không đảm bảo tương đối của $k$.
5. **Kết quả vững đến đâu?** Hãy tính lại mà không dùng hai điểm cuối. Chu kì bán rã xê dịch bao nhiêu?
6. **Một phần nền không phân rã.** Giả sử dụng cụ luôn chỉ một dòng điện nhỏ 0,006, kể cả khi không có chất khí. Hãy trừ 0,006 khỏi mỗi số đo rồi tính lại.
7. **Kết luận của bạn.** Chu kì bán rã của bạn cách 55,8 s bao nhiêu lần độ không đảm bảo? Đó có phải là do phân tán không?

:::

## Những công thức bạn cần

Với $n$ điểm $(x_i, y_i)$ có các giá trị trung bình $\bar{x}$ và $\bar{y}$, đường thẳng tốt nhất có độ dốc

$$ m = \frac{\sum_i (x_i - \bar{x})(y_i - \bar{y})}{\sum_i (x_i - \bar{x})^2}. $$ {#eq:lgs-lab-slope}

Các phần dư $d_i$ là phần còn lại của các điểm khi trừ đi đường thẳng. Chúng cho độ không đảm bảo của độ dốc:

<!-- chb:allow U003 the points are written as pure numbers, as in the formula before -->
$$ u(m) = \sqrt{\frac{1}{n-2}\,\frac{\sum_i d_i^2}{\sum_i (x_i - \bar{x})^2}}. $$ {#eq:lgs-lab-slope-error}

Bảng tính trên máy tính có cả hai trong hàm LINEST. Độ không đảm bảo này chỉ tính đến sự phân tán của các điểm, không tính đến điều gì khác.

## So sánh

Hãy tự làm trước đã. Chúng tôi tìm được những con số sau.

- **Phỏng đoán.** Dòng điện gần bằng một nửa ở 62 s, và đi qua một phần tư trước 118 s. Vậy chu kì bán rã khoảng một phút. Bài báo cũng nói như thế.
- **Tờ giấy kia.** Các logarit là 0; $-0{,}37$; $-0{,}67$; $-1{,}47$; $-1{,}97$; $-2{,}70$; $-3{,}19$ và $-4{,}02$. Chúng đi xuống dọc theo một đường thẳng (@fig:lgs-emanation-line). Phần dư lớn nhất đến 0,2. Đó là 20 % của số đo, hơn mười lần so với phần dư ta thấy ở nước. Và chúng không nhảy lên nhảy xuống. Ba phần dư đầu dương, bốn phần dư tiếp theo âm, phần dư cuối lại dương. Vậy có thể các điểm nằm trên một đường hơi cong lên.
- **Hai điểm.** Chúng cho 62,1 s.
- **Mọi điểm.** $k = \qty{0.01145}{1/s}$ với độ không đảm bảo 0,00042, tức là 3,7 %. Chu kì bán rã là 60,6 s, với độ không đảm bảo 2,2 s.
- *Khi bỏ hai điểm cuối*, chu kì bán rã là 53,8 s, với độ không đảm bảo 1,3 s. Nó đã xê dịch gấp ba lần mức mà lần tính đầu cho phép. Các điểm thấp nói to quá.
- *Với dòng điện nền 0,006*, nó là 55,8 s, đúng giá trị ngày nay.

::: figure fig:lgs-emanation-line {fig=f1-02-emanation-line width=1}
Logarit của tám dòng điện với đường thẳng tốt nhất, ứng với chu kì bán rã 60,6 s. Đường nét đứt ứng với chu kì bán rã ngày nay, 55,8 s, và bắt đầu ở điểm đầu tiên. Ở dưới là phần còn lại của các điểm khi trừ đi đường thẳng tốt nhất.
:::

**Vậy có phải là do phân tán không?** Chênh lệch là 4,8 s, khoảng hai lần độ không đảm bảo. Với tám điểm, sự ngẫu nhiên cho một chênh lệch cỡ ấy khoảng một lần trong 13 thí nghiệm. Như vậy là hiếm, nhưng chưa đủ hiếm để chắc chắn.

Cũng có thể có một ảnh hưởng chung. Nhưng không phải ảnh hưởng nào cũng hợp. Hãy nghĩ kĩ xem mỗi điều sau làm gì với đường thẳng:

| Ảnh hưởng lên mọi điểm | Đường thẳng ra sao | Chu kì bán rã |
| --- | --- | --- |
| Lần nào ông cũng bấm đồng hồ chậm 3 s như nhau | Dịch sang một bên | Không đổi |
| Dụng cụ chỉ cao hơn 10 % | Dịch lên trên | Không đổi |
| Một phần chất khí thoát ra qua các lỗ | Dốc hơn | Quá ngắn |
| Một dòng điện nền không phân rã | Cong đi, và phần cuối được nâng lên | Quá dài |

Chỉ hàng cuối cho kết quả lệch đúng chiều. Có thể đã có một dòng điện nền như thế không? Bài báo nói rằng trước khi chất khí đến, kim không nhúc nhích. Nhưng ở trang cuối, Rutherford báo một điều mới. Xạ khí làm cho các vật quanh nó trở nên phóng xạ, và điều đó kéo dài nhiều ngày. Có thể thành ống trụ của ông đã là một vật như thế.

Và chẳng phải phần nền 0,006 đã cho đúng 55,8 s hay sao? Hãy cẩn thận ở đây. Chính ta *chọn* 0,006 để được như vậy. Với 0,009 các điểm còn nằm gần một đường thẳng hơn nữa, và khi đó chu kì bán rã là 53 s. Một con số mà bạn chọn để được một đáp án thì không chứng minh cho đáp án ấy. Tám điểm này không phân xử được. Chỉ cần thêm một số đo là có thể: dòng điện trong chính ống trụ ấy sau khi đã thổi hết chất khí ra.

## Thay đổi một điều

- Lần lượt bỏ đi từng điểm. Điểm nào làm chu kì bán rã xê dịch nhiều nhất?
- Chỉ tính với năm điểm đầu. Bây giờ độ không đảm bảo lớn bao nhiêu, và vì sao?
- Trong hình trên trang web, hãy tìm cặp chu kì bán rã và dòng điện nền làm cho các điểm gần đường thẳng nhất. Có một cặp tốt nhất, hay cả một thung lũng gồm những cặp gần như tốt ngang nhau?
