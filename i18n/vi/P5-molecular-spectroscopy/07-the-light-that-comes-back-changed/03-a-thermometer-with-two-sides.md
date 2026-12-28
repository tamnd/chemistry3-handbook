---
title: Một nhiệt kế có hai phía
source: content/P5-molecular-spectroscopy/07-the-light-that-comes-back-changed/03-a-thermometer-with-two-sides.md
source_hash: efbdad76
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn có thể đọc nhiệt độ của một chất khí từ bên cạnh mà không chạm vào nó. Bạn chỉ cần hai vạch mờ, mỗi phía của đèn một vạch, và câu hỏi vạch nào yếu hơn.

## Ở giữa không có mức nào {#sec:ram-no-level}

Trong ánh sáng Raman có hai photon tham gia, một photon đến và một photon đi. Sách vẽ điều này bằng hai mũi tên. Mũi tên thứ nhất đi từ trạng thái thấp nhất lên đến một đường nét đứt. Mũi tên thứ hai đi từ đường nét đứt xuống, và nó kết thúc cao hơn chỗ mũi tên thứ nhất bắt đầu một bậc.

::: figure fig:ram-no-level {fig=p5-07-no-level-in-the-middle width=1}
Nitơ trong ánh sáng tím và trong ánh sáng xanh lam, năng lượng vẽ đúng tỉ lệ. Các đường nét đứt không phải là mức của phân tử. Chúng chỉ nói ánh sáng và phân tử có tất cả bao nhiêu năng lượng. Mức thật tiếp theo của các electron nằm cao hơn hẳn khung hình, và các bậc cao hơn của điệu múa bị bỏ ra.
:::

Đường nét đứt này là gì? Nó *không* phải là một trạng thái. Không bao giờ có phân tử nào đứng ở đó. Nó giúp cho việc vẽ, và tên nó là trạng thái ảo. Chúng ta đặt nó ở chỗ mũi tên của đèn kết thúc, chỉ vậy thôi.

Sao chúng ta chắc được như thế? Hãy đổi đèn. Nếu phân tử lấy photon, nó cần một mức ở 24 712 cm⁻¹ cho ánh sáng tím. Với ánh sáng xanh lam, nó cần một mức khác ở 22 945. Với mỗi cái đèn trên đời lại phải có một mức vừa khớp. Nhưng nitơ không có mức electron nào ở bất cứ chỗ nào trong vùng ánh sáng nhìn thấy. Vì thế nó không có màu. Vậy mà đèn *nào* cũng cho một vạch mới, và luôn ở cùng một khoảng cách.

Vậy hai mũi tên là một sự kiện duy nhất. Đám mây đung đưa theo điện trường, và nó thở theo điệu múa. Không có photon nào được cất giữ ở giữa chừng.

Có một quá trình thật sự dừng lại ở giữa. Một phẩm màu lấy một photon, ở trên cao một lúc rồi phát ra một photon khác. Đó là sự huỳnh quang (Chương 8), và nó xử sự ngược lại: hãy đổi đèn, và màu của ánh sáng phát ra *ở lại*. Với hai cái đèn, bạn phân biệt được hai chuyện này.

## Ánh sáng được thêm năng lượng, ánh sáng mất năng lượng {#sec:ram-gain-and-loss}

Công thức của ba nốt có hai vạch mới, một chậm hơn và một nhanh hơn. Bảng của Rasetti chỉ có vạch chậm hơn. Vạch kia đâu?

::: definition def:ram-stokes-side (Hai phía) {lean="none: hai cái tên"}
Ánh sáng đã mất năng lượng đứng ở *phía Stokes* của đèn, với độ dời dương. Ánh sáng đã được thêm năng lượng đứng ở *phía đối Stokes*, với độ dời âm. Chúng ta nói *phía mất* và *phía được*.
:::

(Hai cái tên này già hơn loại ánh sáng của chương. Chúng đến từ George Gabriel Stokes và công trình của ông về những vật phát sáng trong ánh sáng tử ngoại. Ánh sáng chúng phát ra có ít năng lượng hơn ánh sáng chiếu vào chúng. Quyển A3 kể câu chuyện này.)

