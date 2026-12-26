---
title: Một chỗ trũng trên platinum
source: content/P7-electrochemistry/04-the-thin-layer/04-a-dip-on-platinum.md
source_hash: 4f3d6393
translator: agent:vi-2026-12
reviewed_by: ""
---

Phần của bút chì đến đây là xong. Bây giờ hãy đem câu hỏi 3 ở trang trước đến một kim loại thật. Đáy của chỗ trũng, đo ở nhiều nồng độ, phải cho một đường thẳng có độ dốc bằng một. Trong độ dốc này không có gì để chỉnh cho khớp. Ít có thuyết nào thử được sắc bén như vậy.

Với thuỷ ngân thì đúng. David Grahame đã đo lớp điện kép ở thuỷ ngân, và các số năm 1954 của ông cho độ dốc gần bằng một [@ojha2020]. Thuỷ ngân là chất lỏng, nên mặt của nó sạch và nhẵn, và trong một khoảng điện áp rộng không có gì phản ứng ở đó. Với platinum thì đến tận năm 2020 chưa ai thấy chỗ trũng. Rồi một nhóm ở Leiden pha được acid đủ loãng.

## Cả đường cong {#sec:lay-whole-curve}

Kasinath Ojha, Katharina Doblhoff-Dier và Marc Koper dùng một đơn tinh thể, cắt sao cho các nguyên tử trên mặt nó xếp như những viên bi trên bàn bi-a trước lúc bắt đầu chơi. Mặt này rộng 0,08 cm². Nó được treo trong perchloric acid 0,1 mmol/L. Điện áp đi lên rồi đi xuống với tốc độ 10 mV/s, và dòng điện được ghi lại [@ojha2022]. Các đường cong là dữ liệu mở [@ojha2022data].

::: figure fig:lay-loop-of-platinum {fig=p7-04-loop-of-platinum width=1}
Một vòng quét của một tinh thể platinum trong perchloric acid 0,1 mmol/L với tốc độ 10 mV/s. Nhánh trên là dòng điện của lượt đi lên. Ở bên trái, các nguyên tử hydrogen rời kim loại rồi trở lại. Ở bên phải, các nhóm OH làm như vậy. Trong khung cửa hẹp ở giữa, chỉ có lớp điện kép được nạp. Dữ liệu: Ojha, Doblhoff-Dier và Koper, CC BY 4.0. Chúng tôi lấy một giá trị cho mỗi 5 mV.
:::

Có ba vùng (@fig:lay-loop-of-platinum). Dưới khoảng 0,4 V, các nguyên tử hydrogen ngồi trên kim loại, và chúng đến rồi đi theo điện áp. Trên 0,6 V, nước để lại các nhóm OH trên đó. Cả hai đều là phản ứng, có electron đi qua ranh giới. Ở giữa là khung cửa dành cho ta. Nó chỉ rộng hơn 0,2 V một chút, và dòng điện ở đó nhỏ hơn mười lần.

Điện áp trong hình này đo so với một điện cực hydrogen *trong cùng một acid*. Chương 2 gọi đó là một cái thước khác (@sec:sit-rulers). Trong acid 0,1 mmol/L, mốc 0 của nó nằm thấp hơn mốc 0 thông thường 237 mV.

