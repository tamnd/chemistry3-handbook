---
title: Hydrogen iodide
source: content/P6-statistical-thermodynamics/07-equilibrium-from-spectra/04-hydrogen-iodide.md
source_hash: f278c199
translator: agent:vi-2026-12
reviewed_by: ""
---

HD dễ ở một điểm: cái giếng ở hai vế là một. Bây giờ đến một phản ứng thật sự, với liên kết cũ đứt đi và liên kết mới sinh ra. $\ce{H2 + I2 <=> 2 HI}$ là một người bạn cũ. P4 đã theo nó đi tới và đi lui (@ex:ste-iodide-forward-back). Bây giờ ta chỉ hỏi nó dừng ở đâu.

## Mười một cái bình năm 1899 {#sec:keq-bulbs}

Max Bodenstein làm việc với những bình thuỷ tinh hàn kín. Lúc đầu, có bình chứa hydrogen iodide, có bình chứa hai đơn chất. Ông giữ chúng trong một bể nóng cho đến khi không còn gì thay đổi nữa, rồi đo xem phần nào của HI đã tách ra [@bodenstein1899]. Bài báo năm 1899 của ông ghi phần ấy cho mười một nhiệt độ từ 283 đến 508 °C. Đừng làm lại thí nghiệm này. Các khí ấy làm hại mắt và phổi, còn bình thuỷ tinh kín và nóng có hydrogen bên trong có thể vỡ tung.

::: figure fig:keq-flask {fig=p6-07-hydrogen-iodide-flask width=1}
Trong bình có gì ở 427 °C, cho 100 phân tử lúc đầu, tất cả đều là HI. Trong số đó 78 phân tử vẫn là HI. Các phân tử khác đã thành 11 $\ce{H2}$ và 11 $\ce{I2}$.
:::

