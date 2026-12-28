---
title: Những điểm nào được ở lại
source: content/P8-surface-and-colloid-chemistry/06-layers-on-layers/04-which-points-may-stay.md
source_hash: 5bf05d18
translator: agent:vi-2026-12
reviewed_by: ""
---

Ta đã lấy các điểm từ 0,05 đến 0,30 mà không nói vì sao. Cũng chẳng ai hỏi. *Diện tích sẽ ra sao khi có người lấy những điểm khác?*

## Dời hai đầu {#sec:bet-move-the-ends}

Hãy lấy lại silica và chọn bốn cửa sổ.

| Cửa sổ | Số điểm | $C$ | $R^2$ | Diện tích, m²/g |
| :--- | ---: | ---: | ---: | ---: |
| 0,05 đến 0,30 | 9 | 20,8 | 0,9998 | 217 |
| 0,05 đến 0,20 | 7 | 21,1 | 0,9994 | 216 |
| 0,02 đến 0,25 | 10 | 25,4 | 0,997 | 209 |
| 0,01 đến 0,10 | 5 | 62,7 | 0,991 | 164 |

Vẫn những điểm ấy, vẫn phương trình ấy. Đường nào trông cũng thẳng. Vậy mà diện tích cuối cùng bé hơn diện tích đầu tiên một phần tư. *Một đường thẳng đi qua những điểm không thuộc về phương trình vẫn cứ là một đường thẳng.*

::: figure fig:bet-choose {fig=p8-06-choose-the-window interactive=which-points-may-stay width=1}
Silica ở dạng thẳng, với hai đầu mà bạn có thể dời. Trên trang web, diện tích, $C$ và bốn quy tắc thay đổi theo tay bạn. Trên trang in, bạn thấy hai cửa sổ.
:::

Với silica, lựa chọn hợp lí nào cũng tốt. Không phải chất rắn nào cũng dễ tính như vậy. Đây là một zeolite, một tinh thể có những lỗ chỉ rộng hơn một phân tử đôi chút.

::: example ex:bet-zeolite (Một đường thẳng thân thiện với một đáp án sai)
*Câu hỏi.* Nitơ trên zeolite NaY [@pygaps2026] trong cửa sổ thường dùng, từ 0,05 đến 0,30: kết quả là gì?

*Tính.* Đường thẳng có độ dốc 0,166 và tung độ gốc $-0{,}0023$ g/mmol, với $R^2 = 0{,}997$. Vậy $n_\mathrm{m} = 6{,}11$ mmol/g, diện tích là 596 m²/g, và $C = -71$.

*Kiểm tra.* $C$ là thương của hai hằng số cân bằng. Cả hai đều dương (@sec:bet-what-c-tells). Một $C$ âm không có nghĩa gì.

*Ý nghĩa.* Chương trình đã in ra một diện tích có ba chữ số và $R^2 = 0{,}997$. Con số ấy đáng vứt đi. Một cửa sổ khác, từ 0,002 đến 0,035, cho $C$ = 8100 và 701 m²/g.
:::

## Một *C* âm {#sec:bet-negative-c}

Sao một đường thẳng lại làm được thế? Hãy nhìn @fig:bet-negative-c. Các điểm đi lên dốc đến nỗi đường thẳng cắt trục hoành ở bên phải số 0. Khi ấy tung độ gốc của nó nằm dưới 0.

::: figure fig:bet-negative-c {fig=p8-06-negative-c width=1}
Zeolite ở dạng thẳng, trong cửa sổ thường dùng. Đường thẳng đi trúng các điểm và cắt trục tung ở dưới 0. Phải: chính góc ấy, phóng to nhiều lần.
:::

Ở $x = 0{,}05$, các chỗ ngồi của zeolite này đã đầy từ lâu. Trong lỗ không có chỗ cho lớp thứ hai, và đường cong chỉ còn nhích lên rất chậm. Vậy những điểm này chẳng biết gì về việc lớp thứ nhất đã đầy như thế nào. Ta vẫn cứ hỏi chúng, và chúng vẫn trả lời. *Một phép khớp không biết từ chối.* Bạn phải làm việc đó.

## Câu nói đằng sau quy tắc {#sec:bet-the-sentence}

Có dấu hiệu nào báo trước cho ta, ngay khi chưa vẽ đường thẳng không? Có, và nó ẩn trong phép suy dẫn. Từ @eq:bet-floors ta có

