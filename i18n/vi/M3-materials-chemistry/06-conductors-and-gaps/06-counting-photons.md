---
title: Đếm photon
source: content/M3-materials-chemistry/06-conductors-and-gaps/06-counting-photons.md
source_hash: 07d2112b
translator: agent:vi-2026-12
reviewed_by: ""
---
Chi tiết này có một công việc: biến electron thành photon và phí phạm thật ít. Vậy ta hãy đếm cả hai, và xem phần còn lại đi đâu.

## Một electron, nhiều nhất một photon {#sec:jnc-one-photon}

Dòng điện là một phép đếm. Một ampe là $6{,}24 \times 10^{18}$ electron trong mỗi giây. Mỗi electron vượt qua ranh giới chỉ rơi được một lần, và mỗi cú rơi cho một photon hoặc không cho gì. Vậy con số đầu tiên cần hỏi là: trong số các electron, bao nhiêu phần kết thúc thành một photon ở bên ngoài đèn. Nó có tên là *hiệu suất lượng tử ngoài*, và ta kí hiệu nó là $\eta$.

Con số thứ hai là tỉ lệ của *năng lượng*. Nguồn điện đưa cho mỗi electron $eU$. Photon mang đi $E_\mathrm{ph}$. Vậy

$$
\frac{\text{ánh sáng}}{\text{điện năng}} = \eta\,\frac{E_\mathrm{ph}}{eU} .
$$ {#eq:jnc-efficiency}

::: example ex:jnc-photons (Hai mươi miliampe)
*Một đèn xanh lam chạy với 20 mA ở 3,0 V. Photon của nó có 2,67 eV, và một nửa số electron cho một photon ra được bên ngoài. Có bao nhiêu ánh sáng, và bao nhiêu nhiệt?*

*Electron.* $0{,}020/(1{,}602 \times 10^{-19}) = 1{,}25 \times 10^{17}$ trong mỗi giây.

*Photon.* Một nửa số ấy, $6{,}2 \times 10^{16}$ trong mỗi giây.

*Ánh sáng.* Một nửa dòng điện nhân với 2,67 V: $0{,}5 \times 0{,}020 \times 2{,}67 = 0{,}0267$ W, tức là 27 mW.

*Điện năng.* $0{,}020 \times 3{,}0 = 0{,}060$ W, tức là 60 mW. Tỉ lệ là $26{,}7/60 = 0{,}45$.

*Nhìn lại.* Theo @eq:jnc-efficiency, $0{,}5 \times 2{,}67/3{,}0 = 0{,}445$. 33 mW còn lại là nhiệt. Thế không nhiều, nhưng nhiệt ấy sinh ra trong một hạt nhỏ hơn một milimét. Vì vậy đèn mạnh được đặt trên một miếng kim loại để dẫn nhiệt đi.
:::

::: figure fig:jnc-count {fig=m3-06-count-the-photons width=1}
Mười electron đi qua chiếc đèn ở @ex:jnc-photons. Năm electron cho một photon ra ngoài. Trong phần năng lượng mà nguồn điện đã trả, gần một nửa là ánh sáng.
:::

Tốt nhất thì được đến đâu? Năm 1994, chiếc đèn xanh lam sáng cho 2,7 photon trên 100 electron [@nobelphysics2014background]. Với một chiếc đèn 435 nm của năm 2024, một bài báo ghi 92 [@gorczyca2026]. Ở màu này chẳng còn mấy để giành thêm. Người ta đã chuyển sang làm việc với màu lục và màu đỏ, như @fig:jnc-green cho thấy.

## Ánh sáng không ra được {#sec:jnc-escape}

Trong một thời gian dài, mất mát nặng nhất lại là một mất mát kì lạ. Photon đã có đó, nhưng nó ở lại bên trong.

Khi ra khỏi tinh thể, tia sáng bị bẻ ra xa phương vuông góc với mặt. Nếu nó đến mặt tinh thể theo một góc quá nghiêng thì nó không ra được chút nào. Nó bị hắt trở lại như gặp một tấm gương. Chiết suất của gallium nitride là 2,4 đến 2,5, nên chỉ ánh sáng lệch khỏi phương vuông góc không quá khoảng 23 độ mới ra được [@gorczyca2026]. Mọi tia khác chạy quanh trong tinh thể cho đến khi bị một thứ gì đó nuốt mất (@fig:jnc-escape).

::: figure fig:jnc-escape {fig=m3-06-light-that-stays-inside width=1}
Các tia từ một điểm nằm dưới một mặt phẳng của gallium nitride, với chiết suất 2,4. Những tia trong hình nón hẹp thì ra ngoài. Các tia khác bị hắt trở lại.
:::

Phần ra được lớn bao nhiêu? Một hình nón có nửa góc ở đỉnh là $\theta$ chiếm $(1-\cos\theta)/2$ của mọi hướng. Với $\sin\theta = 1/2{,}4$, góc ấy là 24,6 độ, và tỉ lệ là 0,045. Qua một mặt phẳng, *cứ hai mươi hai photon thì một photon* ra được. Bạn có thể làm ra một tinh thể hoàn hảo mà đèn vẫn tối.

Cách giúp thì dễ kể. Thứ đầu tiên là cái vỏ nhựa trong. Chiết suất của nó khoảng 1,5, nằm giữa tinh thể và không khí. Hình nón trong tinh thể mở ra đến 39 độ, và tỉ lệ tăng lên 11 phần trăm. Hình tròn của vỏ làm nốt phần còn lại, vì các tia gặp mặt nhựa theo phương vuông góc và ra được. Vậy cái vỏ có một công việc, và công việc ấy không phải là màu. Ngoài ra, người ta làm cho các mặt nhám đi hoặc đặt một tấm gương ở dưới. Tia nào trượt lần đầu sẽ có một góc khác và một cơ hội khác.

## Vẫn thứ ấy, chạy ngược {#sec:jnc-backwards}

Hãy lấy chiếc đèn, bỏ nguồn điện đi và cho ánh sáng rọi vào. Một photon có năng lượng lớn hơn vùng cấm làm ra một electron và một lỗ trống. Nếu chuyện ấy xảy ra trong lớp nghèo hoặc ở gần nó thì cái bậc nắm lấy cả hai. Electron lăn xuống phía loại n, còn lỗ trống nổi lên về phía loại p. Hai thứ bị tách ra trước khi kịp gặp nhau. Nối một sợi dây ở bên ngoài, và có dòng điện chạy. Đó là một *pin mặt trời* (@fig:jnc-backwards).

::: figure fig:jnc-backwards {fig=m3-06-the-same-backwards width=1}
Một lớp tiếp giáp, hai công việc. Bên trái, nguồn điện đẩy các hạt tải điện lại với nhau, và ánh sáng đi ra. Bên phải, ánh sáng làm ra các hạt tải điện, cái bậc tách chúng ra, và chúng đẩy một dòng điện qua sợi dây.
:::

Hai công việc cần hai tinh thể khác nhau. Đèn cần một vùng cấm trực tiếp ứng đúng với màu mà bạn muốn. Pin mặt trời thì phải lấy được càng nhiều photon càng tốt, và màu không phải là mục đích. Vùng cấm nhỏ lấy được nhiều photon hơn, nhưng mỗi electron lại đem về ít điện áp hơn. Silicon với 1,12 eV lấy mọi ánh sáng nhìn thấy. Một photon xanh lam đem đến 2,65 eV, và ít nhất 1,53 eV trong đó thành nhiệt. Đó là một sự thoả hiệp tốt, và silicon thì dễ có. Bạn thấy đấy, vùng cấm không tốt cũng không xấu. Nó tốt *cho một công việc*.

::: check chk:jnc-counting
1. Một chiếc đèn cho 80 photon trên 100 electron, và nó chạy ở đúng điện áp mà $eU = E_\mathrm{ph}$. Bao nhiêu phần của năng lượng là ánh sáng?
2. Hai chiếc đèn, đỏ và xanh lam, có cùng dòng điện và cùng $\eta$. Chiếc nào cho nhiều photon hơn, và chiếc nào cho công suất ánh sáng lớn hơn?
3. Vì sao cái vỏ trong lại giúp ích, dù nó không làm ra ánh sáng?
4. Một pin mặt trời nằm trong bóng tối được nối với một viên pin theo chiều thuận. Bây giờ nó là cái gì?
:::
