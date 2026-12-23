---
title: Một sóng trong căn phòng nhỏ
source: content/P1-general-chemistry-the-structure-of-matter/06-an-electron-is-not-a-planet/02-a-wave-in-a-small-room.md
source_hash: 890a8c7c
translator: agent:vi-2026-12
reviewed_by: ""
---

Sóng ngoài khơi có thể dài bao nhiêu cũng được. Buộc nó ở hai đầu thì nó mất sự tự do ấy. Bạn có thể nghe thấy điều này trên một cây đàn ghi-ta.

## Chỉ vài sóng là vừa {#sec:orb-only-some-waves-fit}

Hãy gảy một dây đàn ở giữa và nhìn thật kĩ. Hai đầu dây không nhúc nhích được, vì chúng bị buộc chặt. Ở khoảng giữa, dây phồng lên thành một bụng, và bạn nghe âm trầm nhất của nó. Bây giờ chạm một ngón tay vào giữa dây trong lúc dây đang kêu. Cái bụng tách thành hai nửa, nửa này đi lên khi nửa kia đi xuống, và âm nhảy lên cao hơn. @fig:orb-string-modes cho thấy một dây có chiều dài $L$ làm được những gì.

::: figure fig:orb-string-modes {fig=p1-06-string-modes width=0.85}
Sợi dây ở hai vị trí ngoài cùng, và ở các vị trí xen giữa. Nó có thể rung với một nửa sóng, với hai hoặc với ba nửa sóng. Một sóng tới tường mà vẫn đang rung mạnh thì không tồn tại được.
:::

