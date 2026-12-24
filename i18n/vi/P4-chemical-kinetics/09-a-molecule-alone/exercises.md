---
title: Bài tập
source: content/P4-chemical-kinetics/09-a-molecule-alone/exercises.md
source_hash: 557760d0
translator: agent:vi-2026-12
reviewed_by: ""
---

Một sao là bước đầu tiên. Hai sao cần hai ý, hoặc một đồ thị. Ba sao có thể mất cả một buổi tối, và bài nào trong số đó cũng có gợi ý trong phần lời giải. Hãy đoán đáp án trước khi tính, và viết điều bạn đoán ra. Những con số không ghi nguồn là tự đặt ra. Nếu đề không cho nhiệt độ thì lấy 25 °C. Khi ấy $p = \qty{1000}{Pa}$ là $\qty{4.03e-4}{mol/L}$.

## Những bước đầu tiên

::: exercise exr:alo-both-limits {level=1 kind=computation}
Một chất khí vỡ ra với $k_\infty = \qty{4.0}{1/s}$ và $k_0 = \qty{800}{L/(mol s)}$. Hãy dùng định luật Lindemann.

- *(a)* Điểm giữa ở đâu, tính theo nồng độ và theo áp suất?
- *(b)* Tìm $k$ ở $10^{-5}$; ở $5 \times 10^{-3}$ và ở 1 mol/L. Trong ba giá trị ấy, bạn viết ra được giá trị nào mà không cần định luật?
:::

::: exercise exr:alo-which-partner {level=1 kind=context views=true}
Một bình chứa 1 Pa khí A, rất sâu trong vùng loãng. Người ta làm bốn việc, việc nào cũng bắt đầu từ cái bình này:

- *(a)* Cho 200 Pa argon vào.
- *(b)* Nén khí vào một nửa không gian.
- *(c)* Sơn đen thành bình, ở cùng nhiệt độ.
- *(d)* Trước hết cho $10^7$ Pa nitơ vào, đủ để đến phần nằm ngang của đường cong. Rồi cho chừng ấy helium vào.

Với mỗi trường hợp, hãy vẽ một hình về chất khí với vài cú va. Rồi đánh dấu thay đổi ấy bằng một mũi tên trên một bản chép của @fig:alo-two-limits. Hãy nói điều gì xảy ra với hằng số của A trong câu (d) khi helium vào.
:::

::: exercise exr:alo-order-two-pressures {level=1 kind=computation}
@fig:alo-problem-low-pressure-order cho thấy hằng số của một chất khí tự đặt ra ở sáu áp suất. Các con số là $2{,}2 \times 10^{-4}$; $4{,}2 \times 10^{-4}$; $8{,}1 \times 10^{-4}$ và $1{,}52 \times 10^{-3}$ mỗi giây ở 10, 20, 40 và 80 Pa, rồi 0,036 và 0,047 ở $10^4$ và $2 \times 10^4$ Pa.

- *(a)* Tìm bậc ở giữa 10 và 20 Pa, ở giữa 40 và 80 Pa, và ở giữa hai điểm cuối.
- *(b)* Trong mỗi trường hợp, bạn đang đứng ở đâu trên đường cong?
- *(c)* Một người bạn chỉ đo hai điểm cuối và nói "bậc 1,4, vậy phải có một cơ chế phức tạp". Bạn trả lời thế nào?
:::

::: figure fig:alo-problem-low-pressure-order {fig=p4-09-problem-low-pressure-order width=0.97}
Dành cho @exr:alo-order-two-pressures. Hằng số của một chất khí tự đặt ra ở sáu áp suất.
:::

::: exercise exr:alo-hundred-pascal {level=1 kind=estimation}
Trong phòng bạn, một phân tử bị va $7 \times 10^9$ lần trong một giây.

- *(a)* Thời gian giữa hai cú va ở 100 Pa là bao lâu? Còn ở $10^6$ Pa?
- *(b)* Một phân tử $\ce{N2O5}$ nóng cần khoảng 20 ns để mở ra, và nitơ cần khoảng ba cú va để làm nó nguội. Điều gì xảy ra với phần lớn các phân tử nóng ở 100 Pa, và điều gì ở $10^6$ Pa?
- *(c)* Ở áp suất nào thì ba cú va mất thời gian bằng việc mở ra? Hãy so nó với điểm giữa ở @ex:alo-n2o5.
:::

