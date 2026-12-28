---
title: Chậm hơn nước
source: content/E2-environmental-chemistry/12-waste-and-repair/03-slower-than-the-water.md
source_hash: 9eb9e7fb
translator: agent:vi-2026-12
reviewed_by: ""
---

## Dừng rồi đi {#sec:wst-slower}

Hai người đi qua một con phố nhiều cửa hàng. Họ bước nhanh như nhau. Một người dừng lại ở mỗi ô cửa kính thứ ba. Sau một giờ, người kia đã đi trước rất xa.

Phân tử dung môi trong đất là người thích ngắm cửa kính, chỉ có điều nó chẳng thích gì cả. Nó va vào lớp vỏ nâu trên một hạt, ở lại đó một lúc, rung mình rời ra, rồi lại ở trong nước. Khi ở trong nước, nó đi nhanh bằng nước. Khi ở trên hạt, nó hoàn toàn không đi.

::: figure fig:wst-stop-and-go {fig=e2-12-stop-and-go width=1}
Nhìn vào giữa các hạt. Xanh: nước và một thứ muối không bao giờ bị giữ lại. Đỏ: các phân tử của một dung môi. Vào lúc này, cứ mười phân tử thì sáu ở trong nước và bốn đậu trên hạt. Hình vẽ với số chấm đã đếm.
:::

Vậy tất cả phụ thuộc vào một tỉ lệ: nó bơi trong bao nhiêu phần thời gian? Và nếu rất nhiều phân tử cùng làm như thế, thì tỉ lệ *thời gian* chính là tỉ lệ *phân tử* đang ở trong nước vào một lúc bất kì. Tỉ lệ ấy bạn đếm được bằng $K_\mathrm{d}$ của Chương 2.

Lấy một lít đất. Nó có $\varepsilon$ lít nước và $\rho$ kilôgam đất khô. Cứ mỗi phần trong một lít nước thì có $K_\mathrm{d}$ phần trên một kilôgam đất. Vậy trong nước có $\varepsilon$ phần, trên các hạt có $\rho K_\mathrm{d}$ phần, và cộng lại là $\varepsilon + \rho K_\mathrm{d}$.

