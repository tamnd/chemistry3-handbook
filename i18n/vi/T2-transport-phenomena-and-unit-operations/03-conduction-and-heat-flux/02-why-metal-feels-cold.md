---
title: Vì sao sờ vào kim loại thấy lạnh
source: content/T2-transport-phenomena-and-unit-operations/03-conduction-and-heat-flux/02-why-metal-feels-cold.md
source_hash: 6e31705b
translator: agent:vi-2026-12
reviewed_by: ""
---

Bề mặt bàn tay bạn có khoảng 33 °C [@dolo2018]. Cái thìa có 20 °C. Đúng lúc chạm nhau, da và thép phải thống nhất một nhiệt độ ở chỗ chúng gặp nhau. Nhiệt độ nào?

## Hai vật gặp nhau {#sec:cdc-touch}

Nhiệt đi từ da vào thép. Phần da gần bề mặt lạnh đi, phần thép ở đó ấm lên. Sau một giây, sự thay đổi đã đi vào một đoạn ở cả hai phía (@fig:cdc-hand-meets-steel). Đoạn này là quãng đường của một đồng hồ như ở Chương 1: nó tăng theo *căn* của thời gian. Ta sẽ đến chiếc đồng hồ ấy ở @sec:cdc-clock.

::: figure fig:cdc-hand-meets-steel {fig=t2-03-hand-meets-steel width=1}
Da ở bên trái và thép ở bên phải, 0,1 s; 1 s và 5 s sau khi chạm nhau. Sự thay đổi vào sâu dần theo thời gian. Nhiệt độ ở mặt tiếp xúc thì giữ nguyên. Do tính ra.
:::

Phần ra khỏi da thì đi vào thép. Vậy mật độ dòng ở hai phía của mặt tiếp xúc bằng nhau. Một phía mang được nhiều nhiệt nếu nó dẫn nhiệt tốt, và cả khi nó nhận được nhiều nhiệt mà không ấm lên. Cả hai điều gộp lại thành một con số.

