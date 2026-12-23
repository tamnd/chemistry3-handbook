---
title: Mười phút trong bếp nhà bạn
source: content/F2-laboratory-practice-and-safety/01-what-could-go-wrong/06-ten-minutes.md
source_hash: 940a0020
translator: agent:vi-2026-12
reviewed_by: ""
---

**Bài thực hành trên giấy.** Bạn cần một tờ giấy, một cây bút chì, một chiếc đồng hồ và thêm một người nữa. **Chưa có người nào làm thử.**

## Câu hỏi

Trong chương này bạn đã nhìn những gian bếp vẽ trên giấy. Trong một gian bếp thật, bạn thấy được bao nhiêu, và bỏ sót bao nhiêu? Nghe như một câu hỏi không có lời đáp, vì làm sao đếm được những thứ mình không thấy? Có đôi mắt thứ hai thì làm được.

Trước khi bắt đầu, hãy viết ra điều bạn đoán: tôi sẽ tìm thấy ______ thứ có thể làm ai đó bị thương.

::: lab lab:rsk-ten-minutes (Mười phút trong bếp nhà bạn) {kind=activity materials=none}

Bài này chỉ dành cho đôi mắt, vì tìm bằng tay thì có thể gây ra đúng cái hại mà bạn đang tìm. Hãy chọn lúc không ai nấu nướng. Bếp và lò vẫn tắt, bạn không mở chai nào, không mở tủ nào, và không xê dịch thứ gì. Nếu thấy thứ gì có thể làm ai đó bị thương ngay hôm nay, hãy báo cho người lớn ngay và để nó nguyên chỗ cũ.

1. Ngồi vào chỗ nhìn được gần hết gian bếp. Bấm đồng hồ.
2. Trong mười phút, viết một danh sách, mỗi thứ một dòng. Tìm năng lượng theo sáu dạng của @fig:rsk-look-for-energy, rồi tìm từng chất lỏng có thể đổ, rồi tìm các lối ra khỏi phòng và những thứ nằm chắn ở đó.
3. Nhờ người kia làm như vậy, cũng từ chiếc ghế ấy. Người ấy không xem danh sách của bạn và không được biết nó dài bao nhiêu.
4. Bây giờ đặt hai danh sách cạnh nhau. Đánh dấu những thứ có trên cả hai. Đếm ba con số: của bạn, $n_1$; của người kia, $n_2$; và có trên cả hai danh sách, $b$.
5. Cùng nhau chọn ba thứ có rủi ro lớn nhất. Với mỗi thứ, viết ra một thay đổi không tốn gì và qua được phép thử của người đứng ở cửa.

:::

## Có bao nhiêu thứ không ai thấy?

Giả sử bạn tìm được 11 thứ, người kia tìm được 9 thứ, và 6 thứ có trên cả hai danh sách. Cả hai người có $11 + 9 - 6 = 14$ thứ. Như thế đã hết chưa?

Hãy nhìn 11 thứ của bạn bằng mắt của người kia. Người ấy thấy 6 trong số đó, vậy cứ 11 thứ có mặt thì người ấy thấy khoảng 6. Mà tất cả người ấy tìm được 9 thứ. Nếu 9 là 6 phần trong 11 phần của toàn bộ, thì toàn bộ là

<!-- chb:allow U003 n_1, n_2, b and N count things, and the check reads other meanings of the letters -->
$$ N = \frac{n_1\,n_2}{b} = \frac{11 \times 9}{6} = \qty{16.5}{}. $$ {#eq:rsk-two-lists}

Khoảng 16 hoặc 17 thứ, mà trên giấy mới có 14. Hai hoặc ba thứ vẫn còn nằm đó, chưa ai thấy, như trong @fig:rsk-lab-two-lists. Cũng mẹo ấy, người ta đếm cá trong hồ, bằng một mẻ lưới rồi một mẻ lưới thứ hai.

::: figure fig:rsk-lab-two-lists {fig=f2-01-lab-two-lists width=1}
Hai danh sách cho một gian bếp, với những con số tự đặt ra. Các vòng rỗng là ước lượng: chưa ai thấy những thứ ấy.
:::

## So sánh

Không trang sách nào nói được trong bếp nhà bạn có gì. Đây là những điều nên tìm trong hai danh sách.

- **$b$ có nhỏ hơn $n_1$ và $n_2$ nhiều không?** Nếu có thì mỗi người có một cách nhìn riêng, và hai người đáng giá hơn một người rất nhiều. Hãy xem những gì chỉ người kia thấy. Chúng thường cùng một kiểu: có người không bao giờ nhìn lên, có người không bao giờ thấy dây điện.
- **$N$ của bạn có nhỏ quá không?** Có lẽ có. Phép tính coi như thứ gì cũng dễ thấy như nhau. Nhưng con dao trên bàn thì ai cũng thấy, còn cái chân ghế lung lay thì chẳng ai thấy. Những thứ có trên cả hai danh sách là những thứ dễ thấy, nên $b$ lớn quá, và $N$ tính ra nhỏ quá. Hãy đọc nó là "ít nhất".
- **Bạn có viết những câu mà không ai kiểm tra được không?** "Cái bếp nguy hiểm" là một cảm giác. "Cán chảo quay ra giữa phòng" là điều bạn thay đổi được.
- **Thứ gì không có trên danh sách nào?** Hãy hỏi người thứ ba, hoặc một tuần sau nhìn lại.

Ước lượng này tốt đến đâu? Chúng tôi cho một chương trình máy tính nhìn một gian bếp có 17 thứ, trong đó mỗi người có xác suất 6 phần 10 để thấy mỗi thứ. Trong 20 000 gian bếp, giá trị ở giữa của các ước lượng gần bằng 17, và một nửa số ước lượng nằm trong khoảng 15 đến 19. Với những con số nhỏ như thế, bạn chỉ biết được mình đã bỏ sót ít hay nhiều, không hơn.

## Thay đổi một điều

- Nhìn thêm mười phút nữa, một mình. Có thêm bao nhiêu thứ mới, và trong mười phút đầu đã có bao nhiêu?
- Làm ở một phòng khác. Ở đó vẫn giữ các quy tắc cũ: chỉ dùng mắt, và không mở tủ nào. Danh sách nào dài hơn, bếp hay phòng tắm? Bạn có đoán đúng không?
- Đưa hình @fig:rsk-find-eight cho hai người. Ở đó bạn biết con số thật là tám. @eq:rsk-two-lists cho kết quả gần đến đâu?
