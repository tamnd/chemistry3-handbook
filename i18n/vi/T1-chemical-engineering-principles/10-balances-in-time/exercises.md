---
title: Bài tập
source: content/T1-chemical-engineering-principles/10-balances-in-time/exercises.md
source_hash: 3b71f2d5
translator: agent:vi-2026-12
reviewed_by: ""
---

Một sao là bước đầu tiên. Hai sao cần hai ý, hoặc một hình vẽ. Ba sao có thể mất cả một buổi tối, và mỗi bài ba sao đều có gợi ý ở phần lời giải. Bài nào cũng hãy bắt đầu bằng một đường bao, và ghi *vào* và *ra* bên cạnh nó. Các con số là số tròn của chúng tôi, trừ khi bên cạnh có ghi nguồn. Với nước, hãy lấy $c_p = 4{,}19$ kJ/(kg K).

## Những bước đầu tiên

::: exercise exr:tim-rain-barrel {level=1 kind=computation}
Một thùng hứng nước mưa chứa được 200 L, và trong thùng đang có 50 L. Trong một trận mưa rào, mái nhà cho 2,5 L/min. Cái vòi nhỏ dưới chân thùng khoá chưa chặt, và 0,5 L/min chảy ra.

- *(a)* Lượng nước tăng nhanh đến đâu? Khi nào thùng đầy?
- *(b)* Sau nửa giờ có người khoá vòi. Bây giờ thì khi nào đầy?
- *(c)* Mưa tạnh đúng lúc thùng đầy, và cái vòi nhỏ lại hở như trước. Nước còn được bao lâu?
:::

::: exercise exr:tim-level-from-flows {level=1 kind=data views=true}
@fig:tim-problem-level-from-flows cho thấy hai dòng chảy của một cái bể. Lúc bắt đầu trong bể có 100 L.

::: figure fig:tim-problem-level-from-flows {fig=t1-10-problem-level-from-flows width=1}
Cho @exr:tim-level-from-flows. Dòng vào giữ nguyên, còn dòng ra tăng đều.
:::

- *(a)* Nói bằng lời xem lượng nước làm gì trong 20 phút đầu và trong 20 phút tiếp theo.
- *(b)* Khi nào trong bể có nhiều nước nhất, và là bao nhiêu? Hãy dùng diện tích.
- *(c)* Sau 40 phút còn bao nhiêu?
- *(d)* Các dòng cứ tiếp tục như thế. Bể có cạn trước phút 50 không?
:::

::: exercise exr:tim-salt-after-an-hour {level=1 kind=computation}
Một bể khuấy đều chứa 300 L nước với 6,0 kg muối. Nước sạch chảy vào 10 L/min, và cùng dòng ấy chảy ra.

- *(a)* Thời gian lưu trung bình là bao nhiêu?
- *(b)* Sau một giờ còn bao nhiêu muối, và nồng độ là bao nhiêu?
- *(c)* Dưới 0,20 g/L thì bể được dùng lại. Việc đó mất bao lâu, và cần bao nhiêu nước?
- *(d)* Dòng chảy được tăng gấp đôi. Điều gì thay đổi trong câu (c)?
:::

::: exercise exr:tim-lakes {level=1 kind=data}
Hãy dùng các con số của @sec:tim-lakes.

- *(a)* Trong một năm, bao nhiêu nước rời hồ Superior, và bao nhiêu nước rời hồ Erie?
- *(b)* Hồ Erie nhỏ hơn nhiều. Vì sao nước rời nó lại nhiều hơn nước rời hồ Superior? Hãy xem bản đồ.
- *(c)* Một chất thôi không chảy vào nữa. Sau 10 năm, mỗi hồ còn lại phần nào của chất ấy, theo mô hình bể khuấy đều?
- *(d)* Trong cơ thể một người có 40 L nước, và mỗi ngày một phần mười được thay. Đó là bao nhiêu lít? Không ai uống nhiều đến thế. Phần còn lại có thể từ đâu mà có?
:::

