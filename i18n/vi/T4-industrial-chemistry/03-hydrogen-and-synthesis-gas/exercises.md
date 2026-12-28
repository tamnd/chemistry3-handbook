---
title: Bài tập
source: content/T4-industrial-chemistry/03-hydrogen-and-synthesis-gas/exercises.md
source_hash: 32dca798
translator: agent:vi-2026-12
reviewed_by: ""
---

Một sao là bước đầu tiên. Hai sao cần hai ý, hoặc một đồ thị. Ba sao có thể mất cả buổi tối, và bài nào cũng có một gợi ý trong phần lời giải. Các nhiệt và entropy nằm trong bảng của @lab:rfm-reading-k. Nếu không nói gì khác thì các chất khí là lí tưởng, mọi nhiệt là cho 25 °C, và "bar" là áp suất toàn phần. Con số không có nguồn là số tròn của chính chúng tôi. Mọi nhà máy ở đây đều chỉ có trên giấy.

## Những bước đầu tiên

::: exercise exr:rfm-two-numbers {level=1 kind=computation}
Than chì có $\Delta_\mathrm{f}H^\circ = 0$ và $S^\circ = 5{,}74$ J/(K mol). Methanol ở thể khí có $-200{,}66$ kJ/mol và 239,81 J/(K mol) [@wagman1968]. Hãy tìm nhiệt độ đổi chiều của từng phản ứng, và nói các sản phẩm thắng ở trên hay ở dưới nhiệt độ ấy.

- *(a)* $\ce{C + H2O -> CO + H2}$, than với hơi nước.
- *(b)* $\ce{CH4 -> C + 2 H2}$, methane vỡ ra.
- *(c)* $\ce{CO + 2 H2 -> CH3OH}$, methanol từ khí tổng hợp.
- *(d)* Phản ứng *(b)* làm ra lớp áo đen trong @fig:rfm-carbon-on-ring. Theo con số này, một cái lò ở 850 °C có phải là chỗ tránh được nó không?
:::

::: exercise exr:rfm-read-k {level=1 kind=data}
Đọc hằng số của phản ứng chuyển hoá từ @fig:rfm-shift-equilibrium.

- *(a)* $K$ là bao nhiêu ở 200, 400 và 850 °C?
- *(b)* Bạn bắt đầu với một mol carbon monoxide và một mol hơi nước. Phần $y$ phản ứng. Hãy chứng tỏ rằng $K = y^2/(1-y)^2$.
- *(c)* Tìm $y$ cho ba nhiệt độ ấy.
- *(d)* Ở nhiệt độ nào thì đúng một nửa phản ứng? Hãy đọc từ đồ thị, và so với 705 °C của quy tắc đơn giản.
:::

::: exercise exr:rfm-coal-tonne {level=1 kind=computation}
Một tấn hydrogen được làm từ than. Hãy coi than là carbon tinh khiết và dùng @eq:rfm-coal.

- *(a)* Phương trình lấy bao nhiêu tấn carbon?
- *(b)* Nó cho bao nhiêu tấn carbon dioxide?
- *(c)* Phản ứng nhận 90,1 kJ cho mỗi mol carbon, còn một mol carbon khi cháy cho 393,5 kJ. Phải đốt thêm bao nhiêu carbon, và khi ấy tất cả là bao nhiêu carbon dioxide?
- *(d)* Con số này gấp mấy lần 6,58 t từ methane?
:::

::: exercise exr:rfm-mixed-feed {level=1 kind=context}
Methane cũng có thể phản ứng với carbon dioxide: $\ce{CH4 + CO2 -> 2 CO + 2 H2}$. Trong @fig:rfm-problem-mixed-feed, chất ghép với methane là hơi nước ở đầu trái và carbon dioxide ở đầu phải.

::: figure fig:rfm-problem-mixed-feed {fig=t4-03-problem-mixed-feed width=1}
Cho @exr:rfm-mixed-feed. Tỉ lệ hydrogen trên carbon monoxide khi toàn bộ methane đã phản ứng. Phản ứng chuyển hoá được bỏ qua.
:::

- *(a)* Đọc tỉ lệ ở hai đầu, và kiểm tra từng số bằng phương trình của nó.
- *(b)* Methanol cần tỉ lệ 2. Carbon dioxide phải chiếm phần nào trong các chất ghép?
- *(c)* Để lấy sắt từ quặng sắt, có người muốn một thứ khí có tỉ lệ 1,5. Hãy đọc phần ấy.
- *(d)* Một người bạn nói: "Vậy nhà máy này ăn carbon dioxide, và nó tốt cho không khí." Bạn muốn biết gì trước khi đồng ý?
:::

