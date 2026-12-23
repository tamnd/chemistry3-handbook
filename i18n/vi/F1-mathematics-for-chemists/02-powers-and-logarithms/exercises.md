---
title: Bài tập
source: content/F1-mathematics-for-chemists/02-powers-and-logarithms/exercises.md
source_hash: ec82bf87
translator: agent:vi-2026-12
reviewed_by: ""
---

Bài một sao là bước đầu tiên. Bài hai sao cần hai ý, hoặc một đồ thị. Bài ba sao có thể mất cả buổi tối, và bài nào cũng có gợi ý trong phần lời giải. Với nhóm đầu, hãy để máy tính bỏ túi trong ngăn kéo cho đến khi bạn có một phỏng đoán. Chỉ với hai con số, 0,30 cho 2 và 0,48 cho 3, bạn đi được rất xa.

## Những bước đầu

::: exercise exr:lgs-six-bottles {level=1 kind=data views=true}
Sáu cái chai có các nồng độ muối sau đây, tính bằng mol/L: 0,50; \qty{5.0e-3}{}; \qty{2.5e-4}{}; \qty{2.0e-5}{}; \qty{4.0e-8}{} và \qty{3.0e-10}{}. Hãy vẽ một cây thước luỹ thừa của mười từ $10^{-10}$ đến 1, mỗi bước 1 cm, và đánh dấu sáu nồng độ. Mỗi vạch cách đầu trái bao xa? Trên thước của bạn, hai vạch cạnh nhau nào gần nhau nhất? Bây giờ hãy nghĩ đến một cây thước thường dài 10 cm, đầu cuối là 1 mol/L. Trên cây thước ấy sáu vạch nằm ở đâu?
:::

::: exercise exr:lgs-four-logs {level=1 kind=computation}
$\log_{10} 2 = 0{,}301$. Không dùng máy tính bỏ túi, hãy tìm logarit thập phân của 4, của 5 và của 20. Sau đó tìm logarit của 0,002.
:::

::: exercise exr:lgs-falls {level=1 kind=context}
Năm ngoái pH của một cái hồ nhỏ là 6,50, bây giờ là 6,20. Một tờ báo viết: "Hồ đã chua thêm 5 %." Con số 5 % ấy từ đâu ra? Bạn sẽ viết gì thay vào? Hãy viết một câu, và đừng dùng từ logarit.
:::

::: exercise exr:lgs-three-halves {level=1 kind=computation}
Sau ba chu kì bán rã còn lại bao nhiêu phần? Hãy tìm hình ứng với nó trong @fig:lgs-half-lives rồi đếm số chấm. Với radon-222, có chu kì bán rã 3,8232 ngày, đó là bao nhiêu ngày? Trong thời gian ấy đã có bao nhiêu phần *phân rã*?
:::

::: exercise exr:lgs-one-percent {level=1 kind=computation}
Sau bao nhiêu chu kì bán rã thì còn lại 1 %? Trước hết hãy cho biết đáp số phải nằm giữa hai số nguyên nào. Sau đó hãy tính. Với radon-222 thì mất bao lâu?
:::

::: exercise exr:lgs-three-axes {level=1 kind=data}
@fig:lgs-prob-scale có ba trục. Trục nào cũng tự nhận là trục logarit. Một trong ba trục là sai. Đó là trục nào, và làm sao thấy được mà không cần đo?
:::

::: figure fig:lgs-prob-scale {fig=f1-02-prob-scale width=1}
Cho @exr:lgs-three-axes. Ba trục từ 1 đến 100.
:::

::: exercise exr:lgs-dark-glass {level=1 kind=context}
Một miếng kính sẫm màu có độ hấp thụ 2,0. Bao nhiêu phần ánh sáng đi qua? Bạn đặt lên nó một miếng thứ hai có độ hấp thụ 0,30. Bao nhiêu phần đi qua cả hai miếng (@fig:lgs-prob-two-glasses)? Một bạn nói: "Miếng thứ nhất chặn 99 %, vậy thêm một miếng cùng loại sẽ chặn nốt 1 % cuối cùng." Có bao nhiêu ánh sáng đi qua hai miếng kính sẫm có độ hấp thụ 2,0?
:::

::: figure fig:lgs-prob-two-glasses {fig=f1-02-prob-two-glasses width=1}
Cho @exr:lgs-dark-glass. Hai chùm sáng và hai cặp kính.
:::

## Hai ý cùng lúc

