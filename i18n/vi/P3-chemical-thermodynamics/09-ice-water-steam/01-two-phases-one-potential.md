---
title: Hai pha, một thế hoá học
source: content/P3-chemical-thermodynamics/09-ice-water-steam/01-two-phases-one-potential.md
source_hash: 7cf51b24
translator: agent:vi-2026-12
reviewed_by: ""
---

Một cái bình chứa nước và nước đá đặt trong căn phòng ở đúng 0 °C. Một giờ sau, hay một tuần sau, bạn quay lại. Nước đá vẫn nhiều như trước, và nước cũng vậy. Bây giờ cho căn phòng ấm lên một độ. Sau một thời gian, nước đá tan hết. Cho căn phòng lạnh xuống dưới không một độ, và cuối cùng tất cả nước đều thành nước đá.

Chỉ có một nhiệt độ để cả hai dạng cùng ở lại. Lệch sang trái hay sang phải một chút thôi, cuối cùng chỉ còn một. Sao không có sự chuyển dần từ một bình nước sang một bình nước đá, với 80 phần trăm nước đá ở −1 °C và 95 phần trăm ở −2 °C?

## Pha là gì? {#sec:ice-phase}

Trước hết, ta cần một từ để gọi các dạng.

::: definition def:ice-phase (Pha)
**Pha** là toàn bộ phần vật chất của một hệ có cùng thành phần và cùng trạng thái vật lí: cùng khối lượng riêng, cùng cấu trúc, cùng tính chất. Nơi hai pha gặp nhau có một mặt phân cách, và ở đó các tính chất thay đổi đột ngột.
:::

Mười viên đá trong một cốc là *một* pha, vì trong cả mười viên là cùng một thứ nước đá. Nước ở giữa chúng là pha thứ hai. Không khí ở trên là pha thứ ba, và chỉ là một pha dù trong đó có nhiều chất khí: các chất khí trộn lẫn hoàn toàn. Dầu nổi trên nước làm thành hai pha lỏng. Than chì và kim cương là hai pha rắn của một nguyên tố. Vậy ta đếm số loại chứ không đếm số mảnh.

Giữa hai pha, điều gì quyết định? Lấy một lượng nhỏ $\mathrm{d}n$ nước ra khỏi pha $\alpha$ và đưa vào pha $\beta$, ở nhiệt độ và áp suất không đổi. Pha $\alpha$ mất $\mu_\alpha\,\mathrm{d}n$, và pha $\beta$ được $\mu_\beta\,\mathrm{d}n$.

