---
title: Một trang về một bài báo
source: content/A3-instrumental-analysis/13-validation/07-one-page-on-a-paper.md
source_hash: 50549cbe
translator: agent:vi-2026-12
reviewed_by: ""
---

Ở @lab:clm-caffeine-in-tea, bạn đã đo caffeine trong một tách trà bằng máy sắc kí, hoặc tính nó từ các con số ở đó. Bạn đã so nó với bài báo về 68 loại trà. Sự so sánh ấy chịu được sức nặng đến đâu? Lần này bạn kiểm tra chính bài báo. Bài báo để mở, và ai cũng đọc được.

::: lab lab:vad-read-a-paper (Bài báo cho thấy gì, và để ngỏ điều gì?) {kind=data data=tea-caffeine}

**Hãy viết ra một dự đoán trước.** Trong tám phép thử của @rem:vad-words, bạn sẽ tìm thấy bao nhiêu phép thử trong bài báo?

Bạn cần bài báo [@ayakdas2025], một cây bút chì và danh sách ở @fig:vad-lab-list. Nếu bạn không mở được bài báo thì hãy dùng đoạn ở phía dưới. Đoạn ấy có những câu quan trọng, viết bằng lời của chúng tôi. Các con số nằm trong `data/A3/tea-caffeine` và `data/A3/validated-methods`.

1. **Câu hỏi của bạn trước đã.** Hãy viết nó ra, kèm một con số. Chẳng hạn: "Trà xanh của tôi có nhiều caffeine hơn trung bình của các loại trà xanh trong bài báo không, ít nhất là 5 mg trong một tách 200 mL?"
2. **Điền danh sách.** Đọc phần nói về phương pháp. Với mỗi phép thử, hãy viết con số mà bài báo nêu và *mẫu* đã cho con số ấy: caffeine tinh khiết trong nước, hay trà?
3. **Đánh dấu chỗ trống.** Những phép thử nào không ai làm? Các tác giả nói gì về điều đó?
4. **Đánh giá.** Hãy nhìn lại câu hỏi ở bước 1. Những chỗ trống nào chạm đến nó, và những chỗ nào không?
5. **Một trang.** Viết một bản báo cáo: câu hỏi, điều đã được cho thấy, điều còn để ngỏ, bạn kết luận gì, và bạn sẽ làm gì tiếp theo. Hãy công bằng. Trong lúc bạn viết, các tác giả không trả lời bạn được.

:::

::: figure fig:vad-lab-list {fig=a3-13-lab-paper-list width=1}
Danh sách cho một bài báo. Hãy chép lại, hoặc viết thẳng vào sách nếu sách là của bạn.
:::

**Bài báo nói gì, một cách ngắn gọn.** Đường chuẩn cho caffeine có $R^2 = 0{,}9995$. Các dung dịch chuẩn là caffeine tinh khiết trong nước. Mỗi loại trà được pha hai lần, và mỗi lần pha được đo hai lần; độ phân tán là 12,7 phần trăm. Giới hạn phát hiện là 0,13 mg/L và giới hạn định lượng là 0,40 mg/L. Pic trong trà ra đúng vào thời gian của dung dịch chuẩn và có cùng hình dạng. Các phép thử với một lượng thêm đã biết "không thể thực hiện", vì không có sẵn loại trà nào không có caffeine và cũng không có mẫu chuẩn. Một phép thử với những thay đổi nhỏ "không thể hoàn thành".

## So sánh {#sec:vad-paper-compare}

*Danh sách.* Đã cho thấy trên dung dịch chuẩn: đường chuẩn, và hai giới hạn suy ra từ nó. Đã cho thấy trên trà: độ phân tán của hai lần pha, và pic trông đúng. Chưa cho thấy: độ đúng, độ thu hồi, một phòng thí nghiệm khác tìm được gì, và độ vững.

*Điều gì chạm đến câu hỏi?* Các giới hạn thì không. Trung bình, một tách trà xanh có 11 mg trong 200 mL. Như thế là 55 mg/L, gấp hơn 100 lần giới hạn định lượng.

*Độ phân tán thì có, và ở cả hai phía.* Ở phía bạn: một lần pha phân tán 12,7 phần trăm, khoảng 2,2 mg trong một tách có 17 mg. Ở phía bài báo: trung bình của họ lấy từ 12 loại trà xanh, và chúng khác nhau. Vậy trung bình ấy có độ không đảm bảo riêng, 2,1 mg. Gộp lại là $\sqrt{2{,}2^2 + 2{,}1^2} = 3{,}0$ mg, và một khoảng chênh 5 mg thì chưa chắc chắn. Pha trà của bạn thêm nhiều lần chỉ làm phía của bạn nhỏ đi. Con số 2,1 mg vẫn ở đó, và chỉ có thêm nhiều loại trà xanh mới làm nó nhỏ hơn được.

Độ thu hồi còn thiếu cũng chạm đến câu hỏi. Nếu phương pháp của bài báo làm mất một phần mười thì trung bình của họ thấp hơn sự thật khoảng 1 mg, và trà của bạn trông đậm hơn thực tế. Không lần đo lặp lại nào cho bạn thấy điều ấy.

*Còn cái pic?* Cùng một thời gian và cùng một hình dạng là những dấu hiệu tốt. Chúng không phải là bằng chứng chắc chắn, vì một chất thứ hai có thể nấp dưới pic. Nhìn thêm lần nữa ở một bước sóng khác, hoặc dùng máy đo phổ khối lượng, sẽ cho biết nhiều hơn.

*Một trang* có thể kết thúc như sau: "Bài báo cho thấy phương pháp nhìn thấy được caffeine ở lượng thấp hơn hẳn lượng có trong trà, hai lần pha chênh nhau 13 phần trăm, và các loại trà xanh khác nhau. Nó không cho thấy trung bình là đúng. Tôi coi trung bình của trà xanh là tin được trong khoảng 25 phần trăm. Trước khi có ai nói trà của tôi đậm hơn, một phòng thí nghiệm nên thêm một lượng đã biết vào trà."

Con số 25 phần trăm có phải do tính ra không? Không. Đó là một sự đánh giá. 2,1 mg là 19 phần trăm của 11 mg, phần còn lại là một chút dự phòng cho độ thu hồi còn thiếu. Một điều như thế thì hãy viết đúng như nó là.

## Thay đổi một điều {#sec:vad-paper-change}

*Quay ngược lại.* Hãy đọc báo cáo của chính bạn về trà, hoặc về phẩm màu thực phẩm ở @lab:grt-own-spectrometer, với cùng danh sách này. Trong tám phép thử, bạn đã làm bao nhiêu? Trong những phép thử còn thiếu, bạn sẽ làm phép thử nào trước tiên?

*Một câu hỏi khác.* Bây giờ một vị thanh tra hỏi một loại trà bán với nhãn "không có caffeine" có chứa dưới 1 mg trong một tách không. Lúc này những dòng nào của danh sách quan trọng? Các giới hạn, vì 1 mg trong 200 mL là 5 mg/L. Và cả câu hỏi cái pic nhỏ ấy có đúng là caffeine không.

Ai đã làm bài thực hành này? Một tác tử AI đã đọc bài báo với danh sách này. Chưa có lớp học nào làm, và chưa có ai so hai người cùng đọc một bài báo. Đó sẽ là một việc rất hay để làm trong lớp.
