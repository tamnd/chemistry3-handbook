---
title: Cửa sổ giữ hơi ấm
source: content/M3-materials-chemistry/09-light-in-solids/06-a-window-that-keeps-heat.md
source_hash: 5dded92e
translator: agent:vi-2026-12
reviewed_by: ""
---
Cửa sổ có hai việc, và hai việc ấy kéo ngược nhau. Ban ngày nó phải cho ánh sáng vào. Mùa đông nó phải giữ hơi ấm ở trong. Với việc thứ nhất, thuỷ tinh gần như hoàn hảo. Với việc thứ hai, một tấm kính làm rất kém. Mục này dùng tất cả những gì chương đã có: các mặt, các electron tự do, và những lớp màng mỏng hơn một bước sóng.

## Tấm kính ấm phát ra gì {#sec:lum-warm-pane}

Mọi vật ấm đều phát sáng (@def:sky-thermal-radiation). Mặt trời làm điều đó ở 0,50 µm, ngay giữa vùng ánh sáng nhìn thấy. Một tấm kính ở 10 °C làm điều đó ở 10 µm, nơi không con mắt nào thấy gì (@eq:sky-top-in-micrometres). Một mặt đen ở 10 °C phát ra 364 W trên mỗi mét vuông. Như thế bằng một chiếc lò sưởi điện nhỏ. Đó không phải là mất mát, miễn là phía bên kia gửi lại cũng bằng ấy. Nhưng khi phía bên kia lạnh hơn, phần trở về ít hơn.

::: figure fig:lum-warm {fig=m3-09-warm-pane-sends-light width=1}
Bức xạ của mặt trời và của một tấm kính ở 10 °C theo bước sóng, cả hai được vẽ cao bằng nhau. Hai đường hầu như không gặp nhau. Thuỷ tinh trong suốt ở bên trái và đen ở bên phải.
:::

Ở 10 µm, kính cửa sổ không trong suốt. Tấm lưới silicon và oxygen dao động ở đó, và nó giữ hết ánh sáng trong vài phần nghìn milimét [@polyanskiy2024]. Với bức xạ nhiệt, tấm kính cửa sổ là một bức tường đen. Đây là tin tốt và cũng là tin xấu. Bức xạ nhiệt của căn phòng không bay ra ngoài xuyên qua kính. Nhưng kính nhận lấy nó, ấm lên, và phát ra bức xạ của chính mình.

::: definition def:lum-emissivity (Độ phát xạ) {concept=emissivity lean="none: định nghĩa bằng một tỉ số, không có gì để chứng minh"}
**Độ phát xạ** $\epsilon$ của một mặt là bức xạ nhiệt mà nó phát ra, chia cho phần mà một mặt đen ở cùng nhiệt độ phát ra. Nó nằm giữa 0 và 1. Mặt nào nhận phần $\epsilon$ của bức xạ chiếu vào nó thì cũng phát ra phần $\epsilon$. Với một chất rắn không cho gì đi qua, $\epsilon = 1 - R$.
:::

Vì sao nhận và phát phải bằng nhau? Hãy đặt hai mặt có cùng nhiệt độ đối diện nhau. Nếu một mặt nhận nhiều hơn phát, nó sẽ tự ấm lên, còn mặt kia lạnh đi. Điều đó không bao giờ xảy ra.

Kính cửa sổ trần có $\epsilon \approx 0{,}83$. Chúng tôi tính số này từ chiết suất đo được của nó trong vùng hồng ngoại [@polyanskiy2024], cho mọi hướng cộng lại. Một mặt bạc nhẵn có khoảng 0,01. Với bạc, ánh sáng 10 µm nằm xa bên kia mép gương, và gần như toàn bộ bị hắt lại.

## Hai đường đi qua khe {#sec:lum-gap}

Hai tấm kính với không khí đứng yên ở giữa thì tốt hơn một tấm. Trong T2, bạn đã tính một cửa sổ như thế bằng các nhiệt trở nối tiếp (@ex:cdc-window). Ở đó, một con số đại diện cho cả cái khe. Bây giờ ta mở nó ra. Nhiệt có hai đường để đi qua, và nó dùng cả hai cùng lúc.

*Qua không khí.* Một lớp không khí đứng yên dày $d$ cho $\lambda_\mathrm{th}/d$ đi qua, với mỗi mét vuông và mỗi kelvin. (T2 viết $\lambda$ cho độ dẫn nhiệt này. Ở đây $\lambda$ là bước sóng.) Với $\lambda_\mathrm{th} = 0{,}025$ W/(m K) và 16 mm, đó là 1,56 W/(m² K).

