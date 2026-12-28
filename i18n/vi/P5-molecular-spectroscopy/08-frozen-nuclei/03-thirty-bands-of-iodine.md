---
title: Ba mươi dải của iodine
source: content/P5-molecular-spectroscopy/08-frozen-nuclei/03-thirty-bands-of-iodine.md
source_hash: 0b8952a4
translator: agent:vi-2026-12
reviewed_by: ""
---

Bây giờ chúng ta mở phổ thật ra. Nó có nhiều dải hơn số ngón tay, và không dải nào có số viết trên mình. Dải nào là dải nào?

## Một ngăn mẫu, một cái đèn và một cái bảng {#sec:fcp-the-spectrum}

::: experiment xp:fcp-iodine-in-a-cell (Iodine trong một ngăn mẫu kín)
Năm 2004, một nhóm ở Anh công bố hơi iodine hấp thụ ánh sáng mạnh đến đâu, ở từng bước sóng từ tử ngoại đến đỏ. Hơi ở trong một ngăn mẫu kín, ở 295 K, trộn với không khí, và máy tách được hai vạch cách nhau 4 cm⁻¹ [@saizlopez2004]. Các con số mở cho mọi người, trong một tập bản đồ phổ ở Mainz [@kellerrudek2013]. Chỗ mạnh nhất ở 533,0 nm. Ở đó, đối với ánh sáng, một phân tử là một cái đích rộng 4,24 × 10⁻¹⁸ cm², với độ không chắc chắn 0,50 × 10⁻¹⁸ cm².
:::

@fig:fcp-iodine được vẽ từ bảng này. Năng lượng lớn dần về bên phải, như trong mọi hình của quyển này dùng để giải thích một định luật. Bên trái, ánh sáng có màu vàng và cam, và các dải đứng cách xa nhau. Về bên phải, chúng lại gần nhau. Dải cuối cùng mà chúng ta còn tách được khỏi các dải láng giềng ở 507,9 nm.

::: figure fig:fcp-iodine {fig=p5-08-iodine-measured width=1}
Hơi iodine ở 295 K, từ 580 đến 500 nm. Đo được [@saizlopez2004]. Các con số là $v'$, số bậc dao động của trạng thái trên, cho dãy bắt đầu ở trạng thái thấp nhất.
:::

Các con số ấy từ đâu ra? Dải đầu tiên ở phía đỏ *không phải* là dải có $v' = 0$. Chúng ta đã thấy vì sao: trọng số của $v' = 0$ chỉ là vài phần tỉ. Những dải đầu của dãy bị thiếu, và không ai đếm từ đầu được.

Vì vậy các con số có một lịch sử riêng. Một cách là dùng ánh sáng do hơi nóng phát ra, một cách khác là dùng hai loại của cùng một nguyên tử có khối lượng khác nhau. Ngày nay chúng ta có những hằng số mô tả *mọi* mức đã đo của trạng thái trên [@huberherzberg2026]. Từ chúng, một chương trình tính xem mỗi dải phải bắt đầu ở đâu. Cực đại đo được gần chỗ ấy nhất sẽ nhận con số. Cách này chạy tốt: các đỉnh đứng cách chỗ tính ra không quá 7 cm⁻¹, còn các dải cách nhau hơn 30 cm⁻¹.

::: example ex:fcp-how-far-is-iodine (Dải mạnh nhất có ở chỗ chúng ta nghĩ không?)
Liên kết của iodine dài ra từ 266,6 đến 302,5 pm, thêm 35,8 pm. Đám mây của trạng thái thấp nhất có $\sigma = 3{,}53$ pm. *Dải nào sẽ mạnh nhất?* Hãy coi hai thung lũng là hai lò xo như nhau:
$$ \bar v = \left(\frac{\qty{35.8}{}}{2 \cdot \qty{3.53}{}}\right)^2 = \qty{5.07}{}^2 \approx 26. $$

*Nhìn lại.* Thung lũng trên không phải là một lò xo giống hệt. Nó mềm hơn, và hai bức tường của nó không giống nhau. Phép tính đầy đủ với cả hai đường cong có trọng số lớn nhất, 0,032, ở $v' = 30$. Công thức thô ở gần đó. Và không trọng số nào lớn hơn khoảng 3 phần trăm: hơn ba mươi dải chia nhau một bước nhảy.
:::

## Các dải ở giữa các dải {#sec:fcp-hot-bands}

Hãy nhìn @fig:fcp-iodine ở gần 560 nm. Giữa các dải cao có những dải thấp hơn. Chúng không phải là những thành viên yếu của dãy. Chúng có một dãy riêng.

Iodine có liên kết mềm, và bậc đầu tiên của nó chỉ là 213 cm⁻¹. Ở nhiệt độ phòng, nhiều phân tử đã có bậc ấy trước khi ánh sáng đến. Những phân tử này cũng nhảy. Chúng xuất phát cao hơn một bậc, nên chúng cần *ít* năng lượng ánh sáng hơn để tới cùng một mức trên. Mỗi bước nhảy như thế tạo ra một *dải nóng*.

