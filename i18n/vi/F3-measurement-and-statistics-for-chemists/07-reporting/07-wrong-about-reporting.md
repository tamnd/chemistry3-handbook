---
title: Bốn câu nghe có vẻ đúng
source: content/F3-measurement-and-statistics-for-chemists/07-reporting/07-wrong-about-reporting.md
source_hash: a63b1a4f
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn sẽ nghe mỗi câu này từ miệng những người giỏi việc của mình. Câu nào cũng nằm gần một điều đúng, nên đáng công tìm ra chỗ nó đi chệch. Hãy tự trả lời câu hỏi trong mỗi khung trước khi đọc tiếp.

::: misconception mis:rep-overlap ("Hai khoảng chồng lên nhau, vậy không có khác biệt")
Một phòng thí nghiệm báo cáo 11,0 ± 1,0 và một phòng khác báo cáo 12,6 ± 1,0, cả hai là khoảng cho 95 trên 100. Khoảng thứ nhất kết thúc ở 12,0 và khoảng thứ hai bắt đầu ở 11,6. Hai mẫu có thể như nhau không?

Khó lắm. Hiệu là 1,6, và khoảng của chính nó rộng $\sqrt{1{,}0^2 + 1{,}0^2} = 1{,}4$ về mỗi phía. Vậy nó đi từ 0,2 đến 3,0 và không chứa số không (@fig:rep-gap-with-a-bar). Quy tắc đằng sau có ở @sec:rep-overlap. Từ mười số đọc trở lên, có một quy tắc nhìn bằng mắt cho đồ thị: khác biệt là rõ ràng chừng nào hai thanh chồng lên nhau không quá nửa cánh của một thanh [@cumming2007, Figure 6]. Câu nói trên đúng một nửa: nếu hai khoảng cho 95 trên 100 *không* chồng lên nhau thì khác biệt là rõ ràng.
:::

::: figure fig:rep-gap-with-a-bar {fig=f3-07-gap-with-a-bar width=0.85}
Hai phòng thí nghiệm trên một trục, và hiệu của chúng trên một trục khác, mỗi thứ với khoảng cho 95 trên 100 của mình. Ở trên, hai khoảng chồng lên nhau. Ở dưới, khoảng của hiệu đứng cách số không.
:::

::: misconception mis:rep-chance-of-this-one ("Giá trị thật nằm trong khoảng này với khả năng 95 phần trăm")
Một mẫu trắng bằng nước tinh khiết được thử tìm sắt. Kết quả là −0,7 mg/L, và khoảng cho 95 trên 100 đi từ −1,3 đến −0,1 mg/L. Hàm lượng thật nằm trong đó với khả năng bao nhiêu?

Không có khả năng nào cả. Nước không thể chứa ít hơn không có sắt. Mà vẫn không ai làm sai. Với nước tinh khiết, một khoảng như thế hiện ra trong 2 hay 3 trên 100 trường hợp, và cách làm khoảng không hứa gì hơn thế (@sec:rep-what-95-promises). Nó trượt trong 5 trên 100 trường hợp, và ở đây bạn thấy được đây là một trong số đó (@fig:rep-impossible-range). Thường thì bạn không thấy được. Số 95 nói cách làm tốt đến đâu, chứ không nói khoảng của bạn lần này ra sao.

Đây không phải là lỗi của người mới học. Trong một nghiên cứu, 118 nhà nghiên cứu tâm lí học được cho biết rằng khoảng của một trung bình đi từ 0,1 đến 0,4. Có sáu câu nói về nó, câu nào cũng sai, và một câu nói rằng trung bình thật nằm giữa 0,1 và 0,4 với xác suất 95 phần trăm. 59 phần trăm nhà nghiên cứu đánh dấu câu ấy là đúng, và 58 phần trăm trong 442 sinh viên năm thứ nhất cũng vậy [@hoekstra2014, Table 1].

