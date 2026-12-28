---
title: Tự viết trang giấy
source: content/Q2-computational-chemistry/01-a-question-before-a-calculation/06-write-the-page.md
source_hash: "13c02802"
translator: agent:vi-2026-12
reviewed_by: ""
---

**Một hoạt động trên giấy.** Nó mất khoảng 45 phút, và làm hai người thì hay hơn. Chưa có người nào làm thử nó cho chúng tôi.

## Câu hỏi

Bạn có viết được một kế hoạch tính toán mà người khác không tìm ra lỗ hổng nào không?

::: lab lab:pln-write-the-plan (Một câu hỏi, một trang giấy) {kind=activity materials=none}

Bạn cần một cây bút chì, hai tờ giấy và một người thích hỏi. Không có gì phải tính, và không có gì trong hoạt động này làm bạn bị thương được.

**Trước khi bắt đầu.** Hãy viết ra một số từ 0 đến 10: người kia sẽ tìm được bao nhiêu lỗ hổng?

**Chọn một câu hỏi.**

1. Hình dạng nào của ethanol gặp nhiều hơn trong pha khí ở nhiệt độ phòng?
2. Khí $\ce{CO2}$ có hấp thụ ánh sáng hồng ngoại gần 2300 cm⁻¹ không, và chuyển động nào làm việc đó?
3. Bao nhiêu phần khí butane ở dạng gập khi nhiệt độ là 0 °C?
4. Moment lưỡng cực của một phân tử $\ce{H2O}$ trong chất lỏng có lớn hơn trong hơi không?
5. Liên kết $\ce{C-C}$ của ethane dài bao nhiêu, đúng đến 1 pm?

**Điền vào mẫu.** Chép lại bảy phần của @fig:pln-lab-form và viết một hai câu vào mỗi phần. Đừng để phần nào trống. Nếu có điều bạn không biết, hãy viết "Tôi chưa biết điều này". Đó là một câu trả lời tốt. Ô trống thì không.

**Đổi giấy.** Người kia đọc trang của bạn và lần lượt hỏi mười câu sau. Mỗi tiếng "không" là một lỗ hổng.

1. Cuối câu hỏi có dấu hỏi không?
2. Chỉ với trang này, tôi có tìm ra hai lần chạy không?
3. Các nguyên tử và số electron ở hai vế có giống nhau không?
4. Có nói là khí, lỏng hay thứ gì khác không?
5. Có nói hình dạng nào, hoặc nói rằng sẽ tìm mọi hình dạng không?
6. Có nói nhiệt độ nào, hoặc nói rằng không có gì chuyển động không?
7. Hai vế có được tính theo cùng một cách không?
8. Sai số cho phép có phải là một con số kèm đơn vị không?
9. Có phép thử với một giá trị *đo được* không, và giá trị ấy có ghi ở đó không?
10. Có kết quả nào khiến bạn phải dừng lại không?

**Không có ai để hỏi?** Vậy hãy cất trang giấy đi và ngày mai tự hỏi mười câu ấy.

:::

::: figure fig:pln-lab-form {fig=q2-01-lab-form-to-copy width=1}
Mẫu cho @lab:pln-write-the-plan. Hãy chép tay lại, và chừa ba dòng cho mỗi phần.
:::

## So sánh

Hãy tự làm trước. Không có trang nào là trang đúng duy nhất, nên đây là một trang của chúng tôi cho câu hỏi 3, y như lần viết đầu tiên, với đủ các lỗ hổng.

| Phần | Lần thử đầu | Lỗ hổng |
| --- | --- | --- |
| Câu hỏi | Bao nhiêu phần khí butane ở dạng gập khi nhiệt độ là 0 °C? | không có |
| Hiệu số | gập trừ thẳng | không có; cùng 14 nguyên tử |
| Mô hình | một phân tử trong pha khí | có hai dạng gập, mà chưa đếm |
| Phương pháp | B3LYP-D4 với cc-pVTZ | không có nguồn cho sai số thường gặp |
| Sai số cho phép | nhỏ | không có con số |
| Phép thử | Tập O1 nói 2,8 kJ/mol | đây chính là đáp án, không phải phép thử |
| Kết thúc | khi phép tính xong | không kết quả nào chặn được chúng tôi |

Năm lỗ hổng trong bảy phần, và ba trong số đó thuộc loại bạn sẽ còn gặp lại nhiều lần.

*Sai số không có con số.* Hãy nói bạn cần khẳng định điều gì. "Phần gập, đúng đến năm phân tử trong một trăm" dẫn đến khoảng nửa kilôjun ở 0 °C (@exr:pln-share-to-five cho thấy cách tính). Không phương pháp thông dụng nào hứa được mức ấy. Vậy trang giấy trung thực sẽ nói rằng một phép tính loại này không đủ.

*Phép thử không phải là phép thử.* Nếu biết khoảng chênh đo được của butane, bạn có thể dùng nó để thử phương pháp cho một phân tử *khác*, chẳng hạn pentane. Với chính butane thì nó là đáp án, và khi ấy bạn chỉ đang kiểm tra xem mình có biết tra cứu hay không.

*Người sinh đôi.* Hai ảnh trong gương của nhau được đếm hai lần. Đây là thừa số hai, và nó không dính gì đến năng lượng.

Với câu hỏi 4, lỗ hổng gặp nhiều nhất hẳn là mô hình. "Một phân tử nước" trong khoảng không là hơi nước. Chất lỏng cần hàng xóm, và một phân tử đứng một mình không trả lời được câu hỏi, dùng phương pháp nào cũng vậy. Với câu hỏi 2, chữ "chuyển động" cho bạn biết rằng cần nhiều hơn một năng lượng: sóng thì cần các độ dốc quanh thung lũng (Chương 6).

Bạn đã đoán bao nhiêu lỗ hổng, và người ta tìm ra bao nhiêu? Chúng tôi nghĩ phần lớn các kế hoạch có nhiều lỗ hổng hơn người viết tưởng. Chúng tôi không có số đếm cho điều này. Nếu lớp bạn làm hoạt động này, số đếm của mười cặp rất đáng gửi cho chúng tôi.
