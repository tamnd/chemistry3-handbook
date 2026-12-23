---
title: Đường cong năm 1955
source: content/A1-quantitative-analysis/05-acid-base-titration/09-the-curve-of-1955.md
source_hash: 8a6abc84
translator: agent:vi-2026-12
reviewed_by: ""
---

## Mười chín điểm {#sec:abt-1955-points}

Bower và Bates không định chuẩn độ gì cả. Họ muốn có công thức pha những dung dịch có pH đã biết, từ 4,1 đến 5,9 với từng bậc 0,1. Với mỗi pH họ cho một thể tích $x$ của sodium hydroxide 0,1 mol/L. Thể tích ấy được thêm vào 50 mL potassium hydrogen phthalate 0,1 mol/L, và nước làm đầy bình đến 100 mL [@bower1955]. Các tác giả ước lượng rằng pH đúng đến 0,02. Câu hỏi của họ là "bao nhiêu base cho pH này?", và đó chính là câu hỏi ngược của ta. Vậy cái bảng của họ là một phép thử cho @eq:abt-volume, do những người chưa hề thấy chương này làm. Bạn cần bút chì, giấy kẻ ô và một máy tính bỏ túi, và bạn không chạm vào chất nào.

::: lab lab:abt-the-curve-of-1955 (Đường cong năm 1955) {kind=data data=clark-lubs-1955}

| pH | $x$, mL | pH | $x$, mL | pH | $x$, mL |
| --- | --- | --- | --- | --- | --- |
| 4,1 | 1,3 | 4,8 | 16,5 | 5,5 | 36,6 |
| 4,2 | 3,0 | 4,9 | 19,4 | 5,6 | 38,8 |
| 4,3 | 4,7 | 5,0 | 22,6 | 5,7 | 40,6 |
| 4,4 | 6,6 | 5,1 | 25,5 | 5,8 | 42,3 |
| 4,5 | 8,7 | 5,2 | 28,8 | 5,9 | 43,7 |
| 4,6 | 11,1 | 5,3 | 31,6 | | |
| 4,7 | 13,6 | 5,4 | 34,1 | | |

1. *Vẽ.* Hãy vẽ pH theo $x$. Đến chỗ kết thúc thì cần bao nhiêu mililít? Chỗ kết thúc có trong bảng không?
2. *Đọc.* Muối này còn một proton để cho. Ở $x$ nào thì một nửa số proton ấy đã đi, và pH ở đó là bao nhiêu?
3. *Tính.* Trong bình lúc nào cũng có 100 mL, nên cân bằng điện tích đơn giản hơn trước. Potassium và phthalate có 0,050 mol/L, và $x$ mL base mang đến $x \cdot 0{,}001$ mol/L sodium:
$$ x = 1000\,\bigl[(\bar{z} - 1)\cdot \qty{0.050}{} - \Delta\bigr] . $$
Các hằng số của phthalic acid là 2,950 và 5,408 [@harveyacpka2026]. Hãy tính $x$ cho pH 4,5; 5,0 và 5,5. So với bảng. Các điểm nằm trên hay dưới đường cong của bạn?
4. *Tìm chỗ kết thúc mà không nhìn thấy nó.* Hãy nhân mỗi số trong tám số $x$ cuối với $10^{-\mathrm{pH}}$. Vẽ các tích ấy theo $x$. Kẻ một đường thẳng qua chúng. Nó gặp trục ở đâu?
5. *Đường cong sai ở chỗ nào?* Hãy thử một thay đổi: một con số khác cho hằng số thứ hai. Con số nào đưa ba điểm của bạn về đúng với bảng?

:::

## So sánh {#sec:abt-1955-compare}

**Chỗ kết thúc.** 50 mL muối 0,1 mol/L cần 50 mL base 0,1 mol/L. Bảng dừng ở 43,7 mL, vì quá chỗ ấy cái bình là một dung dịch đệm kém, và không ai cần công thức pha nó.

**Ở giữa.** Nửa đường là 25 mL. Giữa 22,6 và 25,5 mL, pH đi từ 5,0 đến 5,1, nên ở 25 mL nó là 5,08. Bảng hằng số ghi 5,41.

**Đường cong tính ra.**