## Hai ý cùng một lúc

::: exercise exr:alo-foreign-partner {level=2 kind=derivation}
Một bình chứa A và một khí M không phản ứng với gì cả. Cả hai đều cho được năng lượng và đều lấy được năng lượng. A cho với $k_1$ và lấy với $k_{-1}$. M cho với $k_1'$ và lấy với $k_{-1}'$. Một phân tử nóng mở ra với $k_2$.

- *(a)* Hãy viết bản cân đối của $\ce{A^*}$ và tìm hằng số $k$ của A.
- *(b)* Hãy chứng minh rằng cả hai hạt va chạm phải có cùng tỉ số giữa cho và lấy, $k_1/k_{-1} = k_1'/k_{-1}'$. *Gợi ý:* hãy cho khí thật đặc, và nhớ xem một hằng số cân bằng được phép phụ thuộc vào những gì.
- *(c)* Hãy chứng minh rằng trong giới hạn loãng, các món quà cộng lại, như ở @eq:alo-mixture.
- *(d)* Trong giới hạn loãng khi không có M, $[\mathrm{A}]$ theo thời gian có hình dạng nào? Còn khi M nhiều gấp một trăm lần A?
:::

::: exercise exr:alo-tempting-line {level=2 kind=data}
Một chất khí tự đặt ra có các hằng số này.

| $p$, Pa | 200 | 500 | 1000 | 5000 | 20 000 |
| --- | --- | --- | --- | --- | --- |
| $k$, 1/s | 0,0172 | 0,0355 | 0,0571 | 0,137 | 0,249 |

- *(a)* Hãy vẽ $1/k$ theo $1000\ \mathrm{Pa}/p$. Nó có trông như một đường thẳng không?
- *(b)* Hãy lấy từng cặp điểm cạnh nhau, vẽ đường thẳng qua hai điểm, và đọc giới hạn $k_\infty$ mà nó hứa.
- *(c)* Các lời hứa đi theo hướng nào? Bạn có thể nói gì về giới hạn thật mà không phải áy náy?
- *(d)* Hãy so với @fig:alo-line-of-one-over-k. Chỗ cong này có phải là lỗi của phép đo không?
:::

::: exercise exr:alo-three-in-four {level=2 kind=computation views=true}
Ba gói đi lại giữa bốn lò xo.

- *(a)* Hãy vẽ mọi cách chia chúng, bằng chấm và vách như ở @der:alo-springs. Có bao nhiêu cách? Hãy tìm một thứ tự tốt để vẽ, sao cho không sót cách nào.
- *(b)* Trong bao nhiêu cách thì lò xo thứ nhất có ít nhất hai gói? Trong bao nhiêu cách thì nó có cả ba? Hãy so với @eq:alo-portions.
- *(c)* Trong bao nhiêu cách thì có *một lò xo nào đó* có ít nhất hai gói? Vì sao nói chung số này không bằng bốn lần đáp số của câu (b), và vì sao ở đây lại bằng?
- *(d)* Phân tử có thể mở ra ở bất kì lò xo nào trong bốn lò xo. Điều này làm gì với hằng số?
:::

::: exercise exr:alo-atom-and-wall {level=2 kind=estimation}
Có vài nguyên tử oxygen trong $\ce{O2}$ tinh khiết ở 10 Pa và 25 °C. Hằng số cho $\ce{O + O2 + O2 -> O3 + O2}$ là $6{,}1 \times 10^{-34}\ \mathrm{cm^6/s}$ [@atkinson2004, trang 1473].

- *(a)* Một nguyên tử đợi bao lâu cho đến khi bị một $\ce{O2}$ trong khí bắt?
- *(b)* Trong một cái bình cỡ thường, một nguyên tử đi lang thang đến thành bình trong vài miligiây. Nó chạm vào thành bao nhiêu lần trước khi chuyện ở câu (a) xảy ra?
- *(c)* Các nguyên tử có ghép lại ở thành bình. Vì sao thành bình là một hạt thứ ba tốt đến thế?
- *(d)* Một nhà hoá học muốn đo hằng số trong khí ở 10 Pa. Khó ở chỗ nào, và vì sao áp suất lớn hơn thì giúp được?
:::