::: law law:wst-retardation (Hệ số trễ) {evidence=xp:wst-borden-held lean="none: chỉ đúng nếu việc giữ lại và thả ra diễn ra nhanh"}
$$ R_\mathrm{f} = \frac{\text{tốc độ của nước}}{\text{tốc độ của chất}} = 1 + \frac{\rho\,K_\mathrm{d}}{\varepsilon} $$ {#eq:wst-retardation}
$R_\mathrm{f}$ là **hệ số trễ**. Nó bằng 1 với một chất không bao giờ bị giữ lại, và lớn hơn với mọi chất khác. Nó không có đơn vị.
:::

Chỉ số f có mặt ở đó vì chữ $R$ trơn là hằng số khí. Định luật cần một điều kiện: việc giữ lại và thả ra phải nhanh so với việc đi.

::: example ex:wst-slower (Dung môi dưới khoảng sân)
Cát ở đây nghèo: carbon hữu cơ chiếm 0,04 phần trăm. Với tetrachloroethene, $\log K_\mathrm{oc}$ vào khoảng 2,4 [@atsdrtetrachloroethylene2019]. Một lít đất này có 1,85 kg cát khô và 0,30 L nước. Mỗi năm dung môi đi được bao xa?

Trước hết hãy đoán: thứ cát nghèo như thế hầu như chẳng giữ được gì. Vậy dung môi đi nhanh gần bằng nước chăng?

Phép tính: theo @law:mvl-organic-carbon, $K_\mathrm{d} = 0{,}0004 \times 10^{2{,}4} = 0{,}10$ L/kg. Vậy $R_\mathrm{f} = 1 + 1{,}85 \times 0{,}10/0{,}30 = 1{,}62$. Mỗi năm nước đi 53 m, và dung môi đi $53/1{,}62 = 33$ m.

*Điều này có nghĩa là:* trong đất, cát nhiều hơn nước đến mức chỉ giữ yếu thôi cũng đã đáng kể. Và đây là câu trả lời cho một nửa câu hỏi của chương. Trong năm mươi năm, mặt trước đã đi 1,6 km. Còn chỗ nước nằm dưới cái ống năm 1970 thì đã đi xa hơn thêm một kilômét.
:::

Ở thứ cát nghèo như thế, định luật về phần nâu đã tới giới hạn của nó, và hạt trần cũng giữ được một ít. Vậy 1,62 là một con số tính ra, không phải một con số đo được.

::: experiment xp:wst-borden-held (Chúng tụt lại bao xa)
Ở Borden, người ta đã đo các hệ số này. Với năm chất hữu cơ, chúng nằm giữa 1,5 và 9,0. Và chúng không đứng yên: trong hai năm, có hệ số tăng tới 150 phần trăm [@roberts1986]. Một phân tử có nhiều thời gian hơn thì tìm được những chỗ nấp sâu hơn trong hạt.
:::

::: example ex:wst-ddt-does-not-walk (Chất đứng yên)
Trong một thứ đất ruộng màu nâu, DDT có $K_\mathrm{d}$ vào khoảng 3000 L/kg (@ex:mvl-ddt-soil). Với cùng dòng nước ấy, nó đi được bao xa?

Trước hết hãy đoán: ba nghìn nhân 1,85, chia cho 0,3. Gần như không đi chút nào.

Phép tính: $R_\mathrm{f} = 1 + 1{,}85\times3000/0{,}30 = 18\,500$. Mỗi năm là $53/18\,500$ m, tức là 3 mm. Trong năm mươi năm là 14 cm.

*Điều này có nghĩa là:* với DDT thì chẳng có vệt nào đáng nói. Nó ở lại chỗ nó rơi, và đào nó lên là một ý hợp lí. Với dung môi, một cái hố ở nguồn chỉ bắt được phần còn nằm đó. Mặt trước đã ở cách đấy 1,6 km.
:::

::: figure fig:wst-three-fronts {fig=e2-12-three-fronts width=1}
Ba chất đi được bao xa sau một năm dưới khoảng sân. Từ trên xuống: một thứ muối không bao giờ bị giữ lại, dung môi, và DDT. Tính bằng @eq:wst-retardation. Mép mờ là một giả định: có những đường đi giữa các hạt dài hơn những đường khác.
:::

## Hai lần rửa {#sec:wst-two-rinses}

Trở lại chậu cát mặn. Giả sử cát giữ một lít nước muối. Bạn thêm hai lít nước sạch rồi khuấy. Bây giờ muối của một lít nằm trong ba lít. Bạn để hai lít chảy ra, và một lít ở lại trong cát. Nó mang một phần ba số muối.

::: figure fig:wst-two-rinses {fig=e2-12-two-rinses width=1}
Cái chậu trước lần rửa thứ nhất, sau lần ấy, và sau lần thứ hai. Phần đỏ là số muối còn ở trong cát: tất cả, một phần ba, một phần chín. Tính ra.
:::

Lượt thứ hai làm đúng như thế với phần còn lại: một phần ba của một phần ba, tức là một phần chín. Vậy là khoảng một phần mười, câu trả lời thứ hai. Sau mười lượt là $(1/3)^{10}$, khoảng 17 phần triệu. Nó ít dần, ít dần, và không có lượt nào mà sau đó nó hết hẳn. Bạn đã gặp điều này ở Chương 1 (@lab:wdg-wash-out). Ở @lab:wst-salty-sand bạn có thể thử, với mấy hạt giống làm giám khảo.

## Vì sao cái bơm cứ chạy mãi {#sec:wst-pump}

Năm 1982, trong chương trình của Hoa Kỳ dành cho những nơi tệ nhất, mọi quyết định về nước ngầm đều có cùng một kế hoạch: khoan giếng, bơm nước lên, làm sạch nó trên mặt đất [@carroll2024]. Cách ấy tên là *bơm và xử lí*. Nó chính là việc rửa, với một ngọn đồi thay cho cái chậu. Vậy chỉ cần bơm hết nước của vệt ra vài lần là đủ, phải không?

::: figure fig:wst-pump {fig=e2-12-pump-and-wait width=1}
Những gì ra khỏi một giếng bơm, trên thang luỹ thừa của mười. Nét đứt: điều ta sẽ nhận được nếu lòng đất là một cái chậu được khuấy đều. Nét liền: một mô hình có thêm một kho thứ hai, chậm, chứa 2 phần trăm. Tính từ những con số tự nghĩ ra. Các đường cong thật có hình dạng này.
:::

@fig:wst-pump cho thấy điều xảy ra trong thực tế. Lúc đầu con số giảm nhanh, và ai cũng vui. Rồi đường cong gập lại và gần như nằm ngang. Phần này có tên: *cái đuôi*. Ba thứ nuôi nó.

- *Các hạt.* Thứ bị giữ phải rời ra trước đã. Nước càng sạch thì phần còn lại càng ra chậm.
- *Nguồn.* Những giọt dung môi nằm trong đất và tan một ít vào mỗi lít nước đi ngang. Chừng nào còn một giọt ở đó thì nước phía sau nó còn chưa sạch.
- *Đất sét.* Bên cạnh cát có những lớp gần như không có dòng chảy. Trong những thập kỉ cát còn bẩn, dung môi đã bò vào đó. Khi cát đã sạch, nó lại bò ra, chậm như lúc nó bò vào.

Cả ba điều đều đã có người thấy. Ở Borden, một nhóm bơm suốt 550 ngày tại một khu thử nhỏ. Trong các giếng của vệt, dung môi giảm hơn bốn bậc luỹ thừa của mười, với một cái đuôi dài, còn trong giếng ở nguồn thì nó giữ nguyên một mức [@rivett2006]. Ở một nơi khác, năm 1994 người ta nhốt nguồn lại sau những bức tường. Trong các giếng cách đó 330 m về phía dưới, dung môi giảm từ khoảng giữa 5000 và 30 000 µg/L xuống khoảng giữa 200 và 2000 sau hai đến ba năm. Rồi đất sét lên thay làm nguồn. Các tác giả tính rằng nước ở đó sẽ còn vượt giới hạn hàng thế kỉ [@chapman2005].

Vậy bơm là vô ích? Không. Nó giữ vệt đứng yên tại chỗ trong lúc có người suy nghĩ. Và ở một số nơi nó làm được đến cùng: tại khu Firestone ở California, 25 cái giếng chạy từ 1986 đến 1992, các mục tiêu đã đạt, và người ta tháo giếng đi [@epapumpguide2021]. Tập hướng dẫn cho người dân viết "từ vài năm đến vài thập kỉ". Trước khi tin một con số năm, hãy hỏi trong đất có gì.

::: check chk:wst-tail
1. Một cái bơm đã chạy năm năm. Nước bơm lên bây giờ sạch hơn 100 lần. Chủ đất muốn tắt bơm. Trước hết bạn muốn biết điều gì?
2. Bơm đứng yên một năm, rồi người ta lấy một mẫu. Bạn nghĩ sẽ có nhiều dung môi hơn hay ít hơn so với ngày bơm cuối cùng? Vì sao?
:::