::: figure fig:ram-gain-loss {fig=p5-07-loss-and-gain width=1}
Trái: phân tử bắt đầu ở trạng thái thấp nhất và kết thúc cao hơn một bậc. Ánh sáng đã mất bậc này. Phải: phân tử bắt đầu ở cao hơn một bậc và kết thúc ở trạng thái thấp nhất. Ánh sáng đã được thêm bậc này.
:::

Ánh sáng chỉ có thể được thêm một bậc từ một phân tử đã có sẵn một bậc. Ở nhiệt độ phòng, gần như không phân tử nitơ nào có. Phần ấy là
$$ \mathrm{e}^{-hc\tilde\nu/kT} = \mathrm{e}^{-2330/207} = \qty{1.3}{}\cdot10^{-5}. $$
Vậy ứng với mỗi photon ở phía được có hàng chục nghìn photon ở phía mất. Sau hai ngày, tấm kính ảnh của Rasetti chỉ vừa đủ ánh sáng cho phía mất.

Với những bậc nhỏ thì khác. Các bậc quay của một chất khí nhỏ hơn $kT/hc$, và khi ấy cả hai phía đều mạnh. Bạn thấy điều này ở phần sau.

## Tỉ số nói gì {#sec:ram-ratio}

::: proposition prop:ram-two-sides (Hai phía, một nhiệt độ) {lean="none: đám đông ở hai mức và công suất của một lưỡng cực đung đưa"}
Ánh sáng có số sóng $\tilde\nu_0$ chiếu vào một mẫu ở nhiệt độ $T$. Với một bậc cỡ $\tilde\nu$, hai phía có tỉ số
$$ \frac{I_\mathrm{gain}}{I_\mathrm{loss}} = \left(\frac{\tilde\nu_0+\tilde\nu}{\tilde\nu_0-\tilde\nu}\right)^4 \mathrm{e}^{-hc\tilde\nu/kT}. $$ {#eq:ram-two-sides}

*Giới hạn:* mẫu có một nhiệt độ duy nhất, không có ánh sáng nào bị hấp thụ trên đường đi, và máy tốt như nhau với cả hai màu. Nếu máy đếm photon chứ không đo năng lượng thì số mũ là 3 chứ không phải 4.
:::

Có hai thừa số, và mỗi thừa số có một lí do đơn giản.

*Đám đông.* Bậc đi lên và bậc đi xuống thuộc về cùng một cặp trạng thái, và chúng dễ như nhau. Vì thế tỉ số là tỉ số của hai đám đông, $\mathrm{e}^{-hc\tilde\nu/kT}$. Còn những phân tử có hai hay ba bậc thì sao? Với một lò xo tròn trịa, chúng không thay đổi gì. Một phân tử có $v$ bậc thì mất một bậc với độ mạnh $v$ và lấy thêm một bậc với độ mạnh $v+1$. Nếu cộng tất cả lại, bạn vẫn được chính thừa số ấy (@exr:ram-all-the-steps).

*Công suất.* Một lưỡng cực đung đưa nhanh gấp đôi thì phát ra năng lượng gấp mười sáu lần [@wikipediaramanspectroscopy2026]. Phía được nhanh hơn phía mất một chút, nên nó có một phần thưởng nhỏ. Đó cũng là lí do bầu trời xanh chứ không đỏ.

::: figure fig:ram-two-temperatures {fig=p5-07-two-sides-two-temperatures width=1}
Các vạch tính ra của một chất tự nghĩ ra có các bậc 220, 310 và 460 cm⁻¹, với một đèn xanh lục 532 nm. Trên: ở 298 K, dưới: ở 600 K. Trong mẫu nóng, phía được lớn lên.
:::

::: example ex:ram-two-sides (Phía bên kia mạnh đến đâu?)
Một đèn 488 nm chiếu vào một mẫu ở 298 K. Tỉ số của hai phía là bao nhiêu với một bậc 100 cm⁻¹ và với một bậc 1388 cm⁻¹?

Trước hết là ước đoán. So cả hai bậc với 207 cm⁻¹, nhiệt của căn phòng. Một bậc bằng nửa số ấy, bậc kia lớn gần gấp bảy.

Phép tính. Đèn có $10^7/488 = 20\,492$ cm⁻¹, và $hc/k$ = 1,4388 cm K. Với 100 cm⁻¹
$$ \left(\frac{\qty{20592}{}}{\qty{20392}{}}\right)^4 \mathrm{e}^{-\qty{143.88}{}/298} = \qty{1.040}{} \cdot \qty{0.617}{} = \qty{0.64}{}. $$
Với 1388 cm⁻¹
$$ \left(\frac{\qty{21880}{}}{\qty{19104}{}}\right)^4 \mathrm{e}^{-1997/298} = \qty{1.72}{} \cdot \qty{0.00123}{} = \qty{0.0021}{}. $$

*Nhìn lại.* Với bậc nhỏ, phía được mạnh gần bằng phía kia. Với bậc lớn, nó yếu hơn 500 lần. Ở đó phần thưởng nhờ màu không nhỏ: 1,72. Nếu bạn quên nó, nhiệt độ của bạn sẽ sai.
:::

Lật ngược @eq:ram-two-sides lại, và bạn có một nhiệt kế:
$$ T = \frac{hc\tilde\nu/k}{4\ln\dfrac{\tilde\nu_0+\tilde\nu}{\tilde\nu_0-\tilde\nu} - \ln\dfrac{I_\mathrm{gain}}{I_\mathrm{loss}}}. $$ {#eq:ram-thermometer}
Nó không cần mẫu thứ hai để so sánh, vì một mẫu cho cả hai vạch. Nó cũng không cần hằng số nào của chất.

## Bậc nào tốt nhất? {#sec:ram-which-step}

Không phải bậc nào cũng làm được một nhiệt kế tốt.

::: figure fig:ram-thermometer {fig=p5-07-thermometer-curve width=1}
Tỉ số của hai phía theo nhiệt độ cho ba bậc, tính với một đèn 532 nm. Một bậc tốt có đường cong dốc ở nhiệt độ mà bạn muốn đọc, và đủ cao để ở đó có ánh sáng.
:::

Nếu bậc nhỏ hơn $kT/hc$ nhiều, hai phía gần như bằng nhau ở mọi nhiệt độ. Đường cong phẳng, và một sai lệch nhỏ của tỉ số trở thành một sai lệch lớn của $T$. Nếu bậc lớn hơn nhiều, đường cong dốc, nhưng ở phía được hầu như không có ánh sáng. Chỗ tốt nhất nằm giữa hai trường hợp, ở hai hay ba lần $kT/hc$.

Bạn có thể tính ra con số. Một sai lệch 5 phần trăm của tỉ số cho $T$ một sai lệch bằng 5 phần trăm nhân với $kT/hc\tilde\nu$. Ở 298 K, đó là 10 phần trăm với bậc 100 cm⁻¹, nhưng chỉ 2 phần trăm với bậc 500 cm⁻¹.

Nhiệt kế này *không* cho biết điều gì? Nếu đèn làm nóng mẫu, bạn đọc được nhiệt độ của điểm nóng. Và nếu một vạch nằm dưới ánh sáng do chính mẫu phát ra, tỉ số không nói gì cả. Vì thế một người cẩn thận lấy nhiều bậc của cùng một mẫu. Nếu chúng cho cùng một nhiệt độ thì có thể tin nó.

::: figure fig:ram-check-warmer {fig=p5-07-check-which-is-warmer width=1}
Cho phần tự kiểm tra: các vạch Raman tính ra của cùng một chất tự nghĩ ra trong ba mẫu.
:::

::: check chk:ram-warmer (Tự kiểm tra)
1. Hãy xếp ba mẫu của @fig:ram-check-warmer theo thứ tự từ lạnh đến ấm. Bạn đã nhìn vào đâu?
2. Phía mất của một mẫu thứ hai mạnh gấp đôi phía mất của mẫu thứ nhất, và phía được của nó cũng mạnh gấp đôi. Mẫu nào ấm hơn?
3. Một phổ có một vạch ở −300 cm⁻¹ và không có vạch nào ở +300 cm⁻¹. Bạn nghĩ gì?
:::
