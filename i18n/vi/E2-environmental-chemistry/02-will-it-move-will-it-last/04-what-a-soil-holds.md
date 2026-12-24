---
title: Đất giữ được những gì
source: content/E2-environmental-chemistry/02-will-it-move-will-it-last/04-what-a-soil-holds.md
source_hash: 25f9cba0
translator: agent:vi-2026-12
reviewed_by: ""
---

## Đất là một toà nhà {#sec:mvl-grain}

Trong phòng thí nghiệm của trường, nước màu đỏ chảy qua một ống thuỷ tinh đựng cát sạch, và ra khỏi ống vẫn đỏ. Rồi nước ấy chảy qua một ống đựng đất đen, và ra khỏi ống nhạt hơn nhiều. Đất đã làm gì?

Đất không làm việc như cái rây. Phân tử mực nhỏ hơn kẽ hở giữa các hạt đất hàng vạn lần. Chúng không bị chặn lại. Chúng bị *giữ lại*.

::: figure fig:mvl-soil-grain {fig=e2-02-soil-grain width=1}
Một mẩu đất to bằng đầu đinh ghim, nhìn từ bên cạnh. Có hạt cát và sét, một lớp vỏ nâu từ cây chết bám trên hạt, một màng nước, và không khí trong các kẽ hở. Hình vẽ, không đúng tỉ lệ.
:::

Hãy nhìn @fig:mvl-soil-grain. Đất có bốn phần. Có *khoáng vật*: những hạt cát to, và sét gồm những phiến mỏng, nhỏ hơn tế bào rất nhiều. Có *chất hữu cơ*: phần còn lại của rễ, lá và động vật nhỏ, sau khi các sinh vật khác đã ăn. Nó màu nâu hoặc đen, nó kết các hạt đất lại với nhau, và ở phần lớn các cánh đồng nó chỉ chiếm vài phần trăm khối lượng. Có *nước*, một lớp màng phủ lên tất cả. Và có *không khí*.

Với một phân tử từ ngoài đến, mỗi phần là một lời mời. Trong nước nó có thể bơi. Trong không khí nó có thể bay. Chất hữu cơ là một mớ rối gồm mạch carbon dài và vòng, và với một phân tử không mang điện tích thì nó rất giống octanol. Còn sét thì có điện tích trên các phiến.

Khi một phân tử rời nước và ở lại trên một chất rắn hoặc trong chất rắn, ta gọi đó là **sự hấp thu và hấp phụ** (sorption). Tên gọi chung này không nói phân tử bị giữ bằng cách nào. Nó có thể bám trên bề mặt, hoặc đi vào mớ rối màu nâu như vào miếng bọt biển. Để ghi sổ, ta chỉ cần một con số.

