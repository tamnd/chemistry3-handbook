---
title: Một văn phòng buổi tối
source: content/T1-chemical-engineering-principles/10-balances-in-time/07-an-office-in-the-evening.md
source_hash: 57e329c3
translator: agent:vi-2026-12
reviewed_by: ""
---

Người cuối cùng đóng cửa và về nhà. Khi ấy không khí làm gì? Trong thí nghiệm này bạn đọc điều đó từ những con số có thật. Bạn cần giấy, bút chì và một thứ để tính.

**Chưa có người nào làm thử.** Chúng tôi đã làm các phép tính, nhưng chưa có bạn đọc nào đi hết những trang này giúp chúng tôi.

## Năm buổi tối {#sec:tim-office}

**Câu hỏi.** Thời gian lưu trung bình của không khí trong văn phòng này là bao lâu, và tối nào cũng như nhau không? Trước khi bắt đầu, hãy đoán: ______ giờ.

::: lab lab:tim-room (Hơi thở còn ở lại) {kind=data data=room-co2}

Bạn chỉ đọc, vẽ và tính. Việc này mất chừng 45 phút.

Tháng 2 năm 2015, có người đặt một cảm biến trong một văn phòng và mỗi phút ghi lại lượng carbon dioxide một lần. Bộ số liệu này ai cũng được dùng tự do [@candanedo2016]. Chúng tôi lấy từ đó năm buổi tối. Với mỗi buổi, chúng tôi đếm giờ từ phút mà người cuối cùng ra về.

::: figure fig:tim-data-room {fig=t1-10-data-room width=1}
Năm buổi tối trong một văn phòng, từng phút một. Thời điểm 0 là phút mà người cuối cùng ra về. Bên dưới là cùng số liệu ấy trên thang logarit, sau khi đã trừ 440 ppm.
:::

| Số giờ sau người cuối cùng | 0 | 0,5 | 1 | 1,5 | 2 | 3 | 4 | 5 |
| --------------------------- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2 tháng 2, ppm | 809 | 707 | 628 | 582 | 540 | 490 | 467 | 449 |
| 3 tháng 2, ppm | 1205 | 1030 | 904 | 807 | 743 | 640 | 581 | 563 |
| 5 tháng 2, ppm | 846 | 706 | 593 | 522 | 486 | 471 | 458 | 442 |
| 6 tháng 2, ppm | 780 | 647 | 562 | 498 | 472 | 445 | 441 | 440 |
| 9 tháng 2, ppm | 1788 | 1495 | 1276 | 1120 | 986 | 754 | 627 | 543 |

Bảng đầy đủ nằm trong phần số liệu của bộ sách này, với tên `room-co2`.

**Phần 1. Nhìn.**

1. Buổi tối nào bắt đầu cao nhất, và buổi nào kết thúc thấp nhất?
2. Không khí ngoài trời cũng có carbon dioxide. Trong bộ số liệu này không ai đo nó. Bạn lấy con số nào cho nó, và dựa vào những buổi tối nào?

**Phần 2. Thời gian lưu trung bình.**

3. Lấy ngày 5 tháng 2. Trừ giá trị ngoài trời của bạn khỏi từng con số. Khi nào chỉ còn 37 phần trăm của hiệu ban đầu?
4. Làm như vậy với ngày 9 tháng 2.
5. Vẽ cả hai buổi tối trên giấy có thang logarit, hoặc vẽ logarit của hiệu. Có phải đường thẳng không? Đến giờ thứ mấy?
6. Đọc thời gian lưu trung bình từ độ dốc: $\tau = \Delta t/\ln(c_1/c_2)$, trong đó $c_1$ và $c_2$ là hiệu so với ngoài trời. Hãy lấy hai giờ đầu.

**Phần 3. Điều đó có nghĩa gì?**

7. Giả sử căn phòng có 60 m³. Trong mỗi buổi tối ấy, mỗi giờ có bao nhiêu không khí ngoài trời đi vào?
8. Kể ra ba điều có thể làm cho hai buổi tối khác nhau. Điều nào bạn kiểm tra được bằng bảng này?
9. Làm lại câu 6 cho ngày 5 tháng 2, với 420 rồi với 460 ppm cho ngoài trời. Thời gian lưu trung bình xê dịch bao nhiêu?

:::

## Kết quả của chúng tôi

Hãy ghi các con số của bạn trước khi đọc tiếp.

**Phần 1.** Ngày 9 tháng 2 bắt đầu cao nhất, với 1788 ppm. Ngày 6 tháng 2 kết thúc thấp nhất sau năm giờ, với 440 ppm. Cho không khí ngoài trời, chúng tôi lấy 440 ppm. Trong các ngày 2, 5 và 6 tháng 2, căn phòng xuống đến 440 đến 450 ppm rồi hầu như không đổi nữa. Con số này đến từ chính cảm biến ấy, và như thế tốt hơn một con số lấy từ sách.

