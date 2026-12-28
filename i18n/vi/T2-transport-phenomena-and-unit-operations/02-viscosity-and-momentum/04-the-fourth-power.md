---
title: Luỹ thừa bậc bốn
source: content/T2-transport-phenomena-and-unit-operations/02-viscosity-and-momentum/04-the-fourth-power.md
source_hash: 2c723fd3
translator: agent:vi-2026-12
reviewed_by: ""
---

Nước đến vòi nhà bạn qua một cái ống. Máu đi qua các mạch, và dầu đi qua đường ống xuyên cả một nước. Bao nhiêu chảy qua được, và một chỗ hẹp làm mất bao nhiêu?

## Các vành trong ống {#sec:vsc-rings}

Trong ống, các lớp không phẳng. Chúng là ống trong ống, như chiếc kính viễn vọng mà bạn kéo dài ra. Ống ngoài cùng bám vào thành. Ống ở giữa nhanh nhất.

::: figure fig:vsc-pipe-ring {fig=t2-02-pipe-ring width=1}
Hãy cắt ra một lõi chất lỏng quanh trục, bán kính $r$. Áp suất đẩy vào hai đầu, còn chất lỏng chung quanh giữ nó lại dọc theo mặt bên. Trong dòng chảy dừng, hai thứ ấy bằng nhau.
:::

