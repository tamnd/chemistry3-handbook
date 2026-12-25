---
title: Nhiệt phải có người lấy đi
source: content/T1-chemical-engineering-principles/09-energy-with-reactions/05-heat-that-somebody-must-take.md
source_hash: a52d6c89
translator: agent:vi-2026-12
reviewed_by: ""
---

Đến đây bạn vẫn *muốn* có nhiệt, và câu hỏi là làm sao để mất ít nhiệt hơn. Bây giờ hãy lật ngược lại. Một nhà máy làm ammonia, và nhiệt ra theo. Chẳng ai đặt mua chỗ nhiệt này. Thế mà nó vẫn đến, từng giây một, cả ngày lẫn đêm. Nếu không ai lấy nó đi thì sao?

## Cuốn sổ thứ hai của vòng tuần hoàn {#sec:enr-loop-heat}

Chương 5 có một vòng tuần hoàn làm ammonia từ nitơ và hydrogen. Từ 100 mol khí mới, nó được 45 mol ammonia. Đó là cuốn sổ thứ nhất, sổ ghi số mol. Đây là cuốn thứ hai, sổ ghi năng lượng.

::: example ex:enr-loop (45 mol ammonia)
*Câu hỏi.* $\ce{N2 + 3H2 -> 2NH3}$. Với 45 mol ammonia thì có bao nhiêu nhiệt đi ra, khi tất cả đi vào và đi ra ở 25 °C? Bạn làm được gì với chỗ nhiệt ấy?

*Bảng* cho $-45{,}90$ kJ với một mol ammonia, và 0 với nitơ và hydrogen, vì chúng là nguyên tố [@nistheats2026].

*Nhiệt.* $45 \times (-45{,}90) = -2066$ kJ. Nó đi ra.

*Cho một kilôgam.* 45 mol là 0,766 kg, nên mỗi kilôgam ammonia cho 2,70 MJ.

*Tính ra hơi nước.* Muốn biến 1 kg nước 25 °C thành hơi 100 °C thì cần $2676 - 105 = 2571$ kJ (@sec:enf-steam-table). Vậy một kilôgam ammonia có thể tạo ra $2695/2571 = 1{,}05$ kg hơi nước.

*Nhìn lại.* Hơn một kilôgam hơi nước cho mỗi kilôgam sản phẩm, mà không cần ngọn lửa nào. Nhưng hãy để ý hai chữ "có thể". Nhiệt chỉ làm nước sôi khi nó đến từ thứ gì đó *nóng hơn* nước đang sôi. Cuốn sổ đếm kilôjun. Nó không nói các kilôjun ấy đến ở nhiệt độ nào (@rem:enf-no-direction).
:::

::: figure fig:enr-loop-with-its-heat {fig=t1-09-loop-with-its-heat width=1}
Vòng tuần hoàn với cả hai cuốn sổ. Số màu đen là số mol, còn mũi tên đỏ là nhiệt. Nhiệt đi ra ở một chỗ, tại cái hộp có phản ứng xảy ra.
:::

Nhiệt này ra ở đâu? Nó ra ở lò phản ứng, cái hộp duy nhất có phản ứng. Trong bộ trộn và trong các đường ống không sinh ra nhiệt. Dàn lạnh phía sau cũng phải lấy nhiệt, nhưng đó là loại khác. Đó là nhiệt của một dòng nóng và của ammonia đang hoá lỏng, và bạn đã biết cả hai từ Chương 8. Trong @fig:enr-loop-with-its-heat hai cuốn sổ đứng cạnh nhau.

## Nhiệt đi ra, hoặc nhiệt độ đi lên {#sec:enr-out-or-up}

Cứ cho là không ai lấy nhiệt ra khỏi lò phản ứng. Khi ấy chất khí ở vào đúng cảnh của ngọn lửa bị bọc kín trong Mục 9.4. Nhiệt ở lại trong nó và làm nó nóng lên. Trong vòng tuần hoàn của chúng ta có rất nhiều khí không phản ứng ở lượt này, và chúng cùng gánh chỗ nhiệt ấy. Phép tính cho biết ở lối ra nóng hơn ở lối vào khoảng 160 độ.

*Cái hộp có phản ứng có hai cửa cho nhiệt.* Qua cửa thứ nhất, nhiệt đi xuyên vách ra ngoài, vào nước hoặc hơi nước. Qua cửa thứ hai, nhiệt đi ra cùng dòng rời hộp, và dòng ấy vì thế nóng hơn. Nếu cửa thứ nhất đóng thì toàn bộ nhiệt phải đi cửa thứ hai. Không có cửa thứ ba, chừng nào hộp còn ở trạng thái dừng.

Còn nếu hộp *không* ở trạng thái dừng? Nếu có người đóng cả hai cửa và không có gì chảy ra? Khi ấy nhiệt ở lại bên trong và tích lại, và nhiệt độ leo lên từng phút (@fig:enr-heat-out-or-temperature-up). Chương 10 viết cuốn sổ này có thêm một chiếc đồng hồ.

::: figure fig:enr-heat-out-or-temperature-up {fig=t1-09-heat-out-or-temperature-up width=1}
Hai cái hộp, mỗi giây sinh ra cùng một lượng nhiệt. Ở hộp thứ nhất, nước lấy nhiệt đi, và nhiệt độ giữ nguyên. Ở hộp thứ hai, không ai lấy nhiệt, và nhiệt độ leo lên. Đây là mô hình của chúng tôi, không có số liệu của nhà máy nào.
:::

## Khi nhiệt sinh ra nhiệt {#sec:enr-feeds-itself}

