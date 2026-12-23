---
title: Một con số cho nóng và lạnh
source: content/P3-chemical-thermodynamics/01-what-a-thermometer-tells/02-a-number-for-hot.md
source_hash: 2495f8ef
translator: agent:vi-2026-12
reviewed_by: ""
---

Định luật thứ không cho phép ta gán cho mỗi nhóm vật cân bằng với nhau một con số. Nó không nói con số nào. Suốt khoảng ba trăm năm, người ta chọn con số ấy theo cùng một cách: lấy một vật thay đổi khi ấm lên, đánh dấu hai chỗ trên nó, rồi chia khoảng ở giữa.

Một sợi chất lỏng trong ống thuỷ tinh làm việc này rất tốt. Nhúng ống vào nước đá đang chảy và viết 0 ở đầu sợi. Nhúng vào nước đang sôi, ở áp suất bình thường của không khí, và viết 100. Chia đoạn ở giữa thành 100 phần bằng nhau là bạn có một thang nhiệt độ. Công thức này làm ăn đàng hoàng, nhưng nó giấu một lựa chọn. Nó bảo rằng *chất lỏng* nở thêm từng phần bằng nhau. Nhưng chất lỏng nào?

## Hai chất lỏng không đồng ý với nhau {#sec:zer-two-liquids}

Hãy lấy toluene, một chất lỏng trong suốt có thể nhuộm màu để làm sợi chất lỏng của nhiệt kế. Có một bảng cho thể tích của 1 g toluene ở từng nhiệt độ. Hãy lấy cả nước nữa. Các thể tích đến từ những phương trình khớp với số đo của nhiều phòng thí nghiệm [@nistfluid2026]. Chúng tôi tính xem nhiệt kế làm bằng mỗi chất lỏng sẽ chỉ bao nhiêu, nếu cả hai đều đúng ở vạch 0 và vạch 100. Chúng tôi bỏ qua chuyện thuỷ tinh cũng nở ra.

| Nhiệt độ thật | 0 °C | 20 °C | 40 °C | 50 °C | 60 °C | 80 °C | 100 °C |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Toluene chỉ | 0,0 | 17,7 | 36,3 | 46,0 | 56,1 | 77,2 | 100 |
| Nước chỉ | 0,0 | 3,8 | 17,8 | 27,6 | 39,1 | 66,7 | 100 |

Trong một bể nước 50 °C, nhiệt kế này nói 46, nhiệt kế kia nói 28. Cả hai đều đúng ở 0 và ở 100, vì ta đã làm cho chúng như thế. Ở khoảng giữa, mỗi chất lỏng đi một kiểu (@fig:zer-two-liquids-disagree).

::: figure fig:zer-two-liquids-disagree {fig=p3-01-two-liquids-disagree width=0.81}
Nhiệt kế toluene và nhiệt kế nước sẽ chỉ bao nhiêu, tính từ các bảng thể tích của hai chất lỏng [@nistfluid2026]. Đường gạch đứt là nhiệt độ của bể nước.
:::

Nước là một lựa chọn đặc biệt tồi. Từ 0 °C đến 4 °C, nước co lại khi ấm lên, nên sợi nước trong ống lúc đầu sẽ tụt xuống. Ở 1 °C và ở 7 °C, một gam nước có thể tích giống nhau đến sáu chữ số. Trong một hồ nước lạnh, nhiệt kế nước sẽ chỉ cùng một số cho cả hai nhiệt độ ấy.

Nhưng "nhiệt độ thật" ở hàng đầu tiên nghĩa là gì? Nếu mỗi chất lỏng có thang riêng của nó thì ai đúng? Bạn có thể bầu cho toluene, vì trông nó đều hơn. Nhưng như thế toluene chỉ đúng vì ta ra lệnh cho nó đúng. Ta cần một thứ tốt hơn: một vật có thang không phụ thuộc vào chất làm ra nó. Không chất lỏng nào làm được. Mọi chất khí đều làm được, nếu chúng đủ loãng.

## Một bình khí {#sec:zer-bulb}

Trong phòng thí nghiệm, người ta cho một ít khí vào một bình cầu rỗng. Một ống hẹp nối bình với áp kế. Thể tích của khí giữ nguyên. Bây giờ nhúng bình vào một bể nước, và áp kế chỉ áp suất (@fig:zer-constant-volume). Đó là một [nhiệt kế khí]{.idx}.