::: exercise exr:tim-lid-or-no-lid {level=1 kind=computation}
Một nồi có 2,0 kg xúp đứng trên một cái bếp cho nó 500 W. Trong bếp là 20 °C, và lúc đầu xúp cũng vậy. Không đậy vung, nồi mất 8 W với mỗi độ ấm hơn căn bếp; đậy vung thì mất 4 W. Lấy $c_p$ của nước.

- *(a)* Không đậy vung thì xúp đứng yên ở đâu?
- *(b)* Đậy vung thì đường cong nhắm tới đâu? Xúp có sôi không?
- *(c)* Khi đậy vung, thời gian lưu trung bình là bao nhiêu? Khi nào xúp sôi?
- *(d)* Bây giờ xúp đang sôi và vẫn đậy vung. Có thể vặn bếp nhỏ xuống còn bao nhiêu oát mà xúp vẫn ở 100 °C?
:::

## Hai ý cùng một lúc

::: exercise exr:tim-water-tower {level=2 kind=data views=true}
Một máy bơm cho tháp nước 50 m³ mỗi giờ, ngày cũng như đêm. @fig:tim-problem-water-tower cho thấy trong tháp có bao nhiêu nước.

::: figure fig:tim-problem-water-tower {fig=t1-10-problem-water-tower width=1}
Cho @exr:tim-water-tower. Lượng nước trong tháp suốt một ngày.
:::

- *(a)* Trong từng khoảng của năm khoảng trong ngày, mỗi giờ thị trấn lấy bao nhiêu?
- *(b)* Vẽ dòng nước đến thị trấn ở phía trên đường của lượng nước. Vẽ máy bơm thành một đường nằm ngang. Hai đường cắt nhau ở đâu?
- *(c)* Cả ngày thị trấn lấy bao nhiêu? Bạn có phép kiểm tra nào?
- *(d)* Tháp phải lớn ít nhất bao nhiêu để trong một ngày như thế nó không tràn cũng không cạn?
:::

::: exercise exr:tim-silent-gauge {level=2 kind=computation}
Một bể dầu ăn chứa được 500 m³. Lúc 6:00 trong bể có 120 m³. Đồng hồ ở đường vào chỉ 45 m³/h suốt cả ngày. Đồng hồ ở đường ra chỉ 30 m³/h cho đến 10:00, rồi van ở đó đóng lại. Máy đo mức dầu chỉ 36 phần trăm lúc 10:00, và lúc 13:00 nó vẫn chỉ 36 phần trăm.

- *(a)* Lúc 10:00 trong bể có bao nhiêu? Máy đo mức có khớp không?
- *(b)* Lúc 13:00 có bao nhiêu? Điều này nói gì về máy đo mức?
- *(c)* Khi nào bể tràn?
- *(d)* Cả hai đồng hồ có thể sai 2 phần trăm. Phép tính của bạn cho lúc 13:00 có thể sai bao nhiêu? Điều đó có cứu được máy đo mức không?
- *(e)* Bạn sẽ đưa một dòng chữ nào lên màn hình của phòng điều khiển?
:::

::: exercise exr:tim-two-doses {level=2 kind=computation}
Trong một bể nước 2000 L, một chất màu cho thấy nước chuyển động thế nào. Nước chảy qua 100 L/min, và bể được khuấy đều. Lúc 0 phút người ta cho 10 g chất màu vào, và 20 phút sau cho thêm 10 g.

::: figure fig:tim-problem-two-doses {fig=t1-10-problem-two-doses width=1}
Cho @exr:tim-two-doses. Lần cho thứ nhất đã vẽ. Lần thứ hai dành cho bạn.
:::

