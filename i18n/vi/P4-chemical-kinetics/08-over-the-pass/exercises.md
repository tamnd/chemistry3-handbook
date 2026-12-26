---
title: Bài tập
source: content/P4-chemical-kinetics/08-over-the-pass/exercises.md
source_hash: 1ba9999b
translator: agent:vi-2026-12
reviewed_by: ""
---

Một sao là bước đầu tiên. Hai sao cần hai ý, hoặc một đồ thị. Ba sao có thể mất cả một buổi tối, và bài nào trong số đó cũng có gợi ý trong phần lời giải. Hãy đoán đáp án trước khi tính, và viết điều bạn đoán ra. Những con số không ghi nguồn là tự đặt ra. Nếu đề không cho nhiệt độ thì lấy 25 °C, với $k_\mathrm{B}T/h = \qty{6.21e12}{1/s}$ và $RT = \qty{2.479}{kJ/mol}$.

## Những bước đầu tiên

::: exercise exr:pas-one-hour {level=1 kind=computation}
Một chất phân huỷ với chu kì bán huỷ một giờ. Con đèo của nó cao bao nhiêu, tính bằng $\Delta G^\ddagger$? Nếu chu kì bán huỷ là mười giờ thì cao bao nhiêu? Hãy làm câu thứ hai mà không tính thêm logarit nào.
:::

::: exercise exr:pas-two-years {level=1 kind=estimation}
Nhãn của một loại thuốc tự đặt ra nói rằng sau hai năm ở 25 °C phải còn ít nhất 90 phần trăm. Thuốc phân huỷ trong một giai đoạn bậc một. Con đèo phải cao ít nhất bao nhiêu? Trước hết hãy nói xem bạn chờ đợi nhiều hơn hay ít hơn 100 kJ/mol.
:::

::: exercise exr:pas-read-a-map {level=1 kind=context views=true}
Dùng tấm bản đồ ở @fig:pas-surface-as-a-map.

- *(a)* Nguyên tử cuối được giữ ở $b$ = 74 pm, và nguyên tử kia đến từ rất xa, vào tới $a$ = 93 pm. Việc này tốn khoảng bao nhiêu năng lượng? Vì sao nó lớn hơn độ cao của con đèo?
- *(b)* Trên bản đồ, những điểm mà cả ba nguyên tử cách nguyên tử bên cạnh một khoảng như nhau nằm ở đâu?
- *(c)* Trên một bản chép của tấm bản đồ, hãy vẽ một phân tử $\ce{H2}$ dao động mạnh trong khi nguyên tử thứ ba ở rất xa. Điểm di chuyển theo hướng nào?
:::

::: exercise exr:pas-four-signs {level=1 kind=context views=true}
Hãy cho dấu của $\Delta S^\ddagger$ và một câu nói lí do. Tất cả đều là những giai đoạn đơn lẻ trong một chất khí.

- *(a)* Hai $\ce{NO2}$ nhập lại thành $\ce{N2O4}$.
- *(b)* $\ce{N2O4}$ vỡ thành hai $\ce{NO2}$.
- *(c)* Một mạch sáu nguyên tử khép thành vòng.
- *(d)* Một đầu của phân tử quay so với đầu kia, và cả hai đầu vẫn ở lại.
:::

::: exercise exr:pas-one-stair {level=1 kind=derivation}
Từ @eq:pas-height, hãy chỉ ra rằng một thừa số mười trong hằng số đáng giá $RT\ln 10$ trong độ cao, và $k_\mathrm{B}T/h$ biến mất. Bậc thang này lớn bao nhiêu ở 0 °C, ở 100 °C và ở 1000 K? Vì sao các vụ nổ, động cơ và ngôi sao ít bận tâm đến vài kJ/mol như thế?
:::

## Hai ý cùng một lúc

::: exercise exr:pas-draw-the-line {level=2 kind=data}
Một giai đoạn của một phân tử có các hằng số sau.

| $T$, K | 280 | 290 | 300 | 310 |
| --- | --- | --- | --- | --- |
| $k$, 1/s | 0,0359 | 0,0950 | 0,248 | 0,585 |

Hãy vẽ đường thẳng Eyring. Đọc $\Delta H^\ddagger$, $\Delta S^\ddagger$ và $\Delta G^\ddagger$ ở 300 K. Con đèo chặt hay lỏng? Hãy cho cả các sai số.
:::

::: exercise exr:pas-both-slopes {level=2 kind=derivation}
Có người vẽ $\ln k$ theo $1/T$, đọc độ dốc, và gọi nó là $-\Delta H^\ddagger/R$.

