---
title: Cuốn sổ thứ hai
source: content/T1-chemical-engineering-principles/08-energy-in-a-flow/01-a-second-book.md
source_hash: 74c4ef6e
translator: agent:vi-2026-12
reviewed_by: ""
---

Một cửa hàng có hai cuốn sổ. Một cuốn ghi có bao nhiêu thùng hàng vào ra. Cuốn kia ghi có bao nhiêu tiền. Thùng nào cũng có mặt trong cả hai cuốn, thế mà chẳng ai lẫn cuốn nọ với cuốn kia. Bây giờ bạn làm y như vậy với một dòng: bao nhiêu kilôgam, và trong mỗi kilôgam bao nhiêu kilôjun.

::: figure fig:enf-look-here-first {fig=t1-08-look-here-first width=1}
Nhìn vào đây trước. Cái hộp và đường bao vẫn như cũ. Bây giờ mỗi dòng có hai nhãn, và một mũi tên đỏ lượn sóng đi qua đường bao mà không mang theo kilôgam nào.
:::

## Bốn lối đi qua đường bao {#sec:enf-four-ways}

Năng lượng vào hộp bằng cách nào? Hãy nghĩ đến một cái máy hâm sữa. Sữa chảy vào và mang năng lượng theo, vì nó không ở độ không tuyệt đối. Vách máy nóng, và nhiệt đi qua vách. Một cánh khuấy đang quay, và trục của nó đi vào qua nắp. Một sợi dây điện nuôi cái điện trở nhỏ bên trong.

::: figure fig:enf-what-carries-energy {fig=t1-08-what-carries-energy width=1}
Dòng, vách, trục, dây điện. Chỉ lối đầu tiên mang theo kilôgam. Ba lối kia có trong cuốn sổ thứ hai mà không có trong cuốn thứ nhất.
:::

Trong tập này, tất cả các lối chỉ có thế (@fig:enf-what-carries-energy):

- *Một dòng* mang năng lượng đi cùng khối lượng của nó.
- *Qua vách* có nhiệt đi, khi một phía nóng hơn phía kia. Kí hiệu là $\dot Q$.
- *Qua trục* có công đi, khi có cái gì đó quay hoặc đẩy.
- *Qua dây điện* có công của dòng điện. Ta gộp nó với công của trục, và kí hiệu chung là $\dot W_\mathrm{s}$.

Dấu chấm nghĩa là "trong mỗi giây", giống như ở lưu lượng khối lượng. Một kilôjun mỗi giây là một kilôoát.

Một quy tắc về dấu sẽ giúp bạn tránh được rắc rối: *cái gì đi vào hộp thì mang dấu dương*. Lò sưởi làm ấm căn phòng thì cho nhiệt đi, vậy với lò sưởi $\dot Q$ nhỏ hơn không. Tuabin cho công đi, vậy $\dot W_\mathrm{s}$ của nó nhỏ hơn không.

::: definition def:enf-energy-balance (Cân bằng năng lượng) {lean="none: gọi tên cách ghi sổ cho một cái hộp có thật"}
Hãy vẽ một đường khép kín và chọn một khoảng thời gian. Năng lượng đi qua đường ấy vào trong, trừ năng lượng đi qua nó ra ngoài, là năng lượng tích lại bên trong. Cách ghi sổ này là phép **cân bằng năng lượng** của cái hộp. Khi bên trong không có gì thay đổi theo thời gian, năng lượng đi ra bằng năng lượng đi vào.
:::

Hãy so với phép cân bằng của một chất ở Chương 3. Phép ấy có bốn số hạng: vào, ra, tạo ra và tiêu hao. Ở đây thiếu hai. Vì sao? Vì chưa có ai từng thấy năng lượng được tạo ra hay bị tiêu hao. Nó đổi dạng và đổi chỗ, còn tổng thì giữ nguyên. Bạn đã biết điều này dưới tên định luật thứ nhất. Với người giữ sổ thì đó là một món quà: cuốn sổ thứ hai *ngắn hơn* cuốn thứ nhất.

::: figure fig:enf-two-books {fig=t1-08-two-books width=1}
Một cái hộp, hai cuốn sổ. Cuốn bên trái ghi kilôgam, cuốn bên phải ghi kilôjun. Dòng nào cũng có một hàng trong cả hai cuốn. Nhiệt đi qua vách thì chỉ có một hàng ở cuốn bên phải.
:::

## Cái giá để vào trong {#sec:enf-pushing}

