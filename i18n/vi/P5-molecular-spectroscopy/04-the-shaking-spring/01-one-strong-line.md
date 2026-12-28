---
title: Một vạch mạnh
source: content/P5-molecular-spectroscopy/04-the-shaking-spring/01-one-strong-line.md
source_hash: 67b624b7
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy lấy một phân tử hydrogen chloride, $\ce{HCl}$. Chúng ta dùng nó suốt cả chương, vì nguyên tử hydrogen nhẹ của nó dao động rộng và nhanh. Ở đây nó là một con số và một hình vẽ. (Chất khí này làm bỏng da, mắt và phổi, và hít vào là bị ngộ độc [@pubchemhydrogenchloride2026].) Phân tử này làm gì khi chưa có ánh sáng nào đến?

## Không bao giờ nghỉ {#sec:shk-never-at-rest}

Nó dao động. Nhiều người hình dung liên kết như một lò xo treo im cho đến khi có người chạm vào. Một lò xo thật treo trên móc thì đúng thế. Một liên kết thì không thể. Q1 đã nêu lí do: không thể có cùng lúc một vị trí sắc nét và một động lượng sắc nét, và vì vậy trạng thái thấp nhất có nửa bậc năng lượng (@def:vib-zero-point-energy).

Ở trạng thái thấp nhất này, phân tử không có một độ dài duy nhất. Nó có một *đám mây độ dài*, với một điểm giữa và một bề rộng (@fig:shk-never).

::: figure fig:shk-never {fig=p5-04-never-at-rest width=1}
Trạng thái thấp nhất của hydrogen chloride, nhìn theo ba cách. Bên trái là phân tử. Ở giữa là xác suất của mỗi độ dài, cho một lò xo hoàn hảo. Bên phải là mức thấp nhất trong thung lũng của nó.
:::

::: example ex:shk-swing-in-picometres (Liên kết đung đưa rộng bao nhiêu?)
Độ trải của các độ dài ở trạng thái thấp nhất là $\Delta R = \sqrt{\hbar/2m_\mathrm r\omega}$ (@eq:vib-spread). Với $\ce{HCl}$, khối lượng rút gọn là 0,9796 u, tức $\qty{1.6267e-27}{kg}$. Vạch ở 2885,98 cm⁻¹ cho $\omega = 2\pi c\tilde\nu = \qty{5.436e14}{1/s}$. Vậy
$$ \Delta R = \sqrt{\frac{\qty{1.05457e-34}{J.s}}{2 \cdot \qty{1.6267e-27}{kg} \cdot \qty{5.436e14}{1/s}}} = \qty{7.7}{pm}. $$
Điểm thấp nhất của thung lũng ở 127,5 pm [@huberherzberg2026]. Độ trải bằng 6 phần trăm của số này.

*Nhìn lại.* Trong carbon monoxide, các nguyên tử nặng hơn và lò xo cứng hơn. Ở đó độ trải là 3,4 pm, trên một liên kết 112,8 pm. (Carbon monoxide là chất độc không ai nhìn thấy hay ngửi thấy, và nó giết người. Nhà nào có đốt thứ gì để sưởi hay để nấu ăn thì cần có máy báo khí này [@epaco2026].)
:::

Vậy ánh sáng không đánh thức một liên kết đang ngủ. Liên kết lúc nào cũng chuyển động, và ánh sáng nâng nó từ chuyển động nhỏ nhất lên chuyển động lớn hơn kế đó.

## Một vạch chứ không phải một chiếc lược {#sec:shk-one-line}

Một cái thang có nhiều thanh ngang. Người ta có thể nghĩ sẽ có nhiều vạch: từ thanh 0 lên 1, từ 1 lên 2, từ 0 lên 2, và cứ thế. Vậy mà một chất khí loãng có phân tử nhỏ, ở nhiệt độ phòng, chỉ cho thấy *một* dải mạnh với mỗi liên kết. Có ba lí do, và hai lí do đầu chỉ đúng hoàn toàn với một lò xo hoàn hảo (@fig:shk-one-line).

::: figure fig:shk-one-line {fig=p5-04-one-line-from-a-ladder width=1}
Cái thang của một lò xo hoàn hảo. Các thanh ngang cách đều nhau, nên mũi tên nào đi một bậc cũng dài như nhau, và tất cả làm thành một vạch. Mũi tên đi hai bậc thì bị đóng.
:::

- *Mọi bậc bằng nhau.* Bậc từ 0 lên 1 và bậc từ 5 lên 6 lấy cùng một ánh sáng.
- *Chỉ một bậc được phép.* Tích phân của các hình dạng nói thế (@prop:jmp-spring).
- *Gần như mọi phân tử ở thanh thấp nhất.* Ở 298 K, trong một triệu phân tử $\ce{HCl}$ có một phân tử đứng trên thanh kế tiếp (@ex:vib-who-shakes).