::: example ex:fcp-hot-row (Hai dãy, cách nhau một bậc)
*Trước hết là khoảng cách.* Dải đến $v' = 20$ từ trạng thái thấp nhất có đỉnh ở 559,0 nm, tức là 17 889 cm⁻¹. Dải đến chính $v' = 20$ ấy từ trạng thái $v'' = 1$ ở 565,8 nm, 17 674 cm⁻¹. Hiệu là 215 cm⁻¹. Với mười một cặp như thế, trung bình là 214 cm⁻¹, và bảng ghi 213,3 cho bậc đầu tiên của thung lũng dưới.

*Sau đó là độ mạnh.* Ở 295 K, bao nhiêu phân tử có một bậc? Nhiệt cho $k_\mathrm{B}T/hc = \qty{205}{cm^{-1}}$. Vậy
$$ \frac{N_1}{N_0} = \mathrm{e}^{-\qty{213.3}{}/\qty{205.0}{}} = \qty{0.353}{}. $$

*Nhìn lại.* Cứ một trăm phân tử ở trạng thái thấp nhất thì có 35 phân tử có một bậc, và 12 phân tử có hai bậc. Đó là một đám đông nóng khá lớn. Hiệu của hai dải có cùng chỗ đến cho biết bậc ở *chỗ xuất phát*. Hiệu của hai dải có cùng chỗ xuất phát cho biết bậc ở *chỗ đến*. Vậy một phổ đo được cả hai thung lũng.
:::

::: figure fig:fcp-two-rows {fig=p5-08-two-rows width=1}
Các dải gần 560 nm, đã xếp riêng. Ở trên là dãy từ $v'' = 0$. Ở dưới là dãy từ $v'' = 1$. Đường cong là đo được.
:::

Có chắc đây là các dải nóng không? Có một phép thử. Hãy làm lạnh hơi, và dãy thứ hai phải mờ đi, còn dãy thứ nhất thì không. @fig:fcp-cold-warm cho thấy phổ tính ra ở hai nhiệt độ. Chính phép thử này phân biệt dải nóng với các dải khác trong mọi phổ.

::: figure fig:fcp-cold-warm {fig=p5-08-cold-and-warm-iodine width=1}
Cùng một phần của phổ, tính ra cho 200 K và cho 400 K. Ứng với mỗi phân tử ở trạng thái thấp nhất, có 0,22 phân tử có một bậc ở 200 K, và 0,46 phân tử ở 400 K.
:::

## Vì sao một dải có mép {#sec:fcp-edge}

Còn một điều nữa trong @fig:fcp-iodine có lí do của nó. Mỗi dải dốc đứng ở phía năng lượng cao và có một cái chân dài ở phía kia. Nó trông như một con sóng đang đổ xuống.

Phân tử quay, và mỗi dải là hàng nghìn vạch nằm sát nhau. Chương 5 đã tìm ra các vạch chạy thế nào khi liên kết dài ra trong bước nhảy. Bậc của chuyển động quay nhỏ đi ở trạng thái trên, vì một cây gậy dài hơn quay với ít năng lượng hơn. Những vạch đầu tiên đi lên một chút rồi quay lại ngay. Mọi vạch khác đi xuống, và phân tử quay càng nhiều thì chúng càng ở sâu. Vì vậy các vạch dồn lại ở một phía, và ở đó dải có một cái *mép* (@fig:fcp-edge).

::: figure fig:fcp-edge {fig=p5-08-edge-of-a-band width=1}
Các vạch của dải đến $v' = 30$. Hướng lên trên: số quay $J$. Mỗi chấm là một vạch, tính ra, và ở dưới là tổng của chúng. Các vạch chạy ngược về phía đỏ, và ở mép thì chúng dồn lại.
:::

Với $v' = 30$, hằng số quay thuộc về một liên kết dài 341 pm, còn ở trạng thái dưới thì thuộc về một liên kết dài 267 pm. Đây là một thay đổi lớn, nên cái chân dài. Ở 295 K, những phân tử hay gặp nhất có $J$ gần 52, và các vạch của chúng đứng thấp hơn mép 40 cm⁻¹. Từ $v' = 45$ trở đi, chính các dải cũng không cách nhau quá 40 cm⁻¹. Ở đó, chân của mỗi dải nằm dưới dải kế tiếp.

::: check chk:fcp-hot-row
@fig:fcp-check-hot có sáu dải lấy từ phổ thật. Dãy thứ nhất bắt đầu ở $v'' = 0$.

1. Ba dải nào thuộc về dãy nóng?
2. Dải nào có cùng mức trên với dải ở 17 979 cm⁻¹?
3. Hơi được làm lạnh xuống 200 K. So với các dải khác, các dải nóng yếu đi theo thừa số nào?
:::

::: figure fig:fcp-check-hot {fig=p5-08-check-hot-row width=0.95}
Dành cho câu hỏi. Các vị trí là đo được, và các độ cao là độ cao của các cực đại.
:::