Ở 427 °C, một phần $x = 0{,}2157$ của HI đã tách ra. Hai phân tử HI cho một $\ce{H2}$ và một $\ce{I2}$, vậy
$$ K = \frac{(1-x)^2}{(x/2)^2} = \frac{4\,(1-\qty{0.2157}{})^2}{\qty{0.2157}{}^2} = \qty{52.9}{}. $$ {#eq:keq-hi-measured}

## Năm con số cho một cái bình {#sec:keq-hi-parts}

::: example ex:keq-hydrogen-iodide (HI ở 427 °C)
$T = \qty{700.15}{K}$. Trước hết hãy dùng các công thức ngắn cho chuyển động quay, $T/\theta_\mathrm{r}$ cho HI và $T/(2\theta_\mathrm{r})$ cho hai chất kia.

*Khối lượng.* $(127{,}91^2/(2{,}0157\times253{,}80))^{3/2} = 180{,}9$. Ở vế có HI, cả hai phân tử đều nặng. Ở vế bên kia, $\ce{H2}$ gần như chẳng nặng gì.

*HI.* Quay $700{,}15/9{,}247 = 75{,}7$, dao động 1,010, cùng nhau 76,5.

*$\ce{H2}$.* Quay $700{,}15/(2\times85{,}35) = 4{,}10$, dao động 1,000.

*$\ce{I2}$.* Quay $700{,}15/(2\times0{,}0537) = 6521$, dao động 2,818, cùng nhau $1{,}838\times10^4$.

*Sàn.* $\Delta E_0 = \qty{-8.15}{kJ/mol}$, và $\mathrm{e}^{8150/(8{,}3145\times700{,}15)} = 4{,}06$.

Gộp lại:
$$ K = \qty{180.9}{}\times\frac{\qty{76.5}{}^2}{\qty{4.10}{}\times\qty{1.838}{}\times10^4}\times\qty{4.06}{} = 57. $$
Bodenstein có 52,9.

*Nhìn lại.* Năm con số từ 1 đến 18 000 phải gặp nhau để trúng số 53, và chúng trượt 8 %. Riêng khối lượng hoặc riêng $\ce{I2}$ cũng đủ làm hỏng kết quả một trăm lần.
:::

::: figure fig:keq-hi-parts {fig=p6-07-hi-in-parts width=1}
Các phần của $K$ cho hydrogen iodide ở 427 °C, vẽ thành các bước trên một trục của các thừa số. Hai phần lớn gần như triệt tiêu nhau.
:::

Thêm một lời về $\ce{I2}$. Nó có rất nhiều trạng thái quay đang mở, vì nó nặng và dài. Đó là lí do vế đầu không nghèo, dù các khối lượng đứng về phía HI. Một phân tử nặng thì có nhiều trạng thái, dù ở đâu.

## Khoảng hở từ đâu ra? {#sec:keq-hand-or-full}

Công thức ngắn cho $\ce{H2}$ là chỗ yếu. Các bậc của nó là 171 K trở lên, và ở 700 K thế không phải là nhỏ. Cái tổng theo mọi mức với các trọng số 1/4 và 3/4 cho 4,27 chứ không phải 4,10. Chỉ một bước này đưa 57 xuống 54,7. Với những hiệu chỉnh nhỏ cho các liên kết bị dãn ra và không phải là lò xo, ta được 54,4. Số ấy cao hơn số đo 3 %.

::: figure fig:keq-hand-full {fig=p6-07-hand-or-full width=1}
Mỗi bước cẩn thận hơn làm gì với $K$ ở 427 °C: các công thức ngắn, cái tổng đầy đủ cho $\ce{H2}$, và các tổng đầy đủ cho cả ba. Đường gạch là số đo.
:::

Đó là bài học của @ex:keq-short-formula-too-far nhìn từ phía bên kia. Ở đó, có người quên một chuyển động thức dậy muộn. Ở đây là một chuyển động đã thức, nhưng chưa tỉnh hẳn.

| °C | đo được | ngắn | đầy đủ | đầy đủ : đo được |
| ---: | -----: | -----: | -----: | -----: |
| 283 | 84,5 | 96,4 | 91,7 | 1,09 |
| 328 | 74,1 | 79,9 | 76,1 | 1,03 |
| 356 | 68,5 | 71,9 | 68,6 | 1,00 |
| 393 | 59,6 | 63,4 | 60,5 | 1,02 |
| 427 | 52,9 | 56,9 | 54,4 | 1,03 |
| 443 | 50,4 | 54,3 | 51,9 | 1,03 |
| 508 | 39,8 | 45,6 | 43,7 | 1,10 |

Table: Bảy trong số mười một nhiệt độ. Đo được: từ các phần đã tách trong [@bodenstein1899]. Hai cột kia là của chúng tôi.

::: figure fig:keq-bodenstein {fig=p6-07-hi-against-bodenstein width=1}
Cả mười một hằng số của năm 1899 và hai đường do chúng tôi tính.
:::

Các tổng đầy đủ lệch không quá 10 % ở mọi nhiệt độ, và không quá 4 % giữa 302 và 443 °C. Ở cả hai đầu, các số đo thấp hơn của chúng tôi từ 7 đến 10 %. Một lỗi của sàn không làm được việc này. Nó đẩy mọi điểm về cùng một phía, các điểm lạnh nhiều hơn các điểm nóng một chút. Ở đây hai đầu đều lệch, còn khoảng giữa thì không. Vậy hai đầu là do điều khác. Với những bình lạnh nhất, chính Bodenstein đã nghi ngờ nhiệt độ và lượng iodine (@lab:ste-the-iodide-of-1899). Với những bình nóng nhất thì chúng tôi không biết.

## Một lời thành thật về cái sàn {#sec:keq-hi-honest}

Số 8,15 kJ/mol từ đâu ra? Chúng tôi lấy nó từ một bảng nhiệt [@cox1989]: $2\times(26{,}50 - 8{,}66) - (0 - 8{,}47) - (62{,}42 - 10{,}12)$ kJ/mol. Mỗi dấu ngoặc là một nhiệt tạo thành ở 298 K trừ đi phần nhiệt trên đường đi lên từ 0 K. Cuốn sách về phổ không giúp được ở đây. Nó nói rằng năng lượng làm đứt HI mà nó ghi cũng được tính từ một nhiệt tạo thành [@huberherzberg2026].

Vậy hằng số này không hoàn toàn đến từ ánh sáng. Khối lượng, chuyển động quay và dao động thì có, nhưng cái sàn đến từ một cái bình. Bảng nhiệt ghi $\pm0{,}10$ kJ/mol cho HI. Với hai HI là 0,2, và ở 427 °C điều đó dời $K$ đi 3,5 %. Chúng tôi không tìm ra nhiệt ấy đã được đo thế nào. Nếu trong đó có một hằng số như của Bodenstein thì phép thử của chúng tôi yếu hơn vẻ ngoài của nó.

::: check chk:keq-largest-factor
@fig:keq-check-factor liệt kê năm phần của cái bình, mỗi phần kèm mức sai có thể có của nó. Một người bạn tìm được $K = 80$ ở 427 °C. Bạn sẽ kiểm tra phần nào trước, và phần nào sau cùng?
:::

::: figure fig:keq-check-factor {fig=p6-07-check-the-largest-factor width=1}
Năm phần của $K$ cho hydrogen iodide ở 427 °C, và điều gì có thể sai ở mỗi phần.
:::