::: model mod:cdc-touch (Hai vật chạm nhau) {lean="none: một mô hình về nhiệt trong hai vật dày"}
Hai vật dày có nhiệt độ $T_1$ và $T_2$ chạm nhau ở thời điểm không, giữa chúng không có khe hở. Khi ấy mặt tiếp xúc có ngay nhiệt độ
$$ T_\mathrm{b} = \frac{e_1T_1 + e_2T_2}{e_1 + e_2} , \qquad e = \sqrt{\lambda\rho c_p} , $$ {#eq:cdc-touch}
và giữ nhiệt độ này chừng nào cả hai vật còn dày so với quãng đường của đồng hồ.
:::

Con số $e$ cho biết một vật giữ nhiệt độ của mình chắc đến đâu khi bị chạm vào. Mặt tiếp xúc là trung bình của hai nhiệt độ, và vật nào có $e$ lớn hơn thì có tiếng nói lớn hơn.

::: derivation der:cdc-touch (Căn bậc hai từ đâu ra)
Sau thời gian $t$, sự thay đổi đã vào trong vật một đoạn $\delta$. Trong lớp dày $\delta$ ấy, nhiệt độ thay đổi khoảng một nửa $\Delta T$, với $\Delta T$ là bước từ vật đến mặt tiếp xúc. Vậy vật đã nhận nhiệt lượng $\tfrac12\rho c_p\delta\,\Delta T$ trên mỗi mét vuông.

Định luật Fourier cho biết nhiệt này vào nhanh đến đâu: mật độ dòng khoảng $\lambda\Delta T/\delta$. Trong thời gian $t$ thì được $\lambda\Delta T\,t/\delta$, chỉ sai một thừa số thuần tuý. Cho hai lượng bằng nhau. Khi ấy $\delta^2$ là một số nào đó nhân với $\lambda t/(\rho c_p)$, và mật độ dòng là
$$ J_q \approx \lambda\,\frac{\Delta T}{\delta} \approx \sqrt{\frac{\lambda\rho c_p}{t}}\;\Delta T . $$
Hai phía có cùng thời gian $t$ và cùng một thừa số. Vậy hai mật độ dòng bằng nhau nghĩa là $e_1(T_1 - T_\mathrm{b}) = e_2(T_\mathrm{b} - T_2)$, và đó chính là @eq:cdc-touch. Thời gian đã biến mất. Vì thế mặt tiếp xúc giữ nguyên nhiệt độ của nó.
:::

::: example ex:cdc-touch (Bàn tay trên năm vật liệu)
*Câu hỏi.* Da có 33 °C, và mọi vật có 20 °C. Mặt tiếp xúc có nhiệt độ nào? Ta lấy $e = 1{,}0$ cho da, 24 cho nhôm, 8,0 cho thép không gỉ, 1,6 cho nước, 0,52 cho gỗ và 0,07 cho len, tính bằng kJ/(m² K s^½) [@wikipediathermaleffusivity2026]. Với thép:
$$ T_\mathrm{b} = \frac{\qty{1.0}{}\times\qty{33}{°C} + \qty{8.0}{}\times\qty{20}{°C}}{\qty{1.0}{} + \qty{8.0}{}} = \qty{21.4}{°C} . $$

| Vật ở 20 °C | $e$ | Mặt tiếp xúc |
| --- | ---: | ---: |
| nhôm | 24 | 20,5 °C |
| thép không gỉ | 8,0 | 21,4 °C |
| nước | 1,6 | 25 °C |
| gỗ | 0,52 | 28,6 °C |
| vải len | 0,07 | 32,1 °C |

*Nhìn lại.* Thép kéo da xuống gần 12 độ, gỗ kéo xuống chưa đến 5 độ, còn len thì một độ. Đó là những gì bạn gọi là lạnh, bình thường và ấm. Thứ thay đổi nhiệt độ là da, và dây thần kinh của bạn nằm trong da.
:::

::: figure fig:cdc-boundary-temperature {fig=t2-03-boundary-temperature width=1}
Mặt tiếp xúc của da 33 °C với các vật 20 °C. Cả sáu vật có cùng một nhiệt độ. Vạch đứt là da trước khi chạm. Do tính ra.
:::

Vậy bàn tay là cái máy đo *mật độ dòng*, hay đo sự thay đổi của da mà dòng ấy gây ra. Nó là một cái máy đo tốt. Nhưng nó trả lời một câu hỏi khác với câu hỏi của nhiệt kế.

Ở một trường học, một học sinh đặt một ngón cái lên con dao và ngón cái kia lên miếng gỗ trong hai phút. Sau đó, máy ảnh nhiệt chỉ 29 °C cho ngón ở kim loại và 32 °C cho ngón ở gỗ [@dolo2018]. Mô hình dành cho vật dày, mà con dao thì mỏng. Dù vậy, thứ tự vẫn đúng.

## Khi mọi vật đều nóng {#sec:cdc-sauna}

Bây giờ hãy lật ngược lại. Trong phòng xông hơi khô, không khí, ghế gỗ và đinh trên ghế đều có khoảng 80 °C. Bạn ngồi lên gỗ được. Vì sao không cái đinh nào được nhô lên?

::: figure fig:cdc-metal-in-a-sauna {fig=t2-03-metal-in-a-sauna width=1}
Gỗ và thép, cả hai ở 80 °C. Theo mô hình, mặt tiếp xúc của da với gỗ là 49 °C, còn của da với thép là 75 °C. Vì thế đinh ở loại ghế này nằm sâu trong gỗ. Không ai lấy tay để thử điều này.
:::

Cũng công thức ấy cho 49 °C với gỗ và 75 °C với thép (@fig:cdc-metal-in-a-sauna). Thép làm bỏng da ngay. Gỗ 80 °C thì cho đi phần nhiệt ở bề mặt, một lúc lâu không nhận được nhiệt mới từ bên trong, và nguội đi dưới người bạn. Kim loại không nóng hơn. Nó cho nhanh hơn.

Mô hình có giới hạn, và bạn nên biết chúng. Tờ giấy nhôm mỏng thì không dày. Chỉ sau một lát, nó có nhiệt độ của da, dù $e$ của nó là bao nhiêu. Các vật nhám chỉ chạm nhau ở vài điểm, và không khí ở giữa giữ nhiệt lại. Mô hình cũng chỉ tính cho vài giây đầu. Sau đó, máu mang nhiệt mới đến cho da.

::: check chk:why-metal-feels-cold
1. Gạch lát sàn có $e = 1{,}5$ kJ/(m² K s^½), tấm thảm có 0,1. Cả hai ở 20 °C, và bàn chân bạn có 30 °C. Hãy tính nhiệt độ của hai mặt tiếp xúc.
2. Phòng ở nhiệt độ nào thì sờ vào thép không thấy lạnh cũng không thấy ấm?
3. Một nhiệt kế nằm trên thìa thép, một cái khác nằm trên thìa gỗ. Một người bạn nghĩ rằng cái trên thép sẽ chỉ số thấp hơn. Bạn nói gì, trong một câu?
:::
