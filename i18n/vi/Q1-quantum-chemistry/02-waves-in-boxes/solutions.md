---
title: Lời giải
source: content/Q1-quantum-chemistry/02-waves-in-boxes/solutions.md
source_hash: 508680f0
translator: agent:vi-2026-12
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:box-equation
1. Nó bằng $+1{,}5$. Độ cong chia cho độ cao vẫn như thế, $-1{,}5$.
2. Sóng ngắn hơn có năng lượng gấp bốn.
3. Hình thứ nhất và hình thứ ba. Cả hai đều quay về phía trục, một từ phía trên và một từ phía dưới. Hình thứ hai rời xa trục, nên nó thuộc về bên phải.
4. Độ cong bằng không mà độ cao thì không. Vậy ở đó $E = V$.
:::

::: answer chk:box-flat
1. Mức 6. Sóng dài $2 \times 3/6 = 1$ nm. Năng lượng là $0{,}376 \times 36/9 = 1{,}50$ eV.
2. C, B, D, A, với các xác suất 0,05; 0,14; 0,35 và 0,39. Cửa sổ C nằm ở một nút, còn A nằm ở ngọn đồi duy nhất của mức 1. Các ngọn đồi của mức 2 cũng cao như thế, nhưng hẹp hơn.
3. Bằng $1/\sqrt{1000}$, tức $1/31{,}6$. Đơn vị của $\psi^2$ là một chia cho chiều dài, nên đơn vị của $\psi$ là căn bậc hai của nó.
4. Mức 2 là một sóng, và nó ở cả hai nửa cùng một lúc. "Đi từ trái sang phải" là câu hỏi về một quả bóng.
:::

::: answer chk:box-dye
1. 832 nm. Các sai số là 95, 104, 71 và 52 nm, nên có lẽ còn thiếu 30 đến 50 nm. Đoán 860 đến 880 nm là hợp lí. Chúng tôi không tìm thấy số đo nào trong các nguồn của mình, nên ở đây không ai sửa cho bạn.
2. Khi đó mức 3 còn một chỗ trống. Bước nhảy từ mức 2 lên mức 3 có $9 - 4 = 5$ đơn vị, còn bước cũ có $16 - 9 = 7$.
3. Mỗi nguyên tử trong hai nguyên tử carbon góp một electron vào đám mây chung.
4. Gấp $1{,}1^2 = 1{,}21$ lần. Như thế được 397 nm, còn số đo là 423.
:::

::: answer chk:box-pencil
1. Quá thấp. Nó không có nút nào và không tới được trục, nên ngay cả với mức 1 nó cũng cong chưa đủ.
2. Giữa mức 1 và mức 2. Nó đã cắt trục một lần, nên với mức 1 nó cong quá nhiều. Muốn thành mức 2, nó phải quay trở lại trục.
3. Đi lên. Sóng có ít chỗ hơn ở trong tường. Mức phải nằm giữa 0,272 eV và 0,376 eV của tường cứng. (Giá trị tính ra là 0,298 eV.)
4. Hàng ấy sẽ thêm $-0{,}004$ thay cho $+0{,}035$. Đường cong sẽ đi vào tường dốc hơn nhiều, như thể giếng rộng hơn. Mức sẽ ra 0,247 eV, thấp hơn 9 %.
:::

::: answer chk:box-wall
1. Bức dày gấp đôi. Số mũ là $\kappa d$. Dày gấp đôi thì số mũ gấp đôi, còn cao gấp đôi chỉ nhân nó với $\sqrt 2$.
2. 1 eV, như ở trước tường, vì sàn vẫn thế.
3. Hàm đổi dấu. Nó phải bằng không ở chính giữa.
4. $\ln 2/(2 \times 10{,}87) = 0{,}032$ nm, tức 32 pm.
:::

