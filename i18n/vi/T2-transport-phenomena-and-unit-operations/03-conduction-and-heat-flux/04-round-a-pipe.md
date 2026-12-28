---
title: Quanh một cái ống
source: content/T2-transport-phenomena-and-unit-operations/03-conduction-and-heat-flux/04-round-a-pipe.md
source_hash: 665fe133
translator: agent:vi-2026-12
reviewed_by: ""
---

Nước nóng chảy qua một cái ống trong tầng hầm lạnh. Ống mặc một lớp áo xốp. Lớp áo của ống không phải là lớp phẳng: phía ngoài nó rộng hơn phía trong.

## Vành càng ra ngoài càng dài {#sec:cdc-ring}

Hãy đi theo nhiệt trên đường ra. Tất cả nhiệt đi qua vành trong của lớp xốp, rồi sau đó tất cả đi qua vành ngoài. Vành ngoài dài hơn, nên mỗi mét vuông của nó nhận được ít hơn (@fig:cdc-ring-area-grows). *Tổng* thì giữ nguyên, còn *mật độ dòng* thì giảm.

::: figure fig:cdc-ring-area-grows {fig=t2-03-ring-area-grows width=1}
Cùng một lượng nhiệt đi qua các vành ngày càng dài. Bán kính gấp đôi thì diện tích gấp đôi và mật độ dòng còn một nửa. Vậy gần ống nhiệt độ giảm dốc, ra xa thì giảm thoai thoải.
:::

Vậy so với tường phẳng, có một điều phải đổi. Đừng theo dõi nhiệt trên mỗi mét vuông. Hãy theo dõi nhiệt trên mỗi mét ống, $\dot Q/L$, tính bằng W/m. Con số này như nhau ở mọi bán kính.

