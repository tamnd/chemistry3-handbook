---
title: Oxygen đi xuyên tường
source: content/M2-solid-state-chemistry/11-ions-that-walk/05-oxygen-through-a-wall.md
source_hash: 007eef5e
translator: agent:vi-2026-12
reviewed_by: ""
---

Năm 1897, Walther Nernst làm ra một chiếc đèn có một thanh oxide phát sáng. Đó là zirconium oxide (zirconi oxit) có thêm một ít yttrium oxide (ytri oxit). Khi lạnh, thanh ấy không dẫn điện, nên trước hết phải có một sợi dây thứ hai làm nóng nó. Khi ấy nó dẫn điện, nóng trắng lên, và sáng rõ ngay trong không khí [@wikipedianernstlamp2026]. Đến đây bạn nói được cái gì đã đi trong nó.

## Chỗ trống cho oxygen {#sec:hop-gaps-zirconia}

Vị khách mang theo các chỗ trống, cứ một đôi ion yttrium thì có một chỗ (@sec:fex-zirconia). Chúng nằm ở nơi đáng lẽ là ion oxide. Vậy một ion oxide cạnh một chỗ trống nhảy vào đó được. Bước ấy ngắn, bằng nửa cạnh ô mạng, 258 pm.

Trên đường đi, ion oxide chui qua giữa hai ion kim loại. Ngọn đồi ấy cao bao nhiêu là tuỳ đó là kim loại nào. Một phép tính cho 0,71 eV giữa hai ion zirconium, 1,21 eV khi có một ion yttrium, và 1,94 eV khi có hai [@good2011]. Ion yttrium lớn hơn ion zirconium, và nó làm cửa sổ hẹp lại.

Bây giờ bạn thấy một sự giằng co. Thêm yttrium thì thêm chỗ trống, nhưng cũng thêm những cửa sổ đóng kín. Vậy phải có một tỉ lệ pha trộn tốt nhất. Trong phép tính, nó nằm giữa 8 và 15 phần trăm số mol $\ce{Y2O3}$ [@good2011]. Nhiều khách hơn nữa thì chất rắn kém đi, chứ không tốt lên.

Giữa hai ion zirconium ở 1000 K, một chỗ trống nhảy $3 \times 10^9$ lần trong một giây. Với 3,7 phần trăm chỗ trống, định luật cho khoảng 0,5 S/m. Đây không phải là một chất dẫn ion nhanh như silver iodide. Nó có ích vì các ion này đúng là những ion chúng ta quan tâm, và vì electron không đi theo được.

## Một điện áp từ hai áp suất {#sec:hop-voltage}