Vậy bạn được nói gì? "Chúng tôi tính khoảng này theo cách mà trong 95 trên 100 trường hợp nó chứa giá trị thật." Nếu ngoài các số đọc bạn còn biết điều gì khác, chẳng hạn hàm lượng không bao giờ âm, thì hãy dùng điều ấy. Có những phương pháp đưa hiểu biết như thế vào phép tính, và chúng được phép nói đến khả năng. Nhưng chúng cần nhiều hơn là các số đọc.
:::

::: figure fig:rep-impossible-range {fig=f3-07-impossible-range width=0.85}
Ba nhà hoá học thử cùng một thứ nước tinh khiết theo cùng một cách. Khoảng thứ nhất chứa giá trị thật, là số không. Khoảng thứ hai trượt về phía trên. Khoảng thứ ba nằm ở chỗ không hàm lượng sắt nào có thể có. Các con số do chúng tôi đặt ra.
:::

::: misconception mis:rep-next-reading ("95 phần trăm số đọc nằm trong khoảng")
Một trăm kết quả của thanh hợp kim của Youden có trung bình 0,0678 phần trăm. Khoảng cho 95 trên 100 đi từ 0,0672 đến 0,0684 phần trăm. Trong một trăm kết quả, bao nhiêu kết quả nằm trong đó?

Chỉ 15. Khoảng ấy thuộc về *trung bình*, mà trung bình của một trăm số thì được biết rõ gấp mười lần một kết quả. Nếu bạn phân tích thanh hợp kim thêm một nghìn lần nữa, khoảng còn hẹp hơn, và càng ít kết quả rơi vào nó. Các kết quả không xích lại gần nhau chỉ vì bạn biết rõ hơn điểm giữa của chúng.

Khoảng cho từng kết quả cần $s$ chứ không phải $s/\sqrt{N}$. Làm theo cách của @sec:rep-what-95-promises, ở đây nó đi từ 0,0617 đến 0,0738 phần trăm, và 97 trên 100 kết quả nằm trong đó (@fig:rep-two-ranges). Hãy tự hỏi người đọc sẽ làm gì với con số của bạn. Người mua cả thanh cần khoảng thứ nhất. Khoảng thứ hai dành cho người sẽ cắt ra một mẩu nhỏ.
:::

::: figure fig:rep-two-ranges {fig=f3-07-two-ranges width=0.85}
Một trăm kết quả của thanh hợp kim, mỗi kết quả một chấm, và hai khoảng cho 95 trên 100. Khoảng hẹp là cho trung bình, còn khoảng rộng là cho một kết quả nữa. Dữ liệu: [@youden1984, Table 6].
:::

Câu thứ tư là một người quen cũ: "Máy tính cho tôi các chữ số này" (@mis:val-calculator). Ở đó, ta dời một số đọc đi một phần mười để xem chữ số nào ở lại. Khi một kết quả có nhiều đại lượng đầu vào, hãy dời lần lượt từng đại lượng. Giấm A ở @fig:rep-good-table cần 20,87 mL dung dịch 0,1000 mol/L cho 2,00 mL giấm, và máy tính cho 62,662175 g/L. @fig:rep-shake-the-inputs dời mỗi đại lượng đầu vào đi một đơn vị ở chữ số cuối của nó. Chỉ có 62 là lần nào cũng ở lại. Bạn cũng thấy đại lượng nào làm kết quả dời nhiều nhất. Đó là pipette, nên mua một burette tốt hơn thì phí tiền. Đây chỉ là cái nhìn đầu tiên chứ chưa phải là độ không đảm bảo, vì một đại lượng đầu vào có thể sai ít hơn hay nhiều hơn một đơn vị ở chữ số cuối. Độ không đảm bảo đo chuẩn trong bảng là 0,33 g/L, và phần lớn là của pipette.

::: figure fig:rep-shake-the-inputs {fig=f3-07-shake-the-inputs width=0.85}
Cùng một phép tính, năm lần. Ở mỗi dòng dưới dòng đầu, một đại lượng đầu vào đã đổi một đơn vị ở chữ số cuối. Các chữ số trùng với dòng đầu, cho đến chỗ khác nhau đầu tiên, được in đậm màu.
:::
