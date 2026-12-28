---
title: Tốt để làm gì?
source: content/A3-instrumental-analysis/13-validation/01-good-for-what.md
source_hash: d8aabe9c
translator: agent:vi-2026-12
reviewed_by: ""
---

## Ba người và một cái chai {#sec:vad-three-people}

*Phương pháp của năm nhóm có tốt không?* Không ai trả lời được câu này. Trong câu hỏi còn thiếu một thứ.

Ba người đứng quanh chai nước loại A. Một thanh tra hỏi: "Nó có dưới 83 mg/L không?" Đó là giới hạn ở Hoa Kỳ [@harcher2025]. Nhà sản xuất loại nước B hỏi: "Loại A có nhiều hơn nước của tôi 1 mg/L không?" Người thứ ba có một cốc nước chanh thường và hỏi: "Trong này có chút quinine nào không?"

::: figure fig:vad-good-for-what {fig=a3-13-good-for-what width=0.9}
Hai cái thước. Với cái thứ nhất bạn đo một thửa ruộng, với cái thứ hai bạn đo một sợi tóc. Không cái nào là cái thước tốt hơn.
:::

Hãy lấy người thứ nhất. Các nhóm tìm được khoảng 65 mg/L. Giới hạn ở cách đó 18 mg/L. Một câu trả lời của một nhóm phân tán khoảng 3 mg/L. Vậy khoảng cách gần bằng sáu lần độ phân tán, và nhóm nào trong năm nhóm cũng trả lời đúng cho vị thanh tra.

Bây giờ đến người thứ hai. Một sự khác nhau 1 mg/L nhỏ hơn nhiều so với độ phân tán. Trong @lab:glw-five-groups bạn đã tìm ra rằng cần khoảng 40 nhóm mới thấy được nó. Với câu hỏi này, vẫn phương pháp ấy là vô dụng.

Người thứ ba hoàn toàn không cần một con số chắc chắn. Chị cần biết lượng nhỏ nhất mà phương pháp phân biệt được với không có gì (@def:det-quantification).

Vậy vẫn một phương pháp ấy mà khi thì tốt, khi thì vô dụng, khi thì chỉ tốt nếu biết thêm một điều nữa. "Tốt" là một từ nói về một phương pháp *và một câu hỏi*. A1 đã nói như thế này: thẩm định là chứng tỏ rằng phương pháp hợp với mục đích của nó (@def:qua-method-validation). Trong phòng thí nghiệm, mục đích ấy phải trở thành một danh sách những con số. Không có danh sách thì không có gì để thử.

## Từ một câu hỏi đến một con số {#sec:vad-question-to-number}

Phương pháp của vị thanh tra phải tốt đến đâu? Hãy bắt đầu từ cuối, từ quyết định.

Quyết định là "dưới hay trên". Nó an toàn nếu kết quả ở xa giới hạn, tính bằng số lần độ không đảm bảo. Nếu khoảng cách bằng ba độ không đảm bảo thì ít khi quyết định sai: ngẫu nhiên gây ra điều đó trong khoảng một trên 740 trường hợp. Chúng tôi lấy đó làm quy tắc cho tập này. Đây là quy tắc của chúng tôi, không phải một định luật của tự nhiên:

$$ u \le \tfrac13 \times \text{khoảng cách đến giới hạn} . $$ {#eq:vad-third}

Với vị thanh tra, khoảng cách là 18 mg/L, vậy độ không đảm bảo 6 mg/L là đủ. Các nhóm có khoảng 3. Với một loại nước có 80 mg/L thì khoảng cách là 3 mg/L, và bây giờ độ không đảm bảo phải là 1 mg/L. *Cùng một câu hỏi có thể cần một phương pháp tốt hơn cho một cái chai khác.*

::: figure fig:vad-demands {fig=a3-13-question-to-demand width=1}
Ba câu hỏi về quinine và những con số mà chúng đòi hỏi. Các yêu cầu là của chúng tôi, đặt ra theo quy tắc một phần ba.
:::

Với nhà sản xuất loại B, khoảng cách chính là sự khác nhau mà ông muốn thấy. Một sự khác nhau 1 mg/L cần một độ không đảm bảo *của hiệu* khoảng 0,3 mg/L. Giới hạn phát hiện nào cũng không giúp được ông, và độ chệch nào cũng không hại ông, miễn là nó như nhau cho cả hai chai.

Với cốc nước chanh, yêu cầu là một giới hạn phát hiện. Và phải có người chứng tỏ rằng cái phát huỳnh quang là quinine. Nếu không, "có" có thể là một chất khác cũng phát huỳnh quang.

Hãy nhìn @fig:vad-demands. Mỗi câu hỏi đòi những phép thử khác nhau. Vì thế danh sách yêu cầu đến trước phép thử đầu tiên. Nếu thử trước, bạn sẽ tìm ra rằng phương pháp làm được điều nó làm được, và bạn sẽ gọi như thế là đủ.

## Các từ trong danh sách {#sec:vad-words}

Phần lớn các danh sách yêu cầu dùng cùng tám từ. Bạn đã biết bảy từ trong số đó, từ A1, F3 và tập này.

::: remark rem:vad-words (Các từ của một danh sách yêu cầu)
| Từ | Câu hỏi đằng sau nó | Ở đâu |
| --- | --- | --- |
| độ chọn lọc | Có phải chỉ chất của tôi cho tín hiệu không? | @sec:qua-six-tests |
| khoảng tuyến tính | Đường thẳng đúng từ đâu đến đâu? | @sec:qua-range |
| giới hạn phát hiện | Lượng nhỏ nhất mà tôi thấy được là bao nhiêu? | @sec:det-low-enough |
| độ đúng | Trung bình có đúng không? | @def:tru-trueness |
| độ thu hồi | Lượng đã biết thêm vào có trở lại không? | @sec:tru-known-addition |
| độ lặp lại | Những lần đo lặp lại của chính tôi phân tán bao xa? | @def:tru-conditions |
| độ tái lập | Các phòng thí nghiệm khác nhau phân tán bao xa? | @def:man-reproducibility |
| độ vững | Phương pháp chịu được những thay đổi nhỏ nào? | @def:vad-robustness |
:::

Còn một từ nữa phải dùng cẩn thận: *độ chính xác*. Có người dùng nó cho độ đúng, có người dùng nó cho cả độ đúng lẫn độ phân tán. Trong tập này, chúng tôi nói rõ mình muốn nói cái nào.

Các quy định về thuốc có một danh sách như thế [@fdaq2r22024], và một bản hướng dẫn của các nhà hoá học châu Âu cho mọi phòng thí nghiệm cũng có [@eurachem2014]. Chúng cho bạn biết phải nghĩ đến những phép thử nào. Chúng không cho bạn biết con số của bạn phải tốt đến đâu, vì chúng không biết câu hỏi của bạn.

Một yêu cầu dùng được có ba phần: một con số, một mẫu và một điều kiện. "Độ thu hồi tốt" không phải là một yêu cầu. "Thêm 20 mg/L đã biết vào một loại nước thật thì từ 95 đến 105 phần trăm trở lại, vào ba ngày khác nhau" là một yêu cầu. Bạn có thể trượt nó. *Một yêu cầu mà không ai trượt được thì không thử gì cả.*

::: check chk:vad-demand
Ba phòng thí nghiệm đã viết yêu cầu của mình (@fig:vad-check-demand). Một yêu cầu quá gắt so với câu hỏi của nó, một yêu cầu quá lỏng, và một yêu cầu vừa vặn.

1. Cái nào là cái nào?
2. Quá gắt thì phải trả giá gì?
3. Hãy viết lại yêu cầu quá lỏng sao cho vừa vặn.
:::

::: figure fig:vad-check-demand {fig=a3-13-check-demand width=1}
Câu hỏi kiểm tra. Ba câu hỏi, và yêu cầu mà người ta đã viết cho từng câu. Các con số do chúng tôi đặt ra.
:::
