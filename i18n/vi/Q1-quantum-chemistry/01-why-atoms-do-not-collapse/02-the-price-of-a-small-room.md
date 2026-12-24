---
title: Giá của một căn phòng nhỏ
source: content/Q1-quantum-chemistry/01-why-atoms-do-not-collapse/02-the-price-of-a-small-room.md
source_hash: 51e89a51
translator: agent:vi-2026-12
reviewed_by: ""
---

Electron tạo ra vân sau hai khe, và bước sóng của nó là $h/p$. Toàn bộ điều mới chỉ có thế, và P1 đã có các thí nghiệm cho nó. Trong mục này ta hỏi: điều ấy đòi một cái giá bao nhiêu?

## Từ căn phòng đến năng lượng {#sec:col-room-to-energy}

Hãy nhốt một sóng vào một căn phòng. Sóng dài không vừa với phòng nhỏ, nên sóng phải ngắn. Sóng ngắn thì động lượng lớn. Động lượng lớn thì năng lượng chuyển động lớn. Cả chuỗi chỉ có vậy, và mỗi mắt xích là một dòng tính (@fig:col-shrinking-room).

::: figure fig:col-shrinking-room {fig=q1-01-wave-in-a-shrinking-room width=1}
Cùng một nửa sóng trong ba căn phòng khác cỡ. Phòng hẹp đi một nửa thì sóng ngắn đi một nửa, động lượng gấp đôi, và năng lượng chuyển động gấp bốn.
:::

Vậy "căn phòng" của electron ở gần hạt nhân rộng bao nhiêu? Trong nguyên tử không có tường. Ta cho khoảng cách là chừng $r$, về mọi phía. Một sóng đi đúng một vòng ở khoảng cách ấy dài $2\pi r$, và ta coi đó là sóng dài nhất còn vừa. Đây là một lựa chọn. Mục 5 xét những lựa chọn khác và xem chúng làm thay đổi điều gì.

