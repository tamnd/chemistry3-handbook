---
title: Danh sách năm 1959 trong bảng tính của bạn
source: content/F2-laboratory-practice-and-safety/04-weighing-and-volume/09-the-list-of-1959.md
source_hash: a4c60659
translator: agent:vi-2026-12
reviewed_by: ""
---

**Bài thực hành trên giấy.** Bạn cần một máy tính có phần mềm bảng tính, hoặc một cây bút chì và một máy tính bỏ túi. Chưa có người nào làm thử trang này. Các con số ở phần "So sánh" là do một chương trình tính ra.

## Câu hỏi

Một bình 10 mL có thể sai 0,02 mL, còn một bình 1000 mL thì 0,30 mL. Bình nào tốt hơn? Bạn có thể trả lời bằng tên bình nào cũng được, tuỳ cách bạn hỏi. Danh sách còn kể được nhiều hơn thế, và một trong các quy tắc của nó thì không được viết ra ở chỗ nào trong đó.

::: lab lab:wei-flask-marks (Danh sách năm 1959) {kind=data data=flask-tolerances}

Phòng thí nghiệm quốc gia của Hoa Kỳ từng thử đồ thuỷ tinh cho các phòng thí nghiệm, và đóng dấu của mình lên những cái đủ tốt. Danh sách năm 1959 của họ cho biết một dụng cụ được phép sai bao nhiêu [@hughes1959]. Các con số là giới hạn chứ không phải sai số mà ai đó đã đo, và đồ thuỷ tinh bán ngày nay có giới hạn riêng của nó. Đây là bình định mức và ống đong.

| Bình, mL | Giới hạn, mL | Bình, mL | Giới hạn, mL |
| --- | --- | --- | --- |
| 1 | 0,01 | 100 | 0,08 |
| 3 | 0,015 | 200 | 0,10 |
| 5 | 0,02 | 300 | 0,12 |
| 10 | 0,02 | 500 | 0,15 |
| 25 | 0,03 | 1000 | 0,30 |
| 50 | 0,05 | 2000 | 0,50 |

| Ống đong, mL | Bề rộng lớn nhất, mm | Giới hạn, mL |
| --- | --- | --- |
| 5 | 11 | 0,05 |
| 10 | 14 | 0,08 |
| 25 | 19 | 0,14 |
| 50 | 23 | 0,20 |
| 100 | 29 | 0,35 |
| 250 | 40 | 0,65 |
| 500 | 50 | 1,1 |
| 1000 | 63 | 2,0 |
| 2000 | 80 | 3,5 |

Tất cả đều làm để chứa. Thư mục `data/F2/flask-tolerances/` của sách này có các bảng ấy dưới dạng tệp, cùng với pipette và burette.

**Việc của bạn.**

1. **Tính bằng mililít.** Vẽ giới hạn của các bình theo thể tích của chúng. Hãy dùng trục logarit, nếu không thì các bình nhỏ sẽ dồn cả vào một góc.
2. **Tính bằng phần trăm.** Chia mỗi giới hạn cho thể tích của nó rồi vẽ lại. Bây giờ hãy trả lời câu hỏi lúc đầu.
3. **Lớn gấp mười.** Khi bình lớn gấp mười thì trung bình giới hạn lớn gấp mấy? Hãy đọc từ đồ thị thứ nhất, trong khoảng từ 10 mL đến 1000 mL.
4. **Quy tắc giấu mặt.** Với mỗi ống đong, hãy tính xem giới hạn ứng với bao nhiêu milimét chiều cao của ống. Bạn cần diện tích hình tròn và @eq:wei-one-millimetre. Bạn nhận thấy điều gì?
5. **Loãng một trăm lần.** Bạn có một dung dịch và muốn một dung dịch loãng hơn một trăm lần. Đây là ba cách làm:
   - 1 mL lấy bằng pipette, cho vào bình 100 mL;
   - 10 mL lấy bằng pipette, cho vào bình 1000 mL;
   - 10 mL cho vào 100 mL, rồi lấy 10 mL của dung dịch này cho vào 100 mL một lần nữa.

   Pipette 1 mL có giới hạn 0,006 mL, và pipette 10 mL có giới hạn 0,02 mL. Hãy coi các giới hạn, tính bằng phần trăm, như những sai số điển hình không liên quan gì đến nhau, và cộng các bình phương của chúng. Cách nào tốt nhất? Mỗi cách cần bao nhiêu nước?

:::

## So sánh

Hãy tự làm xong phần của bạn trước.