- *(a)* Ở gần 300 K, sai số trong $\Delta H^\ddagger$ lớn bao nhiêu, và mang dấu gì?
- *(b)* Bây giờ người ấy tính $\Delta S^\ddagger$ từ $\Delta H^\ddagger$ này và từ $\Delta G^\ddagger$ đúng ở 300 K. Hãy chỉ ra rằng entropy sai đúng bằng $R$.
- *(c)* Một đường $\ln k$ theo $1/T$ thẳng hoàn toàn thì không thể cho một đường $\ln(k/T)$ thẳng hoàn toàn. Vì sao không ai để ý?
:::

::: exercise exr:pas-other-factor {level=2 kind=computation}
Hai giai đoạn của một phân tử có cùng năng lượng hoạt hoá, 95 kJ/mol. Giai đoạn thứ nhất có $A = \qty{2e13}{1/s}$ và giai đoạn thứ hai có $A = \qty{5e10}{1/s}$. Hãy tìm cả hai entropy hoạt hoá ở 25 °C và cả hai chu kì bán huỷ. Các độ cao $\Delta G^\ddagger$ hơn kém nhau bao nhiêu? Giai đoạn nào trong hai giai đoạn có thể khép một vòng?
:::

::: exercise exr:pas-from-bar-to-litre {level=2 kind=derivation}
Một cái bảng cho $\Delta G^\ddagger_p$ của một giai đoạn có $m$ hạt tham gia trong một chất khí, với chuẩn 1 bar cho mỗi hạt. Bạn muốn $\Delta G^\ddagger_c$ cho 1 mol/L. Hãy chỉ ra rằng
$$ \Delta G^\ddagger_c = \Delta G^\ddagger_p - (m - 1)\,RT\ln\frac{RT\,c^\circ}{p^\circ}. $$
Ở 25 °C, con số này bằng bao nhiêu với $m$ = 1, 2 và 3? Ở nhiệt độ nào thì không có chút khác nhau nào?
:::

::: exercise exr:pas-how-sure {level=2 kind=data}
Một bài báo có ba hằng số, ở 290, 300 và 310 K. Mỗi hằng số tốt đến 5 phần trăm. Bài báo nói: "$\Delta S^\ddagger = \qty{-12}{J/(K.mol)}$, vậy con đèo chặt."

- *(a)* Hãy tìm sai số chuẩn của entropy này bằng @eq:pas-band.
- *(b)* Bạn sẽ nói gì với các tác giả?
- *(c)* Họ có thể đo thêm một lần nữa. Nên đặt nó ở đâu, và bốn điểm ở 280, 300, 320 và 340 K mang lại gì?
:::

::: exercise exr:pas-warm-and-cold {level=2 kind=context}
Một chất tự đặt ra có $\Delta H^\ddagger = \qty{105}{kJ/mol}$ và $\Delta S^\ddagger = \qty{+20}{J/(K.mol)}$ cho giai đoạn mà nó phân huỷ. Chu kì bán huỷ của nó dài bao nhiêu ở 37 °C, ở 25 °C, và ở 5 °C trong tủ lạnh? $\Delta G^\ddagger$ thay đổi bao nhiêu giữa lúc lạnh nhất và lúc ấm nhất? Vậy điều gì đã làm nên sự khác nhau?
:::

::: exercise exr:pas-rings {level=2 kind=context views=true}
Hai mạch khép thành vòng, một vòng năm nguyên tử và một vòng tám (@fig:pas-problem-ring-closing). Trong mạch của vòng năm, bốn liên kết giữa các nguyên tử của vòng xoay được trước đó và đứng yên ở trên đèo. Trong mạch của vòng tám có bảy liên kết như thế. Tuyển tập năm 1970 nói rằng một chuyển động xoay dừng lại ở trên đèo có thể tốn nhiều nhất khoảng 33 J/(K mol). Các entropy mà nó liệt kê cho những phản ứng khép vòng thuộc một kiểu thì bằng khoảng một nửa số ấy [@benson1970]. Hãy lấy 17 J/(K mol) cho mỗi chuyển động xoay.

- *(a)* Vòng năm khép nhanh hơn bao nhiêu lần, nếu cả hai có cùng $\Delta H^\ddagger$?
- *(b)* Ở 25 °C, đó là bao nhiêu kJ/mol?
- *(c)* Một vòng ba còn mất ít hơn nữa. Vì sao nó không phải là vòng nhanh nhất?
:::

::: figure fig:pas-problem-ring-closing {fig=p4-08-problem-ring-closing width=1}
Dành cho @exr:pas-rings. Hai mạch và hai vòng của chúng, năm và tám nguyên tử. Các liên kết được đánh dấu xoay được trong mạch và đứng yên ở trên đèo.
:::

## Cho một buổi tối dài