Có một bể lúc nào cũng như nhau: nước, nước đá và hơi nước cùng ở trong một bình kín. Ba thứ này chỉ có thể ở cạnh nhau tại đúng một nhiệt độ, là [điểm ba]{.idx} của nước. Nó không phụ thuộc vào thời tiết như điểm sôi. Vì thế ta so mỗi bể với bể này, và ta nhìn vào *tỉ số* của hai áp suất. Gọi áp suất ở điểm ba là $p_3$.

Khí nào, và bao nhiêu khí? Ta thử ba chất. Bể thứ hai là nước sôi ở áp suất bình thường của không khí, và bảng dưới đây cho $p/p_3$. Các giá trị được tính từ những phương trình tốt nhất cho từng khí [@nistfluid2026].

::: figure fig:zer-constant-volume {fig=p3-01-constant-volume-thermometer width=0.96}
Một nhiệt kế khí có thể tích không đổi, trong hai bể. Áp kế chỉ áp suất của nitơ ở 0,0100 mol/L [@nistfluid2026]. Phần khí trong ống hẹp không nằm trong bể, và một phòng thí nghiệm cẩn thận sẽ hiệu chỉnh điều đó.
:::

| Khí trong bình | 0,01 mol/L | 0,02 mol/L | 0,03 mol/L | 0,04 mol/L |
| --- | --- | --- | --- | --- |
| helium | 1,36595 | 1,36594 | 1,36594 | 1,36593 |
| nitơ | 1,36618 | 1,36641 | 1,36663 | 1,36686 |
| carbon dioxide | 1,36702 | 1,36810 | 1,36917 | 1,37025 |

Hãy so với hai chất lỏng. Chúng lệch nhau đến 18 độ. Ở đây, số lớn nhất và số nhỏ nhất chỉ cách nhau 0,3 phần trăm, ngay cả ở 0,04 mol/L. Và khí càng loãng thì chúng càng khớp nhau. Trong mỗi hàng, tỉ số thay đổi theo những bước bằng nhau. Vậy ta có thể kẻ một đường thẳng qua mỗi hàng và đi theo nó xuống đến mật độ bằng không, nơi không thể đo được vì chẳng còn khí nào. @fig:zer-gas-line-to-zero làm điều đó.

::: figure fig:zer-gas-line-to-zero {fig=p3-01-gas-line-to-zero width=0.97 interactive=gas-line-to-zero}
Tỉ số của hai áp suất theo mật độ khí trong bình. Ba chất khí, ba đường, một điểm cuối. Thang bên phải nói bạn sẽ gán cho bể nhiệt độ nào nếu chỉ tin vào một bình [@nistfluid2026].
:::

::: example ex:zer-gas-thermometer (Nước sôi mà không cần chất lỏng nào làm chứng)
*Câu hỏi.* Nước sôi ở \qty{1.01325}{bar} có nhiệt độ bao nhiêu?

*Các đường thẳng.* Carbon dioxide đi từ 1,36702 đến 1,37025 trên quãng 0,03 mol/L. Vậy là 0,00108 cho mỗi 0,01 mol/L. Từ 0,01 mol/L lùi xuống một bước là mật độ bằng không, và ở đó tỉ số là $1{,}36702 - 0{,}00108 = 1{,}36594$. Nitơ có các bước 0,00023, nên nó cho $1{,}36618 - 0{,}00023 = 1{,}36595$. Với helium, các bước nhỏ quá không thấy được, và nó cho 1,36595.

*Nhiệt độ.* Với 273,16 K cho điểm ba,
$$ T = \qty{1.36595}{} \times \qty{273.16}{K} = \qty{373.12}{K}, \qquad \qty{373.12}{K} - \qty{273.15}{K} = \qty{99.97}{°C}. $$

*Nhìn lại.* Các bảng ấy ghi điểm sôi của nước là \qty{373.124}{K} [@nistfluid2026]. Còn nếu bạn đã tin vào chỉ một bình carbon dioxide ở 0,04 mol/L? Khi ấy $1{,}37025 \times 273{,}16 = \qty{374.30}{K}$, thừa hơn một độ.
:::

