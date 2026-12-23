---
title: Một bảng tự kiểm tra mình
source: content/F3-measurement-and-statistics-for-chemists/02-the-units-of-chemistry/08-a-table-that-tests-itself.md
source_hash: 64401ceb
translator: agent:vi-2026-12
reviewed_by: ""
---

**Một bài thực hành trên giấy.** Bạn cần một máy tính có chương trình bảng tính. Chưa có người nào làm thử trang này. Các con số ở phần "So sánh" do chúng tôi tính bằng một chương trình.

## Câu hỏi

Sông Mississippi của chương này đến từ một bảng trong một báo cáo cũ [@hem1985, Table 3]. Bảng có bốn loại nước: một mẫu từ sông Amazon, sông Mississippi, và hai ước lượng cho con sông trung bình của thế giới, từ năm 1963 và năm 1979. Mỗi ion có mặt hai lần, một lần theo mg/L và một lần theo meq/L. Sao lại có người in cùng một thứ hai lần?

Một lí do là cho tiện. Nhưng một bảng ghi mọi thứ theo hai đơn vị còn có một công dụng nữa, mà có lẽ tác giả không tính trước. Từ con số này sang con số kia chỉ có một hệ số, và bạn biết hệ số ấy. Vậy hàng nào cũng thử lại được, kể cả hàng chục năm sau, bởi một người chưa từng thấy dòng nước đó. Trong bảng có con số nào sai không?

Hãy viết điều bạn chờ đợi trước khi mở tệp: trong 32 cặp số, ______ cặp sẽ không khớp.

::: lab lab:usi-rivers (Một bảng tự kiểm tra mình) {kind=data data=rivers-hem-1985}

**Lấy bảng.** Đó là tệp `data/P2/rivers-hem-1985/extract/rivers.csv` trong các tệp của cuốn sách này. Mỗi dòng có tên sông, ion, điện tích của nó, số mg/L và số meq/L. Ở bốn chỗ, chữ `nan` thay cho một ô trống trong báo cáo. Ở đó không ai đưa ra giá trị, và nó không có nghĩa là số không.

**Phần một, phép thử.**

1. **Hệ số.** Bên cạnh mỗi ion, viết khối lượng mol của nó: Ca 40,08; Mg 24,305; Na 22,99; K 39,10; $\ce{HCO3-}$ 61,02; $\ce{SO4^2-}$ 96,06; Cl 35,45; F 19,00; $\ce{NO3-}$ 62,00 g/mol. Viết ra, có đơn vị, cách đi từ mg/L đến meq/L.
2. **Tính.** Thêm một cột mới với số meq/L của chính bạn, tính từ mg/L.
3. **So sánh.** Thêm một cột nữa: meq/L in trong bảng trừ meq/L của bạn, nhân với 1000. Đó là hiệu tính theo đơn vị của chữ số cuối cùng được in.
4. **Quyết định.** Giả sử tác giả cũng bắt đầu từ số mg/L đã in như bạn, và chỉ làm tròn kết quả. Khi đó hiệu có thể lớn đến đâu? Đánh dấu mọi hàng có hiệu lớn hơn.

**Phần hai, các nghi phạm.**

5. **Đi ngược.** Với mỗi hàng đã đánh dấu, hãy đi theo chiều kia: số meq/L đã in ứng với bao nhiêu mg/L? Bạn sẽ làm tròn nó thành số nào?
6. **Một nhân chứng.** Trong nước, các điện tích phải cân bằng. Cộng các điện tích dương và cộng các điện tích âm của loại nước bị đánh dấu, một lần với các số đã in, một lần với các số của bạn. Lần nào khớp hơn? Câu trả lời có đủ mạnh để kết tội ai không?
7. **Một câu chuyện.** Hãy tìm một việc duy nhất mà tác giả có thể đã làm, và việc ấy giải thích được mọi hàng đã đánh dấu. Nếu câu chuyện của bạn đúng thì những hàng nào khác sẽ trông lạ?

**Phần ba, cái mà đơn vị bỏ sót.**

8. **Silica.** Tệp `other.csv` bên cạnh tệp thứ nhất có silica của bốn loại nước, $\ce{SiO2}$ với 60,08 g/mol. Tính số mmol/L của nó trong sông Amazon, và xem nó đứng thứ mấy giữa các ion của sông này khi đếm số hạt. Trong ba đơn vị mg/L, mmol/L và meq/L, dùng đơn vị nào thì sẽ không bao giờ có ai nhận ra rằng nó có ở đó?

