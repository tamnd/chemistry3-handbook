---
title: Vì sao tinh thể hoàn hảo thua
source: content/M2-solid-state-chemistry/09-empty-places/03-why-the-perfect-crystal-loses.md
source_hash: fc310cd9
translator: agent:vi-2026-12
reviewed_by: ""
---

"Khuyết tật tốn năng lượng, và thiên nhiên tránh những gì tốn năng lượng." Câu này nghe có lí, và nó sẽ kết thúc cuộc cãi nhau ngay: tinh thể tốt nhất là tinh thể hoàn hảo, và chỉ làm ẩu mới đưa khuyết tật vào đó.

Nửa đầu thì đúng. Một mol cặp Schottky trong muối tốn 205 kJ (@sec:vac-schottky-pair). Ở 1000 K, nhiệt cho một ion vào khoảng $RT = \qty{8.3}{kJ/mol}$. Thế là ít hơn 25 lần. Vậy mà tinh thể hoàn hảo vẫn thua. Muốn thấy vì sao, bạn phải đếm.

## Đếm số cách {#sec:vac-ways}

Có đúng *một* cách để có một tinh thể hoàn hảo. Ion nào cũng ở nhà, và không còn gì để chọn. Bây giờ hãy để hai chỗ trống. Hai chỗ nào?

::: figure fig:vac-ways {fig=m2-09-ways-to-leave-two-out width=1}
Hai chỗ để trống. Số cách tăng nhanh theo cỡ của tinh thể.
:::

Với 4 chỗ có 6 cách, với 9 chỗ có 36 cách và với 16 chỗ có 120 cách (@fig:vac-ways). Một hạt muối có hơn $10^{17}$ chỗ cho sodium. Chỉ *một* nút khuyết thôi cũng có thể nằm trong đó theo hơn $10^{17}$ cách. Mỗi cách thêm vào đều được tính cho entropy, $S = k_\mathrm{B}\ln W$ (@eq:why-boltzmann).

Entropy đứng đối diện với enthalpy và được nhân với $T$, vì tinh thể tìm năng lượng Gibbs thấp nhất, $G = H - TS$. Vậy chúng ta phải so hai lượng. *Cái giá* là enthalpy của các cặp. *Phần lợi* là $T$ nhân với entropy đến từ việc chọn chỗ.

::: figure fig:vac-valley {fig=m2-09-cost-against-mixing width=1 interactive=cost-against-mixing}
Cái giá và phần lợi của các chỗ trống ở 1000 K. Bên trái: hai đường gần như che lấp nhau. Bên phải: hiệu của chúng trên một thang lớn hơn. Trong hình động, bạn tự tìm điểm thấp nhất, ở nhiệt độ bất kì.
:::

Trong @fig:vac-valley, hai đường chạy sát nhau, và mắt tưởng chúng là một. Hãy nhìn hiệu của chúng ở bên phải. Lúc đầu nó đi xuống. Tinh thể hoàn hảo, ở đầu bên trái, *không phải* là điểm thấp nhất. Từ đó, tinh thể được lợi khi làm ra khuyết tật, cho đến 4,6 phần triệu. Sau đó, mỗi khuyết tật thêm vào tốn nhiều hơn phần nó mang lại.

::: example ex:vac-minimum (Quá ít, đủ, quá nhiều)
*Lấy một mol muối ở 1000 K. Hãy so cái giá và phần lợi với ba tỉ lệ chỗ trống.*

Tỉ lệ $x$ nghĩa là $x$ mol cặp, nên cái giá là $x\,\Delta H_\mathrm{S}$. Phần lợi là $-2RT\left[x\ln x + (1-x)\ln(1-x)\right]$. Có số 2 vì cả chỗ của sodium lẫn chỗ của chloride đều cho ta chọn (phần suy ra dưới đây cho thấy điều đó).

| Tỉ lệ $x$ | Cái giá, J/mol | Phần lợi, J/mol | Cái giá trừ phần lợi |
| --- | ---: | ---: | ---: |
| $10^{-6}$ | 0,205 | 0,246 | −0,042 |
| $10^{-5}$ | 2,05 | 2,08 | −0,035 |
| $10^{-3}$ | 205 | 131 | +73 |

Một phần triệu thì tốt hơn không có, và vẫn còn lợi được thêm. Một phần một trăm nghìn cũng tốt hơn không có, nhưng nó đã ở quá điểm thấp nhất. Một phần nghìn thì là một vụ mua bán lỗ.
:::

Đây là những lượng tí hon. Với tất cả khuyết tật của một mol, tinh thể lợi chưa đến một phần mười jun. Lợi tí hon là đủ. Cân bằng chỉ hỏi điểm thấp nhất nằm ở đâu.

## Vì sao không bao giờ có thể là 0 {#sec:vac-never-zero}

Có lẽ cái giá 205 kJ chưa đủ cao chăng? Nếu một cặp đắt gấp mười lần thì tinh thể hoàn hảo có thắng không?

