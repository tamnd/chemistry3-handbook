---
title: Một dãy số
source: content/I1-main-group-chemistry/03-redox-maps-of-an-element/02-a-line-of-numbers.md
source_hash: 9afa10ce
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy chọn hai bậc của cầu thang. Giữa chúng có một nửa phản ứng, với thế điện cực của riêng nó. Sáu dạng cho mười lăm cặp. Tính cả trong acid lẫn trong base thì có ba mươi nửa phản ứng cho một nguyên tố, và một trong số đó giống nhau ở cả hai môi trường. Phần lớn đều có nước, $\ce{H+}$ và electron của riêng mình.

Wendell Latimer chỉ viết năm con số. Ông đặt các dạng thành một hàng và ghi một thế lên trên mỗi khoảng trống. Phần còn lại bạn có thể tự suy ra.

## Đọc dãy số như thế nào {#sec:fro-how-to-read}

::: definition def:fro-latimer-diagram (Giản đồ Latimer) {lean="none: một định nghĩa, không có gì để chứng minh"}
Một **giản đồ Latimer** đặt các dạng của một nguyên tố thành một hàng, số oxi hoá cao nhất ở bên trái. Trên mũi tên giữa hai láng giềng là thế điện cực chuẩn của bước ấy, tính bằng vôn. Dãy số đúng cho một pH, và pH được ghi bên cạnh.
:::

@fig:fro-latimer-read cho thấy chlorine trong acid, kèm lời chỉ dẫn cho một trong các mũi tên.

::: figure fig:fro-latimer-read {fig=i1-03-latimer-line-read width=1}
Chlorine ở pH 0. Mỗi mũi tên chỉ về dạng đã nhận electron. Con số nhỏ trên một nguyên tử là số oxi hoá của nó.
:::

Những gì dãy số bỏ bớt, bạn đặt trở lại. Hãy lấy mũi tên có 1,630 V, từ $\ce{HClO}$ đến $\ce{Cl2}$.

1. *Nguyên tố.* Một $\ce{Cl2}$ có hai nguyên tử, vậy lấy hai $\ce{HClO}$.
2. *Electron.* Mỗi nguyên tử đi từ +1 đến 0. Đó là một electron cho mỗi nguyên tử, tổng cộng hai.
3. *Oxygen.* Oxygen ra đi thành nước: hai $\ce{H2O}$ ở vế phải.
4. *Hydrogen.* Vế phải có bốn H, vế trái có hai. Hai H còn thiếu đến dưới dạng $\ce{H+}$.

$$ \ce{2 HClO + 2 H+ + 2 e- -> Cl2 + 2 H2O} \qquad E^\circ = \qty{1.630}{V} $$

Bây giờ điện tích hai vế phải bằng nhau, đều bằng không, và đúng là như vậy. Phép kiểm tra này bắt được phần lớn các lỗi. Trong base, bạn làm y như thế, rồi thay mỗi $\ce{H+}$ bằng một phân tử nước cho ra nó, và còn lại $\ce{OH-}$ (@sec:ele-base).

@fig:fro-fifteen cho thấy dãy số ấy chứa được bao nhiêu thứ. Cả mười lăm nửa phản ứng đều ở đó. Năm phản ứng nằm sẵn trên dãy. Mười phản ứng kia bạn phải tính, và ở đây có một cái bẫy.

::: figure fig:fro-fifteen {fig=i1-03-fifteen-equations-in-one-line width=0.95}
Sáu dạng của chlorine trong acid và mười lăm bước giữa chúng, tính bằng vôn. Năm ô sẫm nằm trên dãy Latimer. Các ô nhạt suy ra từ năm ô ấy.
:::

## Khi bạn bỏ qua một bước {#sec:fro-skip}

Từ $\ce{HClO}$ đến $\ce{Cl2}$ là 1,630 V, từ $\ce{Cl2}$ đến $\ce{Cl-}$ là 1,360 V. Vậy đi thẳng một bước từ $\ce{HClO}$ đến $\ce{Cl-}$ là bao nhiêu?

