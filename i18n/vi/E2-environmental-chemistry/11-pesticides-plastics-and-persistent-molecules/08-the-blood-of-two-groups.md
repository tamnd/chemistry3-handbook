---
title: Máu của hai nhóm người
source: content/E2-environmental-chemistry/11-pesticides-plastics-and-persistent-molecules/08-the-blood-of-two-groups.md
source_hash: b1cd34a1
translator: agent:vi-2026-12
reviewed_by: ""
---

Đây là một bài thí nghiệm trên giấy. Năm 2007, Geary Olsen và các đồng nghiệp in một bảng có 26 dòng. Mỗi dòng là một người, có số thứ tự và không có tên. Tất cả từng làm việc ở một trong hai nhà máy sản xuất những chất như thế, và tất cả đã nghỉ hưu. Bảng cho biết PFOS trong máu của họ lúc đầu, khoảng năm năm sau, và chu kì bán huỷ suy ra từ đó [@olsen2007]. Năm 2018, Ying Li và các đồng nghiệp đo chính điều ấy ở 106 người Ronneby [@li2018]. Hai nghiên cứu có khớp nhau không? Và thị trấn phải đợi bao lâu?

::: lab lab:pop-ronneby (Hai nghiên cứu và một thị trấn) {kind=data data=pfas-half-lives}

Bạn cần cái bảng, một máy tính bỏ túi, giấy kẻ ô vuông và một giờ. Bảng có PFOS của 26 người, xếp theo giá trị đầu. Hai chất kia nằm trong tệp `data/E2/pfas-half-lives/extract/persons.csv`.

| Người | Đầu (ng/mL) | Cuối (ng/mL) | Chu kì bán huỷ (năm) | Người | Đầu (ng/mL) | Cuối (ng/mL) | Chu kì bán huỷ (năm) |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 145 | 70 | 4,4 | 14 | 632 | 213 | 3,4 |
| 2 | 156 | 37 | 2,4 | 15 | 691 | 391 | 6,7 |
| 3 | 218 | 82 | 3,9 | 16 | 766 | 383 | 5,1 |
| 4 | 258 | 74 | 3,0 | 17 | 846 | 430 | 6,7 |
| 5 | 259 | 148 | 6,3 | 18 | 924 | 293 | 2,5 |
| 6 | 323 | 129 | 3,5 | 19 | 929 | 802 | 21,7 |
| 7 | 443 | 242 | 4,9 | 20 | 1033 | 500 | 4,1 |
| 8 | 477 | 187 | 3,9 | 21 | 1079 | 500 | 4,8 |
| 9 | 545 | 424 | 7,6 | 22 | 1090 | 478 | 4,3 |
| 10 | 551 | 207 | 3,8 | 23 | 1190 | 539 | 4,7 |
| 11 | 572 | 296 | 5,4 | 24 | 1420 | 1003 | 8,5 |
| 12 | 617 | 226 | 3,2 | 25 | 1500 | 839 | 6,8 |
| 13 | 620 | 249 | 3,7 | 26 | 3490 | 1740 | 5,4 |

Với Ronneby, bạn cần ba con số: ở lần xét nghiệm đầu, trung vị là 345 ng/mL PFOS; chu kì bán huỷ trung bình là 3,4 năm [3,1 đến 3,7]; và ở một thị trấn gần đó, nơi người ta uống từ nguồn khác, trung vị là 4,21 ng/mL.

