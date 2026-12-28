---
title: Người ta hiểu sai điều gì về sai số
source: content/Q2-computational-chemistry/12-how-wrong-is-it/07-wrong-about-errors.md
source_hash: "ec1d5cc8"
translator: agent:vi-2026-12
reviewed_by: ""
---

Hai ý sai đã có khung của mình rồi, là sai số trung bình bằng không (@mis:err-mean-zero) và độ tương quan cao (@mis:err-correlation). Trong mục này có thêm hai ý nữa. Sau đó chúng ta lật ngược câu hỏi và hỏi rằng có thể tin một sai số đến đâu.

## Trọng tài cũng chỉ là con người {#sec:err-judge-human}

::: misconception mis:err-always-right (Phép đo luôn luôn đúng)
"Thiên nhiên không thể sai, nên nếu phép tính không khớp với phép đo thì phép tính sai." Nửa đầu là đúng. Nhưng một cái bảng không phải là thiên nhiên. Giữa thiên nhiên và cái bảng có một thiết bị, một con người, một bài báo, một đơn vị, một tên viết tắt và một bản chép. Trong @sec:err-one-line, một cái tên bị đọc sai, và trong @sec:err-hydrogen, thiết bị chưa đủ tốt. F3 gọi khoảng cách đến giá trị thật là sai số của một *phép đo* (@def:val-error), và trọng tài cũng có nó. Chúng tôi đoán là sẽ gặp ý sai này, vì ở trường người ta dùng chữ "giá trị thật" cho con số in trong sách. Chúng tôi không có nghiên cứu nào với nhóm người đọc này.
:::

Ý sai kia thì ngược lại, và nó gây hại nhiều hơn.

::: misconception mis:err-throw-away (Điểm nào không hợp thì bỏ đi)
"Có một phân tử lệch xa, vậy là nó có chuyện gì đó không ổn. Tôi bỏ nó ra." Nghe có vẻ cẩn thận. Nhưng điểm nằm xa lại là điểm có ích nhất của danh sách. Đó là một phương pháp kém, một giá trị quy chiếu kém, một đại lượng khác hoặc một phân tử khác (@sec:err-four-ways), và cả bốn đều đáng biết. Nếu bạn tìm ra lí do, hãy ghi lại và sửa dòng ấy. Nếu không tìm ra, điểm ấy ở lại, và bạn nói rõ như vậy. F3 có quy tắc này cho các số đọc (@sec:odd-rule-first), và ở đây cũng thế. Chúng tôi đoán rằng bất cứ ai phải nộp một đồ thị vào ngày mai đều dễ mắc lỗi này.
:::

::: figure fig:err-throw-away {fig=q2-12-error-throw-away width=1}
Điều xảy ra với sai số tuyệt đối trung bình của danh sách chúng ta nếu lần lượt vứt đi các phân tử tệ nhất. Sau khi vứt 25 trong 74 phân tử, nó giảm từ 3,0 xuống 1,7 kJ/mol, còn chương trình vẫn y như trước.
:::

@fig:err-throw-away cho thấy việc này dễ đến mức nào. Không ai phải bịa ra con số nào. Chỉ cần nghiêm khắc với những điểm mình không thích. Sau khi vứt 15 trong 74 phân tử, sai số tuyệt đối trung bình là 2,2 kJ/mol, và sai số trung bình đã đi từ 1,3 xuống 0,3. Trong 15 phân tử ấy, mười bốn là alcohol. Vậy danh sách ngắn hơn nói rằng phương pháp tốt, và nó sẽ sai 6 kJ/mol với alcohol tiếp theo.

## Sai số của sai số {#sec:err-how-far}

Bạn có thể tin các con số của chương này đến đâu? Ít hơn các chữ số của chúng nói, vì ba lí do.

*Danh sách nhỏ.* Sai số tuyệt đối trung bình đến từ vài trường hợp. Với 15 phân tử, độ không đảm bảo của nó khoảng một phần năm của chính nó (@sec:err-how-many).

*Không ai bốc thăm danh sách.* Công thức nào có $n$ cũng giả định rằng các phân tử được bốc ra từ một cái túi. Danh sách thật thì được làm từ những gì người ta đã đo, và người ta đo những thứ dễ mua, không nặng quá và không lạ quá. Vậy danh sách có quá nhiều phân tử đơn giản. Một sai số lấy từ nó dễ nhỏ quá hơn là lớn quá.

*Trọng tài cũng có một thanh.* Với 67 trong 74 phân tử của chúng ta, tệp ghi độ không đảm bảo của giá trị đo được là 2,5 kJ/mol. Chương trình sai 0,5 kJ/mol với benzene và các mạch nhánh của nó. Số này tốt hơn thanh của trọng tài nhiều, nên chúng ta không nói được là chương trình tốt đến *mức ấy*. Chúng ta chỉ nói được rằng cái bảng không bắt được lỗi của nó.

::: figure fig:err-how-far {fig=q2-12-how-far-to-trust-an-error width=1}
Sai số tuyệt đối trung bình của mỗi loại, với khoảng mà 95 trong 100 danh sách mới sẽ cho. Ở bên trái nét đứt, tại 2,5 kJ/mol, độ không đảm bảo của phần lớn giá trị đo được lớn hơn chính sai số ấy.
:::

Vậy hãy viết một sai số với một hoặc hai chữ số. "Khoảng 3 kJ/mol, từ 74 phân tử nhỏ trung hoà" là một câu tốt. "2,98 kJ/mol" là một con số có hai chữ số do may mắn.
