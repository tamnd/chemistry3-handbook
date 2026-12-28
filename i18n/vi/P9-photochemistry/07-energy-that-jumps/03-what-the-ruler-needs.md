---
title: Cái thước cần những gì
source: content/P9-photochemistry/07-energy-that-jumps/03-what-the-ruler-needs.md
source_hash: 3e013e7b
translator: agent:vi-2026-12
reviewed_by: ""
---

Một cái thước gỗ có các vạch khắc sẵn. Cái thước của chúng ta chỉ có một vạch, là khoảng cách $R_0$, và không ai nhìn thấy nó. Vạch ấy từ đâu mà có?

Bốn thứ quyết định nó. Bên cho phải đu đưa được. Hai bên phải đu đưa cùng nhịp. Hai mũi tên của chúng không được vuông góc với nhau. Và thứ nằm giữa chúng làm yếu trường đi. Một công thức chứa cả bốn:

$$ R_0 = \qty{0.0211}{}\ \mathrm{nm} \times \left(\kappa^2\,\Phi_\mathrm{f}\,n^{-4}\,J_\mathrm{ov}\right)^{1/6} . $$ {#eq:rul-r0}

Chúng tôi lấy công thức này từ sách vở [@mathur2023]. $\Phi_\mathrm{f}$ là hiệu suất phát sáng của bên cho khi không có bên nhận, và $n$ là chiết suất của môi trường xung quanh. $J_\mathrm{ov}$ thay cho nhịp và $\kappa^2$ thay cho các mũi tên. Hệ số ở phía trước chỉ đúng khi $J_\mathrm{ov}$ có đơn vị L nm⁴/(mol cm), như dưới đây. Ta hãy đi qua cả bốn, bắt đầu từ nhịp.

## Cùng một nhịp {#sec:rul-overlap}

Bên cho chỉ trao được phần năng lượng mà nó cũng có thể đã phát ra thành ánh sáng. Đó là sự phát sáng của nó. Bên nhận chỉ nhận được phần năng lượng mà nó cũng có thể đã nhận từ ánh sáng. Đó là dải của nó. Vậy hãy đặt hai phổ chồng lên nhau. Ở chỗ chúng xen phủ, một cú nhảy là có thể. Ở đó, năng lượng mà bên này mất bằng năng lượng mà bên kia được.

::: figure fig:rul-overlap {fig=p9-07-overlap-of-two-proteins width=1}
Sự phát sáng của bên cho mTurquoise2 và ánh sáng mà bên nhận mVenus nhận, đỉnh của mỗi phổ được đặt là một. Vùng tô màu là nơi cả hai đều có. Từ dữ liệu mở [@fpbasespectra2026].
:::

Sự xen phủ được biến thành một con số như sau. Cắt các bước sóng thành những cột hẹp. Ở mỗi cột, lấy phần phát sáng của bên cho, nhân với hệ số $\epsilon$ của bên nhận ở đó, rồi nhân với $\lambda^4$. Sau đó cộng tất cả các cột:

$$ J_\mathrm{ov} = \frac{\sum F_\lambda\,\epsilon_\lambda\,\lambda^4}{\sum F_\lambda} . $$ {#eq:rul-overlap}

$F_\lambda$ là sự phát sáng trong cột ấy. Ta chia cho tổng của sự phát sáng, nên bên cho sáng đến đâu trong máy thì không quan trọng. Hệ số $\epsilon$ thì *không* bị chia cho gì cả. Một bên nhận mạnh là một bên nhận tốt hơn. Hệ số $\lambda^4$ thuộc về công thức, và nó giúp những cặp làm việc với ánh sáng đỏ.

::: example ex:rul-two-proteins (Tầm với của hai protein)
*Câu hỏi.* $R_0$ của mTurquoise2 và mVenus là bao nhiêu? Bên cho có hiệu suất 0,93 [@fpbasemturquoise2026], và bên nhận có $\epsilon$ = 104 000 L/(mol cm) ở đỉnh [@fpbasemvenus2026]. Cả hai quay tự do, nên $\kappa^2 = 2/3$. (Con số này được giải thích ở dưới.)

*Sự xen phủ.* Một chương trình cộng @eq:rul-overlap cho từng nanômét từ 441 đến 579 nm: $J_\mathrm{ov} = 2{,}30 \times 10^{15}\ \mathrm{L\,nm^4/(mol\,cm)}$.

*Trong nước,* với $n = 1{,}33$, ta có $n^{-4} = 0{,}320$. Dấu ngoặc là
$$ \tfrac23 \times \qty{0.93}{} \times \qty{0.320}{} \times \qty{2.30}{} \times 10^{15} = \qty{4.55}{} \times 10^{14} . $$
Căn bậc sáu của nó là 277, và $0{,}0211 \times 277 = 5{,}85$ nm.

*Trong một protein,* với $n = 1{,}40$, hệ số $n^{-4}$ là 0,260. Kết quả là 5,65 nm.

*Nhìn lại.* Hai giá trị lệch nhau 3 phần trăm. Không ai thấy được giá trị nào đúng, vì giữa hai chất màu trên một protein có một ít nước và một ít protein. Vậy mà tác giả của một bài báo vẫn phải chọn. Khi đọc một bài như thế, hãy tìm giá trị $n$.
:::

Hãy đảo cặp ấy lại. mVenus có cho được và mTurquoise2 có nhận được không? Sự phát sáng của mVenus bắt đầu ở chỗ dải của mTurquoise2 đã kết thúc. Sự xen phủ nhỏ hơn 250 000 lần, và $R_0$ ra bằng 0,7 nm. Như thế còn ngắn hơn bề ngang của các protein, nên năng lượng không quay lại được. *Năng lượng nhảy xuống dốc.* Bên nhận mất ngay một ít năng lượng ấy thành nhiệt (@sec:jab-stairs), và thế là đường về đóng lại.

Còn hai phân tử giống nhau? Sự phát sáng của một chất màu xen phủ một ít với dải của chính nó. Vậy các phân tử giống nhau cũng trao năng lượng cho nhau được. Với EGFP và EGFP, cùng phép cộng ấy cho 4,6 nm. Trong một cú nhảy như thế không màu nào thay đổi, và cũng không thời gian sống nào thay đổi, vì năng lượng vẫn ở trong một phân tử cùng loại.

::: figure fig:rul-slide {fig=p9-07-slide-the-taker width=1 interactive=slide-the-taker}
Sự xen phủ làm gì với tầm với. Dải của mVenus được dời sang trái và sang phải, còn mọi thứ khác giữ nguyên. Các chấm: khoảng cách Förster cho từng bước 10 nm với $n$ = 1,33, tính từ các phổ mở [@fpbasespectra2026]. Trên trang web, bạn di chuyển dải ấy.
:::

Hãy dời dải sang trái 60 nm, hoặc sang phải 100 nm. Trong cả hai trường hợp, sự xen phủ co lại còn khoảng một phần sáu. Nhưng tầm với chỉ giảm từ 5,9 xuống 4,4 nm. Căn bậc sáu là một người bạn tốt bụng. Nó tha thứ những sai sót lớn trong mọi thứ đứng dưới dấu căn. Nếu sự xen phủ sai 10 phần trăm thì tầm với sai chưa đến 2 phần trăm.

::: experiment xp:rul-tuned-overlap (Cùng một khoảng cách, bốn mươi mức xen phủ)
Làm sao thử sự xen phủ mà không đổi khoảng cách? Năm 1969, R. P. Haugland, J. Yguerabide và L. Stryer buộc một bên cho và một bên nhận vào hai đầu của một steroid cứng, cách nhau 1,02 nm. Các phổ của cặp này dịch đi khi thay dung môi. Vậy bằng cách thay dung môi, họ làm sự xen phủ thay đổi 40 lần, còn khoảng cách thì giữ nguyên. Tốc độ của cú nhảy tăng tỉ lệ với sự xen phủ. Họ gọi những cặp như thế là một *cái thước quang phổ* (*spectroscopic ruler*) [@haugland1969].
:::

## Hai mũi tên {#sec:rul-directions}

Một moment lưỡng cực chuyển mức có một hướng. Nếu trường của bên cho đẩy bên nhận dọc theo mũi tên của nó, bên nhận đu đưa. Nếu trường đẩy ngang, không có gì xảy ra. Hệ số cho điều này là $\kappa^2$.

::: figure fig:rul-arrows {fig=p9-07-arrows-and-directions width=1 interactive=arrows-and-directions}
Hai mũi tên cách nhau cùng một khoảng, ở ba tư thế. Nối đuôi nhau trên một đường thẳng, $\kappa^2$ là 4; đứng cạnh nhau, nó là 1; và khi một mũi tên nằm ngang, nó là 0. Trên trang web, bạn quay cả hai mũi tên.
:::

Gọi $\theta_\mathrm{G}$ và $\theta_\mathrm{T}$ là góc của hai mũi tên so với đường nối hai phân tử. Khi cả hai mũi tên nằm trong một mặt phẳng,

$$ \kappa = \sin\theta_\mathrm{G}\sin\theta_\mathrm{T} - 2\cos\theta_\mathrm{G}\cos\theta_\mathrm{T} . $$ {#eq:rul-kappa}

Ta luôn cần bình phương của nó, vì tốc độ đi theo bình phương. Vậy một dấu trừ không gây hại gì, và $\kappa^2$ nằm giữa 0 và 4.

Trong chất lỏng, phần lớn các chất màu nhỏ nhào lộn. Khi cả hai đã quay về mọi hướng nhiều lần trước lúc năng lượng nhảy, thì trung bình là đáng kể. Trung bình của $\kappa^2$ là 2/3. Lí do như sau. Trước hết giữ bên cho ở góc $\theta_\mathrm{G}$. Trường của nó ở chỗ bên nhận có bình phương $1 + 3\cos^2\theta_\mathrm{G}$, và trung bình của $\cos^2$ trên mọi hướng là một phần ba (@sec:jmp-direction). Như vậy được $1 + 1 = 2$. Bên nhận chỉ bắt được phần của trường nằm dọc theo mũi tên của nó, và ở đây lại có thêm một phần ba. Gộp lại là $2 \times \tfrac13 = \tfrac23$.

Nhưng con số 2/3 này là một *giả định*. Nó hợp với một chất màu trên một cánh tay dài và lỏng. Nó không hợp với một chất màu dính vào DNA hay ngồi cứng trong một protein. Có thể tệ đến đâu? Nếu $\kappa^2$ là 4, tầm với tăng theo hệ số $6^{1/6} = 1{,}35$. Nếu nó là 1, hệ số là 1,07. Nhưng với những mũi tên vuông góc, nó có thể giảm xuống 0, và khi đó không có gì nhảy ở bất cứ khoảng cách nào.

::: figure fig:rul-reach {fig=p9-07-reach-of-four-pairs width=1}
Các khoảng cách Förster có nguồn. Hình vuông rỗng: hai khoảng cách tới hạn từ bài báo năm 1948 cho những phân tử cùng một loại [@forster1948]. Các chấm: bốn cặp chất màu từ cuộc thử của hai mươi phòng thí nghiệm [@hellenkamp2017preprint]. Các vòng tròn: hai cặp protein, chúng tôi tính với $n$ = 1,40.
:::

Cả tám giá trị nằm giữa 4,9 và 8 nm. Các cặp là những loại phân tử khác nhau, do những người khác nhau đo vào những thời gian khác nhau. Căn bậc sáu kéo tất cả lại gần nhau. Vậy "khoảng 6 nm" là một phỏng đoán đầu tiên hợp lí cho tầm với của một cặp tốt.

::: figure fig:rul-check-pair {fig=p9-07-check-better-pair width=1}
Cho @chk:rul-pair. Sự phát sáng của một bên cho và các dải của ba bên nhận, vẽ theo hệ số của chúng. Các đường cong tự nghĩ ra.
:::

::: check chk:rul-pair
1. Trong @fig:rul-check-pair, bên nhận nào có tầm với dài nhất khi đi với bên cho này? Bên nhận nào không có tầm với?
2. Ở đỉnh, bên nhận B mạnh gấp đôi bên nhận A. Vì sao A vẫn có thể tốt hơn?
3. Bạn chọn một bên nhận khác và làm sự xen phủ còn một nửa. $R_0$ giảm bao nhiêu phần trăm?
:::