Bạn không đọc nhầm đâu: 99,97 °C chứ không phải 100. Theo thang ngày nay, nước ở áp suất bình thường không sôi ở đúng 100 °C. Hai điểm cố định của thang cũ không còn nữa. Bây giờ chỉ cần một điểm, và số không nằm ở chỗ khác.

Vì sao mọi chất khí đồng ý với nhau khi chúng loãng? Tập P1 có bức tranh cho điều này (@sec:gas-when-it-breaks). Trong một chất khí loãng, các phân tử phần lớn thời gian ở xa nhau, và chúng không cảm thấy nhau. Khi ấy chúng là chất gì cũng thế thôi. Khi ở gần nhau hơn, chúng hút nhau một chút, và điều đó làm áp suất giảm. Lực hút có tác dụng nhiều hơn ở bể lạnh so với bể nóng, vì phân tử chậm thì dễ bị giữ lại hơn. Vậy $p_3$ bị giảm nhiều hơn $p$, và tỉ số thành ra quá lớn. Carbon dioxide hút mạnh nhất, và đường của nó dốc nhất. Với helium, lực hút yếu đến mức một điều khác lại quan trọng hơn: các nguyên tử cần chỗ. Điều này làm áp suất tăng một chút, và ở bể lạnh tăng nhiều hơn ở bể nóng. Vì thế đường của helium đi xuống, ít đến nỗi ở đây bạn khó mà thấy.