## Hai ý cùng một lúc

::: exercise exr:rfm-ten-bar {level=2 kind=computation}
Dùng @fig:rfm-methane-left, với ba mol hơi nước cho một mol methane.

- *(a)* Bao nhiêu methane phản ứng ở 750 °C, khi áp suất là 1, 10 và 25 bar?
- *(b)* Một ống ở 25 bar phải lên đến nhiệt độ nào để đạt được điều mà ống ở 10 bar đạt được ở 750 °C?
- *(c)* Ở 800 °C và 10 bar, một chương trình tìm ra 0,866 mol methane đã phản ứng và 0,343 mol carbon dioxide. Hãy ghi số mol của cả năm chất khí.
- *(d)* Tính áp suất của năm chất khí và thử lại @eq:rfm-law. Hằng số là 169.
- *(e)* Thử lại phản ứng chuyển hoá theo cùng cách. Hằng số của nó ở đó là 1,08.
:::

::: exercise exr:rfm-why-two-beds {level=2 kind=context views=true}
Hãy nhìn @fig:rfm-two-beds. Một người khách hỏi: "Sao ở giữa lại có thiết bị làm mát? Các vị vứt nhiệt đi rồi." Hãy trả lời ba lần, mỗi lần hai hoặc ba câu.

- *(a)* Bằng điều mà một cái nhiệt kế cho thấy dọc đường.
- *(b)* Bằng việc các phân tử carbon monoxide và nước làm trong tầng nóng và trong tầng mát.
- *(c)* Bằng @eq:rfm-shift-law và hai giá trị của $K$.
- *(d)* Nhiệt của thiết bị làm mát có bị vứt đi không? Hãy nói nhà máy có thể dùng nó làm gì.
:::

::: exercise exr:rfm-share-that-burns {level=2 kind=derivation}
Trong một nhà máy có các ống, phần $f$ của toàn bộ methane cháy trong lò, và $1 - f$ thành hydrogen theo @eq:rfm-sum-of-both. Chỉ phần $q$ của nhiệt cháy đến được phản ứng. Chỗ còn lại đi ra qua ống khói và các bức tường.

- *(a)* Chứng tỏ rằng $f = \dfrac{164{,}9}{802{,}3\,q + 164{,}9}$.
- *(b)* Chứng tỏ rằng khi ấy một tấn hydrogen có $5{,}46/(1-f)$ tấn carbon dioxide.
- *(c)* Tính cả hai cho $q$ = 1; 0,6 và 0,3.
- *(d)* Các nhà máy thật trong bách khoa toàn thư có 6,6 đến 9,3 t. Đầu trên ứng với $q$ nào?
- *(e)* Con số ra sao khi $q$ nhỏ đi? Công thức có đầu nào ở $q = 1$, và vì sao với cỗ máy này không ai xuống dưới đó được?
:::

::: exercise exr:rfm-oxygen-feed {level=2 kind=computation}
Một nhà máy làm một tấn ammonia, $\ce{N2 + 3 H2 -> 2 NH3}$, từ thứ khí của @fig:rfm-air-brings-nitrogen. Cứ mỗi mol methane thì 0,30 mol oxygen và 1,13 mol nitơ vào theo không khí, và 3,40 mol hydrogen đi ra.

- *(a)* Một tấn ammonia cần bao nhiêu mol nitơ và bao nhiêu mol hydrogen?
- *(b)* Như thế là bao nhiêu mol methane, và bao nhiêu tấn? Không tính cái lò.
- *(c)* Cần bao nhiêu mol oxygen? Bao nhiêu mét khối không khí ở 25 °C và 1 bar mang đủ chỗ ấy? Không khí có 20,9 phần trăm oxygen.
- *(d)* Với một mol methane, phần cháy cho bao nhiêu nhiệt, và reforming nhận bao nhiêu? Còn thiếu bao nhiêu?
- *(e)* Chỗ nhiệt còn thiếu đến từ đâu?
:::

::: exercise exr:rfm-world-ammonia {level=2 kind=estimation}
Thế giới làm ra khoảng 185 triệu tấn ammonia trong một năm [@schueth2026].

- *(a)* Đoán trước đã: hydrogen trong đó chiếm một phần ba, một phần sáu hay một phần mười khối lượng này?
- *(b)* Tính lượng hydrogen.
- *(c)* Nếu tất cả đều đến từ methane và không mất gì thì đó là bao nhiêu carbon dioxide, trước hết từ phương trình rồi tính cả ngọn lửa?
- *(d)* Một nguồn khác cho 240 triệu tấn ammonia vào năm 2023. Đó là bao nhiêu hydrogen? Hãy nêu hai lí do khiến hai nguồn trung thực có thể khác nhau nhiều như vậy.
:::

