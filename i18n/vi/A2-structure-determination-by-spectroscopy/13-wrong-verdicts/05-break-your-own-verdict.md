---
title: Bẻ gãy kết luận của chính bạn
source: content/A2-structure-determination-by-spectroscopy/13-wrong-verdicts/05-break-your-own-verdict.md
source_hash: 3951d44c
translator: agent:vi-2026-12
reviewed_by: ""
---

Bây giờ đến lượt bạn. Bạn có một hồ sơ, một cấu trúc và một cảm giác dễ chịu. Bạn làm gì với cảm giác dễ chịu ấy?

## Nghi phạm không ai hỏi đến {#sec:wrg-outside}

Quay lại với người bạn đã hỏi bạn chắc đến đâu. Chương trình nói 99 % cho A trong số A, B và C. Nó đã làm gì? Nó chia phần cho *ba cái tên*, và nó làm cho các phần cộng lại thành 100. Nếu cấu trúc đúng là D, và không ai gõ D vào danh sách, thì chương trình không thể nói ra điều đó. Nó vẫn in ra ba phần cộng lại thành 100.

::: figure fig:wrg-fourth-suspect {fig=a2-13-the-suspect-who-was-not-asked width=1}
Ba nghi phạm chia nhau 100 %, vì người ta bảo chương trình rằng có ba nghi phạm. Nghi phạm thứ tư đứng ngoài khung. Nghi phạm ấy cần phần nào, và ai có thể chia cho?
:::

::: example ex:wrg-outside (99 % còn lại bao nhiêu)
Bạn tự hỏi: mình chắc đến đâu rằng cấu trúc đúng có mặt trong danh sách của mình? Cứ cho là 80 %, vì bạn tìm ra ba nghi phạm chỉ trong một buổi chiều. Khi ấy khả năng đó là A nhiều nhất là
$$ \qty{0.80}{} \times \qty{0.99}{} = \qty{0.79}{} . $$
Từ 99 xuống 79. Không vạch nào được đo lại. Câu trả lời cho phần dự đoán ở đầu chương là B.
:::

