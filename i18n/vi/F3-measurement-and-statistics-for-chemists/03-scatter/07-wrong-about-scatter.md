---
title: Bốn ý nghĩ dẫn bạn đi lạc
source: content/F3-measurement-and-statistics-for-chemists/03-scatter/07-wrong-about-scatter.md
source_hash: 3abf8705
translator: agent:vi-2026-12
reviewed_by: ""
---

Học cách tính $s$ là một chuyện, học xem nó dùng để làm gì là chuyện khác. Trong một nghiên cứu về sinh viên vật lí năm thứ nhất, sau một khoá thực hành phần lớn đã khá hơn trong việc đo và xử lí số liệu. Chỉ khoảng 20 phần trăm cho thấy họ hiểu đủ để so hai bộ số liệu với nhau [@volkwyn2008]. (Chúng tôi đọc bản tóm tắt của bài báo này, chưa đọc toàn bài.) Bốn ý nghĩ dưới đây đứng chắn giữa hai chuyện ấy. Ở mỗi khung, hãy trả lời câu hỏi rồi mới đọc tiếp.

::: misconception mis:sca-twice-the-same (Hai lần giống nhau không có nghĩa là đúng)
Bạn chuẩn độ và được 10,12; 10,17; 10,09 và 10,17 mL. Số 10,17 đến hai lần. Bạn có dừng lại và viết 10,17 không?

Thanh kim loại cho ta thử quy tắc này. Đọc các kết quả của nó lần lượt cho đến khi một giá trị xuất hiện hai lần, ghi giá trị ấy lại, rồi bắt đầu lại. Bảng đủ dài cho 23 vòng, trung bình mỗi vòng có bốn hoặc năm kết quả. Các giá trị xuất hiện hai lần phân tán 0,0021 phần trăm. Trung bình của chính những kết quả ấy phân tán 0,0014 (@fig:sca-twice-or-mean). Quy tắc đã vứt đi mọi kết quả chỉ đến một lần, và cùng với chúng là hơn một nửa công sức: chỉ còn lại $(0{,}0014/0{,}0021)^2 = 0{,}44$. Hai kết quả bằng nhau là chuyện tình cờ, như @sec:sca-two-that-agree cho thấy.
:::

::: figure fig:sca-twice-or-mean {fig=f3-03-twice-or-mean width=0.9}
Hai quy tắc cho cùng một công việc. Trong mỗi vòng của 23 vòng, các kết quả của thanh kim loại được đọc cho đến khi một giá trị xuất hiện hai lần. Trên: giá trị ấy. Dưới: trung bình của mọi kết quả trong vòng. Các thanh là độ lệch chuẩn. Số liệu: [@youden1984, Table 6].
:::

::: misconception mis:sca-enough-repeats (Lặp lại nhiều hơn không làm kết quả thành đúng)
Một phòng thí nghiệm phân tích một mẫu 1000 lần, và $s/\sqrt{N}$ nhỏ tí. Trung bình có đúng không?

Có thể đúng. 1000 kết quả không nói điều đó. Chúng nói rằng thêm 1000 kết quả nữa, làm theo cùng một cách, sẽ cho gần như cùng một trung bình. Nếu dung dịch chuẩn loãng hơn mức cần 1 phần trăm, trung bình lệch 1 phần trăm sau mười kết quả, và sau một nghìn kết quả vẫn thế. Các gói đồng xu cho thấy đúng điều này bằng những con số thật: ta biết rõ trung bình của mỗi 250 đồng xu, vậy mà chúng không đồng ý với nhau (@sec:sca-eight-packages).
:::

::: misconception mis:sca-mean-is-enough (Trung bình mà thiếu độ phân tán là nửa kết quả)
Thuốc viên hãng A có trung bình 500 mg hoạt chất, và hãng B cũng vậy. Hai loại có tốt như nhau không?

Bạn không nói được. Ở hãng A, có thể mọi viên đều có từ 495 đến 505 mg. Ở hãng B, có thể cứ hai viên thì một viên có 300 mg, còn viên kia 700. Trung bình cho biết đám đông đứng ở đâu. Đám đông rộng bao nhiêu thì cần con số thứ hai, và biết trung bình rõ đến đâu thì cần số viên thuốc (@sec:a-typical-distance và @sec:the-mean-of-many). @fig:sca-two-brands có mười viên của mỗi hãng.
:::

::: figure fig:sca-two-brands {fig=f3-03-two-brands width=0.85}
Mười viên thuốc của hãng A và mười viên của hãng B. Trung bình của cả hai là 500 mg. Các con số là do chúng tôi đặt ra cho hình này.
:::

::: misconception mis:sca-small-sample (Một mẫu nhỏ không giống cái toàn thể)
Ba số đọc có độ lệch chuẩn chỉ 0,6 phần nghìn của một phần trăm. Đây có phải là một nhà hoá học cẩn thận không?

Hãy nhìn mười nhóm ba kết quả ở đầu @sec:how-well-do-you-know-s. Hai nhóm có $s$ nhỏ như vậy, hai nhóm có $s$ bằng 4,5, và cả mười đến từ cùng một nhà hoá học và cùng một thanh kim loại. Ta cứ chờ đợi vài số đọc là bản sao thu nhỏ của cả đám đông, với cùng chỗ giữa và cùng bề rộng. Chúng không như thế. Với ba số đọc, cứ năm lần thì hơn một lần $s$ nhỏ hơn một nửa giá trị thật.
:::
