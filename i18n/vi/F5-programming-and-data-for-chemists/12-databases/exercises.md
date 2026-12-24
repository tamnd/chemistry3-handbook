---
title: Bài tập
source: content/F5-programming-and-data-for-chemists/12-databases/exercises.md
source_hash: cf0ad53b
translator: agent:vi-2026-12
reviewed_by: ""
---

Bài nào cũng làm được bằng bút chì. Các khối lượng tính bằng g/mol: H 1,008; C 12,011; O 15,999; Na 22,990; Si 28,085; Cl 35,45. Khối lượng riêng cần công thức $\rho = Z M / (0{,}602214\, V)$, với $V$ tính bằng Å³, và kết quả ra g/cm³ (@law:dbs-density). Các chất có mặt ở đây dưới dạng những cái tên trong danh sách. Không bài nào là lí do để mua hay trộn một chất.

## Những bước đầu tiên

::: exercise exr:dbs-twelve-numbers {level=1 kind=computation}
@fig:dbs-problem-twelve có mười hai chất trong bếp và trong phòng tắm, kèm số CAS của chúng. Hai con số đã bị gõ sai.

(a) Thử sáu số đầu trên giấy.

(b) Tìm ra cả hai con số sai. Với mỗi số, hãy nói chữ số cuối cần là gì và ở đó đang có gì.

(c) Cả hai lần đều là hai chữ số cạnh nhau đổi chỗ. Đáng lẽ đó phải là những con số nào?

(d) Một người bạn chữa ngay cả hai con số trong danh sách. Trước đó, bạn ấy nên làm gì?
:::

::: figure fig:dbs-problem-twelve {fig=f5-12-problem-list-of-twelve width=0.85}
Dùng cho @exr:dbs-twelve-numbers. Mười hai cái tên và mười hai con số. Hai con số sai, và chính chúng tôi đã làm cho chúng sai.
:::

::: exercise exr:dbs-read-status {level=1 kind=context views=true}
Một chương trình hỏi xin năm bản ghi về muối ăn và nhận được các ba chữ số sau: 200, 301, 404, 429, 500.

(a) Sau mỗi câu trả lời, chương trình của @sec:dbs-status làm gì?

(b) Vẽ hai máy tính với một đường nối giữa chúng, như trong @fig:dbs-question. Dưới mỗi trường hợp, hãy viết phải đổi một điều gì đó trên máy tính nào trong hai máy.

(c) Bên cạnh hình ấy, vẽ cái lọ muối và vài ion của nó. Khi chương trình nhận được 404, điều gì xảy ra với cái lọ và với các ion?

(d) Trong những trường hợp nào thì hỏi lại đúng địa chỉ ấy là có ích, và khi nào nên hỏi?
:::

::: exercise exr:dbs-read-record {level=1 kind=context}
Đây là một bản ghi viết bằng JSON. Nó do chúng tôi bịa ra.

```text
{"number": "7647-14-5", "name": "salt",
 "property": "solubility in water", "value": 36.0,
 "unit": "g", "temperature": "25 °C",
 "source": "our old database", "licence": ""}
```

Bản ghi nói về độ tan của muối trong nước, và nguồn ghi là "cơ sở dữ liệu cũ của chúng tôi".

(a) Trong bảy thứ của @sec:dbs-fields, những thứ nào có ở đây, những thứ nào thiếu hoặc vô dụng?

(b) Đơn vị chỉ viết "g". Nó có thể mang hai nghĩa khác nhau nào?

(c) Chữ số cuối của số CAS có khớp không? Điều đó cho bạn biết gì về con số 36.0?

(d) Viết hai câu hỏi gửi người trông coi cơ sở dữ liệu này.
:::

::: exercise exr:dbs-records-in-a-day {level=1 kind=computation}
Một nơi yêu cầu các chương trình nghỉ 2 s sau mỗi câu trả lời. Mỗi câu trả lời mất 0,5 s.

(a) Trong một ngày, một chương trình lấy được bao nhiêu bản ghi?

(b) Vào tháng 12 năm 2026, Crystallography Open Database có 535 110 mục. Một chương trình cần bao nhiêu ngày để lấy hết?

