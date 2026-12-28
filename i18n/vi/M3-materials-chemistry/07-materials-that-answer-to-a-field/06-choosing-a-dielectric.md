---
title: Chọn một chất điện môi
source: content/M3-materials-chemistry/07-materials-that-answer-to-a-field/06-choosing-a-dielectric.md
source_hash: 3b33419d
translator: agent:vi-2026-12
reviewed_by: ""
---
Trong ngăn kéo của một xưởng sửa chữa có hai tụ điện in cùng một con số, 100 nF. Một cái lớn bằng hạt gạo, cái kia lớn bằng móng tay. Ai lại đi mua cái lớn?

## Giữ được nhiều, hay lúc nào cũng như nhau {#sec:fie-choose}

Con số in trên tụ điện đúng cho một căn phòng mát và một điện áp nhỏ. Hãy làm cả hai ấm lên đến 85 °C. Cái lớn, có lớp màng nhựa, vẫn còn 100 nF, sai khác chỉ vài phần trăm [@wikipediafilmcapacitor2026]. Cái nhỏ có thể đã mất một nửa.

Các nhà sản xuất xếp tụ điện gốm thành từng hạng, và mỗi hạng là một lời hứa [@wikipediaceramiccapacitor2026].

| Hạng và mã chữ | Chất rắn | Hằng số điện môi | Lời hứa |
| :----------- | :-------------------- | :----------- | :------------------------------------- |
| 1, C0G | các oxide chỉ ngả đi | 6 đến 200 | ±0,54 % từ −55 đến 125 °C |
| 2, X7R | phần lớn là barium titanate | vài nghìn | ±15 % từ −55 đến 125 °C |
| 2, Y5V | barium titanate, gần đỉnh của nó | nhiều nghìn hơn | +22 % đến −82 % từ −30 đến 85 °C |

*Table: Ba lời hứa của nhà sản xuất. Phần nói về chất rắn là lời của chúng tôi.*

::: figure fig:fie-much-or-steady {fig=m3-07-much-or-steady width=1}
Khoảng mà mỗi lời hứa cho phép, theo nhiệt độ. Các đường là giới hạn suy ra từ mã chữ của hạng, không phải đường cong đo được.
:::

Hãy đọc dòng cuối hai lần. Được phép xuống đến trừ 82 phần trăm. Một chi tiết bán ra với số 100 nF có thể chỉ còn 18 nF trong một ngày nóng mà vẫn được coi là tốt. Vì sao có người mua nó? Vì nó nhỏ, và vì có những công việc không để ý đến điều đó.

Cả hai mặt ấy từ đâu ra? @sec:fie-too-warm đã nói với bạn. Trong barium titanate, ion nằm lỏng lẻo, ở gần chỗ chuyển dạng, nên một điện trường nhỏ cũng làm nó dịch xa. Điều đó cho con số hàng nghìn. Nhưng "ở gần chỗ chuyển dạng" cũng có nghĩa là vài độ đã đáng kể. *Cùng một sự lỏng lẻo làm nó mạnh và làm nó không ổn định.* Bạn không mua được điều này mà bỏ lại điều kia.

Còn cái giá thứ hai. Hằng số điện môi lớn là lời hứa cho điện trường nhỏ. Ion ở trong thung lũng có thể đi đến sườn của thung lũng, và không xa hơn bao nhiêu. Hãy xem có thể tin con số 3000 đến đâu. Ở 35 MV/m, nó có nghĩa là độ phân cực 0,93 C/m². Một tinh thể mà *mọi* ô mạng chỉ cùng một hướng cũng chỉ có khoảng 0,26 (@ex:fie-polarization). Vậy ở điện trường này, con số ấy hẳn đã nhỏ đi rất nhiều. Tụ điện hạng 2 quả thật mất bớt điện dung khi điện áp tăng, và người làm mạch cẩn thận thì xem đường cong trước khi xem con số in.

Vậy trước hết hãy hỏi về công việc.

- *Giữ điện áp của một con chip không đổi.* Tụ điện nên giữ được nhiều và nằm sát con chip. Nó giữ 60 hay 100 phần trăm thì cũng không khác mấy. Hạng 2.
- *Định tần số của máy thu thanh hoặc nhịp của đồng hồ.* Nó phải lúc nào cũng như nhau. Hạng 1, hoặc màng nhựa.
- *Nghe một âm thanh nhỏ.* Barium titanate cũng dài ra và ngắn lại trong điện trường, và theo chiều ngược lại thì nó biến sự rung lắc thành điện áp. Một tụ điện hạng 2 trong máy khuếch đại có thể nghe thấy tiếng gõ lên vỏ máy [@wikipediaceramiccapacitor2026]. Hạng 1.

## Chứa được bao nhiêu năng lượng {#sec:fie-energy}

Ở Tập P7 bạn đã có công thức cho năng lượng trong tụ điện, $\tfrac12 CU^2$. Hãy thay $C = \varepsilon_0\varepsilon_\mathrm{r}A/d$ và $U = \mathcal{E}d$ vào:

