---
title: Tinh thể ngân vang
source: content/P6-statistical-thermodynamics/08-solids-that-go-quiet/04-a-crystal-that-sounds.md
source_hash: ff3c9908
translator: agent:vi-2026-12
reviewed_by: ""
---

Ta cần biết dưới mỗi tần số, tinh thể có bao nhiêu nốt. Nghe có vẻ vất vả: một mẩu đồng có chừng $10^{23}$ nguyên tử. Nhưng bạn đã làm phép đếm này rồi.

## Các điểm trong một phần tám quả cầu {#sec:qui-points}

Ở Chương 4, bạn đã đặt một nguyên tử vào hộp. Chỉ những sóng có số nguyên lần nửa sóng giữa hai vách mới vừa, nên mỗi trạng thái là một điểm có ba số nguyên. Các trạng thái nằm dưới một năng lượng thì lấp đầy một phần tám quả cầu (@der:mon-states-below).

Âm thanh trong một khối chất cũng theo quy tắc ấy. Một nốt phải vừa khít giữa các mặt của tinh thể: $n_x$ nửa sóng theo một hướng, $n_y$ và $n_z$ theo hai hướng kia. Vậy mỗi nốt là một điểm của cùng mạng lưới ấy (@fig:qui-count-tones).

::: figure fig:qui-count-tones {fig=p6-08-count-the-tones width=1}
Mỗi điểm là một nốt, cho bằng số nửa sóng của nó theo ba hướng. Mọi nốt nằm dưới một tần số thì ở trong một phần tám quả cầu. Nếu bạn tăng gấp đôi tần số, quả cầu có số điểm gấp tám lần.
:::

Có hai chỗ khác. Ở Chương 4, năng lượng đi theo *bình phương* khoảng cách đến góc. Với âm thanh, tần số đi theo chính khoảng cách ấy. Và mỗi sóng có ba loại. Các nguyên tử có thể đung đưa dọc theo hướng sóng đi, hoặc ngang với hướng ấy theo hai cách.