Hãy đặt một bức tường bằng thứ gốm này giữa hai chất khí, một bên nhiều oxygen và một bên ít. Trên mỗi mặt có một lớp platinum (platin) mỏng và xốp. Oxygen có xu hướng đi sang bên ít oxygen hơn. Nhưng bức tường chỉ cho ion oxide qua, nên ở một bên, trước hết mỗi phân tử phải nhận bốn electron:
$$ \begin{aligned} &\text{bên 1, nhiều oxygen:} & \ce{O2} + 4\,\mathrm{e^-} &\rightarrow 2\,\ce{O^{2-}} , \\ &\text{bên 2, ít oxygen:} & 2\,\ce{O^{2-}} &\rightarrow \ce{O2} + 4\,\mathrm{e^-} . \end{aligned} $$ {#eq:hop-two-sides}

Các electron bị bỏ lại ở bên 2, và bên 1 thì thiếu chúng. Một điện áp dần hình thành. Nó tăng cho đến khi giữ được oxygen lại.

::: figure fig:hop-through {fig=m2-11-oxygen-through-gaps width=1}
Một bức tường giữa hai chất khí. Các ion oxide nhảy sang phải. Electron không đi xuyên tường được, nên chúng phải đi theo dây.
:::

Điện áp ấy lớn bao nhiêu? Cả quá trình đưa oxygen từ áp suất $p_1$ sang áp suất $p_2$, và với mỗi phân tử có bốn electron đi qua dây. Hai bên có cùng một phản ứng, nên $E^\circ$ bằng 0. Thương số phản ứng là $p_2/p_1$. Khi ấy phương trình Nernst (@law:ele-nernst) cho
$$ E = \frac{RT}{4F}\ln\frac{p_1}{p_2} . $$ {#eq:hop-sensor}
Trong đó không có tính chất nào của zirconia. Chất rắn chỉ phải cho ion đi qua, và ngoài ra không cho gì khác.

::: example ex:hop-sensor (Một bên là không khí)
*Một bức tường ở 1000 K. Một bên là không khí có 21 phần trăm oxygen, bên kia là một chất khí có 1 phần trăm, cả hai ở 1 bar. Tìm điện áp.*

*Thừa số.* $RT/4F = 8{,}314 \times 1000/(4 \times 96485) = \qty{0.02154}{V}$.

*Tỉ số.* $\ln(0{,}21/0{,}01) = 3{,}045$.

*Điện áp.* $E = 0{,}02154 \times 3{,}045 = \qty{0.0656}{V}$, tức 65,6 mV.

*Nhìn lại.* Mỗi thừa số mười trong áp suất cho 49,6 mV. Con số này nhỏ hơn 59 mV mà bạn đã biết, dù ở đây nóng, vì bốn electron chia nhau công việc. Và khi cả hai bên đều là không khí, điện áp bằng 0.
:::

::: figure fig:hop-airs {fig=m2-11-voltage-from-two-airs width=1}
Điện áp so với không khí, ở hai nhiệt độ. Trục trải qua hai mươi luỹ thừa của mười.
:::

Hãy xem @fig:hop-airs đi xa đến đâu. Ở $10^{-15}$ bar, một xentimét khối chỉ có vài nghìn phân tử oxygen, vậy mà bức tường vẫn cho một con số rõ ràng, 0,71 V. Một cái cân không bao giờ làm được điều đó. Nhưng cũng nên thành thật hỏi một áp suất nhỏ như vậy có nghĩa gì. Trên platinum nóng, oxygen cân bằng với carbon monoxide và carbon dioxide, mà hai chất này thì có rất nhiều. Chính chúng ấn định điện áp, và áp suất oxygen là một cách để nói ra điều đó.

## Ngón tay trong ống xả {#sec:hop-car}

Phần lớn xe hơi chạy xăng có một bức tường như thế. Đó là một ngón tay nhỏ bằng gốm, bịt kín một đầu, và nó đứng trong ống xả. Khí thải ở bên ngoài, còn bên trong là không khí [@wikipediaoxygensensor2026].

::: figure fig:hop-car {fig=m2-11-sensor-in-a-car width=1}
Cảm biến oxygen của một chiếc xe, vẽ như đã cắt mở. Hình không theo đúng tỉ lệ.
:::

Vì sao một chiếc xe đo oxygen? Bộ xúc tác phía sau động cơ phải làm hai việc. Nó đốt carbon monoxide, và việc này cần oxygen. Nó cũng lấy oxygen ra khỏi các nitrogen oxide, và việc này chỉ chạy khi có ít oxygen. Cả hai chỉ cùng chạy khi xăng và không khí vừa khớp nhau. Vì vậy một máy tính đọc điện áp nhiều lần trong một phút. Ở 0,2 V là thừa không khí, và nó thêm xăng. Ở 0,8 V là thừa xăng, và nó bớt đi. Mức nhắm đến là gần 0,45 V [@wikipediaoxygensensor2026].

Từ 0,2 đến 0,8 V, áp suất oxygen thay đổi mười hai luỹ thừa của mười, trong khi động cơ chỉ được thêm một chút xăng. Vì vậy cảm biến giống như một công tắc, và vì vậy nó tìm đúng tỉ lệ pha trộn giỏi đến thế. Chiếc xe đầu tiên có cảm biến này ra đời năm 1976.

Ngón tay này làm việc từ khoảng 316 °C trở lên [@wikipediaoxygensensor2026]. Bạn biết lí do. Khi lạnh, ngọn đồi quá cao, và tường chỉ là tường.

::: check chk:hop-no-electrons
1. Đồng hồ đo sẽ chỉ gì, nếu bức tường cho electron qua dễ như cho ion oxide?
2. Chất khí ở bên 2 có ít oxygen đi mười lần. Ở 1000 K điện áp thay đổi bao nhiêu?
3. Có người làm bức tường dày gấp đôi. Khi không có dòng điện chạy, điện áp có thay đổi không?
4. Bên nào trong @fig:hop-through là cực dương, và vì sao?
:::