$$ W = \tfrac12\,\varepsilon_0\varepsilon_\mathrm{r}\frac{A}{d}\,\mathcal{E}^2d^2 = \tfrac12\,\varepsilon_0\varepsilon_\mathrm{r}\mathcal{E}^2 \times Ad . $$ {#eq:fie-energy}

$Ad$ là thể tích của chất rắn. Vậy mỗi mét khối chứa $\tfrac12\varepsilon_0\varepsilon_\mathrm{r}\mathcal{E}^2$. Hằng số điện môi được tính một lần, còn điện trường được tính *hai lần*. Một chất rắn ngả ít nhưng chịu được điện trường lớn có thể thắng.

Điều đó dẫn đến câu hỏi cuối cùng của chương. Điện trường được phép lớn đến đâu?

## Điện trường đánh thủng {#sec:fie-breaks}

::: definition def:fie-breakdown (Sự đánh thủng điện môi) {lean="none: một định nghĩa"}
**Sự đánh thủng điện môi** là điều xảy ra khi điện trường trong một chất cách điện lớn đến mức chất ấy bắt đầu dẫn điện, đột ngột và dọc theo một đường hẹp. Điện trường mà ở đó điều này xảy ra là *độ bền điện*, tính bằng megavôn trên mét.
:::

::: figure fig:fie-field-breaks {fig=m3-07-field-that-breaks width=1}
Một lớp mỏng có một khuyết tật nhỏ. Những electron đầu tiên thoát ra ở đó, mỗi electron làm những electron khác thoát ra, và một đường cháy xuyên qua. Vẽ theo một lời mô tả.
:::

Trong chất rắn nào cũng có vài electron tự do. Trong điện trường nhỏ, chúng va chạm dọc đường và không gây hại gì. Trong điện trường lớn, giữa hai lần va chạm một electron nhận nhiều năng lượng đến mức nó đánh bật electron tiếp theo ra. Bây giờ có hai, rồi bốn. Một con đường mở ra, và nó bắt đầu ở một khuyết tật: một vết nứt, một bọt khí, một hạt lạ [@wikipediaelectricalbreakdown2026]. Trong nhựa, con đường ấy cháy thành than và để lại một sợi carbon, từ đó về sau dẫn điện. Chi tiết ấy coi như bỏ.

Dây xích đứt ở mắt yếu nhất (bạn đã gặp điều này ở Chương 4 với các vết nứt). Một lớp mỏng bị thủng ở chỗ xấu nhất của nó. Vì thế màng mỏng có độ bền điện lớn hơn nhiều so với một khối dày bằng cùng chất rắn, vì nó có ít chỗ hơn cho những điểm xấu. Một màng silica dày khoảng một phần nghìn milimét chịu được khoảng 500 MV/m, còn không khí chỉ chịu 3 MV/m [@wikipediadielectric2026].

| Chất rắn | $\varepsilon_\mathrm{r}$ | Điện trường lớn nhất, MV/m | Năng lượng, J trong 1 dm³ |
| :-------------------- | --: | --: | --: |
| không khí | 1 | 3 | 0,04 |
| polyethylene, miếng dày | 2,25 | 19 | 3,6 |
| polyethylene, màng tốt nhất | 2,25 | 160 | 255 |
| PTFE, màng tốt nhất | 2,1 | 173 | 280 |
| mica | 5 | 118 | 310 |
| silica, màng 1 µm | 3,9 | 500 | 4300 |

*Table: Năng lượng ở điện trường đánh thủng, tính bằng @eq:fie-energy. Hằng số điện môi lấy từ [@wikipediapermittivity2026], điện trường lấy từ [@wikipediadielectric2026]; với mica chúng tôi lấy 5 trong khoảng từ 3 đến 6. Không nhà sản xuất nào đến gần những điện trường này. Một chi tiết thật chỉ được dùng ở một phần nhỏ của chúng, và dây nối cùng vỏ cũng chiếm chỗ.*

Dòng đầu và dòng cuối khác nhau một trăm nghìn lần. Gần như tất cả là nhờ điện trường.

*Còn barium titanate?* Trang về tụ điện gốm có những lớp dày khoảng nửa phần nghìn milimét ở 35 MV/m [@wikipediaceramiccapacitor2026]. Nếu hằng số điện môi vẫn là 3000 thì ta tính ra 16 000 J trong 1 dm³. Nhưng ở trên bạn đã thấy là nó không giữ được như thế. Khi mọi ô mạng chỉ cùng một hướng, một mét khối không thể nhận qua việc ngả quá khoảng $\tfrac12 \times 0{,}26 \times 35 \times 10^{6} = 4{,}6 \times 10^6$ J, tức là 4600 J trong 1 dm³. Con số thật còn thấp hơn thế. Công thức đúng, con số đưa vào cũng đúng, mà kết quả lại vô nghĩa, vì con số ấy được đo ở một chỗ khác.

Vậy những tụ điện thay được pin ở đâu? Hãy nhìn vào đơn vị. Dòng tốt nhất của bảng là 4,3 kJ cho một lít chất rắn, ở giây phút cuối cùng của nó. Một viên pin lithium trong cửa hàng cho 540 kJ trên mỗi *kilôgam* (@sec:pwr-energy-and-power). Một lít silica nặng 2,2 kg, vậy tính theo khối lượng, viên pin chứa nhiều hơn hai trăm lần. Mà một chi tiết đem bán phải làm việc nhiều năm ở điện trường thấp hơn nhiều so với điện trường đánh thủng nó, và còn phải mang theo kim loại và vỏ của nó. Tụ điện làm tốt hơn pin ở một điều khác: nó đưa ra tất cả những gì nó có trong một thoáng. Điều đó hữu ích, và cũng nguy hiểm. Tụ điện trong một thiết bị có thể vẫn còn đầy sau khi đã rút phích cắm. Không ai mở thiết bị ra để xem chúng.

## Trở lại với điện thoại: tantalum {#sec:fie-tantalum}

Ở @sec:phn-five-jobs, một trong năm chi tiết là tụ điện, và tantalum được nêu tên cho nó. Bây giờ bạn hỏi được câu hỏi nằm phía sau. Tantalum là một *kim loại*. Dòng điện đi qua nó, vậy nó không thể đứng giữa hai tấm. Nó làm gì trong một tụ điện?

Nó khoác một lớp da. Tantalum tự phủ lên mình oxide của nó, $\ce{Ta2O5}$, như nhôm tự phủ alumina. Kim loại là một tấm, và chính oxide của nó là chất điện môi. Trang về loại tụ này cho oxide ấy hằng số điện môi 27 và điện trường lớn nhất 625 MV/m [@wikipediatantalumcapacitor2026]. Con số 27 trông thật nghèo nàn bên cạnh hàng nghìn của barium titanate. Nhưng hãy nhìn lại @eq:fie-capacitor. Có ba chỗ để tác động, và hai chỗ kia còn tự do: diện tích lớn và khoảng cách nhỏ. Kim loại ở đây là một miếng xốp đầy lỗ rỗng, nên một mặt rộng nằm gọn trong một hạt nhỏ. Và lớp da thì mỏng.

*Mỏng bao nhiêu?* Trang ấy kể về một chi tiết 220 µF dùng cho 6 V, có mặt trong rộng khoảng 346 cm². Thế là hơn nửa tờ giấy văn phòng. Phương trình cho

$$ d = \frac{\qty{8.854e-12}{} \times 27 \times \qty{0.0346}{}}{220 \times 10^{-6}} = \qty{3.8e-8}{m} , $$

tức là 38 nm. Ở 6 V, điện trường trong lớp da này là 160 MV/m, một phần tư điện trường lớn nhất. Dù vậy, nó đã gấp 160 lần mức 1 MV/m mà chúng ta dùng để so sánh các chất rắn trong chương này.

Vậy hai chất rắn cùng đáp lại một mục đích, "nhỏ". Barium titanate ngả nhiều. Tantalum có lớp da ngả ít hơn, nhưng lớp da ấy rất rộng, và nó mỏng. Lớp da này không có đỉnh ở một nhiệt độ nào, vì các ion của nó chỉ ngả đi. Tụ điện tantalum được dùng ở những chỗ mà điện dung phải giữ nguyên [@wikipediatantalumcapacitor2026]. Tất cả những điều này được học trên giấy. Chi tiết trong điện thoại cứ ở yên chỗ của nó.

## Bốn câu hỏi {#sec:fie-four-questions}

Bây giờ bạn có thể hỏi một chất điện môi về lí lịch của nó. Công việc quyết định câu trả lời nào quan trọng nhất.

1. Nó ngả nhiều đến đâu? ($\varepsilon_\mathrm{r}$)
2. Nó có giữ nguyên như thế khi ấm lên, khi điện áp tăng, và sau mười năm không?
3. Nó chịu được điện trường lớn bao nhiêu, ở bề dày mà bạn cần?
4. Nó mất bao nhiêu thành nhiệt khi điện trường đổi chiều qua lại?

Điện thoại cần một chi tiết cho mỗi câu trả lời: những khối gốm nhỏ hạng 2 cho câu hỏi thứ nhất, vài khối hạng 1 cho câu thứ hai, một hạt tantalum ở chỗ phải có nhiều điện tích trong ít không gian, một lớp oxide mỏng trong mỗi công tắc của con chip cho câu thứ ba (Tập M11). Và trên tất cả là một tấm kính mà bạn chạm vào suốt ngày.

::: check chk:fie-choosing-a-dielectric
1. Một lớp mỏng đi một nửa mà điện áp vẫn thế. Điện dung, điện trường và năng lượng trong một xentimét khối thay đổi thế nào?
2. Trong mạch của một máy theo dõi nhịp tim, một tụ điện định thời gian giữa hai lần lấy mẫu. Người mua hàng tìm được một cái nhỏ hơn mười lần, có mã chữ Y5V. Bạn nói gì?
3. Một màng nhựa 1 µm chịu được 160 V. Có thể nói rằng một khối 1 cm chịu được 1,6 triệu vôn không?
:::
