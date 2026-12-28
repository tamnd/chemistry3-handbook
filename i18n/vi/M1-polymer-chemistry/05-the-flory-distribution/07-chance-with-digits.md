---
title: Ngẫu nhiên với các chữ số
source: content/M1-polymer-chemistry/05-the-flory-distribution/07-chance-with-digits.md
source_hash: 3cbbe0cc
translator: agent:vi-2026-12
reviewed_by: ""
---

**Một bài thực hành trên giấy.** Bạn cần một cây bút chì, một máy tính bỏ túi và bốn mươi lăm phút. Hai người thì nhanh hơn một: một người cắt, người kia ghi.

## Câu hỏi {#sec:flr-lab-question}

Bạn có thể làm ra một mẫu các mạch polymer bằng một trang chữ số không? Và mẫu của bạn cách định luật bao xa?

::: lab lab:flr-chance-with-digits (Ngẫu nhiên với các chữ số) {kind=activity kit=kitchen materials="paper 2 pieces"}

@fig:flr-lab-digits-sheet có 1000 chữ số trong 20 hàng. Mỗi chữ số là một đơn vị. Các hàng nối vào nhau: cuối hàng này đi tiếp sang hàng sau.

1. *Đoán trước.* Khả năng có một liên kết nối là 0,9. Mạch trung bình sẽ dài bao nhiêu? Mạch dài nhất sẽ dài bao nhiêu? Độ dài nào sẽ hay gặp nhất? Viết ba con số ấy ra.
2. Kẻ một vạch sau mỗi số 9, qua cả hai mươi hàng.
3. Đếm số đơn vị của mỗi mạch, kể cả số 9 ở cuối nó. Ghi các độ dài thành một danh sách. Bỏ các chữ số đứng sau số 9 cuối cùng.
4. Bạn có bao nhiêu mạch? Tất cả chúng có bao nhiêu đơn vị? Tính trung bình số.
5. Bình phương mỗi độ dài rồi cộng các bình phương lại. Chia cho số đơn vị. Đó là trung bình khối.
6. Tính độ đa phân tán.
7. Đếm các độ dài theo từng nhóm năm: 1 đến 5, 6 đến 10, 11 đến 15 và cứ thế. Ghi số mạch và số đơn vị trong mỗi nhóm.
8. Vẽ hai biểu đồ cột với các con số ấy, cái này trên cái kia: mạch ở trên, đơn vị ở dưới.

:::

::: figure fig:flr-lab-digits-sheet {fig=m1-05-lab-digits-sheet width=1}
Một nghìn chữ số ngẫu nhiên, mỗi hàng 50. Một chương trình đã bốc thăm chúng với một điểm xuất phát cố định.
:::

Một phép thử cho bước 3: bốn mạch đầu tiên có 8, 17, 7 và 2 đơn vị.

## Phân tích {#sec:flr-lab-analysis}

9. Tính xem @eq:flr-number hứa gì cho mỗi nhóm năm. Nhân với số mạch của bạn. Chênh lệch lớn nhất ở đâu?
10. Lấy mười mạch đầu tiên và tính trung bình của chúng. Rồi lấy mười mạch kế tiếp. Các trung bình này cách nhau bao xa?
11. Bao nhiêu mạch của bạn dài hơn trung bình 10 đơn vị? Chúng giữ phần nào của các đơn vị?
12. Mạch dài nhất có làm trung bình số của bạn đổi nhiều không? Nó có làm trung bình khối đổi nhiều không?
13. Viết ba câu: tờ giấy cho thấy gì, bạn đã giả thiết gì, và trong một cái bình thì điều gì sẽ khác.

## Chúng tôi đã thấy gì {#sec:flr-lab-found}

Hãy tự làm trước đã. Đây là kết quả của chúng tôi, do một chương trình đếm.

*Các trung bình.* Có 96 mạch, và chúng có 988 đơn vị. 12 chữ số cuối thuộc về một mạch chưa có điểm kết thúc. Trung bình số là 10,29 đơn vị, và trung bình khối là 19,01. Vậy Đ là 1,85. Định luật hứa 10; 19 và 1,90.

*Bảng đếm.*

| Đơn vị | Số mạch | Định luật | Tổng số đơn vị | Định luật |
| ------------ | ---- | ---- | ------ | ---- |
| 1 đến 5 | 38 | 39,3 | 110 | 110 |
| 6 đến 10 | 25 | 23,2 | 200 | 181 |
| 11 đến 15 | 11 | 13,7 | 142 | 175 |
| 16 đến 20 | 10 | 8,1 | 175 | 144 |
| 21 đến 25 | 6 | 4,8 | 140 | 109 |
| 26 đến 30 | 2 | 2,8 | 54 | 78 |
| 31 trở lên | 4 | 4,1 | 167 | 163 |

*Trung bình của từng nhóm mười mạch.* Mười mạch đầu có trung bình 6,8, và các nhóm tiếp theo có 10,8; 9,3; 10,1 và 19,0. Một mẫu mười mạch cho bạn biết rất ít.

*Dài hơn trung bình.* 33 trong 96 mạch có hơn 10 đơn vị. Đó là 34 phần trăm, và chúng giữ 69 phần trăm số đơn vị. Định luật nói 35 và 70 phần trăm.

*Mạch dài nhất.* Nó có 47 đơn vị. Không có nó, trung bình số xuống 9,91, giảm 4 phần trăm. Trung bình khối xuống 17,6, giảm 7 phần trăm. Trung bình khối nghe theo những mạch dài.

*Một cái bình.* Một gam chất dẻo có $10^{19}$ mạch chứ không phải 96. Các trung bình của nó không có độ phân tán nào mà ai đó nhìn thấy được. Nhưng trong cái bình thì giả thiết về một khả năng cho tất cả phải được kiểm tra. Trong hàng chữ số nó đúng, vì chính ta đã làm cho nó như thế.
