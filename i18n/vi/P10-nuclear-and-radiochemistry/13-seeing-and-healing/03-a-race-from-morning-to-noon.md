---
title: Cuộc chạy đua từ sáng đến trưa
source: content/P10-nuclear-and-radiochemistry/13-seeing-and-healing/03-a-race-from-morning-to-noon.md
source_hash: bc5d7e9b
translator: agent:vi-2026-12
reviewed_by: ""
---

Một ổ bánh mì chờ được đến chiều. Một suất fluorine-18 (flo) thì không. Trong khi có người đi tìm chỗ đỗ xe, nó đã vơi bớt. Làm sao lập kế hoạch cho một ngày với một thứ cứ tan biến dần?

## Đến trưa thì hết {#sec:pet-gone-by-noon}

@fig:pet-gone-by-noon cho thấy bốn nuclit mà các bệnh viện dùng để chụp hình. Cả bốn bắt đầu lúc sáu giờ sáng. Mỗi đường cong giảm một nửa trong mỗi chu kì bán rã (Chương 3), và chỉ có chu kì bán rã là khác nhau [@iaealivechart2026].

::: figure fig:pet-gone-by-noon {fig=p10-13-gone-by-noon width=1 interactive=gone-by-noon}
Những gì còn lại của bốn nuclit trong một ngày. Các chu kì bán rã là 20 phút với carbon-11, 68 phút với gallium-68 (gali), 110 phút với fluorine-18 và 6 giờ với technetium-99m.
:::

::: example ex:pet-to-noon (Từ sáu giờ đến trưa)
Một suất fluorine-18 sẵn sàng lúc sáu giờ. Tỉ lệ nào còn lại sau 60, 110, 220 và 360 phút?

Tỉ lệ ấy là $2^{-t/t_{1/2}}$ với $t_{1/2} = \qty{110}{min}$:

| Thời gian sau sáu giờ | Số chu kì bán rã | Tỉ lệ còn lại |
| :--- | :--- | :--- |
| 60 phút | 0,55 | 68 phần trăm |
| 110 phút | 1 | 50 phần trăm |
| 220 phút | 2 | 25 phần trăm |
| 360 phút | 3,27 | 10 phần trăm |

*Kiểm tra không cần máy tính.* Buổi trưa cách đó hơn ba chu kì bán rã một chút. Ba chu kì để lại một phần tám, tức 12,5 phần trăm. Vậy con số phải nhỏ hơn thế một chút.

*Lời đáp cho câu hỏi ở phần mở đầu.* Đến trưa còn lại một phần mười. Nếu bạn đoán "một nửa", bạn đã nghĩ đến một cây nến cháy đều. Mỗi giờ một nuclit mất cùng một *tỉ lệ*, chứ không phải cùng một lượng.
:::

Vậy ai cần một phần vào buổi trưa thì phải gửi đi mười phần lúc sáu giờ. Chín phần kia không gặp chuyện gì trục trặc. Chúng đã phân rã trên đường.

## Một nuclit đi được bao xa {#sec:pet-on-the-road}

Một chu kì bán rã cũng là một khoảng cách. Hãy cho một chiếc xe chạy 80 km một giờ, một tốc độ do chúng tôi chọn.

::: figure fig:pet-how-far-can-it-travel {fig=p10-13-how-far-can-it-travel width=1}
Năm nuclit đi được bao xa với 80 km một giờ. Con số thuộc về hình vuông, nơi còn lại một nửa. Ở cuối đường kẻ còn lại một phần mười. Thang tăng mười lần từ vạch này sang vạch kế tiếp.
:::

Bức hình xếp loại chúng. Oxygen-15 (oxi) có chu kì bán rã hai phút, và nó hầu như không ra khỏi toà nhà nơi nó được làm ra. Carbon-11 đi qua được một thành phố. Fluorine-18 đến được các bệnh viện của cả một vùng. Đó là một lí do khiến fluorine phổ biến như thế trong PET, dù mọi phân tử của sự sống đều có carbon mà ít phân tử có fluorine.

