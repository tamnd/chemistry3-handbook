---
title: Bài tập
source: content/Q1-quantum-chemistry/03-states-and-operators/exercises.md
source_hash: 86be5f45
translator: agent:vi-2026-12
reviewed_by: ""
---

Một sao là bước đầu tiên. Hai sao cần hai ý, hoặc một đồ thị. Ba sao có thể mất cả buổi tối, và bài nào cũng có gợi ý trong phần lời giải. Hãy đoán câu trả lời trước khi tính, và viết điều bạn đoán ra giấy. Những con số không ghi nguồn là do chúng tôi đặt ra. Lúc nào bạn cũng có thể dùng $\hbar^2/2m_\mathrm{e} = 0{,}0381$ eV nm², 0,376 eV cho mức 1 của hộp 1 nm, và $h = 4{,}136$ eV fs.

## Những bước đầu tiên

::: exercise exr:ope-tent {level=1 kind=computation}
Một cái hộp 1 nm chứa một electron có hàm hình cái lều: $\psi = Bx$ cho đến chính giữa, và sau đó là ảnh trong gương.

- *(a)* Vị trí trung bình là bao nhiêu? Không được tính.
- *(b)* Tìm $B$ để hàm được chuẩn hoá. Ở chính giữa, $\psi^2$ cao bao nhiêu?
- *(c)* Xác suất gặp electron giữa 0,45 và 0,55 nm là bao nhiêu? So nó với mức 1 trong @ex:ope-average-of-two.
:::

::: exercise exr:ope-own-or-not {level=1 kind=computation}
Cho mỗi hàm đi qua toán tử $\mathrm{d}^2/\mathrm{d}x^2$: $\sin 3x$, $\mathrm{e}^{2x}$, $x^3$ và $\cos x + \sin x$.

- *(a)* Những hàm nào là hàm riêng, và với giá trị riêng nào?
- *(b)* Trong số đó, hàm nào cũng là hàm riêng của $\mathrm{d}/\mathrm{d}x$?
- *(c)* $\sin 3x + \sin x$ có phải là hàm riêng của toán tử thứ nhất không? Cả hai phần đều là hàm riêng.
:::

::: exercise exr:ope-read-the-list {level=1 kind=computation}
Người ta đo năng lượng ở 500 cái hộp 1 nm, chuẩn bị theo cùng một cách. Trong danh sách, 0,376 eV có 45 lần, 1,504 eV có 180 lần và 3,384 eV có 275 lần. Các con số là tự đặt ra.

- *(a)* Tìm $\lvert c_1\rvert$, $\lvert c_2\rvert$ và $\lvert c_3\rvert$.
- *(b)* Trung bình của danh sách là bao nhiêu? Bao nhiêu electron có năng lượng ấy?
- *(c)* Một người bạn làm lại với 500 cái hộp mới và gặp mức 2 chỉ 171 lần. Có ai trong hai người làm sai không?
:::

::: exercise exr:ope-which-cloud-moves {level=1 kind=context}
Ở trạng thái nào dưới đây thì đám mây chuyển động? Hãy quyết định mà không tính.

- *(a)* Mức 3 của một cái hộp.
- *(b)* Mức 3 của một cái hộp, nhân với i.
- *(c)* Mức 2 và mức 3 của một cái hộp, cộng lại.
- *(d)* Trên một cái vòng, hai trạng thái $j = 1$ và $j = -1$, cộng lại.
- *(e)* Trên một cái vòng, hai trạng thái $j = 0$ và $j = 1$, cộng lại.
:::

## Hai ý cùng một lúc

::: exercise exr:ope-bell {level=2 kind=derivation}
Đường hình chuông $\psi = C\,\mathrm{e}^{-x^2/4s^2}$ có bình phương là $C^2\,\mathrm{e}^{-x^2/2s^2}$. Diện tích dưới đường $\mathrm{e}^{-x^2/2s^2}$ là $s\sqrt{2\pi}$.

- *(a)* Tìm $C^2$.
- *(b)* Chứng tỏ rằng $\Delta x = s$. Dùng đạo hàm của $x\,\mathrm{e}^{-x^2/2s^2}$.
- *(c)* Tìm $\Delta p$ từ diện tích dưới đường $\psi'^2$, rồi tìm tích của hai độ trải.
- *(d)* Một electron ở trong cái chuông có $s = 0{,}1$ nm. Năng lượng chuyển động trung bình của nó là bao nhiêu?
:::

::: exercise exr:ope-real-momentum-zero {level=2 kind=derivation}
Cho $\psi$ là một hàm thực, bằng không ở cả hai bức tường của hộp.

- *(a)* Chứng tỏ rằng $\langle p\rangle = 0$. Hàm nào có đạo hàm là $2\psi\psi'$?
- *(b)* Bây giờ cho $\psi = f(x)\,\mathrm{e}^{\mathrm{i}kx}$ với $f$ là hàm thực. $\langle p\rangle$ bằng bao nhiêu?
- *(c)* Từ (a), một người bạn kết luận: "Vậy electron trong hộp nằm yên." Hãy đưa ra hai con số của mức 1 nói rằng không phải.
:::

