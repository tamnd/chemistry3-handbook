---
title: Bao nhiêu quyền kiểm soát
source: content/B2-metabolism-and-bioenergetics/13-traffic-lights/04-how-much-control.md
source_hash: 17906d87
translator: agent:vi-2026-12
reviewed_by: ""
---

Người ta thích hỏi *cái* bước nào định nhịp. Bây giờ ta hỏi một câu hay hơn. Nếu bạn thay đổi một bước một chút, cả dòng chảy thay đổi bao nhiêu? Câu trả lời là một con số, và bạn tính được nó cho từng bước.

## Một hàng cổng {#sec:trf-row-of-gates}

Hãy lấy cái hàng đơn giản nhất mà vẫn cư xử như một con đường chuyển hoá. Ba bước dẫn từ một chỗ xuất phát có lượng cố định $S_0$ đến một chỗ cuối không giữ lại gì. Mỗi bước đủ gần chỗ nghỉ để tốc độ của nó tăng theo mức sụt qua nó, và theo lượng enzyme của nó. Ta viết *trở lực* của nó là $R_i$: một cái cổng rộng gấp bốn có trở lực bằng một phần tư.

Một thông lượng $J$ chạy qua cả ba. Vậy các mức sụt là $JR_1$, $JR_2$ và $JR_3$, và cộng lại chúng làm thành cả cú rơi từ $S_0$ xuống không:
$$ J = \frac{S_0}{R_1 + R_2 + R_3}. $$ {#eq:trf-row}

Đó là công thức của ba điện trở mắc nối tiếp, hay của ba dải giấy đặt nối đuôi nhau.

::: example ex:trf-three-gates (Ba cái cổng)
Các độ rộng là 1, 4 và 4, còn các trở lực là 12, 3 và 3. Chỗ xuất phát ở mức 180 đơn vị. Thông lượng là bao nhiêu? Là bao nhiêu khi cổng thứ nhất rộng gấp đôi? Và khi cổng thứ hai rộng gấp đôi?

*Lời giải.* Lúc đầu: $J = 180/(12+3+3) = 10$. Cổng thứ nhất rộng gấp đôi: $180/(6+3+3) = 15$. Cổng thứ hai rộng gấp đôi: $180/(12+1{,}5+3) = 10{,}9$.

*Kiểm tra.* Cổng thứ hai nhẹ cân hơn, nhưng không phải là không có gì. Ở lần thay đổi thứ nhất, trở lực giảm 6 trên 18, tức một phần ba. Trở lực bớt một phần ba thì dòng chảy thành $3/2$.
:::

Đây là lời đáp cho câu hỏi ở đầu chương: đáp án B, thêm một nửa. Cổng hẹp không phải là cổng duy nhất trong hàng. Khi nó mở ra, hai cổng kia bắt đầu nặng cân hơn.

::: example ex:trf-never-more-than-three (Một cái cổng không còn là cổng)
Hãy làm cổng thứ nhất rộng bao nhiêu tuỳ thích. Thông lượng lớn được đến đâu?

*Lời giải.* Trường hợp tốt nhất là $R_1 = 0$. Khi ấy $J = 180/(3+3) = 30$, gấp ba lúc đầu. Có gấp một triệu lần enzyme cho bước 1 cũng không được hơn.

*Kiểm tra.* Với enzyme gấp 10 lần, $R_1 = 1{,}2$ và $J = 180/7{,}2 = 25$. Riêng lần gấp mười đầu tiên đã mang về phần lớn những gì có thể được.
:::

::: figure fig:trf-ten-times {fig=b2-13-ten-times-the-enzyme width=1 interactive=widen-a-gate}
Thông lượng theo lượng của một enzyme, cho cổng thứ nhất và cho cổng thứ hai. Đường cong nào cũng uốn và đi về một đoạn cuối nằm ngang. Đường nét đứt là điều mà câu "thêm bao nhiêu enzyme thì thêm bấy nhiêu sản phẩm" sẽ cho. Tính từ hàng cổng.
:::

## Một con số cho quyền kiểm soát {#sec:trf-control}

@fig:trf-ten-times có những đường cong dốc và những đường cong nằm ngang. Độ dốc tại chỗ tế bào đang đứng là con số mà ta muốn. Ta lấy nó theo phần trăm, để không còn đơn vị nào.

::: definition def:trf-control-coefficient (Hệ số kiểm soát thông lượng) {lean="none: một định nghĩa; giá trị của nó cho hàng cổng là một thương của các trở lực"}
**Hệ số kiểm soát thông lượng** $C_i$ của bước $i$ cho biết thông lượng thay đổi bao nhiêu phần trăm khi enzyme của bước ấy tăng thêm một phần trăm, và ta không động tay vào thứ gì khác:
$$ C_i = \frac{\text{thay đổi của } J \text{ tính bằng phần trăm}}{\text{thay đổi của enzyme } i \text{ tính bằng phần trăm}} \quad \text{cho một thay đổi nhỏ.} $$ {#eq:trf-control}
:::

Một bước có $C = 1$ thì giữ toàn quyền kiểm soát. Một bước có $C = 0$ thì không có chút nào. Trong hàng của chúng ta, con số này dễ tìm. Thêm một phần trăm enzyme $i$ thì $R_i$ nhỏ đi một phần trăm. Khi ấy tổng các trở lực giảm theo phần mà $R_i$ chiếm trong đó. Vậy
$$ C_i = \frac{R_i}{R_1 + R_2 + R_3}. $$ {#eq:trf-share}

Với 12, 3 và 3 thì được 0,67; 0,17 và 0,17. Cổng hẹp giữ hai phần ba quyền kiểm soát, và các cổng rộng giữ phần còn lại. Bây giờ hãy mở cổng thứ nhất rộng gấp đôi. Các phần thành 0,50; 0,25 và 0,25 (@fig:trf-control-shared). Quyền kiểm soát đã *dời chỗ*, dù chẳng ai chạm vào cổng 2 và cổng 3.

::: figure fig:trf-control-shared {fig=b2-13-control-is-shared width=1}
Quyền kiểm soát của ba cái cổng, trước và sau khi cổng thứ nhất mở rộng gấp đôi. Cả hai lần, ba phần đều lấp đầy cùng một thanh. Tính ra.
:::

::: law law:trf-sum-of-control (Các quyền kiểm soát cộng lại bằng một) {evidence=lab:trf-strips-in-a-row lean="none: với hàng cổng, đó là một tổng của các phần; phát biểu tổng quát không được dùng đến"}
Trong một con đường ở trạng thái dừng, nơi mỗi tốc độ tỉ lệ với lượng enzyme của nó, các hệ số kiểm soát thông lượng của mọi bước cộng lại bằng 1:
$$ C_1 + C_2 + \dots + C_n = 1. $$ {#eq:trf-sum}
:::

Với hàng cổng, bạn thấy điều này trong @eq:trf-share: các phần của một tổng thể cộng lại thành tổng thể. Với các định luật tốc độ khác thì có một lập luận ngắn hơn. Hãy cho tế bào thêm một phần trăm *mọi* enzyme. Khi ấy, ở cùng các lượng, mọi tốc độ tăng một phần trăm. Không có gì dồn lại, và thông lượng lớn thêm một phần trăm. Vậy tác dụng của tất cả enzyme cộng lại là một phần trăm. Bạn sẽ viết đầy đủ lập luận thứ nhất trong @exr:trf-derive-sum.

Hai nhóm tìm ra tổng này vào những năm quanh 1970, mỗi nhóm tự làm: Kacser và Burns, rồi Heinrich và Rapoport [@wikipediametaboliccontrol2026]. Lĩnh vực của họ mang tên [phân tích kiểm soát chuyển hoá]{.idx}.

## Đọc đám đông {#sec:trf-crowd}

Không phải lúc nào bạn cũng đếm được enzyme. Nhưng bạn nhìn được các lượng nằm giữa những cái cổng. Hãy khép cổng thứ hai lại còn một phần tư độ rộng. Bây giờ các trở lực là 12, 12 và 3, và thông lượng giảm từ 10 xuống 6,7. Trước cổng, lượng *tăng*, từ 60 lên 100. Sau cổng, lượng *giảm*, từ 30 xuống 20 (@fig:trf-levels).

::: figure fig:trf-levels {fig=b2-13-levels-tell-the-gate width=1}
Lượng các chất giữa những cái cổng, trước và sau khi cổng 2 khép lại còn một phần tư độ rộng. Trước cổng thì tăng, và sau cổng thì giảm. Tính từ hàng cổng.
:::

Nhà hoá học tìm ra cái cổng đã nhúc nhích theo cách này: so các lượng ở hai trạng thái của một tế bào, và tìm chỗ mà dấu của sự thay đổi đảo lại. Thông lượng tăng mà trước một cái cổng lại *ít đi* thì cổng ấy đã mở ra.

## Người ta đo được gì {#sec:trf-measured}

Một con đường thật có giống hàng cổng của chúng ta không? Có ba kết quả đáng biết.

*Cái tổng.* Người ta cho một dịch chiết từ gan chạy ba bước của sự đường phân trong lọ thuỷ tinh, và lần lượt thêm từng enzyme. Các hệ số của ba bước cộng lại bằng một [@torres1986].

*Cái bước nổi tiếng.* Nấm men làm bánh được cho gấp 3,5 lần phosphofructokinase, enzyme của bước 3. Tốc độ làm ra rượu của nó không thay đổi. Ngay cả khi bảy enzyme của đoạn dưới cùng tăng một lượt, cũng chỉ được thêm 21 phần trăm [@morenosanchez2008]. Bước 3 ở xa chỗ nghỉ, và người ta mở và đóng được nó. Vậy mà trong những tế bào này nó gần như không có quyền kiểm soát.

*Gan.* Trong tế bào gan chuột có gấp 7 lần enzyme của bước 1, sự đường phân chạy nhanh gấp 3 lần [@morenosanchez2008]. Ở đây, một bước giữ phần lớn quyền kiểm soát. Trong hai dòng tế bào động vật có vú, quyền kiểm soát do bốn bước chia nhau: cánh cửa cho glucose, bước 1, bước 3 và cánh cửa cho lactate. Không bước nào ở đoạn dưới có phần đáng kể [@tanner2018].

Vậy cùng một con đường có quyền kiểm soát nằm ở những chỗ khác nhau trong những tế bào khác nhau. Câu hỏi "*cái* bước chậm là bước nào" không có câu trả lời trong sách. Mỗi tế bào có một câu trả lời, và câu trả lời ấy là một danh sách các phần.

::: figure fig:trf-check-control {fig=b2-13-check-control width=1}
Thông lượng của một hàng cổng theo lượng của một enzyme. Ba đường cong cho ba enzyme khác nhau. Ở lượng 1, cả ba có cùng một thông lượng.
:::

::: check chk:trf-control
Trong @fig:trf-check-control, các hệ số ở lượng 1 là 0,8; 0,2 và 0. (a) Đường cong nào ứng với số nào? (b) Enzyme thứ nhất cho được thông lượng lớn nhất là bao nhiêu, tính theo thông lượng bây giờ? (c) Có bước thứ tư nào giữ quyền kiểm soát không?
:::
