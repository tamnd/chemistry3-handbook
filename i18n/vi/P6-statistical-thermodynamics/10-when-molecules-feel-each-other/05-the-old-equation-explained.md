---
title: Phương trình cũ được giải thích
source: content/P6-statistical-thermodynamics/10-when-molecules-feel-each-other/05-the-old-equation-explained.md
source_hash: cef6ae0d
translator: agent:vi-2026-12
reviewed_by: ""
---

Ở Tập P3, bạn đã gặp phương trình van der Waals với $a$ và $b$ (@eq:gas-van-der-waals). Ông đưa chúng vào để sửa định luật chất khí, và tìm giá trị của chúng từ các phép đo. Bây giờ bạn nói được chúng là gì.

## Cái hố là *b*, ngọn đồi là *a* {#sec:vir-old-equation}

Ở áp suất thấp, phương trình của ông có hệ số virial thứ hai là $b - a/(RT)$ (@eq:fug-b-waals). Của ta là @eq:vir-square-well. Khi nào thì hai cái là một?

::: derivation der:vir-van-der-waals (Chất khí nóng) {lean="none: số hạng đầu của một chuỗi cho một con số nhỏ"}
1. Trong chất khí nóng, $\varepsilon/(kT)$ nhỏ. Với $x$ nhỏ, con số $\mathrm{e}^x - 1$ gần bằng $x$. Vậy @eq:vir-square-well trở thành
$$ B(T) = b - b\,(\lambda^3 - 1)\,\frac{\varepsilon}{kT}. $$
2. Chuyển sang một mol: $\varepsilon/(kT)$ cũng là $N_\mathrm{A}\varepsilon/(RT)$.
3. So với $b - a/(RT)$. Hai bên bằng nhau nếu
$$ a = b\,(\lambda^3 - 1)\,N_\mathrm{A}\varepsilon. $$ {#eq:vir-a-from-well}

Với một thung lũng có hình dạng bất kì khác, ngọn đồi là $-u(r)/(kT)$ ở mỗi khoảng cách, và tổng theo các lớp thế chỗ cho $(\lambda^3-1)\varepsilon$. Cái hố và $b$ của nó vẫn như cũ.
:::

::: law law:vir-van-der-waals ($a$ và $b$ là gì) {lean="none: phần dẫn ra ở ngay trước, cho một chất khí nóng và loãng"}
Trong một chất khí nóng và loãng
$$ B(T) = b - \frac{a}{RT}. $$ {#eq:vir-van-der-waals}
Ở đây $b$ là cái hố: bốn lần thể tích của các phân tử. Còn $a$ là ngọn đồi: độ sâu của thung lũng, cộng theo mọi chỗ trong thung lũng.
:::

::: figure fig:vir-a-and-b {fig=p6-10-a-and-b-from-the-well width=1}
Hai con số của van der Waals từ đâu ra. Phần chỗ ở trong cho $b$, còn phần chỗ của thung lũng nhân với độ sâu của nó cho $a$.
:::

Với các con số của argon, $a = 1{,}10$ L² bar/mol² và $b = 0{,}0365$ L/mol. Các bảng thường ghi 1,36 và 0,0322. Hai giá trị ấy đến từ điểm tới hạn, nơi argon chẳng nóng chút nào mà cũng chẳng loãng chút nào. Không cặp số nào sai. *Chúng trả lời hai câu hỏi khác nhau bằng một phương trình.*

Nóng là nóng đến đâu? @fig:vir-waals-line vẽ $B(T)$ theo $1/T$. Van der Waals có một đường thẳng. Thung lũng có một đường cong oằn xuống, và hai đường chỉ chạm nhau ở đầu bên trái. Ở 700 K, đường thẳng cho 17,5 và thung lũng cho 16,2. Ở 300 K, đường thẳng cho −7,8 và thung lũng cho −15,4. Ở đó $\varepsilon/(kT)$ bằng 0,31, và con số này không nhỏ.

::: figure fig:vir-waals-line {fig=p6-10-van-der-waals-line width=1}
$B(T)$ của argon theo $1/T$. Đường thẳng có $a$ và $b$ suy ra từ thung lũng. Các điểm lấy từ [@nistgas2026].
:::

## Chín chất khí trên một đường cong {#sec:vir-one-curve}

Giả sử mọi chất khí đơn giản đều có thung lũng cùng hình dạng, chỉ lớn hơn hay nhỏ hơn, sâu hơn hay nông hơn. Khi ấy kích thước chỉ kéo dãn $B(T)$ theo chiều đứng, còn độ sâu chỉ kéo dãn nhiệt độ. Chọn đúng hai đơn vị thì mọi chất khí sẽ nằm trên một đường cong.

Điểm tới hạn cho ta những đơn vị như thế. Thể tích $RT_\mathrm{c}/p_\mathrm{c}$ đi theo kích thước của phân tử, còn $T_\mathrm{c}$ đi theo độ sâu. @fig:vir-one-curve vẽ mười chất khí theo các đơn vị này.

::: figure fig:vir-one-curve {fig=p6-10-nine-gases-one-curve width=1}
Hệ số virial thứ hai của mười chất khí, mỗi giá trị chia cho $RT_\mathrm{c}/p_\mathrm{c}$, theo $T/T_\mathrm{c}$. Các giá trị tính từ thể tích trong [@nistgas2026]. Đường gạch là van der Waals.
:::

Chín chất nằm chung một đường: neon, argon, krypton (kripton), xenon, nitơ, oxygen (oxi), carbon monoxide (cacbon monoxit), methane (metan) và ethene (etilen). Tại $T = T_\mathrm{c}$, cả chín nằm giữa −0,330 và −0,337. Phương trình van der Waals cho −0,297 với mọi chất khí. Và dấu đổi ở gần $2{,}7\,T_\mathrm{c}$, chứ không phải 3,4 như của ông.

Một chất khí đi đường riêng, đó là helium (heli). Nó đổi dấu ở 4,5 lần nhiệt độ tới hạn của mình. Nguyên tử của nó nhẹ đến mức bước sóng $\Lambda$ dài bằng bề ngang của nguyên tử: ở 5 K là 0,39 nm. Ta đã đếm các chỗ như thể nguyên tử là những điểm có vị trí biết rõ. Với helium lạnh thì không được phép làm thế.

## Khi chỉ có các cặp là chưa đủ {#sec:vir-not-enough}

Tất cả những điều này đi được bao xa? @fig:vir-not-enough có argon ở 300 K đến 1000 bar. Đường tính với một số hạng chỉ bám theo các điểm ở đầu bên trái. Ở 100 bar nó thấp hơn các điểm 2 %, và ở 200 bar là 9 %.

::: figure fig:vir-not-enough {fig=p6-10-when-pairs-are-not-enough width=1}
Argon ở 300 K. Các điểm là giá trị đo, đã làm trơn [@nistgas2026]. Đường thứ nhất có các cặp. Đường thứ hai có thêm các nhóm ba, với 1090 cm⁶/mol², con số mà chúng tôi đọc ra từ chính các điểm.
:::

Ở 100 bar, mỗi nguyên tử argon có riêng cho mình 0,4 nm³. Thung lũng của một láng giềng, từ 0,31 đến 0,52 nm, có thể tích 0,47 nm³. Phần thưởng 1,36 còn đưa thêm nguyên tử vào. Vậy trung bình có 1,6 nguyên tử khác ngồi trong đó. Khi ấy các cặp không độc lập nữa. Lúc nào cũng có ba nguyên tử ở cùng nhau, và phải đưa thêm cái tổng theo các bộ ba vào (@der:vir-pairs). Ở 1 bar, cùng phép đếm ấy cho 0,016, tức là sáu mươi nguyên tử mới có một.

Mỗi số hạng tiếp theo cần một nhóm lớn hơn, và mỗi cái tổng khó hơn cái trước rất nhiều. Trong chất lỏng, nguyên tử nào cũng có chừng mười hai láng giềng, và bao nhiêu số hạng cũng không giúp được. *Chất lỏng cần một câu hỏi khác.* Chương 11 đặt câu hỏi ấy: không hỏi số chỗ thay đổi thế nào, mà hỏi các láng giềng ở đâu.