1. **Dự đoán.** 26 chu kì bán huỷ sẽ gần như bằng nhau, hay có cái dài gấp đôi cái khác? Hãy viết ra trước khi nhìn vào cột ấy.
2. **Một hàng chấm.** Vẽ một vạch từ 0 đến 25 năm. Đặt lên đó một chấm cho mỗi chu kì bán huỷ trong 26 cái. Bạn thấy gì ở đầu bên phải?
3. **Hai kiểu giá trị giữa.** Tính trung bình và trung vị của 26 giá trị. Rồi bỏ người số 19 ra và tính lại. Cái nào xê dịch nhiều hơn?
4. **Hãy nhìn người số 19.** Giá trị giảm từ 929 xuống 802. Bài báo cho sai số 3126 ngày với chu kì bán huỷ 7919 ngày. Trong năm năm, người này cho thấy được bao nhiêu phần của một chu kì bán huỷ?
5. **Chúng có khớp nhau không?** Đặt trung bình của Ronneby cùng khoảng của nó lên vạch của bạn. Bao nhiêu trong 26 người nằm trên 3,7 năm? Ở Ronneby, chín phần mười số người đứng ở giữa nằm từ 2,2 đến 6,2 năm. Bao nhiêu trong 26 người nằm trong khoảng ấy?
6. **Phần còn lại.** Tính PFOS trong máu ở Ronneby sau 2, 5, 10 và 20 năm, một lần với 3,4 năm và một lần với 5,4. Vẽ cả hai đồ thị.
7. **Thị trấn phải đợi bao lâu?** Sau bao nhiêu năm thì trung vị xuống bằng mức của thị trấn gần đó, với từng chu kì bán huỷ?

:::

## Chúng tôi tìm thấy gì

Đây là kết quả của chính chúng tôi. Hãy làm phần của bạn trước.

- *Các chấm.* Phần lớn nằm từ 2 đến 9 năm. Một chấm nằm xa hẳn những chấm khác, ở 21,7.
- *Hai kiểu giá trị giữa.* Trung bình là 5,4 năm và trung vị là 4,6. Bỏ người số 19 thì trung bình xuống 4,8, còn trung vị chỉ xuống 4,4. Trung bình nghe theo một giá trị duy nhất ở xa, còn trung vị thì hầu như không.
- *Người số 19.* Giảm xuống còn 86 phần trăm là một phần năm của một chu kì bán huỷ. Phần còn lại chưa ai nhìn thấy. Với sai số 3126 ngày trên 7919, người này cũng có thể có chu kì bán huỷ 13 năm, hoặc 30 năm.
- *Hai nghiên cứu.* Trong 26 người, 19 người nằm trên 3,7 năm. Nhưng cũng đúng bằng ấy người nằm từ 2,2 đến 6,2, nơi người Ronneby cũng nằm. Vậy từng người thì khá giống nhau, còn hai *trung bình* thì khác nhau.
- *Phần còn lại.*

| Năm | 0 | 2 | 5 | 10 | 20 |
| --- | ---: | ---: | ---: | ---: | ---: |
| với 3,4 năm (ng/mL) | 345 | 229 | 124 | 45 | 5,8 |
| với 5,4 năm (ng/mL) | 345 | 267 | 182 | 96 | 26 |

- *Thị trấn.* Từ 345 xuống 4,21 ng/mL cần $\log 82/\log 2 = 6{,}4$ chu kì bán huỷ. Đó là 22 năm với chu kì bán huỷ thứ nhất, và 34 năm với cái thứ hai.

**Số liệu loại bỏ điều gì.** "Sau năm hay sáu năm thì cơ thể sạch, vì đó là chu kì bán huỷ ghi trên báo." Không dòng nào của bảng là sạch sau năm năm. Và cả câu này: "Chu kì bán huỷ của PFOS trong người là 5,4 năm." Đó là một trung bình có một khoảng, và chỉ một trong 26 người đã làm nó xê dịch hơn nửa năm.

**Điều số liệu không nói.** *Vì sao* hai trung bình khác nhau. Những người thợ thì lớn tuổi hơn, gần như toàn là đàn ông, và trong máu có nhiều hơn. Cũng có thể trong năm năm ấy họ còn nhận thêm một ít, từ thức ăn hoặc từ nhà ở, và khi ấy sự giảm trông chậm hơn thực tế. Ở Ronneby, nghiên cứu bắt đầu nửa năm sau khi nước đã sạch, và công trình về sau ở đó thấy trong năm đầu nồng độ giảm nhanh hơn [@li2022]. Mỗi điều này đều có thể gây ra một phần của sự khác nhau. Bảng số liệu không nói được là điều nào. Nó cũng không nói gì về sự gây hại. Các con số cho biết một chất ở đó bao lâu, chứ không cho biết nó làm gì.

*Còn bạn?* Đừng đọc trang này xong rồi đi xét nghiệm máu. Nếu bạn sống gần một nơi từng dùng thứ bọt ấy và có điều muốn hỏi, hãy hỏi cơ quan y tế công cộng.