**Phần 2.** Ngày 5 tháng 2, hiệu ban đầu là 406 ppm, và 37 phần trăm của nó là 150. Sau một giờ còn 153, vậy thời gian lưu trung bình khoảng 1,0 h. Ngày 9 tháng 2, hiệu ban đầu là 1348 ppm, và 37 phần trăm của nó là 499. Sau hai giờ còn 546, và sau ba giờ còn 314. Vậy khoảng 2,2 h.

Trên thang logarit, ngày 9 tháng 2 gần như thẳng suốt năm giờ. Ngày 5 tháng 2 thẳng trong khoảng hai giờ. Sau đó một cái đuôi bắt đầu, và ở đó hiệu số chỉ còn cỡ bằng chỗ không chắc chắn về giá trị ngoài trời. Độ dốc của hai giờ đầu cho $2/\ln(406/46) = 0{,}92$ h với ngày 5 tháng 2 và $2/\ln(1348/546) = 2{,}2$ h với ngày 9 tháng 2.

**Phần 3.** Trong một căn phòng 60 m³, đó là $60/0{,}92 = 65$ m³ không khí ngoài trời mỗi giờ vào ngày 5 tháng 2, và $60/2{,}2 = 27$ m³ vào ngày 9 tháng 2. Chỗ khác nhau có thể do một cánh cửa hay cửa sổ để mở, do một cái quạt đang chạy, hoặc do gió. Bảng này không kiểm tra được điều nào.

Con số 0,92 chắc đến đâu? Với 420 ppm cho ngoài trời thì được $2/\ln(426/66) = 1{,}07$ h, và với 460 ppm thì $2/\ln(386/26) = 0{,}74$ h. Vậy nó xê dịch đến một phần năm. Chỗ khác với ngày 9 tháng 2 lớn hơn thế, và điều tìm ra vẫn đứng vững.

## Bạn thấy gì, các hạt làm gì, kí hiệu nói gì

**Bạn thấy:** một đường cong lúc đầu giảm nhanh, rồi chậm dần, chậm dần. Nó không đi về 0.

**Các hạt:** các phân tử từ hơi thở ra đi qua các khe, và những phân tử khác từ ngoài trời đi vào cùng không khí mới. Cuối cùng, đi bao nhiêu thì đến bấy nhiêu.

**Kí hiệu:** trong phòng không còn ai thở. Vậy *hiệu* so với ngoài trời vơi dần như muối trong bể: $c - c_\mathrm{out} = (c_0 - c_\mathrm{out})\,\mathrm{e}^{-t/\tau}$.

## Số liệu nói được gì và không nói được gì

Chúng nói được rằng trong năm ngày này, căn phòng có những thời gian lưu trung bình *khác nhau*. Đó là một điều tìm ra được. Nếu chỉ có một buổi tối, bạn sẽ được một con số, và bạn sẽ ghi nó là thời gian lưu trung bình "của văn phòng".

Chúng không nói được *vì sao*. Trang giới thiệu bộ số liệu không nói gì về cửa ra vào, cửa sổ, quạt hay kích thước căn phòng. Có thể vài buổi tối có một cánh cửa để mở. Có thể có gió. Chúng tôi không biết, và không ai tìm ra điều đó trong bảng này. Nếu có ngày bạn tự đo một thứ gì, hãy ghi cả những điều như thế, dù hôm ấy trông chúng không quan trọng. Mười năm sau không ai thêm vào được nữa.

Có một buổi tối có một cú nhảy. Ngày 9 tháng 2, hơn bốn giờ một chút sau khi người cuối cùng ra về, cảm biến chỉ khoảng 900 đến 1400 ppm trong bốn phút, rồi phút sau lại chỉ 622 ppm. Bảng nói rằng trong phòng không có ai. Không khí trong cả một căn phòng không thể thay đổi nhanh như thế rồi lại trở về. Vậy con số ấy thuộc về lớp không khí sát cảm biến, hoặc thuộc về chính cảm biến. Là cái nào trong hai cái thì bảng không nói. Chúng tôi để nguyên bốn điểm ấy trong hình, vì một điểm bị bỏ đi trong im lặng là lỗi nặng hơn một điểm kì lạ.

Hãy nhìn cả phần cuối của các đường cong. Ngày 5 tháng 2, hai giờ đầu nằm gần như trên một đường thẳng, về sau có một cái đuôi chậm. Đó có phải là góc chết của @sec:tim-dead-corner không? Có thể. Hoặc giá trị ngoài trời của bạn thấp mất 20 ppm. Gần cuối, bạn chia hai số nhỏ cho nhau, và khi ấy lỗi nào trong các lỗi này trông cũng giống một phát hiện.
