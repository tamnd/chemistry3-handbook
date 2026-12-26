---
title: Hai thứ tự cắt nhau
source: content/I2-coordination-chemistry/09-hard-and-soft-ions/01-two-orders-that-cross.md
source_hash: 0c92cc66
translator: agent:vi-2026-12
reviewed_by: ""
---

Ta bắt đầu bằng thứ tẻ nhất trong chương, một cái bảng. Trong đó có hai hàng đáng để ý, và mọi điều còn lại của chương đều mọc lên từ hai hàng ấy.

## Một bước và một con số {#sec:hsb-one-step}

Một ion kim loại bơi trong nước. Một ion halide đến và chiếm chỗ của một phân tử nước cạnh kim loại:

<!-- chb:allow Q003 M stands for any metal ion, and its charge is left out, as the text says -->
$$\ce{M(aq) + X^-(aq) <=> MX(aq)}$$

Ở đây ta bỏ không viết điện tích của M và của MX. Hằng số của bước đầu tiên này là $K_1$. Cũng nên dừng lại một chút xem nó hỏi điều gì. Nó không hỏi "liên kết giữa M và X mạnh đến đâu?". Nước đã ở đó từ trước. Vậy nó hỏi: *với kim loại này, halide này tốt hơn nước bao nhiêu?*

Đây là các logarit, ở 25 °C [@phreeqcminteq2024].

| Ion kim loại | fluoride | chloride | bromide | iodide |
| --- | --- | --- | --- | --- |
| sắt(III) | 6,04 | 1,48 | không có trong bảng | không có trong bảng |
| chromium(III) | 5,20 | 0,11 | −2,02 | −4,74 |
| thuỷ ngân(II) | 1,57 | 7,30 | 9,61 | 13,41 |

::: figure fig:hsb-cross {fig=i2-09-two-orders-cross width=1}
Hằng số đầu tiên với bốn halide. Đường của sắt(III) và của người họ hàng là chromium(III) đi xuống. Đường của thuỷ ngân(II) đi lên. Mỗi nấc trên thang là một hệ số mười. Dấu rỗng là số được đo ở điều kiện khác xa điều kiện của bảng, hoặc lấy từ một nguồn cũ hơn.
:::

Hãy lấy tờ dự đoán ra. Nhiều người viết cùng một thứ tự hai lần, vì họ nghĩ phối tử tốt thì ở đâu cũng tốt. Không có thứ gì như thế. Halide tốt nhất với sắt lại kém nhất với thuỷ ngân, và hai đường cắt nhau ở giữa fluoride và chloride.

Vì sao sắt thiếu hai con số? Với bromide, bảng này không có số nào. Với iodide thì có một lí do hoá học: sắt(III) lấy mất một electron của iodide, và khi ấy chẳng còn ion nào trong hai ion nữa. Vậy nên chromium(III), có cùng điện tích mà ở đây không làm thế, cho ta thấy một đường như vậy đi tiếp ra sao.

::: example ex:hsb-iron-and-mercury (Các con số nói gì về một cốc nước)
*Câu hỏi.* Phải có bao nhiêu fluoride tự do trong nước để một nửa số ion sắt(III) giữ một fluoride? Và bao nhiêu iodide tự do cho một nửa số ion thuỷ ngân(II)?

*Nửa này nửa kia.* Khi ấy $[\ce{MX}] = [\ce{M}]$, và từ hằng số ta có $[\ce{X}] = 1/K_1$. Vậy bạn đọc câu trả lời ngay từ logarit.

*Sắt và fluoride.* $10^{-6{,}04} = 9 \times 10^{-7}$ mol/L. Đó là khoảng một phần triệu mol trong một lít.

*Thuỷ ngân và iodide.* $10^{-13{,}41} = 4 \times 10^{-14}$ mol/L.

*Đổi chéo hai cặp.* Sắt và chloride cần $10^{-1{,}48} = 0{,}033$ mol/L, còn thuỷ ngân và fluoride cần $10^{-1{,}57} = 0{,}027$ mol/L. Hai số này gần bằng nhau. Một ion kim loại giữ bạn này tốt hơn kim loại kia cả triệu lần vẫn có thể là kẻ yếu hơn khi gặp bạn khác.

*Những gì ta đã bỏ qua.* Các bước sau, với halide thứ hai và thứ ba, và hydroxide có sẵn trong nước. Với một cốc nước thật thì phải tính đến chúng. Để so hai bạn ghép với nhau thì bước đầu tiên là đủ.
:::

## Các con số từ đâu đến {#sec:hsb-where-numbers}

Không ai đo ra những con số này đúng như chúng đang đứng ở đây. Bạn nên biết người ta đã làm gì với chúng, vì đến cuối chương điều ấy sẽ quan trọng.

