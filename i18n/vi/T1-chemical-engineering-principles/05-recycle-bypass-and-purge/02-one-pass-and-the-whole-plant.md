---
title: Một lượt và cả nhà máy
source: content/T1-chemical-engineering-principles/05-recycle-bypass-and-purge/02-one-pass-and-the-whole-plant.md
source_hash: b3702912
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy đi theo một phân tử nitơ. Nó qua cổng, qua điểm trộn rồi vào thiết bị phản ứng. Ở đó khả năng phản ứng của nó là một phần năm. Lần này nó không gặp may. Thế là nó ra khỏi thiết bị phản ứng, đi qua chỗ ammonia được lấy ra, rồi vòng lại. Bây giờ khả năng của nó là bao nhiêu?

Vẫn một phần năm, như lần trước. Phân tử không nhớ là mình đã đến đây. Chẳng có hàng nào để nó xếp và nhích dần lên cả.

## Năm vòng và mười vòng {#sec:rec-five-rounds}

::: figure fig:rec-rounds-add-up {fig=t1-05-rounds-add-up width=1 interactive=rec-follow-one-through-the-loop}
Phần khí đã phản ứng sau mỗi vòng, khi mỗi lượt có một phần năm phản ứng. Hình động cho một trăm phân tử đi vòng, và bạn dõi theo một phân tử được đánh dấu.
:::

::: example ex:rec-follow-one (Sau năm vòng đã dùng được bao nhiêu?)
*Câu hỏi.* Mỗi lượt, 20 phần trăm lượng khí vào thiết bị phản ứng sẽ phản ứng. Phần chưa phản ứng quay lại hết. Sau 5 vòng, một mẻ khí mới đã dùng được bao nhiêu phần? Sau 10 vòng thì sao?

*Đừng đếm phần phản ứng. Hãy đếm phần còn lại.* Sau một vòng còn 0,80 của mẻ. Sau hai vòng còn 0,80 của số ấy: $0{,}80 \times 0{,}80 = 0{,}64$. Sau năm vòng còn
$$ \qty{0.80}{}^5 = \qty{0.328}{} $$
tức là đã dùng 67,2 phần trăm. Sau mười vòng còn $0{,}80^{10} = 0{,}107$, và đã dùng 89,3 phần trăm.

*Kiểm tra bằng từng phần.* Lượng phản ứng ở các vòng 1 đến 5 là 20; 16; 12,8; 10,24 và 8,192 phần trăm của mẻ. Cộng lại được 67,2 phần trăm. Khớp, mà phép cộng này trước đó ta chưa dùng đến.
:::

Có phải bạn đã nghĩ sau năm vòng sẽ được 100 phần trăm, vì năm lần 20 là 100? Vòng đầu có 20 phần trăm phản ứng. Vòng thứ hai là 20 phần trăm *của phần quay lại*, và phần ấy ít hơn. @fig:rec-rounds-add-up cho thấy các bước ngắn dần. Đường ấy tới gần 100 phần trăm bao nhiêu cũng được, chỉ có điều càng gần thì càng tốn nhiều vòng.

::: figure fig:rec-thousand-molecules {fig=t1-05-thousand-molecules width=1}
Một nghìn phân tử cùng đi vào. Các cột cho biết bao nhiêu phân tử phản ứng ở mỗi vòng.
:::

Một phân tử cần bao nhiêu vòng? @fig:rec-thousand-molecules có một nghìn phân tử. Hai trăm phân tử phản ứng ngay ở vòng đầu. Khoảng chín phân tử mãi đến vòng 15 mới phản ứng, và có những phân tử còn muộn hơn. Không có con số cố định, nhưng có một số trung bình, và số ấy là 5. Nó hợp với khả năng một phần năm: gieo xúc xắc thì trung bình phải gieo sáu lần mới được mặt sáu.

## Hai con số cho một nhà máy {#sec:rec-two-shares}

Giờ thì bạn hiểu vì sao hai người trong cùng một nhà máy có thể cãi nhau vì một con số. Người này nói: "Ta dùng được một phần năm." Người kia nói: "Ta dùng được chín phần mười." Cả hai đều đúng. Họ vẽ hai đường bao khác nhau.

::: figure fig:rec-two-conversions {fig=t1-05-two-conversions width=1}
Hai đường bao cho cùng một nhà máy. Đường nhỏ vòng quanh thiết bị phản ứng, đường lớn vòng quanh tất cả. Mỗi đường có con số riêng.
:::

::: definition def:rec-single-pass-conversion (Độ chuyển hoá một lượt) {lean="none: định nghĩa một tỉ số, không có gì để chứng minh"}
**Độ chuyển hoá một lượt** là độ chuyển hoá tính theo đường bao quanh thiết bị phản ứng: lượng đã dùng trong thiết bị phản ứng, chia cho lượng đi vào thiết bị ấy. *Độ chuyển hoá toàn phần* thì tính theo đường bao quanh cả nhà máy: lượng đã dùng trong nhà máy, chia cho lượng đi vào cùng nguyên liệu mới.
:::

Lượng đã dùng ở hai bên là một (@fig:rec-two-conversions). Nó được dùng trong thiết bị phản ứng chứ không ở đâu khác. Chỗ khác nhau là số nằm dưới. Nhà máy của ta dùng 90 mol. Trước thiết bị phản ứng có 450 mol nitơ và hydrogen, và $90/450 = 0{,}20$. Trong khí mới có 99 mol, và $90/99 = 0{,}91$.

