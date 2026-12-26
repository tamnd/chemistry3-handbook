---
title: Chỉ nguyên tử nào ở lại mới được tính
source: content/F7-symmetry-and-group-theory-in-chemistry/08-counting-wiggles/02-only-who-stays-counts.md
source_hash: 72585735
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn đã biết nước có bao nhiêu dao động. Nhưng đó là những dao động nào? Muốn cho chúng các hàng của mình, bạn cần đặc biểu của cả chín mũi tên, mỗi lớp phép một con số. Chín mũi tên làm thành một ma trận chín nhân chín, và có bốn phép. Bạn định viết ra 324 con số sao? Ở Chương 5, bạn đã thấy chỉ bốn con số là đủ. Ở đây ta biến điều đó thành một thói quen làm nhanh, vì bạn sẽ cần nó hết lần này đến lần khác.

## Quay mô hình và nhìn từng nguyên tử {#sec:wig-half-turn}

Hãy làm phép quay nửa vòng với nước (@fig:wig-half-turn). Hỏi mỗi nguyên tử một câu: *bạn có còn ở chỗ của mình không?* Hai nguyên tử hydrogen đã đổi chỗ cho nhau. Các mũi tên của nguyên tử này giờ đứng ở nguyên tử kia. Trong ma trận, những con số ấy nằm ngoài đường chéo, và chúng không thêm gì vào đặc biểu. Nguyên tử oxygen ở nguyên chỗ, và ba mũi tên của nó trả lời được. Mũi tên $z$ vẫn như trước, nó cho 1. Mũi tên $x$ và mũi tên $y$ quay ngược lại, mỗi cái cho −1. Tổng là −1.

::: figure fig:wig-half-turn {fig=f7-08-half-turn-of-nine-arrows width=1 interactive=half-turn-of-nine-arrows}
Phép quay nửa vòng của nước. Hai nguyên tử hydrogen đi, nguyên tử oxygen ở lại. Các mũi tên xám là những mũi tên trước khi làm phép.
:::

::: figure fig:wig-empty-blocks {fig=f7-08-big-matrix-with-empty-blocks width=1}
Cũng phép quay nửa vòng ấy, viết thành một ô vuông chín nhân chín. Các ô vuông nhỏ của hai nguyên tử hydrogen nằm ngoài đường chéo. Chỉ một ô vuông nhỏ nằm trên đó.
:::