:::

## So sánh

Hãy làm phần của mình trước.

**Phép thử.** Làm tròn kết quả một lần thì gây ra hiệu nhiều nhất là 0,5 ở chữ số cuối. Trong 32 cặp số, 30 cặp nằm trong mức ấy, và @fig:usi-table-test có tất cả. Hai cặp thì không, và cả hai thuộc về con sông trung bình năm 1963. Nitrate cao quá 0,9 đơn vị của chữ số cuối, còn sulfate cao quá 10.

::: figure fig:usi-table-test {fig=f3-02-table-test width=1}
Số meq/L in trong bảng trừ số meq/L tính từ mg/L in trong bảng, theo đơn vị của chữ số cuối. Mỗi chấm là một ion trong một loại nước. Dải màu là mức mà một lần làm tròn kết quả cho phép. Dữ liệu: `data/P2/rivers-hem-1985`, từ [@hem1985, Table 3].
:::

**Đi ngược.** Con số 0,239 meq/L sulfate in trong bảng là 11,5 mg/L, còn bảng ghi 11. Con số 0,017 meq/L nitrate là 1,05 mg/L, còn bảng ghi 1.

**Nhân chứng.** Với các số đã in, con sông năm 1963 có 1,419 meq/L điện tích dương và 1,427 meq/L điện tích âm. Với các số của chúng tôi, phía âm là 1,416. Cả hai cách cộng đều cân bằng đến một phần trăm. Hem cho phép 1 hay 2 phần trăm khi làm cẩn thận, và nhiều hơn với loại nước loãng như thế này [@hem1985, page 164]. Nhân chứng chẳng thấy gì cả.

**Câu chuyện.** Giả sử tác giả có 11,48 mg/L sulfate và 1,05 mg/L nitrate, hoặc những số gần như vậy. Giả sử ông đổi chúng ra meq/L trước, và chỉ sau đó mới rút ngắn thành 11 và 1 để đưa vào bảng. Khi đó cả hai dấu được giải thích cùng một lúc, và không con số nào sai (@fig:usi-two-roads-to-a-table). Các hàng khác của con sông này cũng khớp. Chuyện có xảy ra đúng như thế không? Chúng tôi không biết. Báo cáo có nêu nguồn của những con số này, một công trình của Livingstone năm 1963, nhưng chúng tôi chưa đọc nó. Nếu bạn tìm được nó trong một thư viện, hãy tra số sulfate.

Vậy phép thử đã tìm ra một thứ, và đó không phải là một chỗ sai về con sông. Đó là dấu vết của cách người ta làm ra một cái bảng. Ai dùng 11 mg/L thì có lượng sulfate nhỏ hơn 4 phần trăm so với người dùng 0,239 meq/L, mà cả hai đều trích dẫn cùng một trang.

::: figure fig:usi-two-roads-to-a-table {fig=f3-02-two-roads-to-a-table width=1}
Câu chuyện của chúng tôi về số sulfate năm 1963. Cả hai số in trong bảng có thể đến từ một giá trị bằng con đường trung thực, vậy mà chúng vẫn không khớp nhau. Con số 11,48 mg/L là giả sử. Không nguồn nào chúng tôi đã đọc có nó.
:::

**Cái mà đơn vị bỏ sót.** Sông Amazon có 7,0 mg/L silica, tức 0,117 mmol/L. Đếm số hạt thì nó đứng thứ hai, sau hydrogencarbonate với 0,311 và trước calcium với 0,107. Theo meq/L thì nó không có chỗ nào cả, vì nó không mang điện tích. Cân bằng điện tích có thể hoàn hảo, trong khi gần một phần năm khối lượng chất tan vắng mặt trong danh sách của bạn.

## Thay đổi một điều

- Cài một chỗ sai vào bảng: đổi chỗ hai chữ số trong một số mg/L, như một người đang mệt hay làm. Nhờ một người bạn tìm ra nó. Phép thử có tìm ra *mọi* chỗ sai như thế không?
- Nhãn trên một chai nước khoáng chỉ ghi mg/L. Với nó thì còn lại phép thử nào, và phép thử ấy tìm ra cái gì? @exr:usi-stained-label có một ví dụ.
- So hai con sông trung bình năm 1963 và 1979, từng ion một. Tính theo tỉ lệ thì ion nào khác nhiều nhất? Các con sông không thay đổi nhiều đến thế. Còn điều gì khác có thể làm hai ước lượng khác nhau?
