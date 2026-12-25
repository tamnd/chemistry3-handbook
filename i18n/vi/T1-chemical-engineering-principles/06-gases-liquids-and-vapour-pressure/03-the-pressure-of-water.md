---
title: Áp suất của nước
source: content/T1-chemical-engineering-principles/06-gases-liquids-and-vapour-pressure/03-the-pressure-of-water.md
source_hash: e323d692
translator: agent:vi-2026-12
reviewed_by: ""
---

Lấy một cái bình kín có ít nước, ngoài ra không có gì khác, cả không khí cũng không. Kim áp kế gắn trên bình đi lên rồi dừng lại. Ở 25 °C nó dừng ở 3,17 kPa. Lấy bình to gấp đôi, hoặc cho vào gấp đôi nước: kim vẫn dừng ở chỗ ấy. Làm bình ấm lên 35 °C thì nó lên đến 5,63 kPa.

## Một bảng, mỗi nhiệt độ một hàng {#sec:vap-pressure-table}

Đó là *áp suất hơi* của nước, $p^*$. Tập P3 có cả một chương nói về nguyên nhân (@fig:ice-vapour-line). Với kĩ sư, trước hết nó là một cái bảng. Bảng ghi hai thoả thuận giữa nước và hơi của nó: ở nhiệt độ này thì áp suất này, và ở áp suất này thì nhiệt độ này.

| Nhiệt độ, °C | $p^*$, kPa | Nhiệt độ, °C | $p^*$, kPa |
| ---: | ---: | ---: | ---: |
| 0 | 0,61 | 40 | 7,38 |
| 5 | 0,87 | 50 | 12,35 |
| 10 | 1,23 | 60 | 19,95 |
| 15 | 1,71 | 70 | 31,20 |
| 20 | 2,34 | 80 | 47,41 |
| 25 | 3,17 | 90 | 70,18 |
| 30 | 4,25 | 100 | 101,4 |
| 35 | 5,63 | 120 | 198,7 |

::: figure fig:vap-vapour-pressure-of-water {fig=t1-06-vapour-pressure-of-water width=1}
Các con số trong bảng vẽ thành đường. Từ 20 °C trở đi, cứ khoảng mười hai độ thì tăng gấp đôi. Tính bằng các công thức của hiệp hội quốc tế về nước và hơi nước [@iapws2012], vốn được chỉnh cho khớp với số đo.
:::

Đường trong @fig:vap-vapour-pressure-of-water thoải ở bên trái và dốc ở bên phải. Đừng tưởng tượng một đường thẳng nối hai điểm xa nhau. Từ 20 lên 32 °C, áp suất tăng gấp đôi, và từ 32 lên 44 °C nó lại tăng gần gấp đôi nữa. Vậy mười độ trong một ngày hè đáng giá nhiều nước hơn hẳn mười độ trong mùa đông. Nửa chương này là hệ quả của chỗ cong ấy.

## Tra theo cả hai chiều {#sec:vap-read-both-ways}

*Từ trái sang phải:* ở 30 °C là bao nhiêu? Bạn thấy 4,25 kPa. *Từ phải sang trái:* hơi có 1,90 kPa. Ở nhiệt độ nào thì bảng ghi áp suất ấy? Nó nằm giữa 15 °C với 1,71 và 20 °C với 2,34. Khoảng này rộng 0,63 kPa, và bạn cần đi 0,19, tức là một phần ba. Vậy bạn ước lượng $15 + 5 \times 0{,}19/0{,}63 = 16{,}5$ °C. Giá trị đúng là 16,7.

Vì sao ước lượng thấp quá? Đường này cong, và nó võng xuống *bên dưới* đoạn thẳng nối hai điểm của nó. Với những điểm cách nhau năm độ, bạn chỉ lệch nhiều nhất 0,2 độ, và với một cái cốc thì thế là đủ. Bảng ở @sec:vap-lab-glass có một hàng cho mỗi độ.

## Nước không cần đến không khí {#sec:vap-no-air-needed}

Bây giờ cho cả không khí vào bình, nhiều như trong phòng. Lúc này có bao nhiêu hơi nước?

Có thể bạn nghĩ là ít hơn, vì không khí cản đường. Hoặc bạn nghĩ là nhiều hơn, vì không khí "hút" nước. Cả hai đều không đúng.

::: figure fig:vap-water-does-not-need-the-air {fig=t1-06-water-does-not-need-the-air width=1}
Hai bình ở 25 °C, đóng kín đã lâu. Bên trái: nước và hơi của nó. Bên phải: nước, hơi nước và không khí. Hãy đếm các phân tử nước ở phía trên mặt nước: bên này mười, bên kia cũng mười.
:::

Trong @fig:vap-water-does-not-need-the-air, hai bình có cùng số phân tử nước ở phía trên chất lỏng. Chất khí gần như là khoảng trống. Ở 1 bar, bản thân các phân tử chỉ chiếm khoảng một phần nghìn chỗ. Phân tử nước nào bứt khỏi chất lỏng cũng tìm được chỗ, dù có không khí hay không. Không khí làm chậm *đường đi*: có không khí thì phải lâu hơn nhiều hơi nước mới lan ra khắp nơi. Nó không làm thay đổi *kết cục*.

