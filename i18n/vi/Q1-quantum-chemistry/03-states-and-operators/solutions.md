---
title: Lời giải
source: content/Q1-quantum-chemistry/03-states-and-operators/solutions.md
source_hash: 26ac384a
translator: agent:vi-2026-12
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:ope-average
1. Dấu A, ở dưới đỉnh, là vị trí hay gặp nhất. Dấu B là trung bình. Cái đuôi dài ở bên phải kéo nó ra xa đỉnh, như một đứa trẻ ngồi tận đầu cái bập bênh. Dấu C chỉ là một chỗ ở xa trong cái đuôi.
2. Bình phương của mức 2 nhìn từ trái hay từ phải đều như nhau. Vậy hai nửa có cùng xác suất, và cộng lại chúng có 100 %.
3. Trung bình là 2 nm. Độ trải là $0{,}181 \times 4 = 0{,}72$ nm.
4. Một chấm gần như không nói gì. 0,23 nm là một kết quả bình thường của mức 1, và của phần lớn các mức khác cũng vậy. Trung bình nói về nhiều cái hộp.
:::

::: answer chk:ope-operators
1. Hàm thứ nhất và hàm thứ ba. Hàm thứ nhất đi ra cao gấp đôi, nên giá trị riêng của nó là 2. Hàm thứ ba đi ra bị lật ngược, và giá trị riêng của nó là −1. Hàm thứ hai đổi hình dạng.
2. $\mathrm{e}^{-3x}$ là hàm riêng, với giá trị riêng −3. $x^2$ cho $2x$, nên không phải.
3. $\hat H(5\psi) = 5\hat H\psi = 10\ \mathrm{eV}\times\psi$, tức là 2 eV nhân với $5\psi$. Trạng thái ấy có 2 eV. Một thừa số đứng trước không làm gì thay đổi.
4. Không. Hàm riêng có năng lượng là một trong các mức, mà 0,5 eV không phải là mức nào. Nó phải là tổng của ít nhất hai mức.
:::

::: answer chk:ope-travel
1. Kim B, kim đã quay nhiều nhất. Trong nửa femtô giây, kim của các mức 1, 2 và 3 quay được 16°, 65° và 147°, theo tỉ lệ 1, 4, 9.
2. Về bên trái. Năng lượng là $0{,}0381 \times 10^2 = 3{,}81$ eV.
3. Trung bình bằng không. Một lần đo cho một động lượng gần $+3\pi\hbar/L$ hoặc gần $-3\pi\hbar/L$. Giá trị này không hoàn toàn xác định, vì sóng dừng lại ở hai bức tường.
4. Đám mây không chuyển động, và động lượng trung bình bằng không. Phần ấy đúng. Nhưng một lần đo động lượng cho một giá trị khác không, và trạng thái có năng lượng chuyển động.
:::

::: answer chk:ope-sums
1. Mức 1 và mức 3, với 128 và 72 trong 200 lần. Các xác suất là 0,64 và 0,36, nên các phần góp có độ lớn 0,8 và 0,6. Danh sách không cho biết gì về góc giữa hai kim.
2. Bước nhảy là $3{,}384 - 0{,}376 = 3{,}008$ eV, và một lượt đung đưa mất 1,37 fs. Vị trí trung bình vẫn ở chính giữa, vì cả hai hàm nhìn từ trái hay từ phải đều như nhau. Đám mây lần lượt hẹp lại rồi rộng ra.
3. Chúng giống nhau ở xác suất của hai năng lượng, 0,36 và 0,64, và do đó ở năng lượng trung bình. Chúng khác nhau ở vị trí. Lúc đầu, một đám mây phần lớn nằm ở nửa trái, còn đám kia là ảnh trong gương của nó.
4. Lại là $E_2$. Sau phép đo thứ nhất, electron ở mức 2, và đó là trạng thái dừng.
:::

::: answer chk:ope-limits
1. Câu thứ hai. Câu thứ nhất nói về một cú đá, và câu thứ ba hi vọng vào một thấu kính tốt hơn. Định luật nói về hai danh sách kết quả.
2. Nó cho $x f' - (xf)' = -f$. Hàm đi ra với dấu ngược lại.
3. Nó nhỏ đi bốn lần. Độ trải của động lượng còn một nửa, và năng lượng tỉ lệ với bình phương của độ trải ấy.
4. $\Delta p \ge 5{,}3\times10^{-29}$ kg m/s, nên độ trải của tốc độ ít nhất là $5{,}3\times10^{-26}$ m/s. Trong cả tuổi của vũ trụ, một viên bi như thế bò được chừng 20 nm. Không người chơi nào nhận ra.
:::

