---
title: Đếm những gì được tự do
source: content/I2-coordination-chemistry/11-the-chelate-effect/02-count-what-goes-free.md
source_hash: 7fa904f6
translator: agent:vi-2026-12
reviewed_by: ""
---

Một ion nickel mang sáu ammonia, và ba en. Đó là bốn hạt. Một ion nickel mang ba en, và sáu ammonia. Đó là bảy.

## Bên trái bốn, bên phải bảy {#sec:che-four-seven}

::: figure fig:che-count {fig=i2-11-count-before-and-after width=1}
Phép đổi, vẽ bằng các hạt. Ba phân tử đến, mỗi phân tử có hai tay, và sáu phân tử một tay được thả ra.
:::

Trước phép đổi có ba phân tử bơi tự do, sau phép đổi có sáu. (Ion nickel cũng bơi, ở cả hai bên.) Hạt nào tự do thì có cả cái cốc cho riêng mình. Hạt nào bị giữ thì chỉ có một chỗ.

::: figure fig:che-box {fig=i2-11-box-with-free-particles width=1}
Vẫn phép đếm ấy, trong một cái hộp có nước. Chỉ những hạt tham gia mới được tô màu. Cái hộp là hình vẽ. Trong cốc thật, ứng với mỗi hạt ấy có nhiều phân tử nước hơn hẳn.
:::

Bên phải nhiều hơn ba hạt. Đặt bảy thứ vào một cái cốc thì có nhiều cách hơn là đặt bốn thứ, và ta thường gặp tự nhiên ở trạng thái có nhiều cách hơn (@sec:why-gibbs-energy). Đó là câu trả lời ngắn nổi tiếng: *hiệu ứng chelate là hiệu ứng của entropy.*

::: law law:che-count-the-free (Đếm những gì được tự do) {lean="none: một quy tắc về các thí nghiệm, có ngoại lệ, không phải mệnh đề toán học"}
Khi các liên kết trước và sau phản ứng giống nhau, bên có nhiều hạt tự do hơn sẽ được lợi. Hãy đếm mọi hạt tự do, kể cả nước. Quy tắc này cho biết phản ứng bị đẩy về phía nào. Nó không cho biết đẩy mạnh bao nhiêu, và cũng không cho biết các liên kết có giống nhau thật hay không.
:::

Kể cả nước: đó là chỗ người ta hay quên. Cả hai phức chất đều hình thành trong nước, từ ion có sáu phân tử nước vây quanh:

| | Số hạt tự do lúc trước | Số hạt tự do lúc sau | Tăng thêm |
| --- | --- | --- | --- |
| nickel với 6 $\ce{NH3}$ | 1 ion + 6 $\ce{NH3}$ = 7 | 1 ion + 6 $\ce{H2O}$ = 7 | 0 |
| nickel với 3 en | 1 ion + 3 en = 4 | 1 ion + 6 $\ce{H2O}$ = 7 | 3 |

Xét về số hạt, sáu ammonia chẳng được lợi gì. Ba en thì thả ra nhiều hơn ba hạt so với số hạt chúng buộc lại.

## Hãy đo {#sec:che-heat-or-freedom}

Đếm thì dễ. Nhưng có đúng không? Năng lượng Gibbs có hai phần, và một phần thì tay ta cảm thấy được: nhiệt. Nếu tự do làm hết mọi việc thì phép đổi phải không toả ra chút nhiệt nào.

::: example ex:che-heat-and-freedom (Nhiệt và tự do ở nickel)
*Câu hỏi.* 50,6 kJ/mol chia ra thế nào?

*Nhiệt.* Sáu ammonia gắn vào nickel thì toả 88,0 kJ/mol [@phreeqcllnl2026]. Ba en thì toả 117,2 kJ/mol [@phreeqcminteq2024].

<!-- chb:allow N007 the two heats are those of the two tables cited in the paragraph above -->
*Phép đổi.* $\Delta\Delta H^\circ = -117{,}2 - (-88{,}0) = -29{,}2$ kJ/mol. Nó toả nhiệt.

<!-- chb:allow N007 the heat is the difference of the two cited heats above, and 50.6 is computed in this chapter from the cited constants -->
*Phần còn lại.* $-T\Delta\Delta S^\circ = -50{,}6 - (-29{,}2) = -21{,}4$ kJ/mol.

*Một bảng khác.* Hãy lấy hằng số và nhiệt của ion mang ammonia từ các bảng năm 1982. Khi ấy toàn bộ là −49,4 kJ/mol, và hai phần là −22,8 và −26,6 [@wagman1982].

*Trả lời.* Nhiệt góp từ 23 đến 29 kJ/mol, tự do góp từ 21 đến 27. Với nickel, mỗi bên được khoảng một nửa.
:::

