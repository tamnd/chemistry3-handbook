---
title: Đường thẳng của năm 1921
source: content/P4-chemical-kinetics/08-over-the-pass/07-the-line-of-1921.md
source_hash: e3eb43f1
translator: agent:vi-2026-12
reviewed_by: ""
---

**Một bài thực hành trên giấy.** Bạn cần cái bảng dưới đây và một máy tính bỏ túi, hoặc một bảng tính. Một chương trình đã gõ các con số từ ảnh chụp những trang in. Lần gõ thứ hai, cũng bằng một chương trình, khớp với lần đầu. Chưa có người nào so chúng với bài báo.

## Câu hỏi

Trong Chương 5, năm hằng số này cho một độ dốc và một thừa số (@lab:war-five-temperatures). Bây giờ cũng cái bảng ấy phải kể về một con đèo. Đường thẳng cho một enthalpy, một entropy và một năng lượng Gibbs. Mỗi con số trong ba con số ấy chắc chắn đến đâu? Và vì sao tổng của hai con số tồi lại tốt đến thế?

::: lab lab:pas-eyring-1921 (Hai con số tồi và một con số tốt) {kind=data data=daniels-johnston-1921}

Đừng điều chế chất này. Nó là một chất oxi hoá mạnh, và khí màu nâu thoát ra từ nó làm hại phổi. Mọi việc ở đây đều là với các con số.

Daniels và Johnston đo xem khí $\ce{N2O5}$ phân huỷ nhanh đến đâu [@daniels1921]. Đây là trung bình của các lần chạy của họ. Cột cuối là sai số chuẩn tính từ hai hoặc ba lần chạy ở mỗi nhiệt độ, nên chính nó cũng không được biết rõ.

| $T$, °C | $T$, K | $k$, 1/s | sai số, 1/s |
| --- | --- | --- | --- |
| 25 | 298,15 | $3{,}383 \times 10^{-5}$ | $0{,}10 \times 10^{-5}$ |
| 35 | 308,15 | $1{,}347 \times 10^{-4}$ | $0{,}06 \times 10^{-4}$ |
| 45 | 318,15 | $4{,}983 \times 10^{-4}$ | $0{,}09 \times 10^{-4}$ |
| 55 | 328,15 | $1{,}500 \times 10^{-3}$ | $0{,}01 \times 10^{-3}$ |
| 65 | 338,15 | $4{,}867 \times 10^{-3}$ | $0{,}03 \times 10^{-3}$ |

**Việc của bạn.**

1. **Đoán trước.** Hãy viết ra xem trong ba con số này bạn sẽ biết rõ nhất con số nào: $\Delta H^\ddagger$, $T\Delta S^\ddagger$ hay $\Delta G^\ddagger$ ở 25 °C.
2. **Đường thẳng.** Tính $x = 1/T$ và $y = \ln(k/T)$ cho năm điểm. Tìm đường thẳng tốt nhất, và từ đó tìm $\Delta H^\ddagger$ và $\Delta S^\ddagger$ (@eq:pas-line).
3. **Các sai số.** Tìm sai số của cả hai bằng các công thức dưới đây. Rồi tính $\Delta G^\ddagger$ ở 25 °C, và sai số của nó theo *hai* cách: trước hết làm như sai số của hai phần không dính gì đến nhau, rồi làm bằng dải của đường thẳng.
4. **Bỏ ra một điểm.** Bỏ điểm ở 25 °C ra và vẽ đường thẳng qua bốn điểm còn lại. Đặt điểm ấy lại và bỏ điểm tiếp theo ra. Cứ thế bạn được năm cặp $\Delta H^\ddagger$ và $\Delta S^\ddagger$. Hãy vẽ chúng theo nhau. Bạn thấy gì, và độ dốc bằng bao nhiêu?
5. **Một phép thử.** Các tác giả còn có một lần chạy ở 0 °C: $k = \qty{7.867e-7}{1/s}$, với $\ce{N2O5}$ rắn trong bình. Họ tin nó ít hơn. Hãy dự đoán hằng số này từ đường thẳng của bạn, kèm một dải. Có khớp không?

:::

## Những công thức bạn cần {#sec:pas-lab-formulas}

Đó là các công thức của Chương 5, viết cho $\ln(k/T)$.