::: exercise exr:lgs-thirty {level=2 kind=computation}
Một phản ứng có $\Delta_\mathrm{r}G^\circ = -30{,}0$ kJ/mol ở 25 °C. $K$ bằng bao nhiêu? Mỗi lần gấp mười ứng với \qty{5.708}{kJ/mol}. Giá trị năng lượng của bạn có độ không đảm bảo 1 kJ/mol. Khi đó $K$ có thể lệch bao nhiêu lần?
:::

::: exercise exr:lgs-two-in-one {level=2 kind=data}
Người ta đếm ba mẫu trong 40 giờ. @fig:lgs-prob-paper vẽ số đếm mỗi phút của chúng trên giấy nửa logarit. Mẫu nào là hỗn hợp của hai loại nguyên tử? Làm sao bạn thấy được? Với mẫu ấy, các con số được cho ở đây:

| Thời gian, h | 0 | 1 | 2 | 3 | 4 | 6 | 8 | 10 | 20 | 30 | 40 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Số đếm mỗi phút | 1000 | 733 | 543 | 408 | 312 | 194 | 132 | 99 | 51 | 35 | 25 |

Hãy tìm cả hai chu kì bán rã. Bắt đầu từ phần cuối, nơi chỉ còn lại một loại.
:::

::: figure fig:lgs-prob-paper {fig=f1-02-prob-paper width=1}
Cho @exr:lgs-two-in-one. Số đếm của ba mẫu trên giấy nửa logarit. Các đường cong là do tính ra.
:::

::: exercise exr:lgs-quotient {level=2 kind=derivation}
Giả sử bạn chỉ biết một quy tắc, quy tắc cho tích, @eq:lgs-product. Hãy suy ra từ đó quy tắc cho thương. *Bắt đầu:* viết $a$ thành $b$ nhân với một cái gì đó. Sau đó hãy suy ra $\log_{10}(1/b) = -\log_{10} b$.
:::

::: exercise exr:lgs-three-gauges {level=2 kind=context}
Ba ống đo mưa hứng được những thể tích nước bằng nhau. Các pH là 4,00; 5,00 và 6,00. Có người đổ chung tất cả lại và ghi lên chai "pH 5,00, giá trị trung bình" (@fig:lgs-prob-gauges). Hãy coi mỗi mẫu nước chỉ là một acid mạnh rất loãng. Máy đo pH chỉ bao nhiêu? Trung bình của các pH luôn sai về phía nào? Với ba ống đo như thế nào thì nó đúng?
:::

::: figure fig:lgs-prob-gauges {fig=f1-02-prob-gauges width=1}
Cho @exr:lgs-three-gauges. Nước của ba ống đo được đổ vào một chai. Các chấm đếm ion hydrogen, theo tỉ lệ 100, 10 và 1.
:::

::: exercise exr:lgs-which-power {level=2 kind=data views=true}
Tốc độ $r$ của một phản ứng được đo ở năm nồng độ $c$ của một chất:

| $c$, mmol/L | 10 | 20 | 50 | 100 | 200 |
| --- | --- | --- | --- | --- | --- |
| $r$, mmol/L mỗi giờ | 0,63 | 1,79 | 7,07 | 20,0 | 56,6 |

Định luật là $r = k\,c^n$. @fig:lgs-prob-power vẽ cùng các điểm ấy trên hai tờ giấy. Trên tờ nào bạn đọc được $n$? Hãy tìm nó bằng một cây thước, rồi tính lại từ cột đầu và cột cuối của bảng. Khi nồng độ tăng gấp đôi thì tốc độ thay đổi thế nào?
:::

::: figure fig:lgs-prob-power {fig=f1-02-prob-power width=1}
Cho @exr:lgs-which-power. Năm điểm trên các trục thường và trên các trục chia theo luỹ thừa của mười. Các con số do chúng tôi đặt ra.
:::

::: exercise exr:lgs-best-pair {level=2 kind=estimation}
Đây là một phép tính trên giấy. Một áp kế đọc được áp suất hơi nước chính xác đến 1 %. Bạn muốn tìm nhiệt hoá hơi ở gần 25 °C từ hai nhiệt độ, như trong @ex:lgs-vapour. Một bạn đề nghị dùng 20 và 25 °C. Bạn thì nghĩ đến 20 và 100 °C. Với mỗi cặp, sai số do áp kế gây ra cho kết quả là bao nhiêu? Hai số đo có sai số độc lập với nhau, nên sai số của hiệu hai logarit là $\sqrt{2} \times 0{,}01$. Với áp suất đúng tuyệt đối, hai cặp sẽ cho 44,2 và 42,9 kJ/mol. Bạn chọn cặp nào? Khi nào thì bạn kia đúng?
:::