::: theorem thm:cdc-pipe (Lớp áo của một cái ống) {lean="none: một tích phân trong mô hình về lớp áo tròn"}
Một lớp áo tròn đi từ bán kính $r_1$ đến bán kính $r_2$. Ở trạng thái dừng, nhiệt đi qua nó trên mỗi mét chiều dài là
$$ \frac{\dot Q}{L} = \frac{2\pi\lambda\,(T_1 - T_2)}{\ln(r_2/r_1)} . $$ {#eq:cdc-pipe}
:::

::: proof
Vành có bán kính $r$ thì có diện tích $2\pi rL$. Theo định luật Fourier, $\dot Q = -\lambda\,2\pi rL\;\mathrm dT/\mathrm dr$, và $\dot Q$ như nhau với mọi $r$. Chuyển $r$ sang một vế:
$$ \mathrm dT = -\frac{\dot Q}{2\pi\lambda L}\,\frac{\mathrm dr}{r} . $$
Cộng tất cả các độ giảm nhỏ này từ $r_1$ đến $r_2$. Diện tích dưới đường $1/r$ là $\ln(r_2/r_1)$ (@eq:are-log). Vậy $T_1 - T_2 = \dot Q\,\ln(r_2/r_1)/(2\pi\lambda L)$, và đó là điều phải chứng minh.
:::

Logarit nói rằng chỉ *tỉ số* của hai bán kính là quan trọng. Từ 1 cm đến 2 cm, lớp xốp giữ được nhiều bằng từ 2 cm đến 4 cm. Ở bước thứ hai, bạn cần lớp dày gấp đôi và tốn xốp gấp ba (@fig:cdc-profile-in-a-shell).

::: figure fig:cdc-profile-in-a-shell {fig=t2-03-profile-in-a-shell width=1}
Nhiệt độ trong một lớp phẳng và trong một lớp áo tròn dày bằng nó. Lớp phẳng có một đường thẳng, lớp tròn có một đường cong dốc ở phía trong. Do tính ra.
:::

## Mỗi xentimét đáng giá bao nhiêu {#sec:cdc-lagging}

::: example ex:cdc-pipe (Một mét ống nóng)
*Câu hỏi.* Một cái ống rộng 6 cm, vậy $r_1 = 3$ cm. Bề mặt của nó nóng hơn không khí trong tầng hầm 100 K. Lớp xốp có $\lambda = 0{,}04$ W/(m K), và không khí ở bề mặt lấy đi 10 W/(m² K). Một mét ống mất bao nhiêu nhiệt khi có 2 cm xốp?

Với một mét ống, có hai nhiệt trở xếp thành hàng. Xốp có $\ln(r_2/r_1)/2\pi\lambda$, và không khí ở ngoài có $1/(2\pi r_2h)$. Với $r_2 = 5$ cm:
$$ \frac{\ln(5/3)}{2\pi\times\qty{0.04}{W/(m.K)}} = \qty{2.03}{K.m/W} , $$
$$ \frac{1}{2\pi\times\qty{0.05}{m}\times\qty{10}{W/(m^2 K)}} = \qty{0.32}{K.m/W} . $$
Tổng là 2,35 K m/W, và phần mất đi là $100/2{,}35 = 43$ W/m.

| Xốp | Mất, W/m | Bước này bớt được |
| ---: | ---: | ---: |
| 0 | 188 | |
| 1 cm | 65 | 123 |
| 2 cm | 43 | 22 |
| 5 cm | 24 | 18 |
| 10 cm | 17 | 8 |
| 20 cm | 12 | 5 |

*Nhìn lại.* Xentimét đầu tiên bớt được hai phần ba phần mất đi. Mười xentimét cuối chỉ bớt được 5 W/m, mà tốn nhiều xốp hơn tất cả các bước trước cộng lại. Trên tường phẳng, 20 cm sẽ tốt gần gấp đôi 10 cm. Trên cái ống này, nó chỉ tốt gấp 1,4 lần, vì các vành ngoài rộng quá.
:::

::: figure fig:cdc-lagging-helps-less {fig=t2-03-lagging-helps-less width=1}
Phần nhiệt mà một mét ống để mất, theo bề dày của lớp xốp. Xentimét đầu tiên làm được nhiều nhất. Do tính ra.
:::

Khi nào thì dừng? Nhiệt bớt được có giá của nó, và xốp cũng có giá. Hãy làm tiếp cho đến khi xentimét kế tiếp tốn nhiều hơn số tiền nó tiết kiệm được trong những năm dùng ống. Đây cũng là cách nghĩ ở các chương cuối của Tập T1: giữa một chi phí giảm và một chi phí tăng có một điểm tốt nhất.

## Lớp áo làm cho tệ hơn {#sec:cdc-thin-wire}

Bây giờ hãy làm cái ống mảnh như sợi chỉ. Một sợi dây có bán kính 1 mm, bề mặt nóng hơn không khí 40 K. Lớp áo có $\lambda = 0{,}04$ W/(m K) giữ nhiệt lại. Nhưng lớp áo cũng làm bề mặt rộng ra, mà bề mặt rộng hơn thì cho không khí nhiều nhiệt hơn. Với sợi dây mảnh, lúc đầu tác dụng thứ hai thắng.

::: figure fig:cdc-thin-wire-paradox {fig=t2-03-thin-wire-paradox width=1}
Nhiệt rời khỏi một mét dây mảnh và ấm, theo bề dày lớp áo của nó. Cho đến 3 mm, mỗi lớp áo thêm vào làm phần mất đi *lớn hơn*. Sau đó nó lại giảm, nhưng chậm. Do tính ra.
:::

Dây trần cho 2,5 W/m. Với 3 mm lớp áo, nó cho 4,2 W/m, và phải đến lớp áo 5 cm thì nó mới trở về 2,5 W/m. Đỉnh của đường cong nằm ở chỗ bán kính ngoài bằng $\lambda/h$, ở đây là 4 mm. Trong bài tập @exr:cdc-thin-wire, bạn sẽ tìm ra vì sao.

Đây có phải chỉ là trò chơi với các con số? Không. Với dây điện trong tường, đó là tin vui. Vỏ nhựa giữ ngón tay tránh xa dòng điện, đồng thời giúp dây khỏi nóng lên. Với ống nước trong nhà thì điều này không quan trọng, vì bán kính của nó ngay từ đầu đã lớn hơn 4 mm. Từ đó trở đi, mỗi milimét xốp đều bớt mất nhiệt.

::: check chk:round-a-pipe
1. Một lớp áo xốp đi từ bán kính 2 cm đến 4 cm. Lớp áo thứ hai cùng loại xốp phải đi đến bán kính nào thì mới giữ thêm được nhiều như thế?
2. Ở trạng thái dừng, 24 W rời khỏi mỗi mét ống có $r_1 = 3$ cm và $r_2 = 8$ cm. Mật độ dòng nhiệt ở vành trong và ở vành ngoài là bao nhiêu?
3. Lớp xốp mỏng giúp bớt mất nhiệt cho vật nào: sợi dây bán kính 1 mm, hay ống bán kính 10 cm?
:::
