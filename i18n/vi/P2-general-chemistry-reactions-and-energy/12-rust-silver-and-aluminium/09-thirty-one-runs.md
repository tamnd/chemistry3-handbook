---
title: Ba mươi mốt lần đo với bạc
source: content/P2-general-chemistry-reactions-and-energy/12-rust-silver-and-aluminium/09-thirty-one-runs.md
source_hash: 72e0bd05
translator: agent:vi-2026-12
reviewed_by: ""
---

**Một bài thực hành trên giấy.** Bạn cần bảng dưới đây, một máy tính bỏ túi và tệp `data/P2/craig-1960/extract/runs.csv`, mở được bằng phần mềm bảng tính. Một chương trình đã gõ các con số hai lần từ ảnh chụp trang in, và hai bản gõ khớp nhau. Chưa có người nào so chúng với bài báo.

## Câu hỏi

Ở @sec:cor-coulometer, bốn người đã hoà tan bạc bằng một dòng điện đã biết và tìm ra hằng số Faraday chính xác đến 2 phần trong 100 000. Bảng của họ có 31 lần đo, nhưng giá trị cuối cùng của họ không phải là trung bình cộng của bảng. Một nhóm lần đo cho kết quả hơi khác các lần còn lại, các tác giả tìm ra lí do, và họ hiệu chỉnh nhóm ấy rồi mới lấy trung bình [@craig1960]. Họ làm thế có đúng không? Nếu là bạn, bạn sẽ bỏ nhóm ấy đi, hiệu chỉnh nó, hay dùng nguyên như vậy?

::: lab lab:cor-silver-1960 (Các lần đo từ 1956 đến 1958) {kind=data data=craig-1960}

Đừng làm lại thí nghiệm này ở nhà. Bình đo của nó chứa perchloric acid, chất làm bỏng da và có thể làm những thứ khác bốc cháy. Ở đây chỉ làm việc với các con số.

Mỗi hàng là một lần đo: điện tích, lượng bạc mà tấm bạc mất đi vì dòng điện, và những hạt bạc đã rơi ra. Các tác giả đã cân các hạt ấy, và khối lượng mất đi không tính chúng.

| Lần đo | Bạc, nung lần cuối trong | Điện tích, C | Bạc đã tan, g | Hạt rơi, g |
| --- | --- | --- | --- | --- |
| 1 | xưởng đúc tiền, lô 1, hydrogen | 3664,4323 | 4,096763 | 0,020678 |
| 3 | xưởng đúc tiền, lô 1, hydrogen | 3664,1979 | 4,096574 | 0,767097 |
| 9 | xưởng đúc tiền, lô 2, chân không | 3562,4159 | 3,982688 | 0,104516 |
| 17 | xưởng đúc tiền, lô 2, hydrogen | 3562,4233 | 3,982423 | 0,269498 |
| 18 | tự tinh chế, chân không | 3665,5447 | 4,098127 | 0,016516 |
| 24 | tự tinh chế, chân không | 3665,1505 | 4,097576 | 0,002229 |
| 29 | tự tinh chế, hydrogen | 3665,4962 | 4,097935 | 0,000940 |

Tệp có đủ 31 lần đo. Cột cuối của nó, `equivalent_mg_per_C`, là lượng bạc cho mỗi culông sau một hiệu chỉnh nhỏ vì tạp chất trong kim loại.

**Việc của bạn.**

1. **Một lần đo tính bằng tay.** Tính $F = MQ/m$ cho các lần đo 9 và 24, với $M = \qty{107.8682}{g/mol}$ và giữ mọi chữ số.
2. **Tất cả các lần đo.** Trong bảng tính, tính $F$ từ cột cuối cho từng lần đo. Tìm trung bình, độ lệch chuẩn và sai số chuẩn của trung bình.
3. **Kiểm tra bài báo.** Trong tệp có cả thời gian và cường độ dòng điện. Nhân chúng với nhau và so với điện tích đã in. Ở những lần đo nào hai số chênh nhau quá 0,01 C?
4. **Các hạt rơi.** Ở lần đo 3, $F$ sẽ là bao nhiêu nếu có người quên các hạt rơi và tính chúng là đã tan? Vẽ $F$ theo khối lượng hạt rơi cho mọi lần đo. Cách hiệu chỉnh của các tác giả có hiệu quả không?
5. **Năm loại.** Xếp các lần đo theo loại bạc. Cho biết trung bình và sai số chuẩn của mỗi loại. Rồi so mọi lần đo với bạc nung trong hydrogen với mọi lần đo với bạc nung trong chân không.
6. **Lựa chọn của bạn.** Bạn sẽ dùng những lần đo nào, và vì sao? Hãy viết lí do ra trước khi tính trung bình của lựa chọn ấy.

:::

## So sánh

Hãy tự làm phần của mình trước.