Nói chung, gọi $T$ là mức bạn tin rằng cấu trúc đúng có trong danh sách, và $p$ là phần mà chương trình cho. Khi ấy
$$ P = T \times p . $$ {#eq:wrg-trust}
Chương trình tính $p$. Không ai tính $T$ cho bạn. Hãy kéo nó trong @fig:wrg-list-slider.

::: figure fig:wrg-list-slider {fig=a2-13-list-slider width=1 interactive=trust-in-the-list}
Mức bạn tin vào danh sách chạy theo chiều ngang, và khả năng của nghi phạm A đi lên theo chiều dọc, cho ba chương trình nói 99, 90 và 60 %. Trên màn hình, bạn tự kéo mức tin. Bạn phải đứng ở đâu để đạt 95 %? Tính bằng @eq:wrg-trust.
:::

Nhưng danh sách có thể cho bạn một gợi ý về $T$. Ba nghi phạm có tổng bình phương 400, 420 và 440 cho tám vạch. Với $\sigma = 2$ ppm, @eq:wrg-odds cho nghi phạm đầu 92 %. Thắng rõ ràng! Nhưng tổng 400 trên tám vạch nghĩa là một độ lệch điển hình cỡ 7 ppm, còn các phép thử với những chất đã biết thì nói 2. Kẻ thắng cuộc đua này là một nghi phạm xấu, và hai kẻ kia còn xấu hơn. Khi nghi phạm *tốt nhất* trong danh sách của bạn khớp kém, bạn phải bớt tin vào danh sách. Hãy nhìn độ khớp trước, rồi mới nhìn phần chia.

Vụ hexacyclinol có thật thuộc loại này. Bài báo năm 2002 không nêu tên cấu trúc ngày nay, kể cả để bác bỏ nó [@schlegel2002]. Nó không có trong danh sách.

## Năm phép thử {#sec:wrg-five-tests}

Không ai kiểm tra được mọi cấu trúc của một công thức. Nhưng bạn có thể tấn công kết luận của mình ở những chỗ mà các kết luận hay gãy. @fig:wrg-five-tests có năm đòn tấn công, và mỗi đòn đều đã có thể giúp ích trong một vụ của chương này.

::: figure fig:wrg-five-tests {fig=a2-13-five-tests width=1}
Năm phép thử cho kết luận của chính bạn, mỗi phép thử kèm vụ mà nó đã có thể bắt được. Hãy bắt đầu với phép thử bạn ít thích nhất.
:::

1. **Hỏi về nghi phạm ngoài danh sách.** Viết ra thêm hai cấu trúc có cùng công thức. Dời một nguyên tử oxygen. Cho hai nguyên tử của một vòng đổi chỗ. Khoảng 60 cấu trúc khác đã được vẽ cho aquatolide, và một trong số đó là đúng.
2. **Tìm vạch mà không gì giải thích được.** Đi qua hồ sơ từ phía ngược lại. Đừng hỏi "cấu trúc của mình có khớp không?" Với từng vạch, từng đốm và từng hằng số tương tác, hãy hỏi: "Nguyên tử nào tạo ra mày?" Trong cấu trúc cũ của aquatolide, hai proton ở C9 và C10 là láng giềng mà không thấy tương tác. Bài báo đầu tiên không đưa ra lời giải thích nào cho điều đó [@pauli2016].
3. **Báo trước một thí nghiệm mới.** Trước khi đo, hãy viết ra cấu trúc của bạn phải cho gì, và một đối thủ sẽ cho gì. Một thí nghiệm mà cả hai viết giống nhau thì không phải là phép thử.
4. **Tính với một sai số rộng hơn.** Nhân đôi $\sigma$. Nếu kết luận của bạn chỉ sống được ở 2 ppm, hãy nói ra điều đó.
5. **Để người khác đọc nó.** Đưa số liệu cho một người không biết câu trả lời của bạn. Đừng hỏi "Bạn có đồng ý với mình không?" mà hãy hỏi "Bạn thấy gì?" Phép thử này cần nhiều can đảm nhất và ít tiền nhất.

Vì sao phép thử 3 mạnh hơn một lời giải thích về sau? Có đủ thiện chí thì bạn giải thích được gần như mọi vạch sau khi đã thấy nó. Một lời báo trước thì được viết ra trước, và nó có thể thất bại trước mắt mọi người. Danh sách carbon tính năm 2006 là một lời báo trước như thế: 23 con số từ một hình vẽ, và danh sách đo được đang chờ sẵn.

## Một kết luận kèm mối nghi ngờ {#sec:wrg-doubt}

Bạn viết nó ra như thế nào? Hãy so sánh bốn cách viết trong @fig:wrg-forms. Cách đầu tiên thì ngắn và nói nhiều hơn điều bạn biết. Cách cuối cùng thì dài hơn, và nhờ nó, một người đọc đến sau mười năm biết phải bắt đầu từ đâu.

::: figure fig:wrg-forms {fig=a2-13-verdict-with-doubt width=1}
Một kết quả viết theo bốn cách. Hãy đi từ trên xuống, và ở mỗi hàng hãy tìm xem điều gì được thêm vào.
:::

Một kết luận kèm mối nghi ngờ có bốn phần:

- **cái gì khớp:** cấu trúc, và những nhân chứng mà nó giải thích được;
- **cái gì bị loại trừ:** những nghi phạm mà bạn đã gạch bỏ, mỗi nghi phạm kèm manh mối;
- **cái gì còn bỏ ngỏ:** những vạch không gì giải thích được, tay của phân tử, những nghi phạm mà bạn chưa thử;
- **cái gì có thể thay đổi nó:** thí nghiệm còn có thể bẻ gãy nó.

Điền vào dòng thứ ba không có gì đáng xấu hổ. Trong tám cấu trúc được sửa hoặc được bổ sung từ năm 2020 đến 2025 mà một bài tổng quan đã xem xét, sáu cấu trúc chỉ sai hoặc chỉ còn bỏ ngỏ ở *cách sắp xếp trong không gian* [@alhamoud2026]. Những tác giả viết "tay ở C7 chưa được xác định" thì không thể sai ở chỗ đó. Và họ cho người đi sau một điểm bắt đầu.

Có một điều mà bốn phần ấy không chứa, đó là lời phỏng đoán về con người. Một cấu trúc phải hiệu đính không phải là một tội. Nhóm năm 1989 và nhóm năm 2002 đã in số liệu của họ, và chỉ nhờ thế mà có người đọc lại được. Đó cũng là điều tốt nhất bạn có thể làm cho kết luận của mình: *để số liệu lại bên cạnh nó*.

::: check chk:wrg-doubt
1. Một chương trình cho một cấu trúc 90 %. Bạn tin danh sách ở mức 70 %. Khả năng là bao nhiêu?
2. "Cấu trúc đã được chứng minh một cách chắc chắn bằng NMR." Hãy viết một câu tốt hơn.
3. Cấu trúc của bạn giải thích được 14 trong 15 vạch carbon. Một người bạn nói vạch thứ 15 là chất bẩn. Tiếp theo bạn làm gì?
:::
