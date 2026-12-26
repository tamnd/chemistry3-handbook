---
title: Hai danh sách trong một
source: content/F2-laboratory-practice-and-safety/14-when-something-happens/07-two-lists-in-one.md
source_hash: ce27d5c8
translator: agent:vi-2026-12
reviewed_by: ""
---

**Bài thực hành trên giấy.** Bạn cần một máy tính có phần mềm bảng tính, và không cần chất nào cả. Chưa có người nào làm thử trang này. Các con số ở phần "So sánh" do một chương trình tính.

## Câu hỏi

Ở @sec:emg-list-made, các cột tụt từ 38 xuống 5 chỉ trong một năm, và chúng ta không tin rằng các phòng thí nghiệm đã thay đổi. Nhưng trong một danh sách như thế cũng có những quy luật có thể là thật. Làm sao phân biệt quy luật đến từ các phòng thí nghiệm với quy luật đến từ những bàn tay đã viết danh sách?

::: lab lab:emg-csb-list (Hai trăm sáu mươi mốt dòng) {kind=data data=csb-lab-incidents}

**Lấy bảng số liệu.** Đó là tệp `data/F2/csb-lab-incidents/extract/incidents.csv` trong thư mục của bộ sách này. Mỗi dòng trong 261 dòng là một sự việc, ghi năm, tháng, loại nơi xảy ra, số người chết và số người bị thương. Tên các nơi đã được bỏ đi. Trước hết hãy đọc tệp `CITATION.md` nằm bên cạnh. Tệp ấy cho biết ai đã lập danh sách [@csblabincidents2018], từ đâu, và chúng tôi đã thêm gì.

Trước khi mở bảng, hãy viết ra hai dự đoán. Tháng 7 và tháng 8 cộng lại có ______ sự việc ở trường phổ thông, trong số 66 của cả danh sách. Trung bình mỗi sự việc ở trường phổ thông làm bị thương ______ người trong các năm 2006 đến 2008, và ______ người từ năm 2011 trở đi.

**Việc của bạn.**

1. **Các tháng.** Đếm số sự việc của từng tháng, một lần cho trường phổ thông và một lần cho đại học. Vẽ cả hai thành cột, hình này dưới hình kia, theo cùng một thang.
2. **Một năm đều đặn.** Giả sử tháng nào cũng như tháng nào. Khi đó, tháng 7 và tháng 8 cộng lại sẽ có bao nhiêu sự việc ở trường phổ thông? Ở đại học thì bao nhiêu?
3. **Hai phần.** Chỉ lấy trường phổ thông. Lập một nhóm cho các năm 2006 đến 2008 và một nhóm cho các năm 2011 đến 2018. Với mỗi nhóm, hãy ghi số sự việc, số người bị thương, và số sự việc không ai bị thương mà cũng không ai chết.
4. **Hai số trung bình.** Với mỗi nhóm, lấy số người bị thương chia cho số sự việc. Rồi bỏ những sự việc không ai bị thương ra và chia lại lần nữa.
5. **Các đại học.** Làm bước 3 và bước 4 cho đại học.
6. **Kết luận của bạn.** Giờ bạn có hai quy luật, một ở các tháng và một ở các số trung bình. Với mỗi quy luật, hãy viết một câu: nó đến từ các phòng thí nghiệm hay từ danh sách, và vì sao bạn nghĩ thế?

:::

## So sánh

Hãy tự đếm cho xong đã. @fig:emg-lab-months là kết quả của bước 1.

::: figure fig:emg-lab-months {fig=f2-14-lab-months width=1}
Số sự việc của tất cả các năm xếp theo tháng, ở trường phổ thông và ở đại học.
:::

**Các tháng.** Trường phổ thông có một sự việc trong tháng 7 và không có sự việc nào trong tháng 8. Nếu năm nào cũng đều đặn thì hai trong mười hai tháng chiếm một phần sáu của 66, tức là 11. Đại học có 23 sự việc trong hai tháng này, còn một năm đều đặn thì cho 24.

