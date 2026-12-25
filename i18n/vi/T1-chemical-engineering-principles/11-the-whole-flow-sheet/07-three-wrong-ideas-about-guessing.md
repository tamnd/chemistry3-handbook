---
title: Ba ý sai về việc đoán
source: content/T1-chemical-engineering-principles/11-the-whole-flow-sheet/07-three-wrong-ideas-about-guessing.md
source_hash: 3c442fcc
translator: agent:vi-2026-12
reviewed_by: ""
---

Ở mỗi khung, hãy dừng lại sau câu hỏi và trả lời rồi mới đọc tiếp. Chúng tôi đã tìm các nghiên cứu về cách học sinh dừng những vòng như thế này, và không tìm thấy nghiên cứu nào. Vậy ba ý này là do chúng tôi tự nghĩ xem người ta có thể trượt ở đâu, và không có nghiên cứu nào đứng sau chúng.

::: misconception mis:wfs-guess-is-cheating (Đoán lúc đầu không phải là gian lận)
"Cậu đoán dòng tuần hoàn," một người bạn nói. "Thế thì kết quả của cậu cũng chỉ là đoán." Hai bạn đã bắt đầu với 0 và với 900 mol. Nếu kết quả chỉ là đoán thì cuối cùng hai bạn phải thấy gì?

Phải thấy hai kết quả khác nhau. Nhưng cả hai đều dừng ở 390 mol (@fig:wfs-error-guess-is-cheating). Đích không đến từ số đoán. Nó đến từ các quy tắc của nhà máy, còn số đoán chỉ là bến mà bạn lên xe (@sec:wfs-any-start). Thế nào mới là gian lận? Dừng sau vòng thứ nhất mà không nói cho ai biết.
:::

::: figure fig:wfs-error-guess-is-cheating {fig=t1-11-error-guess-is-cheating width=1}
Bên trái là ý sai, đã gạch chéo: đoán khác thì đáp số khác. Bên phải là điều xảy ra: ba chỗ bắt đầu cùng chạy về một chỗ.
:::

::: misconception mis:wfs-small-change (Thay đổi nhỏ chưa có nghĩa là gần đích)
Ở vòng 100, argon trong dòng tuần hoàn tăng 0,08 mol. Đó là một phần năm của một phần trăm lượng đang có. "Nó đứng yên rồi," người bạn nói và gấp vở lại. Còn thiếu bao nhiêu?

3,1 mol, tức là 8 phần trăm của đích (@fig:wfs-error-small-change-is-the-end). Bước này nhỏ vì *mọi* bước của argon đều nhỏ. Hãy chia mức thay đổi cuối cho mức thay đổi trước nó, rồi dùng @eq:wfs-rest: 0,08 mol nhân 39 là quãng đường còn lại (@sec:wfs-what-is-left). Hoặc đem so với đường bao lớn, vì nó không quan tâm bước của bạn nhỏ thế nào.
:::

::: figure fig:wfs-error-small-change-is-the-end {fig=t1-11-error-small-change-is-the-end width=1}
Bên trái là ý sai, đã gạch chéo: một đoạn phẳng của đường cong trông như đích. Bên phải là chính đoạn ấy trên cả đường cong.
:::

::: misconception mis:wfs-computer-knows (Máy tính không biết mình có đúng không)
Chương trình hiện dòng chữ xanh "đã hội tụ sau 214 vòng". Chính xác thì nó hứa điều gì?

Nó hứa rằng các con số không thay đổi nữa, và chỉ thế thôi. Nếu ai đó gõ 0,97 thay vì 0,975, nó vẫn hội tụ ngon lành, đến một nhà máy sai (@sec:wfs-ask-outside). Nếu bạn quên argon, nó sẽ hội tụ đến một nhà máy không có argon. Dòng chữ xanh trả lời câu hỏi thứ nhất của @rem:wfs-check. Câu thứ hai, đích ấy có đúng không, vẫn là việc của bạn.
:::

Ba ý này có chung một kiểu. Ý thứ nhất nghi ngờ phương pháp quá mức, hai ý sau tin nó quá mức. Ở giữa là gì? Là một số đoán mà bạn được chọn tuỳ ý, và một cái đích mà bạn phải kiểm tra.