- *(a)* Nồng độ là bao nhiêu ngay sau lần cho thứ nhất, và ngay trước lần thứ hai?
- *(b)* Còn ngay sau lần thứ hai? Hãy vẽ tiếp đường cong vào @fig:tim-problem-two-doses.
- *(c)* Sau bao nhiêu phút nó trở lại 5,0 mg/L?
- *(d)* Bây giờ cứ 20 phút lại cho 10 g, mãi mãi. Cuối cùng đường cong lên xuống giữa hai giá trị nào?
:::

::: exercise exr:tim-bedroom {level=2 kind=data}
Một người ngủ trong căn phòng 25 m³ và mỗi giờ thở ra 0,012 m³ carbon dioxide. Ngoài trời là 420 ppm. Bảng này do chúng tôi làm ra bằng một mô hình.

| Thời gian sau khi đi ngủ, h | 0 | 1 | 2 | 3 | 4 | 6 | 8 |
| -------------------------- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Carbon dioxide, ppm | 420 | 816 | 1081 | 1259 | 1378 | 1511 | 1571 |

::: figure fig:tim-problem-bedroom {fig=t1-10-problem-bedroom width=1}
Cho @exr:tim-bedroom. Các điểm của bảng. Hãy vẽ đường nằm ngang mà chúng đi tới.
:::

- *(a)* Theo phép cân bằng, lúc đầu đường cong dốc đến đâu? So với giờ đầu tiên.
- *(b)* Đường cong đi tới giá trị nào? Hãy đoán từ hình vẽ.
- *(c)* Mỗi giờ có bao nhiêu không khí ngoài trời đi vào? Hãy tìm từ chỗ dừng.
- *(d)* Tìm nó lần thứ hai, từ thời gian lưu trung bình.
- *(e)* Cần bao nhiêu không khí ngoài trời để căn phòng ở dưới 1000 ppm suốt đêm?
:::

::: exercise exr:tim-double-stream {level=2 kind=computation}
Một cái bể có một lỗ gần đáy nhận 3,0 L/min và đứng yên ở 8 cm trên cái lỗ. Dòng ra tuân theo quy tắc căn của @sec:tim-hole.

- *(a)* Nó đứng yên ở đâu với 6,0 L/min, và ở đâu với 4,5 L/min?
- *(b)* Miệng bể cách lỗ 25 cm. Dòng vào lớn nhất mà bể chịu được là bao nhiêu?
- *(c)* Người ta đục thêm lỗ thứ hai bên cạnh lỗ thứ nhất, to bằng nó. Với 3,0 L/min, mực nước đứng yên ở đâu?
- *(d)* Một người bạn nói: "Lỗ gấp đôi thì mực nước còn một nửa." Điều này đúng với kiểu dòng ra nào?
:::

::: exercise exr:tim-car-park {level=2 kind=context views=true}
@fig:tim-problem-car-park cho thấy có bao nhiêu xe trong một bãi đỗ xe.

::: figure fig:tim-problem-car-park {fig=t1-10-problem-car-park width=1}
Cho @exr:tim-car-park. Không ai đếm ở cổng. Chỉ biết lượng chứa.
:::

- *(a)* Từ 7 đến 9 giờ, mỗi giờ số xe đến nhiều hơn số xe đi bao nhiêu?
- *(b)* Từ 9 đến 15 giờ đường cong nằm ngang. Một người bảo vệ nói: "Sáu tiếng, mà không một chiếc xe nào nhúc nhích." Bạn trả lời thế nào?
- *(c)* Một người bảo vệ khác đã hỏi các tài xế. Từ 9 đến 15 giờ, một chiếc xe ở lại trung bình 2 giờ. Vậy mỗi giờ có bao nhiêu xe đến?
- *(d)* Từ hình vẽ, bạn có nói được lúc nào nhiều xe chạy *ra* nhất không?
- *(e)* Cần mấy máy đếm ở cổng để biết hết mọi thứ? Cần mấy cái nếu cũng đã biết lượng chứa?
:::

