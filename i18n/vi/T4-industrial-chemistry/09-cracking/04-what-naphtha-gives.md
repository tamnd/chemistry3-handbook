---
title: Naphtha cho ra những gì
source: content/T4-industrial-chemistry/09-cracking/04-what-naphtha-gives.md
source_hash: 4e76120f
translator: agent:vi-2026-12
reviewed_by: ""
---

Ethane (etan) đi cùng khí thiên nhiên, và ở đâu nhiều khí thiên nhiên thì ở đó có nhà máy cracking dùng ethane. Các vùng khác làm cracking *naphtha*. Đó là một chất lỏng nhẹ từ nhà máy lọc dầu, một hỗn hợp giống như xăng thô, với khoảng năm đến mười nguyên tử carbon trong mỗi phân tử. Lò cracking naphtha cũng làm ra ethene (etilen). Nhưng nó còn làm ra nhiều thứ khác nữa, và bạn có thể đoán trước là những gì.

## Cắt ở bên cạnh electron {#sec:crk-cut-beside}

Hãy lấy heptane (heptan), một mạch bảy nguyên tử carbon. Một gốc tự do đã giật mất của nó một nguyên tử hydrogen (hiđro). Điều xảy ra sau đó tuỳ vào electron độc thân nằm *ở đâu*, và quy tắc là quy tắc của @sec:crk-chain: đứt ở bên cạnh, không đứt ngay tại chỗ.

- *Electron nằm ở carbon đầu mạch.* Mạch cắt rời một mảnh hai nguyên tử carbon, và đó là ethene. Phần còn lại là một gốc ngắn hơn, electron lại nằm ở đầu mạch. Thế là nó cắt tiếp.
- *Electron nằm ở carbon thứ hai.* Mạch cắt rời một mảnh *ba* nguyên tử carbon, và đó là propene (propilen). Sau đó phần còn lại tiếp tục cho ethene.

::: example ex:crk-cut-heptane (Heptane có thể cho bao nhiêu ethene?)
*Câu hỏi.* Một gốc heptyl có electron ở đầu mạch tự cắt mình đến hết mức có thể. Tính theo khối lượng thì ra những gì?

*Các nhát cắt.* $\ce{C7} \to \ce{C2H4} + \ce{C5} \to 2\,\ce{C2H4} + \ce{C3} \to 3\,\ce{C2H4} + \ce{CH3^.}$. Gốc methyl lấy một hydrogen của phân tử heptane bên cạnh và đi ra dưới dạng methane (metan).

*Các con số.* Heptane có 100,2 g/mol. Ba ethene là 84,2 g, và một methane là 16,0 g. Vậy tốt nhất là 84 phần trăm ethene và 16 phần trăm methane theo khối lượng.

*So sánh.* Người ta đã cracking heptane trong một thiết bị phản ứng nhỏ ở phòng thí nghiệm, tại 820 °C trong khoảng 0,2 s. Nó cho 61 phần trăm ethene, 12 phần trăm methane và 13 phần trăm propene [@petru2023].

*Nhìn lại.* Quy tắc cho đúng độ lớn và đúng thứ tự. Phần propene cho thấy nhiều gốc đã có electron ở một nguyên tử carbon khác.
:::

Một phân tử mạch vòng thì cư xử khác. Cắt một cái vòng một lần, và nó vẫn liền một mảnh. Trong cùng điều kiện, cyclohexane (xiclohexan) chỉ cho 29 phần trăm ethene, nhưng cho 23 phần trăm buta-1,3-diene (butađien) và 4 phần trăm benzene (benzen). Với heptane, hai con số này là 4 và 1 phần trăm. Vậy naphtha có nhiều vòng thì cho nhiều *hydrocarbon thơm* và nhiều diene hơn.

> **Hai sản phẩm phải dè chừng.** Buta-1,3-diene dễ cháy và có thể gây ung thư [@pubchem2026]. Benzene làm tăng nguy cơ bệnh bạch cầu [@ncibenzene2024]. Nhà máy cracking làm ra cả hai, và cả hai ở lại trong những đường ống kín. Chúng không dành cho nhà bếp, nhà để xe hay trường học.

## Bốn nguyên liệu trong một bảng {#sec:crk-four-feeds}

@fig:crk-feeds-and-yields so sánh ba nguyên liệu, và bảng có thêm nguyên liệu thứ tư. Mọi con số là phần trăm *theo khối lượng* của nguyên liệu, không phải theo số mol. Nhà máy dùng nguyên liệu hỗn hợp không có cách nào khác, vì không ai đếm được số mol của naphtha.

| Từ 100 kg | ethane | propane | naphtha | gas oil |
| --- | ---: | ---: | ---: | ---: |
| ethene | 76 | 42 | 31 | 23 |
| propene | 3 | 16 | 16 | 14 |
| các phân tử có bốn nguyên tử carbon | 2 | 5 | 9 | 9 |
| methane | 6 | 28 | 17 | 11 |
| hydrogen | 9 | 2 | 2 | 1 |
| phần còn lại, đa số là chất lỏng | 4 | 7 | 25 | 42 |