Cộng lại sẽ được 2,990 V, cao hơn hẳn mọi con số trên dãy. Thế điện cực là độ cao cho *một* electron, mà ở đây có hai electron đi xuống, electron này sau electron kia. Electron thứ nhất rơi qua 1,630 V, electron thứ hai rơi qua 1,360 V. Với cả đôi thì cái được tính là trung bình, 1,495 V.

Thứ bạn được phép cộng là năng lượng. Hãy viết điều này ra cho một số bước bất kì.

:::: derivation der:fro-skipped-step (Electron là trọng số) {lean="none: một tổng các năng lượng Gibbs"}
Một dạng đi xuống theo nhiều bước. Bước thứ nhất nhận $n_1$ electron cho mỗi nguyên tử, ở thế $E_1^\circ$, bước thứ hai nhận $n_2$ ở thế $E_2^\circ$, và cứ thế. Năng lượng Gibbs cộng dồn dọc theo lối đi (@eq:ele-gibbs):
$$ \Delta G^\circ = -n_1FE_1^\circ - n_2FE_2^\circ - \dots $$
Bước đi thẳng nhận tất cả electron cùng một lúc, $n = n_1 + n_2 + \dots$, ở một thế $E^\circ$ mà chúng ta chưa biết. Nó bắt đầu và kết thúc ở cùng những dạng ấy, nên có cùng một $\Delta G^\circ$:
$$ -nFE^\circ = -n_1FE_1^\circ - n_2FE_2^\circ - \dots $$
Chia cho $-nF$. Hằng số Faraday biến mất, các trọng số ở lại.
::::

