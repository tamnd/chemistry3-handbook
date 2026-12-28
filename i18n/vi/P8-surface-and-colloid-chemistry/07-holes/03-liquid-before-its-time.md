---
title: Lỏng trước lúc phải lỏng
source: content/P8-surface-and-colloid-chemistry/07-holes/03-liquid-before-its-time.md
source_hash: b4c59f8b
translator: agent:vi-2026-12
reviewed_by: ""
---

Ở 77 K, nitơ hoá lỏng khi áp suất của nó bằng áp suất trên mặt ao, $x = 1$. Trong các lỗ của MCM-41, nó đã lỏng ở $x = 0{,}4$. *Cái lỗ biết điều gì mà cái ao không biết?*

## Một cái mặt lõm {#sec:por-hollow-face}

Bạn đã có câu trả lời. Nó nằm ở @sec:crv-other-sign. Một chất lỏng có mặt lõm thì có áp suất bên trong thấp hơn. Vì thế các phân tử kém muốn rời nó, và chỉ cần một thứ hơi loãng hơn là đủ giữ nó lại. Bây giờ hãy đặt điều ấy vào một cái lỗ.

::: figure fig:por-hollow-face {fig=p8-07-hollow-face width=1}
Một cái lỗ đầy một nửa. Thành mặc một lớp áo, như mọi thành khác. Chất lỏng kết thúc bằng một mặt lõm giống phía trong của một quả cầu. Quả cầu ấy vừa khít với chỗ còn trống, nên bán kính $r$ của nó bằng một nửa bề rộng sau khi trừ hai lớp áo.
:::

Cái lỗ có ba độ dài. Bề rộng $d$ là của cái lỗ trống. Lớp áo trên thành có bề dày $t$. Phần còn lại ở giữa có bán kính