$$ n\,(1-x) = n_\mathrm{m}\,\theta_1. $$ {#eq:bet-rouquerol}

Hãy đọc chậm. Bên trái là hai số đo được. Bên phải là phần chỗ có ít nhất một phân tử. Khi áp suất tăng, phần này chỉ có thể tăng. Vậy $n(1-x)$ cũng phải tăng. *Nếu nó giảm, thì phương trình nói rằng các chỗ ngồi trống dần ra trong khi khí vẫn vào thêm.* Điều đó vô lí. Vậy ở đó phương trình không còn đúng, và cửa sổ phải kết thúc trước nơi ấy.

::: figure fig:bet-rouquerol {fig=p8-06-rouquerol-curve width=1}
Tích $n(1-x)$ của ba chất rắn, mỗi tích chia cho giá trị lớn nhất của nó. Silica đi lên đến 0,34, than đến 0,09 và zeolite đến 0,035. Bên phải đỉnh của mỗi đường, không điểm nào được ở lại.
:::

Ý này là của Rouquerol và các đồng nghiệp. Một nghiên cứu của nhiều phòng thí nghiệm dùng nó làm quy tắc đầu tiên trong bốn quy tắc [@osterrieth2022].

::: law law:bet-window-rules (Bốn quy tắc cho cửa sổ) {lean="none: quy tắc của một nghề, không phải định luật của tự nhiên"}
Chỉ khớp đường thẳng BET với những điểm mà cả bốn điều sau đều đúng.

1. Tích $n(1-x)$ tăng từ mỗi điểm sang điểm kế tiếp.
2. $C$ dương.
3. Lượng $n_\mathrm{m}$ tính ra nằm giữa điểm đầu và điểm cuối của cửa sổ.
4. Áp suất mà ở đó đường cong đo được có lượng $n_\mathrm{m}$ khớp với $x_\mathrm{m} = 1/(1+\sqrt{C})$. Chúng ta đòi hỏi trong vòng 20 phần trăm.
:::

Quy tắc 3 và 4 chỉ là lẽ thường. Muốn biết lớp thứ nhất đầy ở đâu, bạn phải có điểm ở cả hai phía của nơi ấy. Cửa sổ từ 0,01 đến 0,10 của silica phạm quy tắc 3. Nó nói 1,68 mmol/g, mà điểm cuối của nó chỉ có 1,63. Nó kể về một nơi mà nó chưa từng thấy.

::: figure fig:bet-four-rules {fig=p8-06-four-rules width=1}
Mỗi quy tắc cùng với lí do của nó, và với một cửa sổ của chương này đã phạm nó.
:::

Đây không phải là định luật của tự nhiên. Đây là quy tắc của một nghề, như bốn đồng xu để thử cái cân. Chúng chặn được những điều tệ nhất, nhưng không chọn thay bạn.

## Bốn chất rắn, bốn cửa sổ {#sec:bet-four-solids}

::: figure fig:bet-four-windows {fig=p8-06-windows-of-four-solids width=1}
Nơi các quy tắc cho phép bạn làm việc. Cửa sổ thường dùng từ 0,05 đến 0,30 hợp với silica và MCM-41. Với than và zeolite, nó nằm gần như trọn ở phía sai.
:::

::: example ex:bet-carbon (Hai cửa sổ được phép)
*Câu hỏi.* Một loại than có lỗ nhỏ, trong cửa sổ thường dùng, cho $C = -91$ và 970 m²/g. Tích $n(1-x)$ của nó có đỉnh ở 0,093. Nó có diện tích bao nhiêu?

*Tính.* Cửa sổ từ 0,01 đến 0,05 giữ cả bốn quy tắc. Nó cho $C = 449$ và 1092 m²/g. Cửa sổ từ 0,005 đến 0,05 cũng giữ cả bốn, với $C = 532$ và 1082 m²/g. Còn từ 0,01 đến 0,093 thì được 1111 m²/g.

*Kiểm tra.* Từ 0,002 đến 0,02 có tốt hơn không, vì nó ở xa đỉnh hơn? Nó cho 1007 m²/g và phạm quy tắc 3 và 4.

*Ý nghĩa.* Ba cửa sổ trung thực và ba đáp án, từ 1082 đến 1111. Các quy tắc thu hẹp lựa chọn. Chúng để lại một phần cho bạn.
:::

Các quy tắc có chặn được mọi cửa sổ xấu không? Không. Một chất rắn tên là MCM-41 có những mao quản giống hệt nhau, và ở $x$ gần 0,33 chúng đầy lên trong một bước nhảy. Trong @sec:bet-lab62-found bạn sẽ gặp một cửa sổ trùm qua bước nhảy này, giữ cả bốn quy tắc, mà vẫn cao quá 15 phần trăm. Ở đó $R^2$ tụt xuống 0,95, và hình vẽ cho thấy bước nhảy ngay lập tức. *Vậy hãy nhìn đường cong trước, rồi đến các quy tắc, và sau cùng mới đến $R^2$.*

Có một trường hợp ta có thể đối chiếu với tài liệu. LiChrospher Si-1000 là một loại silica có mao quản rộng, được dùng làm chất chuẩn. Giá trị trong tệp là 26,1 m²/g [@pygaps2026]. Các cửa sổ từ 0,05 đến 0,30, đến 0,25 và đến 0,20 cho 25,8; 26,2 và 26,4. Chỉ cửa sổ cuối giữ cả bốn quy tắc. *Trên một chất rắn dễ tính, phương pháp tốt đến khoảng 1 phần trăm.*

::: check chk:bet-window
1. Một phép khớp cho $n_\mathrm{m} = 3{,}2$ mmol/g, và cửa sổ chạy từ 1,1 đến 2,9 mmol/g. Quy tắc nào bị phạm?
2. Một phép khớp cho $C = 25$. Đường cong phải có lượng $n_\mathrm{m}$ ở $x$ nào?
3. Lượng khí đi từ 8,4 mmol/g ở $x = 0{,}24$ lên 8,7 ở 0,31. Cả hai điểm có được ở lại không?
4. Có người viết: "Diện tích BET 596 m²/g, $R^2 = 0{,}997$." Con số nào bạn sẽ hỏi trước tiên?
:::