::: answer chk:box-ring
1. Ở cái vòng. Bước nhảy của nó là $(4 - 1) \times 4 = 12$ đơn vị của cái hộp, còn cái hộp có $16 - 9 = 7$. Gấp 1,7 lần.
2. Các bức tường của hộp đòi nó bằng không ở hai đầu. Trên vòng không có tường. Hàm sóng chỉ phải gặp lại chính nó.
3. $(1,1)$ với 2 đơn vị, một trạng thái. $(1,2)$ và $(2,1)$ với 5, hai trạng thái. $(2,2)$ với 8, một trạng thái. $(1,3)$ và $(3,1)$ với 10, hai trạng thái.
4. Cả hai đều hạ xuống theo cùng một tỉ lệ, 9 %, vì $(1/1{,}21 + 1)/2 = 0{,}913$. Không mức nào tách ra, vì mỗi mức chỉ có một trạng thái.
:::

## Những bước đầu tiên

::: solution exr:box-left-quarter
*(a)* Một phần tư.

*(b)* Với $j = 1$, hàm sin thứ hai bằng không và hàm thứ nhất là $\sin 90° = 1$. Vậy $P = 0{,}25 - 1/(2\pi) = 0{,}091$. Với $j = 2$, đó là sin của 180° và của 0°, cả hai bằng không, và $P = 0{,}25$.

*(c)* Nửa trái của mức 2 chứa trọn một ngọn đồi, nên nó có một nửa xác suất. Ngọn đồi đối xứng, và vạch một phần tư đi qua đúng đỉnh của nó. Một nửa của một nửa là một phần tư.
:::

::: solution exr:box-eight-electrons
*(a)* Các mức từ 1 đến 4, mỗi mức hai electron.

*(b)* $0{,}376 \times (25 - 16)/1{,}5^2 = \qty{1.50}{eV}$.

*(c)* $1240/1{,}504 = 824$ nm. Đó là hồng ngoại, nên mắt không thấy thiếu gì, và cái cốc sẽ trông không màu. (Cũng có những bước nhảy lớn hơn. Bước từ mức 3 lên mức 5 cần 464 nm, màu xanh lam. Mỗi bước nhảy hấp thụ ánh sáng mạnh đến đâu là câu hỏi dành cho P5.)
:::

::: solution exr:box-how-many-nodes
*(a)* $j^2 = 4{,}61 \times 4/0{,}376 = 49$, nên $j = 7$, và có sáu nút.

*(b)* $2 \times 2{,}0/7 = 0{,}571$ nm.

*(c)* Ở nửa bước sóng, cách tường 0,286 nm.
:::

::: solution exr:box-which-dye
*(a)* Vàng: ba carbon, sáu electron trên ba mức. Tím đỏ: năm carbon và tám electron. Xanh lam lục: bảy carbon và mười electron. Từ lọ này sang lọ kế tiếp, cái hộp dài ra, và mọi bước nhảy của nó nhỏ đi.

*(b)* Lọ xanh lam lục. Nó hấp thụ ánh sáng mạnh nhất ở 650 nm. Hai lọ kia hấp thụ bước sóng ngắn hơn và để ánh sáng đỏ đi qua.

*(c)* Cái lọ không cho thấy thứ mà nó lấy đi. Nó cho thấy phần còn lại. Thuốc nhuộm lấy đi ánh sáng đỏ thì trông có màu xanh lam lục.
:::

## Hai ý cùng một lúc

::: solution exr:box-parabola
*(a)* Nó bằng không ở cả hai bức tường, và ở trong không có nút nào. Điều đó hợp với trạng thái thấp nhất.

*(b)* $\int_0^L x^2(L - x)^2\,\mathrm{d}x = L^5\left(\tfrac13 - \tfrac12 + \tfrac15\right) = L^5/30$. Diện tích bằng một khi $B^2 = 30/L^5$.

*(c)* Với $u = x/L$, xác suất là $30\left[\tfrac{u^3}{3} - \tfrac{u^4}{2} + \tfrac{u^5}{5}\right]$ từ $\tfrac13$ đến $\tfrac23$. Nó bằng $47/81 = 0{,}580$. Hàm sin cho 0,609. Parabol thoải hơn một chút.

*(d)* Độ cong ở đâu cũng bằng $-2B$. Chia cho độ cao, ta được $-2/[x(L - x)]$. Ở chính giữa nó là $-8/L^2$, còn ở gần tường nó lớn lên mãi. Trên sàn phẳng, phương trình đòi ở mọi chỗ cùng một con số. (Với hàm đúng, số ấy là $-\pi^2/L^2 = -9{,}87/L^2$.)
:::

