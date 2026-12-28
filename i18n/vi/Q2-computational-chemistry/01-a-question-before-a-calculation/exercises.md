---
title: Bài tập
source: content/Q2-computational-chemistry/01-a-question-before-a-calculation/exercises.md
source_hash: "ed78347b"
translator: agent:vi-2026-12
reviewed_by: ""
---

Một sao là bước đầu tiên. Hai sao cần hai ý tưởng, hoặc một đồ thị. Ba sao có thể mất cả buổi tối, và mỗi bài như thế có một gợi ý trong phần lời giải. Hãy đoán trước khi tính, và viết điều bạn đoán ra. Dùng 1 $E_\mathrm{h}$ = 2625,5 kJ/mol và $RT$ = 2,479 kJ/mol ở 25 °C. Tất cả đều là việc trên giấy.

## Những bước đầu tiên

::: exercise exr:pln-three-conversions {level=1 kind=computation}
Hãy đổi đơn vị.

- *(a)* −1,1167 $E_\mathrm{h}$, năng lượng của phân tử hydrogen lấy từ tấm thẻ nhỏ của Tập Q1, Chương 13, ra kJ/mol.
- *(b)* 0,00010 $E_\mathrm{h}$ ra kJ/mol.
- *(c)* 436 kJ/mol, độ bền liên kết của $\ce{H2}$, ra $E_\mathrm{h}$.
- *(d)* Một bài báo in hai năng lượng toàn phần với ba chữ số thập phân và bàn về một khoảng chênh 2 kJ/mol. Bạn nói gì?
:::

::: exercise exr:pln-name-the-two-runs {level=1 kind=context}
Hãy nêu hai vế của mỗi câu hỏi, và nói xem các nguyên tử có cân bằng không.

- *(a)* Ép một phân tử ammonia cho phẳng ra tốn bao nhiêu năng lượng? (Khí này gây bỏng da và mắt, và độc khi hít phải [@pubchemammonia2026].)
- *(b)* Hai phân tử nước giữ nhau mạnh đến đâu?
- *(c)* Formaldehyde có toả nhiệt khi nhận hydrogen và trở thành methanol không? (Formaldehyde gây bỏng da và có thể gây ung thư [@njformaldehyde2016], còn methanol là chất độc có thể làm mù và làm chết người [@pubchemmethanol2026]. Ở đây chúng chỉ là những cái tên trong một phương trình.)
- *(d)* Liên kết $\ce{O-H}$ của methanol có dài hơn của nước không?
:::

::: exercise exr:pln-size-of-a-vibration {level=1 kind=estimation}
Nước có ba dao động, gần 3700; 1600 và 3800 cm⁻¹. Mỗi dao động giữ nửa lượng tử ngay cả ở 0 K. Một sóng 1000 cm⁻¹ có lượng tử 11,96 kJ/mol.

- *(a)* Hãy đoán: năng lượng của sự rung này gần 1, gần 50 hay gần 1000 kJ/mol?
- *(b)* Hãy tính nó, theo kJ/mol và theo $E_\mathrm{h}$.
- *(c)* Nó là bao nhiêu phần của năng lượng toàn phần? Và so với khoảng chênh 4 kJ/mol thì sao?
- *(d)* Sự rung này không có trong $E$. Khi nào thì được phép quên nó trong một hiệu số?
:::

::: exercise exr:pln-read-the-file {level=1 kind=context}
Hãy lấy tệp đầu vào của @fig:pln-input. Với mỗi thay đổi, hãy nói xem năng lượng ra có đổi không, và cái đã đổi là mô hình, là câu hỏi hay chỉ là hình vẽ trên trang.

- *(a)* Có người dời cả ba nguyên tử sang phải 1 Å.
- *(b)* Có người đổi `cc-pvdz` thành `cc-pvtz`.
- *(c)* Có người đổi điện tích thành 1 và số electron độc thân thành 1.
- *(d)* Có người gõ toạ độ theo bohr và để nguyên mọi thứ khác.
- *(e)* Có người viết thêm một dòng phía trên tệp: "nước ở 25 °C".
:::

::: exercise exr:pln-one-wrong-unit {level=1 kind=data}
Bốn người tính khoảng chênh giữa dạng gập và dạng thẳng của butane theo cùng một cách. Các ghi chép của họ là do chúng tôi nghĩ ra, và một người đã viết sai đơn vị.

| Người | Khoảng chênh |
| --- | --- |
| A | 0,00107 $E_\mathrm{h}$ |
| B | 2,81 kJ/mol |
| C | 0,67 kJ/mol |
| D | 0,0291 eV |

