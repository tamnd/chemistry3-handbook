---
title: Một enzyme đã đầy
source: content/P4-chemical-kinetics/11-helpers/04-an-enzyme-that-is-full.md
source_hash: b0e6cef9
translator: agent:vi-2026-12
reviewed_by: ""
---

Bây giờ đến men. Cái sủi bọt trong cốc là việc của *catalase*, một enzyme. Đó là một protein có một cái túi, và trong cái túi ấy một phân tử peroxide tách ra (@sec:cat-pocket trong P2). Từ chỗ đó bạn đã biết dáng của định luật của nó: lúc đầu dốc, rồi thoải hơn, rồi gần như nằm ngang. Ở đây bạn học thêm ba điều. Định luật ấy từ đâu ra, từng bước một? Khi nào dùng nó là *hợp lí*? Và làm sao lấy được hai con số tốt từ những điểm phân tán?

## Hai giai đoạn và một cái túi {#sec:hel-one-pocket}

@fig:hel-enzyme-steps có toàn bộ mô hình. E là enzyme với cái túi trống, S là phân tử đi vào, và ES là cả cặp.

::: figure fig:hel-enzyme-steps {fig=p4-11-enzyme-steps width=1}
Mô hình có hai giai đoạn. S vào túi với $k_1$, và nó có thể lại đi ra với $k_{-1}$, hoặc biến thành P với $k_2$. Khi đó cái túi trống. Quanh mỗi giai đoạn sơ cấp có một cái khung.
:::

Nói bằng lời: cái túi trống và chờ, hoặc nó đầy và làm việc. Mỗi lúc nó chỉ làm được một việc. Nếu có ít S, enzyme chờ gần như suốt thời gian, và S gấp đôi thì lần chờ còn một nửa. Nếu có nhiều S, cái túi vừa trống là đã đầy. Khi đó thêm S không đem lại gì, vì không ai làm việc trên hai thứ cùng một lúc được.

Bạn thấy ở đây không có gì mệt đi cả. Enzyme làm việc với tốc độ tốt nhất khi nó đầy. Cái dừng lại là *phần được thêm* nhờ thêm S.

## Định luật trong sáu dòng {#sec:hel-six-lines}

P2 đã có định luật này, và ở đó ta đi đến nó bằng một lối ngắn (@der:cat-saturation). Năm 1913, Leonor Michaelis và Maud Menten tìm ra nó với một giả thiết, năm 1925 G. E. Briggs và J. B. S. Haldane tìm ra nó với một giả thiết tốt hơn [@briggs1925]. Giả thiết tốt hơn ấy là trạng thái dừng mà bạn biết từ bánh xe của chương trước.

::: derivation der:hel-briggs-haldane (Định luật của một enzyme) {lean="none: trạng thái dừng là một phép gần đúng, và các giới hạn của nó được thử bằng số trong mục này"}
*Dòng 1. Bản cân đối của cặp.* ES đến bằng một lối và đi bằng hai lối. Sau một khoảnh khắc đầu ngắn ngủi, hai bên bằng nhau:
$$ k_1[\mathrm{E}][\mathrm{S}] = (k_{-1} + k_2)[\mathrm{ES}]. $$

