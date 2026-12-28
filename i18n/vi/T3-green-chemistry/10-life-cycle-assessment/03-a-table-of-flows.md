---
title: Một bảng các dòng
source: content/T3-green-chemistry/10-life-cycle-assessment/03-a-table-of-flows.md
source_hash: 35576759
translator: agent:vi-2026-12
reviewed_by: ""
---

Đơn vị đã viết và đường ranh giới đã vẽ. Bây giờ đến phần dài của công việc, và đó là việc ghi sổ: mỗi quá trình nhận vào những gì, và cho ra những gì? Bạn sẽ làm việc này cho ba quá trình bằng bút chì. Một cái máy tính làm đúng như thế cho hàng nghìn quá trình.

## Chiếc áo như một cái cây {#sec:lca-tree}

Hãy bắt đầu từ công việc cần làm và hỏi: "Tôi cần gì cho việc này?" Với mỗi câu trả lời, hãy hỏi lại lần nữa.

::: figure fig:lca-tree {fig=t3-10-tree-of-a-shirt width=1}
Những gì đứng sau 100 ngày với một chiếc áo cứ hai ngày mặc lại giặt một lần. Ba tầng, rồi một nhát cắt.
:::

Cái cây là một hình tốt cho giờ đầu tiên. Nhưng nó có một lỗi. Hãy nhìn nhà máy điện. Nó hiện ra dưới việc giặt và dưới máy sấy, và nếu bạn đi tiếp xuống dưới nhát cắt, nó lại hiện ra mãi: dưới nhà máy sợi, dưới nhà máy nước, và dưới chính nó. Ở một cái cây thật, không cành nào mọc ngược vào thân của mình. Ở đây thì chuyện ấy xảy ra suốt.

Vì vậy chúng ta cần một cách viết mà trong đó mỗi quá trình chỉ hiện ra *một lần*, dù người ta cần đến nó bao nhiêu lần. Cách viết ấy là một cái bảng.

## Mỗi quá trình là một cột {#sec:lca-columns}

Hãy lấy một thế giới nhỏ có ba quá trình. Các con số là số tròn của chúng tôi.

- Một *nhà máy điện* làm ra điện. Với mỗi kilôoát giờ ra khỏi máy phát, chính nó dùng 0,10 kWh cho các bơm của mình. Nó cũng cần 0,010 kg thép, vì các bộ phận của nó mòn đi.
- Một *nhà máy thép* làm ra thép, và cần 2,0 kWh cho mỗi kilôgam.
- Một *xưởng* làm ra sản phẩm mà chúng ta muốn. Với một chiếc, nó dùng 4,0 kWh và 0,50 kg thép.

Hãy viết một cột cho mỗi quá trình và một hàng cho mỗi thứ. Cái gì một quá trình cho ra thì mang dấu cộng, cái gì nó lấy vào thì mang dấu trừ.

::: figure fig:lca-machine {fig=t3-10-table-as-a-machine width=1}
Ba quá trình, ba cột. Các vòng tròn ở dưới cho biết mỗi quá trình phải chạy bao nhiêu lần, để một sản phẩm đi ra và không có gì khác thừa hay thiếu.
:::

Bạn có nhận ra cái bảng này không? Nó là anh em họ của bảng nguyên tử ở F1 (@def:bal-atom-matrix). Ở đó một cột là một chất, một hàng là một nguyên tố, và câu hỏi là: bao nhiêu của mỗi chất, để mọi hàng nguyên tử cho ra số 0? Ở đây một cột là một quá trình, một hàng là một thứ, và câu hỏi vẫn thế: mỗi quá trình phải chạy bao nhiêu lần, để hàng điện và hàng thép cho ra số 0, còn hàng sản phẩm cho ra số một?

::: definition def:lca-inventory (Kiểm kê vòng đời) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Kiểm kê vòng đời** của một bảng cân đối là danh sách mọi thứ đi qua ranh giới hệ thống cho một đơn vị chức năng. Người ta tìm nó bằng một cái bảng: một cột cho mỗi quá trình, một hàng cho mỗi thứ đi từ quá trình này sang quá trình khác. Trước hết tìm xem mỗi quá trình chạy bao nhiêu lần. Rồi cộng tất cả những gì chúng lấy từ thiên nhiên và trả ra thiên nhiên.
:::

Nếu mỗi thứ chỉ có đúng một quá trình làm ra nó, thì có bao nhiêu hàng là có bấy nhiêu số chưa biết. Trong một thế giới tự nuôi được mình, cái bảng khi ấy có một nghiệm và không có nghiệm nào khác. Lát nữa chúng ta sẽ xem giới hạn này.

## Vòng quanh, vòng quanh {#sec:lca-round-and-round}

Xưởng cần thép, nhà máy thép cần điện, và nhà máy điện cần thép. Bắt đầu từ đâu? Từ đâu cũng được. Cứ đi vòng quanh.

::: example ex:lca-loop (Một vòng kín với bút chì)
Phải làm ra bao nhiêu điện và bao nhiêu thép cho một sản phẩm?

*Bắt đầu.* Xưởng cần 4,0 kWh và 0,50 kg.

*Vòng thứ nhất.* Để làm ra 4,0 kWh, nhà máy điện cần 0,40 kWh cho chính nó và 0,040 kg thép. Để làm ra 0,50 kg, nhà máy thép cần 1,0 kWh. Vậy thêm vào 1,40 kWh và 0,040 kg. Các tổng là 5,40 kWh và 0,540 kg.

*Vòng thứ hai.* Bây giờ phải làm ra 1,40 kWh mới và 0,040 kg mới. Việc này cần $0{,}14 + 0{,}08 = 0{,}22$ kWh và 0,014 kg. Các tổng là 5,62 kWh và 0,554 kg.