::: answer chk:ope-rules
1. (a) Trạng thái. (b) Phần góp. (c) Thời gian.
2. Còn tuỳ người bạn muốn nói gì. "Khi nhìn thì bạn gặp nó ở một chỗ nào đó" suy ra được từ quy tắc 1, vì mọi xác suất cộng lại bằng một. "Nó có vị trí cả khi không ai nhìn" thì không có trong các quy tắc, và không suy ra được từ chúng. Lí thuyết ở @sec:ope-before-the-dot thêm điều ấy vào, và được cùng những chấm như thế.
3. Trạng thái, khi chương ấy lấy diện tích dưới $\psi^2$ làm xác suất. Toán tử, khi chương ấy chia độ cong cho độ cao. Kết quả, khi chương ấy nói rằng một thuốc nhuộm nhảy từ mức này sang mức khác.
:::

## Những bước đầu tiên

::: solution exr:ope-tent
*(a)* 0,5 nm, vì cái lều là ảnh trong gương của chính nó.

*(b)* Hai nửa có cùng diện tích, nên $2B^2\int_0^{1/2}x^2\,\mathrm{d}x = B^2/12 = 1$, và $B^2 = 12$. Ở chính giữa, $\psi^2 = 12/4 = 3$ cho mỗi nm. Mức 1 ở đó chỉ có 2.

*(c)* $2 \times 12 \times \frac13(0{,}5^3 - 0{,}45^3) = 0{,}271$. Mức 1 có 0,198. Cái lều thì nhọn, nên nó giữ electron ở gần chính giữa nhiều hơn.
:::

::: solution exr:ope-own-or-not
*(a)* $\sin 3x$ với −9, $\mathrm{e}^{2x}$ với 4, và $\cos x + \sin x$ với −1. Hàm $x^3$ cho $6x$, nên không phải là hàm riêng.

*(b)* Chỉ có $\mathrm{e}^{2x}$, với 2. Độ dốc của một hàm sin là một hàm cosin, và độ dốc của $\cos x + \sin x$ là $\cos x - \sin x$.

*(c)* Không. Kết quả là $-9\sin3x - \sin x$. Hai phần bị kéo giãn với hai hệ số khác nhau, nên hình dạng thay đổi. Tổng của hai hàm riêng chỉ là hàm riêng nếu cả hai có cùng giá trị riêng, như $\cos x$ và $\sin x$.
:::

::: solution exr:ope-read-the-list
*(a)* Các xác suất là 0,09; 0,36 và 0,55, nên các phần góp có độ lớn 0,30; 0,60 và 0,74.

*(b)* $(45 \times 0{,}376 + 180 \times 1{,}504 + 275 \times 3{,}384)/500 = 2{,}44$ eV. Không electron nào có năng lượng ấy.

*(c)* Không. Với 500 cái hộp, số lần gặp mức 2 tản mát chừng $\sqrt{500 \times 0{,}36 \times 0{,}64} = 10{,}7$. Con số 171 cách 180 chưa đến một độ trải.
:::

::: solution exr:ope-which-cloud-moves
Chỉ (c) và (e). Ở cả hai, trong trạng thái có hai năng lượng khác nhau.

Mức 3 đứng yên, có hay không có thừa số i cũng vậy, vì nó chỉ quay cái kim chung. Ở (d), hai trạng thái có *cùng* năng lượng. Kim của chúng luôn giữ cùng nhịp, và tổng là một hàm cosin đứng mãi trên cái vòng. Ở (e), một ngọn đồi chạy quanh vòng.
:::

## Hai ý cùng một lúc

::: solution exr:ope-bell
*(a)* $C^2 = 1/(s\sqrt{2\pi})$.

*(b)* Viết $u$ thay cho $\mathrm{e}^{-x^2/2s^2}$. Đạo hàm của $xu$ là $u - x^2u/s^2$. Ở rất xa về cả hai phía, hàm $xu$ bằng không, nên diện tích dưới đạo hàm của nó bằng không. Vậy diện tích dưới đường $x^2u$ bằng $s^2$ lần diện tích dưới đường $u$, và $\langle x^2\rangle = s^2$. Vị trí trung bình bằng không.

*(c)* $\psi' = -x\psi/2s^2$, nên diện tích dưới đường $\psi'^2$ là $\langle x^2\rangle/4s^4 = 1/4s^2$. Khi đó $\Delta p = \hbar/2s$ và $\Delta x\,\Delta p = \hbar/2$. Đường hình chuông đạt đúng giới hạn.

