---
title: Liên kết như nhau, con số khác hẳn
source: content/I2-coordination-chemistry/11-the-chelate-effect/01-same-bonds-other-number.md
source_hash: 45ab7bbe
translator: agent:vi-2026-12
reviewed_by: ""
---

Hai dung dịch màu tím đứng cạnh nhau. Trong cốc này, nickel có sáu ammonia. Trong cốc kia, nó có ba en. Mắt bạn chỉ thấy màu hơi khác nhau, ngoài ra không thấy gì. Còn bảng số thì thấy chênh nhau chín luỹ thừa của mười.

## Sáu nitơ, hai lần {#sec:che-six-nitrogens}

::: figure fig:che-three-views {fig=i2-11-three-views-violet width=1}
Điều bạn thấy, điều ta nghĩ là có ở đó, và điều ta viết ra. Màu của hai dung dịch là màu vẽ, không phải màu đo.
:::

Hãy nhìn độ dài trước, vì có một câu trả lời hay gặp sẽ đổ ngay ở đây.

::: figure fig:che-lengths {fig=i2-11-same-atoms-same-length width=1}
Khoảng cách từ nickel đến nitơ trong hai tinh thể. Trục bắt đầu ở 200 pm. Sáu ammonia ở 173 K [@cod2010746], ba en ở 293 K [@cod2300357].
:::

"Phức chelate giữ chặt hơn vì liên kết của nó mạnh hơn." Nếu mạnh hơn nhiều thì các liên kết ấy phải ngắn hơn. Thường thì giữa hai loại nguyên tử như nhau, liên kết mạnh hơn cũng là liên kết ngắn hơn. Ở đây hai độ dài chênh nhau 0,6 pm, mà lại theo chiều ngược: trong phức bền hơn, liên kết *dài* hơn một chút xíu.

Điều này không chứng minh rằng các liên kết bằng nhau đến từng kJ/mol. Độ dài chỉ là một cái cân thô cho độ mạnh của liên kết, và sau này ta sẽ thấy nhiệt cũng có điều muốn nói. Nhưng đã thấy hai con số này rồi thì không ai còn đi tìm 700 triệu trong độ dài của một liên kết nữa.

## Hai con số cho ra một {#sec:che-one-from-two}

Bây giờ đến các hằng số. Với nickel(II) trong nước, ở lực ion 0 và 25 °C:

- sáu ammonia: $\log\beta_6 = 8{,}73$ [@phreeqcllnl2026];
- ba en: $\log\beta_3 = 17{,}60$ [@phreeqcminteq2024].

::: figure fig:che-towers {fig=i2-11-two-towers-of-log-beta width=1}
Hai phức chất vẽ thành cầu thang. Các bậc của en là 7,32, 6,18 và 4,10. Với ammonia, tệp miễn phí chỉ có bậc thứ hai và bậc thứ sáu, 5,06 và 8,73.
:::

Ta muốn hằng số của phép đổi, trong đó ba en đến và sáu ammonia đi. Không ai phải đo nó. Nó nằm sẵn trong hai số ta đang có.

::: derivation der:che-gain (Tính phần lợi từ hai hằng số) {lean="none: một dòng đại số với logarit, đã được chương trình của chương kiểm tra"}
Hãy viết hai phức chất như được dựng từ các phần rời:

$$\beta_3 = \frac{[\ce{Ni(en)3}]}{[\ce{Ni}][\ce{en}]^3}, \qquad \beta_6 = \frac{[\ce{Ni(NH3)6}]}{[\ce{Ni}][\ce{NH3}]^6}$$

Chia biểu thức thứ nhất cho biểu thức thứ hai. Nickel tự do biến mất:

$$K = \frac{\beta_3}{\beta_6} = \frac{[\ce{Ni(en)3}]\,[\ce{NH3}]^6}{[\ce{Ni(NH3)6}]\,[\ce{en}]^3}$$

Đó là hằng số của phép đổi. Dùng $\Delta G^\circ = -RT\ln K$:

$$\Delta\Delta G^\circ = -RT\ln 10\,(\log\beta_3 - \log\beta_6)$$

*Điều đã giả định.* Hai hằng số thuộc về cùng một thứ nước: cùng nhiệt độ, cùng lực ion, và cùng cách chọn nồng độ được tính là 1.
:::

::: example ex:che-nickel-gain (Nickel, sáu đấu với ba)
*Câu hỏi.* Với nickel, phần lợi lớn bao nhiêu?

*Theo luỹ thừa của mười.* $17{,}60 - 8{,}73 = 8{,}87$, nên $K = 10^{8{,}87} = 7{,}3 \times 10^8$.

*Theo kJ/mol.* $-5{,}708 \times 8{,}87 = -50{,}6$.

*Nói bằng lời.* Ba vòng cộng lại đáng giá 50,6 kJ/mol, mỗi vòng khoảng 17. Một liên kết hydrogen trong nước cũng đáng giá cỡ ấy.