*Dòng 2. Cho ba hằng số một cái tên chung:*
$$ K_\mathrm{M} = \frac{k_{-1} + k_2}{k_1}, \qquad\text{nên}\qquad [\mathrm{E}][\mathrm{S}] = K_\mathrm{M}[\mathrm{ES}]. $$ {#eq:hel-km}

*Dòng 3. Đếm enzyme.* Nó trống hoặc đầy, không có gì khác:
$$ [\mathrm{E}] = [\mathrm{E}]_0 - [\mathrm{ES}]. $$

*Dòng 4. Đưa dòng 3 vào dòng 2, rồi giải ra cặp:*
$$ [\mathrm{ES}] = [\mathrm{E}]_0\,\frac{[\mathrm{S}]}{K_\mathrm{M} + [\mathrm{S}]}. $$ {#eq:hel-pair}

*Dòng 5. Sản phẩm đến từ cặp:* $r = k_2[\mathrm{ES}]$.

*Dòng 6. Đưa dòng 4 vào. Lúc bắt đầu, khi có ít enzyme, S tự do gần như là toàn bộ S mà bạn đã cho vào:*
$$ r_0 = \frac{r_\mathrm{max}[\mathrm{S}]_0}{K_\mathrm{M} + [\mathrm{S}]_0}, \qquad r_\mathrm{max} = k_2[\mathrm{E}]_0. $$ {#eq:hel-briggs-haldane}
:::

::: figure fig:hel-derive-in-six-lines {fig=p4-11-derive-in-six-lines width=1}
Phép suy ra vẽ thành một tấm bản đồ. Một bản cân đối, một lần đếm, một tốc độ. Hãy che bên phải lại rồi làm lại một lần.
:::

Dòng 6 có chữ "gần như" trong đó, và dòng 1 có chữ "sau một khoảnh khắc đầu ngắn ngủi". Những chữ ấy là cái giá của định luật. Hãy viết chúng ra cùng với nó.

::: law law:hel-briggs-haldane (Định luật của một enzyme và khi nào nó hợp lí) {lean="none: một phép gần đúng có nêu giới hạn"}
Một enzyme có một loại túi và một chất S tuân theo @eq:hel-briggs-haldane, nếu

1. có ít enzyme: $[\mathrm{E}]_0 \ll K_\mathrm{M} + [\mathrm{S}]_0$;
2. khoảnh khắc đầu đã qua, nó kéo dài khoảng $1/(k_1(K_\mathrm{M} + [\mathrm{S}]_0))$;
3. vẫn còn là lúc đầu, nên S gần như chưa giảm và có ít P.

Ở $[\mathrm{S}]_0 = K_\mathrm{M}$, enzyme đầy một nửa, và tốc độ bằng một nửa $r_\mathrm{max}$.
:::

(Thường thì $k_2$ là một thứ pha trộn của nhiều giai đoạn. Khi đó nó có tên là $k_\mathrm{cat}$, và nó là số vòng mà một enzyme đầy đi được trong một giây.)

@fig:hel-curve-with-two-numbers cho thấy hai con số ngồi ở đâu trên đường cong. Đường cong đến gần đỉnh của nó một cách chậm chạp. Ở $[\mathrm{S}] = 9K_\mathrm{M}$ nó có 90 phần trăm, và để có 99 phần trăm bạn cần $99K_\mathrm{M}$. Vì vậy không ai đọc $r_\mathrm{max}$ từ điểm cuối cùng.

::: figure fig:hel-curve-with-two-numbers {fig=p4-11-curve-with-two-numbers width=1}
Tốc độ theo S, cả hai đều chia cho hằng số thuộc về nó. Đỉnh là $r_\mathrm{max}$, và ở $K_\mathrm{M}$ bạn đã lên được nửa chừng. Đường gạch là độ dốc lúc đầu, $r_\mathrm{max}/K_\mathrm{M}$.
:::

Lại là một vòng! Hãy lấy hai đầu của @eq:hel-briggs-haldane và viết nghịch đảo:
$$ t_\mathrm{turn} = \frac{[\mathrm{E}]_0}{r_0} = \frac{K_\mathrm{M}}{k_\mathrm{cat}[\mathrm{S}]} + \frac{1}{k_\mathrm{cat}}. $$ {#eq:hel-enzyme-turn}
Phần thứ nhất là thời gian chờ S. Phần thứ hai là thời gian làm việc. Thêm S thì phần thứ nhất ngắn đi còn phần thứ hai để nguyên. Và bậc theo S là phần của việc chờ, $K_\mathrm{M}/(K_\mathrm{M}+[\mathrm{S}])$. Nó đi từ một xuống 0, như ở @sec:hel-who-waits.

::: example ex:hel-peroxide (Câu hỏi ở trang đầu)
Bạn có peroxide 3 phần trăm. Đó là 30 g trong một lít, tức là $30/34{,}0$ = 0,88 mol/L. Trong mỗi cốc bạn thêm 10 mL nước có men vào 40 mL, nên nó thành 0,71 mol/L. Cứ cho là men đầy một nửa ở 0,40 mol/L. (Con số này là tự đặt ra. Với men của bạn, không ai biết nó trước khi bạn đo.) Tăng gấp đôi thì được gì?

Đi từ $[\mathrm{S}]$ đến $2[\mathrm{S}]$, định luật cho số lần tăng
$$ \frac{r(2[\mathrm{S}])}{r([\mathrm{S}])} = 2\,\frac{K_\mathrm{M} + [\mathrm{S}]}{K_\mathrm{M} + 2[\mathrm{S}]}. $$

| Nồng độ ghi trên nhãn peroxide | Trong cốc, mol/L | Số lần tăng của tốc độ |
| --- | --- | --- |
| 0,38 đến 0,75 phần trăm | 0,088 đến 0,18 | 1,7 |
| 0,75 đến 1,5 phần trăm | 0,18 đến 0,35 | 1,5 |
| 1,5 đến 3 phần trăm | 0,35 đến 0,71 | 1,4 |

Vậy câu trả lời là *chưa đến gấp đôi*, và ngày càng ít hơn. Và nó không bao giờ xuống dưới một: trong định luật này, một enzyme đầy không chậm đi. Trong một cái cốc thật thì có thể, và @sec:hel-a-top nói vì sao.
:::

## Khi nào định luật là hợp lí? {#sec:hel-fair}

@fig:hel-four-curves có bốn nồng độ của một lần chạy, tính từ ba giai đoạn mà không dùng phép gần đúng nào. Hãy nhìn những mili giây đầu tiên. Cặp ES tích lại, rồi nó giữ nguyên mức trong khi S giảm từ từ. *Trạng thái dừng chính là đoạn nằm ngang ấy.* Nó không phải là một cân bằng, vì S đi qua nó suốt.

::: figure fig:hel-four-curves {fig=p4-11-four-curves-of-an-enzyme width=1}
E, ES, S và P theo thời gian. Bên trái: 40 mili giây đầu tiên. Bên phải: hai phút. Tính từ ba giai đoạn, với các hằng số tự đặt ra: $k_1 = 10^6$ L/(mol s), $k_{-1} = k_2$ = 50 mỗi giây, $[\mathrm{S}]_0 = K_\mathrm{M} = 10^{-4}$ mol/L và enzyme ít hơn một nghìn lần.
:::

Khoảnh khắc đầu kéo dài 5 ms, và một nửa S đã hết sau 24 s. Hai thời gian ấy hơn kém nhau khoảng năm nghìn lần. Vì thế bạn có thể nói "lúc đầu" mà nghĩ đến một phút.

Với *nhiều* enzyme thì cái gì sai đi? Khi đó một phần đáng kể của S ngồi trong các túi, và S tự do ít hơn lượng bạn đã cho vào. Bạn có thể đếm đúng điều này.

::: example ex:hel-fair (Bao nhiêu enzyme là ít?)
Cho $[\mathrm{S}]_0 = K_\mathrm{M}$. Các cặp lấy S ra khỏi nước. Muốn đếm đúng ES thì phải giải một phương trình bậc hai, và khi có ít enzyme, tốc độ lúc đầu thấp hơn định luật nói một phần là
$$ \text{sai lệch} \approx \frac{[\mathrm{E}]_0K_\mathrm{M}}{(K_\mathrm{M} + [\mathrm{S}]_0)^2}. $$ {#eq:hel-error}

| $[\mathrm{E}]_0/[\mathrm{S}]_0$ | Sai lệch của định luật |
| --- | --- |
| 0,001 | 0,025 phần trăm |
| 0,01 | 0,25 phần trăm |
| 0,1 | 2,5 phần trăm |
| 1 | 24 phần trăm |

Ở ba hàng đầu, không ai đo được sai lệch ấy. Ở hàng cuối, định luật sai. Và không phải chỉ $[\mathrm{S}]_0$ mới đáng kể. Với $[\mathrm{S}]_0 = 10K_\mathrm{M}$ và lượng enzyme bằng $K_\mathrm{M}$, sai lệch chỉ là 0,9 phần trăm. Vì thế trong điều kiện có một tổng.
:::

Một ống nghiệm có vài nanômol enzyme và vài micrômol S, nên ở đó định luật gần như lúc nào cũng hợp lí. Một tế bào sống có thể chứa đầy enzyme, và ở đó bạn phải kiểm tra (@fig:hel-is-it-fair).

::: figure fig:hel-is-it-fair {fig=p4-11-is-it-fair width=0.8}
Tốc độ lúc đầu thấp hơn định luật bao xa, theo lượng enzyme, cho ba lượng S. Cả hai trục đi theo luỹ thừa của mười. Ở phía dưới đường gạch, sai lệch chưa đến một phần trăm.
:::

Trong @fig:hel-saturate-it, bạn có thể vặn S và cả hai con số, và xem các túi đầy lên.

::: figure fig:hel-saturate-it {fig=p4-11-saturate-it width=1 interactive=saturate-it}
Hai mươi enzyme ở ba lượng S, và điểm trên đường cong cho mỗi lượng. Trên trang web, bạn chọn S, $K_\mathrm{M}$ và lượng enzyme.
:::

## Hai con số từ những điểm phân tán {#sec:hel-three-ways-to-read}

Bạn có tám tốc độ ở tám lượng S. Làm sao lấy được $r_\mathrm{max}$ và $K_\mathrm{M}$? Suốt một trăm năm người ta đã biến đường cong thành một đường thẳng trước, vì một cái thước kẻ làm được với đường thẳng. Có hai cách được ưa chuộng:
$$ \frac{1}{r} = \frac{1}{r_\mathrm{max}} + \frac{K_\mathrm{M}}{r_\mathrm{max}}\,\frac{1}{[\mathrm{S}]}, \qquad \frac{[\mathrm{S}]}{r} = \frac{K_\mathrm{M}}{r_\mathrm{max}} + \frac{1}{r_\mathrm{max}}\,[\mathrm{S}]. $$ {#eq:hel-two-lines}

Về mặt đại số, cả hai đều đúng. Với những điểm phân tán thì hai cách không hề ngang nhau. Cách thứ nhất biến tốc độ nhỏ nhất thành con số lớn nhất. *Mà tốc độ nhỏ nhất lại là cái bạn biết kém nhất.* Vậy điểm tệ nhất ngồi tít ở đầu mút của đường thẳng và kéo nó đi đâu tuỳ ý.

::: figure fig:hel-three-ways-to-read {fig=p4-11-three-ways-to-read width=1}
Ba cách đọc cùng những điểm tự đặt ra. Mỗi tốc độ có cùng độ không đảm bảo đo $u$ = 3, trên một đỉnh là 100. Bên trái: chính đường cong. Ở giữa: $[\mathrm{S}]/r$ theo $[\mathrm{S}]$. Bên phải: $1/r$ theo $1/[\mathrm{S}]$. Các vạch sai số vẫn là cùng một $u$, đã bị phép biến đổi làm khác đi.
:::

Tệ đến đâu? Chúng tôi cho một máy tính gieo 3000 bộ điểm như thế, tất cả đều từ $r_\mathrm{max}$ = 100 và $K_\mathrm{M}$ = 20, mỗi điểm có một sai lệch ngẫu nhiên cỡ 3. Bảng ghi hai phần ba ở giữa của các câu trả lời.

| Cách đọc | $r_\mathrm{max}$, đã cho 100 | $K_\mathrm{M}$, đã cho 20 |
| --- | --- | --- |
| Đường cong, bình phương tối thiểu | 97 đến 103 | 18 đến 22 |
| $[\mathrm{S}]/r$ theo $[\mathrm{S}]$ | 97 đến 104 | 18 đến 24 |
| $1/r$ theo $1/[\mathrm{S}]$ | 72 đến 152 | 10 đến 40 |

Và trong 8 của 100 bộ, cách thứ ba cho một tốc độ đỉnh *âm*. Vậy quy tắc rất đơn giản. Hãy khớp đường cong. Nếu bạn chỉ có giấy và một cái thước, hãy vẽ $[\mathrm{S}]/r$ theo $[\mathrm{S}]$, như @lab:cat-invertase đã làm. Hãy dùng bức hình thứ ba để *cho xem* một điều gì đó, đừng bao giờ dùng nó để đo.

Và hãy chọn các lượng S cho khéo. Bạn cần những điểm ở dưới $K_\mathrm{M}$, nơi độ dốc lên tiếng, và những điểm ở xa phía trên nó, nơi cái đỉnh lên tiếng. Tám điểm trên đoạn phẳng không biết gì về $K_\mathrm{M}$.

## Một đường cong, ba câu chuyện {#sec:hel-three-stories}

Đây là một lời cảnh báo đã một trăm tuổi. Ba cặp người tìm thấy cùng một đường cong, và mỗi cặp kể một câu chuyện khác về nó (@fig:hel-two-histories).

::: figure fig:hel-two-histories {fig=p4-11-two-histories width=1}
Ba câu chuyện, một đường cong. 1913: S và cái túi ở cân bằng, và $k_2$ chậm. 1914: S đi vào rồi không bao giờ đi ra nữa. 1925: không giả thiết điều nào cả. Chỉ có ý nghĩa của hằng số trong định luật là khác nhau.
:::

Năm 1913, Michaelis và Menten nói rằng E, S và ES ở cân bằng. Khi đó hằng số là $k_{-1}/k_1$. Năm 1914, Van Slyke và Cullen nói rằng S đã vào thì không bao giờ rời đi. Khi đó hằng số là $k_2/k_1$. Năm 1925, Briggs và Haldane chỉ ra rằng cả hai cho cùng một công thức, và hằng số thật là tổng của hai cái, $(k_{-1}+k_2)/k_1$. Họ viết điều ấy trên hai trang giấy, và một câu của họ đáng được đóng khung: từ diễn biến của phản ứng, bạn không thể biết $k_2$ lớn đến đâu so với $k_{-1}$.

Vậy $K_\mathrm{M}$ *không* phải là thước đo xem S ngồi trong túi chặt đến đâu, trừ khi bạn biết rằng $k_2$ nhỏ. Nó là lượng S mà ở đó enzyme đầy một nửa trong khi đang làm việc. Một đường cong khớp tốt không nói câu chuyện nào đúng. Nó nói những câu chuyện nào vẫn còn có thể đúng.

::: check chk:an-enzyme-that-is-full
1. Một enzyme có $r_\mathrm{max}$ = 12 và $K_\mathrm{M}$ = 3 theo một đơn vị nào đó. Tốc độ bằng bao nhiêu ở S = 1, ở S = 3 và ở S = 27?
2. Một vòng của một enzyme có $k_\mathrm{cat}$ = 100 mỗi giây dài bao lâu, khi S bằng $K_\mathrm{M}$? Phần nào của vòng là chờ?
3. Bạn dùng enzyme gấp đôi. Con số nào trong hai con số thay đổi?
4. Hãy đọc $r_\mathrm{max}$ và $K_\mathrm{M}$ của cả hai enzyme trong @fig:hel-check-two-numbers. Ở S nhỏ, enzyme nào nhanh hơn?
:::

::: figure fig:hel-check-two-numbers {fig=p4-11-check-two-numbers width=0.8}
Dành cho câu hỏi 4 của phần tự kiểm tra. Hai enzyme tự đặt ra, mỗi thứ cùng một lượng.
:::
