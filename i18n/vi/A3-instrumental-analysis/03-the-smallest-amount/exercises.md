---
title: Bài tập
source: content/A3-instrumental-analysis/03-the-smallest-amount/exercises.md
source_hash: ca2cf079
translator: agent:vi-2026-12
reviewed_by: ""
---

Một sao là bước đầu. Hai sao cần hai ý, hoặc một hình vẽ. Ba sao có thể mất cả một buổi tối, và mỗi bài ba sao có một gợi ý trong phần lời giải. Bạn cần bút chì, giấy kẻ ô vuông và máy tính bỏ túi. Mọi bài đều làm trên giấy. Các con số do chúng tôi đặt ra, trừ khi bài có nêu nguồn.

Hãy đoán độ lớn của mỗi câu trả lời trước khi tính.

## Những bước đầu tiên

::: exercise exr:det-ten-blanks {level=1 kind=computation}
Mười số đọc của một mẫu trắng là 12, 15, 11, 13, 14, 12, 16, 13, 11 và 13 đơn vị. Đường chuẩn tăng 2,0 đơn vị cho mỗi µg/L.

1. Tính trung bình và độ lệch chuẩn của các mẫu trắng.
2. Cái vạch cho 5 phần trăm báo động giả ở đâu, nếu bạn dùng hệ số 1,645?
3. Giới hạn phát hiện là bao nhiêu µg/L?
4. Một trong mười mẫu trắng cao hơn vạch. Mẫu nào? Bạn có vứt nó đi không?
5. Với mười mẫu trắng, hệ số của Student là 1,83. Nó làm gì với cái vạch và với giới hạn?
:::

::: exercise exr:det-hundred-alarms {level=1 kind=computation}
Một phòng thí nghiệm đo 100 mẫu nước sạch.

1. Cái vạch ở 1,645 độ lệch chuẩn. Bạn nghĩ sẽ có bao nhiêu báo động giả?
2. Khả năng có ít nhất một báo động giả là bao nhiêu?
3. Trả lời cả hai câu cho cái vạch ở ba độ lệch chuẩn, nơi 0,135 phần trăm mẫu trắng vượt qua.
4. Phòng thí nghiệm muốn chỉ 5 trong 100 loạt đo như thế có ít nhất một báo động giả. Cái vạch nên ở khoảng 2, 3,3 hay 5 độ lệch chuẩn?
:::

::: exercise exr:det-which-mistake {level=1 kind=context views=true}
Báo động giả, bỏ sót, hay câu trả lời đúng? Hãy quyết định cho từng chuyện, và vẽ bốn ô của @fig:det-four-fields với các chuyện nằm trong đó.

1. Một cái máy báo khói im lặng, mà trong thùng rác có một đám cháy nhỏ.
2. Một người nấu ăn nếm thấy "mặn" trong nồi canh mà chưa ai cho muối, và trong đó đúng là không có muối.
3. Một phòng thí nghiệm viết "sắt: không phát hiện, nhỏ hơn 6 µg/L". Nước có 2 µg/L.
4. Một cái cổng ở sân bay kêu bíp vì một cái thắt lưng.
5. Ở cái cổng, bạn thà có nhiều cái sai nào hơn? Còn với một chương trình loại bỏ thư rác thì sao?
:::

::: exercise exr:det-word-for-report {level=1 kind=context}
Hãy hình dung một phòng thí nghiệm không có cái vạch nào. Nó in ra mọi con số đúng như đường chuẩn cho. Tuần này, với manganese của ba cái giếng, nó in: 0,3; −0,4 và 7,3 µg/L. Mẫu trắng phân tán 0,5 µg/L.

1. Chủ của giếng thứ hai sẽ nghĩ gì?
2. Chủ của giếng thứ nhất sẽ nghĩ gì, và vì sao tin như thế là không khôn ngoan?
3. Tính cái vạch và giới hạn, rồi viết ba câu cho ba người chủ.
4. Mất gì, nếu phòng thí nghiệm chỉ giữ các câu và vứt các con số đi?
:::

## Hai ý cùng lúc

::: exercise exr:det-two-methods {level=2 kind=data}
Một phòng thí nghiệm có hai phương pháp cho cùng một kim loại. Phương pháp nhanh mất một phút cho một lần đọc: mẫu trắng của nó cho 50 đơn vị và phân tán 6, còn độ dốc là 4 đơn vị cho mỗi µg/L. Phương pháp chậm mất 16 phút. Mẫu trắng của nó cho 20 đơn vị và phân tán 1,5, còn độ dốc là 2,0. @fig:det-two-methods cho thấy với mỗi phương pháp mẫu trắng và một thứ nước có 2,5 µg/L.