*Thử lại bằng cách khác.* Tính riêng từng số: $-5{,}708 \times 17{,}60 = -100{,}5$ và $-5{,}708 \times 8{,}734 = -49{,}9$. Hiệu của chúng là −50,6.
:::

::: definition def:che-chelate-effect (Hiệu ứng chelate) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Hiệu ứng chelate** là phần bền thêm của một phức chất có vòng so với phức chất của cùng kim loại ấy với cùng số nguyên tử cho tương tự, nhưng nằm trên những phân tử rời nhau. Nó được cho bằng hiệu của hai giá trị $\log\beta$, hoặc bằng năng lượng Gibbs ứng với hiệu ấy.
:::

Chữ *tương tự* gánh cả một gánh nặng. Nitơ của en có một nguyên tử carbon bên cạnh, còn nitơ của ammonia thì không. Chúng giống nhau, nhưng không phải là một. Ta sẽ quay lại điều này, vì một phần của nhiệt nấp ở đó.

## Có phải chỉ nickel mới thế? {#sec:che-only-nickel}

Một ví dụ đơn lẻ có thể là chuyện lạ. Vậy hãy xem các láng giềng. Với bốn nguyên tử nitơ, tức là bốn ammonia đấu với hai en, vẫn những tệp ấy cho:

| Kim loại | $\log\beta$ với 4 $\ce{NH3}$ | $\log\beta$ với 2 en | Phần lợi theo luỹ thừa của mười | Hệ số |
| --- | --- | --- | --- | --- |
| đồng(II) | 12,4 | 19,6 | 7,2 | 17 triệu |
| kẽm(II) | 8,37 | 10,6 | 2,2 | 170 |
| cadmium(II) | 7,29 | 9,9 | 2,6 | 410 |

(Giá trị của đồng với ammonia được tính từ các bảng nhiệt và năng lượng Gibbs mà cơ quan tiêu chuẩn của Mỹ in năm 1982 [@wagman1982]. Các số còn lại lấy từ hai tệp. Cadmium là chất độc mà cơ thể giữ lại hàng chục năm [@atsdrcadmium2026], nên ở đây nó chỉ là một hàng số, không gì khác.)

Lần nào cũng có phần lợi, và không lần nào giống lần nào. Kẽm là trường hợp lạ. Với bốn ammonia, nó là một hình tứ diện, còn en rất có thể cho nó những láng giềng khác và một hình dạng khác. Vậy hai phức chất khác nhau không chỉ ở mấy cái vòng, và phần lợi nhỏ ở đó cho ta biết rất ít.

::: check chk:che-gain
@fig:che-check-copper có bốn tấm thẻ về đồng. Muốn tính phần lợi thì bạn cần hai thẻ nào, và phần lợi ấy bằng bao nhiêu kJ/mol?
:::

::: figure fig:che-check-copper {fig=i2-11-check-gain-for-copper width=1}
Bốn tấm thẻ ghi hằng số của đồng(II). Hai thẻ thuộc về câu hỏi, một thẻ thuộc về thứ nước khác, và một thẻ thuộc về số tay khác.
:::

## Bảng nào? {#sec:che-which-table}

Ta đã lấy ammonia từ tệp này và en từ tệp kia. Làm thế có được không? Cả hai tệp đều nói các giá trị của mình là ở lực ion 0, nên về nguyên tắc là được. Trên thực tế, bảng nào cũng đã phải chọn trong số các phép đo cũ, và hai bảng có thể chọn khác nhau.

Vậy hãy xem câu trả lời xê dịch bao xa khi ta đổi bảng.

::: figure fig:che-three-tables {fig=i2-11-three-tables-three-numbers width=1}
Phần lợi của nickel theo ba cách chọn. Hàng cuối trộn hai thứ nước khác nhau, và nó là một cái bẫy.
:::

Lấy ammonia từ các bảng năm 1982 thì phần lợi là 8,65. Lấy từ các tệp của chúng ta thì là 8,87. Hàng thứ ba là cách người ta từng hay làm. Các con số của chính Jannik Bjerrum năm 1945 là 18,61 cho ba en và 8,74 cho sáu ammonia [@bjerrum1945]. Trông chúng thật xứng đôi: cùng một người, cùng một cuốn sách. Nhưng en được đo trong nước có 1 mol/L kali chloride, còn ammonia thì trong nước có 2 mol/L một muối ammonium. Hiệu của chúng là 9,87, lớn quá một luỹ thừa của mười, và chính hai thứ nước khác nhau đã gây ra điều đó.

Hiệu của hai hằng số chỉ tốt bằng hằng số kém hơn trong hai số, và chỉ khi cả hai thuộc về cùng một thứ nước. Vì vậy ta sẽ nói "khoảng chín luỹ thừa của mười" và "khoảng 50 kJ/mol", chứ không làm như các chữ số sau dấu phẩy là chắc chắn.

**Nhìn lại.** Bạn có một con số, 8,87, và bạn biết rằng độ dài không giải thích được nó. Còn đại lượng nào của phép đổi mà bạn chưa nhìn đến? Hãy đếm số hạt ở hai bên mũi tên trước khi lật trang.
