---
title: Bao lâu thì ấm lên?
source: content/T2-transport-phenomena-and-unit-operations/03-conduction-and-heat-flux/05-how-long-until-it-is-warm.md
source_hash: ca715724
translator: agent:vi-2026-12
reviewed_by: ""
---

Cho đến đây chưa có gì thay đổi theo thời gian. Bây giờ hãy đặt một vật lạnh vào phòng ấm. Khi nào thì phần giữa của nó biết?

## Vẫn lát mỏng ấy, có thêm kho chứa {#sec:cdc-store}

Hãy lấy lại lát mỏng, với bề dày $\Delta x$. Trên mỗi mét vuông và trong mỗi giây, nhiệt $J_\mathrm{in}$ đi vào và $J_\mathrm{out}$ đi ra. Phần ở lại làm lát mỏng ấm lên. Khối lượng của nó trên mỗi mét vuông là $\rho\Delta x$, và nó cần $\rho c_p\Delta x$ cho mỗi kelvin (@def:enf-sensible-heat). Vậy
$$ \rho c_p\,\frac{\Delta T}{\Delta t} = \frac{J_\mathrm{in} - J_\mathrm{out}}{\Delta x} . $$ {#eq:cdc-slice}

Hãy so với lát mỏng trong nước đường ở @eq:stw-slice. Ở đó, các phân tử ở lại làm nồng độ tăng. Ở đây, nhiệt ở lại làm nhiệt độ tăng, và $\rho c_p$ đổi jun ra kelvin. Thay định luật Fourier vào rồi chia cho $\rho c_p$. Khi ấy vật liệu chỉ còn lại một con số.

::: definition def:cdc-thermal-diffusivity (Hệ số khuếch tán nhiệt) {lean="none: một định nghĩa"}
**Hệ số khuếch tán nhiệt** của một vật liệu là
$$ a = \frac{\lambda}{\rho c_p} . $$ {#eq:cdc-diffusivity}
Đơn vị của nó là m²/s, giống như của hệ số khuếch tán.
:::

Trên vạch phân số là nhiệt được truyền đi nhanh đến đâu. Dưới vạch là mỗi chỗ giữ lại bao nhiêu nhiệt cho mình. Vật liệu nào dẫn tốt mà giữ lại ít thì ấm lên nhanh.

| Vật liệu | $a$, m²/s |
| --- | ---: |
| nhôm | $9{,}7\times10^{-5}$ |
| không khí đứng yên | $1{,}9\times10^{-5}$ |
| thép không gỉ | $4\times10^{-6}$ |
| gạch | $5\times10^{-7}$ |
| kính cửa sổ | $3{,}4\times10^{-7}$ |
| nước đứng yên | $1{,}4\times10^{-7}$ |
| gỗ | $0{,}8\times10^{-7}$ |

Các con số được làm tròn từ một bảng [@wikipediathermaldiffusivity2026]. Thứ tự ở đây là mới. Không khí dẫn nhiệt kém nhất, vậy mà nó đứng gần đầu bảng, vì có quá ít không khí để làm ấm.

## Đồng hồ của nhiệt {#sec:cdc-clock}

Lát mỏng có nhiệt và lát mỏng có đường theo cùng một quy tắc, chỉ thay $D$ bằng $a$. Vậy mọi điều Chương 1 rút ra từ lát mỏng đều đúng ở đây. Đám đông phân tử lan ra theo $\sqrt{2Dt}$, còn đám đông jun lan ra theo $\sqrt{2at}$. Đồng hồ là
$$ t_L = \frac{L^2}{2a} . $$ {#eq:cdc-clock}

Nó tốt ngang với đồng hồ của Chương 1, tức là có thể sai hai hay ba lần. Hãy dùng nó để nói "vài giây" hay "vài giờ", và dùng nhiệt kế để nói chính xác hơn.

::: example ex:cdc-clock (Hai xentimét của ba thứ)
*Câu hỏi.* Nhiệt cần bao lâu để đi qua 2 cm nước đứng yên, 2 cm nhôm, và 25 cm gạch?
$$ \text{nước: } \frac{(\qty{0.02}{m})^2}{2\times\qty{1.44e-7}{m^2/s}} = \qty{1400}{s} = \qty{23}{min} . $$
Tính như thế, nhôm cần 2 s. Bức tường gạch cần 62 500 s, tức là 17 h.

*Nhìn lại.* Cái chảo nóng ngay lập tức, còn canh trong đó phải mất nửa giờ nếu không ai khuấy. Bức tường gạch chậm đến nỗi lệch hẳn với nhịp của ngày. Nhiệt của buổi chiều vào nhà lúc ban đêm.
:::

::: figure fig:cdc-warm-front {fig=t2-03-warm-front width=1}
Một bức tường dày nhận một mặt nóng ở thời điểm 0. Vùng ấm đi vào, lúc đầu nhanh rồi chậm dần. Sau thời gian gấp bốn, nó vào sâu gấp đôi. Do tính ra.
:::

::: figure fig:cdc-same-clock-two-names {fig=t2-03-same-clock-two-names width=1}
Hai đồng hồ trên cùng một tờ giấy. Trên cùng một quãng đường trong nước, nhiệt cần ít thời gian hơn đường 280 lần. Hai vạch có cùng độ dốc, vì cả hai đều theo bình phương của quãng đường.
:::

Trong nước, nhiệt bỏ xa đường. Tỉ số $1{,}44\times10^{-7}/5{,}2\times10^{-10}$ là gần 280 (@fig:cdc-same-clock-two-names). Vì thế tách trà nguội từ lâu rồi mà đường vẫn chưa leo lên đến mặt. Các phân tử truyền sự rung cho nhau dễ hơn nhiều so với đổi chỗ cho nhau.

## Ngày và năm trong lòng đất {#sec:cdc-ground-wave}

Ban ngày mặt trời làm đất ấm lên, ban đêm bầu trời làm nó nguội đi. Sự lên xuống này vào sâu đến đâu? Nhiệt đi vào nửa ngày, rồi quay trở lại. Vậy độ sâu phải bằng khoảng quãng đường của đồng hồ trong một phần của ngày. Lát mỏng cho dạng chính xác. Ở độ sâu
$$ \delta = \sqrt{\frac{aP}{\pi}} $$ {#eq:cdc-depth}
biên độ của dao động có chu kì $P$ đã giảm xuống còn $1/e = 37\,\%$ biên độ ở bề mặt, và ở $2\delta$ thì còn 14 %. Ở $3\delta$ chỉ còn 5 %.

Với đất có $a = 5\times10^{-7}$ m²/s, ngày cho $\delta = 12$ cm và năm cho 2,2 m. Tỉ số là $\sqrt{365} = 19$. Vậy năm vào sâu hơn ngày 19 lần, dù cả hai đến từ cùng một mặt trời.

::: figure fig:cdc-day-and-year-in-the-ground {fig=t2-03-day-and-year-in-the-ground width=1 interactive=cdc-day-and-year}
Nhiệt độ theo độ sâu, ở bốn lúc trong ngày và ở bốn lúc trong năm. Hai hình có cùng một dạng, nhưng hãy nhìn thang của độ sâu. Trên màn hình, một thanh trượt thay đổi thời gian. Do tính ra với $a = 5\times10^{-7}$ m²/s.
:::

Còn có cả sự chậm trễ. Càng xuống sâu, lúc ấm càng đến muộn, cứ mỗi $\delta$ thì muộn thêm một radian. Đó là 4 giờ với ngày và hai tháng với năm. Ở độ sâu $\pi\delta$, mọi thứ đảo ngược. Ở đó ấm nhất đúng lúc ở trên lạnh nhất. Trong @lab:cdc-ground, bạn kiểm tra tất cả điều này bằng số đo của cả một năm.

## Một nhiệt độ hay nhiều nhiệt độ? {#sec:cdc-one-or-many}

Miếng thịt dày có vỏ nóng và ruột lạnh. Cái thìa thép mỏng trong cùng chảo ấy thì chỗ nào cũng có cùng một nhiệt độ. Khi nào bạn được phép coi một vật như chỉ có một nhiệt độ?

::: figure fig:cdc-one-temperature-or-many {fig=t2-03-one-temperature-or-many width=1}
Hai vật nguội đi trong cùng một không khí. Trong miếng thép mỏng, nhiệt ra đến bề mặt dễ dàng, và chỗ hẹp là không khí. Trong khối gỗ dày, chính bên trong là chỗ hẹp, và nhiệt độ khác nhau từ chỗ này sang chỗ kia. Do tính ra.
:::

Bạn lại hỏi nhiệt trở nào lớn hơn. Bên trong có khoảng $L/\lambda$, với $L$ tính từ giữa ra bề mặt. Không khí bên ngoài có $1/h$. Nếu bên trong chưa bằng một phần mười bên ngoài thì vật gần như chỉ có một nhiệt độ, và chỉ không khí quyết định. Khi ấy nó nguội đi như chiếc đồng hồ có một kim:
$$ T - T_\mathrm{air} = (T_0 - T_\mathrm{air})\,\mathrm e^{-t/\tau} , \qquad \tau = \frac{mc_p}{hA} . $$ {#eq:cdc-one-hand}

Nếu bên trong lớn hơn bên ngoài nhiều thì đồng hồ $L^2/2a$ quyết định, và gió chẳng giúp được gì. Nồi thịt hầm nguyên tảng không chín nhanh hơn nhờ lửa to hơn. Sách gọi tỉ số của hai nhiệt trở, $hL/\lambda$, là số Biot.

- Tấm thép dày 1 mm: $L/\lambda = 0{,}0005/16 = 3\times10^{-5}$ m² K/W so với $1/h = 0{,}1$. Nó có một nhiệt độ.
- Khối gỗ dày 10 cm: $0{,}05/0{,}15 = 0{,}33$ so với 0,1. Nó có nhiều nhiệt độ.

## Từ cái vòng trên bếp đến mọi chiếc đồng hồ {#sec:cdc-history}

::: figure fig:cdc-history-fourier {fig=t2-03-history-fourier width=1}
Cái vòng của Fourier, vẽ theo lời trong sách của ông. Người ta đốt nóng một vòng kim loại ở vài chỗ. Các nhiệt kế đặt cách đều nhau cho biết nhiệt đi quanh vòng thế nào.
:::

Năm 1807, Joseph Fourier là người đứng đầu một tỉnh ở Pháp, phải lo đường sá và đầm lầy. Tháng mười hai năm ấy, ông đọc một bài về nhiệt ở Paris. Ông đã viết ra cân bằng cho một lát mỏng, và giải nó bằng tổng của các đường hình sin. Uỷ ban xét bài có những nhà toán học lớn, và họ còn nghi ngờ. Bài ấy được giải thưởng của năm 1811, vậy mà các nghi ngờ vẫn còn. Cuốn sách của ông ra đời năm 1822 [@mactutorfourier1997].

Trong cuốn sách không chỉ có giấy và mực. Fourier đốt nóng một vòng kim loại ở vài chỗ rồi đọc các nhiệt kế đặt cách đều nhau trên đó [@fourier1878]. Lí thuyết nói số chỉ của các nhiệt kế cạnh nhau phải liên hệ với nhau thế nào, và ông kiểm tra được điều ấy mà không cần biết $\lambda$. Vậy định luật này ra đời từ một lát mỏng, một cái vòng và lòng kiên nhẫn. Năm 1855, Fick viết rằng muối trong nước cũng theo định luật ấy, và đó là câu chuyện của Chương 1.

::: check chk:how-long-until-it-is-warm
1. Một miếng phô mai dày 2 cm, một miếng khác dày 6 cm. Cả hai vừa ra khỏi tủ lạnh. Phần giữa của miếng dày cần thời gian lâu gấp mấy lần?
2. Hai vật liệu có cùng $\lambda$. Một vật liệu có $\rho c_p$ gấp đôi. Vật liệu nào ấm lên nhanh hơn, và nhanh gấp mấy lần?
3. Ở một ngôi làng, cái lạnh đóng băng của mùa đông vào sâu 1 m. Có người nói: "Vậy cái lạnh của một đêm vào sâu $1/365$ chừng ấy." Sai ở đâu, và thế nào mới đúng?
4. Một viên bi đồng 2 cm và một cục bột nhào 10 cm nguội đi trong không khí. Với vật nào thì bạn được dùng @eq:cdc-one-hand?
:::
