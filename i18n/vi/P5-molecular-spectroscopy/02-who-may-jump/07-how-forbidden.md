---
title: Bị cấm đến mức nào?
source: content/P5-molecular-spectroscopy/02-who-may-jump/07-how-forbidden.md
source_hash: 7c3fb1b1
translator: agent:vi-2026-12
reviewed_by: ""
---

**Chưa có người nào làm thử.** Các con số của bài này đến từ hai danh sách công khai. Một chương trình đã làm các phép tính, và chưa có bạn đọc nào làm bài này thay chúng tôi.

## Câu hỏi

Lò xo nói: một bậc, và không bậc nào khác. Hai liên kết thật thì không đọc sách của chúng ta. Chúng phải trả giá bao nhiêu cho hai bậc, cho ba bậc và cho bốn bậc? Và hai bên có trả cùng một giá không?

::: lab lab:jmp-how-forbidden (Giá của một bậc) {kind=data data=overtones materials="none"}

Bạn cần giấy kẻ ô, hoặc một chương trình vẽ được các điểm, và một máy tính có phím log. Bài này mất khoảng 40 phút. Bảng ghi diện tích các dải của carbon monoxide và hydrogen chloride, cho một phân tử ở trạng thái thấp nhất. Chúng tôi đã cộng các vạch trong những danh sách của ExoMol [@exomolco; @exomolhcl]. Tệp là `data/P5/overtones`.

| Số bậc | CO: vị trí, cm⁻¹ | CO: diện tích, cm | HCl: vị trí, cm⁻¹ | HCl: diện tích, cm |
| ------ | ------------ | ------------ | ------------ | ------------ |
| 1 | 2143 | 1,03 × 10⁻¹⁷ | 2886 | 6,27 × 10⁻¹⁸ |
| 2 | 4260 | 7,66 × 10⁻²⁰ | 5668 | 1,53 × 10⁻¹⁹ |
| 3 | 6350 | 4,60 × 10⁻²² | 8347 | 1,15 × 10⁻²¹ |

1. **Đoán.** Từ một bậc sang hai bậc, diện tích giảm bao nhiêu lần? Hãy viết một con số cho mỗi phân tử trước khi tính.
2. **Giá.** Chia mỗi diện tích cho diện tích tiếp theo. Với mỗi phân tử, bạn có hai con số.
3. **Logarit.** Lấy logarit (cơ số mười) của sáu diện tích.
4. **Vẽ.** Đặt số bậc trên trục ngang và logarit trên trục đứng. Dùng hai loại chấm. Chừa chỗ cho bậc thứ tư.
5. **Đi tiếp.** Với mỗi phân tử, kẻ một đường thẳng qua hai điểm cuối rồi đọc diện tích cho bốn bậc. Đó là dự đoán của bạn.
6. **Một sự giảm khác.** Tính moment lưỡng cực chuyển mức của mỗi dải bằng @eq:jmp-area. Từ bậc này sang bậc sau, *moment lưỡng cực* giảm bao nhiêu lần?

:::

## So sánh

Hãy làm phần của mình trước. @fig:jmp-data-steps cho thấy hình vẽ của chúng tôi.

::: figure fig:jmp-data-steps {fig=p5-02-data-steps-of-co width=1}
Diện tích các dải theo số bậc, trên thang luỹ thừa của mười. Các điểm thứ tư không có trong bảng. Diện tích lấy từ các danh sách của ExoMol.
:::

| Từ | CO: diện tích giảm | HCl: diện tích giảm | CO: moment, D | HCl: moment, D |
| ------------ | ------------ | ------------ | ------------ | ------------ |
| một bậc | | | 0,108 | 0,072 |
| một sang hai | 135 lần | 41 lần | 0,0066 | 0,0081 |
| hai sang ba | 167 lần | 133 lần | 0,00042 | 0,00058 |

Các logarit là −16,99; −19,12 và −21,34 cho carbon monoxide, và −17,20; −18,82 và −20,94 cho hydrogen chloride.

*Bốn bậc.* Một đường thẳng qua hai điểm cuối cho 2,8 × 10⁻²⁴ cm với carbon monoxide và 8,7 × 10⁻²⁴ cm với hydrogen chloride. Các danh sách có 1,64 × 10⁻²⁴ và 4,43 × 10⁻²⁴. Vậy trong cả hai trường hợp, dự đoán cao hơn khoảng hai lần. Cứ thêm một bậc thì giá lại tăng một chút.

**Các con số nói gì.** Với một lò xo hoàn hảo và một moment lưỡng cực thẳng, các điểm thứ hai, thứ ba và thứ tư sẽ hoàn toàn không có trên giấy của bạn. Trong các liên kết thật, thêm một bậc thì diện tích giảm từ 40 đến 300 lần. Giá ấy đắt, và nó đều đặn. Một dải bị cấm không phải là chuyện tình cờ. Nó cho biết liên kết cách một lò xo hoàn hảo bao xa, và moment lưỡng cực cách một đường thẳng bao xa.

**Điều các con số không nói.** Chúng không nói bên nào trong hai bên có lỗi. Lò xo và moment lưỡng cực đều mở được cửa, và trong diện tích chúng đi cùng nhau. Chương 4 có dụng cụ cho lò xo. Các con số cũng không cho bạn biết cái gì là đo được và cái gì là tính ra. Tác giả của các danh sách đã khớp một đường cong với những vạch đo được, rồi lấy từ đường cong ấy những vạch mà chưa ai đo.

**Nếu số của bạn khác.** Nếu các điểm trên hình không nằm trên một đường hơi cong, hãy xem lại các số mũ. Một số mũ lệch một thì dời điểm đi trọn một đơn vị. Nếu các moment lưỡng cực của bạn lớn quá nhiều, bạn đã quên lấy căn.

**Thay đổi một điều.** Bạn có một cái ống, trong đó một bậc của carbon monoxide lấy đi một phần mười ánh sáng ở giữa các vạch của nó. Một cái ống có cùng chất khí ấy phải dài bao nhiêu để hai bậc cũng làm được như thế? (@exr:jmp-line-with-a-long-way)
