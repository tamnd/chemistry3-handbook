---
title: Argon cho biết các con số của nó
source: content/P6-statistical-thermodynamics/10-when-molecules-feel-each-other/04-argon-gives-its-numbers.md
source_hash: 5a833d82
translator: agent:vi-2026-12
reviewed_by: ""
---

Đến đây bạn vẫn đi từ một cặp đến chất khí. Nhưng chưa ai từng đặt hai nguyên tử argon lên cân. Cái mà bạn có là chất khí. Bạn có đi ngược con đường ấy được không?

## Ba con số từ chín con số {#sec:vir-three-numbers}

Bạn biết chín giá trị của $B(T)$, và bạn tìm $d$, $\lambda$ và $\varepsilon$ của @eq:vir-square-well. Mỗi con số có chỗ riêng của nó trên đường cong.

- *Đầu nóng* cho biết kích thước. Ở đó ngọn đồi thấp, và $B(T)$ đến gần $b$.
- *Chỗ bằng không* cho biết độ sâu, nếu đã biết bề rộng. Ở đó ngọn đồi lớn bằng cái hố.
- *Đầu lạnh* tách được độ sâu và bề rộng. Ở đó một thung lũng sâu và hẹp được thêm nhiều hơn hẳn một thung lũng nông và rộng.

Bạn làm được việc này bằng bút chì, và bài thực hành với dữ liệu của chương này làm như thế. Một chương trình thì làm bằng cách thử: nó thay đổi ba con số cho đến khi tổng bình phương của chín độ lệch là nhỏ nhất. Nó tìm ra 0,304 nm; 1,69 và 96 K. Chúng tôi dùng các con số tròn hơn là 0,307 nm; 1,70 và 93 K, vì chúng khớp gần tốt như thế.

::: example ex:vir-argon-well (Trả lại chín con số)
Với 0,307 nm; 1,70 và 93 K, thung lũng cho các giá trị sau, tính bằng cm³/mol:

| $T$, K | 100 | 150 | 200 | 273,15 | 300 | 400 | 500 | 600 | 700 |
| ------------- | -----: | ----: | ----: | -----: | ----: | ---: | ---: | ---: | ---: |
| thung lũng | −182,6 | −86,2 | −48,0 | −21,4 | −15,4 | −0,9 | 7,3 | 12,6 | 16,2 |
| bảng số | −182,7 | −86,3 | −48,0 | −21,2 | −15,2 | −0,8 | 7,0 | 11,9 | 15,1 |

*Hãy kiểm tra một giá trị.* Ở 100 K, thừa số là $\mathrm{e}^{0{,}93} = 2{,}535$. Ngọn đồi bằng $3{,}913\times1{,}535 = 6{,}005$ lần cái hố, và $36{,}49\times(1 - 6{,}005) = -182{,}6$.

*Nhìn lại.* Bảy trong chín giá trị khớp nhau trong khoảng 0,3. Hai giá trị nóng nhất cao quá 0,7 và 1,1. @fig:vir-misfit vẽ từng độ lệch một.
:::

::: figure fig:vir-three-from-nine {fig=p6-10-three-numbers-from-nine width=1}
Chín điểm của argon [@nistgas2026], và đường cong của thung lũng vách thẳng.
:::

::: figure fig:vir-misfit {fig=p6-10-misfit-of-the-well width=1}
Giá trị của thung lũng trừ đi giá trị của bảng số. Khi nóng, thung lũng chỉ lệch về một phía.
:::

Hãy nhìn đường đi của các độ lệch. Chúng không rải rác một cách ngẫu nhiên. Chúng lớn dần theo nhiệt độ. Đó là một lời nhắn. Trong chất khí nóng, các nguyên tử lao vào nhau mạnh hơn, và chúng đến gần nhau hơn 0,307 nm một chút. Bức tường thật thì lún xuống, còn bức tường của ta thì không. Vì thế $B(T)$ đo được tụt lại sau thung lũng. *Độ lệch có quy luật cho bạn biết mô hình đã bỏ quên điều gì.*

## Một đường cong trơn với hai con số {#sec:vir-smooth}

