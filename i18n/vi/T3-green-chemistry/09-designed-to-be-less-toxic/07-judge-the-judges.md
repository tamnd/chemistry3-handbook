---
title: "Thực hành dữ liệu: xét xử các quan toà"
source: content/T3-green-chemistry/09-designed-to-be-less-toxic/07-judge-the-judges.md
source_hash: 566a89ea
translator: agent:vi-2026-12
reviewed_by: ""
---

Chỉ có thể xét một phép thử khi bạn đã có sẵn sự thật để đối chiếu. Với cái hại, không có sự thật công khai nào như thế để đưa cho một lớp học, và cuốn sách này không giữ bảng chất độc nào. Vì vậy chúng ta xét các quan toà ở một tính chất khác, công khai, được đo theo cùng một cách cho mọi chất, và đúng là một câu hỏi của hoá học xanh: phân tử có phân huỷ không? Một phép thử trong bình hỏi xem vi sinh vật có tháo rời được một chất trong 28 ngày không. "Nhanh" nghĩa là chúng làm được; "không nhanh" nghĩa là chúng không làm được trong cái bình, và điều đó không giống với "không bao giờ". Câu hỏi ở đây là sự phân huỷ, không phải chất độc, và mọi điều bạn học được về tìm ra, cho qua và giá trị của một câu có đều dùng lại được ngay cho một phép thử tìm cái hại.

**Chưa có người nào làm thử.** Bài thực hành này cần giấy và bút chì. Một chương trình đã đếm các số, và chưa lớp nào thử bài này.

::: lab lab:dlt-judge-the-judges (Một quy tắc, một quy tắc thứ hai, và cả hai nối tiếp) {kind=data data=T3/ready-in-28-days}
**Câu hỏi.** Một quy tắc ngắn, đọc từ công thức, có nói được chất nào phân huỷ không? Và một quy tắc đạt điểm cao trên những chất bạn dùng để dựng nó có còn đạt điểm cao trên những chất nó chưa từng thấy không?

**Dữ liệu.** Một bộ công khai gồm 1055 chất, mỗi chất có vài số đếm từ công thức và kết quả của phép thử khả năng phân huỷ sinh học nhanh [@mansouri2013; @ucibiodeg2013]. Chúng tôi giữ bảy số đếm và lớp của chất, và không giữ gì nói tên chất; các tệp nằm trong `data/T3/ready-in-28-days`. Trong 1055 chất, 356 chất là nhanh, khoảng 34 trong 100. Bộ dữ liệu có hai phần: 837 chất để dựng quy tắc (*train*) và 218 chất được giữ lại (*test*).

Năm dấu hiệu trong công thức nghiêng về phía phân huỷ hay nghiêng về phía ngược lại. Với mỗi dấu hiệu, bảng cho biết bao nhiêu chất mang nó, tỉ lệ nhanh trong số đó, và tỉ lệ nhanh trong số còn lại.

| Dấu hiệu trong công thức | Số chất có | Nhanh khi có | Nhanh khi không có |
| --------------------------------------- | ----: | ----: | ----: |
| một nguyên tử halogen | 232 | 6,0 | 41,6 |
| một nguyên tử carbon có bốn hàng xóm carbon | 149 | 6,7 | 38,2 |
| một nhóm nitro trên vòng | 63 | 3,2 | 35,7 |
| một ester trên vòng benzene | 30 | 73,3 | 32,6 |
| không có vòng nào | 357 | 54,1 | 23,4 |

Các tỉ lệ được đếm trên cả 1055 chất và làm tròn đến một chữ số sau dấu phẩy. Bốn ô và giá trị của một câu có giống như trong @sec:dlt-worth; ở đây một câu *có* nghĩa là "sẽ phân huỷ".

**Cách làm.**

1. Với từng dấu hiệu trong năm dấu hiệu, hãy nói từ hai tỉ lệ của nó xem nó chỉ về phía *nhanh* hay về phía ngược lại, và chỉ mạnh đến đâu.
2. Dựng *Quy tắc 1* từ ba dấu hiệu đầu và hai số đếm nữa, số oxygen và số vòng: nói *nhanh* khi một chất không có halogen, không có nguyên tử carbon với bốn hàng xóm carbon, không có nhóm nitro trên vòng, có ít nhất một oxygen, và không có quá một vòng. Chạy nó trên cả 1055 chất, điền bốn ô, và tìm xem nó nói có với bao nhiêu chất, bao nhiêu trong số đó đúng, cùng mức tìm ra và mức cho qua của nó.
3. Dựng hai quan toà chỉ nhìn một dấu hiệu: *A* nói nhanh nếu có một oxygen bất kì; *B* nói nhanh nếu không có halogen. Tìm mức tìm ra và mức cho qua của mỗi quan toà. Rồi chạy *cả hai nối tiếp*: chỉ giữ *nhanh* khi A và B đồng ý. Mức tìm ra thay đổi thế nào, và mức cho qua thay đổi thế nào?
4. Giờ đến phép thử về sự trung thực. Chạy Quy tắc 1 chỉ trên 837 chất dùng để dựng, rồi trên 218 chất được giữ lại. So sánh tỉ lệ đúng của nó ở hai phần. Trên các chất được giữ lại, nó kém đi bao nhiêu?
:::