Có một điều rất dễ bỏ sót. Một kilôgam nước không tự nhiên xuất hiện trong hộp. Phần nước ở phía sau phải *đẩy* nó qua đường bao, chống lại áp suất đang có ở đó. Đẩy đi một quãng thì tốn công. Ai trả công ấy, và nó nằm ở đâu trong sổ?

::: figure fig:enf-pushing-in-pushing-out {fig=t1-08-pushing-in-pushing-out width=1}
Một đoạn nước được đẩy qua đường bao. Lực bằng áp suất nhân diện tích, quãng đường bằng chiều dài của đoạn nước. Gộp lại là áp suất nhân thể tích.
:::

Hãy nhìn đoạn nước trong @fig:enf-pushing-in-pushing-out. Nó lấp đầy ống trên chiều dài $l$, và ống có tiết diện $A$. Lực tác dụng lên nó là $pA$, vậy công là $pA \times l$. Nhưng $A \times l$ là thể tích của đoạn nước. Vậy công để đẩy là $pV$, hay với một kilôgam là $pv$, trong đó $v$ là thể tích của một kilôgam.

Như thế là bao nhiêu? Một kilôgam nước ở 1 bar có thể tích một lít:
$$ \qty{100}{kPa} \times \qty{0.0010}{m^3} = \qty{0.10}{kJ} . $$
Gần như chẳng có gì. Một kilôgam hơi nước ở 100 °C chiếm 1,672 m³ ở 101,4 kPa:
$$ \qty{101.4}{kPa} \times \qty{1.672}{m^3} = \qty{169.6}{kJ} . $$
Lần này thì không còn là chuyện nhỏ. Một kilôgam hơi nước mang theo 170 kJ công đẩy, ngoài tất cả những gì các phân tử của nó có.

