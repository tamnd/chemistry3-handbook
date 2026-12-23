---
title: Khi nào thì dùng được?
source: content/P4-chemical-kinetics/06-the-ingredient-that-you-never-see/07-when-is-it-fair.md
source_hash: 948ab2df
translator: agent:vi-2026-12
reviewed_by: ""
---

**Một bài thực hành trên giấy.** Bạn cần cái bảng dưới đây và một máy tính bỏ túi, hoặc một bảng tính. Các hằng số chính xác do một chương trình tính cho cuốn sách này, và ở đây không có gì được đo.

## Câu hỏi

Bạn có chín cơ chế thuộc loại $\ce{A <=> B}$, $\mathrm{B} \longrightarrow \mathrm{C}$. Trong bao nhiêu cơ chế thì bạn được dùng trạng thái dừng? Trong bao nhiêu cơ chế thì được dùng lối tắt $Kk_2$? Và bạn có thể biết điều đó trước khi có câu trả lời chính xác không?

::: lab lab:nev-when-is-it-fair (Khi nào thì dùng được?) {kind=activity materials=none}

Với mỗi bộ hằng số, một chương trình đã theo dõi A, B và C từ lúc đầu, không bỏ đi thứ gì. Sau một thời gian, A và B cùng phai đi, và trong bảng có hằng số của sự phai chung này. Đó là thứ mà một nhà hoá học kiên nhẫn sẽ đo được.

::: figure fig:nev-data-lab-grid {fig=p4-06-data-lab-grid width=1}
Chín bộ số, và những cột trống dành cho bạn. Mọi hằng số theo 1/s.
:::

**Việc của bạn.**

1. **Hai công thức.** Với mỗi bộ số, hãy tính hằng số của trạng thái dừng, $k_1k_2/(k_{-1} + k_2)$, và lối tắt, $k_1k_2/k_{-1}$.
2. **Hai sai số.** Mỗi công thức lệch khỏi hằng số chính xác bao nhiêu phần trăm? Hãy đánh dấu mọi kết quả đúng đến 5 phần trăm.
3. **Hai con số cho một tấm bản đồ.** Tính $k_{-1}/k_2$ và $q = k_1/(k_{-1} + k_2)$. Đặt chín bộ số thành chín điểm trên một bản đồ có hai trục này, cả hai đều logarit, và cho mỗi điểm một trong ba dấu: cả hai đều tốt, chỉ trạng thái dừng tốt, không công thức nào tốt.
4. **Một đường ranh.** Hãy vẽ một đường giữa "tốt" và "không công thức nào". Ở phía bên phải của bản đồ, nó nằm ở $q$ nào? Ở bên trái thì nó làm gì?
5. **Một lời cảnh báo tốt hơn.** Bài đọc nói rằng sai số của hằng số vào khoảng $q\,k_{-1}/(k_{-1} + k_2)$ khi nó nhỏ. Hãy thử điều này trên chín sai số của bạn. Nó hỏng ở đâu?

:::

## So sánh

Hãy làm xong phần của bạn trước đã. Đây là các con số của chúng tôi.

| Bộ số | Dừng | Sai số | Tắt | Sai số | $k_{-1}/k_2$ | $q$ |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 0,00488 | +0,5 % | 0,0050 | +3 % | 40 | 0,0049 |
| 2 | 0,980 | +0,04 % | 50 | × 51 | 0,02 | 0,020 |
| 3 | 0,250 | +1,3 % | 0,50 | × 2,0 | 1 | 0,025 |
| 4 | 0,323 | +10 % | 0,333 | +14 % | 30 | 0,11 |
| 5 | 3,95 | +0,1 % | 320 | × 81 | 0,013 | 0,099 |
| 6 | 4,00 | +31 % | 8,0 | × 2,6 | 1 | 0,50 |
| 7 | 0,588 | +29 % | 0,60 | +32 % | 50 | 0,29 |
| 8 | 5,45 | +25 % | 60 | × 14 | 0,10 | 0,91 |
| 9 | 0,0300 | +0,4 % | 0,075 | × 2,5 | 0,67 | 0,010 |

::: figure fig:nev-answer-map {fig=p4-06-answer-map width=1}
Chín bộ số trên bản đồ những chỗ dùng được. Hình vuông: cả hai công thức đúng đến 5 phần trăm. Chấm tròn: chỉ trạng thái dừng đúng. Dấu chéo: không công thức nào đúng. Tính ra.
:::

@fig:nev-answer-map là bản đồ của chúng tôi cho phần thứ ba của công việc.

- **Bao nhiêu?** Trạng thái dừng đúng đến 5 phần trăm trong năm trên chín bộ số: 1, 2, 3, 5 và 9. Lối tắt đúng trong một bộ, bộ đầu tiên.
- **Bạn có thể biết trước không?** Có. Ở phía bên phải của bản đồ, đường ranh nằm gần $q = 0{,}05$. Ở bên trái, nó đi lên, vì ở đó gần như mọi B đều đi tiếp, và hằng số là $k_1$ dù có phần dư hay không. Bộ 5 cho thấy điều đó: $q$ là 0,10, thế mà hằng số đúng đến một phần nghìn.
- **Mọi sai số có cùng một dấu.** Cả hai công thức đều quá cao trong cả chín bộ. Trạng thái dừng quên rằng một ít chất đang nằm trong B.
- **Lời cảnh báo tốt hơn** báo trước 0,5; 0,04; 1,3; 10 và 0,1 phần trăm cho năm bộ đầu, và điều này khớp. Với bộ 7, nó nói 29, và cũng đúng. Với bộ 6 nó nói 25 và với bộ 8 nó nói 8, trong khi sai số thật là 31 và 25. Nó được lập ra cho một $q$ nhỏ, còn ở đó $q$ là 0,5 và 0,9.

Bộ 4 và bộ 7 là những bộ nên nhớ. Đường về của chúng nhanh gấp 30 và 50 lần đường đi tiếp, nên nhiều người sẽ nói "cân bằng nhanh đứng trước" và đi lối tắt. Lối tắt lệch 14 và 32 phần trăm, và trạng thái dừng cũng chẳng khá hơn mấy. Chỗ khó không nằm ở cân bằng. B không còn hiếm nữa: khi cân bằng, nó bằng một phần mười của A ở bộ 4 và ba phần mười ở bộ 7.

**Dữ liệu loại bỏ điều gì.** Quy tắc "đường về nhanh là đủ để dùng lối tắt". Bộ 4 và bộ 7 có một đường về nhanh, và chúng hỏng.

**Chúng không cho biết được điều gì.** Rằng một phản ứng thật có thuộc họ này không. Cái bảng được làm ra với ba giai đoạn, nên nó buộc phải khớp với ba giai đoạn. Một cơ chế có thêm giai đoạn thứ tư có thể cho cũng những hằng số ấy.