Chúng nằm trong tệp số liệu của một chương trình của Cục Khảo sát Địa chất Hoa Kỳ. Tệp ấy vốn được làm cho một chương trình của Cơ quan Bảo vệ Môi trường, và sách hướng dẫn của chương trình ấy kể các con số lấy từ đâu [@epaminteqa2supplement1999]. Phần lớn đến từ một bộ sưu tập của NIST, cơ quan tiêu chuẩn Hoa Kỳ, trong đó ba nhà hoá học đã thẩm định công việc của người khác. Một phần nhỏ hơn đến từ một bộ sưu tập thứ hai, hoặc từ các bản cũ của chính tệp ấy. Đằng sau các bộ sưu tập là hàng trăm bài báo, và để viết sách này chưa ai mở chúng ra.

::: figure fig:hsb-road {fig=i2-09-road-of-a-number width=1}
Con đường của một con số, từ cái lọ đến trang giấy này. Ở trạm thứ tư nó bị đổi: những người làm tệp đã tính xem hằng số sẽ là bao nhiêu nếu trong nước không có ion nào khác. Hai con số dưới hình là của nhôm(III) với fluoride.
:::

Với ba kim loại, chúng tôi đã tự làm một phép tính. Tệp bắt đầu từ thuỷ ngân(II), chromium(III) và thiếc(II) đang giữ sẵn hydroxide lấy từ nước, còn ta muốn bắt đầu từ ion chỉ có nước. Vậy với ba kim loại ấy, mỗi con số ở đây là hiệu của hai dòng trong tệp.

Trên đường đi, có một điều đã bị đổi. Một ion trong nước có mọi ion khác vây quanh, và chúng làm yếu lực hút giữa M và X. Trong nước càng nhiều muối, lực ấy càng yếu. (Lượng muối được tính bằng *lực ion*, @def:act-ionic-strength.) Vậy mỗi hằng số thuộc về một lực ion, cũng như thuộc về một nhiệt độ. Những người làm tệp đã dùng một công thức để dời từng con số về lực ion bằng 0, tức là về thứ nước không có ion nào khác.

Nhiều bảng in lại dùng 0,1 mol/L, vì ở đó người ta đo được. Hai loại số ấy không khớp nhau, và cũng không được phép khớp:

- nhôm(III) với fluoride: 7,00 ở lực ion 0, và cũng theo công thức ấy thì khoảng 6,4 ở 0,1;
- thuỷ ngân(II) với iodide: 13,41 ở lực ion 0, và khoảng 13,0 ở 0,1.

Vậy làm việc với hằng số thì có một quy tắc giản dị. **Chỉ so những con số thuộc cùng một lực ion, và ghi lực ion ấy bên cạnh bảng.** Mọi hằng số trong chương này đều ở lực ion 0, nếu không nói gì khác.

Sách hướng dẫn cũng nói rằng trên 0,5 mol/L thì công thức ấy kém tin cậy dần. Vài con số của ta được đo ở đó. Ta vẽ chúng rỗng ruột. Bước nhảy lớn nhất thuộc loại này là kẽm với iodide, được đo ở 3 mol/L.

## Nhiều kim loại, một thước đo {#sec:hsb-one-measure}

Hai kim loại chưa thành một quy luật. Tệp có mười hai ion mang số cho cả fluoride lẫn chloride. Hãy đi lần lượt qua mười ion trong số đó.

::: figure fig:hsb-ten {fig=i2-09-ten-metals-four-halides width=1 interactive=ten-metals}
Mười ion kim loại với những halide mà bảng có. Trong sách, cả mười đường đứng chung với nhau bằng màu xám, và ba đường được vẽ đậm. Trên màn hình, bạn đi từ kim loại này sang kim loại khác. Các dấu rỗng là những số không chắc.
:::

Đừng nhìn xem một đường nằm cao bao nhiêu. Hãy nhìn xem nó đi về phía nào. Để so các kim loại bằng một con số, ta lấy đúng một bước, từ fluoride sang chloride:

$$s = \log K_1(\ce{Cl}) - \log K_1(\ce{F})$$

Nếu $s$ âm, kim loại giữ fluoride chặt hơn. Nếu $s$ dương, nó giữ chloride chặt hơn. Với sắt(III), bước ấy là $1{,}48 - 6{,}04 = -4{,}56$, còn với thuỷ ngân(II) là $7{,}30 - 1{,}57 = +5{,}73$.

::: figure fig:hsb-slope {fig=i2-09-slope-sorts-the-metals width=1}
Mười hai ion kim loại trên một đường, xếp theo bước từ fluoride sang chloride. Bên trái số không, kim loại giữ fluoride chặt hơn, bên phải số không thì giữ chloride. Không chỗ trống nào trong hàng nói rằng "đến đây là hết một lớp".
:::

Chúng đứng đó. Ở đầu bên trái là các ion có điện tích 3+. Ở đầu bên phải là bạc và thuỷ ngân, và gần đó có cadmium. Ở giữa, năm ion có điện tích 2+ đứng sát nhau, từ đồng đến kẽm. Cả năm giữ fluoride chặt hơn một chút, từ 8 đến 40 lần.

