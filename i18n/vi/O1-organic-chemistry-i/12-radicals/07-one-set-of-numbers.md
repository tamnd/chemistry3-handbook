---
title: Một bộ con số
source: content/O1-organic-chemistry-i/12-radicals/07-one-set-of-numbers.md
source_hash: 55c239a2
translator: agent:vi-2026-12
reviewed_by: ""
---

**Bài thực hành trên giấy.** Bạn cần bảng bên dưới và một máy tính bỏ túi. Chưa có người nào làm thử bài này.

## Câu hỏi

Ở @sec:rad-rate-each ta đã cho mỗi hydrogen một tốc độ chỉ phụ thuộc vào loại của nó. Đó là một lời khẳng định táo bạo. Một hydrogen bậc hai trong propane phải dễ lấy đúng như một hydrogen bậc hai trong butane. Có thật vậy không? Và bạn tin được một con số như thế đến đâu, khi các phần đã bị làm tròn?

Trước khi tính, hãy viết ra một dự đoán: trong bảy hàng dưới đây, hàng nào cho tốc độ kém chắc chắn nhất?

::: lab lab:rad-which-hydrogen (Đó có phải là tính chất của hydrogen không?) {kind=data data=O1/halogen-shares}

**Bảng số liệu.** Mỗi hàng có một nguyên tử, một alkane và phần của hai sản phẩm có một nguyên tử halogen. "Trong" là chỗ bậc hai hoặc bậc ba.

| Hàng | Nguyên tử và alkane | H bậc một | H trong | Phần bậc một, % | Phần trong, % | Nguồn |
| --- | ------------------------ | ---: | ---: | ---: | ---: | ------------ |
| A | Cl, propane | 6 | 2 | 45 | 55 | [@reusch2023] |
| B | Cl, propane | 6 | 2 | 43 | 57 | [@mcbride2011] |
| C | Cl, butane | 6 | 4 | 28 | 72 | [@providenceradicals2026] |
| D | Cl, 2-methylpropane | 9 | 1 | 64 | 36 | [@mcbride2011] |
| E | Cl, 2-methylpropane | 9 | 1 | 35 | 65 | [@reusch2023] |
| F | Br, propane | 6 | 2 | 3 | 97 | [@reusch2023] |
| G | Br, 2-methylpropane | 9 | 1 | 1 | 99 | [@liu2021] |

**Việc của bạn.**

1. Với mỗi hàng, hãy tính tốc độ của một hydrogen trong bằng @eq:rad-rate. Một hydrogen bậc một được tính là 1.
2. A, B và C đều nói về hydrogen bậc hai và chlorine. Ba tốc độ cách nhau bao xa?
3. Chỉ lấy tốc độ từ hàng A. Hãy đoán trước hai phần cho butane bằng @eq:rad-share. Làm lại chỉ với tốc độ từ hàng B. So cả hai với hàng C.
4. Mỗi phần được làm tròn đến phần trăm nguyên, nên 45 có thể là bất cứ số nào từ 44,5 đến 45,5. Hãy tính tốc độ thấp nhất và cao nhất cho A và cho F.
5. Đổi các tốc độ của A, D, F và G thành hiệu giữa hai đèo, với $RT = \qty{2.48}{kJ/mol}$.
6. Giả sử người thợ in đổi chỗ hai phần của một hàng. Hãy tính tốc độ mà bạn sẽ nhận được từ A, C và D. Ở hàng nào bạn sẽ nhận ra lỗi?

:::

## So sánh

Hãy làm xong bảng của chính bạn trước khi đọc tiếp.

| Hàng | Tốc độ của một H trong | Thấp nhất và cao nhất | Hiệu giữa hai đèo tính bằng kJ/mol |
| --- | ---: | ---: | ---: |
| A | 3,67 | 3,59 đến 3,74 | 3,2 |
| B | 3,98 | 3,90 đến 4,06 | 3,4 |
| C | 3,86 | 3,76 đến 3,95 | 3,3 |
| D | 5,06 | 4,95 đến 5,17 | 4,0 |
| E | 16,7 | 16,4 đến 17,1 | 7,0 |
| F | 97 | 83 đến 117 | 11,3 |
| G | 891 | 591 đến 1791 | 16,8 |