1. Khung nào thuộc về phương pháp nào? Hãy nói bạn nhận ra bằng cách nào.
2. Tính cái vạch theo số đơn vị và giới hạn phát hiện theo µg/L cho cả hai.
3. Mỗi phương pháp bỏ sót thứ nước có 2,5 µg/L bao nhiêu phần trăm số lần? Hãy ước lượng từ hình.
4. Bạn lấy trung bình của bốn số đọc nhanh. Giờ giới hạn là bao nhiêu?
5. Bạn có 16 phút cho một thứ nước. Bạn chọn phương pháp nào? Trước khi quyết định, bạn phải biết gì về sự trôi?
:::

::: figure fig:det-two-methods {fig=a3-03-problem-two-methods width=1}
Dùng cho @exr:det-two-methods. Mỗi khung có ngọn đồi của mẫu trắng, ngọn đồi của thứ nước có 2,5 µg/L, và cái vạch cho 5 phần trăm báo động giả.
:::

::: exercise exr:det-water-report {level=2 kind=context views=true}
@fig:det-water-report là một bản báo cáo về nước của một vòi. Sổ của phòng thí nghiệm nói nhiều hơn. Các giới hạn là 0,03 mg/L cho calcium (canxi), 0,006 mg/L cho sắt, 5 µg/L cho đồng, 1,6 µg/L cho manganese và 2 µg/L cho kẽm. Độ không đảm bảo của calcium là 2 phần trăm. Cạnh nickel (niken) có ghi "mất chai mẫu".

1. Tìm một lỗi ở năm trong sáu dòng.
2. Lỗi nào có thể gây hại nhiều nhất, và cho ai?
3. Viết lại toàn bộ bản báo cáo.
4. Một người ở nhà đọc bản báo cáo mới của bạn. Người ấy cần được giải thích những từ nào?
:::

::: figure fig:det-water-report {fig=a3-03-problem-water-report width=0.9}
Dùng cho @exr:det-water-report. Một bản báo cáo có sáu dòng. Một mô hình.
:::

::: exercise exr:det-dirty-blank {level=2 kind=data}
Một phòng thí nghiệm đọc tám mẫu trắng theo hai cách. Ở hàng thứ nhất, nước tinh khiết đi thẳng vào máy. Ở hàng thứ hai, nó đi qua cốc, acid và bếp đun như một mẫu thật. Các con số là sắt, tính bằng µg/L.

| Mẫu trắng | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Đi thẳng | 0,1 | −0,4 | 0,6 | −0,2 | 0,3 | −0,5 | 0,2 | −0,1 |
| Trọn con đường | 4,1 | 2,2 | 3,0 | 9,8 | 2,6 | 3,4 | 2,9 | 4,0 |

1. Tính trung bình và độ lệch chuẩn của cả hai hàng.
2. Hệ số của Student cho tám mẫu trắng là 1,89. Tính cả hai giới hạn, mỗi giới hạn bằng hai lần hệ số này nhân với độ phân tán.
3. Người ta trừ trung bình của hàng thứ hai khỏi mỗi mẫu. Việc ấy có sửa được giới hạn không?
4. Nếu bỏ số 9,8, hàng thứ hai có độ phân tán 0,70 và giới hạn 2,7 µg/L (với bảy mẫu trắng, hệ số là 1,94). Bạn có được bỏ nó đi không?
5. Sáng hôm sau bạn sẽ làm gì?
:::

::: exercise exr:det-seven-or-twenty {level=2 kind=computation}
Bạn sẽ trả tiền cho cái gì? Một lần đọc mất mười phút, dù là mẫu trắng hay mẫu. Độ phân tán thật là 2,0 đơn vị, và độ dốc là 4,0 đơn vị cho mỗi µg/L. Bạn đã đọc bảy mẫu trắng. Hôm nay còn đủ thời gian cho 13 lần đọc nữa, và 13 mẫu đã đọc một lần đang chờ.

1. Với bảy mẫu trắng, hệ số cho cái vạch là 1,94, với hai mươi mẫu là 1,73. Tính cả hai giới hạn phát hiện, bằng hai lần hệ số nhân với độ phân tán, chia cho độ dốc.
2. Với bảy mẫu trắng, độ phân tán mà bạn *tìm được* nằm giữa 0,45 và 1,55 lần độ phân tán thật, trong 95 trên 100 trường hợp. Với hai mươi mẫu, nó nằm giữa 0,68 và 1,31 lần. Các câu trả lời của bạn ở câu 1 có thể nằm trong những khoảng nào?
3. Thay cho 13 mẫu trắng, bạn đọc mỗi mẫu trong 13 mẫu thêm một lần nữa và lấy trung bình. Giới hạn cho trung bình của hai số là bao nhiêu, với hệ số dành cho bảy mẫu trắng?
4. Bạn dành 13 lần đọc cho việc gì, nếu bạn phải nói trước quan toà rằng giới hạn của bạn tốt đến đâu? Và nếu bạn muốn thấy được những lượng nhỏ hơn?
:::