Hãy tìm một ranh giới trong hàng này. Hai khoảng trống rộng nhất nằm giữa cadmium và bạc và giữa bạc và thuỷ ngân, vậy mà không cuốn sách nào vạch ranh giới ở đó, vì cả ba đều được gọi là mềm. Khi một cuốn sách có vạch một đường, thì đã có ai đó quyết định vạch ở đâu. Làm thế là được phép. Chỉ nên nhớ rằng đó là việc của một con người.

## Chì không quyết được {#sec:hsb-lead}

::: figure fig:hsb-lead {fig=i2-09-lead-does-not-choose width=1}
Chì(II) trong ba bảng, tất cả ở lực ion 0. Trong một bảng, fluoride đứng cao hơn chloride, trong hai bảng kia thì thấp hơn. Đường xám là thuỷ ngân(II) của bảng thứ nhất, trên cùng một thang.
:::

Chì(II) có 1,85, 1,55, 1,70 và 2,00 cho bốn halide. Nếu bạn định đọc ra một thứ tự từ hàng này, hãy dừng lại. Số lớn nhất và số nhỏ nhất lệch nhau chưa đến nửa luỹ thừa của mười.

::: example ex:hsb-lead-in-the-middle (Một phần mười thì tin được đến đâu?)
*Câu hỏi.* Với chì, bước từ fluoride sang chloride là $1{,}55 - 1{,}85 = -0{,}30$. Vậy chì giữ fluoride chặt hơn. Có đúng thế không?

*Nhìn lại lần nữa.* Còn hai tệp hằng số nữa cho cùng chương trình ấy. Những người khác đã ghép chúng lại từ những bài báo khác [@usgswateq4f2026; @phreeqcllnl2026].

| Bước từ fluoride sang chloride | bảng thứ nhất | bảng thứ hai | bảng thứ ba |
| --- | --- | --- | --- |
| chì(II) | −0,30 | +0,35 | +0,61 |
| sắt(III) | −4,56 | −4,72 | −4,95 |
| kẽm(II) | −0,90 | −0,72 | −0,95 |
| cadmium(II) | +0,78 | +0,88 | không có fluoride |
| bạc(I) | +2,91 | +2,91 | +3,46 |

*Bảng này nói gì?* Với sắt, kẽm và bạc, ba bảng cùng dấu, và độ lớn cũng gần bằng nhau. Hai bảng có cadmium cũng vậy. Với chì, chúng không cùng dấu. Một bước 0,3 nhỏ hơn chỗ khác nhau giữa hai bảng tốt. Vậy câu trung thực là: *ở chì, ta không thấy thứ tự nào cả.*

*Thêm một điều.* Hai bảng có thể lấy con số từ cùng một bài báo. Chúng khớp nhau thì chưa đáng là hai lá phiếu.
:::

::: example ex:hsb-a-false-bend (Một chỗ gãy không có thật)
*Câu hỏi.* Cadmium(II) có 1,20, 1,98, 2,15 và 2,28 từ fluoride đến iodide. Nó đi lên suốt. Một bạn học sinh làm mất giá trị của chloride và lấy số ở một bảng khác: 2,71. Bây giờ đường của bạn ấy có một cái bướu ở chloride, và bạn ấy đi tìm lí do vì sao chloride lại đặc biệt.

*Hãy nhìn bảng kia trước khi tìm lí do.* Trong bảng ấy, cadmium có 2,71 cho chloride, 2,14 cho bromide và 2,07 cho iodide. Vậy đường *của nó* đi xuống. Bảng thứ nhất nói "chloride, bromide, iodide: nhích lên một chút". Bảng kia nói "nhích xuống một chút". Cả hai đều do những người cẩn thận làm ra.

*Trả lời.* Cái bướu do cái kéo mà có. Bạn ấy đã cắt một con số ở bảng này đem dán vào bảng kia. Mà ngay trong một bảng, chênh lệch 0,13 hay 0,17 ở kim loại này cũng chưa phải là một thứ tự.

*Điều cần giữ.* Một hàng số để so sánh thì phải lấy từ cùng một bảng. Chênh lệch dưới khoảng 0,7 thì nên tra thêm một bảng nữa, rồi hẵng đi tìm lời giải thích.
:::

::: figure fig:hsb-check-class {fig=i2-09-check-which-class width=1}
Cho @chk:hsb-class. Một ion giấu tên, với ba halide. Hai đường xám là sắt(III) và thuỷ ngân(II).
:::

::: check chk:hsb-class
Hãy nhìn @fig:hsb-check-class. Ion này có 4,49 với fluoride, 1,64 với chloride và 1,16 với bromide.

1. Nó giữ halide nào chặt nhất?
2. Tính bước từ fluoride sang chloride. Nó giữ fluoride chặt hơn mấy lần?
3. Trong @fig:hsb-slope, nó đứng giữa hai ion nào?
4. Giá trị của fluoride được đo ở lực ion 1,0. Điều này có làm đổi câu trả lời cho câu 1 không?
:::