## Điều có thể dự đoán {#sec:dlt-lab-judges}

Hãy che phần này lại cho đến khi các tờ giấy của bạn đầy.

**Các dấu hiệu.** Ba dấu hiệu đầu chỉ rất mạnh về phía *không* phân huỷ: khi có một halogen, một nguyên tử carbon với bốn hàng xóm carbon hay một nhóm nitro trên vòng, tỉ lệ nhanh giảm từ khoảng một phần ba hoặc hơn xuống dưới bảy trong một trăm. Halogen và những nguyên tử carbon chật chội cho vi sinh vật ít chỗ để túm lấy. Hai dấu hiệu sau chỉ về phía kia: khi có ester trên vòng, hoặc khi không có vòng nào, tỉ lệ nhanh tăng lên. Một dấu hiệu không bao giờ là một phán quyết; nó chỉ làm lệch cơ hội, đúng như một dấu hiệu cảnh báo trong cấu trúc làm với cái hại.

**Quy tắc 1.** Trên cả 1055 chất, nó nói *nhanh* với 387 chất và đúng ở khoảng 263 chất. Nó tìm ra khoảng 74 trong 100 chất nhanh và cho qua khoảng 82 trong 100 chất còn lại, tức là khoảng 79 câu trả lời đúng trong 100. Hãy đặt con số ấy bên cạnh ông quan toà lười, người nói "không nhanh" với mọi chất: ông ta đúng 66 trong 100, vì hai phần ba thật sự không nhanh. Quy tắc tốt hơn, nhưng người đọc chỉ nghe "đúng bốn lần trong năm" thì chưa nghe thấy rằng không nói gì thông minh cũng đã được hai trong ba.

**Cả hai nối tiếp.** Quan toà A, người nhìn oxygen, tìm ra gần hết các chất nhanh (khoảng 85 trong 100) nhưng cho qua ít (khoảng 37), vì rất nhiều chất có một oxygen ở đâu đó. Quan toà B, người đòi không có halogen, còn tìm ra nhiều hơn nữa (khoảng 96) và cho qua ít hơn nữa (khoảng 31). Cho họ làm việc nối tiếp, chỉ giữ *nhanh* khi cả hai đồng ý, thì mức tìm ra tụt xuống khoảng 83 còn mức cho qua leo lên khoảng 55. Đòi hai câu có thì nghiêm hơn: bạn chắc hơn về những chất bạn giữ, và bạn bỏ mất nhiều chất tốt hơn. Đó là hai phép thử nối tiếp của @fig:dlt-two-in-a-row, đọc từ phía bên kia.

**Phép thử về sự trung thực.** Trên 837 chất của phần đầu, Quy tắc 1 đúng khoảng 80 trong 100. Trên 218 chất được giữ lại, khoảng 75. Đừng dựa quá mạnh vào năm điểm ấy: trong một bộ chỉ có 218 chất, riêng ngẫu nhiên cũng làm tỉ lệ này lên hay xuống khoảng ba điểm. Phép thử của chúng tôi cũng không thật chặt chẽ, vì bảng các dấu hiệu ở trên được đếm trên cả 1055 chất, kể cả các chất được giữ lại. Dù vậy, sự sụt giảm đi theo hướng ta nên dự đoán. Nó chỉ vào một cái bẫy lớn dần theo mỗi cái núm mà một quy tắc được phép vặn để vừa với các ví dụ của mình. Một quan toà chỉ được chấm điểm trên những phân tử dùng để dựng nó thì lúc nào cũng tự khen mình. Con số quan trọng là con số nó đạt được trên những phân tử nó chưa từng gặp, và cách trung thực để có con số ấy là giữ lại một ít, và không nhìn vào chúng khi bạn đang dựng.

Một lời cuối về lí do chọn bộ này chứ không phải một bộ chất độc. Phép thử khả năng phân huỷ sinh học nhanh được làm giống nhau trên khắp thế giới, kết quả của nó công khai, và "không nhanh" không bôi xấu một phân tử như chữ "độc". Chúng tôi có thể đưa cho bạn cả cái bảng và để bạn làm quan toà. Với cái hại, cuốn sách này không có cái bảng nào như thế, và đó là cố ý; lí do là đề tài của trang sau.