Không. Hãy lại gần đầu bên trái của đường cong hơn nữa. Trong @fig:vac-never-zero, từ hình này sang hình kia, tỉ lệ nhỏ đi một trăm lần. Cái giá vẫn là một đường thẳng. Nhưng bên cạnh nó, phần lợi cứ dốc thêm mãi.

::: figure fig:vac-never-zero {fig=m2-09-never-zero width=1}
Cái giá và phần lợi, nhìn mỗi lúc một gần tỉ lệ 0 hơn. Đơn vị của trục đứng là cái giá ở đầu bên phải của mỗi hình.
:::

Cặp nào thêm vào cũng tốn như nhau. Nhưng phần *lợi* nó mang lại thì tuỳ đã có sẵn bao nhiêu cặp. Với một tỉ lệ $x$ nhỏ, thêm một cặp nữa mang lại
$$ T\,\Delta S = -2RT\ln x $$ {#eq:vac-next-pair}
cho một mol cặp. Khi $x$ tiến về 0, $-\ln x$ tăng không giới hạn. Bạn đã gặp điều này rồi, ở đường cong năng lượng Gibbs dọc theo một phản ứng: hai đầu của nó dốc vô hạn (@sec:ext-steep-ends). Vậy dù một cặp tốn bao nhiêu, một tinh thể đủ lớn vẫn được lợi từ những cặp đầu tiên.

Đó là điều người thứ hai trong cuộc cãi nhau muốn nói. Trên 0 K, tinh thể hoàn hảo không phải là trạng thái cân bằng. Cho các ion đủ thời gian thì chúng tự làm ra khuyết tật.

## Sẽ có bao nhiêu {#sec:vac-how-many}

Điểm thấp nhất là nơi cặp tiếp theo tốn đúng bằng phần nó mang lại. Từ đó có con số.

::: derivation der:vac-share (Tỉ lệ chỗ trống) {lean="none: một phép đếm số cách với công thức Stirling, và một đạo hàm đặt bằng 0"}
*Ta cần:* phép đếm số cách (@eq:thr-ways), công thức Stirling (@law:thr-stirling), và năng lượng Gibbs là thứ thấp nhất khi cân bằng.

1. Một tinh thể có $N$ chỗ cho sodium và $N$ chỗ cho chloride. Mỗi loại có một tỉ lệ $x$ bị trống. Có thể chọn các chỗ trống của sodium theo $W = N!/\left[(Nx)!\,(N-Nx)!\right]$ cách.
2. Theo công thức Stirling, $\ln W = -N\left[x\ln x + (1-x)\ln(1-x)\right]$ (@eq:thr-shares).
3. Các chỗ của chloride lại cho đúng số cách như thế. Mỗi lựa chọn ở đây đi được với mỗi lựa chọn ở kia, nên các số được nhân với nhau và các logarit được cộng lại. Với một mol
$$ \Delta S_\mathrm{mix} = -2R\left[x\ln x + (1-x)\ln(1-x)\right] . $$
4. Một cặp còn có entropy $\Delta S$ của riêng nó, vì các ion cạnh một chỗ trống dao động theo kiểu khác. Với $x$ mol cặp, năng lượng Gibbs thay đổi một lượng
$$ \Delta G = x\,\Delta H_\mathrm{S} - x\,T\Delta S - T\Delta S_\mathrm{mix} . $$
5. Ở điểm thấp nhất, độ dốc bằng 0:
$$ \Delta H_\mathrm{S} - T\Delta S + 2RT\ln\frac{x}{1-x} = 0 . $$
6. Tỉ lệ này rất nhỏ, nên $1-x$ là 1. Giải ra $x$ và gọi nó là $x_\mathrm{v}$:
$$ x_\mathrm{v} = \mathrm{e}^{\Delta S/2R}\;\mathrm{e}^{-\Delta H_\mathrm{S}/2RT} . $$ {#eq:vac-share}
*Nhìn lại.* Hàm mũ có dạng của một thừa số Boltzmann, nhưng với *một nửa* cái giá của một cặp. Một nửa ấy đến từ số 2 ở bước 3: một cặp trả giá một lần mà mang lại hai lần chọn.
:::

Nếu quên số 2, ở 1000 K bạn sai 220 000 lần. Đó là lỗi hay gặp nhất với công thức này.

Có cách thứ hai để đọc nó, và cách ấy có ích hơn. Định luật này nói về *tích* của hai tỉ lệ. Ta viết một kí hiệu trong ngoặc vuông để chỉ tỉ lệ của khuyết tật ấy trong số các chỗ cùng loại. Khi đó
$$ [\mathrm{V_{Na}^{\prime}}]\,[\mathrm{V_{Cl}^{\bullet}}] = K_\mathrm{S}(T) = \mathrm{e}^{\Delta S/R}\;\mathrm{e}^{-\Delta H_\mathrm{S}/RT} . $$ {#eq:vac-product}

Đây là hằng số cân bằng của @eq:vac-schottky. Nó trông như một tích số tan, và nó hoạt động như một tích số tan. Trong một tinh thể tinh khiết, hai tỉ lệ bằng nhau, và mỗi tỉ lệ là $\sqrt{K_\mathrm{S}}$. Nhưng nếu có thứ khác làm chỗ của sodium trống đi, thì các chỗ của chloride phải theo đó mà lấp lại. Mục 9.4 sống nhờ điều này.

## Các con số cho muối {#sec:vac-numbers}

Với cặp trong muối, enthalpy là 2,12 eV và entropy là $6{,}2\,k_\mathrm{B}$ [@dreyfus1962]. Độ không đảm bảo của entropy thì lớn, 1,8 $k_\mathrm{B}$.

::: example ex:vac-table (Từ 1000 K đến một căn phòng ấm)
*Trong muối tinh khiết, bao nhiêu chỗ của sodium bị trống ở 1000 K và ở 298 K?*

*1000 K.* Với một cặp, $k_\mathrm{B}T = 8{,}617 \times 10^{-5} \times 1000 = \qty{0.08617}{eV}$. Số mũ là $-2{,}12/(2 \times 0{,}08617) = -12{,}30$, và $\mathrm{e}^{-12{,}30} = 4{,}6 \times 10^{-6}$. Các hàng xóm cho thừa số $\mathrm{e}^{6{,}2/2} = \mathrm{e}^{3{,}1} = 22$. Gộp lại
$$ x_\mathrm{v} = 22 \times \qty{4.6e-6}{} = \qty{1.0e-4}{} . $$

*298 K.* Bây giờ số mũ là $-2{,}12/(2 \times 0{,}02568) = -41{,}3$. Tỉ lệ là $1{,}2 \times 10^{-18}$ nếu chỉ tính cái giá, và $2{,}6 \times 10^{-17}$ với thừa số 22.

| Nhiệt độ | Chỉ tính cái giá | Có entropy của các hàng xóm |
| --- | ---: | ---: |
| 298 K | $1{,}2 \times 10^{-18}$ | $2{,}6 \times 10^{-17}$ |
| 500 K | $2{,}1 \times 10^{-11}$ | $4{,}6 \times 10^{-10}$ |
| 800 K | $2{,}1 \times 10^{-7}$ | $4{,}7 \times 10^{-6}$ |
| 1000 K | $4{,}6 \times 10^{-6}$ | $1{,}0 \times 10^{-4}$ |
| 1074 K, muối nóng chảy | $1{,}1 \times 10^{-5}$ | $2{,}4 \times 10^{-4}$ |

*Nhìn lại.* Có thể tin bảng này về các luỹ thừa của mười, chứ không tin được chữ số thứ hai. Riêng độ không đảm bảo của entropy đã là 2,5 lần, lên hay xuống.
:::

::: figure fig:vac-table {fig=m2-09-share-against-temperature width=1}
Cũng những con số ấy trên giấy logarit. Trục nhiệt độ được chia theo $1/T$, và nhờ vậy các đường thành thẳng.
:::

Từ một căn phòng ấm đến điểm nóng chảy, tỉ lệ tăng lên 13 luỹ thừa của mười. Vậy mà ngay sát dưới điểm nóng chảy, 9998 trong 10 000 chỗ vẫn có ion. Tinh thể không nóng chảy vì đầy nút khuyết.

Còn lại hai câu hỏi. Câu thứ nhất: ở 298 K, tinh thể *đáng lẽ* có 3 chỗ trống trong $10^{17}$ chỗ. Một tinh thể muối thật có ít đến thế không? Không, còn xa mới ít như vậy, và mục sau nói vì sao.

Câu thứ hai là một câu đố. Muốn lấy một ion ra khỏi lòng muối, bạn phải kéo nó rời khỏi mọi hàng xóm. Nếu các hàng xóm ngồi yên thì một cặp sẽ tốn bằng năng lượng mạng lưới (@def:cyc-lattice-enthalpy), 787 kJ/mol. Cái giá đo được là 205. Vì sao chỉ một phần tư? Vì các hàng xóm *không* ngồi yên. Quanh một chỗ trống của sodium, các ion chloride mất người bạn đã giữ chúng, và chúng dịch ra ngoài. Các ion sodium ở phía sau dịch vào một chút. Các electron của mọi ion cũng xê dịch. Tất cả những thứ đó trả lại ba phần tư cái giá. Nút khuyết không chỉ là một dòng bỏ trống trong danh sách. Nó là một nơi mà cả xóm đã đổi khác.

::: figure fig:vac-check-lines {fig=m2-09-check-hotter-or-colder width=0.75}
Hai loại muối bịa ra, có các cặp Schottky.
:::

::: check chk:vac-hotter-or-colder
1. Trong hai loại muối ở @fig:vac-check-lines, loại nào có cặp đắt hơn?
2. Loại nào có nhiều chỗ trống hơn ở 900 K, và loại nào ở 600 K?
3. Đọc tỉ lệ của A ở 1000 K và ở 500 K, rồi tính enthalpy của một cặp trong A, theo eV.
4. Muối được làm nguội từ 1000 K xuống 298 K trong vòng một giây. Bạn nghĩ sau đó tỉ lệ chỗ trống trong nó sẽ là bao nhiêu: tỉ lệ của 1000 K, tỉ lệ của 298 K, hay một số khác?
:::
