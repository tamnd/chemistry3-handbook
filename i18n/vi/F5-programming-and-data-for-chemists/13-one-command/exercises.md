---
title: Bài tập
source: content/F5-programming-and-data-for-chemists/13-one-command/exercises.md
source_hash: 3535145e
translator: agent:vi-2026-12
reviewed_by: ""
---

Với các bài này bạn cần một cây bút chì và một máy tính bỏ túi, không bài nào cần mở máy tính. Mọi cái tên, tệp và con số đều do chúng tôi bịa ra, trừ chỗ có nói khác. Những bài ở cuối dùng đến cả tập sách.

## Những bước đầu tiên

::: exercise exr:onc-drawer {level=1 kind=context views=true}
Lan đã đo màu của mười cốc nước pha phẩm màu thực phẩm, như ở @lab:fil-ten-glasses. Thư mục của Lan có:

`glasses.csv`, `glasses2.csv`, `photo ok.jpg`, `plot.svg`, `plot new.svg`, `line.go`, `line old.go`, `todo.txt`

(a) Hãy vẽ thư mục thành một cái cây có ba chỗ và một trang. Tệp nào vào chỗ nào?

(b) Khi đã có một lịch sử, Lan bỏ được những tệp nào?

(c) `glasses2.csv` chính là `glasses.csv` với một con số đã đổi. Trước khi làm bất cứ gì, bạn sẽ hỏi Lan điều gì?

(d) Lấy một dòng của `glasses.csv`. Hãy nói lúc dòng ấy được viết thì trên bàn có gì, các phân tử đã làm gì với ánh sáng, và con số ấy là gì.
:::

::: exercise exr:onc-made-or-measured {level=1 kind=context}
Làm ra hay đo được? Với mỗi thứ, hãy nói xem có xoá được không.

(a) Ảnh chụp một tấm bản mỏng có các vết màu.

(b) Một phổ đã được một chương trình trừ đi đường nền.

(c) Danh sách 50 phân tử mà ai đó đã gõ từ một cuốn sách, thành những dòng chữ cái.

(d) Một đồ thị mà ai đó đã dùng chuột vẽ thêm một mũi tên.

(e) Đường đi của một triệu phân tử ngẫu nhiên, có in kèm hạt giống. Máy tính đã cần hai ngày cho chúng.
:::

::: exercise exr:onc-read-a-history {level=1 kind=data}
Hãy đọc lại lịch sử ở @sec:onc-beads.

(a) Sau những bước nào thì bảng các hằng số có thể khác trước?

(b) Sau những bước nào thì chỉ các đồ thị khác đi?

(c) Bạn sẽ hỏi người viết về câu nào, và hỏi gì?

(d) Có người muốn thư mục như trước khi có các điểm màu xám. Người ấy cần bước nào?
:::

::: exercise exr:onc-equal-by-chance {level=1 kind=computation}
Một tổng kiểm tra có 64 kí tự, và có 16 kí tự khác nhau để chọn.

(a) Hai tệp khác nhau. Trung bình thì hai tổng kiểm tra của chúng có cùng kí tự ở mấy chỗ?

(b) Một đồng nghiệp đọc cho bạn bốn kí tự đầu qua điện thoại, và chúng khớp. Xác suất để một tệp khác cũng có đúng bốn kí tự ấy là bao nhiêu?

(c) Nếu bạn muốn xác suất ấy nhỏ hơn một phần triệu thì phải hỏi mấy kí tự?
:::

## Thêm một ý nữa

::: exercise exr:onc-thousand-steps {level=2 kind=derivation}
(a) Bạn chia đôi một lịch sử có $n$ bước. Sau $k$ lần xem, còn nhiều nhất bao nhiêu bước bị nghi ngờ? Từ đó hãy suy ra 1000 bước cần mấy lần xem.

(b) Một lịch sử có 40 bước, và mỗi lần xem mất ba phút. Hãy so cách chia đôi với cách đi từ dưới lên, trong trường hợp xấu nhất.

(c) Cứ mười lần thì có một lần bài kiểm thử của bạn, do may rủi, nói "tốt" cho một bước hỏng. Khi ấy cách chia đôi có thể dẫn bạn đến đâu, và bạn sẽ làm gì?
:::

::: exercise exr:onc-one-disk {level=2 kind=estimation}
Lấy 1,57 phần trăm làm xác suất một chiếc đĩa hỏng trong một năm, như ở @sec:onc-homes.

(a) Xác suất để một chiếc đĩa hỏng trong vòng năm năm là bao nhiêu?

(b) Bạn có hai chiếc đĩa và mỗi tuần xem chúng một lần. Khi một chiếc chết, bạn mua chiếc khác rồi chép sang. Hãy ước lượng xác suất mỗi năm để bạn mất tất cả.

(c) Bạn có hai chiếc đĩa và suốt năm năm không xem chúng lần nào. Bây giờ thì sao?

(d) Hãy nêu hai lí do khiến các con số của riêng bạn tệ hơn những số này.
:::

