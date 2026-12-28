---
title: Hai dung dịch đệm
source: content/A3-instrumental-analysis/11-electrodes-and-sensors/02-two-buffers.md
source_hash: f86bc8bb
translator: agent:vi-2026-12
reviewed_by: ""
---

## Một đường thẳng cần hai điểm {#sec:sen-zero-and-slope}

@law:sen-slope có hai con số mà bạn không thể biết từ sách: hằng số $K$ và độ dốc thật của *cái que này* vào *ngày hôm nay*. Hai dung dịch đã biết pH cho bạn cả hai. Trong A1, bạn đã làm việc này bằng bút (@sec:elc-two-points). Ở đây ta hỏi thang đo ấy đáng giá bao nhiêu.

::: example ex:sen-two-buffers (Hai dung dịch đệm và một cốc)
Ở 25 °C, một cái que cho 0,0 mV trong dung dịch đệm pH 7,00 và 177,5 mV trong dung dịch đệm pH 4,00. Trong cốc thứ ba, nó cho $-88{,}0$ mV.

*Độ dốc:* $177{,}5/3{,}00 = 59{,}17$ mV cho một đơn vị pH. Đó là giá trị hoàn hảo.

*Cái cốc:* $7{,}00 + 88{,}0/59{,}17 = 8{,}49$.

*Con số này tốt đến đâu?* Cái cốc nằm *ngoài* khoảng giữa hai dung dịch đệm. Từ 7,00 đến 8,49 chưa ai nhìn cả. Ta chỉ đặt cái thước lên đó.
:::

::: figure fig:sen-two-buffers-one-line {fig=a3-11-two-buffers-one-line width=1 interactive=make-the-scale}
Hai dung dịch đệm, một đường thẳng và một cốc, một mô hình. Dải màu cho thấy đường thẳng có thể nằm ở đâu khi mỗi số đọc có độ không đảm bảo 1 mV, và nó được vẽ rộng gấp mười lần. Dải hẹp ở giữa hai dung dịch đệm và rộng dần ra bên ngoài. Trên màn hình, bạn dời hai số đọc và xem khi ấy pH của cái cốc được cho là bao nhiêu.
:::

## Đường thẳng rộng bao nhiêu? {#sec:sen-width-of-the-line}

Số đọc nào cũng dao động một chút. Giả sử mỗi số đọc trong ba số đọc có độ không đảm bảo đo chuẩn là 1 mV. pH không đảm bảo đến mức nào?

