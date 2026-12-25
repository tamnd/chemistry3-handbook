---
title: Hai phản ứng cùng một lúc
source: content/P3-chemical-thermodynamics/12-the-balance-point/05-two-reactions-at-once.md
source_hash: 776868e4
translator: agent:vi-2026-12
reviewed_by: ""
---

Khi hơi nước thổi qua than nóng đỏ, một chất khí cháy được bay ra. Đã có thời cả những thành phố được thắp sáng bằng thứ khí như thế. Trong lớp than có hai việc xảy ra:
$$ \ce{C(s) + H2O(g) <=> CO(g) + H2(g)}, $$ {#eq:ext-steam-carbon}
$$ \ce{CO(g) + H2O(g) <=> CO2(g) + H2(g)}. $$ {#eq:ext-shift-again}
Phản ứng thứ hai là người bạn cũ của chúng ta. Nó dùng $\ce{CO}$ do phản ứng thứ nhất làm ra, và cả hai dùng chung một chỗ hơi nước. Bạn tính phản ứng nào trước?

Không phản ứng nào cả. Nếu bạn giải phản ứng thứ nhất thì phản ứng thứ hai làm hỏng cân bằng của nó. Nếu sau đó bạn giải phản ứng thứ hai thì phản ứng thứ nhất lại lệch. Ta cần điểm thấp nhất của một mặt có hai hướng.

## Một bản đồ thay cho một con đường {#sec:ext-two-reactions}

Hãy cho mỗi phản ứng một độ tiến triển riêng, $\xi_1$ và $\xi_2$. Bây giờ một hỗn hợp là một điểm trên bản đồ, và $G_\mathrm{sys}$ là độ cao của mặt đất ở điểm ấy.

::: derivation der:ext-two-slopes (Hai phản ứng, hai độ dốc, một điểm thấp nhất)
Hệ kín, ở nhiệt độ và áp suất không đổi. Hai phản ứng có thể chạy trong hệ.

*Bước 1.* Mỗi lượng chất thay đổi do cả hai phản ứng, và các thay đổi cộng lại:
$$ \mathrm{d}n_\mathrm{B} = \nu_{\mathrm{B},1}\,\mathrm{d}\xi_1 + \nu_{\mathrm{B},2}\,\mathrm{d}\xi_2. $$

*Bước 2.* Đưa biểu thức này vào $\mathrm{d}G_\mathrm{sys} = \sum\mu_\mathrm{B}\,\mathrm{d}n_\mathrm{B}$, rồi sắp theo hai độ tiến triển. Trước mỗi độ tiến triển là tổng mà ta đã biết từ @eq:ext-slope:
$$ \mathrm{d}G_\mathrm{sys} = \Delta G_1\,\mathrm{d}\xi_1 + \Delta G_2\,\mathrm{d}\xi_2. $$ {#eq:ext-two-slopes}

*Bước 3.* Hai độ tiến triển có thể thay đổi độc lập với nhau. Nếu $\Delta G_1$ khác không thì một bước nhỏ ở $\xi_1$ với $\mathrm{d}\xi_2 = 0$ sẽ làm $G_\mathrm{sys}$ giảm theo một trong hai chiều. Với $\Delta G_2$ cũng vậy. Do đó ở điểm thấp nhất, *cả hai* đều bằng không.

*Bước 4.* Với mỗi phản ứng, bốn dòng của @der:ext-k-from-g vẫn đúng, không phải đổi gì. Vậy $Q_1 = K_1$ và $Q_2 = K_2$ trong cùng một hỗn hợp.
:::

::: lean der:ext-two-slopes
**Máy tính đã kiểm tra điều này.** Phần dẫn giải cho thấy rằng ở điểm thấp nhất, mọi độ dốc đều bằng không. Lean đã kiểm tra chiều ngược lại, chứ không kiểm tra chiều này. Có thể có bao nhiêu khí lí tưởng cũng được ở trên bao nhiêu chất rắn tinh khiết cũng được, và bao nhiêu phản ứng cùng chạy cũng được. Nếu trong một hỗn hợp mọi độ dốc đều bằng không, và ở đó không thiếu khí nào, thì mọi hỗn hợp khí khác mà các phản ứng tạo ra được đều nằm cao hơn, nên không có điểm thấp nhất thứ hai. Có một điều được đưa vào: mỗi phân tử khí có ít nhất một nguyên tử không bao giờ đi vào chất rắn. Ở trên carbon, đó là các nguyên tử H và O. Lean không kiểm tra rằng có một điểm mà mọi độ dốc đều bằng không.
:::

@fig:ext-two-valleys-at-once là bản đồ của vùng đất này khi hơi nước đi qua carbon nóng.

::: figure fig:ext-two-valleys-at-once {fig=p3-12-two-valleys-at-once width=1 interactive=two-valleys-at-once}
Năng lượng Gibbs của một mol hơi nước trên carbon ở 1 bar, vẽ như một bản đồ với những đường cùng độ cao. Càng sang phải, càng nhiều carbon phản ứng, và càng lên trên, càng nhiều $\ce{CO}$ đi tiếp thành $\ce{CO2}$. Có một điểm thấp nhất.
:::

Vùng đất này là một cái bát duy nhất. Lí do là lí do ở @sec:ext-one-minimum: mỗi số hạng trộn lẫn đều cong lên, và tổng của những số hạng như thế cũng vậy.

## Chất khí từ than {#sec:ext-steam-on-carbon}

::: example ex:ext-steam-on-carbon (Hơi nước trên carbon nóng ở 1000 K)
Hệ là một mol hơi nước với carbon thừa đủ, ở 1000 K và 1 bar. Chỉ hai phản ứng ở trên chạy được. Khi cân bằng, trong khí có gì?

Các bảng JANAF cho [@janaf1998]
<!-- chb:allow N006 the values are those of the JANAF tables, which are the source of this chapter; chb takes another table -->
$$ \Delta G^\circ_1 = -\qty{200.275}{} + \qty{192.590}{} = \qty{-7.685}{kJ/mol}, \qquad K_1 = \mathrm{e}^{\qty{7.685}{}/\qty{8.314}{}} = \qty{2.520}{}, $$
<!-- chb:allow N007 the values are those of the JANAF tables at 1000 K, printed in the chapter -->
$$ \Delta G^\circ_2 = \qty{-3.021}{kJ/mol}, \qquad K_2 = \qty{1.438}{}. $$
Carbon là một chất rắn tinh khiết và được tính là 1.

*Bốn áp suất chưa biết cần bốn phương trình.* Hai phương trình là hai hằng số, với mọi áp suất tính bằng bar:
$$ \frac{p(\ce{CO})\,p(\ce{H2})}{p(\ce{H2O})} = \qty{2.520}{}, \qquad \frac{p(\ce{CO2})\,p(\ce{H2})}{p(\ce{CO})\,p(\ce{H2O})} = \qty{1.438}{}. $$
Phương trình thứ ba là sổ của các nguyên tử. Toàn bộ hydrogen và oxygen đi vào dưới dạng hơi nước, cứ hai H thì có một O. Tính chung cả khối khí, điều đó vẫn phải đúng:
$$ p(\ce{H2O}) + p(\ce{H2}) = p(\ce{H2O}) + p(\ce{CO}) + 2p(\ce{CO2}), \quad\text{vậy}\quad p(\ce{H2}) = p(\ce{CO}) + 2p(\ce{CO2}). $$
Phương trình thứ tư là tổng, 1 bar.

*Chỉ cần một ẩn số.* Lấy tỉ số $r = p(\ce{H2O})/p(\ce{H2})$. Hằng số thứ nhất cho $p(\ce{CO}) = 2{,}520\,r$. Hằng số thứ hai cho $p(\ce{CO2}) = 1{,}438\,r\,p(\ce{CO}) = 3{,}624\,r^2$. Các nguyên tử cho $p(\ce{H2}) = 2{,}520\,r + 7{,}248\,r^2$, và rồi $p(\ce{H2O}) = r\,p(\ce{H2})$. Vậy ta đoán $r$ rồi nhìn tổng.

| $r$ | $p(\ce{H2})$ | $p(\ce{CO})$ | $p(\ce{CO2})$ | $p(\ce{H2O})$ | tổng |
| ------ | ------ | ------ | ------ | ------ | ------ |
| 0,1400 | 0,4949 | 0,3528 | 0,0710 | 0,0693 | 0,9880 |
| 0,1500 | 0,5411 | 0,3780 | 0,0815 | 0,0812 | 1,0818 |
| 0,1413 | 0,5008 | 0,3561 | 0,0724 | 0,0708 | 1,0000 |

Chất khí có 50 phần trăm hydrogen, 36 phần trăm $\ce{CO}$, 7 phần trăm $\ce{CO2}$ và 7 phần trăm hơi nước.

*Cách thứ hai.* Lấy phương trình thứ nhất trừ đi phương trình thứ hai. Ta được một phản ứng thứ ba, $\ce{C(s) + CO2(g) <=> 2CO(g)}$. Năng lượng Gibbs của nó là $-7{,}685 + 3{,}021 = \qty{-4.664}{kJ/mol}$, và $K_3 = \mathrm{e}^{4{,}664/8{,}314} = 1{,}752$. Ta chưa hề dùng đến nó. Trong hỗn hợp của ta, $p(\ce{CO})^2/p(\ce{CO2}) = 0{,}3561^2/0{,}0724 = 1{,}75$. Nó tự cân bằng.
:::

Ta đã bỏ qua một thứ. Khi carbon và hydrogen ở chung một bình, methane cũng có thể được tạo thành: $\ce{C + 2H2 <=> CH4}$. Ở 1000 K, các bảng có +19,492 kJ/mol cho phản ứng ấy, vậy $K = 0{,}096$. Với lượng hydrogen của ta, nó cho khoảng 2 phần trăm methane. Số này nhỏ, và ở 1000 K ta được bỏ qua. Ở 700 K, bỏ qua là sai. Một chương trình chỉ tìm thấy những chất mà bạn kể cho nó.

Cũng phép tính ấy ở từng nhiệt độ cho @fig:ext-steam-on-carbon.

::: figure fig:ext-steam-on-carbon {fig=p3-12-steam-on-carbon width=1}
Chất khí trên carbon nóng, từ một mol hơi nước ở 1 bar, không kể methane. Ở 600 K, phần lớn hơi nước vẫn còn. Trên 1200 K, gần như tất cả đã trở thành $\ce{CO}$ và hydrogen. Tính từ các bảng JANAF.
:::

Phần của $\ce{CO2}$ lúc đầu đi lên rồi đi xuống. Không một phản ứng đơn lẻ nào làm được như thế. Ở 800 K, phản ứng thứ hai lấy phần lớn $\ce{CO}$. Khi nóng hơn, phản ứng thứ nhất và thứ ba thắng, và $\ce{CO2}$ đi qua than để trở lại thành $\ce{CO}$.

$\ce{CO}$ không màu, không mùi, và nó làm chết người. Một chất khí như thế này phải ở trong nhà máy có thiết bị báo động, và không bao giờ đốt than trong nhà, trong ga ra hay trong lều.

## Có bao nhiêu phản ứng tự do? {#sec:ext-count}

Ta có ba phương trình và đã dùng hai. Làm sao biết trước con số này? Hãy đếm xem các nguyên tử còn để ngỏ bao nhiêu. Trong bình có năm chất: C, $\ce{H2O}$, $\ce{CO}$, $\ce{CO2}$ và $\ce{H2}$. Năm lượng chất có thể thay đổi. Nhưng ba nguyên tố giữ nguyên số nguyên tử, và mỗi nguyên tố lấy đi một bậc tự do. Còn lại $5 - 3 = 2$.

@fig:ext-count-independent đếm như vậy cho bốn cái bình.

::: figure fig:ext-count-independent {fig=p3-12-count-independent width=1}
Có bao nhiêu phản ứng độc lập: số chất trừ đi số nguyên tố. Bốn cái bình.
:::

Quy tắc này hỏng khi hai nguyên tố luôn đi cùng nhau. Trong xi lanh khí của chúng ta với $\ce{CO}$, $\ce{H2O}$, $\ce{CO2}$ và $\ce{H2}$, có $4 - 3 = 1$, và thế là đúng. Trong một bình cầu có $\ce{N2O4}$ và $\ce{NO2}$, quy tắc nói $2 - 2 = 0$, dù có một phản ứng đang chạy. Ở đó nitơ và oxygen luôn đi với nhau theo tỉ lệ một trên hai, nên hai cuốn sổ chỉ là một, và $2 - 1 = 1$.

Bạn lấy *hai phản ứng nào* trong ba cũng được. Cặp nào cũng trải ra cùng một bản đồ, và điểm thấp nhất vẫn ở chỗ cũ.

## Mỗi nguyên tố một giá {#sec:ext-element-prices}

Với ba mươi chất thì không ai viết các phản ứng ra nữa. Có một cách ngắn hơn để nói cân bằng là gì. Ở điểm thấp nhất của @ex:ext-steam-on-carbon, hãy tính giá của khí hydrogen rồi chia nó làm hai nửa:
$$ \mu_\mathrm{H} = \tfrac{1}{2}\,\mu(\ce{H2}) = \tfrac{1}{2} \times \qty{8.314}{}\,\ln \qty{0.5008}{} = \qty{-2.875}{kJ/mol}. $$
Carbon là một nguyên tố tinh khiết, nên $\mu_\mathrm{C} = 0$. Từ $\ce{CO}$, ta có giá của nguyên tử oxygen:
$$ \mu_\mathrm{O} = \mu(\ce{CO}) - \mu_\mathrm{C} = -\qty{200.275}{} + \qty{8.314}{}\,\ln \qty{0.3561}{} = \qty{-208.86}{kJ/mol}. $$
Bây giờ hãy *đoán trước* giá của $\ce{CO2}$: gấp đôi giá của oxygen, −417,72. Còn tính từ bảng? $-395{,}886 + 8{,}314\,\ln 0{,}0724 = -417{,}72$. Hơi nước phải có giá $2 \times (-2{,}875) - 208{,}86 = -214{,}61$, và nó có $-192{,}590 + 8{,}314\,\ln 0{,}0708 = -214{,}61$.

Vậy khi cân bằng, mỗi nguyên tố có một giá, và mỗi phân tử có giá bằng tổng giá các nguyên tử của nó. Nếu một phân tử đắt hơn các nguyên tử của nó ở nơi khác thì tháo nó ra để làm thứ khác sẽ có lời.

Một chương trình làm việc như thế (@fig:ext-how-a-program-does-it). Bạn cho nó nhiệt độ, áp suất, các nguyên tử và một danh sách chất cùng $\mu^\circ$ của chúng. Nó bắt đầu từ một hỗn hợp nào đó có đúng số nguyên tử. Rồi nó đi xuống dốc trong $G_\mathrm{sys}$ mà không bao giờ làm mất một nguyên tử nào. Nó kết thúc khi mọi phân tử đều đồng ý về giá của các nguyên tố. Không ai kể cho nó một phản ứng nào. Trong khí lí tưởng chỉ có một cái bát, nên nó không thể dừng ở một cái bát sai. Với những dung dịch không lí tưởng có thể có nhiều hơn một cái, và khi đó chỗ bắt đầu là quan trọng.

::: figure fig:ext-how-a-program-does-it {fig=p3-12-how-a-program-does-it width=1}
Điểm thấp nhất mà không cần phản ứng nào. Đường gấp khúc là lối đi đơn giản nhất cho hơi nước trên carbon: trước tiên dọc một độ tiến triển, rồi dọc độ tiến triển kia. Một chương trình tốt đi lối ngắn hơn.
:::

::: check chk:two-reactions
1. @fig:ext-check-two-reactions cho thấy một bản đồ với những đường cùng độ cao và bốn điểm. Ở điểm nào cả hai phản ứng đều cân bằng? Ở điểm nào chỉ có phản ứng thứ nhất cân bằng?
2. Một chất khí chứa $\ce{SO2}$, $\ce{SO3}$ và $\ce{O2}$. Có bao nhiêu phản ứng độc lập?
3. Trong chất khí của @ex:ext-steam-on-carbon, có người cho thêm carbon. Điều gì thay đổi?
4. Bạn tính một ngọn lửa với các chất $\ce{CO2}$, $\ce{H2O}$, $\ce{N2}$ và $\ce{O2}$, và không thấy khí độc nào trong đó. Yên lòng như thế thì sai ở đâu?
:::

::: figure fig:ext-check-two-reactions {fig=p3-12-check-two-reactions width=0.85}
Dùng cho câu 1. Những đường cùng độ cao của $G_\mathrm{sys}$ trên độ tiến triển của hai phản ứng, với bốn điểm.
:::