::: exercise exr:onc-three-sentences {level=2 kind=context}
Đây là ba bước, mỗi bước có dòng trước và dòng sau khi sửa. Hãy viết một câu cho mỗi bước.

(a) `kelvin := celsius + 273` đã thành `kelvin := celsius + 273.15`.

(b) `XWords: "time"` đã thành `XWords: "time in min"`.

(c) `floor := lowest(points)` đã thành `floor := line(points[0], points[last])`. Chương trình này tính diện tích của một pic (@law:pks-floor-foot-to-foot).

(d) Trong ba bước ấy, bước nào làm đổi các con số trong một bản báo cáo? Sau một bước như thế phải làm gì?
:::

::: exercise exr:onc-order-of-a-sum {level=2 kind=computation}
Một cỗ máy nhỏ giữ ba chữ số cho mỗi con số và làm tròn sau mỗi phép cộng. Nó cộng 100; 0,4; 0,4 và 0,4.

(a) Nó được bao nhiêu nếu bắt đầu với 100? Còn nếu bắt đầu với các số nhỏ?

(b) Tổng đúng là bao nhiêu, và thứ tự nào tốt hơn?

(c) Cả hai kết quả đều vào một cái bảng. Bạn sẽ in bao nhiêu chữ số để cái bảng như nhau trong cả hai trường hợp?

(d) Ở chỗ nào trong tập sách này, một chương trình đã cộng nhiều phần nhỏ vào một số lớn?
:::

::: exercise exr:onc-which-licence {level=2 kind=context}
Bạn làm một tấm áp phích cho cửa trường mình. Bạn muốn đặt lên đó:

(a) một bức ảnh có ghi "CC BY-SA 4.0" bên cạnh,

(b) một bảng các giá trị đo có ghi "CC0",

(c) một hình vẽ từ một trang web không nói gì về quyền,

(d) đồ thị 18 lần đo của chương này, do chính bạn vẽ lại bằng chương trình của mình từ những số đo mang giấy phép CC BY.

Với mỗi thứ, bạn được làm gì, và bạn viết gì bên dưới?
:::

::: exercise exr:onc-what-runs-again {level=2 kind=data}
Hãy nhìn sáu bước của @fig:onc-chain và năm tệp do chương trình làm ra. Trong năm tệp, những tệp nào thay đổi

(a) nếu bạn lấy một hạt giống khác,

(b) nếu bạn đổi một chữ ở một trục của mọi đồ thị,

(c) nếu bạn lấy 0,0159 thay cho 0,015,

(d) nếu có người sửa số đo của lần đo 403 ở giây 57 đi 0,0010?

(e) Trường hợp nào chương trình cũng làm lại cả năm. Vì sao ở đây đó là ý hay, và khi nào thì không?
:::

## Xa hơn một bước

::: exercise exr:onc-lost-paper {level=3 kind=data}
@fig:onc-lost-paper có bốn câu của một bài báo bịa ra. Câu nào cũng giấu một điều mà bạn cần để làm lại con số.

(a) Với mỗi câu, hãy nói cái gì còn thiếu. Các chương của tập sách này giúp được bạn: pic, phép khớp, sự ngẫu nhiên, và một cơ sở dữ liệu.

(b) Với mỗi chỗ thiếu, hãy nói nó quan trọng đến đâu: nó dời con số đi một chút, hay có thể biến con số thành một số khác hẳn?

(c) Hãy viết cho các tác giả một bức thư có bốn câu hỏi. Thư dài nhiều nhất tám dòng và phải thân thiện.
:::

::: figure fig:onc-lost-paper {fig=f5-13-problem-lost-paper width=1}
Bốn câu trong phần phương pháp của một bài báo, và con số mà mỗi câu đưa ra. Bài báo này do chúng tôi bịa ra.
:::

::: exercise exr:onc-one-acid {level=3 kind=computation}
Một thư mục nói về acetic acid trong nước, 0,020 mol/L. Năm chương trình của tập sách này làm việc trong đó. Hãy dùng bút chì làm phần việc của từng chương trình.

(a) *Chương 11.* Chương trình đọc dòng `CC(=O)O`. Nó in ra công thức nào, và bộ phân tích cú pháp của Chương 1 cho khối lượng mol bao nhiêu? (C 12,011; H 1,008; O 15,999 g/mol)

(b) *Chương 9.* Hằng số là $\mathrm{p}K_\mathrm{a} = 4{,}76$. Chương trình in ra pH bao nhiêu, với hai chữ số sau dấu phẩy?

(c) *Chương 8.* Cũng trong cái cốc ấy, một ester sinh thêm acid, trong ba giờ. Các proton đi qua đi lại, và một cú đẩy nhỏ vào chúng tắt đi với tốc độ tắt $5 \times 10^{7}$ mỗi giây (một giá trị bịa ra, đã làm tròn). Một bước Euler được dài bao nhiêu, và ba giờ là bao nhiêu bước? Thay vào đó bạn làm gì?