::: law law:shk-fundamental (Vạch mạnh của một liên kết) {evidence=lab:shk-four-lines-one-valley lean="none: suy ra từ cái thang của lò xo và quy tắc một bậc"}
Liên kết của hai nguyên tử có một dải dao động mạnh. Dải ấy ứng với bậc từ $v = 0$ lên $v = 1$. Với một lò xo hoàn hảo có độ cứng $k_\mathrm f$ và khối lượng rút gọn $m_\mathrm r$, nó đứng ở
$$ \tilde\nu = \frac1{2\pi c}\sqrt{\frac{k_\mathrm f}{m_\mathrm r}} = \qty{130.28}{}\;\mathrm{cm^{-1}} \times \sqrt{\frac{k_\mathrm f/(\mathrm{N/m})}{m_\mathrm r/\mathrm u}}. $$ {#eq:shk-fundamental}
:::

Bậc từ 0 lên 1 này gọi là *dao động cơ bản*. (Nhìn thật gần, dải là một đám đông các vạch mảnh, vì phân tử còn quay. Chương 5 sẽ gỡ đám đông ấy ra. Ở đây chúng ta dùng điểm giữa của dải.)

## Từ một vạch đến một độ cứng {#sec:shk-stiffness}

Hãy đảo công thức lại, và một vạch trở thành một lò xo:
$$ k_\mathrm f = m_\mathrm r\,(2\pi c\tilde\nu)^2. $$ {#eq:shk-stiffness}

::: example ex:shk-stiffness-of-hcl (Lò xo trong $\ce{HCl}$)
Với vạch ở 2885,98 cm⁻¹ và $m_\mathrm r$ = 0,9796 u,
$$ k_\mathrm f = \qty{0.9796}{} \cdot \left(\frac{\qty{2885.98}{}}{\qty{130.28}{}}\right)^2 = \qty{481}{N/m}. $$
*Nhìn lại.* Treo một cái túi 5 kg vào một lò xo như thế, và nó dài thêm 10 cm. Liên kết là một lò xo giống loại bạn mua được ở cửa hàng. Nó nhanh là nhờ khối lượng nhỏ.
:::

Trong @fig:shk-stiffness-and-mass, bạn cầm cả hai tay gạt. Lò xo cứng hơn thì đẩy vạch lên cao. Một cặp nguyên tử nặng hơn thì kéo vạch xuống. Cả hai đi theo căn bậc hai: muốn số sóng gấp đôi, bạn cần độ cứng gấp bốn.

::: figure fig:shk-stiffness-and-mass {fig=p5-04-stiffness-and-mass width=1 interactive=stiffness-and-mass}
Chỗ của vạch mạnh theo độ cứng, cho ba cặp khối lượng. Các điểm được tính từ vạch của ba phân tử. Trên trang web, bạn đổi độ cứng và chọn cặp.
:::

Bảng dưới có bốn phân tử từ các chương trước. Các số ở cột cuối đến từ @eq:shk-stiffness.

| Phân tử | Bậc đầu tiên, cm⁻¹ | Khối lượng rút gọn, u | Độ cứng, N/m |
| ------------ | ------------ | ------------ | ------------ |
| $\ce{HCl}$ | 2886 | 0,980 | 481 |
| $\ce{CO}$ | 2143 | 6,856 | 1856 |
| $\ce{N2}$ | 2330 | 7,002 | 2239 |
| $\ce{I2}$ | 213 | 63,45 | 170 |

$\ce{HCl}$ có số sóng lớn nhất trong bốn phân tử và một lò xo yếu. Riêng việc vạch nằm cao không có nghĩa là liên kết bền. Nó cũng có thể có nghĩa là một nguyên tử nhẹ.

(Các bậc của nitơ và iodine lấy từ các bảng [@huberherzberg2026]. Nitơ không có vạch hồng ngoại nào của riêng nó. Người ta biết bậc của nó nhờ một loại ánh sáng khác. Hơi iodine hít vào thì có hại [@pubchemiodine2026].)

## Một vạch không nói gì {#sec:shk-one-line-is-silent}

Một con số đi vào, một con số đi ra. Từ một vạch, bạn được một độ cứng, *nếu* liên kết là một lò xo hoàn hảo. Bản thân vạch không cho biết có đúng thế không. Nó không nói các nguyên tử có thể rời nhau bao xa. Nó không nói phải trả bao nhiêu để cắt đứt liên kết.

Có một dấu hiệu đầu tiên cho thấy còn thiếu gì đó. $\ce{HCl}$ và $\ce{DCl}$ có các electron như nhau và các điện tích như nhau, nên chúng phải có cùng một lò xo. Vạch của $\ce{HCl}$ cho 481 N/m. Vạch của $\ce{DCl}$, ở 2091 cm⁻¹, cho 491 N/m. Hai câu trả lời cho một lò xo là thừa một câu. @sec:shk-shorter-steps giải quyết chuyện này.

::: check chk:shk-three-bonds
@fig:shk-check-bonds cho thấy ba liên kết giữa hai nguyên tử carbon, với ba độ cứng do chúng tôi tự nghĩ ra, và ba vạch.

1. Vạch nào là của liên kết nào?
2. Liên kết ba cứng gấp ba lần liên kết đơn. Vì sao vạch của nó không cao gấp ba?
3. Một liên kết của carbon và hydrogen có độ cứng của liên kết *đơn* thì có vạch gần 3000 cm⁻¹. Vì sao vạch ấy đứng cao hơn vạch của liên kết ba?
:::

::: figure fig:shk-check-bonds {fig=p5-04-check-single-double-triple width=1}
Cho câu hỏi trên. Các độ cứng là tự nghĩ ra, và có độ lớn thường gặp ở những liên kết như thế.
:::
