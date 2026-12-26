---
title: Đi ngược lại
source: content/P7-electrochemistry/05-the-nernst-equation/04-the-step-in-reverse.md
source_hash: 0077bafe
translator: agent:vi-2026-12
reviewed_by: ""
---

Chúng ta đã đặt 222,34 mV vào lời dự đoán. Số ấy từ đâu ra? "Từ điện áp ở hoạt độ bằng một", bạn có thể nói vậy. Thế thì hãy nghĩ đến một cái pin có acid 1 mol/kg. Theo các bảng số, nó chỉ 233 mV [@hamer1972]. Bảng sai chăng?

## Bớt đi những gì đã biết {#sec:nst-line-to-zero}

Ở 1 mol/kg, *nồng độ molan* bằng một, còn hoạt độ thì không. Các ion ở đó có $\gamma_\pm = 0{,}811$ [@hamer1972], và điều này làm đồng hồ lệch 10,8 mV. Bạn có thể đi tìm một acid có hoạt độ bằng một. Nhưng muốn biết nó có hoạt độ bằng một, bạn phải biết $\gamma_\pm$ của một acid đặc, và ở đó không định luật nào về đám mây còn đúng.

Chỉ có một chỗ mà ta biết $\gamma_\pm$ không cần bảng: trong acid loãng đến mức nó không có đám mây. Ở đó $\gamma_\pm = 1$. Nhưng trong acid như thế, điện áp cứ tăng mãi không dừng, và mỗi vết bẩn đều có ảnh hưởng. Vậy ta làm như người trắc địa làm với một ngọn núi. Ta không leo lên nó. Ta lấy phần đo được, bớt đi phần đã biết, rồi nhìn xem còn lại gì.

Ở Tập P2, bạn đã làm một phần việc này (@lab:ele-bates-bower). Bạn lấy phần của lượng ra, rồi thử nhiều trục cho đến khi các điểm trông thẳng hàng. Lúc ấy căn bậc hai chỉ là một mẹo làm. Bây giờ bạn đã biết đám mây, nên bạn có thể lấy nó ra trước khi vẽ bất cứ thứ gì.

::: definition def:nst-extrapolation-function (Phần còn lại của điện áp) {lean="none: một định nghĩa"}
Với cái pin có một acid, *phần còn lại* $E'$ là điện áp sau khi bớt đi những phần mà một thuyết tính được:
$$ E' = E + \frac{2RT}{F}\left[\ln\frac{m}{m^\circ} + \ln\gamma_\text{thuyết}\right]. $$
:::

Nếu thuyết hoàn hảo thì ở hàng nào $E'$ cũng là $E^\circ$. Không thuyết nào hoàn hảo. Nhưng acid càng loãng thì mọi thuyết trong chương này càng đúng hơn, và ở $m = 0$ thì tất cả đều đúng. Vậy mọi phần còn lại phải chạy về *cùng một* điểm ở mép trái, mỗi phần theo lối riêng của nó. Điểm ấy là $E^\circ$.

::: figure fig:nst-line-to-zero {fig=p7-05-line-to-zero width=1}
Phần còn lại của điện áp ở 25 °C theo nồng độ molan, với ba thuyết. Không có đám mây thì phần còn lại dốc và cong ở mép trái. Với định luật giới hạn thì ở đó nó gần như một đường thẳng. Với cỡ ion 0,50 nm thì nó gần như nằm ngang. Cả ba chạy về một điểm. Các đường chỉ để dẫn mắt. Chúng được tính cho ion cỡ 0,60 nm. Số liệu từ [@bates1954].
:::

Hãy nhìn hàng chấm trên cùng. Đó là điện áp khi mới chỉ lấy phần của lượng ra. Nó leo lên theo căn bậc hai của $m$, và một căn bậc hai thì dốc nhất ở mép trái, đúng chỗ ta muốn đến. Không ai kẻ được một đường thẳng qua đó. Định luật giới hạn lấy căn bậc hai ra, và phần còn lại chỉ dốc nhẹ.

::: derivation der:nst-why-a-line (Vì sao phần còn lại là một đường thẳng) {lean="none: những số hạng đầu của một chuỗi"}
*Câu hỏi.* Lấy định luật giới hạn làm thuyết. Khi $m$ nhỏ, phần còn lại có dạng thế nào?

