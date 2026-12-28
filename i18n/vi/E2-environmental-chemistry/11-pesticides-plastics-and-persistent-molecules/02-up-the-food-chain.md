---
title: Ngược lên chuỗi thức ăn
source: content/E2-environmental-chemistry/11-pesticides-plastics-and-persistent-molecules/02-up-the-food-chain.md
source_hash: 16270939
translator: agent:vi-2026-12
reviewed_by: ""
---

## Một đầm nước mặn ở Long Island {#sec:pop-marsh-story}

Trong những năm 1960, George Woodwell, Charles Wurster và Peter Isaacson thu thập các sinh vật trong một đầm nước mặn ở bờ nam Long Island, gần New York. Trong đất của đầm có DDT. Họ tìm DDT và các sản phẩm của nó trong những gì sống ở đó, từ sinh vật phù du đến chim.

Trong sinh vật phù du, họ tìm thấy 0,04 phần triệu. Trong một con mòng biển mỏ khoang (ring-billed gull), họ tìm thấy 75 [@woodwell1967].

::: figure fig:pop-food-chain {fig=e2-11-food-chain width=1}
Một chuỗi thức ăn trong đầm, với giá trị thấp nhất và cao nhất của nghiên cứu [@woodwell1967]. Các bước ở giữa được vẽ mà không có con số, vì chúng tôi chỉ đọc phần tóm tắt của bài báo, và ba mũi tên không có nghĩa là chuỗi có ba bước. Các con vật không vẽ đúng tỉ lệ.
:::

Một phần triệu của cơ thể là một miligam trong một kilôgam. Vậy trong một con mòng biển nặng nửa kilôgam có khoảng 40 mg. Nhìn thì chẳng đáng bao nhiêu: một nhúm muối còn nặng gấp mấy lần thế. Nhưng không ai cho con mòng biển ăn DDT bằng thìa. Nó ăn cá. DDT đã đậm lên như thế ở đâu?

::: example ex:pop-marsh (Từ sinh vật phù du đến mòng biển)
Từ 0,04 đến 75 phần triệu: hệ số là bao nhiêu? Và một bước là bao nhiêu, nếu các bước đều như nhau? Có bao nhiêu bước thì chúng tôi không biết, nên hãy lấy bốn, rồi lấy năm.

Trước hết hãy đoán: từ vài phần trăm đến gần một trăm. Vậy là hơn một nghìn lần.

Phép tính: $75/0{,}04 = 1900$. Tính bằng luỹ thừa của mười thì $\log 1900 = 3{,}3$. Nếu có bốn bước thì mỗi bước có hệ số $1900^{1/4} = 6{,}6$, còn nếu có năm bước thì $1900^{1/5} = 4{,}5$.

*Điều này có nghĩa là:* không bước nào phải là phép lạ, vì năm nhân năm nhân năm lớn lên rất nhanh. Nhưng các bước ở cái đầm ấy không như nhau. Chim có nhiều gấp mười đến một trăm lần cá [@woodwell1967], nên bước cuối lớn hơn 6,6 rất nhiều, và các bước bên dưới thì nhỏ hơn.
:::

::: figure fig:pop-chain-ladder {fig=e2-11-chain-ladder width=1}
Giá trị đầu và giá trị cuối của cái đầm trên một thang luỹ thừa của mười, và các bước của một chuỗi có bốn bước bằng nhau. Các chấm đặc là số đo [@woodwell1967]. Vạch có các vòng tròn là tính ra, chưa ai đo nó. Ở cái đầm, bước cuối lớn hơn vạch này cho thấy.
:::

## Ăn nhiều, mất ít {#sec:pop-eat-much}

Hãy nghĩ đến một con cá chó. Trong một năm, nó ăn lượng cá nhỏ nặng gấp nhiều lần chính nó. Chúng đi đâu hết? Phần lớn thịt cá bị đốt đi. Thịt ấy rời con cá chó ở dạng carbon dioxide và nước, và con cá sống nhờ thế. Một phần nhỏ thành thịt cá chó mới.

DDT trong cá nhỏ thì đi đường khác. Con cá chó không đốt được nó, vì không có dụng cụ. Nó không tan trong nước, nên hầu như không ra theo nước tiểu. Nó đi đến chỗ nó tan tốt nhất, là mỡ, rồi ở lại đó. Vậy là thức ăn đi qua, còn DDT bị bỏ lại, như muối trong một cái nồi cạn dần (@fig:pop-eat-much).

::: figure fig:pop-eat-much {fig=e2-11-eat-much-lose-little width=1}
Mười con cá nhỏ đi vào, mỗi con có một chấm DDT. Những gì làm nên chúng rời đi ở dạng carbon dioxide và nước, hoặc thành một ít thịt cá mới. Các chấm thì không rời đi. Hình vẽ với các con số tự nghĩ ra.
:::

::: definition def:pop-biomagnification (Khuếch đại sinh học) {lean="none: một định nghĩa"}
**Khuếch đại sinh học** (biomagnification) là sự tăng nồng độ của một chất từ thức ăn đến con vật ăn nó. Hệ số của một bước là nồng độ trong con vật chia cho nồng độ trong thức ăn của nó.
:::

Hệ số cũng có thể nhỏ hơn một. Khi đó con vật có ít hơn thức ăn của nó, và chẳng có gì tăng cả.

## Sổ thu chi của một con vật {#sec:pop-balance}

Khi nào thì nồng độ tăng, và tăng bao nhiêu? Con vật là một chiếc hộp của Chương 1. Nó có một cái vòi và hơn một lỗ thoát.

