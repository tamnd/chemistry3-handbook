---
title: Cây kim lại di chuyển
source: content/I2-coordination-chemistry/12-ligands-that-come-and-go/01-the-needle-moves-again.md
source_hash: 042c4a5e
translator: agent:vi-2026-12
reviewed_by: ""
---

Một cây kim, một cái cốc và một chiếc đồng hồ. Từ sáu con số đã hơn một trăm tuổi, ta có rút ra được một hằng số tốc độ không?

## Chuyện gì xảy ra trong cốc {#sec:exg-in-the-glass}

::: figure fig:exg-three-views {fig=i2-12-three-views-of-an-exchange width=1}
Cùng một sự kiện, nhìn theo ba cách. Trong cốc, màu thay đổi. Giữa các hạt, một bromide đi và một phân tử nước vào chỗ của nó. Phương trình đếm cả hai.
:::

Ion $\ce{[CoBr2(NH3)4]+}$ có sáu láng giềng, bốn ammonia và hai bromide. Trong nước, nó mất lần lượt từng bromide:

$$\ce{[CoBr2(NH3)4]+ + H2O -> [CoBr(NH3)4(H2O)]^2+ + Br-}$$

$$\ce{[CoBr(NH3)4(H2O)]^2+ + H2O -> [Co(NH3)4(H2O)2]^3+ + Br-}$$

::: figure fig:exg-one-then-two {fig=i2-12-one-bromide-then-two width=1}
Đường đi từ lục sang hồng, kèm điện tích của ion lớn và số ion ứng với mỗi cobalt. Hình vẽ cho biết ai là láng giềng của cobalt. Nó không nói mỗi láng giềng ngồi ở đâu. Muốn biết thì phải có một phép đo mà bài báo năm 1893 không có.
:::

Sau mỗi bước, dung dịch có thêm một ion, và điện tích của ion lớn tăng thêm một. Nhiều ion hơn, điện tích lớn hơn thì dòng điện mạnh hơn, nên cây kim đi lên. Nó không hề biết mình đang thấy bước nào. Nó đếm tất cả cùng một lúc.

::: definition def:exg-aquation (Sự aqua hoá) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Sự aqua hoá** là sự thay đổi trong đó một phân tử nước vào thay chỗ một phối tử khác trên ion kim loại.
:::

::: definition def:exg-ligand-exchange (Sự trao đổi phối tử) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Sự trao đổi phối tử** là sự thay đổi trong đó một phối tử rời ion kim loại và một phối tử khác vào chỗ của nó. Phối tử mới có thể khác loại hoặc cùng loại. Nếu cùng loại thì phức chất sau đó giống hệt như trước.
:::

Aqua hoá là một trường hợp của trao đổi phối tử. Nửa sau của định nghĩa thứ hai nghe có vẻ lạ. Đổi nước lấy nước thì chẳng có gì thay đổi cả. Nhưng hãy nhớ lấy nó. Đó là trường hợp gọn gàng nhất của cả chương.

## Nửa chặng đường {#sec:exg-half-way}

::: figure fig:exg-needle {fig=i2-12-needle-with-time width=1}
Sáu số đọc năm 1893, trong 500 lít, và chỗ dừng ở 379,6. Đường nét đứt là nửa chặng đường tính từ số đọc đầu tiên.
:::

::: example ex:exg-needle (Tìm chu kì bán huỷ từ cây kim)
*Câu hỏi.* Số đọc đầu là 190,6, số đọc cuối là 379,6. Khi nào thì đi được nửa đường?

*Điểm giữa.* $(190{,}6 + 379{,}6)/2 = 285{,}1$. Số đọc sau 5 phút là 288,0. Vậy cây kim tới điểm giữa sớm hơn 5 phút một chút, vào khoảng 4,8 phút.

*Một hằng số.* Nếu đây là một thay đổi bậc nhất thì $k = 0{,}693/4{,}8 = 0{,}144$ mỗi phút, hay $2{,}4 \times 10^{-3}$ s⁻¹.

*Thử bẻ gãy nó.* Một hằng số thì phải hợp với *mọi* số đọc, chứ không chỉ hai số đầu. Phần đường còn phải đi là $(379{,}6 - \mu)/189{,}0$, và logarit của nó phải giảm như nhau trong mỗi phút.

