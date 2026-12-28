---
title: Các bảng
source: content/Q1-quantum-chemistry/99-back/02-q1-tables.md
source_hash: ee785324
translator: agent:vi-2026-12
reviewed_by: ""
---

Đây là những công thức và con số trở lại trong hơn một chương. Công thức nào cũng có kèm điều kiện để nó đúng. Năng lượng nào của phân tử cũng nói rõ những hàm nào đã làm ra nó. Nếu một cuốn sách khác cho bạn con số khác, trước hết hãy nhìn đơn vị của con số ấy, rồi nhìn xem số không nằm ở đâu.

## Các đơn vị {#sec:q1-table-units}

Các đơn vị nguyên tử đo một nguyên tử bằng một nguyên tử. Trong các đơn vị này, nguyên tử hydrogen có kích thước 1 và năng lượng −½ (@sec:hat-units).

| Một | là |
| ------------------------------------ | ------------------------------------------------------------ |
| hartree, $E_\mathrm{h}$ | 27,2114 eV, hay 2625,50 kJ/mol, hay 219 474,6 cm⁻¹ |
| bohr, $a_0$ | 52,918 pm |
| electronvolt | 96,485 kJ/mol, hay 8065,54 cm⁻¹; một photon 1 eV có 1239,84 nm |
| đơn vị thời gian, $\hbar/E_\mathrm{h}$ | 24,19 as |
| đơn vị điện trường | $\qty{5.142e11}{V/m}$ |
| khối lượng của proton | 1836,15 lần khối lượng của electron |

Tất cả lấy từ các hằng số năm 2022 [@codata2022]. Năng lượng tính bằng kilôjun trên mol là năng lượng của cả một mol, còn năng lượng tính bằng electronvolt thuộc về một nguyên tử hoặc một phân tử.

## Năm bài toán có nghiệm chính xác {#sec:q1-table-exact}

Trong tập này, chỉ có vài bài toán có câu trả lời là một công thức ngắn. Mọi thứ khác là một phỏng đoán ngày càng tốt hơn.

| Bài toán | Các mức | Hàm thấp nhất | Số trạng thái cùng một năng lượng | Ở đâu |
| ------------------ | ------------------------------ | -------------------- | ---------------- | ------------------ |
| hộp có tường cứng, độ dài $L$ | $j^2h^2/(8m_\mathrm{e}L^2)$, với $j = 1, 2, 3, \ldots$ | $\sqrt{2/L}\,\sin(\pi x/L)$ | 1 | @sec:the-flat-box |
| vòng, cả vòng dài $L$ | $j^2h^2/(2m_\mathrm{e}L^2)$, với $j = 0, \pm1, \pm2, \ldots$ | cao như nhau ở mọi chỗ | 1, sau đó mỗi mức 2 | @sec:box-ring |
| hai khối lượng gắn vào một lò xo | $\hbar\omega(v + \tfrac12)$, với $v = 0, 1, 2, \ldots$ | một đường hình chuông | 1 | @sec:vib-climb |
| phân tử quay, độ dài cố định | $\hbar^2J(J + 1)/(2I)$, với $J = 0, 1, 2, \ldots$ | như nhau theo mọi hướng | $2J + 1$ | @sec:vib-sphere |
| một electron ở một hạt nhân | $-Z^2E_\mathrm{h}/(2n^2)$, với $n = 1, 2, 3, \ldots$ | $\sqrt{Z^3/(\pi a_0^3)}\,\mathrm{e}^{-Zr/a_0}$ | $n^2$, hoặc $2n^2$ khi tính cả spin | @sec:hat-all-levels |

Với một electron trong hộp có một cách tính ngắn: 0,37603 eV nhân với $j^2$, rồi chia cho bình phương của độ dài tính bằng nanômét. Với cái vòng thì gấp bốn lần thế.

## Sáu quy tắc {#sec:q1-table-rules}

Trang sách ở @sec:ope-page đã để trống dòng cuối cùng. Giờ bạn điền được dòng ấy.

| Quy tắc | Nó nói gì | Ở đâu |
| ------------ | ------------------------------------------------------------ | ------------------ |
| Trạng thái | một hàm nói hết những gì lí thuyết biết; bình phương độ dài của hàm là xác suất cho từng vị trí | @sec:ope-one-dot |
| Toán tử | mỗi thứ đo được có một toán tử | @sec:ope-machine |
| Kết quả | một lần đo cho một trong các giá trị riêng, và không có gì ở giữa chúng | @sec:ope-one-energy |
| Phần góp | xác suất của một kết quả là bình phương phần góp của hàm ứng với kết quả ấy | @sec:ope-share-area |
| Thời gian | giữa hai phép đo, trạng thái thay đổi theo $\mathrm{i}\hbar\,\partial\Psi/\partial t = \hat H\Psi$ | @sec:ope-time |
| Trao đổi | hàm của các electron đổi dấu khi hai electron đổi chỗ cho nhau | @sec:spi-exchange |