*Phần còn lại.* Ta không biết $\ln\gamma_\pm$ thật, nhưng một đám mây có cỡ ion là lời đoán tốt: $-A\sqrt m/(1 + Ba\sqrt m)$, với $m$ là con số tính theo mol/kg. Thuyết đã lấy ra $-A\sqrt m$. Vậy
$$ E' - E^\circ = \frac{2RT}{F}\left[\frac{A\sqrt m}{1 + Ba\sqrt m} - A\sqrt m\right] = -\frac{2RT}{F}\,\frac{A\,Ba\,m}{1 + Ba\sqrt m}. $$

*Acid loãng.* Ở đó mẫu số cuối gần bằng một:
$$ E' \approx E^\circ - \frac{2RT}{F}\,ABa\; m. $$
Căn bậc hai đã biến mất. Còn lại một đường thẳng theo $m$, và độ dốc của nó là một cỡ ion.

*Kiểm tra.* Với $a = \qty{0.50}{nm}$, độ dốc là $-51{,}39\times1{,}175\times3{,}28\times0{,}50 = \qty{-99}{mV}$ cho mỗi mol/kg. Ba hàng đầu của bảng cho −87. Mẫu số mà ta đã bỏ đi làm độ dốc nhỏ lại, nên hai số hợp nhau.
:::

::: example ex:nst-e-zero (Tìm giá trị ở mép từ ba hàng)
Với định luật giới hạn, các phần còn lại là 222,23, 222,14 và 221,88 mV ở 0,001, 0,002 và 0,005 mol/kg.

*Độ dốc.* Từ hàng đầu đến hàng thứ ba: $(221{,}88 - 222{,}23)/0{,}004 = -87$ mV cho mỗi mol/kg.

*Đến mép.* $222{,}23 + 0{,}001\times87 = \qty{222.32}{mV}$.

*So sánh.* Với cỡ ion 0,50 nm, chỉ riêng hàng đầu đã cho 222,32 mV mà không cần đường thẳng nào. Các tác giả có 222,34 mV.
:::

## Số 0,222 chắc đến đâu? {#sec:nst-how-sure}

Ba lối đi cho từ 222,31 đến 222,34 mV. Vậy chữ số cuối có chắc không? Không. Cả ba lối dùng chung những cái pin ấy, acid ấy và những lớp phủ silver chloride ấy. Nếu acid sai thì cả ba cùng sai.

Câu hỏi hay hơn là *người khác* tìm được bao nhiêu. Bài báo có một danh sách bốn giá trị khác: 222,46, 222,30, 222,54 và 222,39 mV [@bates1954]. Ba số đầu đến từ *cùng một* bộ số đo, như bạn đã thấy ở Tập P2. Ba nhóm vẽ lối đi riêng của mình đến mốc 0, qua cùng những điện áp ấy, và dừng lại ở những chỗ cách nhau 0,24 mV. Rắc rối không nằm ở đồng hồ. Nó nằm ở lối đi đến mép.

::: figure fig:nst-five-values {fig=p7-05-five-values width=1}
Năm giá trị cho cùng một thế điện cực chuẩn ở 25 °C. Ba hình vuông rỗng đến từ cùng một bộ số đo, do ba nhóm tính. Thanh ngang dài bằng chỗ chênh trung bình giữa hai lần đo một cái pin, 0,18 mV. Số liệu từ [@bates1954].
:::

Trong đó còn một lựa chọn thầm lặng. Các tác giả này tính áp suất hydrogen theo atmosphere. Ngày nay áp suất chuẩn là 1 bar, và điều đó hạ $E^\circ$ xuống 0,17 mV (@exr:nst-pressure-of-hydrogen). Vậy câu nói trung thực là: $E^\circ = 0{,}2223 \pm \qty{0.0002}{V}$. Chữ số thứ năm trong bảng là để tính toán. Bạn đừng tin nó khi chưa biết đơn vị của áp suất.

Muốn đo $E^\circ$, hàng nào của bảng là tốt nhất? Bạn có thể nghĩ là hàng loãng nhất, vì ở đó thuyết đúng nhất. Nhưng acid loãng có nỗi khổ riêng. Giả sử trong nước có sẵn $2\times10^{-6}$ mol/kg một acid lạ. Ở hàng 0,1 mol/kg, không ai nhận ra nó. Ở 0,0005 mol/kg, nó là 0,4 phần trăm của toàn bộ acid, và nó gây sai 0,21 mV.

