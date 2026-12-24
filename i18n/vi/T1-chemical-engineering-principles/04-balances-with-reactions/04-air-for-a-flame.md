---
title: Không khí cho ngọn lửa
source: content/T1-chemical-engineering-principles/04-balances-with-reactions/04-air-for-a-flame.md
source_hash: 398b329b
translator: agent:vi-2026-12
reviewed_by: ""
---

Một nữ kĩ thuật viên luồn một cái ống nhỏ vào ống khói của nồi hơi và đọc một con số: 4 phần trăm oxygen. Rồi chị nói: "Anh đang đun nóng thừa khoảng một phần năm không khí so với mức cần." Sao chị biết được? Không ai đo không khí, cũng không ai đo khí đốt.

## Bao nhiêu không khí là đủ? {#sec:rxb-enough-air}

Methane cần hai phân tử oxygen:
$$ \ce{CH4 + 2O2 -> CO2 + 2H2O} . $$
Oxygen không đến một mình. Nó đến cùng với nitơ, và trong mục này ta coi không khí gồm 21 phần trăm oxygen và 79 phần trăm nitơ, chút argon được tính luôn vào nitơ. Vậy cứ một mol oxygen thì có $79/21 = 3{,}76$ mol nitơ đi theo, dù bạn có muốn hay không. Với một mol methane, bạn cần
$$ \frac{2}{\qty{0.21}{}} = \qty{9.52}{mol} $$
không khí. Ở cùng áp suất và nhiệt độ, những lượng khí bằng nhau có thể tích bằng nhau. Vậy một lít khí đốt cần gần mười lít không khí. Tính theo khối lượng thì cứ một kilôgam methane cần 17 kg không khí.

::: figure fig:rxb-air-exactly-enough {fig=t1-04-air-exactly-enough width=1}
Một phân tử methane với lượng không khí vừa đủ cho nó, và cũng phân tử ấy khi không khí nhiều hơn một nửa nữa. Phần oxygen thừa đi ra y như lúc đi vào. Nitơ thì lúc nào cũng thế.
:::

Lượng không khí nhỏ nhất này là không khí *cần thiết* (@fig:rxb-air-exactly-enough, bên trái). Ngọn lửa thật được nhận nhiều hơn thế. Khí đốt và không khí không bao giờ trộn đều hoàn toàn, và khi thiếu oxygen thì carbon không có được nguyên tử oxygen thứ hai. Khi ấy carbon monoxide đi ra, một chất khí độc (@fig:rxb-too-little-air). Vì vậy người ta chỉnh cho nồi hơi nhận nhiều không khí hơn con số tính ra một chút.

::: figure fig:rxb-too-little-air {fig=t1-04-too-little-air width=1}
Bốn phân tử methane với bảy phân tử oxygen, thiếu một phân tử. Trong các sản phẩm có hai phân tử carbon monoxide. Không cái mũi nào ngửi thấy chúng.
:::

