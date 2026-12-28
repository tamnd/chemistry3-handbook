---
title: Dòng điện giảm theo căn bậc hai
source: content/P7-electrochemistry/09-the-way-to-the-electrode/03-the-current-falls-with-the-root.md
source_hash: ded732e2
translator: agent:vi-2026-12
reviewed_by: ""
---

Bây giờ là một kim loại thật trong một chất lỏng thật. Điện áp nhảy ở lúc 0, nhảy xa đến mức hạt nào vừa chạm vào kim loại là phản ứng ngay. Từ lúc ấy, nồng độ ở kim loại bằng 0. Trong dãy hộp, đó là số 0 ở đầu bên trái. Ampe kế chỉ gì?

::: figure fig:way-step-and-current {fig=p7-09-step-and-current width=1}
Trên: điện áp nhảy một lần rồi đứng yên. Dưới: dòng điện. Nó lớn nhất ở khoảnh khắc đầu, rồi giảm dù điện áp không đổi. Tính cho 1 mmol/L một chất phản ứng có một electron và $D = \qty{7e-10}{m^2/s}$.
:::

Cả chương này dùng một chất phản ứng. Mỗi hạt của nó cho đi một electron, ở xa kim loại nó có nồng độ $c^* = 1$ mmol/L, và $D = \qty{7e-10}{m^2/s}$. Đây là những con số tròn, cỡ thường gặp, chứ không phải của một chất cụ thể nào. Chất lỏng có nhiều muối thêm vào và đứng yên.

## Một hình dạng chỉ giãn ra {#sec:way-one-shape}

Hãy nhìn dãy hộp ở những lúc khác nhau. Vùng vơi rộng ra, nhưng hình dạng thì giữ nguyên. Sau thời gian gấp bốn, nó rộng gấp đôi, đúng như bước đi ngẫu nhiên đòi hỏi.

::: figure fig:way-profiles-of-a-minute {fig=p7-09-profiles-of-a-minute width=1}
Nồng độ cạnh kim loại lúc 1, 4, 16 và 64 giây. Mỗi đường là đường trước đó giãn ra gấp hai. Các chấm đánh dấu chỗ nồng độ đạt một nửa của $c^*$. Hình tính ra.
:::

Ta có thể đổi điều này thành công thức. Nếu chỉ có một hình dạng, thì nồng độ phụ thuộc vào $x$ và $t$ chỉ qua một con số, $y = x/\sqrt{4Dt}$. Số 4 ở đó chỉ để kết quả ngắn gọn.

::: derivation der:way-profile (Hình dạng của vùng vơi) {lean="none: một nghiệm của định luật thứ hai, đã thử lại bằng bảng bút chì"}
*Đoán.* $c = c^*g(y)$ với $y = x/\sqrt{4Dt}$. Ở kim loại, $y = 0$ và $g = 0$. Ở xa, $g = 1$.

*Thay đổi theo thời gian.* Khi $t$ tăng thì $y$ giảm: $\partial y/\partial t = -y/(2t)$. Vậy $\partial c/\partial t = -c^*g'\,y/(2t)$.

*Độ cong.* Mỗi lần lấy đạo hàm theo $x$ lại thêm một thừa số $1/\sqrt{4Dt}$. Vậy $\partial^2c/\partial x^2 = c^*g''/(4Dt)$.

*Định luật thứ hai.* Đặt cả hai vào @eq:way-fick-two. $D$, $t$ và $c^*$ biến mất, và điều này cho thấy ta đã đoán đúng:
$$ g'' = -2y\,g'. $$

*Giải.* Độ dốc $g'$ giảm sao cho phần mất tương đối của nó là $2y$. Đó là đường hình chuông $g' = A\,\mathrm{e}^{-y^2}$.

*Chiều cao của cái chuông.* Từ kim loại ra đến nơi xa, $g$ phải tăng đúng 1. Diện tích dưới $\mathrm{e}^{-y^2}$ kể từ 0 là $\tfrac12\sqrt\pi$. Vậy $A = 2/\sqrt\pi$.

