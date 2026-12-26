---
title: Ba cái vòng đáng giá bao nhiêu
source: content/I2-coordination-chemistry/11-the-chelate-effect/08-what-three-rings-are-worth.md
source_hash: 8d25e60c
translator: agent:vi-2026-12
reviewed_by: ""
---

Trước mặt bạn là sáu dòng của một cái bảng. Hai dòng trong đó cho ra hiệu ứng chelate của nickel, và hai dòng khác cho ra một con số trông cũng đẹp như thế mà lại sai. Bạn hãy phân định đâu là đâu.

## Câu hỏi {#sec:che-worth-question}

*Ba cái vòng trên nickel đáng giá bao nhiêu, được trả bằng gì, và con số ấy chắc đến đâu?*

Hãy viết một dự đoán. Phần lợi tính bằng kJ/mol vào khoảng ______. Phần lớn hơn của nó là nhiệt / tự do (gạch bỏ một chữ).

::: lab lab:che-fifty-kilojoules (Ba cái vòng đáng giá bao nhiêu) {kind=data data=chelate-constants}

Bài này mất chừng 45 phút. Bạn cần giấy, bút chì và thước kẻ. Có máy tính bỏ túi thì đỡ mất công. **Chưa có người nào làm thử.** Không phải pha gì cả: các dòng là những con số trên giấy.

| Dòng | Phức chất | $\log\beta$ | $\Delta H^\circ$, kJ/mol | Nước | Lấy từ |
| --- | --- | --- | --- | --- | --- |
| A | $\ce{[Ni(NH3)6]^2+}$ | 8,73 | −88,0 | không có ion khác, 25 °C | [@phreeqcllnl2026] |
| B | $\ce{[Ni(NH3)6]^2+}$ | 8,95 | −94,4 | không có ion khác, 25 °C | [@wagman1982] |
| C | $\ce{[Ni(NH3)6]^2+}$ | 8,74 | không có | 2 mol/L một muối ammonium, 30 °C | [@bjerrum1945] |
| D | $\ce{[Ni(en)3]^2+}$ | 17,60 | −117,2 | không có ion khác, 25 °C | [@phreeqcminteq2024] |
| E | $\ce{[Ni(en)3]^2+}$ | 18,61 | không có | 1 mol/L kali chloride, 30 °C | [@bjerrum1945] |
| F | $\ce{[Ni(NH3)2]^2+}$ | 5,06 | −29,8 | không có ion khác, 25 °C | [@phreeqcllnl2026] |

Ở 25 °C, một luỹ thừa của mười đáng giá 5,71 kJ/mol.

**Bước 1.** Muốn tính phép đổi sáu ammonia lấy ba en thì được ghép những dòng nào với nhau? Viết ra mọi cặp được phép, và gạch bỏ những cặp trộn hai thứ nước.

**Bước 2.** Với mỗi cặp được phép, tính phần lợi theo luỹ thừa của mười và theo kJ/mol.

**Bước 3.** Với mỗi cặp được phép, tính phần của nhiệt, rồi từ đó tính phần của tự do.

::: figure fig:che-sheet {fig=i2-11-sheet-fifty width=1}
Tờ làm bài cho Bước 2 đến Bước 4. Mỗi cặp một dòng, và một thang trống để vẽ các thanh.
:::

**Bước 4.** Với mỗi cặp, vẽ hai thanh lên thang, nhiệt và tự do, thanh này nối tiếp thanh kia.

**Bước 5.** Bây giờ hãy làm điều không nên làm: lấy C với E. Phần lợi thay đổi bao nhiêu? Thứ nước nào trong hai thứ có thể đã gây ra điều đó?

**Bước 6.** Hãy đếm lại một lần nữa, lấy 55,5 mol/L làm nồng độ được tính là 1. Vì có thêm ba hạt, hãy cộng 29,9 kJ/mol vào mỗi phần lợi và để nguyên nhiệt. Thanh nào của bạn đã sang phía bên kia?

**Bước 7.** Dòng F có việc gì ở đây? Với phép đổi thì nó vô dụng. Cùng với $\log K_1 = 7{,}32$ của en, nó trả lời được câu hỏi nào?

Xong rồi hãy đọc tiếp @sec:che-worth-compare.

:::

## So lại {#sec:che-worth-compare}

*Các cặp.* A với D, và B với D. C và E đều do một người cẩn thận đo, đều nằm trong một cuốn sách, vậy mà chúng thuộc về hai thứ nước khác nhau.

| Cặp | Luỹ thừa của mười | $\Delta\Delta G^\circ$ | Nhiệt | Tự do |
| --- | --- | --- | --- | --- |
| A và D | 8,87 | −50,6 | −29,2 | −21,4 |
| B và D | 8,65 | −49,4 | −22,8 | −26,6 |
| C và E | 9,87 | −56 | không biết | không biết |

*Chắc đến đâu?* Giữa hai cặp được phép, phần lợi xê dịch một kJ/mol. Hai phần của nó thì xê dịch sáu. Chuyện này hay gặp: hai bảng khớp nhau tốt ở hằng số và khớp kém hơn ở nhiệt. Vậy "khoảng 50 kJ/mol" là chắc, và "mỗi bên chừng một nửa" cũng chắc. "Nhiệt là phần lớn hơn" thì *không* chắc, vì cặp thứ hai nói ngược lại.

*Cặp bị trộn.* Nó lớn quá một luỹ thừa của mười, tức 6 kJ/mol. Muối tan trong nước làm cả hai hằng số xê dịch, và hai phức chất xê dịch không như nhau. Nhiệt độ cũng khác, nhưng ở đây đó là chuyện nhỏ. Chỉ nhìn các con số thì bạn không thấy được lỗi. Bạn chỉ thấy nó trong cột "Nước".

*Lựa chọn kia.* Với 55,5 mol/L, các phần lợi là −20,7 và −19,5 kJ/mol. Nhiệt vẫn như trước. Tự do bây giờ là +8,4 và +3,3, nên thanh của nó nằm ở phía bên kia. Hoá học không thay đổi. Vì vậy một câu như "hiệu ứng chelate là entropy" cần có đơn vị đứng bên cạnh.

*Dòng F.* Nó thuộc về vòng đầu tiên, và chỉ vòng ấy: $7{,}32 - 5{,}06 = 2{,}26$, một nồng độ hiệu dụng 182 mol/L (@ex:che-first-arm).

## Thay đổi một điều {#sec:che-worth-change}

Thư mục số liệu của chương này có 176 hằng số cho mười hai ion kim loại, mỗi số đều ghi tệp và nguồn cũ hơn của nó. Hãy chọn một kim loại khác và làm Bước 1 đến Bước 4 cho nó. Trước khi bắt đầu, hãy xem bảng có cho nhiệt ở cả hai dòng không. Nếu không dòng nào có thì bạn chỉ có phần lợi, không hơn, và đó cũng là một kết quả trung thực.

**Bạn kết luận được gì?** Rằng ở 1 mol/L, ba cái vòng trên nickel đáng giá khoảng 50 kJ/mol, gồm nhiệt và tự do lớn gần bằng nhau. Điều bạn không kết luận được là kim loại kế tiếp cũng làm như thế. Kẽm và cadmium có mặt trong @fig:che-heat-and-freedom để nhắc bạn điều đó.
