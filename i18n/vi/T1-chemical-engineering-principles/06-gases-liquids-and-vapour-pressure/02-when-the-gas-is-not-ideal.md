---
title: Khi chất khí không lí tưởng
source: content/T1-chemical-engineering-principles/06-gases-liquids-and-vapour-pressure/02-when-the-gas-is-not-ideal.md
source_hash: aff1b513
translator: agent:vi-2026-12
reviewed_by: ""
---

Một bình thép 50 L đứng trên cân. Bình chứa methane, nạp đến áp suất 100 bar, ở 25 °C. Định luật của mục trước nói rằng 3,24 kg khí đã vào bình. Cái cân sẽ chỉ 3,80 kg. Dư ra hơn nửa kilôgam, mà phép tính không có lỗi nào.

::: example ex:vap-cylinder (Nhiều khí hơn định luật cho phép)
*Câu hỏi.* Trong 50 L ở 25 °C và 100 bar có bao nhiêu methane? Đây là áp suất toàn phần. Bạn chỉ làm phép tính này trên giấy. Nạp khí vào bình như thế là việc của người đã được đào tạo, ở một trạm xây riêng cho việc đó.

*Với định luật đơn giản:*
$$ n = \frac{pV}{RT} = \frac{\qty{1.00e7}{Pa} \times \qty{0.0500}{m^3}}{\qty{8.314}{} \times \qty{298.15}{}} = \qty{202}{mol}, \qquad 202 \times \qty{16.04}{g/mol} = \qty{3.24}{kg} . $$

*Với số đo thật:* các bảng số liệu nói rằng ở áp suất và nhiệt độ này, methane chỉ chiếm 0,852 thể tích mà định luật đơn giản cho [@nistgasesz2026]. Vậy cùng cái bình ấy chứa được nhiều hơn:
$$ n = \frac{202}{\qty{0.852}{}} = \qty{237}{mol}, \qquad 237 \times \qty{16.04}{g/mol} = \qty{3.80}{kg} . $$

*Nhìn lại.* Ở đây định luật sai 17 phần trăm. Với một cái lốp xẹp thì bạn không nhận ra. Với người mua khí theo cân và bán khí theo máy đo thể tích, đó là toàn bộ tiền lãi.
:::

## Con số sửa lại định luật {#sec:vap-meet-z}

Con số 0,852 có tên và có chữ cái riêng. Nó là *hệ số nén* $Z$, và nó cho biết khí thật cần bao nhiêu phần của thể tích lí tưởng. $Z = 1$ là một chất khí vâng lời. $Z = 0{,}85$ là một chất khí nhỏ hơn mức phải có 15 phần trăm, và $Z = 1{,}10$ là một chất khí lớn hơn 10 phần trăm.

Lấy số ấy ở đâu? Từ các phép đo. Người ta đã cân chất khí ở nhiều áp suất, và kết quả được giữ trong các bảng. @fig:vap-compression-factor cho ba chất khí ở 25 °C.

::: figure fig:vap-compression-factor {fig=t1-06-compression-factor width=1}
Hệ số $Z$ của ba chất khí ở 25 °C, lấy từ các bảng của NIST, dựa trên số đo [@nistgasesz2026]. Đường màu xám là khí lí tưởng. Ở 1 bar, cả ba đều bắt đầu trên đường ấy.
:::

| Áp suất toàn phần, bar | Methane | Nitơ | Hydrogen |
| ---: | ---: | ---: | ---: |
| 1 | 0,998 | 1,000 | 1,001 |
| 10 | 0,983 | 0,998 | 1,006 |
| 50 | 0,918 | 0,996 | 1,030 |
| 100 | 0,852 | 1,004 | 1,060 |
| 200 | 0,824 | 1,056 | 1,123 |
| 300 | 0,913 | 1,142 | 1,188 |

Hãy nhìn hàng 100 bar. Nếu chỉ có nitơ, bạn sẽ khen định luật đơn giản là tuyệt vời. Với methane thì nó hỏng nặng. Vậy câu hỏi "100 bar có nhiều không?" chưa có câu trả lời, chừng nào bạn chưa nói đó là 100 bar *của chất gì*.

::: figure fig:vap-cylinder-slider {fig=t1-06-cylinder-slider width=1 interactive=vap-cylinder-slider}
Hai bình to bằng nhau, cùng nhiệt độ và cùng áp suất. Bình trái chứa chất khí của định luật đơn giản, bình phải chứa methane. Kéo áp suất lên và xem bình phải vượt xa bình trái thế nào, rồi sau đó lại quay về ra sao.
:::

## Hai lí do kéo ngược nhau {#sec:vap-two-pulls}

Định luật đơn giản quên hai điều. Các phân tử hút nhau khi đến gần nhau, và bản thân phân tử cũng cần chỗ. Hai điều này tác động ngược chiều nhau (@fig:vap-z-explained-by-two-pulls).

