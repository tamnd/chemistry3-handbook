---
title: Đường cong đã biết làm giám khảo
source: content/Q1-quantum-chemistry/11-two-pictures-of-h2/07-the-known-curve.md
source_hash: 050651c3
translator: agent:vi-2026-12
reviewed_by: ""
---

**Bài thực hành trên giấy.** Bạn cần cái bảng, một máy tính bỏ túi và giấy kẻ ô. Năm hàm là do chúng tôi tự tính, và một chương trình đã so các điểm thấp nhất của chúng với những giá trị đã công bố. Đường cong đã biết được chép từ một bài báo [@pachucki2010]. Chưa có người nào làm thử bài này.

## Câu hỏi

Bạn được mời đánh giá năm phép gần đúng. Mỗi phép một con số thì tiện, nhưng không công bằng. Đánh giá một *đường cong* thì phải làm thế nào?

::: lab lab:pic-the-known-curve (Năm hàm trước giám khảo) {kind=data data=h2-five-functions}

**Cái bảng.** Khoảng cách tính bằng bohr và năng lượng tính bằng hartree. Hai nguyên tử tự do có −1.

| $R$ | Đã biết | Một orbital, giữ nguyên | Mỗi nguyên tử một electron, giữ nguyên | Một orbital, kích thước tốt nhất | Mỗi nguyên tử một electron, kích thước tốt nhất | Hàm trộn, kích thước tốt nhất |
| --: | --: | --: | --: | --: | --: | --: |
| 1,0 | −1,1245 | −0,9859 | −0,9964 | −1,0799 | −1,0886 | −1,0937 |
| 1,2 | −1,1649 | −1,0594 | −1,0720 | −1,1197 | −1,1290 | −1,1362 |
| 1,4 | −1,1745 | −1,0909 | −1,1055 | −1,1282 | −1,1390 | −1,1478 |
| 1,6 | −1,1686 | −1,0991 | −1,1157 | −1,1209 | −1,1344 | −1,1440 |
| 1,8 | −1,1551 | −1,0938 | −1,1130 | −1,1055 | −1,1227 | −1,1325 |
| 2,0 | −1,1381 | −1,0808 | −1,1036 | −1,0863 | −1,1080 | −1,1177 |
| 3,0 | −1,0573 | −0,9828 | −1,0417 | −0,9847 | −1,0417 | −1,0470 |
| 4,0 | −1,0164 | −0,8954 | −1,0113 | −0,9074 | −1,0114 | −1,0128 |
| 6,0 | −1,0008 | −0,7951 | −1,0005 | −0,8202 | −1,0005 | −1,0005 |
| 10,0 | −1,0000 | −0,7386 | −1,0000 | −0,7639 | −1,0000 | −1,0000 |

**Việc của bạn.**

1. **Vẽ.** Đưa đường cong đã biết lên giấy kẻ ô, và năm đường kia bằng những màu khác. @fig:pic-data-lab có một cái khung với các điểm đã biết ở trong.
2. **Xếp hạng trước khi tính.** Hãy nhìn hình bạn vẽ và xếp năm hàm từ tốt đến xấu. Viết thứ tự ấy ra.
3. **Độ sâu.** Lấy số thấp nhất của mỗi cột. Nó thấp hơn −1 bao nhiêu, tính bằng electronvolt (1 hartree là 27,21 eV)?
4. **Độ dài.** Khoảng cách tốt nhất nằm giữa các hàng. Hãy đọc nó từ các đường cong của bạn, và cho nó bằng picômét (1 bohr là 52,92 pm).
5. **Đầu xa.** Ở 10 bohr, mỗi đường cong cách −1 bao nhiêu?
6. **Sai số dọc đường.** Hãy tính hàm trừ đi đường cong đã biết ở 1,4; 2; 3; 4 và 6 bohr, cho ba cột cuối. Vẽ ba sai số thành ba đường cong riêng.
7. **Mỗi chỗ một từ.** Hãy lập một bảng có năm hàng và ba cột: độ sâu, độ dài, đầu xa. Trong mỗi ô hãy viết *một từ* đánh giá, không viết số. Rồi so với thứ tự của bạn ở bước 2.
8. **Một cái bẫy.** Có người tính độ sâu của hàm thứ ba là "năng lượng ở 10 bohr trừ năng lượng ở đáy" và được 9,9 eV. Đó có phải là lỗi tính toán không?

:::

::: figure fig:pic-data-lab {fig=q1-11-data-lab-five-functions width=1}
Cái khung cho bước 1. Các điểm là đường cong đã biết. Năm đường kia để bạn vẽ.
:::

## So sánh

Hãy làm tám bước trước. Rồi mới nhìn vào đây.

| Hàm | Độ sâu, eV | Độ dài, pm | Sai số ở 10 bohr, eV |
| --- | --: | --: | --: |
| một orbital, nguyên tử giữ nguyên | 2,70 | 85 | 7,1 |
| mỗi nguyên tử một electron, nguyên tử giữ nguyên | 3,15 | 87 | 0,0 |
| một orbital, kích thước tốt nhất | 3,49 | 73 | 6,4 |
| mỗi nguyên tử một electron, kích thước tốt nhất | 3,78 | 75 | 0,0 |
| hàm trộn, kích thước tốt nhất | 4,02 | 76 | 0,0 |
| đường cong đã biết | 4,75 | 74 | |

Các độ dài của bạn có thể khác những số này 1 hoặc 2 pm, vì chúng được đọc giữa các hàng. Chương trình tìm được 4,03 eV cho hàm trộn, vì điểm thấp nhất của nó không có trong bảng.

- **Sai số dọc đường**, tính bằng electronvolt:

| $R$, bohr | Một orbital | Mỗi nguyên tử một electron | Hàm trộn |
| --: | --: | --: | --: |
| 1,4 | 1,26 | 0,96 | 0,73 |
| 2 | 1,41 | 0,82 | 0,56 |
| 3 | 1,98 | 0,43 | 0,28 |
| 4 | 2,97 | 0,14 | 0,10 |
| 6 | 4,91 | 0,01 | 0,01 |

- **Đọc các sai số.** Hai sai số tắt dần khi hai nguyên tử rời xa nhau. Ở nơi các electron gần nhau, một hàm có nhiều việc phải làm, còn khi chúng ở xa nhau thì nó có ít việc. Sai số của một orbital thì *tăng*. Đó không phải là một chi tiết còn thiếu. Đó là một điều sai ở ngay trong hàm.
- **Mỗi chỗ một từ.** Các từ của chúng tôi là: nông, dài, sai; nông, dài, đúng; tạm, đúng, sai; tạm, đúng, đúng; khá, đúng, đúng. Các từ của bạn có thể khác. Có hàm nào bị "xấu" ở cả ba cột không?
- **Cái bẫy.** Phép tính đúng: $(-0{,}7639 + 1{,}1282) \times 27{,}21 = 9{,}9$ eV. Nhưng đường cong ấy được tính từ chính cái đầu sai của nó. Độ sâu 3,49 eV và độ sâu 9,9 eV thuộc về cùng một hàm. Vậy trước khi tin một năng lượng liên kết từ một chương trình, hãy hỏi: *tính từ đâu?*

**Bạn đã tìm thấy gì?** Hàm có kích thước tốt nhất và một orbital cho độ dài đúng đến 1 pm. Nó cũng có sai số lớn thứ nhì trong bảng. Chỉ một con số thì có thể khen một đường cong xấu. Nếu một chương trình cho bạn xem một con số đẹp, hãy đòi nó con số thứ hai ở một chỗ khác.