::: solution exr:box-proton
Lời đoán: thấp hơn, chừng 2000 lần, vậy tính bằng những phần mười meV.

*(a)* Khối lượng nằm ở dưới gạch phân số, nên hãy chia cho 1836. Trong 1 nm: $0{,}376/1836 = \qty{2.05e-4}{eV}$. Trong 0,1 nm nó gấp một trăm lần, 0,0205 eV.

*(b)* Trong hộp 1 nm, các bước nhảy nhỏ hơn phần nhận từ xung quanh cả trăm lần. Proton ở nhiều mức cùng một lúc, và nó xử sự gần như một quả bóng. Trong hộp 0,1 nm, mức kế tiếp cao hơn $3 \times 0{,}0205 = 0{,}06$ eV, hơn gấp đôi 0,026. Ở đó các mức đáng kể. Trong phân tử, một nguyên tử hydrogen có chỗ rộng chừng ấy.

*(c)* Đuôi của electron sẽ dài 195 pm. Với proton, nó ngắn hơn $\sqrt{1836} = 42{,}8$ lần, còn 4,6 pm.
:::

::: solution exr:box-one-soft-wall
*(a)* Đường cong xuất phát từ không ở tường cứng, có một ngọn đồi, và chìm dần vào tường mềm. Ở trong không có nút nào.

*(b)* Bạn thấy một cái giếng 1 nm có hai tường mềm 5 eV. Đường cong của bạn và ảnh của nó làm thành một hàm có nút ở chính giữa. Đó là mức 2.

*(c)* Các mức của cái giếng ban đầu là những mức của cái giếng sau có nút ở chính giữa, tức là mức 2 và mức 4: 1,08 và 4,06 eV. Các mức khác không vừa, vì chúng không bằng không ở tường cứng.
:::

::: solution exr:box-two-boxes-joined
*(a)* Trước: hai cái hộp, mỗi hộp có một electron ở mức 1, tại $0{,}376/0{,}25 = 1{,}50$ eV. Sau: một cái hộp 1 nm có cả hai electron ở mức 1, tại 0,376 eV.

*(b)* Từ $2 \times 1{,}504 = 3{,}01$ eV xuống $2 \times 0{,}376 = 0{,}75$ eV. Nó giảm 2,26 eV.

*(c)* Các electron đẩy nhau, mà bây giờ chúng ở chung một căn phòng. Điều này làm phần lợi nhỏ đi. Hai hạt nhân đẩy nhau, và điều này cũng làm nó nhỏ đi. Nhưng ở giữa hai hạt nhân, electron được cả hai kéo. Điều này làm phần lợi lớn lên, mà cái sàn phẳng không biết gì về nó. Nêu hai trong ba điều này là đủ.
:::

::: solution exr:box-without-the-rings
*(a)* Như với thuốc nhuộm thứ hai của ta, 453 nm. Số đo là 445.

*(b)* $L = \sqrt{0{,}376 \times 9 \times 445/1240} = 1{,}102$ nm. Quy tắc cho $8 \times 0{,}139 = 1{,}112$ nm. Vậy đoạn thêm là $-10$ pm, gần như không có gì.

*(c)* Cái mạch vẫn thế, mà đoạn thêm đã mất đi cùng với hai cái vòng. Vậy gần như toàn bộ 121 pm là do hai cái vòng.

*(d)* Nó bênh vực đoạn thêm. Một miếng vá tình cờ sẽ không biến mất khi bạn bỏ đi đúng thứ mà nó đại diện. Dù vậy, đây mới là một thuốc nhuộm. Người đọc cẩn thận sẽ đòi thêm một cái thứ hai.
:::

::: solution exr:box-two-currents
*(a)* $\kappa = \ln(1/0{,}21)/(2 \times 0{,}075) = 10{,}4$ cho mỗi nanômét, và $1/\kappa = 96$ pm.

*(b)* $\kappa^2/26{,}25 = 4{,}12$ eV.