*Dưới dạng bức xạ.* Tấm ấm chiếu vào tấm lạnh, và tấm lạnh chiếu lại, ít hơn một chút. Với hai mặt có độ phát xạ $\epsilon_1$ và $\epsilon_2$ và chênh nhau ít về nhiệt độ, sự trao đổi là

$$h_\mathrm{r} = \frac{4\,\sigma_\mathrm{SB}\,\bar T^3}{\dfrac{1}{\epsilon_1} + \dfrac{1}{\epsilon_2} - 1}$$ {#eq:lum-gap-of-a-window}

Ở đây $\sigma_\mathrm{SB} = 5{,}670 \times 10^{-8}$ W/(m² K⁴), còn $\bar T$ là nhiệt độ trung bình của hai mặt, tính bằng kelvin. (Trong mục này, mọi chữ $T$ có chỉ số lại là nhiệt độ.) Dòng trên đến từ $T_1^4 - T_2^4$, vốn gần bằng $4\bar T^3(T_1 - T_2)$. Dòng dưới tính đến phần bức xạ chạy qua chạy lại giữa hai mặt, giống hệt ánh sáng trong chồng mặt của @eq:lum-stack. Bạn tự tìm ra nó trong @exr:lum-two-warm-faces.

Hãy nhìn dòng dưới. Nếu *một* trong hai độ phát xạ nhỏ, thì $1/\epsilon$ của nó lớn và quyết định cả tổng. Một mặt có lớp phủ là đủ.

::: figure fig:lum-gap {fig=m3-09-gap-between-panes width=1}
Hai tấm kính với 16 mm không khí đứng yên, bên trái để trần, bên phải có một lớp màng bạc. Bề rộng của mỗi mũi tên chỉ lượng nhiệt đi theo đường ấy, với cùng một độ chênh nhiệt độ.
:::

::: example ex:lum-window (Một cửa sổ, hai lần)
*Hai tấm kính, 16 mm không khí đứng yên, nhiệt độ trung bình 283 K. Hai mặt ngoài cùng nhau cản lại với 0,17 m² K/W. Bao nhiêu nhiệt đi qua 1,5 m² khi bên ngoài lạnh hơn 20 K, với kính trần và với một lớp màng có $\epsilon = 0{,}03$ trên một mặt ở trong khe?*

*Bức xạ, kính trần.* $4 \times 5{,}670 \times 10^{-8} \times 283^3 = 5{,}14$. Dòng dưới là $2/0{,}83 - 1 = 1{,}41$. Vậy $h_\mathrm{r} = 3{,}65$ W/(m² K). Như thế hơn gấp đôi phần mà không khí mang.

*Bức xạ, có màng.* Dòng dưới là $1/0{,}83 + 1/0{,}03 - 1 = 33{,}5$. Vậy $h_\mathrm{r} = 0{,}153$.

*Cửa sổ.* Hai đường đi thì cộng lại, rồi các nhiệt trở cộng lại. Kính trần: $1/(3{,}65 + 1{,}56) = 0{,}192$, cùng với 0,17 thì là 0,362 m² K/W. Nghịch đảo của nó là $U_\mathrm{w} = 2{,}8$ W/(m² K). Có màng: $1/(0{,}153 + 1{,}56) + 0{,}17 = 0{,}753$, và $U_\mathrm{w} = 1{,}3$.

*Nhiệt.* $2{,}76 \times 1{,}5 \times 20 = 83$ W, và $1{,}33 \times 1{,}5 \times 20 = 40$ W.

*Nhìn lại.* Lớp màng lấy đi một nửa phần mất. Phần còn lại đi qua không khí, và lớp màng không làm gì được với nó.
:::

Cửa sổ thật có đồng ý không? Một nhóm ở Zurich đo các cửa sổ cũ và mới khi chúng vẫn ở trong nhà. Một cửa sổ năm 1967, với khe 12 mm và không có màng, có 2,57 W/(m² K). Một cửa sổ năm 1995, có màng và khe 18 mm, có 1,16 [@mayrhofer2026]. Trong những cửa sổ mới như vậy, khe có thể chứa argon thay cho không khí. Nó mang ít nhiệt hơn, và với 0,017 W/(m K), cửa sổ của ta giảm từ 1,33 xuống 1,01.

## Lớp màng không nhìn thấy được {#sec:lum-silver}

Lớp màng có một công việc gồm hai nửa. Nó phải là gương ở 10 µm và trong suốt ở 0,5 µm. Bạc là gương ở cả hai chỗ. Làm cách nào cho nó trong suốt?

Trước hết, bằng cách làm nó mỏng. Một lớp 10 nm hắt lại 96 phần trăm bức xạ ở 10 µm. Với ánh sáng lục, nó cho 66 phần trăm đi qua. Nửa việc về nhiệt đã xong, còn nửa việc về ánh sáng thì chưa. Một cửa sổ giữ lại một phần ba ánh sáng ban ngày là hỏng việc thứ nhất của nó.

Thứ hai, bằng cách cho nó hàng xóm. Hãy đặt một lớp trong suốt có chiết suất lớn ở cả hai bên lớp bạc, dày khoảng 40 nm. Bây giờ ánh sáng bị hắt lại ở nhiều mặt, mặt này sát sau mặt kia. Các sóng trở lại gặp nhau, đỉnh trên hõm, và chúng triệt tiêu nhau. Cái gì không trở lại thì phải đi qua. Trong phép tính của chúng tôi, với những lớp nhẵn hoàn hảo có chiết suất 2,0 trên thuỷ tinh, 98 phần trăm ánh sáng lục đi qua. Ở 10 µm, chồng lớp ấy vẫn hắt lại 96 phần trăm. Vậy độ phát xạ của nó là khoảng 0,04.

| Bước sóng | Đi qua lớp bạc trần, 10 nm | Đi qua lớp bạc nằm giữa hai lớp |
| --- | ---: | ---: |
| 0,45 µm, xanh lam | 76 % | 97 % |
| 0,55 µm, lục | 66 % | 98 % |
| 0,65 µm, đỏ | 57 % | 96 % |
| 1,5 µm, hồng ngoại của mặt trời | 19 % | 28 % |
| 10 µm, nhiệt của căn phòng | 1 % | 1 % |

Bảng cho thấy kết quả chúng tôi tính cho những lớp màng lí tưởng. Các lớp phủ mua được trên thị trường đạt độ phát xạ dưới 0,05 [@vijayalakshmi2026]. Cửa sổ hai lớp kính có lớp màng như thế ở Zurich cho 75 phần trăm ánh sáng nhìn thấy đi qua, còn cửa sổ kính trần cho 83 [@mayrhofer2026].

Bạc thì mềm, và nó bị xỉn. Vì vậy lớp màng nằm trên một mặt ở *bên trong* khe, nơi không bàn tay và không giọt mưa nào chạm tới. Nằm trên mặt nào trong hai mặt bên trong thì cũng không khác gì cho phần mất vào mùa đông: @eq:lum-gap-of-a-window vẫn như cũ khi bạn đổi chỗ $\epsilon_1$ và $\epsilon_2$.

Vậy cửa sổ nào tốt nhất? Chưa thể hỏi như thế khi bạn chưa nói rõ công việc. Với một ngôi nhà lạnh ở phương bắc, nắng mùa đông là điều đáng mừng, và lớp màng nên cho hồng ngoại của nắng vào. Với một văn phòng ở thành phố nóng, nó nên chặn cả hồng ngoại của mặt trời ở ngoài. Hơn một nửa năng lượng của mặt trời đến dưới dạng ánh sáng mà ta không thấy, phần lớn là hồng ngoại. Vì vậy có thể hắt phần ấy lại mà vẫn giữ ánh sáng ban ngày. Cũng thứ bạc ấy làm được cả hai việc, với những lớp khác ở quanh nó.

::: check chk:lum-window
1. Vì sao lớp màng bạc không giúp gì với phần nhiệt đi qua không khí?
2. Cả hai mặt trong khe đều có một lớp màng $\epsilon = 0{,}03$. Bức xạ giảm từ 0,153 xuống 0,078 W/(m² K). Lớp màng thứ hai có đáng giá tiền của nó không?
3. Người ta hút hết khí trong khe, không còn chút không khí nào. Đường nào còn lại, và cửa sổ có một lớp màng đạt được bao nhiêu?
4. Vì sao nhìn vào kính bạn không thấy được là trên đó có một lớp màng? Bạn sẽ tìm nó ở đâu?
:::