::: exercise exr:tim-air-the-class {level=2 kind=computation}
Một lớp học 180 m³ sau một tiết học có 2400 ppm carbon dioxide. Ngoài trời là 420 ppm. Một người lớn mở hết cửa sổ, và không ai nhoài người ra ngoài. Bây giờ mỗi giờ 900 m³ không khí ngoài trời đi vào.

- *(a)* Cả lớp ra ngoài. Khi nào không khí còn 1000 ppm?
- *(b)* Cả lớp ở lại trong phòng và mỗi giờ thở ra 0,45 m³. Bây giờ đường cong dừng ở đâu, và khi nào nó ở 1000 ppm?
- *(c)* Trời có gió, và mỗi giờ 1800 m³ đi vào. Khi cả lớp ở trong phòng thì mất bao lâu?
- *(d)* Viết một câu để dán lên cửa lớp học. Câu ấy không cần công thức.
:::

::: exercise exr:tim-dry-summer {level=2 kind=computation}
Một cái hồ có diện tích 2,0 km². Một dòng sông đem đến 8,0 m³/s, và hồ tràn qua một bờ thấp phẳng. Cứ mỗi mét mặt hồ cao hơn bờ ấy thì 4,0 m³/s chảy ra. Không có gì bay hơi và không có gì thấm đi.

- *(a)* Mặt hồ cao hơn bờ tràn bao nhiêu?
- *(b)* Trong một mùa hè khô, dòng sông giảm còn một nửa. Mặt hồ đi về đâu?
- *(c)* Viết phép cân bằng cho mực nước, và tìm thời gian lưu trung bình. Chú ý các đơn vị.
- *(d)* Một tuần sau khi dòng sông giảm, mặt hồ cao bao nhiêu?
- *(e)* Một ngôi làng đo dòng sông ở *phía dưới* hồ. Làng ấy nhận thấy gì khi một trận bão làm dòng sông phía trên tăng gấp đôi trong ba giờ?
:::

## Ba sao

::: exercise exr:tim-not-so-clean-water {level=3 kind=derivation}
Trong @thm:tim-washout, nước mới là nước sạch. Bây giờ nó mang theo nồng độ $c_\mathrm{in}$.

- *(a)* Viết phép cân bằng của muối.
- *(b)* Nồng độ đứng yên ở đâu?
- *(c)* Chứng tỏ rằng $c = c_\mathrm{in} + (c_0 - c_\mathrm{in})\,\mathrm{e}^{-t/\tau}$ thoả mãn phép cân bằng và bắt đầu ở $c_0$.
- *(d)* Những kết quả cũ nào nằm sẵn trong đó? Hãy đặt $c_\mathrm{in} = 0$, rồi đặt $c_0 = 0$.
- *(e)* Một bể cá có 50 mg/L nitrate, và nước vòi có 10 mg/L. Nước được thay từ từ bằng một tia mảnh. Sau mấy lần thời gian lưu trung bình thì còn 20 mg/L? Còn 10 mg/L thì sao?
:::

::: exercise exr:tim-area-is-stored {level=3 kind=derivation}
Trong @sec:tim-two-flows, diện tích giữa hai dòng chảy là lượng nước tích lại.

- *(a)* Chứng tỏ điều này cho những dòng giữ nguyên một lúc rồi nhảy sang một giá trị khác.
- *(b)* Vì sao nó cũng đúng cho những dòng thay đổi trơn tru?
- *(c)* Chứng tỏ rằng lượng chứa chỉ có thể lớn nhất ở chỗ các dòng cắt nhau, hoặc ở lúc đầu, hoặc ở lúc cuối.
- *(d)* Trong @fig:tim-flow-above-level-below, lượng nước là $V = 20 + 6t - 0{,}3t^2$, tính bằng lít và phút. Kiểm tra nó ở lúc đầu, và kiểm tra độ dốc của nó với hai dòng chảy.
- *(e)* Sau phút 20, máy bơm vẫn chạy. Khi nào bể cạn? Bạn của bạn đặt $V = 0$ vào công thức ở câu (d) và được 22,9 min. Sai ở đâu?
:::