Có ba thứ cộng lại: số đọc trong cốc, số đọc trong dung dịch đệm thứ nhất và số đọc trong dung dịch đệm thứ hai. Gọi $t$ là vị trí của cái cốc giữa hai dung dịch đệm. Nó bằng 0 ở dung dịch thứ nhất, bằng 1 ở dung dịch thứ hai và bằng một nửa ở chính giữa. Tại vị trí $t$, đường thẳng gồm $(1-t)$ phần của số đọc thứ nhất và $t$ phần của số đọc thứ hai. Các độ không đảm bảo độc lập thì cộng theo bình phương, nên
$$ u(\text{pH}) = \frac{u}{S}\sqrt{1 + (1-t)^2 + t^2} . $$ {#eq:sen-width}
Ở đây $u$ là độ không đảm bảo của mỗi số đọc và $S$ là độ dốc.

| pH của cốc | $t$ | $u(\text{pH})$ ứng với 1 mV |
| ---: | ---: | ---: |
| 4,00 | 1 | 0,024 |
| 5,50 | 0,5 | 0,021 |
| 7,00 | 0 | 0,024 |
| 8,49 | −0,5 | 0,032 |
| 10,00 | −1 | 0,041 |

Ở chính giữa, thang đo giúp bạn một chút: phần lớn sai số là do chính cái cốc. Ở xa bên ngoài, sai số của các dung dịch đệm lớn lên như có một cánh tay đòn dài. Vậy quy tắc của mọi phòng thí nghiệm, "đặt mẫu ở giữa các dung dịch chuẩn", không phải là một thói quen. Nó chính là căn bậc hai này. Cái cốc ở 8,5 ư? Vậy hãy lấy hai dung dịch đệm 7 và 10.

Dung dịch đệm thứ ba còn làm thêm một việc, và việc này đáng giá hơn một đường thẳng hẹp. Hai điểm *lúc nào* cũng nằm trên một đường thẳng. Ba điểm thì có thể nói không.

## Thuỷ tinh cũ {#sec:sen-old-glass}

Một cái que mới có độ dốc gần như hoàn hảo. Theo năm tháng, nó mất dần một phần: lớp da khô đi, hoặc mỡ và protein bám lên đó.

::: figure fig:sen-old-and-new-electrode {fig=a3-11-old-and-new-electrode width=1}
Ba cái que có độ dốc 100, 95 và 85 phần trăm, một mô hình. Cả ba đã được chỉnh trong dung dịch đệm pH 7,00. Trong nước chanh, chúng khác nhau đến nửa đơn vị nếu máy không được cho biết độ dốc.
:::

Hãy lấy cái que 85 phần trăm. Nếu bạn chỉ chỉnh nó bằng một dung dịch đệm thì máy tin vào 59,16 mV. Khi ấy, trong nước chanh nó chỉ $7{,}00 - 0{,}85 \times 3{,}90 = 3{,}69$ chứ không phải 3,10. Với hai dung dịch đệm, đường thẳng lại đúng, kể cả với cái que cũ. Một độ dốc kém mà *đã biết* thì ít gây hại. Nó làm $S$ trong @eq:sen-width nhỏ đi, và do đó sai số lớn thêm một chút.

Điều này lặp lại trong suốt tập sách. Một máy đo không cần phải hoàn hảo. Nhưng bạn phải biết rõ nó.

## Ấm và lạnh {#sec:sen-warm-cup}

Trong @eq:sen-slope có một nhiệt độ. Độ dốc là 55,19 mV ở 5 °C và 61,54 mV ở 37 °C.

::: figure fig:sen-warm-and-cold {fig=a3-11-warm-and-cold width=1}
Đường thẳng hoàn hảo ở ba nhiệt độ. Cả ba gặp nhau ở pH của chất lỏng bên trong, ở đây là 7,00. Càng xa chỗ ấy, chúng càng khác nhau.
:::

::: example ex:sen-warm-cup (Một cốc ấm)
Một cái máy được chỉnh ở 25 °C. Một cốc ở 37 °C cho 177,5 mV. Máy chỉ 4,00. Số đúng là bao nhiêu?

Ở 37 °C, một đơn vị là 61,54 mV, nên cái cốc thấp hơn 7,00 là $177{,}5/61{,}54 = 2{,}88$ đơn vị. pH là 4,12.

*Hộp nào?* Thuỷ tinh đã làm tốt việc của nó. Chính *con số* được tạo ra bằng một thang đo sai. Vì thế phần lớn các que có một nhiệt kế ở bên trong, và vì thế bạn chờ cho đến khi que có cùng nhiệt độ với cái cốc.
:::

## Đường về là một luỹ thừa {#sec:sen-back}

Đến giờ ta vẫn ở lại với pH, và một sai số 0,02 nghe thật nhỏ. Với các ion khác thì không ai muốn một logarit. Nhãn trên chai ghi 48 miligam calcium, không ghi "pCa 2,9". Vậy bạn phải đi ngược từ điện áp về lượng chất, và ở đó ta phải trả giá cho logarit.

::: derivation der:sen-four-percent (Vì sao một milivôn tốn bốn phần trăm) {lean="none: một logarit và độ dốc của nó"}
*Lật ngược định luật.* Từ @eq:sen-slope suy ra $\ln a = zF(E - K)/RT$.

*Một thay đổi nhỏ.* Khi $E$ thay đổi $\delta E$ thì $\ln a$ thay đổi $zF\,\delta E/RT$. Với những thay đổi nhỏ, thay đổi của $\ln a$ là thay đổi *tương đối* của $a$:
$$ \frac{\delta a}{a} = \frac{zF}{RT}\,\delta E = z \times \frac{\delta E}{\qty{25.7}{mV}} \quad\text{ở 25 °C.} $$

*Điều này nói gì.* Một milivôn là $1/25{,}7 = 3{,}9$ phần trăm cho mỗi điện tích. Chính lượng chất đã biến mất khỏi công thức. Nước biển hay nước mưa đều phải trả cùng một giá.
:::

::: example ex:sen-one-millivolt (Một milivôn)
Với ion mang một điện tích, hệ số chính xác là $10^{1/59{,}16} = 1{,}040$, tức là 4,0 phần trăm. Với hai điện tích, nó là $10^{1/29{,}58} = 1{,}081$, tức là 8,1 phần trăm.
:::

Đây là câu trả lời cho phần đầu của câu dự đoán. Kết quả của bát canh sai 4 phần trăm. Một cái que lặp lại được đến 1 mV thì giỏi nhất cũng chỉ cho lượng chất đúng đến 4 phần trăm, và màn hình có thêm chữ số cũng không giúp gì. Với nhiều câu hỏi, thế là đủ. Với một cái nhãn thì thường không đủ. Khi ấy người ta dùng điện cực để tìm một điểm cuối (@sec:elc-gran), hoặc lấy một máy đo khác.

::: check chk:sen-which-buffers
Dùng @fig:sen-check-which-buffers. Một cốc được đọc bằng thang đo trong hình.

1. Theo thang đo, cái cốc thế nào? pH là bao nhiêu?
2. Vì sao con số này yếu hơn một con số ở pH 5?
3. Bạn sẽ lấy dung dịch đệm thứ ba nào, và nó cho bạn biết hai điều gì?
4. Cái que đã cũ và chỉ còn 90 phần trăm độ dốc. Con số của cái cốc có sai không?
:::

::: figure fig:sen-check-which-buffers {fig=a3-11-check-which-buffers width=1}
Dùng cho @chk:sen-which-buffers. Hai dung dịch đệm và một cốc, một mô hình.
:::

**Nếu không có chất ấy.** Que đo pH chỉ gì trong nước tinh khiết? Nó chỉ một con số, và con số ấy đi lang thang. Trong cốc hầu như không có ion nào mang được dòng điện nhỏ xíu, và một chút dấu vết của mẫu trước hay của không khí sẽ quyết định. Một điện cực không có mức 0 nào để dựa vào. Logarit của 0 không tồn tại.