::: law law:qui-tones (Số nốt) {lean="none: lấy một thể tích thay cho phép đếm, dùng tốt khi số nốt lớn"}
Trong tinh thể có thể tích $V$, nơi âm thanh có tốc độ $v_\mathrm{s}$, số nốt tính đến tần số $\nu$ là
$$ N_\mathrm{t}(\nu) = \frac{4\pi V\,\nu^3}{v_\mathrm{s}^3}. $$ {#eq:qui-tones}
Công thức đúng với những sóng dài, vốn không nhận ra từng nguyên tử.
:::

::: derivation der:qui-tones (Phép đếm) {lean="none: hình học, với thể tích của quả cầu"}
1. Lấy một khối lập phương cạnh $L$. Sóng có $n$ nửa sóng dọc theo một cạnh thì có bước sóng $2L/n$, nên tần số của nó là $v_\mathrm{s}n/(2L)$.
2. Với một sóng theo hướng bất kì, $n$ là khoảng cách từ điểm của nó đến góc: $n^2 = n_x^2 + n_y^2 + n_z^2$.
3. Các điểm tính đến $n$ lấp đầy một phần tám quả cầu, $\tfrac{\pi}{6}n^3$. Với ba loại sóng thì có $\tfrac{\pi}{2}n^3$ nốt.
4. Đặt $n = 2L\nu/v_\mathrm{s}$ và $V = L^3$: số nốt là $\tfrac{\pi}{2}\times8V\nu^3/v_\mathrm{s}^3$.
:::

Luỹ thừa bậc ba chẳng liên quan gì đến đồng. Nó có ở đó vì tinh thể có ba hướng. Một tấm chỉ dày một lớp sẽ cho bình phương, và có một bài xem đến một tấm như thế.

## Dừng ở 3N {#sec:qui-stop}

Phép đếm này không có điểm dừng, còn tinh thể chỉ có $3N$ nốt. Năm 1912, Peter Debye chặt đứt cái nút ấy [@wikipediadebyemodel2026]. Ông dùng quy tắc của sóng dài cho *mọi* sóng, và dừng lại khi phép đếm đến $3N$ (@fig:qui-stop).

::: figure fig:qui-stop {fig=p6-08-stop-at-3n width=1}
Số nốt tính đến một tần số. Nó tăng theo luỹ thừa bậc ba, và dừng lại khi mỗi nguyên tử đã có ba nốt. Tần số cuối cùng có một dấu trên trục.
:::

::: definition def:qui-debye-temperature (Nhiệt độ Debye) {lean="none: một định nghĩa, không có gì để chứng minh"}
Tần số cao nhất của phép đếm là $\nu_\mathrm{D}$, với $N_\mathrm{t}(\nu_\mathrm{D}) = 3N$. Viết thành nhiệt độ, bậc của nốt này là nhiệt độ Debye
$$ \theta_\mathrm{D} = \frac{h\nu_\mathrm{D}}{k} = \frac{h\,v_\mathrm{s}}{k}\left(\frac{3N}{4\pi V}\right)^{1/3}. $$ {#eq:qui-debye-temperature}
:::

Đây là **mô hình Debye**. Lại một con số đứng thay cho cả chất rắn. Con số ấy thuộc về nốt nhanh nhất, nên nó lớn hơn bậc duy nhất $\theta_\mathrm{E}$ của cùng chất rắn. Với đồng, nó là 313 K, trong khi một bậc sẽ là 236 K, cả hai đều lấy từ nhiệt dung ở 100 K.

Và bây giờ có một việc mới làm được. Vế phải của @eq:qui-debye-temperature có tốc độ âm thanh và số nguyên tử. Trong đó không có nhiệt.

::: example ex:qui-sound (Nhiệt dung của đồng từ âm thanh trong nó)
Đồng có 8,93 g/cm³, nên $N/V = \qty{8.46e28}{m^{-3}}$. Người ta đã đo độ cứng của nó bằng cách ép và làm trượt, và bằng âm thanh [@ledbetter1974]. Hai con số ấy cho 4740 m/s với sóng đung đưa dọc theo hướng đi, và 2260 m/s với hai sóng đung đưa ngang. Lấy trung bình theo cách đếm nốt, $3/v_\mathrm{s}^3 = 1/v_1^3 + 2/v_2^3$, ta được $v_\mathrm{s}$ = 2540 m/s. Khi đó
$$ \nu_\mathrm{D} = \qty{2540}{m/s}\times\left(\frac{3\times\qty{8.46e28}{m^{-3}}}{4\pi}\right)^{1/3} = \qty{6.9e12}{Hz}, $$
$$ \theta_\mathrm{D} = \frac{\qty{6.63e-34}{J.s}\times\qty{6.9e12}{Hz}}{\qty{1.38e-23}{J/K}} = \qty{332}{K}. $$

*Nhìn lại.* Nhiệt dung của đồng dưới 5 K cho 344,5 K [@nsrds1968]. Hai con số có nguồn khác nhau: một bên là một cú đẩy, bên kia là nhiệt. Chúng khớp nhau trong vòng 4 %. Độ cứng ấy là của nhiệt độ phòng, mà khi lạnh thì đồng cứng hơn. Vậy phép thử thật sẽ còn tốt hơn một chút. Sóng ngắn nhất, ở $\nu_\mathrm{D}$, dài 0,37 nm, và thế là ngắn hơn hai nguyên tử đứng cạnh nhau. Ở đó, không sóng nào có thể không nhận ra các nguyên tử. Vậy ta biết mô hình này phải thô ở chỗ nào.
:::

## Tất cả các nốt cùng một lúc {#sec:qui-all-tones}

Nhiệt dung của tinh thể là tổng theo tất cả các nốt, mỗi nốt một cái thang. Vì các nốt nằm sát nhau đến thế, cái tổng là một diện tích (@fig:qui-peak):
$$ C_V = 9R\left(\frac{T}{\theta_\mathrm{D}}\right)^3\int_0^{\theta_\mathrm{D}/T}\frac{x^4\,\mathrm{e}^x}{(\mathrm{e}^x-1)^2}\,\mathrm{d}x. $$ {#eq:qui-all-tones}

::: figure fig:qui-peak {fig=p6-08-one-peak-or-all-tones width=1}
Có bao nhiêu nốt ở mỗi tần số. Trái: một bậc cho tất cả, một đỉnh duy nhất. Phải: số nốt tăng theo bình phương của tần số và kết thúc ở một mép dựng đứng. Cả hai cộng lại đều có $3N$ nốt.
:::

Không ai viết được diện tích này bằng những hàm đơn giản. Một chương trình cộng nó trong nháy mắt, và cái bảng có những gì bạn cần.

| $T/\theta$ | 0,05 | 0,1 | 0,2 | 0,25 | 0,3 | 0,4 | 0,5 | 0,7 | 1 | 2 |
| ------ | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| một bậc, $\theta_\mathrm{E}$ | 0,000 | 0,005 | 0,171 | 0,304 | 0,426 | 0,609 | 0,724 | 0,846 | 0,921 | 0,979 |
| tất cả các nốt, $\theta_\mathrm{D}$ | 0,010 | 0,076 | 0,369 | 0,503 | 0,608 | 0,746 | 0,825 | 0,905 | 0,952 | 0,988 |

Table: Nhiệt dung tính theo phần của $3R$, từ @eq:qui-einstein và @eq:qui-all-tones.

## Chỉ quả cầu của kT đang thức {#sec:qui-ball}

Khi lạnh, có một con đường ngắn. Hãy hỏi những nốt nào đang thức: đại khái là những nốt có bậc nằm dưới $kT$. Chúng lấp đầy một quả cầu nhỏ bên trong quả cầu lớn (@fig:qui-ball). Bán kính của nó đi theo $T$, nên số điểm của nó đi theo $T^3$. Mỗi nốt ấy mang chừng $kT$. Vậy năng lượng đi theo $T^4$, và nhiệt dung đi theo $T^3$. Toàn bộ lí do chỉ có thế.

::: figure fig:qui-ball {fig=p6-08-cold-means-few-tones width=1}
Các nốt của một tinh thể ở ba nhiệt độ. Phần tô đầy có bậc nằm dưới $kT$. Ở một phần mười của $\theta_\mathrm{D}$, nó chứa một phần nghìn số nốt.
:::

::: law law:qui-t-cubed (Luỹ thừa bậc ba) {lean="none: diện tích dưới cả đường cong từ không đến vô cùng; một bài sẽ tìm ra thừa số"}
Với một mol nguyên tử, và $T$ thấp hơn $\theta_\mathrm{D}$ nhiều,
$$ C_V = \frac{12\pi^4}{5}\,R\left(\frac{T}{\theta_\mathrm{D}}\right)^3 = \qty{1944}{J/(mol.K)}\left(\frac{T}{\theta_\mathrm{D}}\right)^3. $$ {#eq:qui-t-cubed}
Ở $T = \theta_\mathrm{D}/12$, nó cao hơn 0,7 %, và ở $\theta_\mathrm{D}/10$ thì cao hơn 2,8 %.
:::

Điều mà P3 lấy từ các phép đo nay là một phép đếm. Entropy của góc lạnh, nơi không ai đo được xuống đến không, cũng suy ra từ đó. Nó bằng một phần ba nhiệt dung (@der:low-cube-law-third). Với đồng ở 10 K, hai phần cộng lại, nguyên tử và electron, là 0,023 J/(K mol) (@fig:qui-area).

::: figure fig:qui-area {fig=p6-08-area-from-zero width=1}
Entropy của đồng dưới 10 K, vẽ thành diện tích dưới đường $C_p/T$ [@nsrds1968]. Phần dưới là của các electron, phần trên là của các nguyên tử.
:::

::: example ex:qui-hundred-kelvin (Kim cương ở 100 K)
Nhiệt dung của kim cương ở 25 °C là 6,115 J/(K mol) [@wagman1968], và như thế $\theta_\mathrm{D}$ = 1861 K, chừng 1860. Ở 100 K, kim cương cần bao nhiêu nhiệt cho một độ? Một phần mười hai của 1860 K là 155 K, nên định luật ngắn dùng được:
$$ C_V = \qty{1944}{J/(mol.K)}\times\left(\frac{100}{1860}\right)^3 = \qty{0.302}{J/(mol.K)}. $$
Một bậc 1300 K sẽ cho 0,0095, ít hơn ba mươi lần. Ở 50 K, hai con số là 0,038 và 0,000 000 09.

*Nhìn lại.* Đây là một dự đoán chứ không phải một phép thử. Chúng tôi không tìm được bảng số đo nào của kim cương lạnh mà ai cũng mở ra được, nên không có điểm nào để đặt bên cạnh. Với đồng thì bạn đã thấy các nốt thắng.
:::

## Cả hai mô hình trên các điểm cũ {#sec:qui-both}

Hãy trở lại mười hai dòng ở trang mở đầu.

::: example ex:qui-two-curves-one-table (Các điểm chọn mô hình nào?)
Bậc duy nhất tốt nhất, 1296 K, lệch khỏi mười hai điểm trung bình 0,50 J/(K mol). Con số tốt nhất cho tất cả các nốt, 1790 K, lệch 0,61. Vậy một bậc thắng ư?

Hãy nhìn từng điểm một (@fig:qui-two-models), với 1860 K lấy từ bảng ngày nay. Năm điểm lạnh nhất nằm cách đường của tất cả các nốt không quá 0,2 J/(K mol). Một bậc thì trượt khỏi điểm lạnh nhất 0,7. Từ 480 K trở lên thì ngược lại. Ở đó, phép đếm các nốt thấp hơn đến 2 J/(K mol). Ba điểm nóng nhất nằm trên cả hai đường cong.

*Nhìn lại.* Mười hai điểm không quyết định được gì, khi hai đường cong đều có một con số tự do và gần như cùng một dáng. Hai mô hình chia tay nhau ở dưới 200 K. Ở đó, tác giả không có điểm nào. Ông có sự khớp tốt hơn và mô hình kém hơn, và cả hai đều thành thật.
:::

::: figure fig:qui-two-models {fig=p6-08-two-models-one-diamond width=1}
Trái: mười hai điểm với một bậc 1300 K và với tất cả các nốt đến 1860 K. Phải: đầu lạnh của hai đường cong, trên một thang mà mỗi vạch lớn gấp mười lần vạch trước. Hai con số là nhiệt dung ở 100 K, tính bằng J/(K mol), 0,302 từ tất cả các nốt và 0,0095 từ một bậc.
:::

## Mười một con số cho mười một chất rắn {#sec:qui-ten-numbers}

@fig:qui-theta-table có nhiệt độ Debye của mười một chất rắn. Với mỗi chất, chúng tôi lấy nhiệt dung ở 100 K rồi hỏi $\theta_\mathrm{D}$ nào cho ra nó. Sau đó, phép đếm dự đoán nhiệt dung ở 200 và ở 298 K.

::: figure fig:qui-theta-table {fig=p6-08-theta-of-ten-solids width=1}
Mười một chất rắn, mỗi chất một con số, lấy từ nhiệt dung ở 100 K. Các thanh là nhiệt dung đo được ở 200 K [@janaf1998], các dấu là dự đoán của phép đếm.
:::

Với đồng, phép đếm cho 23,6 ở 298 K, còn bảng ghi 24,4. Phần thiếu 0,7 là chỗ chênh giữa hai nhiệt dung (@rem:qui-cp-cv). Với silicon, nó cho 17,1 ở 200 K, còn bảng ghi 15,6. Silicon có hai nguyên tử trong ô mạng nhỏ nhất, và các nốt của nó không trải ra như của một sóng dài. Boron ở đây cũng là một ca khó. Phép đếm cho 6,5 ở 200 K và 12,3 ở 298 K, còn bảng ghi 6,0 và 11,3. Như thế là trượt đến 9 %, còn với một bậc thì trượt đến 62 %. Vậy con số $\theta_\mathrm{D}$ phụ thuộc một chút vào nhiệt độ mà bạn lấy nó. Với đồng, nó là 344 K ở dưới 5 K và 313 K ở 100 K. Một bảng nhiệt độ Debye bao giờ cũng nên ghi rõ các con số từ đâu ra.

::: check chk:qui-one-hundredth
@fig:qui-check-hundredth vẽ đường cong của tất cả các nốt trên thang luỹ thừa của mười. Một tinh thể cần 0,50 J/(K mol) ở 20 K, và $\theta_\mathrm{D}$ cao hơn nhiều. *(a)* Ở 2 K nó cần bao nhiêu? *(b)* Tính $\theta_\mathrm{D}$. *(c)* Bạn của bạn nói: "Nhiệt độ còn một phần mười thì nhiệt dung cũng còn một phần mười." Người ấy đã quên điều gì?
:::

::: figure fig:qui-check-hundredth {fig=p6-08-check-one-hundredth width=1}
Nhiệt dung của tất cả các nốt, cả hai trục đều chia theo luỹ thừa của mười. Hãy đọc xem khi sang trái một vạch thì bạn đi xuống bao xa.
:::