Vậy trong một hỗn hợp, nước cư xử như thể nó ở đó một mình. Nó có phần áp suất của riêng nó, $p_\mathrm{w}$, còn không khí có phần kia, $p - p_\mathrm{w}$. Chừng nào còn một bề mặt để hơi ngưng tụ, phần của nước không bao giờ ở lâu trên mức $p^*$ của bảng được.

::: remark rem:vap-no-sponge
**Không khí là bạn đồng hành, không phải miếng bọt biển.** Người ta hay nói không khí ấm "chứa được nhiều nước hơn" không khí lạnh. Câu ấy cho con số đúng với lí do sai. Khoảng trống phía trên mặt nước cũng sẽ chứa chừng ấy. Điều quyết định là *nhiệt độ*: phân tử nước ấm bứt khỏi chất lỏng thường xuyên hơn. Hãy nói "ở 30 °C có thể có nhiều hơi nước hơn", thế là chắc chắn đúng.
:::

## Sôi là một chỗ cắt nhau {#sec:vap-boiling}

Khi bạn đun nước trong nồi hở, áp suất hơi của nước đi lên theo đường cong. Lúc đầu hơi chỉ rời đi từ mặt nước. Đến một nhiệt độ thì $p^*$ lớn bằng áp suất của không khí đè lên nước. Từ lúc này, một bọt hơi nằm trong nước đẩy được nước ra và lớn lên. Đó là sự sôi (@sec:ice-boiling).

Vậy câu hỏi "bao giờ thì nước sôi?" có một câu đi kèm: "dưới áp suất nào?" Bạn trả lời bằng cách tra bảng từ phải sang trái (@fig:vap-boiling-is-a-crossing).

::: figure fig:vap-boiling-is-a-crossing {fig=t1-06-boiling-is-a-crossing width=1}
Ba áp suất và một đường cong. Chỗ áp suất đè lên nước cắt đường cong là chỗ nước sôi: trên núi cao, ở ngang mực nước biển, và trong nồi áp suất có van hoạt động tốt. Không ai mở nồi áp suất khi nó còn nóng.
:::

::: example ex:vap-mountain (Pha trà ở độ cao 3000 mét)
*Câu hỏi.* Trên một ngọn núi cao khoảng 3000 m, khí áp kế chỉ 70 kPa. Ở đó nước sôi ở nhiệt độ nào?

*Tra từ phải sang trái.* Trong bảng, 70,18 kPa ứng với 90 °C. Vậy nước sôi ở 90 °C, sớm hơn 10 độ so với ở ngang mực nước biển.

*Nhìn lại.* Vặn lửa to hơn cũng không ích gì. Khi nước đang sôi, nhiệt độ của nó nằm ở chỗ áp suất quy định, và thêm nhiệt chỉ làm ra thêm hơi. Trên ấy trà pha bị nhạt, còn đậu phải ninh lâu hơn nhiều. 70 kPa là số tròn của chúng tôi cho độ cao này. Câu hỏi tiếp theo là có dùng ngược mẹo này được không. Dưới 199 kPa, trong một cái nồi có van, nước sôi ở 120 °C.
:::

::: figure fig:vap-three-pots {fig=t1-06-three-pots width=1}
Vẫn thứ nước ấy dưới ba áp suất. Cả ba nồi đều sôi, mỗi nồi ở một nhiệt độ khác.
:::

Các nhà máy dùng chỗ cắt này theo cả hai chiều. Trong dãy nồi kín của Rillieux ở Chương 1, nồi sau có áp suất thấp hơn nồi trước một chút, nên hơi nước của nồi trước đun sôi được nồi sau. Có nhà máy lại nén nước, để nó vẫn là chất lỏng ở nhiệt độ cao hơn 100 °C nhiều. Lần nào cũng thế, người ta chọn một áp suất để có một nhiệt độ.

::: figure fig:vap-check-read-the-line {fig=t1-06-check-read-the-line width=1}
Cho các câu hỏi dưới đây. Một đoạn của đường cong, phóng to để đọc được.
:::

::: check chk:vap-pressure-of-water
1. Hãy đọc trên @fig:vap-check-read-the-line: áp suất hơi ở 28 °C là bao nhiêu? Ở nhiệt độ nào nó là 3,0 kPa?
2. Một bình kín có nước, hơi nước và không khí ở 20 °C, và áp kế của nó chỉ áp suất toàn phần, 103,3 kPa. Bao nhiêu trong số đó là của nước, bao nhiêu là của không khí?
3. Có người hút khí ra khỏi một bình đựng nước 20 °C cho đến khi nước sôi. Lúc ấy áp kế chỉ bao nhiêu?
4. Một bình có 1 mL nước ở 25 °C, bình thứ hai to bằng thế có 100 mL. Trong cả hai vẫn còn nước lỏng. Áp suất hơi ở bình nào lớn hơn?
:::