## Không ngắn quá, không dài quá {#sec:pet-right-half-life}

Vậy có nên lấy một nuclit có chu kì bán rã nhiều ngày không? Khi ấy phần lớn nguyên tử của nó vẫn còn đó sau khi chụp. Chúng sẽ phân rã trong người ấy khi họ đã về nhà, và không máy dò nào đếm chúng. Người ấy nhận liều mà không nhận được câu trả lời nào cho liều ấy.

Hãy đếm thử. Một suất đi đường mất một giờ, người ấy nằm nghỉ một giờ, và việc chụp mất 20 phút. 1000 nguyên tử sẽ ra sao?

| Nuclit | Chu kì bán rã | mất trước khi chụp | trong khi chụp | sau khi chụp |
| :--- | :--- | ---: | ---: | ---: |
| carbon-11 | 20 phút | 983 | 8 | 9 |
| gallium-68 | 68 phút | 707 | 54 | 239 |
| fluorine-18 | 110 phút | 531 | 56 | 413 |
| technetium-99m | 6 giờ | 206 | 30 | 764 |
| lutetium-177 | 6,6 ngày | 9 | 1 | 990 |

: 1000 nguyên tử phân rã ở đâu nếu chụp từ phút 120 đến phút 140. Tính từ các chu kì bán rã. Phần cơ thể mất đi theo những lối khác không được kể vào.

Phần giữa của bảng là tốt nhất. Một nuclit hợp để chụp hình nếu chu kì bán rã của nó dài chừng bằng thời gian phải chờ. Một phân tử khác có thể cần cả một ngày để tìm được chỗ của nó. Khi đó 110 phút là quá ngắn, và người ta lấy một nuclit bền nhiều ngày. *Hoá học định thời gian chờ, và thời gian chờ chọn nuclit.*

## Không ai sáng mãi {#sec:pet-not-for-ever}

Sau một lần chụp như thế, người ta có còn phóng xạ không? Trong vài giờ thì có. Phép tính cho biết bao lâu. Một ngày có 13 chu kì bán rã của fluorine-18, và sau đó cứ 9000 nguyên tử thì còn một. Một phần của suất ấy còn rời đi theo nước tiểu từ trước. Sau hai ngày còn chưa đến một phần mười triệu.

Fluorine-18 không làm cho thứ gì khác trở nên phóng xạ, vì các photon của nó quá yếu để làm thay đổi một hạt nhân. Và nuclit con của nó, oxygen-18, thì bền. Các tia hết khi các nguyên tử hết.

Với các nuclit khác thì lâu hơn. Nếu chỉ tính phân rã, lutetium-177, nuclit của mục sau, còn một nửa sau 6,6 ngày. Vì vậy các bệnh viện đưa ra quy định cho những ngày sau một đợt điều trị như thế. Chúng tuỳ vào nuclit, vào suất đã dùng và vào chỗ ở. Cuốn sách này không biết chúng, còn bệnh viện thì biết.

::: figure fig:pet-plan-a-day {fig=p10-13-check-plan-a-day width=1}
Một suất và ba lần chụp, dùng cho @chk:pet-plan-a-day. Một phần là một đơn vị tự nghĩ ra, và các con số không phải là lượng dùng cho người.
:::

::: check chk:pet-plan-a-day
1. Trong @fig:pet-plan-a-day, lần chụp A cần 20 phần, B cần 10 và C cần 5, mỗi lần vào giờ của nó. Nên xếp chúng theo thứ tự nào để suất lúc sáu giờ có thể nhỏ?
2. Với thứ tự ấy, lúc sáu giờ suất phải có bao nhiêu phần? Còn với thứ tự ngược lại?
3. "Đến trưa chỉ còn một phần mười, vậy chín phần mười công sức là uổng phí." Bạn trả lời thế nào?
:::