::: exercise exr:ope-swing-of-other-boxes {level=2 kind=computation}
*Trước khi tính.* Một cái hộp dài ra gấp đôi. Một lượt đung đưa của mức 1 và mức 2 lâu gấp đôi, gấp bốn, hay chỉ còn một nửa? Hãy viết ra trước.

- *(a)* Tính thời gian một lượt đung đưa cho hộp 2 nm.
- *(b)* Cái hộp có một lượt đung đưa mất 100 fs thì dài bao nhiêu?
- *(c)* Trong hydrogen, bước nhảy đầu tiên là 10,2 eV. Một lượt đung đưa của hai trạng thái ấy mất bao lâu? Trong một lượt đung đưa của cái hộp ở câu (a) có bao nhiêu lượt như thế?
:::

::: exercise exr:ope-slope-squared {level=2 kind=computation views=true}
Có một con đường thứ hai để đến năng lượng chuyển động. Với những hàm bằng không ở các bức tường,
$$ \langle T\rangle = \frac{\hbar^2}{2m_\mathrm{e}}\int \psi'^2\,\mathrm{d}x. $$

- *(a)* Hãy suy ra nó từ @eq:ope-average. Bước 2 trong chứng minh của @thm:ope-uncertainty giúp được bạn.
- *(b)* Vẽ ba thứ, thứ này ở dưới thứ kia, cho cái lều của @exr:ope-tent: hàm, độ dốc của nó, và bình phương của độ dốc. Tô phần diện tích là năng lượng.
- *(c)* Tính $\langle T\rangle$ của cái lều và so nó với mức 1 và với parabol.
- *(d)* Cái lều không cong ở đâu cả, trừ một điểm. Con đường thứ nhất gặp trục trặc gì?
:::

::: exercise exr:ope-three-slits {level=2 kind=data}
@fig:ope-problem-screens cho thấy hai cái màn, mỗi màn có 2000 chấm. Một màn ở sau hai khe mở, màn kia ở sau ba khe. Khoảng cách giữa hai khe cạnh nhau thì như nhau. Các chấm do một chương trình vẽ.

- *(a)* Mỗi khe gửi một cái kim đến mỗi vị trí của màn, tất cả dài bằng nhau. Ở chính giữa, mọi kim cùng chỉ một hướng. Xác suất ở đó lớn bao nhiêu với một, hai và ba khe, nếu lấy một khe làm đơn vị?
- *(b)* Với ba khe, hai kim cạnh nhau lệch nhau một góc $\delta$. Ở những góc nào thì cả ba triệt tiêu nhau? Ở $\delta = 180°$, bình phương lớn bao nhiêu?
- *(c)* Màn nào là của hai khe, màn nào là của ba khe?
- *(d)* Mười chấm đầu tiên của mỗi màn được in ở dưới. Chỉ với chúng, bạn có phân biệt được hai màn không?
:::

::: figure fig:ope-problem-screens {fig=q1-03-problem-screens width=0.95}
Cho @exr:ope-three-slits. Hai cái màn, mỗi màn 2000 chấm tính ra, biểu đồ tần số của chúng, và mười chấm đầu tiên của mỗi màn.
:::

::: exercise exr:ope-turn-and-mirror {level=2 kind=context}
Đặt một mảnh giấy vuông lên bàn và viết chữ F lên đó. Quay một phần tư vòng ngược chiều kim đồng hồ là $R$, và cái gương đổi trên thành dưới là $M$.

- *(a)* Vẽ chữ F sau khi làm $R$ rồi $M$. Vẽ nó sau khi làm $M$ rồi $R$. Hai hình có giống nhau không?
- *(b)* Viết cả hai thành ma trận, như trong F1, và tính $RM - MR$.
- *(c)* Kể ra hai phép quay mà bạn được đổi thứ tự.
- *(d)* Giao hoán tử bằng không cho biết điều gì về hai đại lượng? Lấy một cặp từ @sec:ope-order.
:::

## Cho một buổi tối dài

::: exercise exr:ope-lowest-of-a-spring {level=3 kind=derivation}
Một hạt có khối lượng $m$ được gắn vào một lò xo. Thế năng của nó là $\tfrac12k_\mathrm{f}x^2$. Một quả bóng nằm yên ở chính giữa có năng lượng bằng không. Electron hay nguyên tử thì không thể có năng lượng ấy.