::: exercise exr:tim-window-a-hand-open {level=3 kind=estimation}
Một căn hộ rộng 70 m² và không có quạt. Đang là mùa đông, và một cửa sổ mở hé bằng bề rộng một bàn tay. *Bao lâu thì không khí trong căn hộ được thay một lần?* Hãy ước lượng.

- *(a)* Ước lượng thể tích căn hộ, và diện tích khe hở của cửa sổ.
- *(b)* Không khí phải đi vào *và* đi ra qua cùng cái khe ấy. Ở đó nó chuyển động nhanh đến đâu? Hãy nghĩ đến một tấm rèm lay nhẹ.
- *(c)* Thời gian lưu trung bình là bao nhiêu?
- *(d)* Hai người sống ở đó, mỗi người mỗi giờ thở ra 0,018 m³ carbon dioxide. Không khí đứng yên ở đâu?
- *(e)* Nếu mở toang cửa sổ thì sao? Thời gian lưu trung bình mới của bạn là bao nhiêu?
- *(f)* Điều nào bạn đoán kém chắc nhất, và nó có thể sai mấy lần?
:::

::: exercise exr:tim-half-in-an-hour {level=3 kind=context}
*Có thể đúng không?* Chúng tôi tự viết tờ quảng cáo này cho cuốn sách: "Trong giờ đầu tiên, máy lọc của chúng tôi lấy đi một nửa chất bẩn trong hồ bơi nhà bạn. Vậy sau hai giờ hồ bơi của bạn sạch."

- *(a)* Sau hai giờ còn bao nhiêu chất bẩn, và sau năm giờ còn bao nhiêu?
- *(b)* "Một nửa trong giờ đầu tiên" ứng với thời gian lưu trung bình nào?
- *(c)* Hồ bơi có 30 m³. Mỗi giờ máy lọc lấy vào bao nhiêu nước, nếu nó giữ lại mọi chất bẩn đến với nó?
- *(d)* Khi nào còn 1 phần trăm?
- *(e)* Nước phải chuyển động thế nào thì tờ quảng cáo mới đúng?
- *(f)* Mỗi giờ có 10 g chất bẩn mới rơi vào hồ. Cuối cùng trong hồ có bao nhiêu chất bẩn?
- *(g)* Bạn gửi câu hỏi nào cho nhà sản xuất?
:::

::: exercise exr:tim-the-tank-that-grows {level=3 kind=derivation}
*Tìm chỗ hỏng.* Một người bạn đưa cho bạn trang giấy này.

> Một bể khuấy đều có 100 L nước với 2,0 kg muối. Nước sạch chảy vào 6 L/min, và 4 L/min chảy ra. Thời gian lưu trung bình là lượng chứa chia cho dòng ra, vậy là $100/4 = 25$ min. Sau 50 phút, tức là hai lần thời gian lưu trung bình, còn 13,5 phần trăm số muối, vậy là 270 g. Trong 100 L, đó là 2,7 g/L.

- *(a)* Trang giấy có hai lỗi. Hãy tìm lỗi thứ nhất bằng phép cân bằng của *nước*.
- *(b)* Viết phép cân bằng của muối. Lúc đầu, mỗi phút phần nào của muối ra đi, và sau 50 phút là phần nào?
- *(c)* Muối còn lại nhiều hơn hay ít hơn người bạn nói? Trả lời mà không tính.
- *(d)* Chứng tỏ rằng $m = m_0 \left(\dfrac{100}{100 + 2t}\right)^2$ thoả mãn phép cân bằng, với $t$ tính bằng phút. Sau 50 phút còn bao nhiêu muối?
- *(e)* Khi ấy nồng độ là bao nhiêu? Trong hai con số của người bạn, số nào lệch xa hơn?
- *(f)* Bể chứa được 300 L. Bạn được dùng công thức đến lúc nào?
:::