- *(a)* Đưa cả bốn về kJ/mol. Một eV là 96,485 kJ/mol.
- *(b)* Ai sai, và người ấy định viết đơn vị nào?
- *(c)* Bao nhiêu phần phân tử ở dạng gập khi nhiệt độ là 25 °C, theo ghi chép của B, và theo ghi chép của C nếu để nguyên? Đó có phải lỗi nhỏ không?
:::

## Hai ý tưởng, hoặc một đồ thị

::: exercise exr:pln-factor-both-ways {level=2 kind=derivation}
Gọi $f$ là thừa số mà một hằng số cân bằng bị sai đi.

- *(a)* Chứng tỏ rằng thừa số $f$ ứng với sai số $\delta = RT\ln f$.
- *(b)* Ở 25 °C, sai số nào gây ra thừa số hai?
- *(c)* Một chất phản ứng qua hai bước nối tiếp nhau, và cả hai năng lượng Gibbs đều cao hơn 3 kJ/mol. Hằng số của toàn phản ứng sai đi bao nhiêu lần? Từ hai thừa số suy ra điều này thế nào?
- *(d)* Ở 25 °C, thừa số mười ứng với 5,7 kJ/mol. Ở 500 K thì bao nhiêu?
:::

::: exercise exr:pln-three-gaps {level=2 kind=computation}
Ba cặp hình dạng, A và B, mỗi loại một hình dạng. Khoảng chênh là $E_\mathrm{B} - E_\mathrm{A}$ theo kJ/mol. Hãy coi nó là khoảng chênh năng lượng Gibbs ở 25 °C.

| Cặp | Khoảng chênh | Sai số của phương pháp |
| --- | --- | --- |
| 1 | 12 | 8 |
| 2 | 3 | 2 |
| 3 | 6 | 8 |

- *(a)* Vẽ ba dải trên cùng một trục có đánh dấu số không.
- *(b)* Với cặp nào thì chắc chắn A gặp nhiều hơn?
- *(c)* Tính phần nhỏ nhất và phần lớn nhất của B cho từng cặp.
- *(d)* Một phương pháp tốt hơn có lợi nhất cho cặp nào, nếu bạn muốn biết *phần của mỗi dạng*? Còn nếu bạn muốn biết *dấu*?
:::

::: exercise exr:pln-one-atom-in-gas {level=2 kind=context views=true}
Một chương trình cho $E$ của một nguyên tử argon trong khoảng không. Có người xin "năng lượng Gibbs hoà tan của nó trong nước".

- *(a)* Bằng hình: vẽ hai vế của câu hỏi này. Trong mỗi hộp phải có bao nhiêu hạt?
- *(b)* Bằng kí hiệu: viết năng lượng Gibbs hoà tan thành một hiệu số. Chương trình đã có một phần của số hạng nào?
- *(c)* Bằng lời, cho một người bạn chưa đọc chương này: vì sao không phép tính nào trên một nguyên tử cho được câu trả lời?
- *(d)* Còn phải cố định điều gì nữa thì con số mới có một giá trị duy nhất? Hãy nghĩ xem mỗi bên có bao nhiêu argon trong một lít.
:::

::: exercise exr:pln-paragraph-with-holes {level=2 kind=context}
@fig:pln-paragraph có một đoạn văn trong phần phương pháp của một bài báo. Đoạn này do chúng tôi nghĩ ra, nhưng những đoạn như thế có thật.

- *(a)* Tìm bốn lỗ hổng. Với mỗi lỗ hổng, hãy viết câu hỏi mà bạn sẽ gửi cho tác giả.
- *(b)* Lỗ hổng nào làm con số thành vô dụng, và lỗ hổng nào chỉ làm nó khó lặp lại?
- *(c)* Viết lại đoạn văn với những dữ kiện nghĩ ra nhưng đầy đủ. Bạn cần thêm bao nhiêu chữ?
:::

::: figure fig:pln-paragraph {fig=q2-01-problem-paragraph-with-holes width=1}
Dành cho @exr:pln-paragraph-with-holes. Một đoạn văn về phương pháp do chúng tôi nghĩ ra, có bốn lỗ hổng.
:::

::: exercise exr:pln-eight-digits {level=2 kind=context views=true}
Hai chương trình cho cùng một năng lượng đến tám chữ số với cùng một đầu vào.

- *(a)* Bằng danh sách: viết ra ba lỗi mà sự trùng khớp này loại trừ, và ba lỗi mà nó không loại trừ.
- *(b)* Bằng hình: vẽ một tấm bia với giá trị đo được ở giữa. Đánh dấu hai chương trình. Rồi đánh dấu cũng hai chương trình ấy với một bộ hàm khác.
- *(c)* Bằng một câu: hai chương trình chỉ khớp nhau ba chữ số thì cho thấy điều gì?
- *(d)* Một bài báo viết: "Kết quả đã được xác nhận bằng một chương trình thứ hai." Cái gì đã được xác nhận?
:::