*(c)* Khoảng cách thật nhỏ hơn, nên $\kappa$ thật lớn hơn 5 %. Độ cao có bình phương của nó, nên lớn hơn 10 %, tức 4,55 eV. Ở đây, một sai số về chiều dài được tính hai lần.
:::

::: solution exr:box-benzene-wire
*(a)* Sóng dài bằng cái vòng, 0,83 nm. Tốc độ là $h/(m_\mathrm{e}\lambda) = \qty{8.7e5}{m/s}$.

*(b)* $0{,}834 \times 10^{-9}/(8{,}7 \times 10^5) = \qty{9.6e-16}{s}$, chừng 1 fs.

*(c)* Chừng hai mươi vòng. Các electron đã đi quanh vòng nhiều lần trước khi các nguyên tử kịp xê dịch. Vậy đối với electron, các hạt nhân gần như đứng yên. Cả cuốn sách dùng điều này, và Chương 10 đặt tên cho nó.
:::

## Cho một buổi tối dài

::: hint exr:box-pencil-again
Với bước 0,10 nm, hệ số là $26{,}25 \times 0{,}01 = 0{,}2625$. Mép ở bước 5, và ở đó $V = 1$ eV. Bước đầu tiên chỉ nhận một nửa độ cong.
:::

::: answer exr:box-pencil-again
*(a)* Trên không, và dưới 0,272 eV, là mức khi tường cao 5 eV. Tường thấp hơn để sóng ngấm nhiều hơn.

*(b)* Với $E = 0{,}23$ eV, mỗi bước thêm $-0{,}0604$ lần độ cao ở trong giếng, $+0{,}202$ lần ở mép và $+0{,}465$ lần ở trong tường.

*(c)* Độ cao ở các bước từ 0 đến 10, với 0,23 eV: 1; 0,970; 0,881; 0,739; 0,553; 0,333; 0,180; 0,111; 0,093; 0,119; 0,200. Với 0,24 eV: 1; 0,969; 0,876; 0,728; 0,535; 0,307; 0,141; 0,041; −0,041; −0,141; −0,307. Đường thứ nhất chạy vọt lên, đường thứ hai chạy vọt xuống. Ở bước 10, số không nằm ở bốn phần mười quãng đường, nên mức ở 0,234 eV.

*(d)* Cao hơn 2 %. Bước ngắn đi một nửa thì sai số còn một phần tư, chừng 0,5 %. (Với bước 0,05 nm, bút chì cho 0,230 eV.)
:::

::: hint exr:box-gap-that-stays
Với (b), hãy dùng hai đầu của bảng, $1/(2q+1) = 0{,}2$ và 0,032. Mạch dài vô tận có $1/(2q + 1) = 0$. Với (d), hãy nghĩ đến @fig:box-flat-high-low-potential: ở đâu thì rẻ hơn?
:::

::: answer exr:box-gap-that-stays
*(a)* Trung bình là 140,5 pm. Có $2q$ electron, nên bước nhảy đi từ mức $q$ lên mức $q + 1$. Trong cái hộp dài $2q + 1$ liên kết, nó bằng $0{,}376\,(2q + 1)/[(2q + 1) \times 0{,}1405]^2 = 19{,}0/(2q + 1)$ eV. Như thế được 3,81 eV với $q = 2$ và 0,61 eV với $q = 15$. Các photon đo được có 5,71 và 2,46 eV. Vậy cái hộp phẳng không đúng, và với mạch dài nó lệch tới bốn lần.

*(b)* Đường thẳng của chúng tôi là $1{,}86\ \mathrm{eV} + 19{,}7\ \mathrm{eV}/(2q + 1)$. Với mạch dài vô tận còn lại 1,86 eV. Độ dốc gần với số 19,0 của cái hộp.

*(c)* Bốn thuốc nhuộm cho $0{,}35\ \mathrm{eV} + 15{,}4\ \mathrm{eV}/N$. Đường thẳng của chúng đi gần đến không. Các liên kết của chúng đều giống nhau, còn các liên kết của carotene thì không.