::: figure fig:nst-where-to-measure {fig=p7-05-where-to-measure width=1}
Hai chỗ sai của $E^\circ$ theo nồng độ molan. Đường đi xuống: một vết acid không ai biết, $2\times10^{-6}$ mol/kg (trường hợp tự nghĩ ra). Đường đi lên: một cỡ ion mà ta chỉ biết đến ±0,1 nm. Nếu chỉ có một cái pin thì nó tốt nhất ở chỗ hai đường cắt nhau. Tính cho 25 °C.
:::

Vậy chỗ tốt nhất nằm ở giữa, vào khoảng vài phần nghìn mol. Thí nghiệm tốt nào cũng có một chỗ như thế. Ở một phía, bạn bị quấy rầy bởi một thứ mình không thấy, còn ở phía kia là một thuyết mình không tin được.

## Cùng cái pin ấy, hỏi một điều khác {#sec:nst-gamma-back}

Bây giờ $E^\circ$ đã biết. Hãy xoay @eq:nst-common-cell thêm một lần nữa, và cũng trang giấy ấy trả lời một câu hỏi khác.

::: derivation der:nst-gamma-back (Hệ số hoạt độ từ một điện áp) {lean="none: một dòng đại số"}
Giải @eq:nst-common-cell theo số hạng cuối:
$$ \ln\gamma_\pm = \frac{F\,(E^\circ - E)}{2RT} - \ln\frac{m}{m^\circ}. $$ {#eq:nst-gamma-back}
Ở đây không có thuyết nào về đám mây. Ta chỉ cần một thuyết để tìm $E^\circ$, và chỉ trong acid loãng.
:::

::: example ex:nst-gamma-back (Vôn kế biết gì về đám mây)
Ở 0,1 mol/kg và 25 °C, cái pin chỉ 352,33 mV.

*Phần của điện áp.* $(222{,}34 - 352{,}33)/51{,}386 = -2{,}5297$.

*Phần của lượng.* $\ln 0{,}1 = -2{,}3026$.

*Kết quả.* $\ln\gamma_\pm = -2{,}5297 + 2{,}3026 = -0{,}2271$, vậy $\gamma_\pm = 0{,}797$. Một phần năm của acid không được tính.
:::

Cả cột ở 25 °C là 0,966; 0,952; 0,929; 0,905; 0,876; 0,831; 0,814 và 0,797. Các bảng số có 0,965; 0,952; 0,929; 0,905; 0,876; 0,832 và 0,797, còn cho 0,07 mol/kg thì không có gì [@hamer1972]. Đừng gọi đây là nhân chứng thứ hai. Những người làm bảng đã dùng chính loại pin này để có các số của họ.

Còn những nhiệt độ khác thì sao? Cái pin cũng trả lời cho chúng, và ở đây câu trả lời là mới.

::: figure fig:nst-gamma-with-warmth {fig=p7-05-gamma-with-warmth width=1}
Hệ số hoạt độ của hydrochloric acid ở 0,1 mol/kg, tính từ điện áp ở mười một nhiệt độ. Chấm: từ cái pin. Đường: định luật với cỡ ion 0,50 nm. Số liệu từ [@bates1954].
:::

Từ 0 đến 90 °C, hệ số giảm từ 0,807 xuống 0,765. Acid nóng có đám mây *mạnh hơn*. Nghe thì ngược đời, vì nhiệt phải khuấy tan đám mây chứ. Nhiệt làm thế thật. Nhưng nước nóng cũng che chắn kém hơn: hằng số điện môi của nó giảm từ 87,9 xuống 58,3. Tích của hằng số điện môi và nhiệt độ, $\varepsilon_\mathrm{r}T$, giảm 12 phần trăm, và chính tích này quyết định. Ở đây nước thắng nhiệt.

::: check chk:the-step-in-reverse
1. Trong @fig:nst-line-to-zero, các chấm của cỡ ion 0,50 nm đi xuống một chút ở phía bên phải. Cỡ thật lớn hơn hay nhỏ hơn 0,50 nm?
2. Một sinh viên lấy $E^\circ$ từ một cái pin 0,1 mol/kg và định luật giới hạn. Bạn ấy được bao nhiêu, và vì sao số ấy quá nhỏ?
3. Trong pin nào cũng có ít acid hơn 1 phần trăm so với số ghi trong sổ. $E^\circ$ sai bao nhiêu? Kẻ một đường thẳng qua nhiều hàng hơn có giúp được gì không?
4. Trong ba đại lượng $E$, $E^\circ$ và $\gamma_\pm$, đại lượng nào không cần thuyết nào về đám mây?
:::