Ở đây, lát mỏng là một cái lõi quanh trục, có bán kính $r$ và dài $L$ như ống (@fig:vsc-pipe-ring). Áp suất ở đầu vào cao hơn ở đầu ra một lượng $\Delta p$. Nó đẩy với lực $\pi r^2\,\Delta p$. Lực cản lên mặt bên của lõi là $2\pi rL\,\tau_\mathrm{s}$. Dòng chảy ở trạng thái dừng, nên hai lực bằng nhau:
$$ \tau_\mathrm{s} = \frac{\Delta p}{2L}\,r . $$ {#eq:vsc-pipe-stress}

Mật độ dòng động lượng bằng không ở trục và tăng đều theo đường thẳng cho đến thành ống. Bạn đã gặp điều này ở cái màng, nơi nó tăng theo trọng lượng. Từ đây trở đi, cách làm vẫn thế.

::: theorem thm:vsc-pipe (Hagen và Poiseuille) {lean="none: một kết quả về một mô hình chất lỏng; phần suy ra ở ngay dưới"}
Dòng chảy êm ở trạng thái dừng, qua ống tròn bán kính $R$ và dài $L$, có tốc độ
$$ u(r) = \frac{\Delta p}{4\eta L}\,(R^2 - r^2) , $$ {#eq:vsc-pipe-profile}
và thể tích chảy qua trong một giây là
$$ \dot V = \frac{\pi R^4}{8\eta}\,\frac{\Delta p}{L} . $$ {#eq:vsc-pipe-flow}
Tốc độ trung bình bằng một nửa tốc độ lớn nhất.
:::

::: derivation der:vsc-pipe (Hai phép tích phân ngang qua ống) {lean="none: một cân bằng trên lớp mỏng và hai phép tích phân"}
1. Định luật Newton cho $\mathrm{d}u/\mathrm{d}r = -\Delta p\,r/(2\eta L)$.
2. Lấy tích phân, với $u = 0$ ở thành $r = R$. Ta được @eq:vsc-pipe-profile.
3. Vành nằm giữa $r$ và $r + \mathrm{d}r$ có diện tích $2\pi r\,\mathrm{d}r$. Mỗi giây có $u(r)\,2\pi r\,\mathrm{d}r$ chảy qua đó.
4. Cộng tất cả các vành: $\displaystyle\int_0^R (R^2 - r^2)\,2\pi r\,\mathrm{d}r = \frac{\pi R^4}{2}$. Nhân với $\Delta p/(4\eta L)$ thì được @eq:vsc-pipe-flow.
5. Tốc độ trung bình là $\dot V/(\pi R^2) = \Delta p\,R^2/(8\eta L)$. Tốc độ ở trục là $\Delta p\,R^2/(4\eta L)$, lớn gấp đôi.
:::

::: figure fig:vsc-pipe-profile {fig=t2-02-pipe-profile width=1}
Tốc độ ngang qua một ống bán kính 1 mm, khi mỗi giây có 1 mL nước chảy qua. Trung bình bằng một nửa tốc độ ở trục. Do tính ra.
:::

Vì sao lại là bậc *bốn*? Hãy đếm xem nó từ đâu ra. Ống rộng gấp đôi có diện tích gấp bốn, và thế là có hai bậc. Trong ống rộng, chỗ giữa còn ở xa thành ống hơn, mà chính thành ống giữ chất lỏng lại, nên chất lỏng ở đó nhanh gấp bốn. Thế là có hai bậc nữa.

## Rộng bằng một nửa {#sec:vsc-half-the-width}

Bây giờ đến phần dự đoán. Đường kính bằng một nửa thì bán kính cũng bằng một nửa. $(1/2)^4$ là một phần mười sáu. Vậy câu trả lời đúng là *một phần mười sáu*.

::: figure fig:vsc-check-predict-pipe {fig=t2-02-check-predict-pipe width=1}
Chia đôi bán kính thì dòng chảy bị chia đôi bốn lần. Hai lần là do diện tích, và hai lần là do tốc độ.
:::

::: example ex:vsc-pipe (Ống hẹp thì tốn bao nhiêu?)
*Câu hỏi.* Mỗi giây có 1 mL nước chảy qua một đoạn ống dài 10 cm, bán kính 1,0 mm. Cần áp suất bao nhiêu?
$$ \Delta p = \frac{8\eta L\dot V}{\pi R^4} = \frac{8\times\qty{0.0010}{}\times\qty{0.10}{}\times\qty{1.0e-6}{}}{\pi\times(\qty{1.0e-3}{})^4}\ \text{Pa} = \qty{255}{Pa} . $$
Đó là áp suất dưới 2,6 cm nước. Với bán kính 0,50 mm, vẫn dòng ấy cần áp suất gấp mười sáu lần, 4,1 kPa. Còn với 0,90 mm, chỉ nhỏ đi một phần mười, nó cần gấp 1,52 lần.

*Nhìn lại.* Một lớp cặn vôi dày một phần mười milimét thì khó mà thấy được. Nhưng máy bơm thấy ngay: phải thêm một nửa áp suất nữa.
:::

::: figure fig:vsc-fourth-power {fig=t2-02-vsc-fourth-power width=1 interactive=vsc-fourth-power}
Dòng chảy qua ống theo bán kính, với cùng một áp suất. Bán kính bớt đi một phần mười thì chỉ còn hai phần ba lượng nước. Trên màn hình, một thanh trượt đổi bán kính, và các cốc cho thấy dòng chảy.
:::

Nếu chỉ một đoạn ngắn bị hẹp thì sao? Cùng một dòng phải đi qua mọi đoạn, hết đoạn này đến đoạn kia. Đoạn nào cũng lấy một phần áp suất, và đoạn hẹp lấy phần lớn nhất (@fig:vsc-narrow-place).

::: figure fig:vsc-narrow-place {fig=t2-02-narrow-place width=1}
Một ống có một phần mười độ dài bị thắt còn một nửa bề rộng, và áp suất dọc theo ống. Đoạn hẹp ấy lấy mất 64 % toàn bộ áp suất.
:::

::: example ex:vsc-narrow-place (Một phần mười bị hẹp)
*Câu hỏi.* Trên một phần mười độ dài, ống chỉ rộng bằng một nửa. Với cùng áp suất, dòng chảy còn lại bao nhiêu? Hãy cho trở lực của một phần mười ống rộng là 1. Chín phần rộng có 9, còn phần hẹp có 16. Cộng lại là 25 thay cho 10. Vậy dòng chảy giảm xuống còn $10/25 = 40$ %, và phần hẹp lấy $16/25 = 64$ % áp suất.

*Nhìn lại.* Khi có gì đó chảy quá yếu, trước hết hãy tìm chỗ hẹp nhất. Ở đây, tất cả các chỗ khác gộp lại cũng không bằng một chỗ ấy.
:::

::: figure fig:vsc-sixteen-thin-for-one {fig=t2-02-sixteen-thin-for-one width=1}
Mười sáu ống rộng bằng một nửa cho chảy qua nhiều bằng một ống rộng đủ cỡ. Cộng lại, chúng có diện tích gấp bốn và mặt thành gấp tám.
:::

Thiên nhiên có cả hai cách. Cây không có một ống rộng mà có hàng nghìn ống nhỏ nằm cạnh nhau. Nó mất đi nhiều dòng chảy, nhưng được một điều khác: khi bọt khí làm tắc một ống, các ống còn lại vẫn làm việc.

## Hai người và nhiều ống thuỷ tinh {#sec:vsc-poiseuille-story}

::: figure fig:vsc-history-poiseuille {fig=t2-02-history-poiseuille width=1}
Hai người tìm ra cùng một định luật vào cùng một thời gian. Hagen xây các công trình nước và dùng ống đồng thau. Poiseuille nghiên cứu máu và nghĩ đến những mạch máu mảnh.
:::

Gotthilf Hagen xây cảng, đắp đê và dạy học ở Berlin. Năm 1839, ông cho nước chảy qua các ống đồng thau và so sánh áp suất ở những bề rộng khác nhau. Các số đo của ông cho số mũ 4,12. Ông viết rằng con số thật có lẽ là 4, vì các ống của ông chưa được đo đủ tốt để nói hơn thế [@wikipediahagen2026]. Viết được câu ấy là can đảm. Bề rộng sai 1 % thì dòng chảy sai 4 %.

Jean Poiseuille ở Paris là nhà vật lí và nhà sinh lí học. Ông muốn biết máu đi qua những mạch mảnh nhất bằng cách nào, và ông tự mình tìm ra cùng định luật ấy, qua các thí nghiệm từ năm 1838. Ông công bố vào năm 1840 và 1846 [@wikipediapoiseuille2026]. Cách suy ra bằng các vành đến sau, khi những người khác nghĩ ra rằng chất lỏng bám vào thành. Chúng tôi đọc câu chuyện này trong hai bài viết phổ thông. Chúng tôi chưa mở các bài báo cũ.

## Êm hay rối? {#sec:vsc-reynolds}

Mọi công thức của mục này đều cần các lớp trượt lên nhau có trật tự.

::: definition def:vsc-laminar (Chảy tầng) {lean="none: một định nghĩa"}
**Chảy tầng** là dòng chảy thành các lớp êm, không trộn vào nhau. Chỉ có từng phân tử đổi từ lớp này sang lớp kia.
:::

::: figure fig:vsc-ring-of-dye {fig=t2-02-ring-of-dye width=1}
Điều Osborne Reynolds nhìn thấy năm 1883. Một sợi nước màu chạy dọc ống thuỷ tinh. Khi nước chậm, nó vẫn là một sợi. Khi nước nhanh, đến một chỗ nào đó nó vỡ ra và tràn đầy ống. Vẽ theo lời kể.
:::

Năm 1883, Osborne Reynolds cho thấy điều đó bằng một sợi nước nhuộm màu trong ống thuỷ tinh. Khi nước chậm, sợi màu đi thẳng suốt cả ống. Khi ông mở van rộng hơn, đến một chỗ nào đó sợi vỡ ra và nhuộm màu toàn bộ nước phía sau [@wikipediareynolds2026]. Khi ấy luỹ thừa bậc bốn không còn đúng nữa, vì động lượng do cả những khối chất lỏng mang đi chứ không phải do từng phân tử.

> **Một con số cho biết là loại nào.** Hãy so xem dòng chảy mang động lượng đi dọc nhanh đến đâu, và các phân tử mang nó đi ngang nhanh đến đâu. *Số Reynolds* là $\mathrm{Re} = \rho\,\bar u\,d/\eta$, với $d$ là đường kính ống. Dưới khoảng 2300 thì dòng chảy trong ống dài là êm [@wikipediareynoldsnumber2026]. Chương 5 nói kĩ về con số này và họ hàng của nó. Ở đây nó chỉ trả lời câu hỏi "tôi có được dùng công thức này không?"

Hãy thử với ví dụ ở trên. Tốc độ trung bình của 1 mL/s trong ống bán kính 1 mm là 0,32 m/s, nên $\mathrm{Re} = 998\times0{,}32\times0{,}0020/0{,}0010 = 640$. Công thức đúng. Với ống nước trong nhà, 0,8 m/s và 25 mm, con số là 20 000, và công thức sai. Với ống ấy, bạn cần Chương 6. Còn màng nước 1 mm ở @sec:vsc-film-profile sẽ có 3300, nếu đặt bề dày vào chỗ của đường kính. Nó không êm.

::: check chk:the-fourth-power
1. Áp suất lên ống tăng gấp đôi, và ống dài gấp đôi. Dòng chảy thay đổi thế nào?
2. Một ống có bán kính lớn hơn ống kia 20 %. Dòng chảy của nó lớn hơn bao nhiêu lần?
3. Trong @fig:vsc-ring-of-dye, người ta lại cho nước chảy chậm đi. Theo bạn, sợi màu sẽ ra sao?
4. Si-rô 58,5 mPa s chảy với 0,10 m/s qua ống 10 mm. Dòng chảy có êm không?
:::