::: exercise exr:det-mean-of-ten {level=2 kind=computation}
Một cái máy phân tán 2,0 đơn vị từ lần đọc này sang lần đọc khác. Bụi bẩn từ các cốc thêm vào một độ phân tán 1,5 đơn vị từ cốc này sang cốc khác. Độ dốc là 4,0 đơn vị cho mỗi µg/L, và cả hai độ phân tán đều đã biết rõ.

1. Độ phân tán của một lần đọc một cốc là bao nhiêu, và từ đó giới hạn phát hiện là bao nhiêu?
2. Bạn đọc *cùng* một cốc mười lần và lấy trung bình. Giờ độ phân tán và giới hạn là bao nhiêu?
3. Bạn rót mười cốc, đọc mỗi cốc một lần, và lấy trung bình. Giờ thì sao?
4. Một đồng nghiệp nói: "Với mười lần đọc, giới hạn giảm theo căn bậc hai của mười." Khi nào anh ấy đúng?
:::

::: exercise exr:det-many-less-than {level=2 kind=data}
Một phòng thí nghiệm đo sắt trong một con suối vào mỗi tháng của một năm. Bảy tháng cho 6,4; 7,1; 7,9; 8,6; 10,2; 12,0 và 15,8 µg/L. Với năm tháng còn lại, danh sách ghi "nhỏ hơn 6,0".

1. Trung bình của cả năm nằm giữa hai giá trị nào?
2. Trung vị là bao nhiêu? Vì sao bạn không cần năm con số còn thiếu?
3. Có thể có bao nhiêu tháng dưới giới hạn thì trung vị vẫn chưa mất? Khi đã mất, bạn còn nói được gì?
4. Năm cái chai vẫn được giữ lại và được đo bằng một cái máy tốt hơn. Nó cho 5,1; 4,4 và 3,0 µg/L, và hai lần "nhỏ hơn 2,0". Giờ trung bình nằm giữa hai giá trị nào?
5. Một tờ báo lấy hai danh sách rồi viết: "Sắt trong suối đã tăng từ 5,7 lên 6,7." Hãy giải thích chuyện gì đã xảy ra.
:::

## Cho một buổi tối

::: exercise exr:det-derive-329 {level=3 kind=derivation}
@der:det-two-times đã dùng cùng một phần cho cả hai cái sai và cùng một độ phân tán cho cả hai ngọn đồi. Bây giờ hãy bỏ hai chỗ dễ ấy đi.

1. Gọi $z_\alpha$ là độ cao cắt đi phần $\alpha$ ở đầu trên của một đường cong hình chuông có độ lệch chuẩn bằng 1. Bạn chấp nhận một phần $\alpha$ báo động giả và một phần $\beta$ bỏ sót. Hãy chứng tỏ rằng tín hiệu ở giới hạn là $(z_\alpha + z_\beta)\,s$.
2. Tính hệ số cho $\alpha = \beta = 0{,}05$, cho $\alpha = \beta = 0{,}01$, và cho $\alpha = 0{,}00135$ với $\beta = 0{,}5$. Lấy $z = 1{,}645$; 2,326; 3,000 và 0.
3. Hệ số nào trong ba hệ số ấy là "ba lần độ phân tán" của các sách cũ? Nó hứa điều gì?
4. Ngọn đồi của mẫu rộng hơn ngọn đồi của mẫu trắng, $s_\mathrm{S} = 1{,}5\,s_\mathrm{B}$. Hệ số cho 5 và 5 phần trăm là bao nhiêu?
5. Một kết quả là trung bình của $n$ số đọc. Giới hạn phụ thuộc vào $n$ thế nào?
:::

::: exercise exr:det-chance-of-miss {level=3 kind=derivation}
Một cốc có lượng $x$ bị bỏ sót bao nhiêu phần trăm số lần? Bạn đã biết hai lời đáp: 95 phần trăm với $x = 0$, và 5 phần trăm ở giới hạn phát hiện.

