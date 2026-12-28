---
title: Mười con số từ một mẻ sữa đông
source: content/E3-food-chemistry/11-preserving/07-ten-numbers-from-a-curd.md
source_hash: dc06d9da
translator: agent:vi-2026-12
reviewed_by: ""
---

Hai đường thẳng, mười con số đo được, một cái thước. Trong bài thực hành này, bạn tự tay lấy $z$ ra khỏi một cái bảng. Một trong hai kết quả của bạn sẽ không khớp với bài báo. Đó là phần thú vị.

::: lab lab:hur-line-of-the-dead (Đường thẳng của những tế bào chết) {kind=data data=curd-survivors}

**Người ta đã làm gì.** Một nhóm ở Honduras và Costa Rica trộn *Salmonella* và *Listeria* vào sữa đông của một loại phô mai tươi, khoảng mười triệu tế bào mỗi gam [@marquezgonzalez2022]. Họ giữ những mẫu nhỏ ở năm nhiệt độ cố định và đếm số tế bào sống sau những thời gian khác nhau. Họ làm như vậy ba lần. Từ mỗi loạt họ lấy độ dốc của đường thẳng, rồi từ độ dốc lấy giá trị $D$.

**Các con số.** Tốc độ là số bậc mười mất đi trong một phút, tính trung bình của ba lần, kèm độ lệch chuẩn. $R^2$ nói các số đếm nằm trên một đường thẳng khớp đến mức nào. Giá trị 1 là khớp hoàn toàn.

| Nhiệt độ | *Salmonella*: tốc độ, 1/phút | $R^2$ | $D$, phút | *Listeria*: tốc độ, 1/phút | $R^2$ | $D$, phút |
| ------ | ------------------ | ------ | ------ | ------------------ | ------ | ------ |
| 48 °C | 0,0109 ± 0,0056 | 0,49 | 91,74 | 0,0104 ± 0,0048 | 0,71 | 96,15 |
| 54 °C | 0,0623 ± 0,0148 | 0,88 | 16,05 | 0,0427 ± 0,0089 | 0,79 | 23,42 |
| 60 °C | 0,2222 ± 0,0327 | 0,92 | 4,50 | 0,1644 ± 0,0215 | 0,94 | 6,08 |
| 65 °C | 0,6182 ± 0,1098 | 0,84 | 1,62 | 0,4314 ± 0,0850 | 0,87 | 2,32 |
| 70 °C | 1,2430 ± 0,1653 | 0,93 | 0,80 | 1,1173 ± 0,1074 | 0,87 | 0,90 |

**Phần việc của bạn.**

1. **Logarit.** Viết $\log_{10} D$ của cả mười giá trị, với hai chữ số sau dấu phẩy.
2. **Vẽ.** Lấy một tờ giấy kẻ ô. Đặt nhiệt độ từ 45 đến 75 °C theo chiều ngang, và $\log_{10} D$ từ −0,5 đến 2,5 theo chiều đứng. Đánh dấu mười điểm, vòng tròn tô kín cho *Salmonella* và vòng tròn để trống cho *Listeria*.
3. **Cái thước.** Kẻ bằng mắt một nét thẳng qua mỗi loạt, sao cho các điểm nằm ở cả hai phía của nó. Đọc xem nét ấy cắt 0 và 1 ở những nhiệt độ nào. Khoảng cách là $z$.
4. **So sánh.** Các tác giả ghi 11,3 °C cho *Listeria*. Bạn được bao nhiêu? Bây giờ lấy ngón tay che điểm ở 48 °C rồi kẻ lại.
5. **Nghi ngờ.** Hãy nhìn các tốc độ ở 48 °C và độ lệch chuẩn của chúng. Giá trị $D$ này chắc đến đâu?
6. **Sữa.** Lấy $z$ của bạn cho *Salmonella*, và đổi 30 phút ở 63 °C thành một thời gian ở 72 °C. So nó với 93 giây của @ex:hur-nine-degrees. Việc chọn $z$ làm thay đổi gì?

*Đây là những phép đo trong một mẻ sữa đông ở một phòng thí nghiệm. Không ai được đun nóng thức ăn theo chúng, hay theo một nét mà bạn đã kẻ.*

:::

## So sánh

Hãy làm xong phần việc của bạn trước. Đây là các con số của chúng tôi.

- **Logarit.** Với *Salmonella* là 1,96; 1,21; 0,65; 0,21 và −0,10. Với *Listeria* là 1,98; 1,37; 0,78; 0,37 và −0,05.
- **Cái thước.** Với cả năm điểm, đường tính bằng máy cho 10,7 °C với *Salmonella* và 10,8 °C với *Listeria*. Một đường kẻ bằng mắt lệch đi 1 °C cũng là thường.
- *Bỏ điểm ở 48 °C* thì các đường bớt dốc. Khi ấy $z$ là 12,1 °C với *Salmonella* và 11,3 °C với *Listeria*.
- **Sữa.** Với $z = 10{,}7$ °C, 30 phút trở thành $30 \times 10^{-9/10{,}7} = \qty{4.3}{min}$. Với $z = 7$ °C đó là 1,55 phút. Từ cùng nửa giờ ấy ta được hai câu trả lời khác nhau gần ba lần.

**Vì sao lại là 11,3?** Đường của chúng tôi qua bốn điểm cho đúng con số của bài báo. Thật dễ nói rằng các tác giả đã bỏ điểm đầu tiên. Làm thế cũng có lí do: ở 48 °C độ lệch chuẩn lớn bằng nửa tốc độ, và các tác giả viết rằng ở đó trong vòng một giờ chẳng có gì chết đi hay mọc thêm. Nhưng bài báo không nói rằng điểm ấy bị bỏ ra. Bảng các giá trị tính từ đường thẳng của chính họ có $D_{60} = \qty{7.19}{min}$, còn đường của chúng tôi qua bốn điểm cho 6,6. Vậy đó chưa phải là toàn bộ câu chuyện. Có thể họ đã dùng từng lần trong ba lần lặp lại, hoặc một kiểu đường khác. Chúng tôi không biết, và chúng tôi để ngỏ.

**Số liệu loại bỏ điều gì.** Ý cho rằng thêm một độ thì lúc nào cũng bớt đi cùng một số phút. Từ 48 đến 54 °C giá trị $D$ giảm 76 phút, còn từ 65 đến 70 °C giảm chưa đến một phút.

**Số liệu không nói được điều gì.** Bất cứ điều gì về một thức ăn khác. Một nhóm làm việc với thịt bò xay thấy rằng ở 57 và 63 °C, *Listeria* chết chậm hơn trong thịt nhiều mỡ so với thịt nạc [@fain1991]. Các điểm của mẻ sữa đông cũng hơi cong. Giữa 48 và 54 °C, độ dốc của *Salmonella* hợp với $z = 8$ °C, còn giữa 65 và 70 °C thì hợp với 16 °C. Nếu chỗ cong ấy có thật thì đường thẳng chỉ là một giá trị trung bình tốt, và dùng nó để đi quá 70 °C sẽ là đoán mò.

Và hãy xem các tác giả đã làm gì với đường thẳng của chính mình. Với một cách xử lí ở 65 °C, họ không lấy $D$ trung bình 2,6 phút từ đường thẳng. Họ lấy cận trên của khoảng không chắc chắn, 4,95 phút, và lấy bảy lần như thế. Rồi họ thử, và trong 25 g sữa đông không tìm thấy tế bào sống nào. Người ta tạo ra một khoảng dư như vậy đó.

Chưa có người nào làm bài thực hành này với chương sách trong tay. Chúng tôi đã tính lại các con số bằng một chương trình.