::: exercise exr:alo-ozone-heights {level=2 kind=context}
Một nguyên tử oxygen trong không khí đợi 14 µs ở mặt đất và 29 ms ở 30 km (@ex:alo-two-atoms). Hằng số là $5{,}8 \times 10^{-34}\,(T/298\ \mathrm{K})^{-2{,}6}\ \mathrm{cm^6/s}$ với không khí làm hạt va chạm. Ở 12 km là 217 K và $1{,}93 \times 10^4$ Pa, còn ở 40 km là 251 K và 278 Pa.

- *(a)* Hãy tính thời gian đợi ở 12 và ở 40 km.
- *(b)* Hãy vẽ bốn thời gian đợi theo độ cao, với các luỹ thừa của mười trên trục thời gian. Hãy đọc thời gian đợi ở 20 km.
- *(c)* Từ 12 đến 40 km, thời gian đợi tăng gần mười nghìn lần. Bao nhiêu trong đó là do áp suất, và bao nhiêu do nhiệt độ?
- *(d)* Sự mở ra của $\ce{N2O5}$ cũng thay đổi theo độ cao (@fig:alo-pressure-slider). Ở đó, cái nào trong hai cái quan trọng hơn, và vì sao ở đây lại là cái kia?
:::

::: exercise exr:alo-helium-added {level=2 kind=computation}
Một bình chứa 10 Pa $\ce{N2O5}$ ở 25 °C. Hãy lấy $k_0 = \qty{76}{L/(mol s)}$ cho nitơ, $k_\infty = \qty{0.070}{1/s}$ và $F_\mathrm{c} = 0{,}35$. $\ce{N2O5}$ tính bằng 5,5 nitơ và helium bằng một nửa nitơ.

- *(a)* Một phân tử đợi bao lâu mới mở ra?
- *(b)* Cho 2000 Pa helium vào. Số món quà tăng 19 lần. Hằng số có tăng 19 lần không? Hãy tính nó.
- *(c)* Còn với 20 000 Pa helium?
- *(d)* Helium làm gì với *cả* quá trình phân huỷ, vốn mất 8 giờ?
:::

## Cho một buổi tối dài

::: exercise exr:alo-never-above {level=3 kind=derivation}
Một chất khí có hai loại phân tử nóng. Loại thứ nhất cho các giới hạn $a_1 = k_{0,1}[\mathrm{M}]$ và $b_1 = k_{\infty,1}$, loại thứ hai cho $a_2$ và $b_2$. Mỗi loại tuân theo định luật Lindemann, $k = ab/(a + b)$.

- *(a)* Hãy chứng minh rằng hằng số của cả hai gộp lại không bao giờ ở trên định luật với các giới hạn $a_1 + a_2$ và $b_1 + b_2$. Hãy tìm hiệu của chúng ở dạng gọn.
- *(b)* Khi nào thì hiệu bằng 0? Hãy nói điều đó bằng lời, về hai cái đồng hồ.
- *(c)* Hãy mở rộng kết quả cho số loại bất kì, mà không tính lại từ đầu.
- *(d)* Hãy kiểm tra công thức của bạn với bảng ở @sec:alo-lower-and-wider.
:::

::: exercise exr:alo-many-portions {level=3 kind=derivation}
Hãy so phần chính xác của @eq:alo-portions với giới hạn của nó, $(1 - n/m)^{s-1}$.

- *(a)* Hãy chứng minh rằng phần chính xác luôn lớn hơn giới hạn.
- *(b)* Khi có nhiều gói, hãy chứng minh rằng tỉ số của hai số ấy vào khoảng $\exp\left(\frac{s(s-1)}{2}\,\frac{n}{m(m-n)}\right)$.
- *(c)* Cần một nửa số gói, và có sáu lò xo. Phải có bao nhiêu gói để giới hạn đúng đến 10 phần trăm?
- *(d)* Ở nhiệt độ phòng, một lò xo cứng nhận những gói lớn hơn $RT$, và một phân tử nóng giữ có lẽ 30 gói như thế. Giới hạn ấy có phải là một công thức tốt cho một phân tử thật không?
:::