(c) Nhiều nơi cho tải cả bộ sưu tập thành một tệp lớn. Vì sao cách ấy tốt hơn cho cả hai bên?
:::

## Thêm một ý nữa

::: exercise exr:dbs-always-found {level=2 kind=derivation}
Ở Tập F4 bạn đã thấy tổng phát hiện gần như mọi lần hai chữ số *cạnh nhau* đổi chỗ. Còn hai chữ số đứng xa nhau hơn thì sao?

(a) Chữ số $a$ đứng ở vị trí $m$ và chữ số $b$ ở vị trí $n$. Có người cho chúng đổi chỗ. Hãy chỉ ra rằng tổng thay đổi $(m - n)(b - a)$.

(b) Khi nào thì không ai nhận ra?

(c) Trong 7732-18-5, hãy tìm hai chữ số có thể đổi chỗ mà chuông không reo. Không chữ số nào trong hai chữ số ấy là chữ số cuối. Hãy thử con số mới.

(d) Một lần đổi chỗ như vậy có thể lọt qua với khoảng cách nhỏ nhất là bao nhiêu?
:::

::: exercise exr:dbs-salt-cell {level=2 kind=computation}
@fig:dbs-problem-density có một bản ghi của muối mỏ. Chúng tôi đã cài vào đó một con số sai.

(a) Tính khối lượng riêng từ thể tích, $Z$ và khối lượng mol. So nó với khối lượng riêng đo bằng cân.

(b) Ô mạng của muối mỏ là một hình lập phương. Tính thể tích của nó từ cạnh.

(c) Con số nào sai, và có lẽ chuyện gì đã xảy ra?

(d) Giả sử bản ghi chỉ có thể tích mà không có cạnh. Khi ấy bạn còn nói được gì, và không nói được gì?
:::

::: figure fig:dbs-problem-density {fig=f5-12-problem-density width=0.8}
Dùng cho @exr:dbs-salt-cell. Cạnh lấy từ Swanson và Fuyat [@swanson1953], còn khối lượng riêng đo bằng cân lấy từ PubChem [@pubchemsalt2026]. Một trong những con số còn lại đã bị chúng tôi đổi.
:::

::: exercise exr:dbs-two-meanings {level=2 kind=context}
Hai cửa hàng ghép hai danh sách hàng của mình. Cả hai đều có một dòng "soda". Cửa hàng A viết "soda, 84,006 g/mol, 144-55-8". Cửa hàng B viết "soda, 105,988 g/mol, 497-19-8".

(a) Thử cả hai con số. Tính khối lượng của $\ce{NaHCO3}$ và của $\ce{Na2CO3}$. Soda nào là soda nào?

(b) Một chương trình ghép hai danh sách theo tên và giữ khối lượng đầu tiên nó gặp. Khách của cửa hàng B sẽ đọc thấy gì trên nhãn? Đó có phải chỉ là một lỗi nhỏ không? Hãy nghĩ xem hai chất ấy dùng để làm gì.

(c) Cửa hàng thứ ba gửi đến một dòng có chữ "soda" mà không có số. Bạn làm gì với dòng ấy?
:::

::: exercise exr:dbs-million-records {level=2 kind=estimation}
Bạn định làm một cái kho cho một triệu bản ghi như bản ghi của nước trong @sec:dbs-two-programs.

(a) Ước lượng độ dài của một bản ghi, tính bằng byte. Cả kho lớn bao nhiêu?

(b) Trên nhiều máy tính, mỗi tệp chiếm ít nhất 4096 byte trên đĩa, dù nó ngắn đến đâu. Nếu mỗi bản ghi là một tệp thì bây giờ kho lớn bao nhiêu?

(c) Hỏi cho hết chừng ấy bản ghi thì mất bao lâu, nếu nghỉ một giây và mỗi câu trả lời mất 0,1 s?

(d) Con số nào trong ba con số cho bạn biết đây là một kế hoạch tồi? Thay vào đó bạn sẽ làm gì?
:::

::: exercise exr:dbs-missing-row {level=2 kind=data}
Một trường học có hai danh sách về tủ hoá chất của mình. Danh sách thứ nhất đếm các chai, danh sách thứ hai cho biết chúng đứng ở đâu. Cả hai danh sách đều do chúng tôi bịa ra.