::: exercise exr:rfm-check-a-sentence {level=2 kind=context}
*Kiểm tra một câu.* Câu này là tự nghĩ ra, nhưng bạn có thể gặp những câu giống nó: "Với hydrogen từ khí thiên nhiên, chiếc xe không có khí thải."

- *(a)* Điều gì trong đó là đúng?
- *(b)* Một chiếc xe dùng 1 kg hydrogen cho 100 km. Bao nhiêu carbon dioxide thuộc về nó, nếu hydrogen có 9,3 t cho mỗi tấn?
- *(c)* Một chiếc xe chạy xăng thải khoảng 2,3 kg carbon dioxide cho mỗi lít và dùng 6 L cho 100 km. Hãy so sánh. Coi đây là số tròn của chúng tôi.
- *(d)* Điều gì đã bị bỏ qua ở *(b)* và ở *(c)*? Nêu mỗi bên một điều.
- *(e)* Viết lại câu ấy sao cho đúng mà vẫn ngắn.
:::

## Cho một buổi tối dài

::: exercise exr:rfm-pressure-and-share {level=3 kind=derivation views=true}
Áp suất tác động thế nào lên phần methane phản ứng? Hãy bỏ qua phản ứng chuyển hoá, và bắt đầu với một mol methane và *một* mol hơi nước. Phần đã phản ứng khi đạt cân bằng là $x$, và áp suất toàn phần là $p$ tính bằng bar.

- *(a)* Vẽ các phân tử trong một cái hộp nhỏ: bốn methane và bốn nước, rồi vẽ lại hộp ấy khi một nửa đã phản ứng. Đếm các phân tử trong cả hai hộp.
- *(b)* Viết số mol của bốn chất khí theo $x$, rồi viết áp suất của chúng.
- *(c)* Chứng tỏ rằng $K = \dfrac{27\,x^4 p^2}{4\,(1-x^2)^2}$.
- *(d)* Giải ra $x$. (Không cần đến phương trình bậc hai.)
- *(e)* Tính $x$ ở 850 °C, nơi $K = 524$, cho 1, 10 và 25 bar.
- *(f)* Khi tính cả phản ứng chuyển hoá, chương trình cho 0,941; 0,664 và 0,494. Vì sao lúc nào cũng *ít hơn* một chút? Hãy nhìn việc phản ứng chuyển hoá làm với hơi nước và với hydrogen.
:::

::: exercise exr:rfm-best-steam {level=3 kind=computation}
Ở 850 °C và 25 bar, phần methane phản ứng là 0,494; 0,686; 0,802; 0,874 và 0,919 với S/C = 1, 2, 3, 4 và 5 (@fig:rfm-steam-helps). Mỗi mol hơi nước tốn $a$ kJ nhiệt, và đây là phần không lấy lại được. Mỗi mol methane *không* phản ứng tốn 400 kJ, vì làm nhiên liệu thì nó đáng giá ít hơn làm nguyên liệu. Cả hai con số đều là tự nghĩ ra.

- *(a)* Viết chi phí cho một mol methane đã phản ứng thành một công thức theo S, $x$ và $a$.
- *(b)* Tính nó cho năm tỉ lệ với $a = 60$.
- *(c)* Tính lại với $a = 30$, cho một nhà máy tận dụng khí ấm của mình tốt hơn.
- *(d)* Vẽ cả hai dãy. Tỉ lệ tốt nhất nằm ở đâu, và nó nhọn đến mức nào?
- *(e)* Các nhà máy xuống đến 2,5 nhưng không xuống đến 1,5. Điều nào trong @sec:rfm-tubes bị thiếu trong phép tính này?
:::

::: exercise exr:rfm-wrong-row {level=3 kind=data}
Một bảng $\ln K$, lập với các nhiệt dung thay đổi theo nhiệt độ, đã được gõ lại từ máy tính, và trong đó có một con số sai. Chính chúng tôi đã cài lỗi ấy vào.

| °C | 300 | 400 | 500 | 600 | 700 | 800 | 900 | 1000 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| $1000/T$ | 1,7447 | 1,4856 | 1,2934 | 1,1453 | 1,0276 | 0,9318 | 0,8524 | 0,7855 |
| reforming | −16,54 | −9,73 | −4,62 | −0,65 | 2,53 | 5,13 | 7,30 | 9,13 |
| chuyển hoá | 3,71 | 2,50 | 1,63 | 0,98 | 0,67 | 0,08 | −0,24 | −0,51 |

