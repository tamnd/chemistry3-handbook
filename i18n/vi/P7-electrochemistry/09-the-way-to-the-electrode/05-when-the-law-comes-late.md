---
title: Khi định luật đến muộn
source: content/P7-electrochemistry/09-the-way-to-the-electrode/05-when-the-law-comes-late.md
source_hash: 78a6a639
translator: agent:vi-2026-12
reviewed_by: ""
---

Trong định luật Cottrell có một luỹ thừa: dòng điện đi theo $t^{-1/2}$. Một luỹ thừa thì dễ thử, và người cẩn thận thử nó trước khi tin bất cứ con số nào rút ra từ nó. Đây là một dòng điện thật. Trong đó có căn bậc hai không?

## Một lá kim loại uống hydrogen {#sec:way-foil}

Palladium là một kim loại màu bạc có thói quen lạ. Hydrogen đi được vào trong nó. Các phân tử tách ra ở bề mặt, rồi từng nguyên tử H tự đi xuyên qua kim loại, từ khe này sang khe khác. Điện áp điều khiển việc này. Nếu lá kim loại âm và nằm trong một base mạnh, nước đưa nguyên tử H cho nó. Nếu làm cho lá dương hơn, các nguyên tử lại đi ra và để electron của mình ở lại.

::: figure fig:way-foil-that-fills {fig=p7-09-foil-that-fills width=1}
Một lá palladium đang mất hydrogen, theo ba cách nhìn. Bạn thấy: một tấm mỏng sau một cửa sổ tròn. Các hạt: nguyên tử H nằm trong khe giữa các nguyên tử palladium, và chúng hiếm ở gần mặt chạm vào chất lỏng. Các kí hiệu: lượng H tăng từ 0 ở mặt ấy đến giá trị bên trong. Hình không theo tỉ lệ.
:::

Bên trong kim loại không có gì chảy, nên không ai khuấy được. Các electron của kim loại lại che chắn nguyên tử H, nên không trường nào kéo chúng. Chỉ còn việc tự đi. Đây có vẻ là phép thử sạch nhất mà ta có thể mong cho định luật.

Một nhóm ở Karlsruhe đã làm phép thử ấy và công bố các số đọc [@guardi2025]. Họ nạp cho một lá dày 55 µm trong 500 s, rồi cho điện áp nhảy xa đến mức hydrogen đi ra. Chất lỏng là dung dịch potassium hydroxide 6 mol/L. Nó tấn công da và mắt ngay lập tức, nên đây là phép đo để đọc chứ không phải để làm lại.

::: figure fig:way-palladium-two-logs {fig=p7-09-palladium-two-logs width=1}
Dòng điện của một lá palladium sau bước nhảy, trên hai trục chia theo luỹ thừa của mười. Chấm tròn đặc: hydrogen đi ra. Ô vuông đặc: hydrogen đi vào. Các đường nét đứt có độ dốc −0,5 của định luật Cottrell. Số liệu: Guardi và cộng sự, 2025, CC BY 4.0 [@guardi2025]; chúng tôi đã bớt số hàng.
:::

## Số mũ giữa hai điểm {#sec:way-power}

