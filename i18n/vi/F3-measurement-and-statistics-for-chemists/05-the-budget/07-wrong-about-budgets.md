---
title: Những ý nghĩ sai về bảng thành phần
source: content/F3-measurement-and-statistics-for-chemists/05-the-budget/07-wrong-about-budgets.md
source_hash: 7ab9c375
translator: agent:vi-2026-12
reviewed_by: ""
---

Đây là bốn câu mà người ta hay nói khi lần đầu gặp một bảng thành phần. Hai câu đầu bạn đã bác bỏ trong chương này. Hai câu sau nghe có vẻ hợp lí.

::: misconception mis:bud-human-error ("Sai số do con người" là một nguyên nhân)
*"Kết quả bị lệch là do sai số của con người."*

Câu này không chỉ ra ai và cũng không chỉ ra cái gì. Một nguyên nhân thì kiểm tra được: bạn có thể tìm bọt khí, đọc vạch với mắt ở độ cao khác, hoặc đếm to các lần bơm. "Sai số do con người" thì không kiểm tra được, nên không bao giờ có thể lộ ra là sai, và nó giải thích kết quả nào cũng hay như nhau. Ở @sec:bud-human-error ta đã mở chiếc hộp và thấy những thứ có độ lớn và có hướng. Hãy làm như thế trong báo cáo của bạn, và nêu ra một thứ trong số đó.
:::

::: misconception mis:bud-all-add (Mọi sai số đều cộng dồn)
*"Có năm thứ có thể sai, vậy các sai số cộng lại thành 4 phần trăm."*

Đúng thế, nếu cả năm thứ luôn đẩy về một phía. Trong @mod:bud-inputs, không đại lượng nào phụ thuộc vào đại lượng khác, nên điều đó hiếm khi xảy ra. Phần lớn chúng kéo ngược nhau, và bình phương của chúng cộng lại (@sec:the-largest-line-rules). Tổng 4,0 phần trăm là ngày tệ nhất mà bạn có thể hình dung, không phải một ngày bình thường. Còn hai sai số có chung nguyên nhân, chẳng hạn hai lần cân trên cùng một cái cân sai? Những sai số ấy thì có cộng dồn, hoặc triệt tiêu nhau, như ở @sec:bud-cancel. Chúng cần một chỗ trong công thức chứ không phải hai.
:::

::: misconception mis:bud-better-scale (Dụng cụ tốt hơn cho kết quả tốt hơn)
*"Với một cái cân phòng thí nghiệm, khối lượng riêng của mình sẽ đúng đến bốn chữ số."*

Số hiện sẽ có bốn chữ số, còn khối lượng riêng vẫn chỉ biết đến 2,35 phần trăm. Cái cân là dòng thứ hai. Hãy xem @fig:bud-better-scale-nothing. Ngay cả một cái cân hoàn hảo cũng không bớt được nhiều hơn bình phương của chính nó. Một dụng cụ có ích khi nó đứng sau dòng lớn nhất, nếu không thì nó chỉ làm cái bàn trông đắt tiền hơn (@sec:where-to-spend-an-afternoon).
:::

::: figure fig:bud-better-scale-nothing {fig=f3-05-better-scale-nothing width=0.85}
Tổng theo dòng của cân. Từ phỏng đoán hôm nay đến một cái cân hoàn hảo, tổng giảm rất ít, vì đường cong ở đó gần như nằm ngang. Đường đứt nét là mức sàn do bốn dòng kia tạo ra.
:::

::: misconception mis:bud-type-b (Loại A là khách quan, loại B là đoán mò)
*"Mình chỉ tin những gì chính mình đã đo."*

Một giấy chứng nhận đại diện cho một trăm phép đo mà người khác đã làm. Hai lần lặp lại của chính bạn cho một giá trị $s$ có độ không đảm bảo 70 phần trăm. Bản hướng dẫn nói rằng chia hai loại là để cho tiện, và chúng không khác nhau về bản chất của điều chúng cho ra [@jcgm2008, 3.3.4]. Một dòng loại B có thể là một phỏng đoán tồi. Một dòng loại A có thể là một lần không may. Với cả hai, hãy hỏi: nó dựa vào đâu (@sec:bud-a-guess)?
:::

::: check chk:wrong-ideas-about-budgets
1. Hãy đổi câu "Kết quả của mình quá thấp vì mình làm không cẩn thận" thành một câu có thể kiểm tra được.
2. Một người bạn cộng các dòng 2, 2 và 1 phần trăm rồi nói 5 phần trăm. Bảng thành phần nói gì, và khi nào thì người bạn đúng?
3. Vì sao một cái cân hoàn hảo không đưa được tổng xuống dưới 2,35 phần trăm?
:::
