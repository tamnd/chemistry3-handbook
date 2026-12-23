---
title: Tường mềm và cây bút chì
source: content/Q1-quantum-chemistry/02-waves-in-boxes/04-soft-walls-and-a-pencil.md
source_hash: e27adbe0
translator: agent:vi-2026-12
reviewed_by: ""
---

Trong phân tử không có bức tường nào cứng. Các hạt nhân giữ electron lại, và có đủ năng lượng thì electron bỏ đi được. Vậy ta hãy cho cái hộp những bức tường có độ cao hữu hạn. Sàn ở mức không, còn ở ngoài hộp thế năng là 5 eV. Đó là chừng cái giá phải trả để lấy một electron ra khỏi kim loại. Bề rộng vẫn là 1 nm (@fig:box-soft-well). Một cái hộp có tường như thế gọi là một cái *giếng*.

::: figure fig:box-soft-well {fig=q1-02-soft-well width=0.9}
Một cái giếng 1 nm có tường 5 eV. Ở trong, hàm sóng cong về phía trục. Ở ngoài, nó cong ra xa trục. Qua mép, nó đi tiếp mà không nhảy và không gãy.
:::

Các mức của cái giếng này không có công thức gọn gàng nào. Đó không phải là điều không may. Hầu hết các bài toán của cuốn sách này đều thuộc loại ấy, và có một phương pháp không hề bận tâm về chuyện đó. Bạn để phương trình vẽ đường cong, từng bước một, rồi xem nó đi đâu.

## Một bước {#sec:box-one-step}

Hãy cắt đường thẳng thành những bước có bề rộng $s$. Giả sử bạn biết hàm số ở một chỗ, và ở chỗ ngay trước đó. Ở chỗ kế tiếp nó bằng bao nhiêu?

Nếu đường cong đi thẳng, nó sẽ thay đổi thêm một lượng đúng như lần trước. Nhưng nó cong, và độ cong cho biết chính sự thay đổi ấy thay đổi bao nhiêu. Qua một bước, độ dốc thay đổi một lượng bằng độ cong nhân với $s$, và vì thế độ cao thay đổi thêm một lượng bằng độ cong nhân với $s^2$ (@fig:box-one-step-of-the-pencil). Đó là phương pháp từng bước của F1 (@eq:num-euler), dùng hai lần.

::: figure fig:box-one-step-of-the-pencil {fig=q1-02-one-step-of-the-pencil width=0.9}
Từ hai giá trị và một độ cong, ta có giá trị kế tiếp. Đường nét đứt đi thẳng tiếp. Độ cong kéo đường cong ra khỏi nó.
:::