::: derivation der:ice-equal-potential (Khi nào hai pha ở cạnh nhau?)
Năng lượng Gibbs của cả hệ thay đổi một lượng
$$ \mathrm{d}G = (\mu_\beta - \mu_\alpha)\,\mathrm{d}n. $$ {#eq:ice-transfer}

*Bước 1.* Ở $T$ và $p$ không đổi, một biến đổi chỉ tự xảy ra nếu $G$ nhỏ đi. Đó là quy tắc về độ dốc ở Chương 6.

*Bước 2.* Nếu $\mu_\beta < \mu_\alpha$ thì $\mathrm{d}G$ âm khi $\mathrm{d}n > 0$. Vật chất đi từ $\alpha$ sang $\beta$. Nếu $\mu_\beta > \mu_\alpha$, nó đi theo chiều ngược lại.

*Bước 3.* Nếu chiều nào cũng không làm $G$ giảm thì nhìn chung không có gì thay đổi. Muốn vậy phải có
$$ \mu_\alpha(T,p) = \mu_\beta(T,p). $$ {#eq:ice-equal}
:::

Hãy nhìn lại cái bình. Với một chất tinh khiết, $\mu$ phụ thuộc vào $T$ và $p$, ngoài ra không phụ thuộc vào gì khác. Nó không phụ thuộc vào việc pha ấy có nhiều hay ít. Vì vậy, khi một phần tư nước đã đông, hiệu $\mu_\beta - \mu_\alpha$ vẫn lớn như lúc đầu. Khi ba phần tư đã đông, nó vẫn còn đó. Sự biến đổi cứ tiếp tục cho đến khi một pha hết sạch.

Đó là câu trả lời cho câu hỏi ở đầu mục, và không phải ở đâu cũng thế. Trong một hỗn hợp, thế hoá học của một chất giảm khi chất ấy loãng đi. Ở đó, một biến đổi có thể dừng lại giữa đường, mỗi bên còn một ít. Ở Chương 12, một phản ứng làm đúng như vậy. Nước đá tinh khiết thì không loãng đi trong khi tan. Được tất cả hoặc không được gì.

## Ba đường {#sec:ice-three-lines}

Bây giờ cho nhiệt độ thay đổi, ở áp suất không đổi. Từ Chương 6, bạn đã biết độ dốc của $\mu$ cho một mol chất tinh khiết: đó là $-S_\mathrm{m}$. Entropy thì dương, nên mọi đường đều đi xuống. Dốc đến đâu? Một mol nước đá ở 0 °C có 41 J/(mol K) [@iapws2009]. Sự tan thêm vào 22, nên nước lỏng có 63 ở cùng nhiệt độ. Đun nóng đến 100 °C thêm 24, và sự sôi thêm 109. Vậy hơi nước có 196 J/(mol K). @fig:ice-mu-lines vẽ ba đường ấy.

::: figure fig:ice-mu-lines {fig=p3-09-mu-lines-of-water width=1}
Thế hoá học của nước đá, nước lỏng và hơi nước ở 1 atm. Mọi đường đều đi xuống, và đường của hơi nước xuống nhanh nhất vì entropy của nó lớn nhất. Đường đậm là đường thấp nhất ở mỗi nhiệt độ. Bên dưới là phần ở gần 0 °C, trong đó đường của nước lỏng được đặt nằm ngang.
:::

Ở nhiệt độ thấp, đường của nước đá thấp nhất. Đường của nước lỏng dốc hơn, nên nó xuống đến đường của nước đá và cắt đường ấy ở 0 °C. Đường của hơi nước còn dốc hơn nhiều. Nó cắt đường của nước lỏng ở 100 °C. Ở mỗi nhiệt độ, chất ấy đi về đường thấp nhất. Thứ tự chỉ có thể là nước đá, nước lỏng, hơi nước: càng nóng thì dạng có nhiều entropy hơn càng thắng.

Các khoảng chênh lớn bao nhiêu? Giữa nước đá và nước lỏng, hai độ dốc chênh nhau 22,0 J/(mol K). Vậy ở dưới không một độ, nước đá thấp hơn 22 J/mol, và ở −10 °C là 0,21 kJ/mol. Như thế là ít. Ở đó $RT$ là 2,2 kJ/mol. Nhưng 22 J/mol là đủ, vì không có gì kéo về phía kia.

Tại chỗ cắt nhau, hai entropy khác nhau, và điều đó phải trả bằng nhiệt. Khi một mol đi từ nước đá sang nước lỏng ở 0 °C, entropy của nó tăng 22,0 J/(mol K). Nhiệt cần cho việc ấy là $T\,\Delta S = 273{,}15 \times 22{,}0 = 6010$ J. Chừng nào cả hai pha còn ở đó, nhiệt độ vẫn đứng ở 0 °C. @fig:ice-heat-steps theo dõi một mol nước đá từ −20 °C cho đến khi tất cả thành hơi. Cả quãng đường tốn 54,9 kJ. Riêng sự sôi lấy 40,65 kJ, tức là 74 phần trăm.

::: figure fig:ice-heat-steps {fig=p3-09-heat-without-warming width=1}
Một mol nước, 18 g, ở 1 atm. Nó nhận nhiệt suốt từ đầu đến cuối. Trên hai đoạn nằm ngang, nhiệt độ chờ cho đến khi chút cuối cùng của pha cũ biến mất.
:::

## Tại chỗ cắt nhau có yên tĩnh không? {#sec:ice-traffic}

"Nhìn chung không có gì thay đổi" không có nghĩa là "không có gì xảy ra". Hãy nghĩ đến nước và hơi của nó trong một cái chai kín ở 25 °C. Các phân tử hơi va vào mặt nước không ngừng. Từ áp suất 3169 Pa, thuyết động học chất khí ở tập P1 cho $1{,}1 \times 10^{22}$ cú va lên một xentimét vuông trong một giây. Mặt nước có chỗ cho khoảng $10^{15}$ phân tử. Nếu cú va nào cũng dính lại, thì trong một giây cả bề mặt thay phân tử mười triệu lần. Khi cân bằng, bao nhiêu phân tử đến thì bấy nhiêu phân tử rời đi, và mực nước đứng nguyên chỗ cũ (@fig:ice-traffic).

::: figure fig:ice-traffic {fig=p3-09-traffic-at-a-border width=1}
Nước và hơi ở trạng thái cân bằng, không theo tỉ lệ. Các mũi tên đi xuống là những phân tử đi vào chất lỏng, các mũi tên đi lên là những phân tử rời đi. Hai loại nhiều bằng nhau. Mực nước không nhúc nhích, còn sự qua lại thì không bao giờ dừng.
:::

## Bây giờ hãy ép {#sec:ice-press}

Độ dốc kia của $\mu$ là thể tích: khi áp suất tăng ở nhiệt độ không đổi, $\mu$ của một chất tinh khiết tăng thêm $V_\mathrm{m}\,\mathrm{d}p$. Ở 0 °C, một mol nước đá chiếm 19,65 cm³ và một mol nước lỏng chiếm 18,02 cm³. Nước đá chiếm *nhiều* chỗ hơn. Vì vậy áp suất nâng đường của nước đá lên nhiều hơn đường của nước lỏng.

Lấy 200 bar, bằng áp suất trong một bình thép đầy khí. Như thế là nhiều hơn trước 199 bar.

- *Nước đá* tăng $19{,}65 \times 10^{-6} \times 199 \times 10^5 = 391$ J/mol.
- *Nước lỏng* tăng $18{,}02 \times 10^{-6} \times 199 \times 10^5 = 359$ J/mol.

Ở 0 °C, bây giờ nước đá nằm cao hơn nước lỏng 32 J/mol, và nó tan. Chỗ cắt nhau đã dời xuống một nhiệt độ thấp hơn. Hai độ dốc chênh nhau 22,0 J/mol cho mỗi kelvin, nên nó dời $32{,}5/22{,}0 = 1{,}5$ K. @fig:ice-moved-crossing cho thấy điều đó.

::: figure fig:ice-moved-crossing {fig=p3-09-pressure-moves-the-crossing width=1}
Hai đường ở gần 0 °C, tại 1 bar và tại 200 bar, so với đường của nước lỏng ở 1 bar. Áp suất nâng cả hai lên. Nó nâng nước đá nhiều hơn, vì một mol nước đá chiếm nhiều chỗ hơn, và chỗ cắt nhau dời đến −1,5 °C.
:::

Vậy mỗi cặp nhiệt độ và áp suất có những giá trị $\mu$ riêng. Hãy vẽ $\mu$ ở trên một cái sàn có $T$ dọc theo một cạnh và $p$ dọc theo cạnh kia, và mỗi pha là một tấm giăng phía trên sàn (@fig:ice-two-planes). Hai tấm cắt nhau theo một đường. Trên đường ấy, hai pha có cùng thế hoá học, và ở đó cả hai đều có thể ở lại. Ở mọi chỗ khác, một trong hai thấp hơn. Đường in xuống sàn là một đường biên trên bản đồ, và tấm bản đồ ấy là **giản đồ pha**. Hai trục của nó là $T$ và $p$, và mỗi chỗ trên đó cho biết pha nào thấp nhất ở đấy.

::: figure fig:ice-two-planes {fig=p3-09-two-planes-cross width=1 interactive=p3-two-planes}
Thế hoá học của nước đá và của nước lỏng, vẽ thành hai tấm ở trên $T$ và $p$. Tấm của nước lỏng có độ dốc đúng. Khoảng cách từ nó đến tấm của nước đá được vẽ lớn gấp mười lần, nếu không bạn sẽ chẳng thấy gì. Vì thế tấm nước đá trông như đi lên về phía ấm, tuy thật ra cả hai tấm đều đi xuống. Chúng cắt nhau theo một đường. Bóng của đường ấy trên sàn là đường biên giữa nước đá và nước lỏng. Trong hình động, bạn kéo áp suất và nhìn lát cắt.
:::

::: check chk:ice-lines
@fig:ice-check-lines vẽ thế hoá học của ba pha A, B và C của một chất tưởng tượng ở 1 bar.

1. Bạn gặp pha nào ở 200 K, ở 300 K và ở 400 K?
2. Pha nào trong ba pha có entropy lớn nhất?
3. Có nhiệt độ nào để B và C ở cạnh nhau được không?
4. Ở áp suất cao hơn, cả ba đường đều đi lên, và đường của B lên nhiều nhất. Khoảng nhiệt độ mà ở đó B thấp nhất thay đổi thế nào?
:::

::: figure fig:ice-check-lines {fig=p3-09-check-which-phase width=0.85}
Dùng cho @chk:ice-lines. Ba pha của một chất tưởng tượng.
:::

Hai đường trên giấy cho 1,5 K ở 200 bar. Giá mà có một công thức để khỏi phải vẽ lại cho mỗi áp suất. Công thức ấy ngắn, và nó còn lâu đời hơn cả từ entropy.