- *(a)* Tính cho cả hai dãy độ dốc giữa từng cặp đứng cạnh nhau, rồi đổi nó thành nhiệt phản ứng. Như thế có hai lần bảy lượng nhiệt.
- *(b)* Trong dãy nào có nhiệt nhảy vọt, và ở nhiệt độ nào? Vì sao *hai* lượng nhiệt sai chứ không phải một?
- *(c)* Con số ấy phải là bao nhiêu? Hãy tìm nó chỉ từ hai số đứng cạnh.
- *(d)* Đó có thể là lỗi gõ kiểu gì?
- *(e)* Nhiệt của reforming tăng từ trái sang phải. Đó cũng là một lỗi chăng?
- *(f)* Trong đồ thị của $K$ theo nhiệt độ với một trục bình thường, bạn có thấy được lỗi này không?
:::

::: exercise exr:rfm-drinks {level=3 kind=context}
Giả sử một nhà máy mỗi ngày làm 100 t hydrogen từ methane, và ngay bên cạnh, một hãng lấy một phần carbon dioxide tinh khiết để làm nước ngọt. Một lít nước ngọt chứa 7 g. Tất cả đều là tự nghĩ ra.

- *(a)* Mỗi ngày bao nhiêu carbon dioxide tinh khiết đi ra từ chỗ rửa khí?
- *(b)* Như thế đủ cho bao nhiêu chai 1,5 L? Giả sử một thành phố uống 200 000 chai một ngày. Nó lấy phần nào của chỗ khí ấy?
- *(c)* Khí thiên nhiên đắt lên, và nhà máy dừng ba tháng. Ai nhận ra trước tiên, và ai bị bất ngờ?
- *(d)* Chủ nhà máy nói: "Chúng tôi bán carbon dioxide của mình, nên nó không đi vào không khí." Hãy đi theo carbon của một chai trong một tuần và trả lời ông ấy.
- *(e)* Nêu hai cách để thành phố chuẩn bị trước, và một cách không tốn gì.
:::

::: exercise exr:rfm-pipe {level=3 kind=estimation}
Cái ống dẫn khí đến một nhà máy làm 2000 t ammonia mỗi ngày rộng bao nhiêu? Đoán trước đã: rộng như ngón tay, như cái đĩa ăn hay như cánh cửa?

- *(a)* Trong một giây có bao nhiêu mol ammonia được làm ra? Bao nhiêu mol hydrogen và nitơ đi vào đó?
- *(b)* Khí có 25 bar và 40 °C. Trong một giây, nó là bao nhiêu mét khối?
- *(c)* Khí đi trong ống với khoảng 10 đến 20 m/s. Ống rộng bao nhiêu?
- *(d)* Ở 1 bar thì ống rộng bao nhiêu? Điều này nói gì về @sec:rfm-press?
- *(e)* Mỗi ngày bao nhiêu tấn hydrogen đi qua cái ống này?
:::

::: exercise exr:rfm-last-bed {level=3 kind=derivation}
Một nhà máy đặt ba, bốn hoặc năm tầng chuyển hoá nối tiếp nhau, và trong mỗi tầng khí đều đạt cân bằng. Tầng cuối có nhớ các tầng trước nó không?

- *(a)* Trong phản ứng chuyển hoá có ba tổng không đổi, dù nó làm gì: $A = n_\mathrm{CO} + n_\mathrm{CO_2}$, $C = n_\mathrm{CO} + n_\mathrm{H_2}$ và $D = n_\mathrm{H_2O} - n_\mathrm{CO}$. Hãy nêu lí do cho từng tổng.
- *(b)* Viết $K$ theo $A$, $C$, $D$ và $c = n_\mathrm{CO}$.
- *(c)* Chứng tỏ rằng với mỗi $K$ có đúng một $c$ nằm giữa 0 và số nhỏ hơn trong hai số $A$ và $C$, nếu $D$ dương. (Phân số thay đổi ra sao khi $c$ tăng?)
- *(d)* Vậy điều gì quyết định bao nhiêu carbon monoxide rời tầng cuối? Khi ấy các tầng khác làm gì?
- *(e)* Khí của @ex:rfm-tube-at-25-bar có $A = 0{,}802$, $C = 3{,}208$ và $D = 1{,}396$. Hãy thử lại rằng $c = 0{,}0196$ ứng với $K = 90$, hằng số ở 250 °C. Đó là bao nhiêu phần trăm của khí khô? (Trong đó vẫn còn 0,198 mol methane.)
:::