::: law law:fro-skipped-step (Bước bỏ qua) {lean="none: suy ra từ phép dẫn giải trong bài"}
Thế của một bước bỏ qua vài dạng là trung bình các thế trên lối đi, với số electron làm trọng số:
$$ E^\circ = \frac{n_1E_1^\circ + n_2E_2^\circ + \dots}{n_1 + n_2 + \dots}. $$ {#eq:fro-skipped}
:::

::: example ex:fro-skipped (Ba bước trong một)
Từ $\ce{ClO3-}$ đến $\ce{Cl2}$ trong acid, dãy số có ba bước. Chlorine đi từ +5 đến +3, đến +1, đến 0, với 2, 2 và 1 electron, ở 1,157; 1,673 và 1,630 V. Vậy
$$ E^\circ = \frac{2 \times \qty{1.157}{} + 2 \times \qty{1.673}{} + 1 \times \qty{1.630}{}}{5} = \qty{1.458}{V}. $$
Kèm theo có hai phép thử miễn phí. Kết quả nằm giữa số nhỏ nhất và số lớn nhất của ba số, như mọi trung bình. Và trung bình thường của ba số, 1,487, hơi khác một chút, vì nó quên rằng hai trong ba bước đáng giá hai electron.
:::

::: figure fig:fro-weights {fig=i1-03-weights-not-sums width=1 interactive=skip-a-step}
Bước bỏ qua của @ex:fro-skipped vẽ thành một cái bập bênh. Mỗi bước ngồi ở thế của nó và nặng bằng số electron của nó. Thanh gỗ thăng bằng ở 1,458 V. Trên trang web, bạn chọn chỗ bắt đầu và chỗ đáp xuống.
:::

@fig:fro-weights biến công thức thành một thứ để nhìn. Bước nặng kéo điểm thăng bằng về phía mình.

::: misconception mis:fro-volts-add (Vôn cộng được như mét)
*"Từ $\ce{Fe^3+}$ đến $\ce{Fe^2+}$ là +0,769 V, từ $\ce{Fe^2+}$ đến sắt là −0,409 V. Vậy từ $\ce{Fe^3+}$ đến sắt là 0,360 V."*

@fig:fro-volts-add có cả lỗi lẫn cách sửa. Với một pin thì đúng là bạn lấy thế này trừ thế kia, và thói quen ấy từ đó mà ra. Ở đó, hai nửa chuyển *cùng* những electron. Còn ở đây bước thứ hai chuyển hai electron, bước thứ nhất chỉ chuyển một. Hãy đi qua năng lượng, và đáp số đổi dấu: $(1 \times \qty{0.769}{} - 2 \times \qty{0.409}{})/3 = \qty{-0.016}{V}$. Đây lại là @pit:ele-do-not-double, và @sec:fro-height sẽ làm cho nó hiện ra thành một độ dốc.
:::

::: figure fig:fro-volts-add {fig=i1-03-misconception-volts-add width=0.95}
Hai cách ghép hai bước của sắt. Bên trái, vôn được cộng với vôn. Bên phải, người ta cộng các tích số electron nhân vôn, rồi chia tổng cho tất cả số electron.
:::

## Ba nguyên tố, một gia đình {#sec:fro-three-lines}

Hãy đặt dãy số của chlorine lên trên dãy của các láng giềng trong nhóm. Khi ấy một gia đình lộ ra chỗ giống nhau và chỗ bất hoà.

::: figure fig:fro-three-lines {fig=i1-03-three-elements-three-lines width=1}
Chlorine, bromine và iodine ở pH 0, tính bằng vôn. Với bromine và iodine, bảng của chúng ta không có các dạng ở +3, nên bước từ +5 đến +1 ở đó có bốn electron. Số liệu: [@wagman1982].
:::

Hãy đọc @fig:fro-three-lines từ bên phải. Bước cuối cùng, từ đơn chất đến ion của nó, giảm từ 1,360 xuống 1,077 rồi 0,534 V. Chlorine sẵn sàng nhận một electron, iodine thì ít hăng hái hơn nhiều. Đó là thứ tự mà các nguyên tố này đẩy nhau ra khỏi muối.

Ở tận cùng bên trái, trật tự bị phá vỡ. Đi xuống theo nhóm, bạn sẽ chờ số của bromine nằm giữa hai số kia, thế mà 1,744 V cao hơn cả 1,226 lẫn 1,589. Perbromate nhận electron dễ hơn cả hai láng giềng. Chương 11 hỏi vì sao.

Các con số này tốt đến đâu? Không ai đọc chúng trên một cái vôn kế. Một bảng cho năng lượng Gibbs, và phép chia cho $F$ cho ra vôn. Ba chữ số sau dấu phẩy là để tính toán cho tiện. Một dung dịch thật, nơi các ion chịu ảnh hưởng của nhau, có thể lệch vài phần trăm vôn.

::: figure fig:fro-false-mean {fig=i1-03-check-false-mean width=0.9}
Dùng cho phần tự kiểm tra: một trang vở, bịa ra. Hai con số trên mũi tên là đúng.
:::

::: check chk:a-line-of-numbers
1. Viết nửa phản ứng nằm sau mũi tên từ $\ce{Cl2}$ đến $\ce{Cl-}$. Vì sao nó không cần $\ce{H+}$?
2. Trong @fig:fro-false-mean, ai đó đã tính bước từ $\ce{MnO4-}$ đến $\ce{Mn^2+}$ trong acid. Sai ở đâu? Số đúng là bao nhiêu?
3. Tính $E^\circ$ từ $\ce{ClO-}$ đến $\ce{Cl-}$ trong base, từ 0,420 và 1,360 V.
4. "Trung bình của 1,2 V và 1,6 V là 1,4 V, vậy bước bỏ qua có 1,4 V." Khi nào thì điều này đúng?
:::

Dãy số thì ngắn, và nó giấu một điều. Một dạng có tồn tại lâu hay không, bạn chỉ thấy được khi so con số bên trái nó với con số bên phải. Năm 1951 Arthur Frost công bố một hình vẽ mà ở đó bạn thấy ngay điều ấy [@dutton2021].