Bây giờ lấy độ cong từ @eq:box-pencil-form, với bước $s = 0{,}05$ nm. Khi đó $26{,}25 \times 0{,}05^2 = 0{,}0656$, và quy tắc cho bút chì có hai dòng:
$$ \text{thay đổi mới} = \text{thay đổi cũ} + \qty{0.0656}{}\,(V - E) \times \text{độ cao}, $$
$$ \text{độ cao mới} = \text{độ cao} + \text{thay đổi mới}. $$ {#eq:box-pencil-rule}

Năng lượng tính bằng eV. Trong giếng, $V - E$ âm, nên sự thay đổi cứ âm thêm mãi, và đường cong quay xuống. Trong tường, $V - E$ dương, và đường cong quay lên.

## Bắt đầu từ đâu {#sec:box-where-to-begin}

Nhìn từ bên trái hay từ bên phải thì cái giếng vẫn như nhau. Các hàm sóng của nó vì thế cũng vậy, có khác thì chỉ khác dấu. Hàm thấp nhất không có nút nào, và ngọn đồi của nó nằm ở giữa. Vậy hãy đặt $x = 0$ ở giữa và bắt đầu từ đó, với độ cao 1 và độ dốc bằng không. Độ cao chọn sao cũng được, vì lát nữa ta có thể chuẩn hoá. Chỉ còn phải làm một nửa cái giếng.

Có một chi tiết lúc khởi đầu. Ở giữa, đường cong nằm ngang, và bước đầu tiên bắt đầu ngay ở đó chứ không phải trước đó nửa bước. Vì thế thay đổi đầu tiên chỉ nhận *một nửa* độ cong. Và có một chi tiết ở mép. Chỗ $x = 0{,}50$ nm nửa thuộc giếng, nửa thuộc tường, nên ở đó ta lấy $V = 2{,}5$ eV.

::: example ex:box-pencil (Mười bước bằng bút chì)
Ta đoán một năng lượng. Tường cứng cho 0,376 eV. Tường mềm để lại nhiều chỗ hơn, nên mức thấp hơn. Hãy thử $E = 0{,}27$ eV. Khi đó, ở trong giếng, mỗi bước thêm $0{,}0656 \times (-0{,}27) = -0{,}0177$ lần độ cao.

| Bước | $x$, nm | Độ cao | Độ cong thêm vào | Thay đổi mới |
| ---: | ---: | ---: | ---: | ---: |
| 0 | 0,00 | 1,0000 | −0,0089 | −0,0089 |
| 1 | 0,05 | 0,9911 | −0,0176 | −0,0264 |
| 2 | 0,10 | 0,9647 | −0,0171 | −0,0435 |
| 3 | 0,15 | 0,9212 | −0,0163 | −0,0598 |
| 4 | 0,20 | 0,8614 | −0,0153 | −0,0751 |
| 5 | 0,25 | 0,7863 | −0,0139 | −0,0890 |
| 6 | 0,30 | 0,6972 | −0,0124 | −0,1014 |
| 7 | 0,35 | 0,5959 | −0,0106 | −0,1119 |
| 8 | 0,40 | 0,4839 | −0,0086 | −0,1205 |
| 9 | 0,45 | 0,3634 | −0,0064 | −0,1270 |
| 10 | 0,50 | 0,2364 | +0,0346 | −0,0924 |

Lấy dòng 1 làm ví dụ: độ cao là $1 - 0{,}0089 = 0{,}9911$. Độ cong thêm vào $-0{,}0177 \times 0{,}9911 = -0{,}0176$, và thay đổi trở thành $-0{,}0089 - 0{,}0176 = -0{,}0264$ (chúng tôi giữ thêm một chữ số).

Đến dòng 10 thì dấu đảo lại. Đường cong đã tới tường với độ cao 0,24. Ở đó nó *không* bằng không.
:::

::: figure fig:box-pencil-table {fig=q1-02-pencil-table width=0.9}
Một dòng của bảng, tháo rời ra. Hai số đến từ dòng trên, một số tính từ độ cao, và hai số đi tiếp xuống dòng dưới.
:::

Hãy cầm bút chì và tự làm các dòng từ 1 đến 5. Chỉ mất vài phút, và sau đó phương trình sóng không còn là một công thức để ngắm nữa. Nó là một quy tắc cho biết phải làm gì tiếp theo.

## Quá thấp, quá cao {#sec:box-too-low-too-high}

Hãy đi tiếp vào tường. Ở đó mỗi bước thêm $0{,}0656 \times 4{,}73 = 0{,}310$ lần độ cao. Với $E = 0{,}27$ eV, đường cong hạ xuống 0,079 ở 0,65 nm. Rồi nó quay lên và không trở lại nữa: 0,19 ở 0,80 nm, 1,6 ở 1,00 nm. Càng ra xa giếng, người ta sẽ càng hay gặp một electron như thế. Không có cách nào cho hàm số này một diện tích bằng một. Nó không phải là một trạng thái.

Vậy hãy thử 0,28 eV. Đường cong cong hơn một chút ở trong giếng, đến tường thấp hơn và dốc hơn, rồi cắt trục ở 0,65 nm. Sau đó nó chạy vọt xuống dưới: −0,21 ở 0,80 nm và −2,0 ở 1,00 nm (@fig:box-shoot-too-low-too-high). Nó cũng không phải là một trạng thái.

::: figure fig:box-shoot-too-low-too-high {fig=q1-02-shoot-too-low-too-high width=0.97}
Ba năng lượng thử trong cái giếng có tường 5 eV, tính theo quy tắc của bút chì. Thấp quá thì đường cong chạy vọt lên trên. Cao quá thì nó chạy vọt xuống dưới. Ở giữa có một năng lượng mà đường cong của nó nằm xuống trục.
:::

Ở khoảng giữa 0,27 và 0,28 có một năng lượng mà với nó đường cong không làm cả hai điều ấy. Nó hạ xuống và nằm yên. Năng lượng này chính là mức. Ở 0,80 nm, hai lần thử có độ cao 0,189 và −0,211, vậy số không nằm ở 47 phần trăm quãng đường từ số này sang số kia: 0,2747 eV.

*Vì sao chỉ một vài năng lượng được phép?* Câu trả lời ở đây. Không có định luật nào cấm các năng lượng khác. Với năng lượng nào phương trình cũng có một đường cong, nhưng gần như mọi đường cong ấy đều chạy vọt đi. Chỉ với vài năng lượng, đường cong mới vừa với thế giới ở cả hai đầu (@fig:box-find-the-level).

::: figure fig:box-find-the-level {fig=q1-02-find-the-level width=0.9 interactive=find-the-level}
Đường cong cho một năng lượng thử. Trên trang web, bạn đổi năng lượng cho đến khi cái đuôi nằm xuống. Bạn sẽ không trúng thật đúng, và ra xa hơn thì đường cong lại chạy vọt đi. Máy tính cũng khổ sở y như vậy.
:::

Bút chì tốt đến đâu? Với cái giếng này, phép tính chính xác cho 0,2718 eV. Ta cao hơn 1 %. Đó là tại độ dài của bước. Với bước 0,10 nm, sai số là 3,5 %, còn với bước 0,025 nm thì nó là 0,26 %. Bước ngắn đi một nửa thì sai số còn chừng một phần tư.

## Mọi mức của cái giếng {#sec:box-soft-levels}

Mức kế tiếp có một nút ở giữa. Vậy ở đó hãy bắt đầu với độ cao bằng không và một độ dốc nào đó, rồi dùng vẫn quy tắc ấy. Sau nữa là một hàm có hai nút, lại xuất phát nằm ngang, và cứ thế. @fig:box-levels-hard-and-soft cho kết quả, tính với bước nhỏ.

::: figure fig:box-levels-hard-and-soft {fig=q1-02-levels-hard-and-soft width=0.9}
Các mức của cái hộp 1 nm. Bên trái có tường cứng, bên phải có tường 5 eV. Mức nào của tường mềm cũng thấp hơn, và chỉ có bốn mức. Trên đỉnh tường, năng lượng nào cũng được phép. Hình tính ra.
:::

| Mức | Tường cứng, eV | Tường 5 eV, eV | Xác suất ở ngoài giếng |
| ---: | ---: | ---: | ---: |
| 1 | 0,376 | 0,272 | 0,008 |
| 2 | 1,504 | 1,077 | 0,035 |
| 3 | 3,384 | 2,379 | 0,092 |
| 4 | 6,016 | 4,059 | 0,23 |

Có ba điều để thấy. Thứ nhất, mức nào cũng thấp hơn người anh em có tường cứng của nó. Sóng ngấm một chút vào tường, nên nó có nhiều chỗ hơn và cong ít hơn. Thứ hai, chỉ có bốn mức. Electron có hơn 5 eV thì không bị giữ lại. Ở ngoài, đường cong của nó cũng dao động chứ không chạy vọt đi, nên với nó, năng lượng *nào* cũng được phép. Zhu và Singh đã hỏi sinh viên nhiều lớp về những cái giếng kiểu này, và chừng 40 % nghĩ rằng cái giếng có tường hữu hạn chỉ có các mức rời nhau [@zhu2012]. Thứ ba, mức càng cao thì electron càng hay ở ngoài.

::: remark
**Rốt cuộc có công thức nào không?** Riêng với cái giếng này, bạn có thể tự tay khớp một hàm cosin ở trong với một đường giảm dần ở ngoài. Chúng chỉ khớp khi $\frac{\pi L}{\lambda}\tan\frac{\pi L}{\lambda} = \frac{\kappa L}{2}$, với $\kappa$ sẽ gặp ở mục sau. Cách này cho mức 1 và mức 3. Với mức 2 và mức 4 thì lấy hàm sin, và có một công thức thứ hai cùng kiểu. Bạn vẫn phải thử để tìm ra năng lượng. Chỉ cần đổi hình dạng của sàn một chút là mất luôn cả điều này. Bút chì thì không hề gì.
:::

::: check chk:box-pencil
1. Trong @fig:box-check-runaway có một đường cong trong giếng chạy vọt lên trên. Nó không có nút nào. Năng lượng quá cao hay quá thấp?
2. Một đường khác trong hình ấy có một nút và chạy vọt xuống dưới. Năng lượng của nó nằm giữa hai mức nào?
3. Hãy nâng tường lên 10 eV. Mức thấp nhất đi lên hay đi xuống? Nó phải nằm giữa hai số nào?
4. Ở dòng 10 của bảng, ta đã dùng 2,5 eV. Nếu bạn quên điều đó và dùng 0 thì có gì thay đổi?
:::

::: figure fig:box-check-runaway {fig=q1-02-check-runaway width=0.95}
Dùng cho câu hỏi thứ nhất và thứ hai. Hai đường cong ứng với hai năng lượng thử trong một cái giếng.
:::