- **Lời khẳng định đúng, một cách gần đúng.** Ba tốc độ cho hydrogen bậc hai là 3,67; 3,98 và 3,86. Việc làm tròn không giải thích được hết, vì khoảng của A và khoảng của C không chồng lên nhau. Vậy hoặc các hydrogen của butane khác các hydrogen của propane một ít, hoặc các trang lấy số từ những thí nghiệm khác nhau. Hãy cẩn thận với hàng B. Các tốc độ 1 và 4 cho đúng 43 và 57 đến chữ số cuối cùng, và ở hàng D các tốc độ 1 và 5 cho 64 và 36. Bài giảng đặt các số này trong một bài tập về nhà, nên chúng có thể đến từ một phép tính chứ không phải từ một cái bình. Một hàng như thế không phải là phép thử cho quy tắc. Với butane, hàng A đoán trước 29,0 và 71,0, còn hàng B đoán trước 27,4 và 72,6. Hàng C có 28 và 72, và số này nằm giữa hai dự đoán.
- **Độ lớn của phần nhỏ là điều quyết định.** Ở hàng A, nửa phần trăm nhiều hơn hay ít hơn làm tốc độ đổi 2 %. Ở hàng G nó có thể làm tốc độ lớn gấp đôi. Một sản phẩm gần như tinh khiết là điều tốt cho người cần nó, và là điều xấu cho người đo tốc độ. @exr:rad-how-choosy cho thấy vì sao.
- **Các đèo.** Năng lượng liên kết chênh nhau 10 kJ/mol giữa chỗ bậc một và chỗ bậc hai, và 19 giữa chỗ bậc một và chỗ bậc ba. Với chlorine bạn tìm được 3,2 và 4,0, một phần nhỏ của cả hai số ấy. Với bromine bạn tìm được 11,3 và 16,8, gần bằng toàn bộ. Đây lại là đèo sớm và đèo muộn, nhìn thấy trong bốn con số.
- **Chuyện đổi chỗ.** Nếu đổi chỗ hai phần, hàng A sẽ cho 2,45, hàng C cho 0,58 và hàng D cho 16,0. Hàng C trông sai ngay, vì khi ấy hydrogen bậc hai lại *chậm* hơn hydrogen bậc một. Hàng D sẽ gần giống hàng E của bạn, và bạn đã biết chuyện ấy từ @sec:rad-printed. Nhưng 2,45 cho hàng A thì trông vẫn có thể đúng. Không có hàng B và hàng C thì không ai thấy lỗi.

Bạn đã cho thấy điều gì? Một con số mô tả được các hydrogen bậc hai của hai alkane, đúng đến khoảng 10 %. Với hydrogen bậc ba, bảng chỉ có một alkane, nên con số ấy chưa được thử ở đây. Nó là một công cụ tốt. Bạn cũng đã thấy phép kiểm tra bằng tính toán làm được gì và không làm được gì. Nó tìm ra lỗi khi câu trả lời sai ở xa các câu khác. Nó mù khi câu trả lời sai là một câu có thể đúng.

Còn một câu hỏi để ngỏ. Phần của sản phẩm phụ thuộc vào nhiệt độ, và không phải trang nào trong số này cũng nói bình của mình ở nhiệt độ bao nhiêu.

## Thay đổi một điều

- Đoán trước ba chloride của pentane với tốc độ từ hàng A. (Bạn nên nhận được khoảng 21 % 1-chloropentane, 52 % 2-chloropentane và 26 % 3-chloropentane.) Máy sắc kí khí dễ lẫn hai chất nào trong đó nhất, và bảng có giúp bạn ở chỗ ấy không?
- Đoán trước các bromide của butane với tốc độ 97. Câu trả lời sẽ thay đổi ra sao với 83 hoặc với 117?
- Tìm thêm một trang về 2-methylpropane và chlorine, bằng ngôn ngữ nào cũng được. Nó in hàng D hay hàng E? Nếu là hàng E, hãy viết cho tác giả một lá thư lịch sự với một dòng tính.