::: exercise exr:alo-centre-and-size {level=3 kind=derivation}
Hãy ước lượng điểm giữa từ hai cái đồng hồ. Cho một phân tử nóng có $E = 1{,}5\,E_0$, và cho mỗi cú va đều làm nó nguội. Mọi cú va gộp lại có $1{,}7 \times 10^{11}$ L/(mol s).

- *(a)* Hãy chứng minh rằng điểm giữa nằm ở $[\mathrm{M}] = \nu(1 - E_0/E)^{s-1}/(1{,}7 \times 10^{11}\ \mathrm{L/(mol\,s)})$. Thêm mỗi lò xo thì nó dịch đi theo thừa số nào?
- *(b)* Một phân tử có $N$ nguyên tử thì có $3N - 6$ kiểu dao động (nếu nó không phải là một hàng thẳng). Hãy tính điểm giữa cho 3, 4 và 5 nguyên tử, với $\nu = 10^{13}$ mỗi giây. Các thời gian đợi cũng có ở @fig:alo-large-molecule-waits.
- *(c)* Hãy so với bảng ở @sec:alo-way-back. Điều gì đúng, và độ dốc sai ở đâu?
- *(d)* Hãy nêu hai lí do vì sao một phân tử thật không giảm ba lần khi thêm mỗi lò xo.
:::

::: exercise exr:alo-five-points {level=3 kind=data}
Năm hằng số của một chất khí tự đặt ra ở 25 °C, mỗi hằng số có sai số đến 5 phần trăm.

| $p$, Pa | 30 | 300 | 3000 | $3 \times 10^4$ | $3 \times 10^5$ |
| --- | --- | --- | --- | --- | --- |
| $k$, 1/s | 0,0097 | 0,074 | 0,37 | 1,08 | 1,55 |

- *(a)* Hãy khớp định luật Lindemann, bằng tay trên giấy có luỹ thừa của mười hoặc bằng một bảng tính. Hãy nhìn khoảng cách từ năm điểm đến đường cong tốt nhất của bạn, cùng với dấu của chúng. Bạn thấy gì?
- *(b)* Bây giờ hãy khớp @eq:alo-broad với $F_\mathrm{c} = 0{,}5$, rồi với 0,4 và 0,3. Trong mỗi trường hợp, $k_0$ và $k_\infty$ là bao nhiêu?
- *(c)* Trong hai giới hạn, bạn biết giới hạn nào rõ hơn, và vì sao?
- *(d)* Bạn được phép đo thêm một điểm. Ở đâu?
:::

::: exercise exr:alo-light-or-hits {level=3 kind=context}
Hãy cho ánh sáng của thành bình một cơ hội thứ hai. Lấy một ngưỡng $E_0$ bất kì, và viết $x = E_0/RT$. Số gói có nhiều hơn $E_0$ đập vào một mét vuông trong một giây vào khoảng
$$ 2\pi c\left(\frac{k_\mathrm{B}T}{hc}\right)^3 (x^2 + 2x + 2)\,\mathrm{e}^{-x}. $$

- *(a)* Một phân tử bắt chúng trên 0,35 nm² từ mọi phía, vậy là nhiều gấp bốn lần một hình vuông cỡ ấy. Hãy so với một giai đoạn có $k = 10^{13}\ \mathrm{s^{-1}}\ \mathrm{e}^{-x}$. Hãy tính tỉ số cho $x = 20$ và cho $x = 42$.
- *(b)* Có ngưỡng nào mà ở đó ánh sáng thắng ở nhiệt độ phòng không?
- *(c)* Trong các quan sát sau, quan sát nào phân biệt được hai ý nghĩ, và quan sát nào không: bậc là một trong khí đặc; hằng số tăng theo nhiệt độ; helium làm một chất khí loãng nhanh hơn; một cái bình có gương ở bên trong cho cùng một hằng số; bậc tăng lên khi hút khí ra?
- *(d)* Ở @ex:alo-light-test, một phân tử $\ce{N2O5}$ bắt được $3 \times 10^{-11}$ gói trong một giây. Nhờ các cú va, nó nhận được $76\ \mathrm{L/(mol\,s)} \times [\mathrm{M}]$ món quà. Ở áp suất nào thì hai số này bằng nhau? Có nơi nào như thế không?
:::