*(d)* Hai trạng thái cong gần như nhau. Nhưng một trạng thái có electron ở nơi sàn thấp, còn trạng thái kia ở nơi sàn cao. Chỗ khác nhau ấy còn mãi, dù mạch dài đến đâu. Kuhn biến điều này thành một công thức có một con số cho các ngọn đồi, 2,0 eV, và công thức ấy theo sát bảng trong vòng 9 % [@kuhn1949].

*(e)* Muốn có màu xanh lam thì cần một thuốc nhuộm hấp thụ ánh sáng cam ở gần 600 nm, tức 2,07 eV. Đường thẳng của chúng tôi đạt tới đó khi $q = 46$. Mạch dài nhất trong bảng chỉ dài bằng một phần ba. Vì thế họ hàng của carotene có màu vàng, cam và đỏ.
:::

::: hint exr:box-no-overlap
Với (b): $\sin u \sin v = \tfrac12\cos(u - v) - \tfrac12\cos(u + v)$. Với (c): đạo hàm của $\psi_i'\psi_j - \psi_i\psi_j'$ là $\psi_i''\psi_j - \psi_i\psi_j''$.
:::

::: answer exr:box-no-overlap
*(a)* Nó bằng không. Ở nửa trái, cả hai hàm đều dương. Ở nửa phải, $\psi_2$ âm còn $\psi_1$ vẫn như trước, nên diện tích ấy trở lại với dấu ngược.

*(b)* Tích là hiệu của hai hàm cosin có $i - j$ và $i + j$ nửa sóng trong hộp. Mỗi hàm có diện tích bằng không từ 0 đến $L$, vì ở cuối hộp $\sin[(i \pm j)\pi] = 0$.

*(c)* Nhân rồi lấy hiệu. Thế năng tự mất đi:
$$ -\frac{\hbar^2}{2m_\mathrm{e}}\left(\psi_i''\psi_j - \psi_i\psi_j''\right) = (E_i - E_j)\,\psi_i\psi_j. $$
Lấy tích phân trên cả hộp. Vế trái là độ thay đổi của $\psi_i'\psi_j - \psi_i\psi_j'$ từ tường này đến tường kia. Nó bằng không, vì cả hai hàm bằng không ở hai bức tường. Vậy tích phân ở vế phải bằng không mỗi khi $E_i \neq E_j$.

*(d)* Có. Hãy lấy cả đường thẳng thay cho cái hộp. $V$ đã mất đi, nên hình dạng của nó không quan trọng. Ở rất xa, cả hai hàm và độ dốc của chúng đều tiến về không, và ta chỉ dùng có thế. Chương 3 biến điều này thành một quy tắc.
:::

::: hint exr:box-dot-of-a-crystal
Trong hình lập phương, ba hướng cộng lại, như trong hình vuông. Khối lượng nằm ở dưới gạch phân số. Với (d), hãy giải (a) để tìm cạnh $a$.
:::

::: answer exr:box-dot-of-a-crystal
*(a)* Trong hình lập phương, mỗi hạt có ít nhất $3h^2/(8ma^2)$, mỗi hướng một phần. Photon phải trả bậc của tinh thể lớn và cả hai căn phòng, hoặc nó trả lại tổng ấy.

*(b)* Dấu ngoặc bằng 9,91. Với 3 nm: $1{,}70 + 1{,}128 \times 9{,}91/9 = 2{,}94$ eV, 421 nm, tím. Với 4 nm: 2,40 eV, 517 nm, lục. Với 5 nm: 2,15 eV, 577 nm, vàng. Với 6 nm: 2,01 eV, 617 nm, đỏ cam. Tinh thể lớn hơn cho ánh sáng đỏ hơn, như với các thuốc nhuộm.

*(c)* Hạt nhẹ hơn, tức là electron. Nó chiếm $7{,}69/9{,}91$ của tổng, 78 %.

*(d)* 530 nm cần $a = 4{,}18$ nm. 520 và 540 nm cần 4,04 và 4,33 nm. Vậy cạnh phải đúng đến 0,15 nm. Số này nhỏ hơn kích thước của một nguyên tử. Tinh thể thật không có tường cứng, và hai hạt hút nhau. Vì vậy các số thật sẽ khác, nhưng đòi hỏi này vẫn còn.
:::