Một dòng nóng lên thì không sao. Cái đáng lo là sức nóng làm gì với *tốc độ* phản ứng. Phần lớn các phản ứng chạy nhanh hơn khi nóng hơn. Vậy cái hộp nóng lên thì mỗi giây sinh ra nhiều nhiệt hơn, và điều đó lại làm nó nóng thêm.

Hãy vẽ hai đường. Đường thứ nhất là nhiệt mà phản ứng *sinh ra* trong một giây. Nó cong lên, hộp càng nóng thì nó càng dốc. Đường thứ hai là nhiệt mà bộ làm mát *lấy đi*. Nó gần như thẳng, vì chênh lệch nhiệt độ gấp đôi thì nhiệt truyền đi cũng gấp đôi.

::: figure fig:enr-heat-that-feeds-itself {fig=t1-09-heat-that-feeds-itself width=1}
Nhiệt sinh ra và nhiệt lấy đi, theo nhiệt độ của hộp. Ở giao điểm dưới, hộp tự trở về khi có gì đó làm nó lệch đi. Qua khỏi giao điểm trên thì không còn gì giữ nó lại nữa.
:::

Ở chỗ hai đường cắt nhau, nhiệt sinh ra bằng nhiệt lấy đi, nên hộp có thể ở yên tại đó (@fig:enr-heat-that-feeds-itself). Ở giao điểm dưới thì an toàn. Nếu hộp hơi nóng quá một chút thì bộ làm mát lấy đi nhiều hơn phần phản ứng sinh ra, và hộp trở về. Ở giao điểm trên thì ngược lại. Chỉ cần quá một độ, phản ứng sinh ra nhiều hơn phần bộ làm mát lấy nổi. Nhiệt độ leo lên, và càng leo càng nhanh.

Người ta gọi đó là *phản ứng mất kiểm soát*. Bạn đã gặp nó ở Tập F2 với một chiếc bình (@sec:bat-waits), và Tập T8 mở đầu bằng nó. Cuốn sổ ở trạng thái dừng của chương này không thể thấy nó đang đến. Cuốn sổ ấy không có đồng hồ. Nó chỉ cho bạn biết mỗi giây phải đưa ra bao nhiêu nhiệt, và đó là con số mà những người làm bộ làm mát bắt đầu từ đó.

Vậy cuốn sổ hỏi một nhà máy điều gì? Ba câu, và chúng phải nằm trên bàn trước khi vẽ đường ống đầu tiên:

1. Mỗi tấn sản phẩm thì có bao nhiêu nhiệt đi ra?
2. Ai lấy nhiệt ấy, và ở nhiệt độ nào?
3. Điều gì xảy ra trong những phút đầu sau khi bơm làm mát ngừng chạy?

Câu thứ nhất bây giờ bạn trả lời được. Câu thứ hai cần Chương 8 và Tập T2. Câu thứ ba cần một chiếc đồng hồ, và cần những người có nghề về việc đó.

## Và chiều ngược lại: hòn đá phải được cho ăn {#sec:enr-lime}

::: example ex:enr-lime (Nhiệt cho một tấn clinker)
*Câu hỏi.* Đá của Chương 4 cho một tấn clinker, trong đó 0,65 t là vôi. Phản ứng $\ce{CaCO3 -> CaO + CO2}$ cần bao nhiêu nhiệt, nếu trước và sau tất cả đều ở 25 °C?

*Bao nhiêu đá?* 0,65 t vôi là $650/0{,}05608 = 11{\,}590$ mol, và đã có chừng ấy mol calcium carbonate. Đó là 1,16 t.

*Bao nhiêu nhiệt?* $\Delta_\mathrm{r}H = +178{,}3$ kJ/mol (@sec:hea-the-table). Vậy $11{\,}590 \times 178{,}3 = 2{,}07 \times 10^{6}$ kJ, tức là 2,07 GJ. Dấu là dấu cộng, nên nhiệt đi *vào*.

*Thế là bao nhiêu khí đốt?* Với giá trị thấp của methane, 50,0 MJ/kg, thì là 41 kg cho mỗi tấn.

*Nhìn lại.* Đây là nhiệt cho hòn đá, chưa phải hoá đơn của lò nung. Khi vôi phản ứng tiếp với đất sét thì một ít nhiệt quay về. Khói, thành lò và clinker nóng thì lấy đi nhiều hơn thế.
:::

Phản ứng nào thu nhiệt thì không thể mất kiểm soát. Nếu ngọn lửa tắt, lò nguội đi, phản ứng chậm lại rồi dừng. Nó là chân phanh chứ không phải chân ga.

::: figure fig:enr-check-loop-heat {fig=t1-09-check-loop-heat width=1}
Câu hỏi tự kiểm tra. Vòng tuần hoàn làm ammonia vẽ bằng các hộp, có đánh dấu bốn chỗ. Nhiệt của *phản ứng* đi ra ở chỗ nào, nếu hộp quanh chỗ ấy phải giữ nguyên nhiệt độ?
:::

::: check chk:enr-loop-heat
1. Trả lời câu hỏi của @fig:enr-check-loop-heat.
2. Một lò phản ứng thứ hai mỗi giây làm ra nhiều ammonia gấp đôi. Nhiệt phải đưa ra trong mỗi giây thay đổi thế nào, và nhiệt cho mỗi kilôgam thì sao?
3. Vì sao không phép cân bằng năng lượng nào ở trạng thái dừng cho bạn biết một cái hộp có thể mất kiểm soát hay không?
4. Cái nào là chân phanh, cái nào là chân ga: đốt khí, nung vôi, làm ammonia?
:::