Từ đây trở đi, $X$ là độ chuyển hoá một lượt, trừ khi có ghi thêm chữ khác bên cạnh. Hễ ai đưa cho bạn một độ chuyển hoá mà không nói là của cái gì, hãy hỏi lại.

Một bài trên Wikipedia cho biết trong các nhà máy ammonia, mỗi lượt được khoảng 15 phần trăm, còn cả nhà máy được khoảng 97 phần trăm [@wikipediahaberprocess2026]. Con số 20 phần trăm của chúng tôi là một số tròn cùng loại.

## Khi mỗi vòng mất một ít {#sec:rec-little-lost}

Từ đầu đến giờ, mọi thứ đều quay lại. Bây giờ hãy để mỗi vòng thất thoát một ít. Trong phần khí chưa phản ứng, phần $r$ quay lại, còn thì mất hẳn. Chẳng hạn $r = 0{,}975$ nghĩa là cứ 40 phần thì 1 phần đi mất.

::: theorem thm:rec-rounds (Cả nhà máy dùng được bao nhiêu)
Một nhà máy ở trạng thái dừng. Mỗi lượt, phần $X$ của lượng đi vào thiết bị phản ứng sẽ phản ứng, với $0 < X \leq 1$, và phần $r$ của lượng còn lại quay về, với $0 \leq r \leq 1$. Khi đó nhà máy dùng được
$$ X_\mathrm{plant} = \frac{X}{1 - (1 - X)\,r} $$ {#eq:rec-rounds}
của nguyên liệu mới.
:::

::: lean thm:rec-rounds
**Máy tính đã kiểm tra điều này.** Lean kiểm tra rằng vòng ở trạng thái dừng có đúng một dòng đi vào thiết bị phản ứng, và khi đó nhà máy dùng được phần ở @eq:rec-rounds. Tổng của lượng phản ứng trong tất cả các vòng, vòng này sau vòng kia, cho cùng con số ấy. Việc các phần $X$ và $r$ như nhau ở mỗi vòng thì đưa vào làm giả thiết.
:::

Công thức này từ đâu ra? Cho một mol nguyên liệu mới đi vào, và gọi $n$ là lượng vào thiết bị phản ứng. Đó là một mol mới cộng với phần quay lại: $n = 1 + r\,(1 - X)\,n$. Vậy $n = 1/(1 - (1 - X)\,r)$. Thiết bị phản ứng dùng $Xn$, và đó chính là @eq:rec-rounds.

Hãy thử hai đầu. Với $r = 0$ thì không có gì quay lại, và nhà máy dùng được $X$, đúng bằng một lượt. Với $r = 1$ thì tất cả quay lại, và nhà máy dùng hết sạch, dù $X$ nhỏ đến đâu. Một thiết bị phản ứng kém đặt trong một vòng thật kín sẽ dùng hết khí của mình. Cái giá phải trả là gì? Dòng $n$ phình to. Với $X = 0{,}2$ nó gấp 5 lần nguyên liệu mới, và với $X = 0{,}02$ thì gấp đến 50 lần. Mọi ống, bơm và lò sưởi trong vòng đều phải làm to cho vừa dòng ấy.

Với $X = 0{,}2$ và $r = 0{,}975$, nhà máy dùng được
$$ \frac{\qty{0.2}{}}{1 - \qty{0.8}{} \times \qty{0.975}{}} = \frac{\qty{0.2}{}}{\qty{0.22}{}} = \qty{0.909}{} , $$
tức là chín phần mười. Vậy là đủ cả hai con số trong câu hỏi mở đầu chương.

## Sao không dùng nhiều hơn trong một lượt? {#sec:rec-why-not-more}

::: figure fig:rec-why-not-more-in-one-pass {fig=t1-05-why-not-more-in-one-pass width=1}
Những gì chương này coi là đã cho, và lí do của chúng nằm ở đâu.
:::

Có thể bạn hỏi: sao không ai xây một thiết bị phản ứng dùng hết khí ngay trong một lần? Câu hỏi hay, nhưng một phép cân bằng không trả lời được. Phép cân bằng cho biết từ 20 phần trăm thì suy ra điều gì. Nó không cho biết 20 phần trăm ấy từ đâu mà có (@fig:rec-why-not-more-in-one-pass). Có những phản ứng dừng lại giữa chừng, vì sản phẩm biến ngược trở lại cũng nhanh như lúc nó sinh ra. Tập P2 nói về điều này ở Chương 5. Còn nhà máy thật được xây thế nào thì Tập T4 sẽ kể.

::: figure fig:rec-check-two-conversions {fig=t1-05-check-two-conversions width=1}
Câu hỏi tự kiểm tra. Bốn câu nói về nhà máy. Mỗi câu nói đến đường bao nào, đường nhỏ hay đường lớn?
:::

::: check chk:rec-one-pass
1. Trả lời câu hỏi của @fig:rec-check-two-conversions.
2. Mỗi lượt có một nửa lượng khí phản ứng, và phần còn lại quay về hết. Sau ba vòng đã dùng được bao nhiêu phần?
3. Một phân tử đã đi chín vòng mà chưa phản ứng. Ở vòng thứ mười, khả năng của nó là bao nhiêu, với $X = 0{,}20$?
4. Một nhà máy có $X = 0{,}10$, và không mất gì. Nó dùng được bao nhiêu phần nguyên liệu mới, và lượng vào thiết bị phản ứng gấp mấy lần nguyên liệu mới?
:::