Với $n$ điểm có các trung bình $\bar{x}$ và $\bar{y}$, đặt $S = \sum(x_i - \bar{x})^2$. Đường thẳng tốt nhất $y = a + bx$ có
$$ b = \frac{\sum(x_i - \bar{x})(y_i - \bar{y})}{S}, \qquad a = \bar{y} - b\,\bar{x}, \qquad s^2 = \frac{1}{n - 2}\sum(y_i - a - bx_i)^2. $$
Sai số chuẩn của độ dốc, và của độ cao của đường thẳng ở một chỗ $x$ bất kì, là
$$ s_b = \frac{s}{\sqrt{S}}, \qquad s_y(x) = s\,\sqrt{\frac{1}{n} + \frac{(x - \bar{x})^2}{S}}. $$ {#eq:pas-band}
Sai số của $\Delta H^\ddagger$ là $R\,s_b$. Sai số của $\Delta S^\ddagger$ là $R\,s_y(0)$. Sai số của $\Delta G^\ddagger$ ở một nhiệt độ là $RT\,s_y(1/T)$.

::: figure fig:pas-data-lab-eyring {fig=p4-08-data-lab-eyring width=1}
Một tờ giấy cho các điểm của bạn. Trục đi từ 25 đến 65 °C. Giá trị ở 45 °C đã được vẽ. Hãy đặt bốn điểm còn lại vào.
:::

## So sánh

Hãy làm phần việc của bạn trước. Đây là các con số của chúng tôi.

- **Đường thẳng:** $\bar{x} = 0{,}0031494$ trên kelvin, $b = -12\,142$ K, $a = 24{,}750$. Vậy $\Delta H^\ddagger = 101{,}0$ kJ/mol và $\Delta S^\ddagger = 8{,}3145 \times (24{,}750 - 23{,}760) = 8{,}2$ J/(K mol).
- **Các sai số:** $s = 0{,}040$, nên các điểm nhảy 4 phần trăm quanh đường thẳng. $S = 9{,}84 \times 10^{-8}$, và $s_b = 126$ K. Từ đó có ± 1,05 kJ/mol cho enthalpy và ± 3,3 J/(K mol) cho entropy.
- **Tổng:** $\Delta G^\ddagger = \qty{98.50}{kJ/mol}$ ở 25 °C. Nếu hai sai số không dính gì đến nhau thì sai số của nó sẽ là $\sqrt{1{,}05^2 + 0{,}99^2} = 1{,}4$ kJ/mol. Dải của đường thẳng nói ± 0,08.
- **Bỏ ra một điểm:**

| điểm bỏ ra | $\Delta H^\ddagger$, kJ/mol | $\Delta S^\ddagger$, J/(K mol) | $\Delta G^\ddagger$ ở 25 °C |
| --- | --- | --- | --- |
| 25 °C | 100,1 | 5,7 | 98,42 |
| 35 °C | 101,1 | 8,5 | 98,51 |
| 45 °C | 100,9 | 8,0 | 98,52 |
| 55 °C | 101,5 | 10,1 | 98,50 |
| 65 °C | 100,7 | 7,3 | 98,49 |

Năm cặp nằm trên một đường thẳng có độ dốc 316 K. Trung bình của $1/x$ nói 317,5 K. Vậy mỗi kJ/mol mà một đường thẳng thêm vào enthalpy đều bị entropy lấy lại, và tổng đứng yên.

- **Phép thử:** đường thẳng cho $7{,}6 \times 10^{-7}$ trong một giây ở 0 °C, với sai số chuẩn 7 phần trăm. Lần chạy cho $7{,}9 \times 10^{-7}$. Khớp.

Bây giờ đó đã là sai số thật chưa? Với năm điểm và một đường thẳng, chỉ còn ba mẩu thông tin cho độ phân tán. Nếu bạn muốn một dải bắt được giá trị thật trong 95 trên 100 trường hợp, hãy lấy 3,18 lần sai số chuẩn (con số của bảng $t$ cho ba). Khi ấy entropy là $8 \pm 10$ J/(K mol). Từ cái bảng này, bạn không thể nói rằng con đèo lỏng. Bạn có thể nói rằng nó không xa mức bình thường: lớn hơn −5 và nhỏ hơn +20.

::: pitfall pit:pas-too-many-digits (Đừng làm tròn các phần trước khi cộng chúng)
Hãy làm tròn $\Delta H^\ddagger$ thành 101 và $\Delta S^\ddagger$ thành 10, đúng như các sai số của chúng cho phép. Khi ấy $\Delta G^\ddagger = 101 - 2{,}98 = 98{,}0$. Bạn đã mất nửa kJ/mol, và hằng số sai 20 phần trăm. Khi hai con số bị buộc vào nhau, hãy cho cả hai với nhiều chữ số hơn mức mỗi con số xứng đáng, hoặc cho thêm bên cạnh chúng $\Delta G^\ddagger$ ở nhiệt độ trung bình.
:::

**Dữ liệu loại bỏ điều gì.** Một độ cao 97 hoặc 100 kJ/mol ở 25 °C. Và cả một con đèo chặt, −30 J/(K mol) hoặc thấp hơn.

**Chúng không nói được điều gì.** Dấu của entropy, nếu bạn đòi 95 phần trăm. Và chúng không nói được rằng một phân tử có đi qua đúng một con đèo hay không. Đường thẳng Eyring vẽ được cho mọi phản ứng, kể cả một phản ứng có bốn giai đoạn. Khi ấy các độ cao chẳng thuộc về con đèo nào cả. Với chất khí này, chúng ta biết là có nhiều hơn một giai đoạn (@mech:fas-n2o5 ở P2).