::: exercise exr:lgs-loud {level=2 kind=context}
Mức của một âm được tính bằng đêxiben. Nó là $10 \log_{10}(I/I_0)$, trong đó $I$ là cường độ của âm và $I_0$ là một giá trị quy chiếu cố định. Gấp mười lần là bao nhiêu đêxiben? Gấp hai lần là bao nhiêu? Một cái máy gây ra 70 dB. Hai máy như thế cùng chạy thì bao nhiêu? Thay đổi pH nào ứng với cùng số lần như 30 dB?
:::

## Những bài dài hơn

::: exercise exr:lgs-no-other-base {level=3 kind=derivation}
@fig:lgs-slope-one vẽ ba cơ số, và chỉ $\mathrm{e}$ có độ dốc 1 ở $x = 0$. Hãy chứng tỏ rằng không cơ số nào khác có được điều đó.

1. Hãy viết $b^x$ thành một luỹ thừa của $\mathrm{e}$, với cơ số dương $b$ bất kì.
2. Hãy dùng @eq:lgs-small-x cho $x$ nhỏ. Độ dốc của $b^x$ ở 0 là bao nhiêu?
3. Với $b$ nào thì nó bằng 1? Với những cơ số nào thì nó âm?
4. Hãy thử kết quả của bạn với các số 0,70 và 1,10 trong bài. $10^x$ có độ dốc bao nhiêu?
:::

::: exercise exr:lgs-background {level=3 kind=data}
Máy đếm vẫn đếm cả khi không có mẫu nào ở gần, vì ở đâu cũng có một ít bức xạ. Đó là phông phóng xạ. Một mẫu cho các số đếm mỗi phút sau đây (@fig:lgs-prob-background):

| Thời gian, min | 0 | 5 | 10 | 15 | 20 | 25 | 30 | 40 | 50 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Số đếm mỗi phút | 840 | 440 | 240 | 140 | 90 | 65 | 52 | 43 | 41 |

1. Trên giấy nửa logarit, đường cong ra sao, và vì sao?
2. Hãy đoán phông từ bảng số. Trừ nó đi, rồi tìm chu kì bán rã.
3. Hãy trừ 30 thay cho giá trị của bạn, rồi trừ 45. Mỗi lần, đồ thị của các logarit cong về phía nào?
4. Từ đó hãy cho biết làm sao tìm được một phông mà chưa ai đo. Làm thế có nguy cơ gì?
:::

::: figure fig:lgs-prob-background {fig=f1-02-prob-background width=1}
Cho @exr:lgs-background. Chín số đếm trên giấy thường và trên giấy nửa logarit. Các con số được tính từ một sự phân rã cộng với một phông không đổi.
:::

::: exercise exr:lgs-hidden-bend {level=3 kind=estimation}
Các phần dư trong @fig:lgs-vapour-residuals làm thành hình vòm, vì các áp suất lấy từ một công thức chính xác. Một áp kế thật thì có sai số. Giả sử áp suất nào cũng có một sai số ngẫu nhiên với cùng số phần trăm. Sai số ấy phải lớn bao nhiêu thì che mất hình vòm? *Một lối vào:* hãy cộng bình phương của sáu phần dư rồi lấy căn bậc hai. Đó là độ lớn của hình vòm. Hãy so nó với sai số của một số đo. Muốn khá chắc chắn là có hình vòm, nó phải lớn gấp ba lần sai số.
:::

::: exercise exr:lgs-other-solvent {level=3 kind=context}
Trong nước ở 25 °C, tích $[\ce{H+}][\ce{OH-}]$ bằng $10^{-14}$, với nồng độ tính bằng mol/L, nên nước tinh khiết có pH 7. Hãy tưởng tượng một dung môi S cũng cho ra ion hydrogen, và trong đó tích của hai loại ion là $10^{-30}$. @fig:lgs-prob-solvent có một cây thước cho mỗi dung môi, và cây thước của S đang chờ các con số.

1. Dung môi tinh khiết có pH bao nhiêu?
2. Từ 1 mol/L của ion này đến 1 mol/L của ion kia, thang đo dài bao nhiêu bước? Nếu mỗi bước là 1 cm thì đó là bao nhiêu xentimét?
3. Một dung dịch trong S có pH 9. Nó có tính acid hay tính base? $[\ce{H+}]$ của nó khác của dung môi tinh khiết bao nhiêu lần?
4. Trong một lít dung môi S tinh khiết có được dù chỉ một ion hydrogen tự do của chính nó không? Có bao nhiêu ion trong một lít?
:::

::: figure fig:lgs-prob-solvent {fig=f1-02-prob-solvent width=1}
Cho @exr:lgs-other-solvent. Thang pH trong nước, và thang trong dung môi S chưa ghi số.
:::