Các con số lấy từ một báo cáo về các nhà máy ở Hoa Kỳ [@doeethylene2000]. Phần còn lại là do chúng tôi lấy 100 trừ đi những thứ khác. Ethane chưa phản ứng đã được đưa đi thêm vòng nữa trước khi có ai đếm. Chúng tôi in các con số đúng như chúng đứng trong báo cáo. Nhưng có một con số ở cột thứ nhất không thể đúng, và @exr:crk-one-number-is-wrong để bạn tìm ra nó bằng cách tính sổ các nguyên tử.

::: figure fig:crk-feeds-and-yields {fig=t4-09-feeds-and-yields width=1}
100 kg mỗi nguyên liệu cho ra những gì. Số liệu: [@doeethylene2000].
:::

Hãy đọc cột thứ nhất trước. Ethane cho gần như một sản phẩm duy nhất. Gốc của nó chỉ có một hydrogen ở cạnh electron, nên chẳng có mấy thứ khác để cắt. Vì thế hydrogen ở cột ấy cao, còn ở các cột kia thì thấp.

Bây giờ hãy đọc hàng propene. Ethane hầu như không cho chút nào. Propane và naphtha cho 16. Hàng nhỏ bé này đã làm chuyển dịch cả một ngành công nghiệp. Ở nơi có ethane rẻ xuất hiện, các nhà máy cracking đổi nguyên liệu, và thế giới bắt đầu thiếu propene và hydrocarbon thơm [@zanonzotin2024]. Phần propene thiếu phải được làm trong những nhà máy riêng.

::: example ex:crk-naphtha-tonne (Bạn đồng hành của một tấn)
*Câu hỏi.* Một tấn ethene cần bao nhiêu naphtha, và những gì đi cùng nó? Hãy so sánh với ethane.

*Naphtha.* 31 phần trăm là ethene, nên $1/0{,}31 = 3{,}2$ t naphtha đi vào. Đi cùng ethene có 0,52 t propene, 0,29 t phân tử có bốn nguyên tử carbon, 0,55 t methane, 0,06 t hydrogen và 0,81 t phần còn lại.

*Ethane.* $1/0{,}76 = 1{,}3$ t ethane đi vào. Đi cùng ethene là hydrogen của nó, 0,07 t theo phương trình, rồi 0,08 t methane, 0,04 t propene và 0,03 t phân tử có bốn nguyên tử carbon.

*Nhìn lại.* Với mỗi tấn ethene, nhà máy dùng naphtha làm ra 2,2 t bạn đồng hành. Nếu không ai mua đám bạn ấy thì ethene thành đắt. Vì thế một nhà máy như vậy đứng ở giữa các khách hàng của nó, còn nhà máy dùng ethane có thể đứng ở nơi ít hàng xóm.
:::

## Nhẹ tay và mạnh tay {#sec:crk-mild-and-hard}

Với cùng một nguyên liệu, nhà máy vẫn còn một lựa chọn. Nó có thể cracking mạnh tay hoặc nhẹ tay.

::: definition def:crk-severity (Độ khắc nghiệt của cracking) {lean="none: đây là một định nghĩa, không có gì để chứng minh"}
**Độ khắc nghiệt của cracking** cho biết nguyên liệu đã vỡ đến đâu khi rời lò. Nhiệt độ cao hơn và thời gian dài hơn đều làm cracking khắc nghiệt hơn. Nhà máy theo dõi nó bằng tỉ số P/E, tức số tấn propene cho mỗi tấn ethene; tỉ số này giảm khi cracking khắc nghiệt hơn.
:::

@fig:crk-mild-and-hard cho thấy heptane sau một thời gian ngắn và sau một thời gian dài hơn ở cùng nhiệt độ.

::: figure fig:crk-mild-and-hard {fig=t4-09-mild-and-hard width=1}
Heptane ở 820 °C, sau khoảng 0,1 s và sau khoảng 0,2 s, đo trong một thiết bị phản ứng nhỏ ở phòng thí nghiệm, không có hơi nước như trong nhà máy. Số liệu: Bảng 2 của [@petru2023].
:::

Ethene, methane và benzene tăng lên. Propene và butadiene *giảm xuống*, dù nhiều heptane hơn đã phản ứng. Chúng cũng là những ga dọc đường, và tàu của chúng rời ga sớm hơn. P/E giảm từ 0,25 xuống 0,21.

Vậy nhà máy muốn có propene thì cracking naphtha nhẹ tay, còn nhà máy muốn có ethene thì cracking mạnh tay. Không thể được cả hai. Độ khắc nghiệt là một cái núm vặn mà phía nào cũng có giá phải trả.

::: figure fig:crk-check-more-propene {fig=t4-09-check-more-propene width=0.87}
Cho câu hỏi 3. Hai cái núm, và bốn cách vặn.
:::

::: check chk:what-naphtha-gives
1. Gốc $\ce{CH3-CH^.-CH2-CH2-CH3}$ có electron độc thân ở carbon thứ hai. Khi mạch bị cắt, nó cho hai sản phẩm nào?
2. Vì sao ethane cho ít propene đến thế?
3. Một nhà máy dùng nguyên liệu ethane cần thêm propene (@fig:crk-check-more-propene). Cách vặn nào giúp được nhiều, và cách nào hầu như không giúp gì?
4. Trong hai mẫu heptane, một mẫu cho P/E = 0,30 và mẫu kia cho 0,20. Mẫu nào đã được cracking mạnh tay hơn?
:::
