---
title: Ba con số biết nịnh
source: content/P4-chemical-kinetics/03-honest-fits/07-three-numbers-that-flatter.md
source_hash: 64e60f5c
translator: agent:vi-2026-12
reviewed_by: ""
---

Mỗi ý nghĩ dưới đây làm một kết quả trông đẹp hơn sự thật. Chúng tôi đã tìm những nghiên cứu đếm xem bao nhiêu người học có các ý nghĩ này, trong trường hợp riêng của tốc độ phản ứng, và không tìm thấy nghiên cứu nào. Vậy hãy coi chúng là lời cảnh báo từ chương này, không phải là kết quả nghiên cứu. Ở mỗi khung, hãy dừng lại sau câu hỏi và trả lời nó trước khi đọc tiếp.

::: misconception mis:hon-high-r-squared (r bình phương cao thì định luật được chứng minh)
Một đường thẳng của logarit có $r^2$ = 0,9994. Định luật có đúng không, và hằng số có đúng không?

Bạn không thể biết. Đây là đường thẳng của mẩu 4. Con số gần đỉnh của thang, mà hằng số sai 6 phần trăm, vì áp kế đếm các cặp. Trong @ex:hon-order-by-residual, một định luật với $r^2$ = 0,958 lệch khỏi cuối lần chạy 28 mmHg. Và một lần chạy dừng sớm cho một định luật sai một $r^2$ còn đẹp hơn nữa (@sec:hon-too-short). Hãy nhìn các phần dư trước, và hỏi dụng cụ đếm cái gì.
:::

::: figure fig:hon-error-r-squared {fig=p4-03-error-r-squared width=1}
Bên trái là đường thẳng của mẩu 4 qua áp suất thô, với $r^2$ = 0,9994. Bên phải là những gì còn lại: một hình cánh cung. Hằng số cao quá 6 phần trăm.
:::

::: misconception mis:hon-program-uncertainty (Con số sau dấu ± là toàn bộ độ không đảm bảo đo)
Chương trình của bạn in ra 0,0914 ± 0,0002. Bạn chắc chắn về hằng số đến mức nào?

Kém hơn mức đó. Chương trình biết các điểm và định luật mà bạn đưa cho nó. Nó không biết gì về một giá trị cuối sai, về các cặp, về nhiệt kế hay về một cái bình thứ hai. Với lần chạy 26, con số tăng từ 0,0002 lên 0,0006 khi ta kể cho chương trình nghe về áp kế và giá trị cuối (@sec:hon-write-run-26). Với hằng số ở 55 °C, nó là 0,003, vì các lần chạy khác nhau (@sec:hon-only-two).
:::

::: figure fig:hon-error-program-prints {fig=p4-03-error-program-prints width=1}
Những gì chương trình thấy và những gì nó không thấy. Mỗi bước đi ra ngoài thêm vào một điều, và độ không đảm bảo đo tăng từ 0,0002 lên 0,003 mỗi phút.
:::

::: misconception mis:hon-line-more-exact (Một đường thẳng thì chính xác hơn một đường cong)
Hai học sinh có cùng các số đọc. Một người kẻ đường thẳng của logarit, người kia khớp đường cong. Hằng số của ai tốt hơn?

Nếu mọi số đọc có cùng một sai số thì đó là hằng số của đường cong. Đường thẳng cho các điểm về sau quá nhiều phiếu (@sec:hon-who-turns-the-line). Trong một phép thử tự đặt ra, chúng tôi làm 2000 lần chạy với $k$ = 0,100 mỗi phút, cứ 2 phút một số đọc từ phút 2 đến phút 30, và sai số 2 phần trăm của lượng lúc đầu. Đường cong cho 0,100 với độ lệch chuẩn 0,003. Đường thẳng đơn giản cho 0,102 với 0,009, rộng gấp ba lần và hơi lệch. Trong 17 lần chạy, một số đọc về sau rơi xuống dưới 0. Nó không có logarit, và đường thẳng phải bỏ nó ra. Một đường thẳng tốt cho con mắt, và đó là một việc khác.
:::
