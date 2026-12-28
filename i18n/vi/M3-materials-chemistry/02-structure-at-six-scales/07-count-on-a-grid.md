---
title: "Bài thực hành trên giấy: đếm trên lưới"
source: content/M3-materials-chemistry/02-structure-at-six-scales/07-count-on-a-grid.md
source_hash: 84304027
translator: agent:vi-2026-12
reviewed_by: ""
---
**Chưa có người nào làm thử.** Một tác nhân AI đã làm ra hình mẫu và ba lần đếm trong phần "So sánh" bằng một chương trình. Nếu bạn làm bài này, hãy cho chúng tôi biết các số đếm của bạn và bạn mất bao lâu. Chúng tôi đoán là nửa giờ.

Một chương trình đã vẽ ra một hình mẫu có hai pha, và nó biết tỉ lệ phần tối đến bốn chữ số. Bạn thì không. Với một trăm điểm, bạn đến gần được bao nhiêu?

::: lab lab:spo-count-on-a-grid (Đếm trên lưới) {kind=activity materials="paper 1 piece" kit=kitchen}
**Đoán trước đã.** Nhìn @fig:spo-lab-pattern năm giây rồi gấp sách lại. Phần tối chiếm ______ phần trăm.

Bạn cần một tờ giấy can hoặc giấy trắng mỏng, một cây bút chì và một cái thước.

::: figure fig:spo-lab-pattern {fig=m3-02-lab-pattern-to-count width=1}
Bên trái là hình mẫu, bên phải là lưới 100 điểm cùng cỡ. Do một chương trình nghĩ ra.
:::

1. Chép cái khung và 100 điểm của lưới lên tờ giấy mỏng.
2. Đặt tờ giấy lên hình mẫu, khung trùng khung. Đi lần lượt qua mười hàng. Ở mỗi hàng, đếm những điểm nằm trên phần tối rồi ghi lại.
3. Nếu một điểm nằm đúng trên biên giới, hãy tính nó cho hạt ở bên phải.
4. Dịch tờ giấy sang bên và xuống dưới vài milimét, sao cho mọi điểm vẫn nằm trên hình mẫu. Đếm lại. Rồi làm lần thứ ba ở một chỗ khác.

| Hàng | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | Tổng |
| :-- | :-- | :-- | :-- | :-- | :-- | :-- | :-- | :-- | :-- | :-- | :-- |
| lần đếm thứ nhất | | | | | | | | | | | |
| lần đếm thứ hai | | | | | | | | | | | |
| lần đếm thứ ba | | | | | | | | | | | |

5. Tính trung bình của ba tổng. Tổng lớn nhất cách tổng nhỏ nhất bao xa?
6. Viết kết quả thành một tỉ lệ có sai số, *trước khi* đọc tiếp: ______ $\pm$ ______ phần trăm.

*Không có giấy mỏng?* Hãy đặt thước lên hình mẫu mười lần, cách đều nhau, và mỗi lần chấm mười chấm dọc theo thước bằng bút chì mềm.
:::

## So sánh {#sec:spo-lab-compare}

Chương trình đã đặt lưới ở ba chỗ và đếm được 33; 34 và 28. Trung bình là 31,7. Tỉ lệ đúng của phần tối là 31,0 phần trăm.

Vậy ba lần đếm gộp lại lệch khỏi giá trị đúng chưa đến một phần trăm, dù riêng lần thứ ba thấp hơn ba phần trăm. Thường thì một lần đếm lệch bao xa? Với 100 điểm ném ngẫu nhiên, @eq:spo-count-error cho 4,6 phần trăm. Chúng tôi đã cho chương trình đặt lưới ở 400 chỗ. Các số đếm nằm giữa 26 và 36, và độ xê dịch của chúng chỉ là 2,3 phần trăm. Lưới đều tốt hơn sự ngẫu nhiên.

Cái nhìn đầu tiên của bạn có gần đúng không? Phần lớn chúng ta thấy phần tối nhiều hơn hoặc ít hơn thực tế, và không biết mình thuộc loại nào. Lưới có ích chính là ở chỗ đó. Nó không có ý kiến riêng.

*Điều mà lưới không nói.* Hình mẫu chỉ có 60 hạt, và 18 hạt trong đó là tối. Nếu nó là mặt cắt của một chất rắn thật, mặt cắt kế tiếp sẽ có tỉ lệ khác, có lẽ 25 hoặc 37 phần trăm. Ba lần đếm của bạn trên một bức ảnh không nói gì về chuyện này. Trong một phép thử thật, người ta đếm một trăm điểm trên mỗi bức trong mười bức ảnh, chứ không đếm một nghìn điểm trên một bức.