| Số | Số chai | | Số | Ngăn |
| ------------ | -- | -- | ------------ | -- |
| 7647-14-5 | 3 | | 57-50-1 | B |
| 144-55-8 | 2 | | 77-92-9 | B |
| 57-50-1 | 1 | | 471-34-1 | C |
| 77-92-9 | 1 | | 7647-14-5 | A |
| 56-81-5 | 1 | | 56-81-05 | D |
| 57-13-6 | 2 | | 144-55-8 | A |

(a) Ghép hai danh sách theo số, bằng @alg:dbs-merge. Những cặp nào hiện ra, và mỗi bên còn thừa những khoá nào?

(b) Làm phép đếm của bước 5.

(c) Có hai khoá lẻ loi thật ra thuộc về nhau. Đó là hai khoá nào, và bạn chứng minh điều đó bằng cách nào?

(d) Một chương trình chỉ đưa cho bạn các cặp mà không nói thêm lời nào. Thầy giáo cộng số chai và được 7. Thật ra có bao nhiêu chai?
:::

::: exercise exr:dbs-two-rules {level=2 kind=context}
Một nơi có hai trang nói về các chương trình. Trang quy định của nó, `/robots.txt`, không đóng cửa chỗ nào. Nhưng trang "Điều khoản sử dụng" viết: "Xin đừng thu thập dữ liệu của chúng tôi bằng chương trình. Nếu cần nhiều bản ghi, hãy viết thư cho chúng tôi." Nơi này do chúng tôi bịa ra.

(a) @alg:dbs-ask tìm thấy gì, nếu nó chỉ đọc trang thứ nhất?

(b) Bạn làm theo trang nào trong hai trang, và vì sao?

(c) Bạn cần 300 bản ghi cho một bài làm ở trường. Hãy viết lá thư, nhiều nhất là năm câu. Bạn kể với họ điều gì, và bỏ ra ngoài điều gì?
:::

## Xa hơn một bước

::: exercise exr:dbs-two-solubilities {level=3 kind=data}
Ba danh sách cho biết độ tan của đường trong nước ở 25 °C. Danh sách A có 2120, danh sách B có 68,0, và danh sách C có 2,12. Không danh sách nào ghi đơn vị. Giá trị của danh sách A là có thật, lấy từ PubChem [@pubchemsolubility2026], còn hai giá trị kia được tính ra từ nó.

(a) Tìm cho mỗi danh sách một đơn vị, sao cho cả ba nói cùng một điều.

(b) Danh sách thứ tư có 67,1. Nó có sai không? Hãy nêu hai lí do vô hại trước khi nói như thế.

(c) Bạn chỉ được giữ một dòng cho bảng của riêng mình. Hãy viết dòng ấy cho đầy đủ, để không người đọc nào phải đoán.
:::

::: exercise exr:dbs-own-check-digit {level=3 kind=derivation views=true}
Bây giờ bạn làm một cái chuông tốt hơn. Các con số của bạn có sáu chữ số và một kí tự ở cuối. Nhân mỗi chữ số với vị trí của nó, từ 1 đến 6 tính từ bên phải, rồi cộng lại. Nhưng hãy chia cho **11** chứ không chia cho 10, và lấy phần còn dư.

(a) Cuối số 773218 là gì? Có gì mới khi số dư là 10?

(b) Hãy chỉ ra rằng chỉ cần một chữ số sai là chuông reo.

(c) Hãy chỉ ra rằng mọi lần hai chữ số khác nhau đổi chỗ đều bị phát hiện, kể cả khi chúng đứng xa nhau.

(d) Vẽ hai cái chuông thành hai bánh xe, một cái có mười vạch, một cái có mười một vạch. Trên mỗi bánh xe, hãy vẽ các bước đi khi chữ số ở vị trí 5 sai đi 2, 4, 6 và 8. Vì sao có một bánh xe quay về chỗ xuất phát?

(e) Cái chuông của bạn tốn thêm gì? Theo bạn, vì sao người ta không dùng nó cho số CAS?
:::

::: exercise exr:dbs-alcohols {level=3 kind=data}
Đây là nhiệt độ sôi của các alcohol mạch thẳng có từ một đến mười nguyên tử carbon, tính bằng kelvin. Các giá trị là trung bình tính từ NIST Chemistry WebBook. Chúng tôi đã đổi một giá trị.

