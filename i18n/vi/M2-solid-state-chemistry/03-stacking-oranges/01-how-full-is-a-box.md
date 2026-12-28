---
title: Một cái hộp đầy đến đâu?
source: content/M2-solid-state-chemistry/03-stacking-oranges/01-how-full-is-a-box.md
source_hash: 342ff033
translator: agent:vi-2026-12
reviewed_by: ""
---

Cửa hàng bán một hộp sô-cô-la viên tròn. Cái hộp trông đầy. Bao nhiêu phần của nó là sô-cô-la, và bao nhiêu là không khí? Bạn không cần mở hộp. Bạn cần biết các viên bóng nằm theo hình mẫu nào, và cần một mảnh lặp lại của hình mẫu ấy.

## Hình vuông và hình sáu cạnh {#sec:ccp-two-layers}

Hãy bắt đầu với một lớp, nhìn từ trên xuống. Các quả bóng thành những hình tròn, và có hai cách xếp gọn gàng: xếp thành ô vuông, hoặc xếp so le, để mỗi hàng nằm vào chỗ trũng của hàng trước (@fig:ccp-square-and-hexagon).

::: figure fig:ccp-square-and-hexagon {fig=m2-03-square-and-hexagon width=1}
Hai lớp nhìn từ trên xuống, mỗi lớp có vẽ một mảnh lặp lại. Hình vuông chứa một hình tròn. Hình thoi cũng chứa một hình tròn, chia làm bốn phần, nhưng diện tích của nó nhỏ hơn.
:::

Hãy lấy những hình tròn bán kính $r$, vậy hai hàng xóm cách nhau $d = 2r$. Trong hình bên trái, một hình tròn ứng với một hình vuông cạnh $2r$. Phần được lấp là
$$ \frac{\pi r^2}{(2r)^2} = \frac{\pi}{4} = \qty{0.785}{} . $$

Trong hình bên phải, mảnh lặp lại là một hình thoi cạnh $2r$ với góc 60°. Chiều cao của nó là $\sqrt3\,r$, nên diện tích là $2\sqrt3\,r^2$. Nó chứa bốn phần hình tròn, cộng lại là một. Phần được lấp là
$$ \frac{\pi r^2}{2\sqrt3\,r^2} = \frac{\pi}{2\sqrt3} = \qty{0.907}{} . $$

Có lẽ bạn đã biết cả hai con số từ những đồng xu trên bàn (@sec:met-four-or-six). Hãy nhìn xem dọc đường cái gì đã biến mất: bán kính. Đồng xu một xentimét và nguyên tử một trăm picômét cho cùng một phần. Phần được lấp thuộc về *hình mẫu*, không thuộc về quả bóng.

## Trong hộp cũng vậy {#sec:ccp-share}

Bây giờ hãy trả lại chiều thứ ba cho các quả bóng. Câu hỏi vẫn thế, và cách trả lời cũng thế.