Giữa hai bức tường phải có một số nguyên lần nửa bước sóng. Ta gọi số ấy là $j$. Vậy bước sóng là $2L$, hoặc một nửa của nó, hoặc một phần ba của nó, và không có gì ở giữa:
$$ \lambda = \frac{2L}{j}, \qquad j = 1, 2, 3, \ldots $$ {#eq:orb-half-waves}

Ta không cần định luật nào cho việc này, chỉ cần hai đầu dây bị buộc. Thế mà các số nguyên hiện ra. Đó chính là điều de Broglie nghĩ tới. Cái thang mức năng lượng trong Chương 5 có các số nguyên, và không ai nói được chúng từ đâu ra. Một sóng bị buộc hai đầu thì tự nhiên đã có chúng.

Vậy hãy đặt một electron vào căn phòng có hai bức tường cứng, nơi nó không ra được. Sóng của nó phải bằng không ở cả hai bức tường. Mỗi sóng vừa với phòng có một bước sóng, mà bước sóng thì ứng với một tốc độ. Tốc độ lại ứng với một năng lượng. Hãy đi hết chuỗi này một lần. Từ @eq:orb-de-broglie và @eq:orb-half-waves ta có $m_\mathrm{e}v = h/\lambda = jh/(2L)$. Năng lượng chuyển động là $\tfrac{1}{2}m_\mathrm{e}v^2$, cũng chính là $(m_\mathrm{e}v)^2/(2m_\mathrm{e})$.

::: model mod:orb-box (Một electron trong căn phòng) {lean="none: một mô hình có tường cứng, không phải một mệnh đề để chứng minh"}
- Electron chuyển động được trên một đoạn thẳng có chiều dài $L$, giữa hai bức tường mà nó không vượt qua được.
- Giữa hai bức tường không có gì kéo nó.
- Sóng của nó có $j$ nửa bước sóng trong phòng, với $j = 1, 2, 3, \ldots$

Khi đó năng lượng của nó là
$$ E_j = \frac{j^2 h^2}{8 m_\mathrm{e} L^2}. $$ {#eq:orb-box}
:::

::: example ex:orb-one-nanometre (Căn phòng một nanômét)
Một nanômét dài chừng bằng một mạch tám nguyên tử carbon. Năng lượng thấp nhất trong đó là
$$ E_1 = \frac{\const[6]{h}^2}{8 \times \const[6]{m_e} \times (\qty{1.00}{nm})^2} = \qty{0.376}{eV}. $$
Với hai nửa sóng, năng lượng lớn gấp bốn lần, tức 1,50 eV. Bước nhảy từ mức thứ nhất lên mức thứ hai tốn 1,13 eV. Quy tắc của @sec:lin-one-straight-line đổi nó ra ánh sáng: $1240/1{,}13 = 1100$ nm. Đó là hồng ngoại.
:::

@fig:orb-box-levels vẽ mỗi sóng trên mức của nó. Nhiều nửa sóng hơn thì sóng ngắn hơn, và sóng ngắn hơn thì năng lượng lớn hơn. Các con số đi theo dãy 1, 4, 9, 16. Vậy càng lên cao, các nấc của cái thang này càng *dài ra*. Ở nguyên tử hydrogen, chúng ngắn dần. Căn phòng ở đó không phải một cái hộp có tường cứng, và electron đứng càng cao thì phòng càng rộng. Nhưng lí do khiến có các nấc thì vẫn là một.

::: figure fig:orb-box-levels {fig=p1-06-box-levels width=0.85}
Căn phòng 1 nm. Mỗi sóng được vẽ trên vạch của mức ứng với nó. Không mức nào nằm ở số không.
:::

## Phòng nhỏ hơn thì tốn hơn {#sec:orb-smaller-room}

Hãy xem $L$ đứng ở đâu trong @eq:orb-box. Nó nằm dưới gạch phân số và được bình phương. Thu căn phòng lại còn một nửa thì mức nào cũng cao lên gấp bốn. Trong @fig:orb-smaller-room-costs-more, bạn có thể tự tay đẩy hai bức tường lại gần nhau.

::: figure fig:orb-smaller-room-costs-more {fig=p1-06-smaller-room-costs-more width=0.85 interactive=smaller-room-costs-more}
Ba căn phòng trên cùng một thang năng lượng. Mũi tên là bước nhảy từ mức thứ nhất lên mức thứ hai. Ánh sáng ứng với nó có bước sóng 4400 nm, 1100 nm và 270 nm.
:::

Thiên nhiên có những căn phòng kiểu này, và có lẽ bạn đã từng mặc chúng trên người. Nhiều thuốc nhuộm có một mạch nguyên tử carbon mà trên đó một số electron chạy được từ đầu này sang đầu kia. Năm 1949, Hans Kuhn coi một mạch như thế là một cái hộp. @fig:orb-dye-colour-from-a-box làm việc ấy với bốn thuốc nhuộm chỉ khác nhau ở chiều dài của mạch [@lakehead2013, Table 7.1].

Mỗi mức nhận hai electron, vì một lí do sẽ gặp ở @sec:orb-two-in-one. Với 6 electron thì các mức 1, 2 và 3 đã đầy. Bước nhảy nhỏ nhất đi từ mức 3 lên mức 4, và thuốc nhuộm hấp thụ đúng ánh sáng ứng với bước nhảy này. Mỗi lần mạch dài thêm một nấc, có thêm hai electron và hai liên kết. Căn phòng rộng ra, và các mức xích lại gần nhau.

::: figure fig:orb-dye-colour-from-a-box {fig=p1-06-dye-colour-from-a-box width=1}
Mỗi mạch carbon đi từ một nguyên tử nitrogen đến một nguyên tử nitrogen khác. Hình bỏ đi các vòng ở hai đầu. Căn phòng gồm cả mạch, cộng thêm một liên kết ở mỗi đầu, mỗi liên kết tính là 139 pm. Vòng tròn rỗng: ánh sáng ứng với bước nhảy nhỏ nhất, tính ra. Chấm đặc: ánh sáng mà thuốc nhuộm hấp thụ mạnh nhất, đo được, tô đúng màu của nó. Chấm cuối cùng nằm ở rìa của vùng mà mắt nhìn thấy được.
:::

Kết quả này tốt đến đâu? Cái hộp nói rằng thuốc nhuộm đầu tiên không có màu, vì 328 nm là tử ngoại. Thật ra nó hấp thụ ánh sáng tím. Cả bốn bước sóng tính ra đều quá ngắn, thiếu từ 52 đến 104 nm. Nhưng thứ tự thì đúng, và độ lớn của mỗi nấc cũng đúng, chừng 100 nm cho mỗi lần mạch dài thêm. Với một mô hình không biết gì về thuốc nhuộm ngoài chiều dài của nó, đó là một kết quả tốt. Tường của một phân tử thật thì mềm, và các electron đẩy nhau. Mô hình bỏ qua cả hai điều ấy.

## Vì sao electron không rơi vào {#sec:orb-why-no-collapse}

Bây giờ bạn trả được một món nợ đã để từ hai chương trước. Hạt nhân hút electron. Cái gì giữ cho nó khỏi rơi vào?

Giả sử nó rơi vào thật. Electron ở sát hạt nhân là electron ở trong một căn phòng nhỏ, mà phòng nhỏ thì tốn năng lượng. Hãy xem bên nào thắng. Năng lượng của lực hút là năng lượng trong @mod:lin-bohr, và nó âm. Ở khoảng cách $r$, nó bằng $-1440/r$ eV, với $r$ tính bằng picômét. Để tính cái giá phải trả, ta cần bước sóng. Hãy lấy bước sóng bằng một vòng quanh hạt nhân, $2\pi r$. Khi đó, chuỗi tính toán như trước cho $38\,100/r^2$ eV.

<!-- chb:allow U008 27.2 eV is the pull at 53 pm, computed here -->
Hãy đi từ 106 pm vào còn một nửa, tức 53 pm. Lực hút mạnh gấp đôi, năng lượng của nó đi từ $-13{,}6$ xuống $-27{,}2$ eV. Cái giá lớn gấp bốn, từ 3,4 lên 13,6 eV. Tổng giảm, từ $-10{,}2$ xuống $-13{,}6$ eV, nên bước này có lợi. Giờ đi tiếp vào đến 20 pm. Lực hút cho $-72$ eV, còn cái giá là 95 eV. Tổng lớn hơn không. @fig:orb-why-no-collapse vẽ cả đường cong.

::: figure fig:orb-why-no-collapse {fig=p1-06-why-no-collapse width=0.85}
Ở xa, lực hút thắng; ở gần, cái giá của căn phòng nhỏ thắng. Tổng có điểm thấp nhất ở 53 pm, bằng $-13{,}6$ eV.
:::

Có một điểm thấp nhất. *Electron không rơi vào, vì căn phòng nhỏ ở sát hạt nhân đòi một cái giá lớn hơn số mà lực hút trả được.* Không cần bức tường nào, cũng không cần chạy vòng tròn. Đó là lí do khiến nguyên tử có kích thước.

::: remark
**Bao nhiêu phần trong đó là may mắn?** Điểm thấp nhất nằm đúng ở bán kính $a_0$ của vòng tròn thứ nhất của Bohr, và năng lượng ở đó đúng là năng lượng của nguyên tử hydrogen. Nó khớp đẹp như thế là do ta đã chọn $2\pi r$. Nếu chọn $4r$ thì điểm thấp nhất nằm ở 131 pm và $-5{,}5$ eV. Điều không phụ thuộc vào cách chọn là hình dạng của đường cong. Cái giá đi theo một chia cho $r^2$, còn lực hút đi theo một chia cho $r$. Vậy ở sát hạt nhân, cái giá luôn thắng. Lí thuyết đầy đủ là phương trình Schrödinger năm 1926. Nó cho $-13{,}6$ eV mà không cần chọn gì cả, và tập Q1 giải phương trình ấy.
:::

## Nó không thể nằm yên {#sec:orb-cannot-lie-still}

Hãy nhìn lại mức thấp nhất của cái hộp. Nó không nằm ở số không. Electron có thể cho nốt chút năng lượng cuối cùng ấy rồi nằm yên không?

Không. Nằm yên thì nó không có tốc độ. Theo công thức của de Broglie, khi ấy sóng của nó dài vô tận, và sóng như thế không vừa với căn phòng nào. Vậy mọi vật bị nhốt lại đều phải chuyển động, kể cả ở nhiệt độ thấp nhất. Phía sau điều này là một quy tắc do Werner Heisenberg tìm ra năm 1927. *Vị trí của một vật càng được xác định chính xác thì tốc độ của nó càng không thể xác định chính xác.* Gọi độ trải của vị trí là $\Delta r$ và độ trải của tốc độ là $\Delta v$. Khi đó
$$ \Delta r \cdot \Delta v \ge \frac{h}{4\pi m}. $$ {#eq:orb-uncertainty}

::: example ex:orb-room (Biết vị trí đến 100 picômét)
Một electron thuộc về một nguyên tử, nên bạn biết nó ở đâu, sai chừng 100 pm. Độ trải của tốc độ của nó ít nhất là
$$ \Delta v = \frac{\const[4]{h}}{4\pi \times \const[4]{m_e} \times \qty{100}{pm}} = \qty{5.8e5}{m/s}. $$
Tức là 580 km trong một giây. Với một quả bóng 100 g trong căn phòng cùng cỡ, con số là $5\times10^{-24}$ m/s. Trong suốt tuổi của vũ trụ, quả bóng ấy không đi được một quãng bằng bề dày sợi tóc.
:::

Đây không phải lời than phiền về dụng cụ của chúng ta. Max Born, người cùng xây dựng lí thuyết với Heisenberg, nói thế này: một hạt cát ở mỗi thời điểm có một vị trí và một tốc độ. Electron thì không có cả hai [@born1954, pp. 262 to 263]. Đường đi là một danh sách các vị trí kèm theo thời điểm mà vật có mặt ở đó, và ở mỗi điểm trên nó, vật có một vị trí và một tốc độ. Vậy electron trong nguyên tử không có đường đi nào vẽ ra được.

Thế thì ta vẽ được gì? Các chấm.

::: check chk:a-wave-in-a-small-room
1. Một dây đàn dài 60 cm. Nó có thể có những bước sóng nào? Hãy cho ba bước sóng dài nhất.
2. Bạn làm căn phòng của một electron dài gấp ba. Năng lượng thấp nhất của nó thay đổi thế nào?
3. Vì sao không mức nào của cái hộp nằm ở số không?
4. Một electron ở cách hạt nhân hydrogen 10 pm. Hãy tính năng lượng của lực hút và cái giá bằng hai quy tắc của mục này. Tổng ấy sẽ đẩy nó về phía nào?
5. Một người bạn nói: "Electron không rơi vào vì nó nhanh đến mức lần nào cũng trượt khỏi hạt nhân." Bạn sẽ hỏi lại bạn ấy điều gì?
:::