Khi đó động lượng là $p = h/\lambda = h/(2\pi r)$. Cụm $h/(2\pi)$ gặp nhiều đến mức nó có kí hiệu riêng, $\hbar$, đọc là "h gạch". Vậy
$$ p \approx \frac{\hbar}{r}. $$ {#eq:col-room-momentum}

::: derivation der:col-room-costs (Căn phòng cỡ r tốn bao nhiêu) {lean="none: một ước lượng, không phải một mệnh đề có chứng minh"}
Năng lượng chuyển động là $\tfrac12 m_\mathrm{e}v^2$, và với $p = m_\mathrm{e}v$ thì nó bằng $p^2/(2m_\mathrm{e})$. Thay @eq:col-room-momentum vào:
$$ E_\mathrm{k} \approx \frac{\hbar^2}{2m_\mathrm{e}r^2} = \frac{\qty{38100}{eV.pm^2}}{r^2}. $$ {#eq:col-room-price}
Dấu $\approx$ là dấu nói thật. Cỡ của căn phòng, tức $r$, chỉ là một cách nói phỏng chừng, nên cái giá cũng phỏng chừng.
:::

::: example ex:col-prices (Năm căn phòng và giá của chúng)
Một electron phải trả bao nhiêu cho căn phòng 1000, 100, 50, 10 và 1 pm?

$38\,100/1000^2 = 0{,}038$ eV. Số này nhỉnh hơn một chút so với $k_\mathrm{B}T$ trong một phòng ấm, 0,026 eV, nên chẳng ai để ý. Căn phòng 100 pm có giá 3,8 eV, cỡ một liên kết hoá học. Căn phòng 50 pm đắt gấp bốn, 15 eV. Căn phòng 10 pm có giá 381 eV, bằng năng lượng một photon tia X mềm. Còn căn phòng 1 pm có giá 38 100 eV.
:::

Nhỏ đi mười lần thì đắt lên một trăm lần. @fig:col-square-law cho thấy điều này bằng một đường thẳng, còn trong @fig:col-squeeze-the-room, bạn có thể tự tay đẩy tường.

::: figure fig:col-square-law {fig=q1-01-cost-grows-as-the-square width=0.8}
Năng lượng chuyển động theo $1/r^2$. Các chấm là những căn phòng từ 200 đến 50 pm. Chúng nằm trên một đường thẳng đi qua gốc.
:::

::: figure fig:col-squeeze-the-room {fig=q1-01-squeeze-the-room width=1 interactive=squeeze-the-room}
Hãy kéo tường của căn phòng. Bước sóng, động lượng và năng lượng thay đổi theo. Phòng phải nhỏ đến đâu thì giá là 100 eV?
:::

## Làm sao ta biết? {#sec:col-how-do-we-know}

Tất cả những điều này dựa vào $\lambda = h/p$. Năm 1927, Davisson và Germer bắn electron chậm vào một tinh thể nickel (niken). Các hàng nguyên tử trên mặt tinh thể đóng vai các vạch của một cách tử. Với những hàng cách nhau một khoảng $d$, chùm mạnh đầu tiên có bước sóng $\lambda = d\sin\theta$, trong đó góc $\theta$ tính từ hướng quay ngược trở lại. Từ điện áp, bạn tính được động lượng. Vậy mỗi số đọc của họ là một lần thử công thức, với hai con số độc lập. @fig:col-evidence có đủ 16 số đọc trong một bảng của họ.

::: figure fig:col-evidence {fig=q1-01-diffraction-as-evidence width=0.8}
Mười sáu chùm mạnh từ mặt một tinh thể nickel [@davisson1927, Table II]. Trục ngang là bước sóng tính từ điện áp bằng $\lambda = h/p$. Trục đứng là bước sóng tính từ góc. Nếu công thức đúng, các chấm phải nằm trên đường thẳng.
:::

Mười lăm trong mười sáu chấm lệch khỏi đường thẳng không quá 3 phần trăm, và một chấm lệch 6 phần trăm. Trong đồ thị này không có con số tự do nào để người ta vặn cho đến khi khớp.

## Không ai đẩy cả {#sec:col-nobody-pushes}

Nghe chữ "giá", ta dễ hiểu sai. Có thể bạn hình dung trong căn phòng nhỏ có một bàn tay đẩy electron ra. Không có bàn tay nào cả. Trong nguyên tử hydrogen chỉ có một lực, là lực hút của hạt nhân, và ở đâu nó cũng hướng vào trong.

Hãy nghĩ đến cây đàn ghi-ta. Trượt một ngón tay dọc theo dây cho đoạn dây ngắn lại, và âm cao lên. Có phải ngón tay đã đẩy âm lên không? Ngón tay chỉ làm căn phòng nhỏ đi. Sợi dây trả lời bằng một âm cao hơn, vì sóng ngắn hơn thì rung nhanh hơn (@fig:col-no-hand).

::: figure fig:col-no-hand {fig=q1-01-no-hand-that-pushes width=1}
Một dây đàn ở ba chiều dài. Âm cao lên là do chiều dài, không phải do bị đẩy. Electron cũng trả lời như thế, bằng năng lượng thay cho âm.
:::

Vậy ta nói thế này. Một sóng bị ép vào phòng nhỏ thì có năng lượng chuyển động lớn. Phải có ai đó trả cho năng lượng ấy. Trong cái hộp có tường thì tường trả, vì phải đẩy tường vào. Trong nguyên tử thì lực hút của hạt nhân trả, mà nó chỉ có chừng ấy để chi. Chỉ có vậy, và mục sau biến điều này thành một con số.

## Cũng điều ấy, nhìn từ phía bên kia {#sec:col-spread-both-ways}

Có thể bạn thấy chỗ này chưa ổn. Một sóng chỉ có một bước sóng thì kéo dài mãi mãi, còn sóng trong phòng thì có chỗ hết. Làm sao nó có *một* bước sóng được?

Nói cho chặt thì không được. Hãy lấy một cái bướu hẹp, và hỏi phải cộng những sóng nào để dựng nên nó. F1 đã dựng một sóng vuông từ các sóng theo cách này (@sec:wav-square). Bạn cần nhiều sóng, cả dài lẫn ngắn, và ở ngoài cái bướu, chúng phải triệt tiêu nhau. Bướu càng hẹp thì càng cần nhiều bước sóng, nghĩa là càng nhiều động lượng (@fig:col-spread-both-ways). Đó là quy tắc Heisenberg mà P1 đã cho bạn (@eq:orb-uncertainty). Viết bằng $\hbar$, nó nói rằng $\Delta x\cdot\Delta p \ge \hbar/2$.

::: figure fig:col-spread-both-ways {fig=q1-01-spread-both-ways width=1}
Hai cái bướu, và phần của từng sóng cần để dựng chúng. Bướu hẹp cần một dải động lượng rộng. Hình được tính cho các đường cong hình chuông.
:::

Bảng giá của ta cũng nói điều ấy, chỉ là kém cẩn thận hơn. Chỗ Heisenberg viết "ít nhất là $\hbar/(2\Delta x)$", ta viết "chừng $\hbar/r$". Chương 3 nói lại điều này cho chính xác và chứng minh nó.

::: example ex:col-in-the-nucleus (Không electron nào sống trong hạt nhân)
Có một kiểu phóng xạ trong đó hạt nhân phát ra electron. Vậy trước đó chúng có ở trong hạt nhân không? Cho căn phòng rộng 1 fm, cỡ một proton.

*Động lượng.* $p = \hbar/r$. Nhân với $c$ để có một năng lượng: $\hbar c = 197$ MeV fm, nên $pc = 197$ MeV.

*Năng lượng.* Số này lớn hơn nhiều so với 0,511 MeV ứng với khối lượng của electron. Electron sẽ phải chạy gần bằng tốc độ ánh sáng, và khi ấy $p^2/(2m_\mathrm{e})$ là công thức sai. Năng lượng gần bằng chính $pc$, tức 197 MeV.

*Lực hút.* Một proton ở khoảng cách này cho $1440/0{,}001 = 1{,}44 \times 10^{6}$ eV, tức 1,44 MeV. Chưa được một phần trăm của cái giá.

Vậy electron không thể sống ở đó. Nó được tạo ra đúng lúc nó rời đi.
:::

Hãy để ý ví dụ này đã làm gì. Nó dùng cái giá ở một chỗ mà công thức cũ của năng lượng chuyển động không còn đúng, và nó nói rõ như thế. Trong nguyên tử hydrogen, ta ở xa chỗ rắc rối này, như Mục 4 sẽ cho thấy.

::: check chk:the-price-of-a-small-room
1. Một căn phòng được làm rộng gấp ba. Bước sóng, động lượng và năng lượng thay đổi thế nào?
2. Căn phòng nào có giá 13,6 eV?
3. Muon nặng gấp 207 lần electron. Với cùng căn phòng, nó trả bao nhiêu?
4. @fig:col-check-double vẽ giá của căn phòng cho một electron và thêm ba đường cong nữa. Đường nào ứng với căn phòng rộng gấp đôi, tức là với $2r$ thay cho $r$?
:::

::: figure fig:col-check-double {fig=q1-01-check-double-the-room width=0.8}
Dùng cho câu 4 của phần tự kiểm tra. Đường đen là @eq:col-room-price. Trong ba đường A, B và C, đường nào là giá của căn phòng cỡ $2r$?
:::

Giờ bạn đã biết một căn phòng nhỏ đắt đến đâu. Mỗi bước đi vào, hạt nhân trả được một ít. Bên nào cạn túi trước?
