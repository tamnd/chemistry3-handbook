---
title: Hiệu ứng chelate
source: content/I2-coordination-chemistry/11-the-chelate-effect/index.md
source_hash: df740fa3
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:che-opening {fig=i2-11-opening-two-nickel-ions width=1 interactive=opening-two-nickel-ions}
Hai ion nickel(II). Trái: sáu phân tử ammonia, mỗi phân tử đặt một tay lên kim loại. Phải: ba phân tử ethane-1,2-diamine, mỗi phân tử có hai tay. Khoảng cách từ nickel đến nitơ được đo trong tinh thể. Ion bên trái vẽ thành hình bát diện lí tưởng với khoảng cách đo được, ion bên phải vẽ theo vị trí đo được của mọi nguyên tử.
:::

Hãy đặt ngón tay lên ion nickel bên trái và đếm: sáu nguyên tử nitơ. Rồi đến ion bên phải: cũng sáu nguyên tử nitơ. Khoảng cách là 212,6 pm ở bên trái [@cod2010746] và 213,2 pm ở bên phải [@cod2300357]. Chúng chênh nhau nửa picômét, mà các tinh thể đo ở nhiệt độ khác nhau cũng đã chênh nhau chừng ấy.

Vậy đây là những liên kết giống nhau, hoặc gần như giống nhau. Cùng một kim loại, cùng loại nguyên tử ở đầu mỗi tay, cùng số tay, cùng độ dài.

Bây giờ cho cả hai loại phân tử vào cùng một chỗ nước, và để chúng giành nhau nickel:

$$\ce{[Ni(NH3)6]^2+ + 3 en <=> [Ni(en)3]^2+ + 6 NH3}$$

Ở đây *en* là tên viết tắt của ethane-1,2-diamine, $\ce{H2N-CH2-CH2-NH2}$: hai tay giống như ammonia, nối với nhau bằng một mạch ngắn. Nếu chỉ có liên kết là đáng kể thì cuộc giành nhau này ngang sức, và hằng số sẽ ở đâu đó gần 1. Thật ra nó vào khoảng 700 triệu.

*Liên kết giống nhau, vậy hệ số 700 triệu ở đâu ra?*

Gerold Schwarzenbach ở Zurich đã hỏi câu này năm 1952, trong một bài báo có nhan đề ngắn gọn "Der Chelateffekt" [@schwarzenbach1952]. Chữ *chelate* thì cũ hơn. Morgan và Drew lấy nó từ cái càng của con tôm hùm, vào năm 1920 [@wikipediachelation2026]. Từ đó sách giáo khoa nào cũng có câu trả lời, thường chỉ dài một dòng. Ta sẽ thấy rằng dòng quen thuộc ấy đúng một nửa với nickel và đúng gần hết với cadmium, và bạn có thể tự tìm ra trường hợp nào là trường hợp nào, chỉ với một cái bảng và một cây bút chì.

Trong chương này bạn không pha gì cả. Các con số lấy từ những bảng đọc được miễn phí. Hai cái chai đứng sau các con số ấy thì không hiền: dung dịch ammonia đặc làm bỏng da và mắt, ethane-1,2-diamine cũng vậy, và nó còn có thể gây dị ứng da và đường thở. Các muối tan của nickel có thể gây dị ứng và có thể gây ung thư [@pubchem2026]. Danh sách ở @sec:che-hazards.

## Mục tiêu

Học xong chương này, bạn có thể:

- từ hai hằng số tính ra một cái vòng đáng giá bao nhiêu, theo luỹ thừa của mười và theo kJ/mol;
- chia phần lợi ấy thành nhiệt và tự do, và nói được phần nào chắc chắn, phần nào tuỳ thuộc vào một lựa chọn;
- giải thích hiệu ứng này cho một người chưa từng nghe chữ entropy, bằng một tay đang nắm và một tay buộc ở đầu sợi dây ngắn;
- nói được vì sao mạch nối không nên dài quá;
- đếm những gì được tự do khi EDTA khép lại quanh một kim loại;
- phân biệt hiệu ứng chelate với hiệu ứng của một cái vòng đã khép từ trước khi kim loại đến.

## Bạn đã sẵn sàng chưa?

Bạn cần bốn thứ.

*Hằng số bền tổng cộng.* $\beta_6$ thuộc về $\ce{M + 6 L <=> ML6}$, còn $\beta_3$ thuộc về $\ce{M + 3 L <=> ML3}$ (@def:stb-beta). Mỗi hằng số thuộc về một lực ion (@law:stb-name-the-ionic-strength). Trong chương này, chỗ nào không nói gì khác thì lực ion bằng 0, và nhiệt độ là 25 °C.

*Năng lượng Gibbs.* $\Delta G^\circ = -RT\ln K = \Delta H^\circ - T\Delta S^\circ$ (@der:far-k-gibbs, @der:why-gibbs). Ở 25 °C, mỗi luỹ thừa của mười trong $K$ đáng giá 5,71 kJ/mol.

*Entropy.* Nó đếm xem một thứ có thể ở theo bao nhiêu cách (@sec:why-gibbs-energy). Một phân tử được đi khắp cốc có nhiều cách hơn hẳn một phân tử bị buộc vào một chỗ.

*Dung lượng phối trí.* Số nguyên tử cho mà một phối tử dùng để giữ một kim loại (@def:lig-denticity). Với en là hai, với EDTA là nhiều nhất sáu.

1. $\log K$ của một phản ứng tăng thêm 3. Ở 25 °C, $\Delta G^\circ$ giảm bao nhiêu kJ/mol?
2. Trong nước, một ion nickel giữ sáu phân tử nước. Khi ba en đến thay thì mấy phân tử nước ra đi?
3. Một phản ứng toả nhiệt 30 kJ/mol, và $\Delta G^\circ$ là −50 kJ/mol. $T\Delta S^\circ$ bằng bao nhiêu?
4. Cái vòng mà en làm với một kim loại có bao nhiêu nguyên tử, tính cả kim loại?

Các câu trả lời là: 17,1; sáu; +20 kJ/mol; năm.

## Dự đoán

Ba en đẩy sáu phân tử ammonia ra khỏi một ion nickel.

- Hãy đếm số hạt tự do trước và sau. Bên nào nhiều hơn?
- Trong trí tưởng tượng, hãy trộn hai dung dịch trong một cái cốc rồi cầm cốc lên. Nó ấm lên, vẫn như cũ, hay lạnh đi?
- Theo bạn, trong con số 700 triệu, phần lớn hơn là do đâu: nhiệt, hay số hạt được tự do?

Hãy viết ra ba câu trả lời của bạn. Các câu trả lời đo được nằm ở @sec:che-heat-or-freedom.