(d) *Chương 7.* Một bản ghi hồng ngoại của dung dịch được đọc theo từng bước 4,0 µm của hiệu đường đi. Một dải của acid nằm ở 1700 trên một xentimét. Trong phổ nó hiện ra ở đâu?

(e) *Chương 12.* Trong một cái bảng khác, hằng số là 4,757. Trong bốn câu trả lời của bạn, những câu nào thay đổi nếu chương trình lấy số này? Thư mục nên nói gì về hằng số ấy?
:::

::: exercise exr:onc-your-last-result {level=3 kind=context views=true}
Hãy lấy một kết quả của chính bạn: một con số từ phòng thực hành ở trường, một đồ thị, một cái bảng cho một buổi thuyết trình. Nếu chưa có, hãy lấy độ hấp thụ cuối cùng của lần đo 403 trong chương này.

(a) Hãy viết ra con đường của nó, từ cái cốc đến trang giấy.

(b) Một người lạ muốn làm lại nó từ những gì bạn đã giữ. Người ấy dừng lại ở đâu trước tiên?

(c) Người ấy sẽ thấy gì trên bàn, chuyện gì đã xảy ra với các phân tử, và công thức nào đứng giữa hai điều đó? Trong ba điều này, bạn đã ghi lại những điều nào, và điều nào bạn cứ tưởng ai cũng biết?
:::

::: exercise exr:onc-too-short {level=3 kind=derivation}
Cần bao nhiêu tệp thì hai tệp khác nhau, do may rủi, có cùng một tổng kiểm tra?

(a) Hãy chứng tỏ rằng $n$ tệp tạo thành $n(n-1)/2$ cặp. Với 23 tệp thì có bao nhiêu cặp?

(b) Một tổng kiểm tra có $k$ kí tự nhận được $16^k$ giá trị. Trong $n$ tệp, bạn dự đoán có khoảng bao nhiêu cặp trùng tổng kiểm tra? Với $n$ nào thì số ấy bằng một?

(c) Chúng tôi đã tính tổng kiểm tra của các văn bản "1", "2", "3" và cứ thế tiếp tục, rồi chỉ giữ những kí tự đầu. Hãy so với công thức của bạn.

| số kí tự được giữ | hai văn bản đầu tiên trùng nhau |
| --: | ----------------- |
| 2 | 1 và 12 |
| 4 | 157 và 251 |
| 6 | 4163 và 8864 |
| 8 | 69235 và 95303 |

(d) Bây giờ lấy cả 64 kí tự. Giả sử cả thế giới làm ra $10^{15}$ tệp trong một giây. Phải mất bao nhiêu năm?

(e) Đó là chuyện tình cờ. Điều gì thay đổi nếu có người *đi tìm* hai tệp trùng tổng kiểm tra?
:::

::: exercise exr:onc-first-reading {level=3 kind=data}
Chúng tôi đã bỏ những số đo đầu tiên của cả 18 lần đo, vặn lùi đồng hồ, rồi khớp lại. Lượng enzyme là $6{,}0 \times 10^{-4}$ µmol/L.

| số số đo bị bỏ | $K_\mathrm{M}$ tính bằng µmol/L | $V$ tính bằng µmol/L mỗi phút |
| --: | --: | --: |
| 0 | 30,22 | 33,03 |
| 1 | 29,83 | 32,80 |
| 2 | 29,64 | 32,69 |
| 3 | 29,53 | 32,61 |

(a) Hãy tính số vòng xúc tác mỗi giây cho từng hàng.

(b) Các túi chứa trọn lần đo cho số vòng xúc tác một độ không đảm bảo ± 39. Lựa chọn này có quan trọng không?

(c) Bốn con số không phân tán lung tung. Chúng giảm dần từng bước. Điều đó cho bạn biết gì, và không cho biết gì? Hãy nêu hai lí do có thể có ở trong cuvet.

(d) Nếu không vặn lùi đồng hồ, hàng bỏ một số đo cho 29,25 và 30,16. Hãy tính số vòng xúc tác của nó. Người chỉ nhìn $K_\mathrm{M}$ có tìm ra lỗi không?

(e) Bạn báo cáo lựa chọn của mình thế nào trong một câu?
:::

::: exercise exr:onc-page-for-the-cup {level=3 kind=context}
Bạn đã làm @lab:cur-cup-for-an-hour, và bạn muốn đưa nó cho một lớp khác: cái bảng của bạn, chương trình `05-cup`, và đồ thị.

(a) Hãy viết trang đầu, có năm câu trả lời của @sec:onc-first-page, trong nhiều nhất mười lăm dòng. Các con số của chúng tôi cho một chiếc cốc tính bằng máy có ở Chương 5, và bạn được dùng chúng.

(b) Ba điều nào về chiếc cốc mà không chương trình nào làm lại được? Hãy đưa chúng vào trang ấy.

(c) Lớp kia được một hằng số khác. Thư mục của bạn có sai không?
:::