*Ở kim loại.* Độ dốc của nồng độ tại $x = 0$ là
$$ \frac{\partial c}{\partial x} = \frac{c^*A}{\sqrt{4Dt}} = \frac{c^*}{\sqrt{\pi Dt}}. $$ {#eq:way-slope}
:::

Hàm $g$ có tên riêng, *hàm sai số*, viết là erf. Bảng tính nào cũng có nó. Chúng ta chỉ cần độ dốc của nó.

## Một độ dài nói hết mọi điều {#sec:way-layer}

Hãy vẽ tiếp tuyến ở kim loại và đi theo nó lên đến $c^*$. Nó tới đó ở khoảng cách $\sqrt{\pi Dt}$.

::: definition def:way-diffusion-layer (Lớp khuếch tán) {lean="none: một định nghĩa"}
*Lớp khuếch tán* là phần chất lỏng cạnh điện cực mà ở đó nồng độ khác với nồng độ ở xa. Bề dày của lớp tính đến chỗ tiếp tuyến ở kim loại đạt tới $c^*$:
$$ \delta = \frac{c^*}{(\partial c/\partial x)_{x=0}}. $$ {#eq:way-delta}
Sau một bước nhảy điện áp trong chất lỏng đứng yên, $\delta = \sqrt{\pi Dt}$.
:::

::: figure fig:way-layer-and-slope {fig=p7-09-layer-and-slope width=1}
Đường nồng độ sau một giây và tiếp tuyến của nó ở kim loại. Tiếp tuyến đạt nồng độ đầy đủ ở 47 µm. Đó là bề dày của lớp. Ở chỗ ấy, chính đường nồng độ mới được 79 phần trăm. Hình tính ra.
:::

Vậy $\delta$ không phải là một ranh giới, và ở đó không có gì đặc biệt xảy ra. Đó là một cách nói ngắn xem đường nồng độ dốc đến đâu.

## Định luật {#sec:way-current-falls}

Dòng hạt ở kim loại bằng $D$ nhân độ dốc. Mỗi mol của nó mang điện tích $zF$. Hãy đặt @eq:way-slope vào định luật thứ nhất:

::: law law:way-cottrell (Định luật Cottrell) {lean="none: suy ra từ định luật Fick thứ hai và phép đếm điện tích"}
Sau một bước nhảy điện áp làm cho nồng độ ở kim loại về 0, mật độ dòng điện là
$$ j = \frac{zFDc^*}{\delta} = zFc^*\sqrt{\frac{D}{\pi t}}. $$ {#eq:way-cottrell}
**Phương trình Cottrell** này đúng cho một điện cực phẳng trong chất lỏng đứng yên có nhiều muối thêm vào, chừng nào lớp khuếch tán còn mỏng so với tấm kim loại và với bình. Chúng tôi in độ lớn của $j$; với một phản ứng khử thì $j$ âm.
:::

::: example ex:way-table-e (Từ một phần trăm giây đến hàng phút)
Hãy tính $j$ và $\delta$ cho chất phản ứng của chúng ta sau 1 s và sau 100 s.

*Một giây.* $\delta = \sqrt{\pi\times7\times10^{-10}\times1} = 4{,}69\times10^{-5}$ m, tức là 47 µm. Với 1 mmol/L = 1 mol/m³,
$$ j = \frac{\qty{96485}{}\times7\times10^{-10}\times1}{\qty{4.69}{}\times10^{-5}} = \qty{1.44}{A/m^2} = \qty{0.144}{}\ \text{mA/cm}^2. $$

*Một trăm giây.* Căn bậc hai của 100 là 10. Lớp dày gấp mười, 0,47 mm, và dòng điện nhỏ đi mười lần, 14,4 µA/cm².

*Các lúc khác.*

| thời gian | mật độ dòng điện, µA/cm² | lớp, µm |
| ------ | ------ | ------ |
| 0,01 s | 1440 | 4,7 |
| 0,1 s | 455 | 14,8 |
| 1 s | 144 | 46,9 |
| 10 s | 45,5 | 148 |
| 100 s | 14,4 | 469 |

*Cách thứ hai.* Bút chì sau sáu bước, với hộp rộng 37 µm, cho độ dốc $0{,}313/37{,}4$ trên mỗi micrômét. Từ đó $j = \qty{0.564}{A/m^2}$ ở lúc 6 s, còn định luật cho 0,588.
:::

Vậy đáp án của phần dự đoán đầu chương là C. Điện áp không đổi, nhưng đường đi đã dài gấp mười. Những ai chọn B đã nghĩ đến một thứ được dùng hết dần với tốc độ đều. Ở đây thì chính chỗ vơi lùi ra xa kim loại.

::: figure fig:way-drag-the-time {fig=p7-09-drag-the-time width=1 interactive=p7-drag-the-time}
Đường nồng độ cùng tiếp tuyến của nó, và dòng điện. Trong hình động, bạn thay đổi thời gian, và độ dốc cùng dòng điện thay đổi theo.
:::

## Từ căn bậc hai đến đường thẳng {#sec:way-straight-line}

Làm sao thấy được một dòng điện đo được có theo định luật này không? Hãy vẽ nó theo $1/\sqrt t$. Khi ấy, định luật là một đường thẳng đi qua 0.

::: figure fig:way-root-made-straight {fig=p7-09-root-made-straight width=1}
Cùng một dòng điện, vẽ hai lần: theo thời gian, và theo một chia căn bậc hai của thời gian. Ở hình thứ hai, thời gian chạy từ phải sang trái. Những lúc muộn chen chúc gần 0. Hình tính ra.
:::

Độ dốc của đường thẳng là $zFc^*\sqrt{D/\pi}$. Biết nồng độ thì bạn tìm được $D$. Biết $D$ thì bạn tìm được nồng độ. @exr:way-d-from-a-line làm việc thứ nhất.

## Điện tích {#sec:way-charge}

Hãy cộng dòng điện lại từ lúc đầu. Diện tích dưới $1/\sqrt t$ là $2\sqrt t$, nên
$$ Q = \int_0^t j\,\mathrm{d}t = 2\,zFc^*\sqrt{\frac{Dt}{\pi}} = 2jt. $$ {#eq:way-charge}
Điện tích tính đến bây giờ *gấp đôi* lượng mà dòng điện hiện tại sẽ cho, nếu lúc nào nó cũng nhỏ như bây giờ. Với chất phản ứng của chúng ta, đó là 288 µC/cm² sau một giây.

::: figure fig:way-half-of-the-charge-early {fig=p7-09-half-of-the-charge-early width=1}
Điện tích vẽ theo căn bậc hai của thời gian là một đường thẳng. Một nửa điện tích của 100 giây đầu đã đi qua sau 25 giây. Tính cho chất phản ứng của chương này.
:::

Ở lúc 0, dòng điện sẽ lớn vô hạn. Nhưng điện tích thì không. Một dòng điện vô hạn trong khoảng thời gian bằng không là dấu hiệu cho thấy ở đoạn đầu, mô hình đã bỏ sót điều gì. Ta sẽ trở lại chuyện này ở @sec:way-too-early.

::: figure fig:way-check-hundred-seconds {fig=p7-09-check-hundred-seconds width=1}
Cho câu 1. Dòng điện của một tấm kim loại trong chất lỏng đứng yên, với ba thời điểm. Bạn tìm các con số còn thiếu.
:::

::: check chk:the-current-falls-with-the-root
1. Tìm hai con số còn thiếu trong @fig:way-check-hundred-seconds.
2. Bạn tăng nồng độ gấp đôi. Dòng điện ở mỗi lúc thay đổi ra sao? Bề dày của lớp thay đổi ra sao?
3. Phải đợi bao lâu thì lớp dày 1 mm? Trong một cái cốc thật, bạn có tin kết quả ấy không?
4. Hai chất phản ứng có $D$ = 2,8 và 0,7 × 10⁻⁹ m²/s và cùng nồng độ. Sau cùng một thời gian, hai dòng điện so với nhau thế nào?
:::