::: definition def:rxb-excess-air (Không khí dư) {lean="none: một định nghĩa, không có gì để chứng minh"}
Phần **không khí dư** $e$ là lượng không khí vượt quá mức mà phản ứng hoàn toàn cần, chia cho mức cần ấy:
$$ e = \frac{\text{không khí vào} - \text{không khí cần thiết}}{\text{không khí cần thiết}} . $$ {#eq:rxb-excess}
:::

Dư 20 phần trăm nghĩa là 1,2 lần không khí cần thiết. Với oxygen, con số cũng đúng như thế, vì không khí luôn là cùng một hỗn hợp. Phần trăm này tính trên lượng *cần thiết*, và không cần biết nhiên liệu có cháy hết hay không.

Sao không lấy thật nhiều không khí cho chắc? Toàn bộ không khí ấy đi vào thì lạnh mà đi ra thì nóng. Nó mang nhiệt lên ống khói. Chương 9 sẽ đếm lượng nhiệt này, và ở đó bạn sẽ thấy: thừa không khí thì tốn tiền, còn thiếu không khí thì mất thứ quý hơn tiền.

::: remark rem:rxb-opening-for-air (Đừng bao giờ bịt lối vào của không khí)
**Đừng bao giờ đóng, che hay dán kín lối lấy không khí, lỗ thông gió hay ống khói để giữ nhiệt, và đừng đốt trong nhà bất cứ thứ gì được làm để dùng ngoài trời.** Ngọn lửa thiếu không khí sẽ sinh ra carbon monoxide. Khí này không màu, không mùi, và nó giết người trong phòng kín. Những dấu hiệu đầu tiên là đau đầu, chóng mặt và buồn nôn, và chúng có thể đỡ đi khi bạn ra ngoài [@nhscarbonmonoxide2025].

Nếu thiết bị báo động kêu, hoặc nếu nhiều người trong một nhà cùng bị đau đầu hay buồn nôn: **tất cả ra ngoài ngay lập tức. Sau đó, từ bên ngoài, hãy gọi số cấp cứu: ở Việt Nam là 115, và nếu không gọi được thì gọi 113. Không ai quay vào trước khi đội cứu hộ cho phép.** Chỉ người được đào tạo mới được mở nồi hơi hoặc thay đổi cách nó lấy không khí. Tập F2 có một trang về khí này và thiết bị báo động dành cho nó.
:::

## Cái gì bay lên ống khói {#sec:rxb-chimney}

Hãy cho một mol methane nhiều hơn 20 phần trăm so với không khí cần thiết. Khi đó $1{,}2 \times 2 = 2{,}4$ mol oxygen đi vào, và $2{,}4 \times 3{,}762 = 9{,}03$ mol nitơ đi cùng với nó.

::: example ex:rxb-flue-gas (Khí trong ống khói)
*Câu hỏi.* Methane cháy hoàn toàn với 20 phần trăm không khí dư. Trong ống khói có những gì, tính theo khí ướt và theo khí khô?

*Cơ sở tính toán* là 1 mol methane, và độ tiến triển là 1 mol.

| Chất | Vào, mol | Thay đổi, mol | Ra, mol | Khí ướt | Khí khô |
| ------------- | ---: | ---: | ----: | -----: | -----: |
| $\ce{CH4}$ | 1,00 | $-1$ | 0 | 0 | 0 |
| $\ce{O2}$ | 2,40 | $-2$ | 0,40 | 3,2 % | 3,8 % |
| $\ce{N2}$ | 9,03 | 0 | 9,03 | 72,6 % | 86,6 % |
| $\ce{CO2}$ | 0 | $+1$ | 1,00 | 8,0 % | 9,6 % |
| $\ce{H2O}$ | 0 | $+2$ | 2,00 | 16,1 % | không có |
| cộng lại | 12,43 | 0 | 12,43 | 100 % | 100 % |

*Kiểm tra.* Nguyên tử oxygen: $2 \times 2{,}40 = 4{,}80$ đi vào, và $2 \times 0{,}40 + 2 \times 1{,}00 + 2{,}00 = 4{,}80$ đi ra. Nitơ ở hai bên bằng nhau.
:::

*Khô* nghĩa là hơi nước đã được lấy ra trước khi đo khí. Phần lớn máy đo làm thế, và bạn đã gặp hai cách tính này ở Chương 2 (@sec:ucf-wet-and-dry). Lượng oxygen ở cả hai cột đều là 0,40 mol. Chỉ có cái tổng nhỏ hơn, 10,43 mol chứ không phải 12,43 mol. Một con số về ống khói mà thiếu từ *ướt* hoặc *khô* thì chưa phải là một con số.

## Đọc ngược lại {#sec:rxb-backwards}

Bây giờ bạn làm được việc chị kĩ thuật viên đã làm. Chị biết phần oxygen của khí khô và muốn biết phần không khí dư.

::: figure fig:rxb-chimney-as-instrument {fig=t1-04-chimney-as-instrument width=1}
Ống khói làm dụng cụ đo. Ta đọc một con số, và nó cho biết bao nhiêu không khí đã đi vào, dù không ai đo không khí.
:::

::: figure fig:rxb-flue-gas-against-air {fig=t1-04-flue-gas-against-air width=1 interactive=rxb-air-slider}
Oxygen và carbon dioxide trong khí khô ở ống khói khi đốt methane, vẽ theo phần không khí dư. Không khí nhiều hơn thì oxygen nhiều hơn và carbon dioxide ít đi. Trong bản chuyển động, bạn chỉnh không khí và đọc máy đo.
:::

Hãy làm lại ví dụ với những lượng không khí khác, rồi vẽ các kết quả. Bạn được @fig:rxb-flue-gas-against-air. Đường của oxygen bắt đầu từ không và đi lên. Vậy mỗi số chỉ ứng với một phần không khí dư, và bạn có thể đi trong hình từ đường cong xuống trục.

| Oxygen trong khí khô, % | 0 | 2 | 3 | 4 | 6 | 8 |
| ------------------ | ---: | ---: | ---: | ---: | ---: | ---: |
| không khí dư, % | 0 | 9,4 | 14,9 | 21,1 | 35,8 | 55,1 |

Số chỉ 4 phần trăm nghĩa là dư 21 phần trăm, "khoảng một phần năm" (@fig:rxb-chimney-as-instrument). Bạn cũng có thể dùng một công thức. Nếu $y$ là phần oxygen trong khí khô, thì với methane
$$ e = \qty{0.895}{}\, \frac{y}{\qty{0.21}{} - y} . $$ {#eq:rxb-excess-from-oxygen}
@exr:rxb-derive-excess yêu cầu bạn tìm ra nó. Hãy nhìn xuống mẫu số: khi số chỉ đến gần 21 phần trăm, phần không khí dư tăng mãi không dừng. Đó là một ống khói chỉ mang toàn không khí.

::: example ex:rxb-from-oxygen-to-air (Nhiều oxygen hơn trong ống khói)
*Câu hỏi.* Hôm qua máy đo chỉ 3 phần trăm oxygen trong khí khô, hôm nay chỉ 6 phần trăm. Cả hai hôm nhiên liệu đều là methane. Hôm nay nồi hơi nhận nhiều không khí hơn, hay ít hơn?

*Từ bảng.* 3 phần trăm nghĩa là dư 14,9 phần trăm, và 6 phần trăm nghĩa là dư 35,8 phần trăm. Hôm nay nồi hơi nhận *nhiều* không khí hơn, gấp $1{,}358/1{,}149 = 1{,}18$ lần cho cùng một lượng khí đốt.

*Vì sao dễ trả lời "ít hơn".* Ta hay nghĩ thế này: oxygen không được dùng đến, vậy là ngọn lửa nhận được ít oxygen hơn. Nhưng cả hai hôm ngọn lửa đều lấy đủ phần nó cần, 2 mol cho mỗi mol methane. Oxygen trong ống khói là phần *còn thừa*. Còn thừa nhiều hơn tức là đã đem đến nhiều hơn.

*Nhìn lại.* Máy đo không cho biết không khí đã vào *ở đâu*. Không khí lọt vào ống khói ở phía sau ngọn lửa cũng cho đúng số chỉ ấy, mà ngọn lửa thì chẳng hề gặp nó. Và máy đo oxygen không nhìn thấy carbon monoxide. Một con số đẹp ở đây không nói rằng trong khí không có chất ấy. Thiết bị báo động dành cho carbon monoxide là một dụng cụ khác.
:::

Còn một cách thứ hai, không cần công thức cũng không cần biết nhiên liệu là gì. Cách này dùng nitơ. Nitơ đi xuyên qua ngọn lửa, và hầu như không phản ứng chút nào. Vậy nitơ trong ống khói cho bạn biết bao nhiêu không khí đã đi vào.

::: figure fig:rxb-nitrogen-is-the-tie {fig=t1-04-nitrogen-is-the-tie width=1}
Nitơ đi qua mà không thay đổi. Nó nối khí trong ống khói với không khí ở cửa vào.
:::

Hãy lấy 100 mol khí khô của ví dụ: 86,6 mol nitơ, 3,84 mol oxygen, 9,59 mol carbon dioxide. Cùng với 86,6 mol nitơ đã có $86{,}6 \times 21/79 = 23{,}0$ mol oxygen đi vào. Trong số đó còn thừa 3,84 mol, vậy 19,2 mol đã được dùng. Phần không khí dư là
$$ e = \frac{\qty{3.84}{}}{\qty{19.2}{}} = \qty{0.20}{} , $$
đúng như phải thế. Chất đi qua hộp mà không thay đổi được gọi là *mối nối*, vì nó nối dòng này với dòng kia (@fig:rxb-nitrogen-is-the-tie). Mỗi khi gặp một ngọn lửa, hãy tìm mối nối trước tiên.

Một lời dặn. Cách này đúng khi bản thân nhiên liệu không có nitơ và cháy hoàn toàn. Nếu trong ống khói có carbon monoxide, một phần oxygen cần thiết đã không được dùng, và bạn phải tính cả phần ấy.

::: figure fig:rxb-check-more-air {fig=t1-04-check-more-air width=1}
Câu hỏi tự kiểm tra. Hai nồi hơi đốt cùng một loại khí. Trong khí khô, một ống khói có 2 phần trăm oxygen, ống khói kia có 8 phần trăm. Nồi nào đun nóng nhiều không khí vô ích hơn?
:::

::: check chk:rxb-air
1. Trả lời câu hỏi của @fig:rxb-check-more-air, và cho biết phần không khí dư của cả hai nồi.
2. Một ngọn lửa nhận đúng lượng không khí cần thiết, và khí đốt cháy hết. Máy đo oxygen chỉ bao nhiêu?
3. Hai nồi hơi dùng cùng một lượng không khí cho cùng một lượng khí đốt. Một máy đo làm việc với khí ướt, máy kia với khí khô. Máy nào chỉ số oxygen lớn hơn?
4. "Để giữ nhiệt, nhà tôi đã dán kín lỗ lấy không khí trong bếp, chỗ có máy sưởi dùng khí đốt." Bạn nói gì, và vì sao?
:::