| Số nguyên tử carbon | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| ------ | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- |
| $T$, K | 337,8 | 351,5 | 370,3 | 390,6 | 411 | 403 | 448 | 468 | 485 | 505 |

(a) Viết ra chín bước, từ mỗi giá trị đến giá trị kế tiếp. Giá trị nào đứng lạc ra ngoài?

(b) Ước lượng giá trị đúng chỉ từ hai láng giềng của nó.

(c) Bạn nghi lần trượt tay nào? Dấu vết của nó có khớp không?

(d) Bước đầu tiên cũng nhỏ hơn các bước khác. Vậy giá trị cho một nguyên tử carbon, hay giá trị cho hai nguyên tử carbon, có phải cũng là lỗi không? Làm sao bạn tìm ra được?

(e) Sau khi chữa, bảng của bạn cần có một dòng ghi chú. Hãy viết dòng ấy.
:::

::: exercise exr:dbs-many-programs {level=3 kind=estimation}
Một dịch vụ trả lời được 100 câu hỏi mỗi giây. Có một nghìn chương trình dùng nó. Cứ $p$ giây, mỗi chương trình gửi một câu hỏi và không đợi câu trả lời.

(a) Với $p$ bằng bao nhiêu thì dịch vụ vừa kịp làm?

(b) Với $p$ = 5 s, sau một phút hàng đợi dài bao nhiêu?

(c) Cả một nghìn chương trình đều nghe lời và dùng $p$ = 20 s. Rồi có thêm một chương trình bị quên chữ "dừng", và nó gửi mười câu hỏi mỗi giây. Nó chiếm bao nhiêu phần công việc của dịch vụ?

(d) Dịch vụ hỏng mất mười phút. Mọi chương trình đều không nhận được câu trả lời, và tất cả đợi đúng 8 s rồi thử lại. Khi sống lại, dịch vụ thấy gì? Hãy nghĩ ra một thay đổi nhỏ trong mỗi chương trình để giúp nó.
:::

::: exercise exr:dbs-sign {level=3 kind=derivation}
Một bảng có nhiệt của ba phản ứng ở 25 °C, đều tính bằng kJ/mol.

| Phản ứng | $\Delta H$ |
| ---------------------------- | ------ |
| $\ce{C(s) + O2(g) -> CO2(g)}$ | −393,5 |
| $\ce{CO(g) + 1/2 O2(g) -> CO2(g)}$ | −283,0 |
| $\ce{C(s) + 1/2 O2(g) -> CO(g)}$ | +110,5 |

(a) Hai phản ứng làm nối tiếp nhau thì cho cùng kết quả với phản ứng thứ ba còn lại. Đó là hai phản ứng nào? Nhiệt của chúng phải thoả mãn điều gì?

(b) Bảng này lệch khỏi điều ấy bao nhiêu?

(c) Có một dấu sai. Hãy chỉ ra rằng dấu sai ở một trong hai bước luôn tạo ra một khoảng lệch gấp đôi giá trị của bước ấy. Ở đây là dấu nào?

(d) Có người nói: "Tôi thấy ngay đó là dòng thứ ba, vì đốt cháy thì lúc nào cũng toả nhiệt." Đó có phải là một lí do tốt không? Đó có phải là chứng minh không?
:::

::: exercise exr:dbs-letter {level=3 kind=context}
Máy chủ tập dượt nói đường có khối lượng mol 324,297 g/mol. Giả sử đó là một cơ sở dữ liệu thật, có những con người thật.

(a) Trước khi viết thư cho họ, bạn kiểm tra ba điều nào?

(b) Hãy viết lá thư. Nói rõ bạn nhắc đến bản ghi nào, ở đó viết gì, theo bạn đáng lẽ phải là gì, và vì sao bạn biết. Nhiều nhất là sáu câu, và đừng kể về mình nhiều hơn mức cần để nhận thư trả lời.

(c) Họ trả lời: "Bạn nói đúng, cảm ơn bạn. Hôm nay chúng tôi đã sửa." Bạn làm gì với cái kho của mình?
:::