Nhờ vậy ta có thể lập ra một thang nhiệt độ:
$$ T = \qty{273.16}{K} \times \lim_{\rho \to 0} \frac{p}{p_3}. $$ {#eq:zer-gas-thermometer}
Ở đây $\rho$ là mật độ khí trong bình. Trong công thức không có tên chất khí nào. Đó chính là điều ta muốn.

::: remark rem:zer-honest-table (Bảng của chúng tôi chứng minh được gì)
Những người làm ra các bảng này đã xây dựng chúng sao cho chất khí nào cũng trở thành lí tưởng khi mật độ thấp. Vậy việc ba đường gặp nhau trong @fig:zer-gas-line-to-zero không có gì lạ, và nó không phải là bằng chứng. Bảng chỉ cho bạn thấy quy tắc được dùng thế nào. Bằng chứng rằng chất khí xử sự như thế đến từ các phòng thí nghiệm, nơi người ta đọc những bình chứa các khí khác nhau ở áp suất ngày một thấp hơn.
:::

## Kelvin, Celsius, Fahrenheit {#sec:zer-three-scales}

Cho đến năm 2019, kelvin được định nghĩa bằng điểm ba của nước: điểm ấy ở đúng 273,16 K, và mọi thứ khác được đo so với nó [@nistkelvinhistory]. Từ tháng 5 năm 2019, kelvin được định nghĩa bằng một con số cho năng lượng. [Hằng số Boltzmann]{.idx} đúng bằng $k_\mathrm{B} = \qty{1.380649e-23}{J/K}$ [@sibrochure2019]. Trong một chất khí gồm các nguyên tử riêng lẻ, mỗi nguyên tử trung bình có năng lượng $\frac{3}{2}k_\mathrm{B}T$, như @eq:gas-kinetic nói. Vậy bây giờ nhiệt độ là năng lượng tính cho mỗi hạt, chia cho $k_\mathrm{B}$. Với người dùng thì chẳng có gì thay đổi. Điểm ba vẫn ở 273,16 K, chỉ khác là bây giờ đó là một giá trị đo được, với độ không đảm bảo rất nhỏ.

Hai thang còn lại chỉ là một số không khác và một bước chia khác (@fig:zer-three-scales). Một độ Celsius lớn bằng một kelvin, và 0 °C là 273,15 K, đúng tuyệt đối:
$$ t/\mathrm{°C} = T/\mathrm{K} - \qty{273.15}{}. $$ {#eq:zer-celsius}
Một độ Fahrenheit nhỏ hơn, bằng 5/9 kelvin. Muốn đổi từ Celsius sang Fahrenheit, hãy nhân với 1,8 rồi cộng 32. Cơ thể bạn ở 37 °C là 98,6 °F và 310 K.

::: figure fig:zer-three-scales {fig=p3-01-three-scales width=0.82}
Ba thang nhiệt độ cho cùng những bể nước. Chỉ thang bên trái bắt đầu ở nơi không còn gì để lấy đi.
:::

::: pitfall pit:zer-difference (Hiệu thì không có số không)
Một căn phòng ấm lên từ 20 °C đến 25 °C. Độ thay đổi là 5 °C, và cũng là 5 K. Nó không phải là 278 K. Khi bạn trừ hai nhiệt độ cho nhau, số 273,15 bị triệt tiêu. Khi bạn chia hai nhiệt độ cho nhau, hoặc đặt một nhiệt độ vào định luật chất khí, thì không. Lúc ấy chỉ dùng được kelvin.
:::

## Đầu lạnh của đường thẳng {#sec:zer-cold-end}

@eq:zer-gas-thermometer có một số không, và không ai chọn nó cả. Đó là nhiệt độ mà tại đó áp suất của một chất khí loãng sẽ bằng không. Tập P1 đã tìm ra điểm này bằng cách kẻ một đường thẳng, ở @sec:gas-warming. Bây giờ hãy nhìn nó ở một bình thật. Với nitơ ở 0,04 mol/L, áp suất giảm 0,0033 bar cho mỗi kelvin, đều đặn, xuống đến 66 K. Đến đó thì đoạn thẳng chấm dứt (@fig:zer-cold-end). Nitơ bắt đầu hoá lỏng, và áp suất giảm nhanh hơn đường thẳng rất nhiều.

::: figure fig:zer-cold-end {fig=p3-01-cold-end-of-the-line width=0.81}
Một bình kín có 0,04 mol nitơ trong mỗi lít. Dưới 66 K, một phần nitơ ở thể lỏng, và áp suất đi theo áp suất hơi [@nistfluid2026]. Bảng dừng ở 63 K, nơi chất lỏng đông đặc. Đường gạch đứt là đường mà một chất khí không bao giờ ngưng tụ sẽ đi.
:::

Không chất khí nào cho bạn thấy điểm không. Đường thẳng được kẻ từ đoạn mà chất khí còn là chất khí. Mọi khí loãng đều chỉ về một điểm, và điểm ấy là −273,15 °C. Chương 5 hỏi xem ta có thể đến gần nó đến đâu.

Một bình khí duy nhất cũng không đo được mọi nhiệt độ, lại vừa chậm vừa cồng kềnh. Vì vậy các phòng thí nghiệm đã thống nhất một danh sách các bể mà họ biết rõ nhiệt độ, và một dụng cụ cho mỗi khoảng ở giữa (@fig:zer-ladder). Trong đời sống hằng ngày không ai mang theo nhiệt kế khí. Nhưng những con số trên nhiệt kế nhà bếp của bạn, qua nhiều bước, đều bắt nguồn từ các bể trên chiếc thang này.

::: check chk:a-number-for-hot
1. Một bình khí loãng có áp suất 0,600 bar trong bình điểm ba và 0,712 bar trong một bể khác, như ở @fig:zer-check-read-the-ratio. Nhiệt độ của bể là bao nhiêu, tính bằng K và bằng °C?
2. Có người làm một nhiệt kế toluene và đánh dấu 0 và 100 như thường lệ. Trong một bể nước nó chỉ 56. Bể nước nóng hơn hay lạnh hơn 56 °C? Hãy dùng bảng.
3. Vì sao đường của helium trong @fig:zer-gas-line-to-zero gần như nằm ngang?
4. Ở mật độ nào thì hai bình chứa hai khí khác nhau sẽ khớp nhau hoàn toàn? Bạn có làm được một bình như thế không?
5. "20 °C ấm gấp đôi 10 °C." Hãy tìm tỉ số của hai nhiệt độ ấy mà một chất khí sẽ cho.
:::

::: figure fig:zer-ladder {fig=p3-01-ladder-of-temperatures width=0.95}
Vài bậc của thang quốc tế năm 1990, và dụng cụ đưa thang từ bậc này sang bậc kia [@bipm2018]. Mỗi bậc của chiếc thang này gấp đôi nhiệt độ. Điểm sôi của helium và nitơ lấy từ một bảng khác [@nistfluid2026].
:::

::: figure fig:zer-check-read-the-ratio {fig=p3-01-check-read-the-ratio width=0.82}
Dùng cho câu 1. Cùng một bình trong hai bể.
:::

Bây giờ ta đã có một con số cho một tính chất của một vật. Phải biết bao nhiêu con số như thế thì bạn mới biết trạng thái của vật?