::: exercise exr:pln-hidden-question {level=2 kind=context}
"A có bền hơn B không?" là cách nói tắt của một câu hỏi dài hơn. Hãy viết câu dài cho mỗi trường hợp, và nói xem hai năng lượng có trả lời được nó không.

- *(a)* Ethanol có bền hơn dimethyl ether không?
- *(b)* Acetone có bền hơn nước không?
- *(c)* Hình dạng alanine mang hai điện tích có bền hơn dạng trung hoà không?
- *(d)* Một hỗn hợp hydrogen và oxygen nằm trong bình kín một trăm năm. Nó có bền không?
:::

## Cho một buổi tối dài

::: exercise exr:pln-share-to-five {level=3 kind=derivation}
Hai hình dạng, mỗi loại một, có khoảng chênh $\Delta$. Phần của dạng nằm trên là $x = 1/(1 + \mathrm{e}^{\Delta/RT})$.

- *(a)* Chứng tỏ rằng một sai số nhỏ $\delta$ của khoảng chênh làm phần ấy đổi đi $-x(1 - x)\,\delta/RT$.
- *(b)* Phần ấy nhạy nhất ở khoảng chênh nào? Ở đó khoảng chênh phải đúng đến mức nào để phần ấy đúng đến 0,05 ở 25 °C?
- *(c)* Bây giờ lấy $\Delta$ = 10 kJ/mol. Đừng dùng công thức của (a), mà hãy tính xem khoảng chênh được phép tụt bao nhiêu thì phần ấy tăng thêm 0,05. Vì sao công thức của (a) không dùng được ở đây?
- *(d)* Một hình dạng có bạn sinh đôi, như ở butane. Làm lại (b) cho phần của cả hai dạng gập cộng lại.
:::

::: exercise exr:pln-hot-enough {level=3 kind=computation}
Sai số 4 kJ/mol là thừa số 5,0 ở 25 °C.

- *(a)* Ở nhiệt độ nào thì nó chỉ còn là thừa số hai?
- *(b)* Ở 77 K, nhiệt độ của nitrogen đang sôi, thừa số là bao nhiêu?
- *(c)* Một người bạn kết luận: "Vậy phép tính tốt hơn với các phản ứng nóng." Hãy tìm xem trong câu ấy cái gì đúng và cái gì sai. Nhớ rằng $\Delta G = \Delta H - T\Delta S$, và $\Delta S$ cũng là thứ được tính ra.
- *(d)* Giả sử $\Delta H$ có sai số 4 kJ/mol và $\Delta S$ có sai số 8 J/(mol K), và cả hai đều làm $\Delta G$ quá cao. Khi nóng lên mãi, thừa số tiến gần đến giá trị nào?
:::

::: exercise exr:pln-what-cancels-in-water {level=3 kind=estimation}
**Trước hết hãy đoán sai số.** Hartree-Fock với 201 hàm cho −76,0670 $E_\mathrm{h}$ cho nước và −75,8188 $E_\mathrm{h}$ cho ba nguyên tử tự do. Với năng lượng giữ các nguyên tử lại với nhau, sai số của nó là bao nhiêu phần trăm? Hãy viết điều bạn đoán ra: 1, 10 hay 30 phần trăm.

- *(a)* Năng lượng đo được của ba nguyên tử là −76,1093 $E_\mathrm{h}$, và để tháo rời phân tử người ta đo được 927 kJ/mol. Năng lượng thật của phân tử là bao nhiêu, nếu bạn bỏ qua chuyển động của các hạt nhân? (Bỏ qua như vậy là sai khoảng 50 kJ/mol. Hãy nhớ điều đó.)
- *(b)* Tính sai số của phương pháp cho các nguyên tử, cho phân tử và cho hiệu số, theo kJ/mol.
- *(c)* Bao nhiêu phần sai số của phân tử đã triệt tiêu? Bạn đoán có đúng không?
- *(d)* Vì sao nó không triệt tiêu tốt như giữa hai hình dạng của ethanol? Phân tử có cái gì mà các nguyên tử không có?
:::

::: exercise exr:pln-a-page-of-your-own {level=3 kind=context}
Hãy lấy một câu hỏi của riêng bạn về một chất trong bếp nhà mình. Không cần tính gì cả.

- *(a)* Viết ra bảy phần.
- *(b)* Một ngày sau, hãy tự hỏi mình mười câu hỏi của @lab:pln-write-the-plan.
- *(c)* Nhiều câu hỏi về bếp núc dừng lại ở phần 3, vì không mô hình vài phân tử nào trả lời được chúng. Nếu câu của bạn thuộc loại này, hãy nói xem thiếu cái gì, rồi sửa câu hỏi cho đến khi có thể trả lời được.
:::
