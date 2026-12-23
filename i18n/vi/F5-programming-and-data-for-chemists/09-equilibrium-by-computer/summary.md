---
title: Tóm tắt
source: content/F5-programming-and-data-for-chemists/09-equilibrium-by-computer/summary.md
source_hash: ccacdcf5
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn biết đã cho vào những gì, và bạn muốn biết trong đó có những gì. Ở giữa là một cái bảng, hai định luật và một cuộc đi theo luỹ thừa của mười. @fig:eqc-summary có đủ tất cả.

::: figure fig:eqc-summary {fig=f5-09-summary-bottle width=1}
Cả chương trong một hàng: gọi tên các dạng, đếm những gì đã cho vào, đi theo logarit, đọc câu trả lời, rồi nghi ngờ nó.
:::

1. *Từ ghép bằng chữ cái.* Mỗi dạng được viết bằng vài viên gạch, và nước không được đếm. Ion $\ce{OH-}$ là $\ce{H+}$ lấy trừ một lần. Điện tích kiểm tra từng hàng (@def:eqc-component).
2. *Mỗi từ một dòng.* Logarit của một lượng là một hằng số cộng với các logarit của những viên gạch làm nên nó (@law:eqc-mass-action).
3. *Cho vào bao nhiêu, còn nguyên bấy nhiêu.* Mỗi viên gạch có một tổng, và tổng của $\ce{H+}$ có thể nhỏ hơn không (@law:eqc-totals). Các phản ứng không đợi nhau. Tất cả cùng cân bằng một lúc.
4. *Đi theo luỹ thừa của mười.* Một bước tính với lượng thường có thể rơi xuống dưới không. Một bước theo logarit thì không. Và không bước nào dài hơn một luỹ thừa của mười (@alg:eqc-walk).
5. *Câu trả lời chỉ tốt bằng danh sách của nó.* Chương trình tìm được các lượng chứ không tìm được các tên. Hãy nhân đôi một hằng số để xem nó có quan trọng không, xem thêm một bảng thứ hai, và so với một cái chai mà đã có người đo (@sec:eqc-shake, @sec:eqc-missing).

Vẫn cái bảng ấy và cuộc đi ấy dùng được cho máu, cho nước biển, cho một cái hồ có kim loại và cho một li nước chanh. Chỉ các hàng là khác.

## Công thức

| Công thức | Dùng để làm gì | Khi nào thì hỏng |
| ------------------------ | ------------------------ | ------------------------ |
| $\lg c_i = \lg K_i + \sum_j a_{ij} x_j$ | lượng của một dạng bất kì, từ các viên gạch | khi có nhiều muối: lúc ấy phải hiệu chỉnh các hằng số |
| $\sum_i a_{ij} c_i = T_j$ | cuốn sổ của mỗi viên gạch | khi có khí thoát ra hoặc có chất rắn tạo thành |
| $\sum_i z_i c_i = \sum_j z_j T_j$ | kiểm tra công thức pha | không thấy được một hằng số sai hay một cặp bị thiếu |
| $2{,}303 \sum_i a_{ij} a_{ik} c_i$ | độ dốc của cuốn sổ $j$ theo logarit $x_k$ | khi còn xa đáp án: lúc ấy hãy rút ngắn bước |

## Kí hiệu

| Kí hiệu | Ý nghĩa và đơn vị | Ở đâu |
| ------------ | -------------------------------------- | ------------ |
| $a_{ij}$ | viên gạch $j$ có mấy lần trong dạng $i$, là số nguyên | @sec:eqc-words |
| $c_i$ | lượng của dạng $i$, mol/L | @sec:eqc-constants |
| $K_i$ | hằng số cho đường đi từ các viên gạch đến dạng ấy | @sec:eqc-constants |
| $x_j$ | logarit của lượng viên gạch $j$ | @sec:eqc-constants |
| $T_j$ | tổng của viên gạch $j$, mol/L, với $\ce{H+}$ có thể nhỏ hơn không | @sec:eqc-total-h |
| $d_j$ | bước của logarit $x_j$ | @sec:eqc-steps-in-logs |
| $z_i$ | điện tích của dạng $i$ | @sec:eqc-charge |
| $I$ | lực ion, mol/L | @sec:eqc-salt |

## Sáu câu hỏi cho ngày mai

Gấp sách lại, và một ngày sau hãy trả lời. Trong ngoặc là mục để xem lại.

1. Bạn viết $\ce{OH-}$ bằng viên gạch $\ce{H+}$ như thế nào? (@sec:eqc-minus-one)
2. Tổng của $\ce{H+}$ là gì, và nó không phải là gì? (@sec:eqc-total-h)
3. Vì sao chỉ có năm ẩn số chứ không phải 15? (@sec:eqc-count)
4. Làm sao một phép tính đúng lại đi đến một lượng nhỏ hơn không? (@sec:eqc-below-zero)
5. Vì sao pH gần như giữ nguyên khi mọi hằng số được nhân đôi? (@sec:eqc-predict-answer)
6. Lỗi nào mà không bài kiểm thử nào của chương trình nhìn thấy? (@sec:eqc-missing)