Trên hai trục chia theo luỹ thừa của mười, mỗi luỹ thừa của thời gian là một đường thẳng, và độ dốc của đường ấy chính là số mũ (@sec:way-tiny đã dùng loại giấy này). Bạn không cần có giấy. Hai điểm là đủ:
$$ m = \frac{\lg I_2 - \lg I_1}{\lg t_2 - \lg t_1}. $$ {#eq:way-power}

::: example ex:way-power-of-palladium (Giữa năm và mười giây)
Trên đường ra, dòng điện là 3,54 mA sau 4,99 s và 2,57 mA sau 9,99 s. Đây là thời gian mũ mấy?

*Tính.* $\lg(2{,}57/3{,}54) = -0{,}139$ và $\lg(9{,}99/4{,}99) = 0{,}301$. Vậy $m = -0{,}46$.

*Cách thứ hai.* Nếu định luật đúng thì $I\sqrt t$ lúc nào cũng bằng nhau. Nó là 7,9 mA s$^{1/2}$ ở lúc đầu và 8,1 ở lúc sau. Hai số lệch nhau 3 phần trăm.
:::

Làm như vậy với mỗi cặp điểm kề nhau, bạn được một đường mới. Nó cho thấy điều mà một đường kẻ bằng mắt sẽ che đi.

::: figure fig:way-slope-at-each-time {fig=p7-09-slope-at-each-time width=1}
Số mũ của thời gian giữa các điểm kề nhau trong bảng của @lab:way-when-the-law-comes-late. Chấm tròn đặc: hydrogen đi ra. Ô vuông đặc: hydrogen đi vào. Vạch ở −0,5 là định luật Cottrell. Đường cong là định luật cho một lá có mặt sau kín, tính với $D = \qty{2.2e-11}{m^2/s}$.
:::

Trên đường ra, lúc đầu số mũ là −0,34. Từ 2 đến 20 s, nó nằm giữa −0,46 và −0,48. Sau 50 s, nó tụt xuống −1,4 và thấp hơn nữa. Vậy định luật có ở đó, nhưng nó đến muộn và về sớm. Trong lá kim loại này nó sống khoảng hai mươi giây.

## Quá sớm {#sec:way-too-early}

Ở lúc 0, định luật đòi một dòng điện vô hạn. Không điện cực thật nào cho được, và có mấy lí do.

- *Việc bước qua.* Ở khoảnh khắc đầu, đường đi chưa có độ dài nào, nên việc bước qua là phần chậm. Trong một lúc, chất phản ứng ở kim loại chưa bị dùng hết. Khi ấy dòng điện nhỏ hơn định luật nói. Đây lại là @eq:way-two-waits, với một cái trần đang hạ xuống ngay trước mắt bạn.
- *Chất lỏng.* Một dòng điện lớn cần có vôn trong chất lỏng. Chỗ giáp ranh bị thiếu mất phần vôn ấy.
- *Đám mây.* Chỗ giáp ranh giữa kim loại và chất lỏng chứa điện tích, và một bước nhảy điện áp phải nạp đầy cái kho này trước. Dòng điện ấy *cộng thêm vào*, và nó chóng hết.
- *Máy đo.* Một thiết bị cứ 0,2 s ghi một hàng thì không thấy được điều gì xảy ra nhanh hơn thế. Ta cũng không biết thời điểm của bước nhảy chính xác hơn thế.

Hai lí do đầu làm độ lớn của số mũ nhỏ hơn 0,5, còn lí do thứ ba làm nó lớn hơn. Ở lá kim loại này, các số đọc đầu tiên nằm *dưới* căn bậc hai: ở một giây có 7,4 mA, trong khi các điểm về sau hứa 8,1. Vậy nên nghi việc bước qua hoặc chất lỏng, và không phải đám mây. Số liệu này không chọn được giữa hai kẻ bị nghi ấy.

## Quá muộn {#sec:way-too-late}

Định luật được làm ra cho một chất lỏng không có điểm cuối. Một lá kim loại thì có mặt sau. Chừng nào vùng vơi chưa chạm tới đó, các nguyên tử gần mặt mở không biết gì về nó. Rồi kho cạn dần, và dòng điện giảm nhanh hơn căn bậc hai.

Chuyện ấy xảy ra khi nào? Sau khoảng thời gian cần để tự đi hết bề dày $L$. Lời giải chính xác cho một lá có mặt sau kín nói rằng dòng điện thấp hơn căn bậc hai 1 phần trăm sau
$$ t = \frac{L^2}{\qty{5.3}{}\,D}. $$ {#eq:way-back-side}
@exr:way-foil-with-two-sides suy ra điều này bằng một tấm gương.

::: example ex:way-foil-of-55 (Hydrogen tự đi trong palladium)
Trong khoảng có căn bậc hai, $I\sqrt t = 8{,}1$ mA s$^{1/2}$. Tổng cộng 166 mC đã đi ra khỏi lá dày 55 µm. $D$ lớn bao nhiêu? Khi nào thì cảm thấy mặt sau?

*Không cần diện tích.* Toàn bộ điện tích là $Q = zFc^*AL$. Vậy @eq:way-cottrell trở thành
$$ I\sqrt t = \frac{Q}{L}\sqrt{\frac{D}{\pi}}, \qquad D = \pi\Bigl(\frac{L\,I\sqrt t}{Q}\Bigr)^2. $$

*Các con số.* $\frac{55\times10^{-6}\times8{,}1\times10^{-3}}{0{,}166} = 2{,}7\times10^{-6}$, nên $D = \qty{2.3e-11}{m^2/s}$.

*Mặt sau.* $L^2/D = 132$ s, và sau 25 s thì thiếu một phần trăm.

*So sánh.* Các tác giả tìm được $2{,}1\times10^{-11}$ từ cùng lần đo ấy bằng một phương pháp khác, và họ dẫn $3{,}3\times10^{-11}$ từ tài liệu [@seiler2026].
:::

Vậy một đường cong cho ta số mũ, hệ số khuếch tán, và cả thời điểm mà số mũ phải hỏng. Điểm cuối này mới là điểm mạnh: ta đã không nhìn các điểm muộn khi tìm $D$.

Nhưng các điểm muộn còn nói thêm. Đường tính trong @fig:way-slope-at-each-time tụt xuống sau 25 s, giống như các chấm. Thế nhưng ở 100 s, dòng điện đo được thấp hơn dòng tính ra một phần tám, còn ở 200 s thì nó lớn gấp rưỡi dòng tính ra. Đã có một bước khác trở nên chậm. Các tác giả cũng đi đến kết quả ấy. Họ tin vào việc tự đi trong khoảng 70 s đầu, và sau đó họ nghĩ đến một bước ở bề mặt.

## Đường vào {#sec:way-the-way-in}

Các ô vuông là một lời cảnh báo. Khi hydrogen đi vào, số mũ bắt đầu ở −0,26, và sau 200 s thì nó là −0,47. Ta dễ muốn nói: khúc đầu bị hỏng, còn cuối cùng thì Cottrell đến.

Không thể như vậy. Sau 200 s, lá kim loại đã đầy đến tận mặt sau từ lâu. Nếu chỉ có việc tự đi là đáng kể, thì lúc ấy số mũ đã phải thấp hơn −1 rất nhiều. Vậy −0,47 ở chỗ này *không phải* là căn bậc hai của Cottrell. Có một thứ khác đang chậm chạp diễn ra. Một phần dòng điện có thể đang tạo khí hydrogen, và kim loại có thể đổi cấu trúc khi chứa nhiều hydrogen. Các tệp số liệu không cho biết. Ta chỉ biết nó không phải là gì.

::: remark rem:way-right-slope (Độ dốc đúng, sai thời điểm) {lean="none: lời khuyên khi đọc số liệu"}
Độ dốc −0,5 phù hợp với việc tự đi. Nó không chứng tỏ rằng có việc tự đi ở đó. Hãy hỏi thêm hai câu: số mũ có giữ nguyên trong một khoảng thời gian dài gấp mười không, và nó có giữ nguyên ở lúc mà định luật được phép đúng không?
:::

::: figure fig:way-early-and-late {fig=p7-09-early-and-late width=1}
Những gì che mất căn bậc hai của thời gian, ở lúc đầu và ở lúc cuối, và mỗi nguyên nhân làm gì với dòng điện.
:::

::: check chk:when-the-law-comes-late
1. Một dòng điện là 2,0 mA sau 4 s và 0,80 mA sau 25 s. Đây là thời gian mũ mấy?
2. Một lá kim loại mỏng đi một nửa. Thời điểm cảm thấy mặt sau thay đổi ra sao?
3. Có người đo phần mười giây đầu tiên sau một bước nhảy và thấy dòng điện lớn quá so với định luật Cottrell. Hãy nêu một nguyên nhân. Nguyên nhân nào thì cho dòng điện nhỏ quá?
4. Trong một cốc chất lỏng đứng yên, không có mặt sau nào ở gần. Dòng nào trong @fig:way-early-and-late chấm dứt căn bậc hai ở đó?
:::