$$ K_\mathrm{d} = \frac{\text{lượng chất trong một kilôgam đất khô}}{\text{lượng chất trong một lít nước của đất ấy}} $$ {#eq:mvl-kd}

Đây lại là một hệ số phân bố. Chất rắn thì đem cân chứ không đong, nên nó có đơn vị L/kg. Hãy đọc nó thế này: *một kilôgam đất chứa bằng ngần ấy lít nước.*

::: figure fig:mvl-held-and-free {fig=e2-02-held-and-free width=1}
Cùng một thứ đất với hai chất. Trái: một phân tử bị giữ, cứ chín phân tử ở hạt đất thì có một phân tử trong nước. Phải: một phân tử hầu như không bị giữ. Trong mỗi khoảnh khắc, có phân tử rời ra và có phân tử bị bắt lại. Hình vẽ, các chấm được đếm.
:::

## Chính là phần nâu {#sec:mvl-organic-carbon}

Hai người nông dân gửi đất của mình đi đo. Đất lấy từ cồn cát giữ được ít chất, còn đất lấy từ đầm lầy giữ được nhiều gấp một trăm lần. Chẳng lẽ phải đo mọi thứ đất trên Trái Đất với mọi chất? Như thế là vài triệu thí nghiệm.

Có một con đường ngắn. Với phân tử không mang điện tích, đất có loại cát nào, loại sét nào hầu như không quan trọng. Điều đáng kể là có bao nhiêu chất hữu cơ. Năm 1979, Chiou và cộng sự giải thích điều đó: các phân tử không bám trên mặt hạt đất. Chúng tan vào chất hữu cơ, như tan trong một chất lỏng kiểu octanol [@chiou1979]. Phần nâu nhiều gấp đôi thì giữ được gấp đôi.

::: law law:mvl-organic-carbon (Phần nâu giữ chất lại) {evidence=lab:mvl-cloth-holds-back lean="none: một quy tắc rút ra từ phép đo"}
Với một phân tử không mang điện tích, trong đất không quá nghèo chất hữu cơ,
$$ K_\mathrm{d} = f_\mathrm{oc}\,K_\mathrm{oc}, $$ {#eq:mvl-koc}
trong đó $f_\mathrm{oc}$ là phần khối lượng carbon hữu cơ trong đất khô, còn $K_\mathrm{oc}$ là một tính chất của phân tử: số lít nước ứng với mỗi kilôgam carbon hữu cơ.
:::

Thế là hàng triệu thí nghiệm rút lại thành hai danh sách ngắn. Một danh sách có một con số cho mỗi thứ đất, danh sách kia có một con số cho mỗi phân tử.

::: example ex:mvl-ddt-soil (DDT trên một cánh đồng)
Một cánh đồng có 2 phần trăm carbon hữu cơ. Với DDT, hồ sơ của ATSDR ghi $\log K_\mathrm{oc} = 5{,}18$ [@atsdrddt2022]. Đất này giữ được bao nhiêu?

Trước hết hãy đoán: $10^{5}$ nhân với một phần năm mươi, tức vài nghìn.

Phép tính: $K_\mathrm{oc} = 10^{5{,}18} = 151\,000$ L/kg, và $K_\mathrm{d} = 0{,}02 \times 151\,000 = 3000$ L/kg.

*Điều này có nghĩa là:* một kilôgam đất này, hai vốc tay, chứa DDT bằng ba mét khối nước. Trong một lít ruộng có 1,35 kg đất khô và chừng 0,3 L nước. Khi đó đất có $1{,}35 \times 3030 = 4090$ phần, còn nước có 0,3 phần. Trong 100 000 phân tử, bảy phân tử bơi. Tất cả số còn lại bị giữ.
:::

::: figure fig:mvl-more-carbon {fig=e2-02-more-carbon-holds-more width=1}
Một kilôgam đất giữ được bao nhiêu, theo phần carbon hữu cơ của nó, với DDT và với benzene. Cả hai thang đều là luỹ thừa của mười. Tính bằng @eq:mvl-koc từ các giá trị $K_\mathrm{oc}$ trong các bản hồ sơ [@atsdrddt2022; @atsdrbenzene2024].
:::

*Với mưa thì điều gì xảy ra?* Nước mưa ngấm dần xuống qua đất, và phân tử chỉ đi được trong những lúc nó bơi. Nếu nó bơi trong một phần vạn thời gian của mình thì nó đi chậm hơn nước một vạn lần. Hệ số ấy là $1 + 1{,}35 \times 3030/0{,}3$, khoảng 14 000. Giả sử nước xuống sâu thêm 40 xentimét trong một năm. Khi đó DDT xuống thêm ba phần trăm milimét. Bản hồ sơ nói cùng điều ấy bằng lời khác: DDT hầu như không xuống đến nước ngầm, và nó đi trên mặt đất khi chính đất bị nước cuốn trôi [@atsdrddt2022]. Lúc ấy nó là hành khách, ngồi trên một hạt đất.

Với benzene, $K_\mathrm{oc}$ vào khoảng 70, cũng phép tính ấy cho hệ số 7. Benzene xuống được đến nước ngầm, và vì thế một bồn xăng bị rò là chuyện của cái giếng. Chương 12 làm việc với hệ số này.

*Con số như thế chắc chắn đến đâu?* Với hexachlorobenzene, bản hồ sơ in ba giá trị $\log K_\mathrm{oc}$ từ ba nghiên cứu: 6,08; 5,22 và 3,59 [@atsdrhexachlorobenzene2015]. Giá trị lớn nhất gấp 300 lần giá trị nhỏ nhất. Đất mỗi nơi mỗi khác, thời gian chờ mỗi lần mỗi khác, và nước trong mẫu có thể lẫn chất nâu rất mịn mà không ai nhìn thấy. Khi thấy trong bảng chỉ có một giá trị, hãy hỏi thật ra đã có bao nhiêu giá trị.

## Khi phân tử mang điện tích {#sec:mvl-charge}

@eq:mvl-koc có một điều kiện, và đó không phải là dòng chữ nhỏ cuối trang: *phân tử không mang điện tích*.

::: figure fig:mvl-charge {fig=e2-02-charge-changes-all width=1}
Ba phân tử đi đến một phiến sét mang điện tích âm. Phân tử mang điện tích dương bị giữ lại. Phân tử mang điện tích âm bị đẩy ra và đi theo nước. Phân tử thứ ba không mang điện tích, và với nó thì phần nâu quyết định. Hình vẽ.
:::

Phiến của phần lớn các loại sét có nhiều điện tích âm hơn điện tích dương, vì những lí do mà E7 giải thích. Vậy một cation tìm được chỗ ở phiến sét, và đất nâu nhiều hay ít cũng không quan trọng với nó. Droge và Goss đã đo điều này cho nhiều phân tử hữu cơ mang điện tích dương. Tính trên mỗi chỗ có điện tích âm, sét giữ chúng mạnh gần bằng chất hữu cơ. Và kết quả thay đổi khi trong nước có các muối khác, vì ion của muối tranh cùng những chỗ ấy [@droge2013].

Một anion thì bị chính phiến sét ấy đẩy ra. Nó bơi theo nước. Nhiều thuốc diệt cỏ là acid yếu và trở thành anion trong ruộng, còn nitrate từ phân bón cũng là một anion. Người ta tìm thấy chúng trong nước ngầm, dù lớp đất phía trên đầy sét. Những phân tử có một mạch dài ở đầu này và một điện tích ở đầu kia thì làm cả hai việc cùng lúc. Chương 11 có một họ như vậy.

Vậy trước khi dùng bảng, hãy nhìn phân tử. Nó có nhóm acid hay nhóm amine không? $\mathrm{p}K_\mathrm{a}$ của nó là bao nhiêu, và pH của đất này là bao nhiêu? Nếu nó mang điện tích, hãy gấp bảng $K_\mathrm{oc}$ lại.

::: check chk:mvl-soil
1. Chất P có $K_\mathrm{oc} = 100$ L/kg, chất Q có $K_\mathrm{oc} = 100\,000$ L/kg. Cả hai đều không mang điện tích. Bạn tìm chất nào trong nước ngầm, và chất nào trong bụi mà gió cuốn lên từ một cánh đồng khô?
2. Người làm vườn trộn phân ủ vào một thứ đất cát nghèo, và carbon hữu cơ tăng từ 0,5 lên 2 phần trăm. $K_\mathrm{d}$ của P thay đổi thế nào?
3. Chất thứ ba là một acid đã mất proton trong đất này. Có người tính $K_\mathrm{d}$ của nó bằng $\log K_\mathrm{oc}$ lấy từ bảng. Bạn nói gì về con số ấy?
:::