Vậy lần nào, với dòng nào, bạn cũng phải cộng thêm công này sao? Không. Từ lâu đã có người làm giúp bạn rồi. Năng lượng mà một kilôgam có trong mình, *cộng* với công đẩy nó, chính là enthalpy của nó:
$$ h = u + pv . $$ {#eq:enf-h-is-u-plus-pv}
Ở đây $u$ là nội năng của một kilôgam. Các bảng hơi nước ghi $h$ chứ không ghi $u$, vì kĩ sư đếm các dòng. Vậy hễ bạn dùng $h$ cho một dòng thì công đẩy đã được trả rồi.

## Sổ của một cái hộp ở trạng thái dừng {#sec:enf-steady-account}

Bây giờ hãy viết ra tất cả những gì đi qua đường bao của một cái hộp ở trạng thái dừng. Đi vào là các dòng với $\dot m h$ của chúng, nhiệt và công. Đi ra là các dòng khác với $\dot m h$ của chúng. Không có gì tích lại. Vậy vào bằng ra:
$$ \sum_\mathrm{in} \dot m h + \dot Q + \dot W_\mathrm{s} = \sum_\mathrm{out} \dot m h . $$
Chuyển các dòng về một vế, bạn được công thức mà cả phần còn lại của chương này dựa vào.

::: theorem thm:enf-flow (Cân bằng năng lượng của dòng ở trạng thái dừng) {lean="none: đây là định luật tự nhiên cho một cái hộp có thật, và trang này trình bày cách suy ra nó"}
Một cái hộp có các dòng đi vào và đi ra, và bên trong không có gì thay đổi theo thời gian. Chênh lệch về độ cao và về tốc độ được bỏ qua. Khi đó
$$ \dot Q + \dot W_\mathrm{s} = \sum_\mathrm{out} \dot m h - \sum_\mathrm{in} \dot m h . $$ {#eq:enf-flow}
Nhiệt và công mang dấu dương khi chúng đi vào hộp.
:::

Nói bằng lời: *những gì bạn đưa vào qua vách, qua trục và qua dây điện chính là phần mà các dòng có thêm khi đi ra*. Tích $\dot m h$ có kí hiệu riêng là $\dot H$. Đó là năng lượng mà một dòng mang theo, tính bằng kilôoát.

Bạn có thể thử công thức với một trường hợp đã quen. Một bộ đun không có trục làm nóng một dòng, vậy vào bao nhiêu thì ra bấy nhiêu: $\dot m_1 = \dot m_2 = \dot m$. Khi ấy @eq:enf-flow cho $\dot Q = \dot m\,(h_2 - h_1)$. Đó vẫn là quy tắc cũ "nhiệt bằng khối lượng nhân nhiệt dung nhân độ tăng nhiệt độ", chỉ khoác một chiếc áo mới mà hơi nước cũng mặc vừa.

## Những gì ta đã bỏ qua {#sec:enf-small-terms}

Dòng chảy từ trên đồi xuống thì đã rơi. Dòng chảy trong ống hẹp thì nhanh. Cả hai điều ấy đều liên quan đến năng lượng, và cả hai đều vắng mặt trong @eq:enf-flow. Như thế có được không? Đừng tin, hãy tính.

::: example ex:enf-small-terms (Một trăm mét và một kelvin)
*Câu hỏi.* Với một kilôgam nước, cái nào đáng giá hơn: rơi 100 m, tốc độ 40 m/s, hay một kelvin?

*Độ cao.* Một kilôgam rơi 100 m cho $gz$:
$$ \qty{9.81}{m/s^2} \times \qty{100}{m} = \qty{981}{J/kg} = \qty{0.98}{kJ/kg} . $$

*Tốc độ.* Ở 40 m/s, nhanh hơn ô tô trên hầu hết các con đường, một kilôgam có $\frac{1}{2}c^2$, với $c$ là tốc độ:
$$ \tfrac{1}{2} \times (\qty{40}{m/s})^2 = \qty{800}{J/kg} = \qty{0.80}{kJ/kg} . $$

*Một kelvin* trong nước đáng giá 4,18 kJ/kg.

*Trả lời.* Rơi trọn 100 m chỉ làm nước ấm thêm $0{,}98/4{,}18 = 0{,}23$ K. Tốc độ kia đáng giá 0,19 K.
:::

::: figure fig:enf-small-terms {fig=t1-08-small-terms width=1}
Độ cao, tốc độ và nhiệt cho một kilôgam, trên cùng một trục. Thanh của nước hoá hơi sẽ dài gấp 540 lần thanh của một kelvin.
:::

Trong nhà máy, ống cao chừng vài chục mét, và nước chảy một hoặc hai mét mỗi giây. Vậy bên cạnh chỉ một kelvin, độ cao và tốc độ chẳng thấm vào đâu (@fig:enf-small-terms), và ta bỏ chúng đi. Nhưng hãy để ý *vì sao* ta được phép làm thế: vì trong các hộp của ta, có thứ gì đó nóng lên hoặc sôi. Tuabin dưới chân đập nước không đun nóng thứ gì. Ở đó cú rơi là tất cả cuốn sổ, và ai bỏ nó đi thì chẳng còn gì trong tay.

::: remark rem:enf-no-direction (Điều cuốn sổ không nói)
Một dòng lạnh và một dòng nóng gặp nhau ở hai bên một cái vách. Sổ khớp khi 100 kW đi từ nóng sang lạnh. Sổ cũng khớp y như vậy khi 100 kW đi từ lạnh sang nóng, khiến nước lạnh lạnh thêm và nước nóng nóng thêm. Chưa ai từng thấy trường hợp thứ hai. Phép cân bằng chỉ *cấm* những gì cộng lại không khớp. Trong những điều được phép, nó không nói điều nào sẽ xảy ra. Muốn biết, bạn cần một định luật thứ hai, và Tập P3 có định luật ấy.
:::

::: figure fig:enf-check-which-terms {fig=t1-08-check-which-terms width=1}
Câu hỏi tự kiểm tra. Bốn cái hộp: một cái bơm cùng động cơ của nó, một lò sưởi, một cái van, và một bộ đun dùng dây điện làm nóng nước khi nước chảy qua. Đường bao đi quanh từng cái. Những số hạng nào bằng không?
:::

::: check chk:enf-second-book
1. Hãy trả lời câu hỏi của @fig:enf-check-which-terms. Với những số hạng khác không, hãy nói chúng lớn hơn hay nhỏ hơn không.
2. Trong phép cân bằng của một chất có số hạng *tạo ra*. Vì sao trong phép cân bằng năng lượng không có?
3. Một bạn viết $\dot Q + \dot W_\mathrm{s} + pV = \sum_\mathrm{out}\dot m h - \sum_\mathrm{in}\dot m h$, "vì phải đẩy dòng vào trong". Bạn nói gì?
4. Nước từ một cái hồ rơi xuống thung lũng thấp hơn 230 m và đổ vào một vũng nước. Vũng nước ấm hơn nhiều nhất bao nhiêu?
:::