| Thời gian, phút | µ | Phần còn phải đi | $k$ tính từ đầu, mỗi phút | $k$ tính từ số đọc trước, mỗi phút |
| --- | --- | --- | --- | --- |
| 5 | 288,0 | 0,485 | 0,145 | 0,145 |
| 10 | 325,5 | 0,286 | 0,125 | 0,105 |
| 15 | 340,7 | 0,206 | 0,105 | 0,066 |
| 20 | 347,8 | 0,168 | 0,089 | 0,040 |
| 40 | 363,5 | 0,085 | 0,062 | 0,034 |

*Trả lời.* Nửa đầu của chặng đường mất chừng 5 phút. Còn chu kì bán huỷ của cả quá trình thì không có. Nếu chỉ có một hằng số, cột cuối phải lặp lại một con số năm lần. Vậy mà nó giảm chỉ còn một phần tư.
:::

<!-- chb:allow N007 computed here from the readings of the paper -->

Hãy vẽ lên giấy có thang luỹ thừa, và mắt thấy ngay điều đó.

::: figure fig:exg-half-way {fig=i2-12-half-way-in-five-minutes width=1}
Phần đường còn phải đi, trên thang luỹ thừa. Nếu chỉ có một bước bậc nhất thì các điểm nằm trên đường thẳng nét đứt. Chúng rời đường ấy sau năm phút đầu.
:::

Cái gì làm cho đường này cong đi? Phương trình nói rằng có hai bromide rời đi, và mỗi cái có hằng số riêng. Khi cái thứ nhất nhanh và cái thứ hai chậm thì cây kim lúc đầu chạy, về sau bò. Chúng tôi cho một chương trình thử hai bước với hai hằng số, còn giá trị của ion ở giữa đường thì lấy từ các muối ở Chương 1. Năm số đọc đầu khớp trong vòng 7 đơn vị. Nhưng số đọc sau bốn mươi phút phải vào khoảng 375, mà bài báo ghi 363,5. Vậy ngay cả hai bước cũng chưa phải là toàn bộ câu chuyện, hoặc các số đọc không tốt như ta tưởng. Ở đây có hai lời ghi của bài báo đáng để ý. Muối tan khá chậm, nên con số đầu không phải là điểm xuất phát thật. Và số lần đọc thì ít.

Sáu con số là quá ít để chọn giữa các câu chuyện, nên ta dừng ở đó. Điều nói được là độ lớn. Bromide trên cobalt này cần *vài phút*. Không phải một phần triệu giây, cũng không phải một năm.

::: check chk:exg-half-life
@fig:exg-check-half-life cho biết phần còn lại theo thời gian, với ba phản ứng K, L và M.

1. Phản ứng nào có thể là bậc nhất với một hằng số?
2. Chu kì bán huỷ của nó dài bao nhiêu, và $k$ của nó bằng bao nhiêu?
3. Với hai phản ứng còn lại, hãy viết mỗi phản ứng một câu: nhìn vào đâu mà bạn biết một hằng số là không đủ?
:::

::: figure fig:exg-check-half-life {fig=i2-12-check-half-life width=1}
Dành cho @chk:exg-half-life. Các đường cong là do chúng tôi đặt ra.
:::

## Ion đã chờ Werner {#sec:exg-waited}

Hãy nghĩ một lát xem chuyện gì đã xảy ra nếu những thay đổi này chỉ mất một phần nghìn giây. Muối màu lục sẽ thành hồng trước cả khi tan hết. Mọi muối có cùng thành phần sẽ cho cùng một dung dịch, bất kể trong lọ trông chúng ra sao. Sẽ không có dãy số của cây kim, không có hai dạng ứng với một công thức, và không có cuộc tranh cãi giữa hai người, vì chẳng có gì để tranh cãi.

Lí thuyết của Werner dựa trên cobalt(III), chromium(III) và platinum. Đó không phải là ngẫu nhiên, và cũng không phải là dấu hiệu cho thấy các kim loại khác không có phức chất. Ba kim loại này là những kim loại *biết chờ*, nên một nhà hoá học chỉ có cái lọ, tờ giấy lọc và chiếc đồng hồ treo tường cũng xem xét chúng được.

**Nhìn lại.** Con số 190,6 nói về một khoảnh khắc. Con số 379,6 nói về đoạn cuối. Từ số này thành số kia bằng cách nào là chuyện thứ ba, và không bảng hằng số nào có nó.