::: figure fig:che-heat-and-freedom {fig=i2-11-heat-and-freedom-of-the-gain width=1}
Phần lợi của năm phép đổi, chia thành nhiệt và tự do. Thanh sang phải thì giúp phức chelate, thanh sang trái thì chống lại nó. Mọi giá trị ứng với lực ion 0 và 25 °C, tính từ các bảng.
:::

Vậy là cái cốc *ấm lên*. Hãy xem lại lời dự đoán của bạn. Nếu bạn viết "vẫn như cũ, vì đây là entropy" thì bạn đã viết đúng điều nhiều cuốn sách in ra. Với nickel, câu trả lời ngắn chỉ đúng một nửa.

Bây giờ đến trường hợp công bằng nhất mà ta có. Nitơ của en có một nguyên tử carbon bên cạnh. Vậy đừng so en với ammonia, mà hãy so với methylamine, $\ce{CH3NH2}$, vì nitơ của nó cũng có một nguyên tử carbon. Với cadmium, cùng một tệp có cả hai chất.

::: example ex:che-cadmium (Cadmium, với một đối thủ công bằng hơn)
*Câu hỏi.* Bốn methylamine đấu với hai en ở cadmium(II): phần lợi là bao nhiêu, và gồm những gì?

*Các hằng số.* $\log\beta_4 = 6{,}55$ và $\log\beta_2 = 9{,}90$. Phần lợi là 3,35 luỹ thừa của mười, $-5{,}708 \times 3{,}35 = -19{,}1$ kJ/mol [@phreeqcminteq2024].

*Nhiệt.* −58,6 và −55,6 kJ/mol. Phép đổi *thu vào* 3,0 kJ/mol.

*Phần còn lại.* $-19{,}1 - 3{,}0 = -22{,}1$ kJ/mol dành cho tự do.

*Trả lời.* Toàn bộ phần lợi là tự do, và tự do còn phải trả thêm một ít nhiệt.
:::

Trên trang này, cadmium chỉ là những con số. Nó là chất độc: lượng cơ thể đã hấp thu thì sau 20 đến 30 năm vẫn còn lại một nửa [@atsdrcadmium2026]. Ngoài các con số, ở đây nó không có việc gì khác.

Hãy đặt hai ví dụ cạnh nhau. Khi đối thủ giống en hơn, nhiệt mất đi mà tự do ở lại. Vậy một phần nhiệt trong cuộc so với ammonia chẳng liên quan gì đến vòng. Nó đến từ việc ta so hai loại nitơ khác nhau.

::: figure fig:che-where-heat {fig=i2-11-where-the-heat-comes-from width=1}
Ba nơi mà nhiệt có thể từ đó đến, cùng với điều ta biết về mỗi nơi. Chỉ dòng đầu có con số đứng sau.
:::

Và hãy nhìn các thanh một lần nữa. Tự do giúp ở mọi hàng, từ 8 đến 28 kJ/mol. Nhiệt thì đi cả hai chiều: nó giúp nickel, đồng và cadmium khi so với ammonia, và nó chống lại kẽm. Nếu phải nói trong một câu thì hãy nói thế này: *tự do lúc nào cũng có mặt, còn nhiệt mới là thứ thay đổi theo từng trường hợp.*

::: figure fig:che-error-bonds {fig=i2-11-error-stronger-bonds width=1}
Một câu người ta hay viết, và phép đo nói gì về câu ấy.
:::

## Một chữ dễ làm lạc hướng {#sec:che-not-disorder}

Bạn sẽ đọc thấy rằng entropy là "sự hỗn độn", và hiệu ứng chelate do nó mà ra. Rồi có người hỏi vì sao một phức chất có ba vòng gọn gàng lại *hỗn độn* hơn một phức chất có sáu ammonia rời rạc. Không có câu trả lời nào hay, vì sự thật không phải vậy. Bản thân phức chất ấy cứng hơn. Thứ tăng lên là số cách của mọi hạt gộp lại, và phần lớn các cách mới thuộc về những phân tử ammonia giờ đã có cả cái cốc.

Vậy đừng nhìn phức chất. Hãy nhìn những gì đã rời khỏi nó.

::: check chk:che-count
@fig:che-check-count có một ion calcium với sáu phân tử nước, và một EDTA. Trước có bao nhiêu hạt tự do, sau có bao nhiêu? Chênh nhau mấy hạt? (Thật ra calcium không có số phân tử nước cố định. Hãy lấy sáu, như trong hình.)
:::

::: figure fig:che-check-count {fig=i2-11-check-count-the-free width=1}
Trước: một ion với sáu phân tử nước, và một EDTA. Sau: một phức chất. Ở bên phải, các phân tử nước đã bị bỏ ra, và bạn hãy đặt chúng vào.
:::

**Nhìn lại.** Thêm ba hạt tự do thì có một lực đẩy, và với nickel lực đẩy ấy là từ 21 đến 27 kJ/mol. Có cách nào đoán trước độ lớn của nó không? Muốn vậy, ta phải hỏi "tự do" là tự do đến đâu, và đó là câu hỏi về bàn tay thứ hai.