- **Tính bằng tay.** Khi chưa hiệu chỉnh vì tạp chất, lần đo 9 cho 96 485,4 C/mol và lần đo 24 cho 96 484,7 C/mol.
- **Tất cả các lần đo.** Trung bình là 96 486,2 C/mol. Độ lệch chuẩn là 1,8 và sai số chuẩn là 0,3 C/mol.
- **Phép kiểm tra.** Có hai lần đo nổi hẳn lên, lần 18 với 0,03 C và lần 27 với 0,05 C. Chênh lệch ấy nhiều nhất là 14 phần triệu, nhỏ hơn độ phân tán của các lần đo. Trong các điện tích có những hiệu chỉnh nhỏ cho lúc bắt đầu của mỗi lần đo, mà bảng không ghi ra. Vì thế chúng tôi không biết hai chỗ này có phải là lỗi in hay không.
- **Các hạt rơi.** Nếu quên chúng, lần đo 3 cho 81 300 C/mol, sai hỏng hẳn. Có tính chúng thì nó cho 96 484. Trên đồ thị, các điểm không cho thấy độ dốc nào, cho đến tận lần đo 3, khi các hạt rơi nặng bằng một phần năm lượng đã tan. Vậy việc cân các hạt rơi đã có hiệu quả.
- **Năm loại.** Chúng có trong @fig:cor-data-five-kinds. 15 lần đo với hydrogen có trung bình 96 487,0 ± 0,5, và 16 lần đo với chân không có 96 485,5 ± 0,4. Hiệu là 1,5 ± 0,6 C/mol, bằng hai lần rưỡi sai số chuẩn. Nếu chỉ do ngẫu nhiên thì khoảng 75 trường hợp mới có một lần hiệu lớn đến thế.
- **Lựa chọn.** Các tác giả cũng thấy chỗ khác nhau ấy, và họ có một lí do. Bạc nung trong hydrogen giữ lại một lượng rất nhỏ khí này. Hydrogen cũng nhường electron, và một gam hydrogen nhường nhiều bằng 108 g bạc. Vậy có những electron đi qua dây mà không có chút bạc nào mất đi, và $F$ ra cao quá. Họ không vứt những lần đo ấy đi. Họ hiệu chỉnh chúng vì hydrogen rồi lấy trung bình của cả 31, được 96 485,6 C/mol. Cái thước của họ là bạc tự tinh chế nung trong chân không, các lần đo 18 đến 26. Bạc này chưa bao giờ gặp hydrogen nên không cần hiệu chỉnh, và trung bình của chín lần đo ấy cũng là 96 485,6 C/mol.

::: figure fig:cor-data-five-kinds {fig=p2-12-data-five-kinds width=1}
Các lần đo xếp thành năm hàng. Mỗi vòng tròn là một lần đo, và mỗi thanh là trung bình của hàng với sai số chuẩn. Tính từ số liệu của [@craig1960] với 107,8682 g/mol cho bạc. Đường kẻ là giá trị ngày nay, giá trị mà năm 1960 chưa ai biết.
:::

**Bỏ đi, hay hiệu chỉnh?** Cả hai đều nguy hiểm, vì người ta có thể làm mãi cho đến khi vừa ý với câu trả lời. Có ba câu hỏi giúp ta.

- *Có kiểm tra được lí do ấy bằng cách khác không?* Ở đây thì được. Bạc nằm trong hydrogen càng lâu thì $F$ ra càng cao, ở cả ba loại bạc. Các tác giả đi theo đường ấy ngược về không giờ. Đó là cách hiệu chỉnh của họ, và sau khi hiệu chỉnh thì 15 lần đo cho đúng $F$ của chín lần kia, chính xác đến 1 phần triệu.
- *Lí do ấy có đúng cho mọi lần đo cùng loại không?* Họ hiệu chỉnh cả 15, kể cả những lần trước đó trông vẫn tốt.
- *Các lần đo khác có được in ra không?* Có, và vì thế hôm nay bạn kiểm tra được. Bài báo còn có thêm chín lần đo không nằm trong bảng 31 lần. Bạc của chúng đã ở trong hydrogen ba ngày, và nó có lẫn một ít palladium, một kim loại hút khí này. Sau khi hiệu chỉnh vì hydrogen, chúng vẫn cách giá trị cuối cùng 8 phần trong 100 000, hơn bốn lần sai số đã công bố. Các tác giả dành cho chúng một trang riêng.

Lí do đến sau khi họ đã thấy các con số, và một người đọc cẩn thận phải nhớ điều đó. Vậy hãy thử những lựa chọn khác. 16 lần đo với chân không, tính cả bạc của xưởng đúc tiền, cho 96 485,5. Cả 31 lần cho 96 486,2. Cả hai đều nằm trong khoảng ±1,6 C/mol suy ra từ sai số đã công bố. Đó là dấu hiệu tốt cho một thanh sai số: nó đủ rộng để chứa những lựa chọn mà người khác có thể đã làm.

**Con số 1,6 từ đâu ra?** 31 lần đo đã hiệu chỉnh có sai số chuẩn 0,5 C/mol, chưa bằng một phần ba của nó. Nhưng trong ba trường hợp thì sai số chuẩn chỉ chứa được giá trị đúng chừng hai trường hợp. Các tác giả đòi hỏi 19 trên 20, và muốn thế thì phải lấy gấp đôi, tức 1,0 C/mol. Rồi họ cộng thêm 0,6 cho các nguồn sai số đã biết mà lần đo nào cũng mắc như nhau. Làm lại bao nhiêu lần cũng không làm chúng lộ ra.

## Thay đổi một điều

- Bỏ lần đo 17 và 18, lần cao nhất và lần thấp nhất. Mỗi trung bình ở bước 5 xê dịch bao nhiêu? "Nó nằm xa quá" có phải là loại lí do mà chúng ta đòi hỏi không?
- Bạc tự tinh chế chỉ được dùng trong năm 1958, còn bạc của xưởng đúc tiền chỉ dùng trước đó. Vậy loại bạc và năm đo thay đổi cùng nhau. Giữa hai năm ấy còn điều gì khác có thể đã thay đổi?
- Chia 96 485,6 C/mol cho điện tích của một electron, $\const[10]{e}$. Bạn được con số nào?