$$ r = \frac{d}{2} - t. $$ {#eq:por-free-room}

Nếu chất lỏng thấm ướt thành thì mặt của nó nối vào lớp áo mà không có góc cạnh nào, và là nửa quả cầu có bán kính $r$ ấy.

::: theorem thm:por-condensation (Sự ngưng tụ mao quản) {lean="none: một cân bằng năng lượng, với lớp áo lấy từ phép đo"}
Một chất lỏng thấm ướt thành, nằm trong một lỗ tròn và có mặt lõm ở đầu hở của lỗ, thì ở cân bằng khi áp suất tương đối của hơi là
$$ \ln x = -\frac{l_\mathrm{K}}{r}, \qquad l_\mathrm{K} = \frac{2\gamma V_\mathrm{m}}{RT}. $$ {#eq:por-condensation}
Ở $x$ cao hơn, chất lỏng lớn lên và làm đầy lỗ. Ở $x$ thấp hơn, nó khô đi, đến khi chỉ còn lớp áo trên thành. Hiện tượng hơi hoá lỏng trong một cái lỗ khi còn dưới áp suất hơi gọi là **ngưng tụ mao quản**.
:::

::: proof
*Cách thứ nhất.* Đây là @eq:crv-kelvin-hollow cho một mặt có bán kính $r$.

*Cách thứ hai, không cần cái mặt nào.* Hãy nhìn một đoạn lỗ có chiều dài $L$, và viết hoá đơn cho việc làm đầy nó. *Phần phải trả.* Hơi có áp suất tương đối $x$, nên mỗi mol hoá lỏng tốn $-RT\ln x$. Đoạn này nhận $\pi r^2L/V_\mathrm{m}$ mol. *Phần được.* Trước đó, lớp áo có một mặt ngoài với diện tích $2\pi rL$. Khi lỗ đầy, mặt ấy mất đi và trả lại $2\pi rL\gamma$. Việc làm đầy không lỗ cũng không lãi khi hai phần bằng nhau:
$$ -RT\ln x\;\frac{\pi r^2L}{V_\mathrm{m}} = 2\pi rL\gamma, \qquad\text{nên}\qquad \ln x = -\frac{2\gamma V_\mathrm{m}}{rRT}. $$
Chiều dài $L$ mất đi. Đó vẫn là dòng công thức lúc trước.
:::

Cách thứ hai nói bằng lời thường vì sao điều này xảy ra. *Làm đầy cái lỗ là xoá đi một bề mặt.* Chất lỏng trả cho thứ hơi loãng bằng lớp da mà nó tiết kiệm được. Một cái lỗ hẹp có nhiều da cho ít chỗ chứa, nên nó trả được nhiều hơn.

## Từ một áp suất đến một bề rộng {#sec:por-pressure-to-width}

Với nitơ ở nhiệt độ sôi, $l_\mathrm{K} = \qty{0.953}{nm}$ [@klobes2006]. Ta còn cần lớp áo. Trên những thành thoáng, người ta đã đo nó nhiều lần, và dùng một công thức đi qua các điểm đo:

$$ t = \qty{0.354}{nm}\;\Big(\frac{5}{-\ln x}\Big)^{1/3}. $$ {#eq:por-layer}

Số thứ nhất là bề dày của một lớp nitơ [@pygaps2026]. Phần còn lại là một phép khớp, không phải định luật. Người khác dùng những phép khớp khác, và khi ấy các bề rộng thay đổi khoảng một phần mười nanômét.

::: example ex:por-nitrogen (Lỗ nào đầy ở một nửa áp suất hơi?)
*Câu hỏi.* Nitơ ở 77 K có $x = 0{,}50$. Cái lỗ vừa đúng ở cân bằng rộng bao nhiêu?

*Kế hoạch.* Trước hết tính $r$ từ @eq:por-condensation, rồi $t$ từ @eq:por-layer, sau đó ghép lại thành cái lỗ.

*Tính.* $-\ln 0{,}50 = 0{,}693$. Vậy $r = 0{,}953/0{,}693 = \qty{1.37}{nm}$ và $t = 0{,}354\,(5/0{,}693)^{1/3} = \qty{0.68}{nm}$. Bề rộng là $d = 2(r+t) = \qty{4.1}{nm}$.

*Kiểm tra.* Với một phép khớp khác cho lớp áo [@pygaps2026], ta được $t = \qty{0.65}{nm}$ và $d = \qty{4.0}{nm}$.

*Ý nghĩa.* Bây giờ mọi lỗ hở hẹp hơn 4,1 nm có thể đã đầy, còn mọi lỗ rộng hơn chỉ mặc một lớp áo.
:::

Cũng theo cách ấy, bạn có được cả thang đo.

| áp suất tương đối $x$ | 0,30 | 0,42 | 0,50 | 0,70 | 0,90 | 0,95 |
| ---------------- | -------: | -------: | -------: | -------: | -------: | -------: |
| bán kính trống $r$, nm | 0,79 | 1,10 | 1,37 | 2,67 | 9,05 | 18,6 |
| lớp áo $t$, nm | 0,57 | 0,63 | 0,68 | 0,85 | 1,28 | 1,63 |
| bề rộng $d$, nm | 2,7 | 3,5 | 4,1 | 7,1 | 21 | 40 |

Table: Bề rộng của lỗ tròn ở cân bằng với nitơ ở 77 K. Số tính ra.

::: figure fig:por-pressure-to-width {fig=p8-07-pressure-to-width width=1}
Từ một áp suất đến một bề rộng, cho nitơ ở 77 K. Trên trục bề rộng, những bước bằng nhau là những tỉ số bằng nhau. Bên trái là nét đứt, vì ở đó cái lỗ chỉ chứa được vài phân tử cạnh nhau. Bên phải, đường cong dốc đến mức một sai số nhỏ của $x$ thành một sai số lớn của $d$.
:::

Thang này có hai đầu. *Dưới khoảng 3 nm*, chất lỏng ở giữa chỉ dày hai hoặc ba phân tử. Nó không có phần bên trong, và nói về sức căng của nó là phỏng đoán. Không nên dùng phương trình Kelvin dưới 2 nm [@klobes2006]. *Từ khoảng 50 nm trở lên*, mọi áp suất chen chúc gần $x = 1$. Bước từ 50 đến 100 nm là bước từ 0,96 đến 0,98. Các loại trong @def:por-classes ra đời từ đây.

::: figure fig:por-fills {fig=p8-07-fills-in-steps interactive=hole-fills width=1}
Một lỗ tròn 10 nm trong nitơ, hơi đậm dần từ trái sang phải. Trước hết lớp áo dày lên, và rất lâu vẫn chỉ là lớp áo. Rồi cái lỗ đầy. Tính từ định lí trên và từ @thm:por-loop ở mục sau.
:::

Hãy để ý thứ tự các việc, vì chữ "đầy" dễ dẫn đến một bức tranh sai. Không có mực nước nào dâng lên trong lỗ. Lúc đầu có một lớp áo, và nó dày thêm một chút. Rồi cái lỗ khép lại trong một lần.

## Cái bậc của MCM-41 {#sec:por-step-mcm}

Bây giờ hãy đọc một đường cong thật. MCM-41 được làm sao cho mọi lỗ của nó đều tròn, thẳng và giống nhau.

::: figure fig:por-mcm-step {fig=p8-07-mcm41-step width=1}
Cái bậc của MCM-41, lượt lên và lượt xuống. Các điểm của lượt xuống là chấm rỗng. Phía trên bậc, chất rắn giữ 9,0 mmol/g. Thang ở phía trên đường cong chính là @fig:por-pressure-to-width đem ra dùng.
:::

::: example ex:por-mcm (Các lỗ rộng bao nhiêu, và trong đó có bao nhiêu?)
*Câu hỏi.* Cái bậc đi từ $x = 0{,}35$ đến 0,45, giữa bậc ở gần 0,39. Các lỗ rộng bao nhiêu, và có thể tích bao nhiêu?

*Bề rộng.* Ở giữa bậc, $r = 0{,}953/0{,}942 = \qty{1.01}{nm}$ và $t = \qty{0.62}{nm}$, nên $d = \qty{3.3}{nm}$. Hai đầu của bậc cho 3,0 và 3,7 nm.

*Thể tích.* Ngay phía trên bậc, ở $x = 0{,}48$, có 9,0 mmol trong một gam, và bây giờ chúng ở thể lỏng. Một milimol nitơ lỏng chiếm 0,0346 mL. Vậy các lỗ kể cả lớp áo có $9{,}0\times0{,}0346 = \qty{0.31}{mL/g}$.

*Cách thứ hai.* Hãy dùng các thành. Phép khớp của @sec:bet-make-it-straight, do chúng tôi làm trên chín điểm từ $x = 0{,}05$ đến 0,25, cho một lớp bằng 3,70 mmol/g. Vậy diện tích là 361 m²/g. (MCM-41 ở @sec:bet-let-a-program là một mẻ khác, có khoảng 994 m²/g.) Với @eq:por-room-and-walls, bề rộng là $4\times0{,}31\times10^{-6}/361 = \qty{3.5e-9}{m}$, tức 3,5 nm. Cách này không hề dùng phương trình Kelvin.

*Ý nghĩa.* Các lỗ rộng khoảng 3,3 đến 3,5 nm. Không ai nên in thêm chữ số nào nữa.
:::

Ở đầu phải có một cái bẫy đang chờ. Ở $x = 0{,}98$, chính chất rắn ấy giữ 13,1 mmol/g, tức 0,45 mL. Đó có phải là thể tích của các lỗ không? Không. Đường cong gần như nằm ngang từ 0,45 đến 0,9, rồi lại đi lên. Một phần mười mililít cuối cùng là chất lỏng trong các khe *giữa* các hạt. Hãy lấy thể tích ở nơi đường cong nằm ngang.

## Với nước cũng thế {#sec:por-the-same-with-water}

Nước ở 25 °C có độ dài gần bằng thế, $l_\mathrm{K} = \qty{1.05}{nm}$ (@eq:crv-kelvin-length). Vậy không khí trong phòng bạn cũng chơi đúng trò này với mọi cái lỗ mà nước thấm ướt.

::: example ex:por-damp (Lỗ nào ướt?)
*Câu hỏi.* Độ ẩm tương đối là 60 phần trăm. Những lỗ nào trong thuỷ tinh sạch đầy nước? (Đây là câu hỏi ở đầu chương.)

*Tính.* $x = 0{,}60$ cho $r = 1{,}05/0{,}511 = \qty{2.06}{nm}$. Hãy bỏ qua lớp áo, vì ta không có công thức cho nó. Khi ấy các lỗ cho đến 4,1 nm đều đầy. Cái lỗ 4 nm đầy, nhưng chỉ vừa đủ. Cái lỗ 40 nm có một lớp áo mỏng và còn trống.

*Còn vào một ngày ẩm?* Ở 81 phần trăm, $r = \qty{5.0}{nm}$. Cái lỗ 40 nm cần đến 95 phần trăm.

*Ý nghĩa.* Nếu bạn nói "loại hẹp" thì bạn đúng. "Loại rộng, vì chứa được nhiều hơn" là câu trả lời của một cái xô. Ở đây, chứa được bao nhiêu không quan trọng. Điều quyết định là có bao nhiêu da cho mỗi phần chỗ chứa.
:::

::: figure fig:por-check-bricks {fig=p8-07-check-damp-room width=0.95}
Ba viên gạch trong một căn phòng ẩm, cho phần tự kiểm tra. Bề rộng các lỗ của chúng ghi ở phía dưới.
:::

::: check chk:por-condensation
1. Không khí trong một căn hầm có độ ẩm 85 phần trăm. Những viên gạch nào trong @fig:por-check-bricks ướt ở bên trong?
2. Một cái lỗ mà nước *không* thấm ướt nằm trong cùng không khí ấy. Nước có ngưng tụ trong đó không?
3. Cái bậc của một chất rắn nằm ở $x = 0{,}70$. Các lỗ của nó rộng bao nhiêu? Hãy dùng bảng.
4. Lớp áo làm thay đổi điều gì, nếu bạn quên nó khi tính cái lỗ của câu 3?
:::
