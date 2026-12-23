---
title: Nguyên tử to chừng nào?
source: content/P1-general-chemistry-the-structure-of-matter/01-who-has-seen-an-atom/04-how-big-is-an-atom.md
source_hash: 315413e9
translator: agent:vi-2026-12
reviewed_by: ""
---

Bây giờ bạn đã biết một mol có bao nhiêu nguyên tử. Trên bàn bạn còn có một miếng đồng và một chiếc cân. Chừng đó đủ để tìm ra kích thước của nguyên tử đồng. Không cần kính hiển vi nào.

Ý tưởng lấy từ một lớp học. Giả sử 25 học sinh đứng cách đều nhau trong một phòng rộng 50 m². Vậy mỗi em có một chỗ rộng 2 m². Bạn chia diện tích cả phòng cho số người. Chẳng cần nhìn riêng em nào, cách này vẫn dùng được.

## Chia khối đồng

::: derivation der:ato-room-of-an-atom (Chỗ của một nguyên tử) {lean="none: một phép chia, và việc chọn hình lập phương"}
Lấy một mol của một nguyên tố ở thể rắn. Gọi $M$ là khối lượng của một mol và $\rho$ là khối lượng riêng.

1. Khối lượng riêng là khối lượng của mỗi xentimét khối. Vậy thể tích của một mol là $M/\rho$.
2. Trong thể tích này có $N_\mathrm{A}$ nguyên tử giống hệt nhau. Mỗi nguyên tử có phần thể tích như nhau:
$$ V_1 = \frac{M}{\rho N_\mathrm{A}}. $$ {#eq:ato-room}
3. Hãy hình dung phần ấy là một khối lập phương nhỏ. Cạnh của nó là $\sqrt[3]{V_1}$.

Kiểm tra đơn vị: gam trên mol, chia cho gam trên xentimét khối và cho một trên mol, còn lại xentimét khối.
:::

::: example ex:ato-copper (Chỗ của một nguyên tử đồng)
Đồng có khối lượng riêng 8,96 g/cm³ [@pubchem2026], và một mol đồng nặng 63,55 g [@ciaaw2026]. Chỗ của một nguyên tử rộng bao nhiêu?

$$ V_1 = \frac{M}{\rho N_\mathrm{A}} = \frac{\qty{63.55}{g/mol}}{\qty{8.96}{g/cm^3} \times \const[4]{N_A}} = \qty{1.178e-23}{cm^3}. $$

Khối lập phương có thể tích này có cạnh $\qty{2.28e-8}{cm}$. Đó là 0,228 nm, hay 228 pm. Một nanômét (nm) là một phần triệu milimét, và một picômét (pm) là một phần nghìn nanômét.
:::

Vậy một hàng nguyên tử dài một xentimét có chừng 44 triệu nguyên tử. @fig:ato-room-of-an-atom cho thấy ta vừa làm gì.

::: figure fig:ato-room-of-an-atom {fig=p1-01-room-of-an-atom width=1}
Chia mỗi cạnh của một xentimét khối đồng thành 44 triệu phần bằng nhau. Mỗi khối nhỏ khi đó là chỗ của một nguyên tử. Hai hình nhỏ được phóng to đến mức không thể vẽ bên cạnh chúng một phần nào của khối lớn theo cùng tỉ lệ.
:::

Có đúng thế không? Khoảng cách giữa các nguyên tử trong đồng đo được bằng một cách khác, dùng tia X. Hai nguyên tử cạnh nhau cách nhau 255,6 pm [@swanson1953a]. Ta được 228 pm, nhỏ hơn 11 phần trăm. Nguyên do là khối lập phương của ta. Nguyên tử thật không đứng thành hàng vuông vức như thùng hàng trong kho. Chúng nằm như cam trên sạp chợ, quả này lọt vào chỗ trũng giữa những quả khác, như trong @fig:ato-boxes-and-oranges. Cam nằm trong chỗ trũng thì lấp đầy không gian tốt hơn, nên cùng những quả cầu ấy cần ít chỗ hơn. Kích thước thì đúng, còn hình dạng của chỗ chỉ là tạm dùng.

::: figure fig:ato-boxes-and-oranges {fig=p1-01-boxes-and-oranges width=1}
Mười sáu quả bóng bằng nhau, xếp theo hai cách. Nằm trong chỗ trũng, chồng bóng thấp hơn vì các khe nhỏ hơn. Trong đồng, lớp kế tiếp cũng nằm vào chỗ trũng của lớp phía sau. Với những quả bóng rộng 255,6 pm, chỗ của mỗi quả khi đó bằng một khối lập phương cạnh 228 pm.
:::

Nếu bạn không tin giá trị của $N_\mathrm{A}$ thì sao? Hãy lấy giá trị ta tìm được từ các hạt của Perrin, cao hơn 18 phần trăm. Thể tích của chỗ sẽ nhỏ đi 15 phần trăm. Nhưng cạnh là căn bậc ba, nên chỉ nhỏ đi 5 phần trăm. Khó mà tính sai nhiều kích thước của nguyên tử.

## Nặng không có nghĩa là to

Một nguyên tử vàng (gold) nặng hơn bảy lần một nguyên tử nhôm. Vậy nó to hơn bao nhiêu? Hãy đoán đi, rồi nhìn @fig:ato-mass-and-room.

::: figure fig:ato-mass-and-room {fig=p1-01-mass-and-room width=1}
Ba kim loại. Các thanh cho biết khối lượng một mol, còn mỗi hình vuông là một mặt của chỗ mà một nguyên tử chiếm, vẽ theo cùng tỉ lệ. Các chỗ tính từ khối lượng riêng 2,70, 8,96 và 19,3 g/cm³ [@pubchem2026].
:::

Nó chẳng to hơn chút nào. Cạnh của chỗ là 255 pm với nhôm và 257 pm với vàng. Vàng có khối lượng riêng lớn vì nguyên tử của nó nặng, chứ không phải vì chúng chen sát nhau hơn. Trong cả bảng tuần hoàn đều thế: nguyên tử nặng nhất có khối lượng gấp hơn 200 lần nguyên tử nhẹ nhất, mà nguyên tử nào cũng chỉ rộng vài phần mười nanômét. Vì sao khối lượng tăng nhiều đến vậy mà kích thước tăng ít thế? Hãy giữ câu hỏi này. Chương 8 của tập sách sẽ trả lời.

## Trở lại với tờ giấy nhôm

Bây giờ câu hỏi đầu tiên của chương đã có lời đáp. Bạn bắt đầu với 10 cm giấy nhôm và cứ cắt đôi. Bao nhiêu nhát thì mẩu giấy chỉ còn dài bằng một nguyên tử? @fig:ato-halving-foil là cây thước đếm số nhát cắt.

::: figure fig:ato-halving-foil {fig=p1-01-halving-foil width=1 interactive=halve-the-foil}
Mỗi nhát cắt là một bậc sang phải, và mỗi bậc là một nửa. Dải giấy lúc đầu dài 10 cm. Sau 28 nhát, nó dài 0,37 nm, sau 29 nhát là 0,19 nm, nhỏ hơn chỗ của một nguyên tử nhôm. Trên trang web, bạn có thể tự tay cắt.
:::

Hai mươi tám nhát. Hình mở đầu chương đã có tám. Nhiều người đoán là hàng nghìn hay hàng triệu. Cắt đôi nhanh hơn ta tưởng nhiều, vì mỗi nhát lấy đi một nửa của tất cả những gì còn lại.

Đến nhát thứ hai mươi chín thì sao? Mẩu giấy sẽ ngắn hơn một nguyên tử. Nguyên tử cũng có những phần bên trong, và Chương 4 của tập sách sẽ mở nó ra. Nhưng một phần của nguyên tử thì không còn là nhôm nữa. Giấy nhôm đã hết.

::: estimate est:ato-foil-layers (Giấy nhôm nhà bếp dày bao nhiêu nguyên tử?)
Hãy cân một miếng giấy nhôm. Ta giả sử đó là hình vuông cạnh 30 cm, nặng 4,0 g. Giấy của bạn có thể dày hơn hay mỏng hơn một chút.

*Độ dày.* Thể tích là $4{,}0/2{,}70 = 1{,}48$ cm³. Chia cho diện tích 900 cm². Giấy dày $1{,}65\times10^{-3}$ cm, tức 16,5 µm.

*Số lớp.* Chỗ của một nguyên tử nhôm là 255 pm, tức $2{,}55\times10^{-4}$ µm. Vậy từ mặt này sang mặt kia, giấy có $16{,}5/(2{,}55\times10^{-4}) = 65\,000$ nguyên tử.

Một chiếc cân và một cây thước đã đếm được số nguyên tử xuyên qua một tờ kim loại.
:::

## Một vật mỏng được đến đâu?

Còn một con đường thứ hai dẫn đến cùng chỗ ấy, và người ta đã đi trên đó từ rất lâu trước Perrin. Đừng cắt cho ngắn, hãy dàn cho mỏng. Nếu vật chất không có những mẩu nhỏ nhất, bạn muốn dàn mỏng đến đâu cũng được.

Vàng dát được thành những lá mỏng đến kinh ngạc. Năm 1857, Michael Faraday ghi lại số liệu của thợ dát vàng: 2000 lá, mỗi lá là hình vuông cạnh $3\tfrac{3}{8}$ inch, nặng tổng cộng 384 grain [@faraday1857]. Đó là 24,9 g trên 14,7 m², đủ phủ kín sàn một căn phòng nhỏ. Chia cho khối lượng riêng của vàng thì mỗi lá dày 88 nm. @fig:ato-gold-leaf đếm số lớp.

::: figure fig:ato-gold-leaf {fig=p1-01-gold-leaf width=1}
Lá vàng nhìn từ bên cạnh. Bên trái là cả bề dày 88 nm, chia thành các sọc, mỗi sọc mười lớp. Bên phải là một sọc, mỗi ô vuông là chỗ của một nguyên tử. Trong vàng thật, lớp nọ lệch so với lớp kia, để nguyên tử nằm vào chỗ trũng của lớp dưới.
:::

Có chừng 340 lớp. Như vậy là mỏng, nhưng còn xa mới đến điểm dừng. Dầu đi xa hơn.

Năm 1774, Benjamin Franklin kể lại điều ông thấy trong một ngày gió bên ao Clapham, nay thuộc London. Ông nhỏ một ít dầu xuống mặt nước gợn sóng, "không quá một thìa trà". Sóng quanh đó lặng đi tức thì, và vùng lặng lan rộng đến khi phủ "có lẽ nửa mẫu Anh", trở nên "phẳng như mặt gương" [@franklin1774]. Ông không nói dầu dày bao nhiêu. Ta thì nói được, vì ta biết phải chia cái gì. Một thìa trà chứa chừng 5 mL, còn nửa mẫu Anh là chừng 2000 m². Vậy bề dày của lớp dầu chỉ là
$$ \frac{5\times10^{-6}\ \text{m}^3}{2000\ \text{m}^2} = \qty{2.5e-9}{}\ \text{m} = \qty{2.5}{}\ \text{nm} $$
Chừng đó bằng mười nguyên tử vàng xếp chồng. Phân tử dầu có những mạch dài, chừng 18 nguyên tử carbon nối thành hàng, và một mạch như thế dài khoảng 2 nm. Vậy dầu đã lan ra cho đến khi chỉ còn dày chừng một phân tử, như trong @fig:ato-oil-on-a-pond. Cái thìa, mép vùng lặng, độ đều của lớp dầu, thứ nào cũng chỉ áng chừng. Nhưng cỡ lớn thì đúng, và nó đã nằm sẵn trên mặt ao từ năm 1774.

::: figure fig:ato-oil-on-a-pond {fig=p1-01-oil-on-a-pond width=1}
Một thìa dầu trên mặt ao. Nửa mẫu Anh là một vùng tròn rộng chừng 50 m. Nhìn từ bên cạnh, lớp dầu là một hàng phân tử. Mỗi phân tử được vẽ với một mạch gấp khúc và một đầu tròn bám vào nước. Phân tử dầu ăn thật có ba mạch như thế.
:::

::: remark rem:ato-oil-pond (Hãy để ao được yên)
Đây là chuyện để tính toán, không phải để làm lại. Dầu gây hại cho ao, vì những côn trùng lấy không khí ở mặt nước sẽ không lấy được nữa.
:::

## Một giọt nước

Nước cũng có khối lượng riêng, nên @eq:ato-room dùng được cho phân tử nước. Một mol nước nặng 18,02 g và chiếm 18 cm³. Chỗ của một phân tử là $3{,}0\times10^{-23}$ cm³, cạnh là 0,31 nm.

::: example ex:ato-drop (Số phân tử trong một giọt nước)
Một giọt nước từ vòi có chừng 0,050 mL. Nó nặng 0,050 g. Trong đó có bao nhiêu phân tử?

$$ N = \frac{\qty{0.050}{g}}{\qty{18.02}{g/mol}} \times \const[4]{N_A} = \qty{1.67e21}{}. $$
:::

Không ai cảm nhận nổi một con số như $1{,}67\times10^{21}$. Hãy thử bằng kích thước. @fig:ato-drop-to-molecule đi dần vào trong giọt nước, mỗi hình chỉ rộng bằng một phần trăm hình trước.

::: figure fig:ato-drop-to-molecule {fig=p1-01-drop-to-molecule width=1}
Đi vào trong một giọt nước. Mỗi ô hẹp hơn ô trước một trăm lần. Trong nước có một hạt của Perrin, để ô thứ hai và ô thứ ba có thứ mà nhìn. Ô thứ tư nhìn vào phần nước bên cạnh hạt.
:::

Hoặc làm ngược lại: cho giọt nước to lên. Khi nó to bằng Trái Đất, mỗi phân tử của nó rộng 0,9 m.

Bây giờ hãy xem lại dự đoán thứ nhất của bạn. Một cốc nước nặng 250 g. Đó là $8{,}4\times10^{24}$ phân tử. Nước trên Trái Đất nặng $1{,}4\times10^{21}$ kg [@williams2024], gần như tất cả nằm trong các đại dương, và chừng ấy nước rót đầy $5{,}6\times10^{21}$ cốc. Vậy số phân tử trong một cốc nhiều gấp 1500 lần số cốc nước trong biển. Giả sử bạn đánh dấu được mọi phân tử trong một cốc, đổ cốc đó xuống biển và chờ cho các đại dương trộn thật đều. Khi ấy, múc một cốc ở bờ biển nào cũng có chừng 1500 phân tử được đánh dấu.

::: pitfall pit:ato-no-edge (Nguyên tử dừng ở đâu)
Ta đã tìm ra chỗ mà một nguyên tử chiếm giữa các nguyên tử bên cạnh. Ở khoảng cách ấy, nguyên tử không có lớp vỏ cứng nào. Rìa của nó mềm, và khi đứng cạnh những nguyên tử khác loại, nó chiếm nhiều chỗ hơn hay ít hơn một chút. Vì vậy, đi kèm mấy chữ "kích thước nguyên tử" luôn phải có câu "đo bằng cách nào?". Hai bảng số ghi khác nhau vẫn có thể cùng đúng.
:::

Bạn đã có số lượng, khối lượng và kích thước. Cô bạn nhìn các kết quả rồi từ từ gật đầu. "Khớp thật", cô nói. "Nhưng mình nhờ cậu *cho mình xem* một nguyên tử cơ mà."

::: check chk:how-big-is-an-atom
1. Sắt có khối lượng riêng 7,87 g/cm³, và một mol nặng 55,85 g. Chỗ của một nguyên tử lớn bao nhiêu, và cạnh của nó dài bao nhiêu?
2. Bạn cắt đôi một dải giấy 20 cm thay cho dải 10 cm. Cần thêm bao nhiêu nhát nữa để đến cỡ một nguyên tử?
3. Vì sao sai 10 phần trăm ở khối lượng riêng chỉ làm cạnh của chỗ thay đổi chừng 3 phần trăm?
4. Gấp đôi một miếng giấy nhôm. Chỗ của một nguyên tử có thay đổi không? Độ dày, đếm bằng nguyên tử, có thay đổi không?
5. "Vàng có khối lượng riêng lớn như vậy vì các nguyên tử của nó bị ép sát nhau hơn." Các con số nói gì?
:::