*(d)* $0{,}0381/(4 \times 0{,}1^2) = 0{,}95$ eV.
:::

::: solution exr:ope-real-momentum-zero
*(a)* $\langle p\rangle = -\mathrm{i}\hbar\int\psi\psi'\,\mathrm{d}x$. Hàm $\psi^2$ có đạo hàm $2\psi\psi'$, và nó bằng không ở cả hai bức tường. Vậy diện tích bằng không. Bạn cũng có thể lập luận mà không cần đến nó: kết quả sẽ là i nhân với một số thực, mà trung bình của những giá trị đo được phải là số thực. Chỉ có số không là cả hai.

*(b)* Đạo hàm là $(f' + \mathrm{i}kf)\,\mathrm{e}^{\mathrm{i}kx}$. Bản có dấu sao của $\psi$ làm mất cái kim. Vậy theo (a), $\langle p\rangle = -\mathrm{i}\hbar\int ff'\,\mathrm{d}x + \hbar k\int f^2\,\mathrm{d}x = \hbar k$. Một ngọn đồi thực mang trên nó một hàng kim đang quay thì bay với động lượng $\hbar k$.

*(c)* Độ trải của động lượng là $\pi\hbar/L$, khác không. Năng lượng chuyển động là 0,376 eV với hộp 1 nm. Trung bình bằng không vì cả hai hướng đều có mặt với phần bằng nhau.
:::

::: solution exr:ope-swing-of-other-boxes
*(a)* Lâu gấp bốn. Các năng lượng nhỏ đi bốn lần, nên bước nhảy là $1{,}128/4 = 0{,}282$ eV, và một lượt đung đưa mất 14,7 fs.

*(b)* Thời gian tăng theo $L^2$, nên $L = \sqrt{100/3{,}67} = 5{,}2$ nm.

*(c)* $4{,}136/10{,}2 = 0{,}405$ fs. Trong 14,7 fs có chừng 36 lượt như thế. Vì vậy, trước khi có những chớp sáng ngắn hơn một femtô giây, không ai theo dõi được các electron trong nguyên tử.
:::

::: solution exr:ope-slope-squared
*(a)* Diện tích dưới đường $-\psi\psi''$ bằng diện tích dưới đường $\psi'^2$, vì $\psi\psi'$ bằng không ở cả hai bức tường. Nhân với $\hbar^2/2m_\mathrm{e}$.

*(b)* Độ dốc là một bậc thang: $+B$ ở bên trái và $-B$ ở bên phải. Bình phương của nó là một đường nằm ngang ở $B^2 = 12$ cho mỗi nm³. Diện tích dưới đường này trên cả cái hộp là năng lượng, chỉ còn thiếu thừa số.

*(c)* $0{,}0381 \times 12 = 0{,}457$ eV. Mức 1 có 0,376 và parabol có 0,381 eV. Cái lều đắt hơn 22 %, vì nó nhọn ở chính giữa.

*(d)* Ở mọi vị trí trừ chính giữa, $\psi'' = 0$, nên con đường thứ nhất có vẻ cho số không. Tất cả độ cong nằm ở một cái góc, nơi đạo hàm cấp hai không phải là một con số. Con đường thứ hai không gặp khó khăn gì ở đó.
:::

::: solution exr:ope-three-slits
*(a)* Các kim cộng lại dài 1, 2 và 3. Xác suất là bình phương: 1, 4 và 9.

*(b)* Ba kim bằng nhau triệt tiêu nhau khi chúng tạo thành một tam giác, ở 120° và ở 240°. Ở 180°, hai kim ngoài chỉ về một phía và kim giữa chỉ về phía kia. Tổng dài 1, và bình phương là 1.

*(c)* Màn có một ngọn đồi nhỏ nằm giữa hai ngọn đồi lớn là của ba khe. Ngọn đồi nhỏ thấp hơn ngọn lớn chín lần. Với hai khe, mọi ngọn đồi đều cùng một loại.

*(d)* Không. Mười chấm không cho thấy vân nào cả. Chỗ khác nhau nằm ở những nơi luôn trống, và muốn thấy chúng thì bạn cần mấy trăm chấm.
:::

::: solution exr:ope-turn-and-mirror
*(a)* Không giống nhau. Hình này là hình kia sau khi quay nửa vòng.

*(b)* Với $R = \begin{pmatrix}0 & -1\\1 & 0\end{pmatrix}$ và $M = \begin{pmatrix}1 & 0\\0 & -1\end{pmatrix}$, các tích là $RM = \begin{pmatrix}0 & 1\\1 & 0\end{pmatrix}$ và $MR = \begin{pmatrix}0 & -1\\-1 & 0\end{pmatrix}$. Hiệu là $2RM$, khác không.

*(c)* Hai phép quay bất kì trong mặt phẳng của bàn, hoặc hai phép quay quanh cùng một trục.

*(d)* Hai đại lượng ấy có thể cùng xác định trong một trạng thái. Vị trí theo $y$ và động lượng theo $x$ là một cặp như vậy, và năng lượng với động lượng trên sàn phẳng cũng thế.
:::

## Cho một buổi tối dài

::: hint exr:ope-lowest-of-a-spring
$\langle x^2\rangle$ là $(\Delta x)^2$ cộng với bình phương của vị trí trung bình, nên không bao giờ nhỏ hơn $(\Delta x)^2$. Ở câu (b), hãy viết $u$ thay cho $(\Delta x)^2$. Một tổng có dạng $a/u + bu$ nhỏ nhất ở chỗ hai số hạng bằng nhau.
:::

::: answer exr:ope-lowest-of-a-spring
*(a)* $\langle E\rangle = \langle p^2\rangle/2m + \tfrac12k_\mathrm{f}\langle x^2\rangle$. Theo @eq:ope-spread, $\langle x^2\rangle = (\Delta x)^2 + \langle x\rangle^2$, và với $p$ cũng thế. Bình phương của các trung bình không âm, nên bỏ chúng đi thì tổng nhỏ đi hoặc giữ nguyên.

*(b)* $\langle E\rangle \ge \frac{\hbar^2}{8m\,(\Delta x)^2} + \tfrac12k_\mathrm{f}(\Delta x)^2$. Hai số hạng bằng nhau khi $(\Delta x)^4 = \hbar^2/(4mk_\mathrm{f})$, tức là $(\Delta x)^2 = \hbar/(2\sqrt{mk_\mathrm{f}})$.

*(c)* Khi đó mỗi số hạng là $\tfrac14\hbar\sqrt{k_\mathrm{f}/m}$, và tổng là $\tfrac12\hbar\sqrt{k_\mathrm{f}/m}$.

*(d)* Có. Muốn vậy, tích phải đúng bằng giới hạn và cả hai trung bình phải bằng không. Đường hình chuông của @exr:ope-bell với $s = \Delta x$ làm được. Chương 4 tìm ra cùng trạng thái ấy từ phương trình sóng.

*(e)* Trong hộp, $\Delta x$ nhiều nhất là $L/2$, nên $\Delta p$ ít nhất là $\hbar/L$, và năng lượng ít nhất là $\hbar^2/2m_\mathrm{e}L^2 = 0{,}038$ eV. Mức thấp nhất thật cao gấp mười lần. Giới hạn này đúng, nhưng ở đây nó kém, vì tường cứng thì khác một cái chuông.
:::

::: hint exr:ope-given-average
Với xác suất $P$ cho mức trên, trung bình là $E_1 + P(E_j - E_1)$. Với độ trải của hai giá trị, hãy dùng $\sqrt{P(1 - P)}$ nhân với khoảng cách của chúng. Ở câu (e), viết trung bình thành tổng trên mọi mức, rồi thay mỗi năng lượng bằng năng lượng nhỏ nhất.
:::

::: answer exr:ope-given-average
*(a)* $P_2 = (1{,}00 - 0{,}376)/1{,}128 = 0{,}553$ và $P_1 = 0{,}447$. Các phần góp có độ lớn 0,668 và 0,744. Dấu và góc của chúng thì tuỳ ý.

*(b)* $P_3 = 0{,}624/3{,}008 = 0{,}207$ và $P_1 = 0{,}793$, nên các phần góp là 0,890 và 0,455.

*(c)* $\sqrt{0{,}553 \times 0{,}447} \times 1{,}128 = 0{,}56$ eV, và $\sqrt{0{,}207 \times 0{,}793} \times 3{,}008 = 1{,}22$ eV. Trạng thái thứ nhất gần hơn, và vẫn còn xa mới là xác định.

*(d)* Không. Các mức là 0,376; 1,504; 3,384 eV và cứ thế.

*(e)* $\langle E\rangle = \sum_j P_jE_j \ge \sum_j P_jE_1 = E_1$, vì mỗi năng lượng ít nhất bằng $E_1$ và các xác suất cộng lại bằng một. Dòng ngắn này là toàn bộ ý tưởng của Chương 7.
:::

::: hint exr:ope-back-at-the-start
Trong khi kim của mức 1 quay một vòng thì kim của mức $j$ quay $j^2$ vòng. Sau một nửa thời gian, nó đã quay $j^2/2$ vòng. Khi nào đó là một số nguyên, và khi nào còn dư nửa vòng?
:::

::: answer exr:ope-back-at-the-start
*(a)* Sau $h/E_1$, kim của mức $j$ đã quay đúng $j^2$ vòng. Mọi kim chỉ như lúc đầu. Với 1 nm, thời gian ấy là 11,0 fs.

*(b)* Sau một nửa thời gian, kim của mức $j$ chẵn đã quay một số nguyên vòng, vì $j^2/2$ là số nguyên. Kim của mức $j$ lẻ còn dư nửa vòng và đổi dấu. Bây giờ hãy nhìn ảnh trong gương: $\psi_j(L - x)$ là $\psi_j(x)$ với $j$ lẻ và $-\psi_j(x)$ với $j$ chẵn. Vậy sau $t_1/2$, trạng thái là ảnh trong gương của lúc đầu, nhân với −1. Đám mây là ảnh trong gương.

*(c)* Ngọn đồi ở $L/4$, rồi ở $3L/4$, rồi lại ở $L/4$. Kim của các mức 1, 2 và 3 ở $t_1/2$ cho thấy điều này. Mức 1 chỉ ngược lại, mức 2 chỉ như lúc đầu, và mức 3 chỉ ngược lại. Ở giữa các thời điểm ấy, đám mây có nhiều ngọn đồi.

*(d)* Thường thì các kim không bao giờ cùng trở về một lúc. Thỉnh thoảng trạng thái đến gần lúc đầu của nó, mỗi lần một khác đi chút ít.
:::

::: hint exr:ope-light-that-beats
Hai lượt đung đưa có thời gian hơi khác nhau thì lệch nhịp khi một bên chạy trước nửa vòng. Ở câu (c), hãy hỏi sau bao lâu thì cái kim ứng với 0,2 eV quay được nửa vòng.
:::

::: answer exr:ope-light-that-beats
*(a)* Một lượt đung đưa mất 120 fs, nên hai năng lượng cách nhau $4{,}136/120 = 0{,}034$ eV. Theo đơn vị của Chương 4, đó là 278 cm⁻¹.

*(b)* Nếu một phân tử đung đưa nhanh hơn phân tử khác 1 % thì sau 50 lượt, nó chạy trước nửa lượt.

*(c)* Kim của hai phân tử có bước nhảy khác nhau 0,2 eV lệch nhau nửa vòng sau $4{,}136/(2 \times 0{,}2) = 10$ fs. Một lượt đung đưa mất $4{,}136/2{,}2 = 1{,}9$ fs. Vậy có chừng năm lượt cùng nhịp, rồi nhiều cái ăng ten nhỏ ấy không còn làm việc cùng nhau nữa. Đây chỉ là một ước lượng về độ lớn, không hơn.

*(d)* Không. Nhịp mạnh yếu của ánh sáng thuộc về cả đám đông. Mỗi phân tử có thể cứ tiếp tục đung đưa, chỉ là không còn cùng nhịp với các phân tử ở quanh. Một phân tử thật còn mất năng lượng cho môi trường, và đó là chuyện khác.
:::

::: hint exr:ope-two-theories
Ở câu (b), hãy nghĩ đến những quả bóng, và đến việc đóng một khe. Ở câu (d), trước hết hãy quyết định bạn muốn gì ở một lí thuyết: những con số, hay một bức tranh về cái đang có ở đó.
:::

::: answer exr:ope-two-theories
*(a)* Chẳng hạn: mỗi electron làm một chấm rõ nét, và lần nào nhiều chấm cũng làm ra cùng những vân ấy.

*(b)* Những quả bóng đi qua khe này hoặc khe kia và không biết gì về khe thứ hai. Với những quả bóng như thế, màn của hai khe mở sẽ là tổng của hai màn, mỗi màn một khe. Thật ra thì có những chỗ nhận ít chấm hơn khi mở khe thứ hai.

*(c)* Chuyện này còn bỏ ngỏ. Chừng nào hai lí thuyết cho cùng xác suất với mọi kết quả thì đếm chấm không quyết định được gì. Một kết quả mà ở đó chúng khác nhau thì quyết định được, và chưa ai có kết quả như thế.

*(d)* Không có một câu trả lời hay duy nhất. Câu trả lời hay thì nói một lí thuyết dùng để làm gì, và nêu ra một cái giá. Về phía Ana: ta khẳng định ít hơn những điều không ai kiểm tra được. Về phía Ben: một bức tranh rõ ràng có thể dẫn đến những câu hỏi mà trước đó chưa ai hỏi.
:::