- *Cái vòi* là thức ăn. Cho rằng mỗi ngày con vật ăn một lượng bằng phần $f$ khối lượng của chính nó, và phần $a$ của chất trong thức ăn đi qua được thành ruột mà vào cơ thể. Với nồng độ $c_\mathrm{food}$ trong thức ăn, mỗi ngày một kilôgam con vật nhận vào $a f c_\mathrm{food}$.
- *Lỗ thoát thứ nhất* là sự mất đi: những gì cơ thể biến đổi hoặc thải ra. Mỗi ngày nó lấy đi phần $k$ của lượng đang có.
- *Lỗ thoát thứ hai* là sự lớn lên. Không phân tử nào rời đi, nhưng con vật to ra, và cùng một lượng trải ra trên nhiều thịt hơn. Nếu mỗi ngày con vật lớn thêm phần $g$ thì nồng độ giảm đi chừng ấy.

Khi vòi và các lỗ thoát bằng nhau thì không còn gì thay đổi nữa. Chương 1 gọi đó là trạng thái dừng. Khi ấy $a f c_\mathrm{food} = (k + g)\,c$, và hệ số của một bước là

$$ \frac{c}{c_\mathrm{food}} = \frac{a f}{k + g}. $$ {#eq:pop-step}

Hãy đọc nó trước khi dùng. Trên vạch là những gì con vật ăn vào, dưới vạch là những gì nó mất đi. Tỉ số octanol với nước không có trong công thức. Nó trốn trong $k$: thứ gì nằm trong mỡ thì hầu như không ra. Còn một chất mà cơ thể có dụng cụ thì có $k$ lớn, dù nó tan trong mỡ tốt đến đâu. Chính mỡ là một chất như thế. Ngày nào ta cũng ăn mỡ, và ta đốt nó.

::: example ex:pop-one-step (Một con chim và hai chất)
Mỗi ngày một con chim ăn lượng cá bằng một phần mười khối lượng của nó. Tám phần mười của một chất trong cá vào được cơ thể nó. Nó đã trưởng thành, nên $g = 0$. Hệ số là bao nhiêu, nếu chu kì bán huỷ trong con chim là 100 ngày? Còn nếu là một ngày? Các con số là tự nghĩ ra, và có cỡ hợp với một con chim ăn cá.

Trước hết hãy đoán: trong 100 ngày con chim ăn gấp mười lần khối lượng của chính nó. Vậy nồng độ có thể tăng lên.

Phép tính: $k = 0{,}693/100 = 0{,}00693$ mỗi ngày, và hệ số là $0{,}8 \times 0{,}1/0{,}00693 = 11{,}5$. Với một ngày thì $k$ là 0,693, và hệ số là 0,12.

*Điều này có nghĩa là:* chỉ một tính chất thay đổi, là sự mất đi, mà con chim có nhiều gấp mười hai lần thức ăn của nó, hoặc chỉ một phần tám. Đi ngược lên chuỗi, chất thứ nhất lớn lên như tiền gửi có lãi, còn chất thứ hai mất dần dọc đường.
:::

Còn một con diều hâu ăn những con chim ấy thì sao? Thức ăn của nó đã có gấp 11,5 lần, và hệ số của chính nó nhân thêm vào. Vậy con vật cuối cùng của một chuỗi dài có nhiều nhất. Nó cũng là con vật có ít cá thể nhất.

## Ở đâu thì tăng, và ở đâu thì không {#sec:pop-where-it-rises}

Chuỗi thứ hai được đo ở nơi xa mọi nhà máy. Ở miền bắc Canada, địa y mọc trên đá và nhận những gì không khí mang đến. Tuần lộc ăn địa y, và sói ăn tuần lộc. Một báo cáo năm 1997 cho biết tuần lộc có các PCB nhiều gấp tới 10 lần địa y, và sói gấp gần 60 lần [@epapops2026]. Vậy bước đầu có hệ số 10, bước sau có hệ số 6.

Điều gì phải đúng thì một chất mới tăng qua từng bước? Hãy đổi @eq:pop-step thành lời. Nó phải vào được, nên $a$ không được quá nhỏ. Nó không được bị biến đổi, nghĩa là trong con vật không có dụng cụ cho nó. Và nó không được tìm thấy lối ra. Với cá, nước là một lối ra: thứ gì tan trong nước thì đi ra qua mang. Một chất có $\log K_\mathrm{ow} = 1$ hầu như không ở lại.

*Thế thì vì sao PFAS lại tăng?* Chúng không tích tụ trong mỡ. PFOS và họ hàng của nó có một đầu mang điện tích, và trong máu chúng bám vào protein, nhất là albumin [@olsen2007]. Còn những gì thận người thải ra thì thận lại lấy về [@li2018]. Chỗ trốn khác, mà kết quả như nhau: $k$ nhỏ. Quy tắc này nói về sự mất đi, chứ không nói về mỡ.

Con người cũng đứng ở cuối một chuỗi. Chương này không phải là lí do để thôi ăn cá, và cũng không phải là lí do để thôi cho con bú. Những câu hỏi như thế là để hỏi bác sĩ của bạn hoặc cơ quan y tế công cộng, chứ không phải để hỏi một cuốn sách hoá học.

::: check chk:pop-chain
@fig:pop-check-chain cho thấy hai chất trong cùng một chuỗi bốn bậc.

1. Trong hai chất, chất nào tan tốt trong nước? Bạn thấy điều đó ở đâu?
2. Đọc hệ số của một bước cho chất kia.
3. Các con vật ở trên cùng bắt đầu sinh con, và con non lớn nhanh. Hệ số của bước trên cùng thay đổi ra sao, nếu mọi thứ khác giữ nguyên?
:::

::: figure fig:pop-check-chain {fig=e2-11-check-chain width=1}
Dùng cho @chk:pop-chain. Hai chất P và Q trong cây dưới nước, ốc, cá nhỏ và cá lớn. Các con số là tự nghĩ ra.
:::