- *(a)* Viết năng lượng trung bình theo $\langle x^2\rangle$ và $\langle p^2\rangle$. Vì sao nó ít nhất bằng $\frac{(\Delta p)^2}{2m} + \tfrac12k_\mathrm{f}(\Delta x)^2$?
- *(b)* Dùng @eq:ope-uncertainty để bỏ $\Delta p$ đi. Với $\Delta x$ nào thì kết quả nhỏ nhất?
- *(c)* Chứng tỏ rằng không trạng thái nào có năng lượng thấp hơn $\tfrac12\hbar\sqrt{k_\mathrm{f}/m}$.
- *(d)* Có trạng thái nào đạt đến con số này không? Trạng thái nào?
- *(e)* Làm như thế cho cái hộp, với $\Delta x$ nhiều nhất là $L/2$. Với 1 nm, kết quả đến gần 0,376 eV được bao nhiêu?
:::

::: exercise exr:ope-given-average {level=3 kind=computation}
Bạn muốn có một trạng thái trong hộp 1 nm với năng lượng trung bình 1,00 eV.

- *(a)* Xây nó từ mức 1 và mức 2. Tìm cả hai xác suất và cả hai phần góp.
- *(b)* Xây nó từ mức 1 và mức 3.
- *(c)* Tìm độ trải của năng lượng trong cả hai trạng thái. Trạng thái nào gần với một năng lượng xác định hơn?
- *(d)* Có trạng thái dừng nào có 1,00 eV không?
- *(e)* Chứng tỏ rằng trong hộp này, không trạng thái nào có năng lượng trung bình dưới 0,376 eV.
:::

::: exercise exr:ope-back-at-the-start {level=3 kind=derivation views=true}
Đặt một hàm bất kì vào một cái hộp phẳng rồi thả nó ra. Đám mây của nó sẽ nhảy múa lung tung. Nhưng mọi năng lượng của hộp đều là bội nguyên của $E_1$.

- *(a)* Chứng tỏ rằng sau $t_1 = h/E_1$, trạng thái trở về như lúc đầu. Với 1 nm, thời gian ấy là bao lâu?
- *(b)* Sau một nửa thời gian này, đám mây ở đâu? Hãy xem kim của các mức chẵn và của các mức lẻ làm gì. So $\psi_j(L - x)$ với $\psi_j(x)$.
- *(c)* Vẽ ba thứ cho một electron bắt đầu là một ngọn đồi hẹp ở $x = L/4$: đám mây lúc đầu, sau $t_1/2$ và sau $t_1$. Bên cạnh mỗi đám mây, vẽ kim của các mức 1, 2 và 3.
- *(d)* Trong một cái giếng có tường mềm, các năng lượng không theo quy tắc như thế. Điều gì thay đổi?
:::

::: exercise exr:ope-light-that-beats {level=3 kind=estimation}
Một chớp sáng ngắn đưa nhiều phân tử giống nhau vào một tổng của hai trạng thái. Ánh sáng mà chúng phát ra mạnh lên rồi yếu đi, cứ thế, và tắt dần (@fig:ope-problem-quantum-beat). Các con số là tự đặt ra.

- *(a)* Đọc thời gian của một lượt đung đưa. Hai năng lượng cách nhau bao nhiêu?
- *(b)* Mỗi phân tử có những phân tử ở quanh hơi khác nhau, nên hiệu năng lượng không giống nhau ở mọi phân tử. Giả sử nó thay đổi 1 %. Sau chừng bao nhiêu lượt thì các phân tử lệch nhịp nhau?
- *(c)* Một thuốc nhuộm có bước nhảy 2,2 eV, và dải hấp thụ của nó rộng chừng 0,2 eV. Hãy coi bề rộng ấy là mức thay đổi. Đám mây của nhiều phân tử thuốc nhuộm đung đưa cùng nhịp được bao lâu, tính bằng femtô giây và bằng số lượt?
- *(d)* Khi ánh sáng không còn mạnh yếu theo nhịp nữa, *một* phân tử có buộc phải ngừng đung đưa không?
:::

::: figure fig:ope-problem-quantum-beat {fig=q1-03-problem-quantum-beat width=0.9}
Cho @exr:ope-light-that-beats. Độ sáng của một ánh sáng tự đặt ra, sau một chớp ngắn.
:::

::: exercise exr:ope-two-theories {level=3 kind=context}
Hai người bạn xem cùng một đoạn phim về các chấm. Ana nói: "Trước khi có chấm, electron không có vị trí nào." Ben nói: "Lúc nào nó cũng có một vị trí, và một sóng dẫn đường cho nó." Bài này không có câu trả lời nào được mọi nhà vật lí chấp nhận.

- *(a)* Viết ra hai sự thật trong đoạn phim mà cả hai người đều giải thích được.
- *(b)* Viết ra một lí thuyết đơn giản mà đoạn phim *loại bỏ* được, và nói nhờ quan sát nào.
- *(c)* Ben phải cho thấy điều gì thì Ana mới đổi ý? Ana phải cho thấy điều gì?
- *(d)* Khi một lí thuyết không nói gì về một câu hỏi mà không thí nghiệm nào quyết định được, đó có phải là lỗi của nó không? Viết năm câu, ủng hộ hoặc phản đối.
:::