## Các công thức, và khi nào chúng đúng {#sec:q1-table-formulas}

Hãy đọc cột cuối trước. Phần tóm tắt của các chương có nhiều công thức hơn bảng này.

| Công thức | Số | Khi nào thì đúng |
| ------------------------------ | -------------- | ------------------------------ |
| $E_\mathrm{k} \approx \hbar^2/(2m_\mathrm{e}r^2)$ | @eq:col-room-price | electron chậm; hệ số đứng trước là một sự lựa chọn |
| $-\frac{\hbar^2}{2m_\mathrm{e}}\frac{\mathrm{d}^2\psi}{\mathrm{d}x^2} + V\psi = E\psi$ | @eq:box-wave-equation | một electron, một hướng, một năng lượng xác định |
| $\kappa = \sqrt{2m_\mathrm{e}(V - E)}/\hbar$ | @eq:box-decay | một bức tường phẳng có $V$ cao hơn $E$ |
| $\langle A\rangle = \int\psi^*\hat A\psi\,\mathrm{d}x$ | @eq:ope-average | $\psi$ đã chuẩn hoá |
| $\hat A\psi = a\psi$ | @eq:ope-eigen | chỉ với các hàm riêng của $\hat A$ |
| $\Delta x\,\Delta p \ge \hbar/2$ | @eq:ope-uncertainty | mọi trạng thái, cả hai theo cùng một hướng |
| $1/m_\mathrm{r} = 1/m_1 + 1/m_2$ | @eq:vib-reduced-mass | hai vật, và chỉ có lực giữa chúng |
| $P(r) = r^2R(r)^2$ | @eq:hat-radial-distribution | một trạng thái bằng phần khoảng cách nhân với phần góc |
| $\Psi(\ldots2\ldots1\ldots) = -\Psi(\ldots1\ldots2\ldots)$ | @eq:spi-antisymmetry | luôn luôn, với electron |
| $E_\pm = E_0 + J_{ab} \pm K_{ab}$ | @eq:spi-j-and-k | bậc nhất, và các orbital giữ nguyên như cũ |
| $E[\phi] \ge E_1$ | @eq:gue-variational | mọi phỏng đoán theo đúng các quy tắc, với toán tử đúng |
| $(H_{11} - E)(H_{22} - E) = (H_{12} - ES_{12})^2$ | @eq:gue-determinant | hai hàm đã chuẩn hoá |
| $\mathsf{HC} = \mathsf{SCE}$ | @eq:gue-secular | bao nhiêu hàm cho trước cũng được |
| $J = \tfrac58\zeta$, tính bằng hartree | @eq:hli-five-eighths | hai đám mây $\mathrm{e}^{-2\zeta r}$ như nhau ở một hạt nhân |
| $E = -(Z - \tfrac5{16})^2$, tính bằng hartree | @eq:hli-best | hai electron trong một tích có kích thước tốt nhất |
| $E^{(1)} = \int\psi_0\hat H'\psi_0\,\mathrm{d}\tau$ | @eq:nud-first-order | nhiễu loạn nhỏ, và mức ấy chỉ có một trạng thái |
| $E^{(2)} = -\sum_j\frac{\lvert H'_{j0}\rvert^2}{E_j - E_0}$ | @eq:nud-second-order | phần góp nào cũng nhỏ; tổng có cả các trạng thái tự do |
| $E_\pm = \frac{\alpha \pm \beta}{1 \pm S}$ | @law:ion-lcao | hai hàm như nhau ở hai hạt nhân như nhau |
| $E_\mathrm{k} = -E$, $E_\mathrm{p} = 2E$ | @law:ion-virial | chỗ thấp nhất của một đường cong, hoặc các phần ở xa nhau |
| $E_\pm = \frac{Q \pm X}{1 \pm S^2}$ | @eq:pic-heitler-london | mỗi electron ở một trong hai nguyên tử như nhau |
| $x_j = 2\cos\frac{j\pi}{N + 1}$ | @eq:huc-chain | Hückel, một chuỗi hở có các độ ghép bằng nhau |
| $x_j = 2\cos\frac{2\pi j}{N}$ | @eq:huc-ring | Hückel, một vòng có các độ ghép bằng nhau |
| $E = 2\sum_ah_a + \sum_{ab}(2J_{ab} - K_{ab})$ | @eq:scf-energy | một định thức, mọi electron nằm trong các cặp đầy |
| $E = \sum_a(\varepsilon_a + h_a)$ | @eq:scf-half-sum | như trên, và vòng tròn đã dừng lại |
| $E_\mathrm{corr} = E_\mathrm{exact} - E_\mathrm{HF}$ | @eq:mis-correlation-energy | cả hai không có thuyết tương đối, và bộ hàm đủ lớn |
| $E = \frac{E_1 + E_2}{2} - \sqrt{\bigl(\frac{E_2 - E_1}{2}\bigr)^2 + K_{12}^2}$ | @eq:mis-two-by-two | một cặp, và hai orbital mà tính đối xứng tách riêng ra |

## Những diện tích hay trở lại {#sec:q1-table-areas}

Tích phân là một diện tích, và vài diện tích dưới đây làm phần lớn công việc. Ở ba dòng cuối, diện tích là một tổng trên toàn không gian, nên mỗi lớp vỏ mang theo $4\pi r^2$ của mình.

| Diện tích | Giá trị | Bạn gặp nó ở đâu |
| ------------------------------ | -------------------- | ------------------------------ |
| $\int_0^L\sin^2\frac{j\pi x}{L}\,\mathrm{d}x$ | $L/2$ | độ cao của sóng, @sec:box-normalize |
| $\int_0^L\sin\frac{j\pi x}{L}\sin\frac{k\pi x}{L}\,\mathrm{d}x$, với $j \ne k$ | 0 | vuông góc với nhau, @sec:ope-right-angles |
| $\int_{-\infty}^{\infty}\mathrm{e}^{-ax^2}\,\mathrm{d}x$ | $\sqrt{\pi/a}$ | đường hình chuông, @sec:vib-bell |
| $\int_{-\infty}^{\infty}x^2\mathrm{e}^{-ax^2}\,\mathrm{d}x$ | $\frac{1}{2a}\sqrt{\pi/a}$ | độ trải của một liên kết, @sec:vib-never-sharp |
| $\int_0^\infty x^k\mathrm{e}^{-cx}\,\mathrm{d}x$ | $k!/c^{k+1}$ | hydrogen, @eq:hat-areas |
| $\int\mathrm{e}^{-2\zeta r}\,\mathrm{d}\tau$ | $\pi/\zeta^3$ | đám mây 1s, @sec:hli-cloud |
| $\int\mathrm{e}^{-2gr^2}\,\mathrm{d}\tau$ | $\left(\frac{\pi}{2g}\right)^{3/2}$ | một hình chuông ở một proton, @sec:gue-bell |
| $\int\phi_\mathrm{A}\phi_\mathrm{B}\,\mathrm{d}\tau$, hai hàm 1s có $\zeta = 1$ | $\mathrm{e}^{-R}(1 + R + R^2/3)$ | sự xen phủ, @sec:ion-three-areas |

Dòng đầu tiên thì bạn kiểm tra được mà không cần quy tắc nào. Bình phương của sin nằm trên một nửa cũng nhiều như nằm dưới một nửa, nên diện tích bằng nửa cái hộp.

## Một electron và hai proton {#sec:q1-table-h2plus}

Các năng lượng tính bằng hartree, có cả lực đẩy của hai proton. Một nguyên tử và một proton ở xa nhau có −0,5. Khoảng cách $R$ tính bằng bohr.

| $R$ | 1,0 | 1,5 | 2,0 | 2,5 | 3,0 | 4,0 | 6,0 |
| ---------------- | ------: | ------: | ------: | ------: | ------: | ------: | ------: |
| trạng thái thấp nhất, chính xác | −0,4518 | −0,5823 | −0,6026 | −0,5938 | −0,5776 | −0,5461 | −0,5120 |
| trạng thái thứ hai, chính xác | +0,4352 | +0,0435 | −0,1675 | −0,2921 | −0,3681 | −0,4456 | −0,4906 |
| tổng của hai hàm 1s giữ nguyên | −0,2884 | −0,4950 | −0,5538 | −0,5648 | −0,5591 | −0,5369 | −0,5091 |

| Chỗ thấp nhất | Độ dài, pm | Độ sâu, eV |
| ---------------------------------------- | ------------: | ------------: |
| hai hàm giữ nguyên | 131,9 | 1,76 |
| hai hàm có kích thước tốt nhất, $\zeta = 1{,}238$ | 106,0 | 2,35 |
| chính xác | 105,7 | 2,79 |

Đừng so con số cuối với một bảng năng lượng liên kết khi chưa đọc @sec:ion-fast-and-slow. Ion thật vẫn rung ở mức thấp nhất, và việc ấy tốn 0,14 eV.

## Hai electron và hai proton {#sec:q1-table-h2}

Các năng lượng tính bằng hartree, có cả lực đẩy của các proton, trong bộ hàm aug-cc-pVTZ. Hai nguyên tử ở xa nhau có −1.

| $R$, bohr | 1,0 | 1,4 | 2,0 | 3,0 | 4,0 | 6,0 | 10,0 |
| ---------------- | ------: | ------: | ------: | ------: | ------: | ------: | ------: |
| một định thức | −1,0839 | −1,1330 | −1,0912 | −0,9890 | −0,9114 | −0,8245 | −0,7676 |
| tất cả các cấu hình | −1,1217 | −1,1726 | −1,1367 | −1,0564 | −1,0158 | −1,0004 | −0,9997 |
| hiệu, eV | 1,03 | 1,08 | 1,24 | 1,83 | 2,84 | 4,79 | 6,31 |

Năng lượng chính xác ở 1,4 bohr là −1,1745 [@pachucki2010]. Dòng thứ nhất không đi đến −1, và @sec:pic-far-away nói vì sao.

## Hai tấm thẻ {#sec:q1-table-cards}

Đây là các con số của @sec:scf-the-card, cho phép tính bằng bút chì. Mỗi hàm gồm ba hình chuông. Trong HeH⁺, hàm 1 nằm ở helium và hàm 2 nằm ở hydrogen. Mọi con số tính bằng hartree, riêng độ xen phủ không có đơn vị.

| Tích phân | HeH⁺, ở 1,4632 bohr | H₂, ở 1,4 bohr |
| ------------------------------------ | --------------------: | --------------------: |
| $S_{12}$ | 0,4508 | 0,6593 |
| $H_{11}$ | −2,6527 | −1,1204 |
| $H_{12}$ | −1,3472 | −0,9584 |
| $H_{22}$ | −1,7318 | −1,1204 |
| $(11\vert11)$ | 1,3072 | 0,7746 |
| $(22\vert22)$ | 0,7746 | 0,7746 |
| $(11\vert22)$ | 0,6057 | 0,5697 |
| $(12\vert12)$ | 0,1773 | 0,2970 |
| $(11\vert12)$ | 0,4373 | 0,4441 |
| $(22\vert12)$ | 0,3118 | 0,4441 |
| lực đẩy của hai hạt nhân | 1,3669 | 0,7143 |
| kết quả cuối, có cả hai hạt nhân | −2,8607 | −1,1167 |

Và đây là năm vòng cho HeH⁺, với bốn chữ số của tấm thẻ, như trong @sec:scf-five-rounds. Phép tính bắt đầu mà chưa có lực đẩy nào.

| Vòng | Số electron ở He, lúc đầu | Năng lượng của các electron | Có cả hai hạt nhân | Mức mới | $c_1/c_2$ |
| -------- | ----------------: | ----------------: | ------------: | ------------: | ------------: |
| 1 | chưa có lực đẩy | | | −2,6740 | 6,65 |
| 2 | 1,844 | −4,1417 | −2,7748 | −1,5045 | 2,583 |
| 3 | 1,567 | −4,2263 | −2,8595 | −1,5880 | 2,396 |
| 4 | 1,533 | −4,2274 | −2,8605 | −1,5966 | 2,382 |
| 5 | 1,530 | −4,2274 | −2,8605 | −1,5973 | 2,381 |

Ở đây kết quả cuối là −2,8605, còn trong bảng các tích phân là −2,8607. Con số thứ hai do một chương trình tính, và chương trình ấy giữ mọi chữ số của các tích phân.

## Các con số Hückel {#sec:q1-table-huckel}

Các tổng tính theo đơn vị $\beta$ cho mọi electron của đám mây, và $\alpha$ được bỏ ra ngoài. Phần lợi tính so với các liên kết đôi của một hình vẽ bằng gạch nối, coi như không liên kết đôi nào có láng giềng. Một cặp riêng hay một chỗ trống trong hình vẽ ấy tính là không.

| Phân tử | Electron | Tổng | Phần lợi |
| ------------------------------ | ------------: | ------------: | ------------: |
| ethene | 2 | 2 | 0 |
| cation allyl | 2 | 2,828 | 0,828 |
| butadiene | 4 | 4,472 | 0,472 |
| cyclobutadiene, hình vuông | 4 | 4 | 0 |
| trimethylenemethane, so với hai liên kết đôi mà không hình vẽ nào cho nó được | 4 | 3,464 | −0,536 |
| anion cyclopentadienyl | 6 | 6,472 | 2,472 |
| benzene | 6 | 8 | 2 |
| cation tropylium | 6 | 8,988 | 2,988 |
| azulene | 10 | 13,364 | 3,364 |
| naphthalene | 10 | 13,683 | 3,683 |

Phần lợi trong bảng này đi ra từ một mô hình. Nó nói gì về một vòng có thật thì xem @sec:huc-count-the-gain, và nó không nói gì thì xem @sec:huc-what-this-number-does-not-say.