*Lực hút* làm chất khí nhỏ đi. Ở áp suất vừa phải, các phân tử láng giềng đủ gần để cảm thấy nhau. Chúng kéo nhau lại một chút, chất khí chiếm ít chỗ hơn, và $Z$ xuống dưới 1.

*Chỗ của phân tử* làm chất khí to ra. Ở áp suất cao, các phân tử nằm sát nhau, và thứ không nén được chính là bản thân các phân tử. Bây giờ $Z$ đi lên, và cuối cùng vượt quá 1.

::: figure fig:vap-z-explained-by-two-pulls {fig=t1-06-z-explained-by-two-pulls width=1}
Ba áp suất. Trong khí loãng, các phân tử hiếm khi gặp nhau. Ở giữa, lực hút thắng, còn ở bên phải thì kích thước của chúng thắng. Các mũi tên là lực hút. Hình vẽ không theo tỉ lệ.
:::

Hydrogen ở 25 °C chỉ cho thấy tác động thứ hai, vì các phân tử nhỏ của nó hút nhau quá yếu. Methane cho thấy tác động thứ nhất rồi đến tác động thứ hai. Chương 13 của Tập P1 biến hai lí do này thành một phương trình (@eq:gas-van-der-waals). Kĩ sư chỉ cần một con số thì tra bảng.

## Khi nào được quên $Z$? {#sec:vap-one-percent}

Chẳng ai muốn tra $Z$ cho không khí trong quả bóng bay. Một câu hỏi hay là: từ áp suất nào trở lên thì định luật đơn giản sai quá một phần trăm? @fig:vap-one-percent-map trả lời cho bốn chất khí. Chúng tôi lấy số từ chính các bảng ấy.

::: figure fig:vap-one-percent-map {fig=t1-06-one-percent-map width=1}
Áp suất mà ở đó định luật đơn giản bắt đầu sai một phần trăm, ở các nhiệt độ khác nhau. Nằm dưới đường của mình thì chất khí đúng đến một phần trăm. Hãy chú ý thang bên trái: mỗi bậc đi lên là áp suất gấp mười lần.
:::

Từ hình này rút ra được ba quy tắc.

1. **Ở áp suất trong phòng, gần như chất khí nào cũng tốt.** Ngay cả carbon dioxide cũng có 0,995 ở 20 °C và 1 bar.
2. **Chất khí sắp hoá lỏng thì không tốt.** Carbon dioxide đã vượt một phần trăm ở 2 bar, còn propane ở 5 bar có 0,915. Ở 25 °C, cả hai chất này đều hoá lỏng được bằng cách nén. Nitơ thì không, và nó còn tốt đến hơn 100 bar.
3. **Nóng thì tốt hơn.** Các phân tử nóng lao vụt qua nhau, và lực hút ít có tác dụng hơn. Methane tốt đến 6 bar ở 25 °C và đến 15 bar ở 100 °C.

Còn hơi nước trong không khí của phòng thì sao? Nó chỉ có 1 đến 4 kPa. Loãng như thế thì bạn có thể quên $Z$ cho đến hết chương này.

::: remark
**Nitơ trông tốt hơn thực tế.** Đường của nó trong @fig:vap-one-percent-map vọt lên cao ở gần 25 °C, vì ở đó hai tác động gần bằng nhau và triệt tiêu nhau. Các phân tử vẫn hút nhau, và vẫn cần chỗ. Bạn không thấy điều đó, vì hai sai số trái dấu nhau. Một kết quả đúng nhờ lí do như thế thì chỉ đi xa thêm chút nữa là có thể sai: ở 50 °C, đường của nitơ lại thấp xuống.
:::

::: figure fig:vap-check-ideal-or-not {fig=t1-06-check-ideal-or-not width=1}
Cho câu 1 dưới đây. Sáu chất khí trong sáu ống, có ghi nhiệt độ và áp suất toàn phần.
:::

::: check chk:vap-not-ideal
1. Với những chất khí nào trong @fig:vap-check-ideal-or-not bạn dùng ngay định luật đơn giản mà không cần tra gì? Với chất nào phải cẩn thận nhất?
2. Ở 200 bar và 25 °C, methane có $Z = 0{,}824$. Bình chứa nhiều hơn hay ít hơn con số của định luật đơn giản? Hơn kém bao nhiêu phần trăm?
3. Hydrogen ở 200 bar có $Z = 1{,}123$. Một người lái xe nạp hydrogen cho xe và tính bằng định luật đơn giản. Bình của người ấy đầy hơn hay vơi hơn so với con số tính ra?
4. Vì sao $Z$ của methane có thể đi xuống trước rồi mới đi lên?
:::