Muốn có điện dung, hãy dùng @eq:lay-scan. Khi đi lên, lớp nhận dòng điện $+Cv$, còn khi đi xuống là $-Cv$. Một dòng rò nhỏ thì cả hai lần đều cùng dấu. Vậy hãy lấy một nửa của hiệu, và dòng rò biến mất. Ở chỗ thấp nhất, kết quả là 0,042 µA:
$$ C_\mathrm{d} = \frac{I}{vA} = \frac{\qty{0.042e-6}{}}{\qty{0.010}{}\times\qty{0.08}{}} = 52\times10^{-6}\ \mathrm{F/cm^2} = 52\ \text{µF/cm}^2. $$ {#eq:lay-measured}

Vì sao phải chậm như thế? Nước này dẫn điện kém. Trước một mặt nhỏ như vậy, nó có khoảng 37 000 ôm. Khi đó $RC = \qty{0.15}{s}$, và ở 10 mV/s lớp điện kép chậm sau 1,5 mV. Ở 1 V/s, nó sẽ chậm sau 150 mV, và chỗ trũng sẽ chỉ là một vệt nhoè.

## Sáu lượng muối {#sec:lay-six-curves}

Bây giờ sodium perchlorate được cho vào, nhiều nhất là 5 mmol/L. Người ta chọn ion perchlorate vì nó không bám vào kim loại. Chỗ trũng đầy lên (@fig:lay-dip-fills-with-salt).

::: figure fig:lay-dip-fills-with-salt {fig=p7-04-dip-fills-with-salt width=1}
Điện dung của mặt platinum trong khoảng từ 0,45 đến 0,62 V, cho sáu lượng sodium perchlorate trong acid 0,1 mmol/L. Chỗ trũng ở gần 0,53 V. Với 5 mmol/L, nó biến mất, và thay vào đó là một chỗ gồ. Dữ liệu: Ojha, Doblhoff-Dier và Koper, CC BY 4.0. Chúng tôi lấy một nửa của hiệu giữa hai lượt rồi chia cho tốc độ và diện tích.
:::

*Vị trí* của chỗ trũng cho bạn biết một điều mà không vôn kế nào cho biết được. Đám mây có điện dung thấp nhất ở chỗ tường không mang điện tích.

::: definition def:lay-zero-charge (Thế tại điện tích 0) {lean="none: một định nghĩa"}
*Thế tại điện tích 0* của một điện cực trong một dung dịch là thế mà ở đó trên kim loại không có điện tích, $\sigma = 0$. Nó thuộc về kim loại, về mặt tinh thể của kim loại ấy, và về những gì nằm trên mặt đó.
:::

Với mặt này, nó là 0,53 V so với điện cực hydrogen trong cùng một acid. Đó là $0{,}53 - 0{,}24 = \qty{0.29}{V}$ trên thang thông thường. Các tác giả nói 0,30 V. Ba phương pháp khác đã cho 0,30 V trước khi có ai thấy chỗ trũng [@ojha2020]. Vậy vị trí thì đúng.

::: figure fig:lay-where-is-the-dip {fig=p7-04-where-is-the-dip width=1}
Chỗ trũng khi có thêm 0,1 mmol/L muối, đọc trên hai cái thước. Ở dưới: điện cực hydrogen trong cùng một acid. Ở trên: điện cực hydrogen chuẩn. Bên trái chỗ trũng, kim loại tích điện âm, bên phải thì tích điện dương.
:::

Hãy xem điều này nghĩa là gì. Mốc 0 của vôn kế không phải là mốc 0 của điện tích. Ở 0 V trên thang thông thường, platinum đã tích điện âm. Cũng trên thang ấy, mặt vàng có cùng kiểu sắp xếp có mốc 0 của điện tích ở gần 0,51 V [@ojha2020]. Hai kim loại ở cùng một thế có thể mang điện tích trái dấu. Chương 2 đã nhắc bạn rằng điện áp ở một ranh giới đơn lẻ thì không có ý nghĩa. Điện tích thì có.

## Còn độ lớn thì sao? {#sec:lay-and-the-size}

Ở đây thì thuyết trượt. Hãy so các giá trị ở 0,53 V.

| Muối thêm vào, mmol/L | tổng các ion, mmol/L | đo được, µF/cm² | đám mây gồm các điểm, µF/cm² | nối tiếp với 20, µF/cm² |
| --- | --- | --- | --- | --- |
| 0 | 0,1 | 54 | 2,3 | 2,0 |
| 0,1 | 0,2 | 61 | 3,2 | 2,8 |
| 0,3 | 0,4 | 79 | 4,6 | 3,7 |
| 0,5 | 0,6 | 97 | 5,6 | 4,4 |
| 1 | 1,1 | 112 | 7,6 | 5,5 |
| 5 | 5,1 | 139 | 16,3 | 9,0 |

Ở hàng đầu, số đo gấp 23 lần số của đám mây. Hai tụ điện nối tiếp luôn nhỏ hơn cái nhỏ hơn. Vậy không lớp cứng nào, dù lớn đến đâu, có thể nâng 2,3 lên 54.

Hay là có một thứ khác chạy bên cạnh lớp điện kép, một dòng rò chậm cũng tỉ lệ với $v$ như lớp ấy? Khi đó nó sẽ cộng thêm một lượng như nhau vào mỗi hàng. Hãy trừ 52 ở tất cả các hàng, để hàng đầu khớp. Hàng cuối vẫn còn 87, trong khi đám mây có 16. Cách này cũng không cứu được thuyết.

Đồ thị của câu hỏi 3 nói điều đó bằng một con số. Các điểm nằm gần một đường thẳng, và độ dốc của nó là 0,03. Thuyết đòi 1 (@fig:lay-measured-against-cloud).

::: figure fig:lay-measured-against-cloud {fig=p7-04-measured-against-cloud width=1}
Một chia cho điện dung ở 0,53 V, theo một chia cho điện dung của đám mây, cả hai tính bằng cm²/µF. Sáu chấm là số đo. Đường dốc là thuyết với một lớp cứng 20 µF/cm². Đường gần nằm ngang là đường thẳng khớp nhất với các chấm, và độ dốc của nó là 0,03. Dữ liệu như ở hình trước.
:::

Chuyện gì đang xảy ra? Những người đo các đường cong này đề xuất như sau. Có một lực yếu nào đó kéo ion của cả hai dấu về phía platinum. Khi ấy ở gần kim loại có nhiều ion hơn so với đám mây gồm các điểm, và chúng che chắn tốt hơn. Ngoài ra, nước ở sát kim loại đổi cách sắp xếp khi gần điện áp này, và điện tích dịch chuyển bên trong các phân tử góp thêm vào dòng điện [@ojha2022]. Mô hình của họ có cả hai hiệu ứng thì đi theo được các đường cong. Nhưng trong đó có những con số được chỉnh cho khớp, nên ta chỉ nói rằng mô hình *phù hợp với* các đường cong. Có người khác nhắc rằng việc hydrogen và OH đến rồi đi cũng có thể tạo ra một thung lũng như vậy [@schalenbach2025]. Câu hỏi này còn để ngỏ.

## Một muối khác {#sec:lay-another-salt}

Nếu chỉ có điện tích là đáng kể thì mọi muối có điện tích đơn đều phải cho kết quả như nhau. Với 0,3 mmol/L của bốn muối khác nhau, các đường cong gần nhau, nhưng không trùng nhau (@fig:lay-four-salts-one-dip). Với lithium, chỗ thấp nhất nằm ở 0,505 V, với sodium và potassium thì gần 0,53, còn với caesium thì gần 0,56. Đám mây trơn tru chỉ biết đến điện tích. Nó không phân biệt được lithium với caesium.

::: figure fig:lay-four-salts-one-dip {fig=p7-04-four-salts-one-dip width=1}
Cũng mặt platinum ấy với 0,3 mmol/L của bốn muối. Chỗ thấp nhất dịch dần từ lithium đến caesium. Độ cao thay đổi vài micrôfara từ lượt đo này sang lượt đo khác, nên hãy đọc vị trí, đừng đọc độ cao. Dữ liệu: Ojha, Doblhoff-Dier và Koper, CC BY 4.0.
:::

::: figure fig:lay-what-the-dip-does-not-say {fig=p7-04-what-the-dip-does-not-say width=1}
Ở đây cái gì đã đo, cái gì tính ra từ số đo, và cái gì còn để ngỏ.
:::

Ta giữ lại điều gì? Vị trí của chỗ trũng là dấu hiệu chắc chắn của điện tích 0, nếu không có phản ứng nào ở gần. Việc muối lấp đầy chỗ trũng cho thấy các ion trong nước chính là bản cực thứ hai. Với thuỷ ngân, cả độ lớn cũng đúng. Với platinum thì không. Mô hình của chương này là lời đầu tiên về lớp điện kép, chưa phải lời cuối cùng. Trong phần còn lại của tập này, ta cần ba điều từ nó: lớp có vài chục micrôfara trên mỗi xentimét vuông, nó đầy trong thời gian $RC$, và trong muối đặc thì các vôn nằm sát kim loại. Cả ba đều đứng vững sau phép thử với platinum.

::: check chk:a-dip-on-platinum
1. Vì sao ta lấy một nửa của hiệu giữa lượt đi lên và lượt đi xuống, mà không chỉ lấy lượt đi lên?
2. Ở 0,30 V trong @fig:lay-loop-of-platinum, dòng điện lớn gấp mười lần ở 0,53 V. Ở đó lớp điện kép có tốt gấp mười lần không?
3. Có người phát hiện diện tích của tinh thể là 0,16 cm² chứ không phải 0,08. Trong ba thứ sau, thứ nào thay đổi: vị trí của chỗ trũng, các giá trị trong bảng, độ dốc 0,03?
4. Ở 0,45 V trên cái thước dưới, điện tích của kim loại mang dấu gì?
:::