::: proposition prop:wig-who-stays (Số nguyên tử ở lại, nhân một con số) {lean="none: phép đếm của prop:mtx-stay-or-go, viết thành công thức"}
Với cả $3N$ chuyển động của một phân tử, đặc biểu của phép $R$ là
$$ \chi_{3N}(R) = n(R)\,(2\cos\theta \pm 1) , $$ {#eq:wig-who-stays}
trong đó $n(R)$ là số nguyên tử ở lại chỗ của mình. Lấy dấu cộng cho $E$ và cho phép quay một góc $\theta$, lấy dấu trừ cho phép gương, phép nghịch đảo và phép quay phản xạ.
:::

Đây là @prop:mtx-stay-or-go, có thêm một kí hiệu cho số nguyên tử. Con số trong ngoặc thì phân tử nào cũng như nhau, nên bạn có thể giữ sẵn nó trên một mảnh giấy:

| Phép | $E$ | $C_2$ | $C_3$ | $C_4$ | $\sigma$ | $i$ | $S_3$ | $S_4$ | $S_6$ |
| ------ | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Con số | 3 | −1 | 0 | 1 | 1 | −3 | −2 | −1 | 0 |

: Con số của từng phép, cho ba mũi tên.

::: figure fig:wig-water-table {fig=f7-08-who-stays-times-what width=1}
Nước trong ba dòng: bao nhiêu nguyên tử ở lại, con số của phép, và tích của chúng.
:::

::: example ex:wig-count-water (Chín mũi tên của nước, và chúng gồm những gì)
*Ai ở lại?* $E$: cả ba. $C_2$: nguyên tử oxygen. $\sigma(xz)$ cắt ngang mặt phẳng của phân tử: nguyên tử oxygen. $\sigma(yz)$ là mặt phẳng của phân tử: cả ba. Đó là 3; 1; 1; 3.

*Nhân với gì?* Con số của các phép là 3; −1; 1; 1. Vậy
$$ \chi_{3N} = 9,\ -1,\ 1,\ 3 . $$

*Gồm những hàng nào?* Làm như ở Chương 7: đi qua từng phép, nhân đặc biểu của hàng với đặc biểu của bộ, cộng lại, rồi chia cho bậc của nhóm, ở đây là 4. Với các hàng của $\mathrm{C_{2v}}$ (@fig:wig-tables):
$$ \begin{aligned} n(\mathrm{A_1}) &= \tfrac14(9 - 1 + 1 + 3) = 3, & n(\mathrm{A_2}) &= \tfrac14(9 - 1 - 1 - 3) = 1, \\ n(\mathrm{B_1}) &= \tfrac14(9 + 1 + 1 - 3) = 2, & n(\mathrm{B_2}) &= \tfrac14(9 + 1 - 1 + 3) = 3 . \end{aligned} $$

*Kết quả:* $\Gamma_{3N} = 3\mathrm{A_1} + \mathrm{A_2} + 2\mathrm{B_1} + 3\mathrm{B_2}$. *Kiểm tra lại:* $3 + 1 + 2 + 3 = 9$, đúng bằng số mũi tên.
:::

Hãy nhìn bước kiểm tra ở cuối. Nếu một trong bốn con số bị sai, thì phần lớn trường hợp sẽ có một tổng không ra số nguyên, và bạn thấy ngay là có gì đó không ổn. Đó là một món quà. Trong hoá học hiếm có phép tính nào tự nói cho bạn biết là bạn đã nhầm.

::: figure fig:wig-tables {fig=f7-08-tables-of-this-chapter width=1}
Bốn cái bảng mà chương này cần, với chỗ của $x$, $y$, $z$ và của các chuyển động quay $R_x$, $R_y$, $R_z$. Ở $\mathrm{C_{2v}}$, phân tử nằm trong mặt phẳng $yz$. Nhiều cuốn sách đặt nó trong mặt phẳng $xz$, và khi đó $\mathrm{B_1}$ và $\mathrm{B_2}$ đổi chỗ cho nhau.
:::

## Mỗi lớp một phép {#sec:wig-classes}

Với ammonia, các lớp bắt đầu có lợi. Ammonia có sáu phép, nhưng bạn chỉ hỏi ba phép: $E$, một phép quay, một phép gương. Nguyên tử nitơ nằm trên mọi yếu tố và lúc nào cũng ở lại. Với phép quay, cả ba nguyên tử hydrogen đều đi. Với một phép gương, hai nguyên tử đổi chỗ cho nhau, và nguyên tử thứ ba nằm trong gương.

::: figure fig:wig-stay-ammonia {fig=f7-08-who-stays-in-ammonia width=1 interactive=who-stays-in-ammonia}
Ammonia với $C_3$ và với một phép gương. Mỗi nguyên tử ở lại có một vòng tròn đánh dấu.
:::

Vậy số nguyên tử ở lại là 4; 1 và 2. Nhân với 3; 0 và 1, ta có $\chi_{3N} = 12,\ 0,\ 2$. Khi cộng, đừng quên mỗi lớp có bao nhiêu phép:
$$ n(\mathrm{A_1}) = \tfrac16(1\cdot 12 + 2\cdot 0 + 3\cdot 2) = 3 , \quad n(\mathrm{A_2}) = \tfrac16(12 + 0 - 6) = 1 , \quad n(\mathrm{E}) = \tfrac16(2\cdot 12 + 0 + 0) = 4 . $$
Gộp lại, $\Gamma_{3N} = 3\mathrm{A_1} + \mathrm{A_2} + 4\mathrm{E}$. Đã đủ mười hai chưa? Hàng $\mathrm{E}$ mỗi lần đại diện cho hai kiểu, nên đó là $3 + 1 + 4 \times 2 = 12$. Đủ.

::: misconception mis:wig-changed-place (Nguyên tử đổi chỗ cũng được tính)
**Ý nghĩ ấy:** "Khi quay nước nửa vòng, hai nguyên tử hydrogen chỉ đổi chỗ cho nhau. Phân tử trông vẫn thế, vậy cả ba nguyên tử đều ở lại. Kết quả là $3 \times (-1) = -3$."

**Sự thật:** Các nguyên tử thì giống nhau, nhưng mũi tên của chúng thì không. Mũi tên trên H1 đã thành một mũi tên trên H2. Trong ma trận, đó là một con số nằm ngoài đường chéo. "Phân tử trông vẫn thế" thì đúng với *mỗi* phép. Nếu chỉ cần thế là đủ, thì nguyên tử nào cũng ở lại mãi, và đặc biểu chẳng nói được gì.

Chúng tôi không biết nghiên cứu nào đã đếm lỗi này. Rất dễ mắc nó, vì cả tập sách này đã tập cho bạn nói "trông vẫn như trước".

**Một phép thử cho chính bạn.** Hãy viết số lên các nguyên tử, H1 và H2. Sau khi làm phép, *con số* có còn ở chỗ cũ không? Bài thực hành @lab:wig-nine-arrows làm việc này với hai viên đất nặn. Nếu lấy −3 thay cho −1, các tổng không ra số đẹp: $\tfrac14(9 - 3 + 1 + 3) = 2{,}5$, mà không có nửa kiểu chuyển động nào cả.
:::

## Bảy nguyên tử, bốn mươi tám phép {#sec:wig-sf6}

Sulfur hexafluoride trông có vẻ tốn rất nhiều công. Không phải thế. Có mười lớp, và với mỗi lớp bạn chỉ hỏi có bao nhiêu nguyên tử nằm trên yếu tố đối xứng. Nguyên tử lưu huỳnh thì lúc nào cũng nằm trên đó.

::: figure fig:wig-stay-sf6 {fig=f7-08-who-stays-in-sf6 width=1 interactive=who-stays-in-sf6}
Sulfur hexafluoride và bốn trong mười lớp của nó. Hình động có một phép của mỗi lớp. Những nguyên tử ở lại có một vòng tròn.
:::

Trục của phép quay một phần tư vòng đi qua hai nguyên tử fluorine, nên 3 nguyên tử ở lại. Phép quay nửa vòng quanh cùng đường thẳng ấy giữ lại cũng 3 nguyên tử đó. Trục của phép quay nửa vòng $C_2'$ đi giữa các nguyên tử fluorine, và chỉ nguyên tử lưu huỳnh ở lại. Một gương $\sigma_\mathrm{h}$ chứa bốn nguyên tử fluorine, 5 nguyên tử ở lại. Một gương $\sigma_\mathrm{d}$ đứng giữa chúng và chứa hai, 3 nguyên tử ở lại. Các trục bậc ba, phép nghịch đảo, $S_6$ và $S_4$ không giữ lại gì ngoài nguyên tử ở giữa.

| Lớp | $E$ | $8C_3$ | $6C_2'$ | $6C_4$ | $3C_2$ | $i$ | $8S_6$ | $6\sigma_\mathrm{d}$ | $6S_4$ | $3\sigma_\mathrm{h}$ |
| ------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Số nguyên tử ở lại | 7 | 1 | 1 | 3 | 3 | 1 | 1 | 3 | 1 | 5 |
| Con số của phép | 3 | 0 | −1 | 1 | −1 | −3 | 0 | 1 | −1 | 1 |
| $\chi_{3N}$ | 21 | 0 | −1 | 3 | −3 | −3 | 0 | 3 | −1 | 5 |

: Hai mươi mốt mũi tên của $\ce{SF6}$. Nếu viết hết mọi ma trận ra thì đó là 21 168 con số.

Dòng cuối của bảng này bạn đã gặp ở @exr:mtx-sf6-arrows, nếu bạn đã làm bài ấy. Ở đó, nó chỉ là một bài tập cộng. Bây giờ nó là nửa đầu của một lời khẳng định về một chất khí có thật.

::: figure fig:wig-check-who-stays {fig=f7-08-check-who-stays width=1}
Cho phần tự kiểm tra: xenon tetrafluoride, $\ce{XeF4}$, là một hình vuông phẳng. Đây là bốn trong các phép của nó.
:::

::: check chk:wig-who-stays
1. Có bao nhiêu nguyên tử ở lại với mỗi phép trong bốn phép ở @fig:wig-check-who-stays? Hãy tìm $\chi_{3N}$ của các phép ấy.
2. Với những phép nào thì $\chi_{3N}$ không phụ thuộc vào việc ai ở lại?
3. Trong một phân tử, không có nguyên tử nào nằm ở giữa, và $\chi_{3N}(i)$ bằng 0. Đó có phải là lỗi không?
4. Có người đưa ra −2 làm $\chi_{3N}$ của một phép gương. Có thể như thế không?
:::