| pH | $\bar{z} - 1$ | $x$ tính ra, mL | $x$ năm 1955, mL |
| --- | --- | --- | --- |
| 4,5 | 0,083 | 4,1 | 8,7 |
| 5,0 | 0,273 | 13,6 | 22,6 |
| 5,5 | 0,551 | 27,5 | 36,6 |

Chỗ khác nhau này không nhỏ. Ở cùng một pH, bảng cần nhiều hơn đến 10 mL. Nói cách khác, ở cùng một $x$, pH đo được thấp hơn 0,2 đến 0,35.

**Đường thẳng.** Vì sao $x \cdot 10^{-\mathrm{pH}}$ lại cho một đường thẳng? Gần chỗ kết thúc, tỉ số của phần còn lại với phần đã xong là $(V_\mathrm{e} - x)/x$, và nó bằng $h/K_2$. Vậy
$$ x\,h = K_2\,(V_\mathrm{e} - x) . $$ {#eq:abt-gran}
Bên trái là thứ bạn tính được từ một số đọc. Bên phải là một đường thẳng đi xuống đến không ở $V_\mathrm{e}$, với độ dốc $-K_2$. Gunnar Gran, một nhà hoá học Thuỵ Điển, đã làm cho mẹo này trở nên nổi tiếng [@wikipediagran2026]. @fig:abt-gran có đường thẳng cho các điểm năm 1955.

::: figure fig:abt-gran {fig=a1-05-lab-1955-gran width=1}
Tám điểm cuối của bảng dưới dạng một đường thẳng. Nó gặp trục ở 50,2 mL, tuy số đọc cuối cùng ở 43,7 mL. Số liệu: [@bower1955].
:::

Đường thẳng qua tám điểm cuối gặp trục ở 50,2 mL. Như thế là đúng đến 0,4 phần trăm, mà không có số đọc nào ở gần chỗ kết thúc. Đường cong với vách đứng của nó nói "hãy nhìn vào đây", và nó cần các số đọc ở chỗ pH không yên. Đường thẳng dùng đoạn yên tĩnh và chỉ về chỗ kết thúc như một ngón tay.

**Độ dốc.** Nó là $-8{,}5 \times 10^{-6}$ mol/L, nên $\mathrm{p}K_2 = 5{,}07$. Đó không phải là 5,41 của bảng hằng số, mà lại đúng bằng pH ở nửa đường. Vậy các điểm kể cùng một câu chuyện với nhau. Nếu bạn đặt 5,08 vào phương trình thay cho 5,41, thì pH tính ra và bảng khác nhau trung bình 0,014 trên cả mười chín điểm. Con số ấy nhỏ hơn mức 0,02 mà các tác giả hứa.

Vậy hãy nghĩ xem phép thử này đã cho thấy điều gì. *Dạng* của phương trình là đúng, suốt cả con đường. Một con số trong đó không đúng với cái bình này. Hằng số trong bảng thuộc về thứ nước hầu như không có ion nào, còn trong cái bình này có nhiều ion: potassium, sodium, phthalate. Vì sao một acid lại cho proton của nó dễ hơn khi ở giữa một đám ion chẳng liên quan gì đến nó? Hãy giữ lấy câu hỏi này. Chương 6 bắt đầu với nó.

**Các điểm không nói được điều gì.** Chúng đến từ một phòng thí nghiệm và từ những bảng đã được làm trơn. Và không ai đo được 5,41 trong cái bình này, nên từ những con số này bạn không nói được số nào trong hai số là hằng số "thật". Cả hai đều thật, cho hai thứ nước khác nhau.

## Thay đổi một điều {#sec:abt-1955-change}

Hãy làm lại bước 4 với tám điểm *đầu* thay cho tám điểm cuối. Chúng có nằm trên một đường thẳng không? Không, và lí do ở trong @eq:abt-gran. Nó giả định rằng mỗi proton rời khỏi muối đều do base lấy đi. Ở pH 4,1, acid tự cho nước một phần proton mà chẳng ai xin, và ở đó cũng có một ít $\ce{H2A}$. Những chỗ nào của một phép chuẩn độ thì an toàn cho một đường thẳng, và những chỗ nào thì không?