::: definition def:ccp-packing-fraction (Độ chặt khít) {lean="none: định nghĩa của một từ"}
**Độ chặt khít** $\varphi$ là phần của không gian được các quả bóng lấp đầy. Với một hình mẫu lặp lại, đó là thể tích của các quả bóng trong một ô mạng chia cho thể tích $V$ của ô:
$$ \varphi = \frac{Z\cdot\frac43\pi r^3}{V}, $$ {#eq:ccp-fraction}
trong đó $Z$ là số quả bóng trong ô mạng và $r$ là bán kính của chúng. [[packing-fraction|Độ chặt khít]]
:::

Phần không được lấp gọi là phần trống, $1-\varphi$. Trong hộp sô-cô-la, đó là không khí. Trong kim loại, đó không phải là "không có gì", và ta trở lại chuyện này ở @sec:ccp-what-a-radius-is.

Hãy thử với cái hộp đơn giản nhất. Xếp một lớp hình vuông. Đặt đúng lớp ấy lên trên, bóng chồng lên bóng, rồi cứ thế tiếp tục. Đây là hình mẫu *lập phương đơn giản*. Ô mạng là một khối lập phương, và các quả bóng chạm nhau dọc theo cạnh, nên $a = 2r$. Trong ô có một quả bóng, tám lần một phần tám (@fig:ccp-a-cube-of-balls). Vậy
$$ \varphi = \frac{\frac43\pi r^3}{(2r)^3} = \frac{\pi}{6} = \qty{0.524}{} . $$

::: figure fig:ccp-a-cube-of-balls {fig=m2-03-a-cube-of-balls width=1}
Bên trái: ô lập phương đơn giản với các quả bóng chạm nhau, cắt theo các mặt. Tám phần tám làm thành một quả bóng. Ở giữa: vẫn ô ấy với những quả bóng nhỏ, như người ta hay vẽ ô mạng. Bên phải: một thanh cho thấy phần được lấp.
:::

Gần một nửa cái hộp là không khí, vậy mà không quả bóng nào nhích sang bên được. Bạn có ngạc nhiên không? Nhìn từ trên xuống thì lớp ấy đầy đến 78,5 phần trăm. Nhưng quả bóng dày ở giữa, mỏng ở trên và ở dưới, nên giữa hai lớp có nhiều chỗ trống.

Có nguyên tử nào lại chọn một hình mẫu hoang phí như thế không? Có một kim loại làm như vậy.

::: example ex:ccp-polonium (Kim loại trống mất một nửa)
Polonium (poloni) có ô lập phương đơn giản với $a = 334{,}5$ pm ở 10 °C [@cod1509138]. (Nó phóng xạ rất mạnh, và chưa đến một phần triệu gam ở trong cơ thể là đủ gây chết người [@wikipediapolonium2026]. Chúng ta lấy ô mạng của nó từ một tệp, và không ai cần đến kim loại này.) Khối lượng mol là 209 g/mol. Bán kính là bao nhiêu, kim loại nặng đến đâu, và không gian của nó đầy đến đâu?

*Bán kính.* Các nguyên tử chạm nhau dọc theo cạnh: $r = 334{,}5/2 = 167{,}3$ pm.

*Khối lượng riêng.* Một nguyên tử trong một ô $334{,}5^3 = 3{,}743\times10^7$ pm³:
$$ \varrho = \frac{209}{\qty{3.743e7}{}\times \qty{6.022e-7}{}} = \qty{9.27}{g/cm^3} . $$

*Phần được lấp.* Đó là $\pi/6 = 0{,}524$, như với mọi hình mẫu lập phương đơn giản.

Vậy một kim loại có thể nặng hơn sắt hay đồng, dù gần một nửa không gian của nó bỏ trống. Khối lượng riêng do hai thứ làm nên: một quả bóng nặng bao nhiêu, và các quả bóng nằm thế nào. Ai chỉ biết khối lượng riêng thì không tách được thứ này ra khỏi thứ kia.
:::

Hãy tự nhìn lại ví dụ này: con số 0,524 hoàn toàn không dùng đến cạnh, còn khối lượng riêng thì dùng cạnh với luỹ thừa ba. Sai một phần trăm ở cạnh thì phần được lấp không đổi gì, còn khối lượng riêng thì đổi ba phần trăm.

## Một quy tắc cho mọi hình mẫu

Bây giờ bạn có một cách làm dùng được cho mọi hình mẫu của chương:

1. Tìm ô mạng và đếm số quả bóng của nó, $Z$.
2. Tìm đường thẳng mà dọc theo đó các quả bóng *chạm nhau*. Nó cho biết $r$ và cạnh liên hệ với nhau thế nào.
3. Đưa cả hai vào @eq:ccp-fraction. Độ dài phải triệt tiêu. Nếu nó còn lại thì ở đâu đó có chỗ sai.

Bước thứ hai là bước hay sai nhất. Trong khối lập phương đơn giản, các quả bóng chạm nhau dọc theo cạnh. Ở hai khối lập phương sắp tới thì không, và khi ấy cạnh dài hơn hai bán kính.

::: figure fig:ccp-check-how-full {fig=m2-03-check-how-full width=1}
Hai lớp hình tròn bằng nhau. Trong lớp P, các hàng nằm so le nửa hình tròn như gạch xây tường, nhưng khoảng cách giữa các hàng vẫn như trong lớp hình vuông. Lớp Q là lớp khít.
:::

::: check chk:how-full-is-a-box
1. Một người bạn đổ đầy cùng một cái hộp, lần đầu bằng hạt đậu, lần sau bằng hạt cát, cả hai lần theo hình mẫu lập phương đơn giản. Lần nào hộp đầy hơn?
2. Nhìn @fig:ccp-check-how-full. Lớp nào đầy hơn, và phần được lấp của lớp P là bao nhiêu? Hãy tính trước khi tin vào mắt mình.
3. Ô mạng của một hình mẫu có cạnh $a$, mỗi đỉnh một quả bóng và không có gì khác, nhưng các quả bóng không chạm nhau: bán kính của chúng là $0{,}4\,a$. $\varphi$ bằng bao nhiêu?
:::