::: exercise exr:pas-no-strip {level=3 kind=derivation}
Hãy đếm mà không cần đoạn đường nào.

- *(a)* Các phân tử có động lượng $p$ trên một đường thẳng đi ngang một vạch với tốc độ $p/m$. Có $\mathrm{d}x\,\mathrm{d}p/h$ trạng thái, mỗi trạng thái được lấp với phần $\mathrm{e}^{-p^2/2mk_\mathrm{B}T}$. Hãy viết dòng đi sang phải qua vạch dưới dạng một tích phân theo $p$, và tính nó. Chiều dài đã đi đâu?
- *(b)* Với một con đường mà trên đó ba nguyên tử cùng chuyển động một lúc, $m$ là khối lượng nào? Bạn có cần biết không?
- *(c)* Hãy đặt vạch của bạn lệch một chút so với con đèo, ở chỗ năng lượng thấp hơn một lượng $\Delta$. Bây giờ phép đếm lớn hơn bao nhiêu lần? Tốc độ thật có lớn hơn không? Hãy nói vì sao con đèo là chỗ tốt nhất để đặt vạch, và điều này liên quan gì đến $\kappa$.
:::

::: exercise exr:pas-tie {level=3 kind=data}
Năm hằng số của @lab:pas-eyring-1921, mỗi lần bỏ ra một hằng số, đã cho năm cặp $\Delta H^\ddagger$ và $\Delta S^\ddagger$.

- *(a)* Hãy chỉ ra rằng đường khớp tốt nhất luôn đi qua điểm $(\bar{x}, \bar{y})$. Rồi chỉ ra: nếu nhiễu xoay đường thẳng quanh điểm này thì một thay đổi $\delta H$ đi cùng với $\delta S = \delta H\,\bar{x}$. Độ dốc của $\Delta H^\ddagger$ theo $\Delta S^\ddagger$ bằng bao nhiêu?
- *(b)* Hãy tính $\Delta G^\ddagger$ ở 317,5 K cho năm cặp. Chúng phân tán bao nhiêu?
- *(c)* Một bài báo cho thấy mười hai phản ứng tương tự nhau, tất cả đo giữa 290 và 330 K. $\Delta H^\ddagger$ theo $\Delta S^\ddagger$ cho một đường thẳng có độ dốc 308 K và hệ số tương quan 0,98. Bạn sẽ đòi xem đồ thị nào trước khi tin vào một định luật?
:::

::: exercise exr:pas-heavy-hydrogen {level=3 kind=computation}
Hãy thay cả ba nguyên tử của $\ce{H + H2}$ bằng deuterium, nặng gấp đôi. Mặt thế năng giữ nguyên, vì các electron không bận tâm đến khối lượng của hạt nhân.

- *(a)* Mỗi thừa số của @ex:pas-hydrogen thay đổi thế nào? Mọi tần số giảm theo căn của 2. Số trạng thái xoay tăng theo khối lượng.
- *(b)* Hãy tìm ngưỡng $E_0$ của deuterium từ các con số của @sec:pas-threshold.
- *(c)* Phép đếm cho tỉ số hai hằng số, nhẹ trên nặng, bằng bao nhiêu ở 300 K và ở 1000 K?
- *(d)* Một cái bình cho thấy ở 300 K một tỉ số lớn hơn phép đếm của bạn. Điều này gợi ý gì?
:::

::: exercise exr:pas-a-pass-that-moves {level=3 kind=derivation}
Một liên kết đứt, và năng lượng chỉ tăng: $V(x) = D\,(1 - \mathrm{e}^{-x})$, trong đó $x$ là độ giãn của liên kết, theo một đơn vị nào đó. Trong khi hai nửa đi ra xa nhau, chúng có thêm chỗ. Giả sử entropy tăng theo $S(x) = \sigma x$, với $D = \qty{370}{kJ/mol}$ và $\sigma = \qty{20}{J/(K.mol)}$.

- *(a)* Hãy viết $G(x) = V(x) - TS(x)$ và tìm chỗ $x^\ddagger$ mà nó cao nhất. Trong $V$ có chỗ nào như thế không?
- *(b)* Khi ấm lên, con đèo dời về phía nào?
- *(c)* Hãy chỉ ra rằng $\Delta S^\ddagger = \sigma\ln\frac{D}{T\sigma}$, trước hết từ $S(x^\ddagger)$ và sau đó từ $-\mathrm{d}\Delta G^\ddagger/\mathrm{d}T$. Vì sao hai cách khớp nhau, dù con đèo dời đi?
- *(d)* Hãy tính $x^\ddagger$ và $\Delta S^\ddagger$ ở 300 K và ở 1500 K. Khi nóng, con đèo chặt hơn hay lỏng hơn?
:::