*Vòng thứ ba.* Thêm $0{,}022 + 0{,}028 = 0{,}05$ kWh: 5,67 kWh.

*Và cứ thế.* Mỗi vòng thêm vào ít hơn nhiều so với vòng trước. Sau bốn vòng, hai chữ số đầu sau dấu phẩy đứng yên: 5,68 kWh và 0,557 kg.

*Cách thứ hai.* Gọi $x$ là tất cả số kilôoát giờ và $y$ là tất cả số kilôgam thép. Hai hàng của cái bảng nói rằng
$$ \qty{0.90}{}\,x - \qty{2.0}{}\,y = \qty{4.0}{}, \qquad y = \qty{0.50}{} + \qty{0.010}{}\,x. $$ {#eq:lca-loop}
Thay phương trình thứ hai vào phương trình thứ nhất: $0{,}90\,x - 1{,}0 - 0{,}020\,x = 4{,}0$, vậy $x = 5{,}0/0{,}88 = 5{,}68$ và $y = 0{,}557$.

*Nhìn lại.* Hai cách cho cùng những con số. Cách thứ nhất cho thấy chuyện gì xảy ra, cách thứ hai ngắn hơn. Chỉ một dòng đã nhảy qua vô số vòng.
:::

::: figure fig:lca-round {fig=t3-10-lca-round-and-round width=1 interactive=lca-round-and-round}
Vòng kín sau hai vòng đi. Trên màn hình, mỗi bước là một vòng. Hãy xem mẩu mới của thanh nhanh chóng mỏng đến mức không còn thấy nữa.
:::

::: figure fig:lca-rounds {fig=t3-10-rounds-stand-still width=1}
Tổng lượng điện đã cần đến sau mỗi vòng. Các bậc màu tím là 1,40; 0,22 và 0,05 kWh.
:::

Vậy câu trả lời cho câu hỏi ở đầu chương là có. Bảng cân đối ấy không bao giờ *dừng hẳn*, nhưng nó *đứng yên*. Vì sao? Vì để làm ra một kilôoát giờ, người ta chỉ cần thêm một lượng ít hơn nhiều so với một kilôoát giờ: 0,10 cho các bơm, và 0,010 kg thép nhân với 2,0, tức 0,020. Cộng lại là 0,12, và phần đi qua nhà máy thép cần hai vòng mới trở về. Vì thế mỗi vòng chỉ bằng khoảng một phần năm vòng trước, và những bậc như vậy thì có hồi kết (@exr:lca-when-does-it-end).

Cũng có thể khác. Giả sử để làm ra một kilôoát giờ lại cần *nhiều hơn* một kilôoát giờ. Khi ấy mỗi vòng sẽ lớn hơn vòng trước, và tổng tăng mãi không thôi. Cái bảng nói điều đó theo cách của nó: nó cho $x$ một con số âm, hoặc không cho con số nào. Đó không phải là một mẹo của phép tính. Một nhà máy điện ăn nhiều hơn phần nó làm ra thì không nuôi được cái xưởng nào.

Có một từ mà bạn đã biết cho trạng thái mà các hàng cho ra số 0. Đó là trạng thái dừng của T1 (@def:mbl-steady-state): không đống thép nào lớn lên trong sân, và cũng không đống nào nhỏ đi.

## Vòng kín đáng giá bao nhiêu {#sec:lca-forgotten}

Có phải tất cả những điều này chỉ dành cho người thích ngăn nắp? Hãy tính carbon dioxide một lần không đi vòng quanh, và một lần có đi. Thế giới nhỏ của chúng ta có 0,4 kg cho một kilôoát giờ, 1,6 kg cho một kilôgam thép và 0,1 kg cho chính cái xưởng.

::: figure fig:lca-forgotten {fig=t3-10-loop-forgotten width=1}
Cùng một sản phẩm. Ở trên, có người chỉ tính những gì cái xưởng cần. Ở dưới, vòng kín đã được tính vào.
:::

Không có vòng kín thì là $0{,}4 \times 4{,}0 + 1{,}6 \times 0{,}50 + 0{,}1 = 2{,}50$ kg. Có nó thì là $0{,}4 \times 5{,}68 + 1{,}6 \times 0{,}557 + 0{,}1 = 3{,}26$ kg. Ai quên vòng kín thì bỏ sót gần một phần tư tổng số. Con số thu được trông vẫn gọn gàng như thế, và không có gì trong nó nói rằng còn thiếu một thứ.

Ngoài đời, khoảng thiếu ấy lớn đến đâu? Nó phụ thuộc vào những gì người ta để lại dưới nhát cắt của cái cây. Một bảng cân đối dựng lên từng quá trình một thì luôn có một nhát cắt, và những gì nằm dưới nhát cắt luôn là *thêm vào*, không bao giờ là bớt đi. Vậy sai số của một nhát cắt có một chiều, và điều đó hiếm gặp. Hãy hỏi về nó khi có hai bảng cân đối đem ra so sánh: cả hai có cắt ở cùng một độ sâu không?

::: figure fig:lca-check-loop {fig=t3-10-check-solve-a-loop width=1}
Một nhà máy điện và một nhà máy nước nuôi lẫn nhau, và một thị trấn lấy 9 kWh. Ở đây thị trấn không lấy nước.
:::

::: check chk:lca-loop (Tự kiểm tra)
1. Hãy đi ba vòng trong @fig:lca-check-loop. Bao nhiêu điện và bao nhiêu nước được làm ra?
2. Bây giờ hãy viết hai hàng, và tìm câu trả lời chính xác.
3. Tổng lượng điện sẽ thiếu bao nhiêu phần trăm nếu quên vòng kín?
:::