- **Hai đồ thị.** Tính bằng mililít, giới hạn tăng từ 0,01 lên 0,5 mL, còn tính bằng phần trăm thì nó giảm từ 1 xuống 0,025, như trong @fig:wei-lab-flasks. Vậy bình nhỏ có sai số nhỏ hơn, còn bình lớn biết thể tích của mình rõ hơn. Bình 10 mL sai 0,2 phần trăm, và bình 1000 mL sai 0,03 phần trăm, ít hơn bảy lần. Với một dung dịch thì phần trăm mới là điều đáng kể.

::: figure fig:wei-lab-flasks {fig=f2-04-lab-flask-marks width=1}
Giới hạn của các bình làm để chứa, từ 1 đến 2000 mL. Mỗi vạch trên trục gấp mười lần vạch trước. Dữ liệu: [@hughes1959, Table 9].
:::

- **Lớn gấp mười.** Bình lớn gấp mười thì giới hạn lớn gấp khoảng bốn. Từ 10 lên 100 mL, giới hạn đi từ 0,02 đến 0,08, tức là gấp 4, và từ 100 lên 1000 mL thì đi từ 0,08 đến 0,30, tức là gấp 3,8. Nếu cái bình chỉ dài ra mà không rộng ra thì giới hạn tính bằng mililít sẽ giữ nguyên. Nếu giới hạn là một phần cố định của thể tích thì nó sẽ gấp 10. Cổ bình có rộng ra theo phần bụng, nhưng chậm hơn.
- **Quy tắc giấu mặt.** Đây là giới hạn của các ống đong, tính thành chiều cao:

| Ống đong, mL | 5 | 10 | 25 | 50 | 100 | 250 | 500 | 1000 | 2000 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Giới hạn, mm | 0,53 | 0,52 | 0,49 | 0,48 | 0,53 | 0,52 | 0,56 | 0,64 | 0,70 |

Từ 5 đến 500 mL, lần nào câu trả lời cũng là nửa milimét. Thể tích lớn lên 100 lần, giới hạn tính bằng mililít lớn lên 22 lần, mà tính bằng milimét thì chẳng có gì xảy ra. Danh sách không nói điều đó thành lời, và chúng tôi không biết những người soạn nó có chủ ý như vậy hay không. Nhưng điều đó hợp lí. Ai đặt vạch lên thuỷ tinh cũng làm việc với một cái thước, và nửa milimét thì trên ống nhỏ hay trên ống lớn cũng dễ như nhau hoặc khó như nhau.

- **Loãng một trăm lần.** Với $u_1$ cho pipette và $u_2$ cho bình, cả hai tính bằng phần trăm:

| Cách | Cộng các bình phương | Kết quả | Nước |
| --- | --- | --- | --- |
| 1 mL vào 100 mL | $\sqrt{0{,}6^2 + 0{,}08^2}$ | 0,61 % | 99 mL |
| 10 mL vào 1000 mL | $\sqrt{0{,}2^2 + 0{,}03^2}$ | 0,20 % | 990 mL |
| 10 mL vào 100 mL, hai lần | $\sqrt{2 \times (0{,}2^2 + 0{,}08^2)}$ | 0,30 % | 180 mL |

Cái bình lớn thắng, và cái giá là một lít nước. Hai bước nhỏ về thứ nhì, và chỉ cần chưa đến một phần năm chỗ nước ấy. Cách tệ nhất lại là cách trông đơn giản nhất. Toàn bộ sai số của cách thứ nhất nằm ở pipette 1 mL, và có dùng cái bình tốt nhất thế giới cũng chẳng cứu được.

**Bạn kết luận được gì?** Nhà hoá học nào được chọn thì lấy cái bình lớn, vì phần sai số nhỏ hơn. Nhưng cái bình lớn không phải lúc nào cũng là lựa chọn khôn ngoan. Mỗi mililít đều phải mua, phải cất giữ và phải thải bỏ, và với đa số công việc thì 0,3 phần trăm đã là quá đủ.

## Thay đổi một điều

- Hãy làm bước 4 cho các ống đong làm để xả ra. Giới hạn của chúng là 0,06; 0,10; 0,18; 0,26; 0,40; 0,80; 1,3; 2,5 và 5,0 mL. Những người soạn danh sách đã thêm mấy phần mười milimét cho lớp nước ở lại trên thành? Chúng tôi được khoảng một.
- Danh sách cho phép cổ của bình 100 mL rộng từ 8 đến 12 mm. Giới hạn 0,08 mL cao bao nhiêu trong cái cổ hẹp nhất, và bao nhiêu trong cái cổ rộng nhất? Chúng tôi được 1,6 mm và 0,7 mm. Vậy danh sách khắt khe hơn với bình hay với ống đong?
- Hãy nhìn một ống đong hoặc một cái bình ở trường bạn. Trên đó có con số nào đứng sau dấu ± không? Nó tốt hơn hay kém hơn danh sách?