Bức tường biết lún thì có đường cong của Tập P1 (@mod:sti-well). Ở đây ta viết nó theo dạng mà phần lớn các bảng dùng:
$$ u(r) = 4\varepsilon_\mathrm{p}\left[\left(\frac{\sigma_\mathrm{p}}{r}\right)^{12} - \left(\frac{\sigma_\mathrm{p}}{r}\right)^{6}\right]. $$ {#eq:vir-smooth}
Ở khoảng cách $\sigma_\mathrm{p}$, năng lượng bằng không, và $\varepsilon_\mathrm{p}$ là độ sâu của thung lũng. (Các sách khác viết cả hai chữ mà không có chỉ số.) Điểm thấp nhất ở $\sqrt[6]{2}\,\sigma_\mathrm{p}$, và đó là $r_0$ của Tập P1. Với đường cong này, không có công thức ngắn nào cho $B(T)$. Một chương trình cộng các lớp của @eq:vir-b-of-t.

::: example ex:vir-smooth-curve (Hai con số cho chín điểm)
Phép khớp của chúng tôi có $\sigma_\mathrm{p} = \qty{0.3486}{nm}$ và $\varepsilon_\mathrm{p}/k = \qty{118}{K}$. Chín giá trị là −180,6; −88,2; −49,7; −22,0; −15,6; −0,4; 8,1; 13,4 và 17,0 cm³/mol.

*So sánh.* Độ lệch lớn nhất là 2,1, ở 100 K. Thung lũng vách thẳng làm tốt hơn. Nhưng nó có ba con số để chỉnh, còn đường cong này chỉ có hai.

*Thung lũng.* Điểm thấp nhất của nó nằm ở $\sqrt[6]{2}\times\qty{0.3486}{nm} = \qty{0.391}{nm}$.
:::

@fig:vir-smooth-square vẽ hai năng lượng cạnh nhau, và hai đường cong $B(T)$. Hai năng lượng trông chẳng giống nhau. Hai đường cong $B(T)$ thì gần như nằm trùng lên nhau.

::: figure fig:vir-smooth-square {fig=p6-10-smooth-or-square width=1}
Trái: hai đường cong của cặp cho argon, một đường có góc và một đường không có. Phải: $B(T)$ của cả hai. Các điểm lấy từ [@nistgas2026].
:::

## Điều mà một phép khớp không nói {#sec:vir-fit-hides}

Điều này đáng làm bạn lo. Hai thung lũng trông khác nhau đến thế lại cho cùng một chất khí. Vậy chín con số nói được bao nhiêu về thung lũng?

::: example ex:vir-two-wells-one-fit (Một thung lũng hẹp và một thung lũng rộng)
Hãy tự chọn tầm với $\lambda$, rồi để chương trình tìm hai con số kia.

| $\lambda$ | $d$, nm | mép ngoài, nm | $\varepsilon/k$, K | độ lệch trung bình, cm³/mol |
| ----: | ----: | ----: | ----: | ----: |
| 1,60 | 0,296 | 0,473 | 115 | 1,5 |
| 1,70 | 0,305 | 0,519 | 94 | 0,4 |
| 1,80 | 0,313 | 0,564 | 77 | 1,5 |

Thung lũng sâu nhất sâu gấp rưỡi thung lũng nông nhất, thế mà thung lũng nào trong ba cái cũng cho cả chín giá trị, lệch không quá 3 cm³/mol. Độ lệch trung bình là căn của trung bình các bình phương.

*Nhìn lại.* Một thung lũng hẹp phải sâu, còn một thung lũng rộng thì được phép nông. Chất khí cảm thấy chỗ của thung lũng nhân với phần thưởng của nó, chứ không cảm thấy riêng từng thứ.
:::

::: figure fig:vir-fit-hides {fig=p6-10-what-a-fit-hides width=1}
Ba thung lũng của ví dụ, và những gì chúng cho ở chín điểm. Nhìn bên phải, không ai đoán được bên trái khác nhau đến thế.
:::

Vậy bạn được tin điều gì? Kích thước, đến khoảng 3 % trong số các thung lũng vách thẳng. (Đường cong trơn có một bức tường khác, và con số của nó là 0,349 nm.) Độ sâu, chỉ khi đi cùng với bề rộng. Rằng bức tường thì dốc và phần lớn lực hút đến từ khoảng cách nhỏ hơn hai lần đường kính: được. *Hình dạng của thung lũng: không.* Đường cong $B(T)$ chỉ có một con số cho mỗi nhiệt độ, và trong mỗi con số ấy cả thung lũng đã được cộng gộp lại.

Hình dạng thì đến từ những công việc khác. Hai chùm nguyên tử cắt nhau trong chân không, và một máy dò đếm xem có bao nhiêu nguyên tử bị lệch đi góc nào (@fig:vir-beam). Các nguyên tử bay qua ở những khoảng cách khác nhau thì lệch đi những góc khác nhau, nên các góc kể lại hình dạng. Máy tính cũng tính được năng lượng của hai nguyên tử từ các electron của chúng. Với argon, phép tính cho điểm thấp nhất ở 0,376 nm và độ sâu 1,19 kJ/mol, tức là 143 K nhân với $R$ [@patkowski2010]. (Chúng tôi chỉ đọc phần tóm tắt.) Đường cong trơn của chúng tôi có 0,391 nm và 118 K. Nó sai 4 % ở khoảng cách và 17 % ở độ sâu, dù nó cho lại chất khí đúng đến thế. *Một phép khớp tốt không phải là bằng chứng cho các con số ở trong nó.*

::: figure fig:vir-beam {fig=p6-10-what-a-beam-adds width=1}
Ba nguyên tử bay ngang qua nguyên tử thứ tư ở những khoảng cách khác nhau, tính với đường cong trơn của chúng tôi. Nguyên tử ở gần thì bật ra, nguyên tử ở quãng giữa bị kéo vào một chút, và nguyên tử ở xa hầu như không lệch.
:::

::: check chk:vir-boyle
1. @fig:vir-check-boyle có $B(T)$ của ba chất khí. Với mỗi chất, ở nhiệt độ nào thì nó trông như lí tưởng dưới áp suất thấp?
2. Chất nào trong ba chất có thung lũng sâu nhất?
3. Hai chất khí có thung lũng sâu bằng nhau và cùng $\lambda$, nhưng một chất có nguyên tử lớn hơn. Hai đường cong của chúng giống nhau ở điểm nào, và khác nhau ở điểm nào?
:::

::: figure fig:vir-check-boyle {fig=p6-10-check-boyle width=0.9}
Cho hai câu hỏi đầu. Ba chất khí lấy từ bảng số [@nistgas2026], đã bỏ tên đi.
:::

Bạn đã có một kích thước và một lực hút cho argon. Năm 1873, van der Waals đã có một kích thước và một lực hút cho mỗi chất khí. Có phải vẫn là hai thứ ấy không?