1. Hãy chứng tỏ rằng phần bỏ sót là diện tích của một đường cong hình chuông có độ lệch chuẩn bằng 1, tính ở phía dưới độ cao $1{,}645 - b_1 x/s_\mathrm{B}$.
2. Diện tích phía dưới 1,645 là 95 phần trăm, phía dưới 0,645 là 74, phía dưới −0,355 là 36, phía dưới −1,355 là 8,8 và phía dưới −2,355 là 0,9 phần trăm. Dùng các con số này để tính khả năng *được thấy* với 0; 0,5; 1,0; 1,5 và 2,0 µg/L trong máy mô hình của ta ($s_\mathrm{B} = 2$, $b_1 = 4$).
3. Vẽ đường cong. Nó dốc nhất ở đâu, và ở đó có gì?
4. Hãy chứng tỏ rằng với *mọi* cái máy, đường cong đều như nhau nếu bạn đo lượng chất bằng đơn vị là giới hạn phát hiện của máy. Một mẫu có lượng bằng nửa giới hạn được tìm ra bao nhiêu phần trăm số lần?
5. Đường cong sẽ trông thế nào nếu giới hạn là một bức tường?
:::

::: exercise exr:det-blanks-in-a-year {level=3 kind=estimation}
Một phòng thí nghiệm cần bao nhiêu mẫu trắng để biết độ phân tán của mình đến 10 phần trăm? Trong một năm nó có đủ không?

Độ lệch chuẩn tính từ $n$ số đọc có độ không đảm bảo của chính nó, bằng phần $1/\sqrt{2(n-1)}$ (@eq:sca-s-of-s).

1. Tính $n$ cho 10 phần trăm và cho 5 phần trăm.
2. Ước lượng một phòng thí nghiệm đọc bao nhiêu mẫu trắng trong một năm, nếu đầu và cuối mỗi loạt đo đều có một mẫu trắng. Hãy tự chọn số loạt đo trong một ngày và số ngày làm việc.
3. Sau một năm, nó có thể biết độ phân tán của mình đến bao nhiêu phần trăm?
4. Bạn cũng có thể đọc 51 mẫu trắng trong một buổi chiều. Vì sao lấy chúng từ nhiều ngày thì tốt hơn?
5. Trong năm có thể có gì thay đổi khiến các mẫu trắng cũ không còn tính được nữa?
:::

::: exercise exr:det-traces-found {level=3 kind=context views=true}
Một hàng tít: "Tìm thấy vết caffeine trong sông! Mười năm trước sông còn sạch." Bản báo cáo cũ viết "caffeine: không phát hiện, nhỏ hơn 100 ng/L". Bản mới viết "8 ng/L", và giới hạn phát hiện của nó là 1 ng/L. (Một nanôgam, ng, là một phần nghìn micrôgam. Mọi con số đều do chúng tôi đặt ra.)

1. Vẽ một trục đi theo luỹ thừa của mười từ 0,1 đến 1000 ng/L. Đánh dấu hai giới hạn, giá trị mới, và vùng mà giá trị cũ có thể nằm trong đó.
2. Caffeine có nhiều lên không? Hai bản báo cáo nói gì về chuyện này, và không nói gì?
3. Lấy 80 mg caffeine cho một cốc cà phê. Bao nhiêu lít nước sông chứa chừng ấy?
4. Viết một hàng tít và một câu đúng sự thật.
5. Phòng thí nghiệm cũ vẫn giữ quyển sổ có các con số gốc của 200 mẫu thời ấy. Chúng giúp được gì?
:::

::: exercise exr:det-two-laboratories {level=3 kind=data}
Hai phòng thí nghiệm trung thực có cùng một loại máy và công bố "giới hạn phát hiện" cho cùng một kim loại. A nói 0,8 µg/L còn B nói 2,5 µg/L. Bạn hỏi họ đã làm thế nào.

| | Phòng A | Phòng B |
| --- | --- | --- |
| Mẫu trắng | năm mươi, tất cả trong một buổi chiều | năm, trong năm ngày |
| Độ phân tán của mẫu trắng, đơn vị | 2,0 | 2,3 |
| Hệ số | 1,645 | 2 × 2,13 |
| Độ dốc, đơn vị cho mỗi µg/L | 4,0 | 4,0 |

1. Tính cả hai giới hạn.
2. Con số nào trong hai con số là một cái vạch, và con số nào là một lời hứa?
3. Cho cả hai phòng cùng một hệ số, 3,29. Giờ chúng cách nhau bao xa?
4. Vì sao B thấy độ phân tán lớn hơn? Hãy nêu hai lí do có thể có.
5. Ba điều gì phải được ghi cạnh một giới hạn, để không ai phải hỏi?
:::
