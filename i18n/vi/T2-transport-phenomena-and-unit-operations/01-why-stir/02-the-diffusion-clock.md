---
title: Đồng hồ khuếch tán
source: content/T2-transport-phenomena-and-unit-operations/01-why-stir/02-the-diffusion-clock.md
source_hash: 30ef6d54
translator: agent:vi-2026-12
reviewed_by: ""
---

Bước là chuyện của người đi. Còn bạn thì có đồng hồ và cây thước. Vậy ta hãy đổi số bước ra giây.

## Từ bước sang giây {#sec:stw-from-steps}

Giả sử một bước dài $\ell$ mất thời gian $t_1$. Trong thời gian $t$ có $N = t/t_1$ bước. Đặt vào @eq:stw-mean-square:
$$ \langle x^2\rangle = N\ell^2 = \frac{\ell^2}{t_1}\,t . $$

Trung bình của các bình phương tăng đều theo thời gian. Mọi điều về người đi gói trong một con số, $\ell^2/t_1$. Không ai cần biết riêng độ dài của bước và thời gian của nó. Theo một thói quen cũ, một nửa con số ấy có tên riêng.

::: definition def:stw-diffusion-coefficient (Hệ số khuếch tán) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Hệ số khuếch tán** $D$ của một đám đông cho biết trung bình của các bình phương tăng nhanh đến đâu theo một hướng:
$$ \langle x^2\rangle = 2Dt , \qquad D = \frac{\ell^2}{2t_1} \text{ cho chuyến đi dọc một đường thẳng}. $$ {#eq:stw-two-d-t}
Đơn vị của nó là $\mathrm{m^2/s}$.
:::

Đơn vị là mét vuông trên giây. Đừng hiểu đó là một diện tích đang lớn lên ở đâu đó. Nó nói rằng *bình phương* của quãng đường mới là thứ tăng cùng nhịp với thời gian. Còn từ [[diffusion>|sự khuếch tán]] có nghĩa là các chất toả ra bằng những chuyến đi như thế, không có gió và không có dòng chảy.

Đây là hai con số ta dùng trong phần lớn chương này. Với đường trong nước ở 25 °C, $D = 5{,}2\times10^{-10}$ m²/s [@bionumbers2026]. Với hơi nước trong không khí ở 25 °C, $D = 2{,}5\times10^{-5}$ m²/s [@marreromason1972]. Hơi nước nhanh hơn gần 50 000 lần. @sec:stw-gas cho biết vì sao.

## Một công thức cho mọi quãng đường {#sec:stw-clock}

Bây giờ lật ngược câu hỏi. Sau bao lâu thì khoảng cách điển hình bằng một độ dài $L$ cho trước? Hãy đặt $2Dt = L^2$.

::: law law:stw-clock (Đồng hồ khuếch tán) {lean="none: là định nghĩa của D, giải ra thời gian"}
Trong thời gian
$$ t_L = \frac{L^2}{2D} $$ {#eq:stw-clock}
một đám đông toả ra đến mức trung bình của các bình phương quãng đường theo một hướng bằng $L^2$.
:::

Đây là một số trung bình, không phải giờ đến nơi. Ở thời điểm $t_L$, khoảng một phần ba đám đông đã ở xa hơn $L$, về bên này hoặc bên kia. Một số ít đã đến đó từ lâu. Vậy số của đồng hồ này có thể lớn hay nhỏ hơn thời gian thật hai ba lần, và ta chỉ dùng nó ở mức chính xác ấy. Nó cho bạn biết phải đợi một giây, một tuần hay một thế kỉ.

::: example ex:stw-table-of-ways (Đường ăn đi qua một milimét)
*Câu hỏi.* Đường ăn cần bao lâu để đi 1 mm trong nước đứng yên?
$$ t_L = \frac{(\qty{0.0010}{m})^2}{2\times\qty{5.2e-10}{m^2/s}} = \qty{960}{s} , $$
tức là 16 phút. Với 1 cm, quãng đường dài gấp mười, nên thời gian dài gấp một trăm: 27 giờ. Với 10 cm là 111 ngày.

*Nhìn lại.* Bề dày một đồng xu là vài phút. Bề ngang một ngón tay là một ngày. Bề ngang một bàn tay là cả một mùa. Hãy thuộc ba điều ấy, và bạn đánh giá được hầu hết các chất lỏng.
:::

::: figure fig:stw-clock-slider {fig=t2-01-clock-slider width=1 interactive=stw-clock}
Đồng hồ cho đường trong nước. Thang quãng đường đi từ một micrômét đến một mét, còn thời gian đi từ một mili giây đến ba mươi năm. Trên màn hình, một thanh trượt thay đổi quãng đường.
:::

Trong bếp thì chiều ngược lại có ích hơn: *trong một ngày nó đi được bao xa?* Hãy giải $x^2 = 2Dt$ để tìm quãng đường, với 86 400 giây. Với đường thì được
$$ \sqrt{2\times\qty{5.2e-10}{m^2/s}\times\qty{86400}{s}} = \qty{0.0095}{m} , $$
gần 1 cm. Với hơi nước trong không khí đứng yên thì được 2,1 m.

| Quãng đường | Đường trong nước | Hơi nước trong không khí |
| --- | ---: | ---: |
| 1 µm | 1 ms | 20 ns |
| 10 µm | 0,1 s | 2 µs |
| 0,1 mm | 10 s | 0,2 ms |
| 1 mm | 16 phút | 0,02 s |
| 1 cm | 27 giờ | 2 s |
| 10 cm | 111 ngày | 200 s |
| 1 m | 30 năm | 5,6 giờ |

Hãy đọc bảng từng dòng. Ở mỗi dòng, quãng đường dài gấp mười so với dòng trên, và thời gian dài gấp một trăm. Trên giấy có luỹ thừa của mười ở cả hai trục, điều đó cho một đường thẳng có độ dốc ½ (@fig:stw-distance-against-time).

::: figure fig:stw-distance-against-time {fig=t2-01-distance-against-time width=1}
Quãng đường theo thời gian, cho đường trong nước và cho hơi nước trong không khí. Mỗi nấc sang phải là thời gian gấp một trăm mà quãng đường chỉ gấp mười.
:::

Có hai cách hiểu sai hay gặp với bảng này. Cách thứ nhất là lấy quãng đường chia cho thời gian rồi gọi đó là tốc độ khuếch tán. Đường ăn đi 1 mm trong 16 phút, tức là 0,001 mm mỗi giây, còn đi 1 cm trong 27 giờ, tức là 0,0001 mm mỗi giây. Vậy không có tốc độ nào như thế: quãng đường càng dài thì trông càng chậm. Cách thứ hai là cho rằng nửa quãng đường thì mất nửa thời gian (@fig:stw-twice-the-way).

::: figure fig:stw-twice-the-way {fig=t2-01-twice-the-way width=1}
Quãng đường gấp đôi cần thời gian gấp bốn. Quãng đường gấp ba cần thời gian gấp chín.
:::

## Chiếc thang của các quãng đường {#sec:stw-ladder}

Đồng hồ này sắp xếp cả thế giới sinh vật. Cái gì nhỏ thì không cần dòng chảy. Cái gì lớn thì phải có.

::: example ex:stw-lung-and-room (Một lá phổi và một căn phòng)
*Câu hỏi.* Những túi khí nhỏ ở cuối đường thở của bạn rộng khoảng 0,2 mm đến 0,5 mm [@wikipediaalveolus2026]. Vậy một phân tử hơi nước ở trong đó còn cách vách khoảng 0,1 mm. Nó cần bao lâu?
$$ t_L = \frac{(\qty{1.0e-4}{m})^2}{2\times\qty{2.5e-5}{m^2/s}} = \qty{2.0e-4}{s} . $$
Một căn phòng dài 5 m, tính theo cùng công thức, cần
$$ t_L = \frac{(\qty{5.0}{m})^2}{2\times\qty{2.5e-5}{m^2/s}} = \qty{5.0e5}{s} , $$
gần sáu ngày.

*Nhìn lại.* Trong túi khí, một phần năm mili giây coi như không có gì, nên ở đó chẳng cần ai khuấy. Còn trong phòng, chỉ vài giây là bạn ngửi thấy mùi cà phê. Vậy mùi ấy không đến bằng khuếch tán. Không khí trong phòng không bao giờ đứng yên, và mùi đi theo nó.
:::

::: figure fig:stw-ladder-of-ways {fig=t2-01-ladder-of-ways width=1}
Năm quãng đường và thời gian của chúng. Bên trái ghi ai phải đi quãng ấy. Dưới đường gạch nối, sự khuếch tán đủ cho sự sống. Trên đó thì phải có gì khuấy, thổi hoặc bơm.
:::

Chiếc thang ở @fig:stw-ladder-of-ways là một quy tắc cho cơ thể sinh vật. Một vi khuẩn 1 µm nhận thức ăn trong một mili giây, nên nó không cần máu. Con giun *C. elegans* dài 1 mm, và nó không có phổi cũng không có mạch máu [@wikipediacelegans2026]. Chuột thì không sống như thế được. Bạn cũng không: ngón chân của bạn cách phổi một mét rưỡi, và tim bạn đập vì oxygen sẽ mất nhiều năm cho quãng đường ấy.

## Đồng hồ nói gì về cốc trà {#sec:stw-cup-first}

Trà sâu 8 cm. Đồng hồ cho
$$ t_L = \frac{(\qty{0.080}{m})^2}{2\times\qty{5.2e-10}{m^2/s}} = \qty{6.2e6}{s} , $$
tức là 71 ngày. Vậy hai câu đầu của phần dự đoán bị loại. Một giờ chỉ đủ cho 2 mm, và một ngày chỉ đủ cho 1 cm.

Nhưng câu hỏi còn chặt hơn thế. Nó hỏi khi nào mặt trên ngọt bằng *một nửa* lúc cuối cùng, trong một cái cốc có đáy và có mặt thoáng. Một phần đường đến sớm. Muốn trả lời, một khoảng cách điển hình là chưa đủ. Ta cần cả đường cong, và nó ở @sec:stw-closed-cup.

Còn một điều đáng ngờ nữa, và ngờ như thế là đúng. Một cốc trà có bao giờ đứng yên không? Cốc trà nóng thì không. Mặt trà nguội đi, phần trà nguội chìm xuống, và cốc trà tự khuấy lấy. Muốn có con số 71 ngày thì cả cốc phải cùng một nhiệt độ. Bản thân đường thì không khuấy gì. Nước đường nặng hơn nước trong, và nó đã nằm sẵn ở đáy.

::: check chk:the-diffusion-clock
1. Một vết màu trên tấm vải ướt loang được 3 mm trong một giờ. Đến khi nào nó loang được 6 mm?
2. Hơi nước cần bao lâu để đi qua một lớp không khí đứng yên dày 2 mm? Hãy dùng bảng, đừng dùng máy tính.
3. Có người nói: "Đường khuếch tán một xentimét mỗi ngày, nên nó cần tám ngày cho cả cốc." Sai ở đâu?
4. Một chất màu loang trong nước đứng yên được 0,5 mm trong 100 s. $D$ của nó bằng bao nhiêu?
:::
