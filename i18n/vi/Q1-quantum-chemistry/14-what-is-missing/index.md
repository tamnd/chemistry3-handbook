---
title: Điều còn thiếu
source: content/Q1-quantum-chemistry/14-what-is-missing/index.md
source_hash: 7ff5b5f8
translator: agent:vi-2026-12
reviewed_by: ""
---

Fluorine (flo) là một chất khí màu vàng nhạt. Phân tử của nó có hai nguyên tử, cách nhau 141 pm. Liên kết ấy thuộc loại yếu, chỉ cần 1,6 eV là đứt. Nhưng nó có thật. Không mẫu khí nào gồm toàn các nguyên tử đơn lẻ.

Bây giờ hãy hỏi phép tính tốt nhất mà bạn có. Ở Chương 13, bạn để chương trình tìm các orbital tốt nhất, tất cả cùng một lúc, cho đến khi không còn gì thay đổi. Hãy đưa cho nó hai hạt nhân, 18 electron và một bộ hàm tốt. Nó trả lời rằng hai nguyên tử tách rời nằm *thấp hơn* phân tử 1,6 eV. Nếu phép tính đúng thì không phân tử fluorine nào giữ được nhau (@fig:mis-opening-four-bars).

::: figure fig:mis-opening-four-bars {fig=q1-14-opening-four-bars width=0.9}
Liên kết của bốn phân tử theo số đo, và bên cạnh mỗi thanh là câu trả lời của một định thức với bộ cc-pVTZ. Thanh cuối cùng chỉ xuống dưới.
:::

Đây không phải là viết nhầm. Chương trình đúng, bộ hàm tốt, và vòng tròn đã khép lại. Với $\ce{N2}$, $\ce{CO}$ và $\ce{HF}$, cũng chương trình ấy tìm thấy một liên kết, nhưng yếu hơn thật rất nhiều. Có điều gì đó còn thiếu, và thiếu ở cả bốn phân tử.

Bạn biết đó là gì. Ở Chương 8, hai electron của helium tránh nhau, còn tích của hai orbital thì không nói được điều ấy. Ở Chương 13, mỗi electron chỉ cảm thấy đám mây trung bình của các electron khác. Phần bị bỏ ra ngoài trông có vẻ nhỏ. Chương này đem cân nó, thấy nó lớn ngang một liên kết (@fig:mis-three-views-rest), rồi bắt đầu đưa nó trở lại.

::: figure fig:mis-three-views-rest {fig=q1-14-three-views-rest width=1}
Điều còn thiếu, qua ba góc nhìn. Một ngọn lửa, thứ sống nhờ năng lượng của các liên kết. Hai electron giữ khoảng cách với nhau. Một thanh năng lượng cao, trên đỉnh có một dải mỏng.
:::

## Mục tiêu

Học xong chương này, bạn có thể:

- nói được năng lượng tương quan là gì, và ước lượng nó từ số cặp electron;
- cho biết kết quả nào của một định thức đáng tin, và kết quả nào thì không;
- phân biệt những electron né nhau với những electron phải quyết định;
- trộn một cấu hình thứ hai vào hàm sóng của $\ce{H2}$ bằng bút chì, và theo nó đến khi hai nguyên tử tách rời;
- tính xem số cấu hình tăng nhanh đến mức nào, và nói vì sao không ai lấy hết được;
- nói xem sau tất cả những điều này thì orbital là gì, và câu hỏi nào thì mở tập nào.

## Bạn đã sẵn sàng chưa?

1. Một bảng hai nhân hai có 0 và 2 trên đường chéo, và 1 ở hai chỗ còn lại. Nghiệm thấp của nó là bao nhiêu?
2. Trong định thức tốt nhất, một electron biết gì về chỗ của một electron khác spin với nó?
3. Bạn tìm thấy một electron của helium ở bên trái hạt nhân. Theo tích tốt nhất của hai orbital thì electron kia ở đâu? Còn trong nguyên tử thật?
4. Orbital phản liên kết của $\ce{H2}$ trông thế nào, và trong định thức tốt nhất nó chứa bao nhiêu electron?

Đáp án như sau. Câu 1: nghiệm là $1 - \sqrt{1 + 1} = -0{,}41$, vậy sự trộn đẩy mức thấp xuống (@der:pic-one-mixing có một phép trộn như thế). Câu 2: nó chỉ biết đám mây trung bình (@def:scf-self-consistent). Câu 3: theo tích ấy thì trái và phải có khả năng như nhau, còn trong nguyên tử thật thì bên phải dễ gặp hơn (@def:hli-correlation). Câu 4: nó là hiệu của hai hàm nguyên tử, có một nút ở giữa, và nó trống.

## Dự đoán

Hãy lấy phần năng lượng mà định thức tốt nhất bỏ sót trong một phân tử $\ce{N2}$. Phần ấy nhỏ hơn liên kết giữa hai nguyên tử, lớn ngang nó, hay lớn hơn? Hãy viết ra điều bạn đoán và một lí do. @sec:mis-one-percent có con số.