Một thay vì 11, có thể là ngẫu nhiên không? Nếu mỗi sự việc trong 66 sự việc rơi vào một tháng bằng cách bốc thăm, thì chừng 12 000 danh sách như thế mới có một danh sách mà tháng 7 và tháng 8 chỉ có một sự việc hoặc không có sự việc nào. Vậy đây không phải là ngẫu nhiên. Lí do dễ tin nhất cũng rất đơn giản. Phần lớn trường phổ thông ở Hoa Kỳ nghỉ hè trong các tháng này, mà trong căn phòng vắng thì chẳng ai đánh rơi chai nào. Ở đại học, việc nghiên cứu vẫn tiếp tục suốt mùa hè. Quy luật này đến từ các phòng thí nghiệm. Báo chí chẳng có lí do gì để đến tháng 7 thì quên trường phổ thông mà vẫn nhớ đại học.

**Hai phần.** @fig:emg-lab-two-lists vẽ các trường phổ thông, mỗi sự việc là một ô vuông.

::: figure fig:emg-lab-two-lists {fig=f2-14-lab-two-lists width=1}
Các sự việc ở trường phổ thông trong hai phần của danh sách. Ô sẫm là sự việc không có ai bị thương.
:::

| | Số sự việc | Không ai bị thương | Số người bị thương | Người bị thương cho mỗi sự việc | Khi bỏ các ô sẫm |
| --- | --- | --- | --- | --- | --- |
| trường phổ thông, 2006 đến 2008 | 27 | 13 | 47 | 1,7 | 3,4 |
| trường phổ thông, 2011 đến 2018 | 35 | 1 | 126 | 3,6 | 3,7 |
| đại học, 2006 đến 2008 | 80 | 43 | 87 | 1,1 | 2,4 |
| đại học, 2011 đến 2018 | 54 | 8 | 99 | 1,8 | 2,2 |

Hãy nhìn hai dòng đầu. Số trung bình đi từ 1,7 lên 3,6. Một tờ báo sẽ viết rằng tai nạn ở trường phổ thông đã nặng gấp đôi. Giờ hãy nhìn cột cuối. Trong những sự việc có người bị thương, số trung bình hầu như không nhích, từ 3,4 lên 3,7. Vậy những tai nạn làm người ta bị thương vẫn gần như cũ. Những sự việc kia mới là thứ đã biến mất. Ở phần đầu, 13 trong 27 sự việc không làm ai bị thương, còn ở phần sau thì chỉ 1 trong 35.

Chẳng lẽ ở trường phổ thông không còn những đám cháy nhỏ không ai bị thương nữa? Khó mà tin được. Có lẽ là không ai ghi chúng lại nữa. Quy luật này đến từ danh sách. Đại học cũng cho thấy như vậy, 1,1 và 1,8 ở một cột, 2,4 và 2,2 ở cột bên cạnh.

## Kết quả này đáng tin đến đâu

Chúng tôi tìm ra kết quả thứ hai khi nhìn vào các con số, và chúng tôi chọn hai phần ấy vì các cột của @fig:emg-by-year tụt xuống ở khoảng giữa. Ai nhìn số liệu trước rồi mới chọn ranh giới thì dễ tìm thấy một sự khác nhau. Nhưng ở đây sự khác nhau lớn, và các đại học, đếm riêng, cũng cho thấy nó.

Điều mà bảng không cho biết được là một trường phổ thông nguy hiểm đến mức nào. Muốn biết, bạn cần số giờ mà người ta ở trong các phòng thí nghiệm của trường, và chẳng ai ghi lại điều đó. Hơn nữa, loại nơi xảy ra được suy từ những chữ trong một cái tên, nên có thể vài dòng đứng nhầm nhóm.

Có một điều bạn có thể mang theo đến mọi danh sách tai nạn khác. Trước khi so sánh hai năm, hãy đếm những sự việc mà chẳng có gì tệ xảy ra. Nếu chúng biến mất thì có lẽ chính danh sách đã thay đổi.

## Thay đổi một điều

Hãy bỏ đi dòng tháng 12 năm 2007 có 4 người chết, tức nhà máy hoá chất ở @sec:emg-list-made. Cả danh sách còn lại bao nhiêu người chết, và số trung bình 1,9 người bị thương thay đổi thế nào? Trong hai con số ấy, số nào dựa vào một dòng này, và số nào thì không?
