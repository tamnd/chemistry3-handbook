---
title: Bài tập
source: content/M3-materials-chemistry/12-joining-unlike-things/exercises.md
source_hash: 5603dd00
translator: agent:vi-2026-12
reviewed_by: ""
---
Nếu bài không nói gì khác, hãy lấy 3,0 GPa cho mọi thứ nhựa. Tỉ lệ là tỉ lệ thể tích. Mọi bài đều làm bằng giấy và bút chì. Không ai cắt, bẻ hay mài một sợi thuỷ tinh, một sợi carbon, hay một chi tiết có chúng bên trong.

## Những bước đầu tiên

::: exercise exr:ply-thirty-percent {level=1 kind=computation}
Vỏ một chiếc thuyền nhỏ chỉ có 30 phần trăm sợi thuỷ tinh, mỗi sợi 68,2 GPa, tất cả theo một hướng.

1. Tính môđun dọc và ngang sợi.
2. So cả hai với chi tiết của @ex:ply-glass, loại có 60 phần trăm sợi. Giá trị nào trong hai giá trị giảm nhiều hơn?
3. Bây giờ, khi kéo dọc theo sợi, các sợi gánh phần nào của tải?
:::

::: exercise exr:ply-partners-and-jobs {level=1 kind=context}
Bốn thứ: một chiếc lốp xe đạp có sợi vải trong cao su, một bức tường gạch và vữa, một cánh chuồn chuồn với các gân của nó, và một tấm bìa các-tông gợn sóng.

1. Đâu là nền, đâu là cốt? Hãy viết "không có câu trả lời hay" ở chỗ nào như thế.
2. Thành phần nào gánh lực kéo, và thành phần kia để làm gì?
3. Nếu thành phần thứ hai vắng mặt thì thiếu mất điều gì? Một câu cho mỗi thứ.
:::

::: exercise exr:ply-weaker-side {level=1 kind=computation}
Sợi của @ex:ply-critical, dày 16,8 µm với 3179 MPa, được giao mà không có lớp phủ. Khi ấy mặt tiếp giáp chỉ chịu được 15 MPa. Chúng tôi chọn con số này.

1. Bây giờ chiều dài tới hạn là bao nhiêu?
2. Một người thợ cắt sợi thành những đoạn 1,0 mm. Với mặt tiếp giáp tốt, chúng đã đủ dài. Bây giờ thì sao, và một chi tiết gãy sẽ trông như thế nào?
3. Nêu hai cách cứu chi tiết ấy mà không cần lớp phủ mới.
:::

::: exercise exr:ply-threads-in-a-paddle {level=1 kind=estimation}
Bàn tay đang cầm bao nhiêu sợi? Cán mái chèo là một cái ống, ngoài rộng 30 mm, thành dày 1 mm. Chúng tôi chọn các kích thước này. Các sợi chạy dọc theo ống, dày 7 µm và chiếm 60 phần trăm chỗ.

1. Đoán trước đã: một nghìn, một trăm nghìn hay một triệu?
2. Ước lượng con số ấy từ diện tích của thành ống và diện tích của một sợi.
3. Một sợi đứt. Ở chỗ ấy cán mất phần nào của tải? Vì sao đó là tin tốt, khi so với một cái cán chỉ bằng một chất rắn?
:::

## Hai ý

::: exercise exr:ply-share-from-density {level=2 kind=computation}
Một chi tiết bằng sợi carbon trong nhựa có khối lượng riêng 1,62 g/cm³. Sợi có 1,75 [@wikipediatensilestrength2026], còn với nhựa chúng tôi chọn 1,28.

1. Tính tỉ lệ sợi theo thể tích.
2. Tính tỉ lệ theo khối lượng.
3. Chi tiết ấy có 2 phần trăm bọt khí mà bạn không biết. Tỉ lệ sợi thật lớn hơn hay nhỏ hơn kết quả của bạn? Hãy tính.
:::

::: exercise exr:ply-ski {level=2 kind=context}
@fig:ply-problem-ski cho thấy một lát cắt qua ván trượt tuyết: các lớp cứng vững ở trên và ở dưới, một lõi gỗ nhẹ ở giữa, và một cạnh thép. Một chiếc ván của năm 1950 có nhôm bọc quanh lõi gỗ dán [@wikipediaski2026].

1. Bạn trượt qua một chỗ trũng. Tuyết đỡ hai đầu ván, còn bạn đứng ở giữa. Lớp nào bị kéo dãn, lớp nào bị ép, và lớp nào hầu như không chịu cả hai?
2. Có người muốn bỏ cái lõi đi, vì "nó chẳng gánh gì". Độ cứng vững sẽ ra sao?
3. *Keo* giữa lớp ngoài và lõi phải làm gì? Hãy nghĩ đến chồng giấy rời của @lab:ply-loose-or-joined.
4. Cạnh ván có việc gì, và vì sao nó không làm bằng gỗ?
:::

::: figure fig:ply-problem-ski {fig=m3-12-problem-ski width=1}
Một lát cắt qua ván trượt tuyết, vẽ dày hơn thật.
:::

::: exercise exr:ply-equal-pull {level=2 kind=derivation}
Suy ra @eq:ply-across. Hai chất rắn xếp nối tiếp và bị kéo. Cả chiều dài là $L$, và chất thứ nhất chiếm phần $V_\mathrm{f}L$ của nó.

1. Vì sao ứng suất ở cả hai bằng nhau?
2. Viết độ dãn của mỗi phần theo môđun của nó. Cộng lại.
3. Chia cho $L\sigma$, và so với @eq:ply-across.
4. Cho $E_\mathrm{f}$ tăng mãi không dừng. Còn lại gì? Kiểm tra với hệ số 2 của @sec:ply-same-stretch.
:::

::: exercise exr:ply-broken-face {level=2 kind=context views=true}
Ba chi tiết bằng sợi thuỷ tinh trong nhựa bị bẻ gãy trong một phòng thí nghiệm. @fig:ply-problem-face cho thấy mỗi chi tiết nhìn từ bên cạnh, và cũng mặt gãy ấy nhìn từ trên xuống.

1. Hãy nhìn các đầu sợi. Ở chi tiết nào chúng đã trượt xa, ở chi tiết nào trượt một ít, và ở chi tiết nào không trượt chút nào?
2. Hãy nhìn mặt gãy từ trên xuống. Các lỗ trống là của cái gì?
3. Nếu cả ba có sợi dài như nhau, vết nứt phải trả giá cao nhất ở chi tiết nào? Hãy dùng cụm từ *chiều dài tới hạn* trong câu trả lời.
4. Trong một chi tiết có bọt khí bên cạnh sợi. Điều gì đã không ổn, và vào lúc nào?
:::

::: figure fig:ply-problem-face {fig=m3-12-problem-broken-face width=1}
Ba chi tiết gãy: hàng trên nhìn từ bên cạnh, hàng dưới nhìn từ trên xuống. Hình phác.
:::

::: exercise exr:ply-three-points {level=2 kind=data}
Một nhóm làm những khối có nhiều vách mỏng bằng một thứ gốm, chính là khoáng vật của xương, rồi lấp đầy khoảng trống giữa các vách bằng một polymer [@tabrizian2023]. Các khối ấy được làm ra với hi vọng một ngày nào đó thay cho xương.

| Gốm, tỉ lệ thể tích | Môđun đo được / GPa |
| ---: | ---: |
| 0,60 | 10,11 |
| 0,70 | 14,36 |
| 0,80 | 19,75 |

Hãy lấy 3 GPa cho polymer. Với gốm, lấy 83 GPa, giá trị của men răng. Chúng tôi chọn cả hai.

1. Tính cả hai giới hạn cho mỗi khối.
2. Vẽ chúng theo tỉ lệ gốm, và đặt ba điểm vào. Các điểm gần đường trên hay đường dưới hơn?
3. Vị trí ấy nói gì về cách gốm đi xuyên qua khối?
4. Có người nói: "Các khối nằm trên đường phía trên, chỉ là gốm mềm hơn ta tưởng." Với từng khối, gốm sẽ phải cứng vững đến đâu? Điều gì chống lại ý này?
:::

::: exercise exr:ply-five-times-thinner {level=2 kind=context}
Một quảng cáo viết: "Sợi carbon bền gấp năm lần thép, vì vậy khung xe của chúng tôi có thể mỏng đi năm lần." Một chi tiết có sợi carbon dọc theo lực kéo đứt ở 1240 MPa và có 181 GPa [@wikipediaspecificstrength2026; @wikipediaspecificmodulus2026]. Thép 1025 bắt đầu nhường ở 248 MPa và có 200 GPa [@milhdbk1994a].

1. Phần nào của câu quảng cáo là đúng?
2. Ống mỏng đi năm lần. Độ cứng vững của nó khi bị kéo thay đổi thế nào?
3. Câu ấy che đi điều thứ hai nào? Hãy nghĩ đến hướng.
4. Viết một quảng cáo trung thực gồm hai câu.
:::

## Mỗi bài một buổi tối

::: exercise exr:ply-square-of-n {level=3 kind=derivation}
Vì sao một chồng $n$ dải đã dán, khi bị uốn, cứng vững gấp $n^2$ lần $n$ dải rời? Và một tấm ghép mà các lớp không giống nhau thì sao?

::: figure fig:ply-problem-sheets {fig=m3-12-problem-sliding-sheets width=1}
Một chồng bị uốn, bên trái để rời và bên phải đã dán. Hãy nhìn các đầu tự do.
:::

1. Độ cứng vững của một dải có bề dày $t$ là $k\,t^3$, theo @eq:idx-plate. Viết độ cứng vững của $n$ dải rời và của một dải có bề dày $nt$. Rồi chia.
2. Trong một chồng đã dán, một lớp nằm giữa hai khoảng cách $a$ và $b$ tính từ giữa chồng có phần đóng góp $(b^3 - a^3)$, nhân với môđun của nó. Hãy kiểm tra rằng $n$ lớp giống nhau cho kết quả của bước 1.
3. Lấy một tấm gỗ dán năm lớp dày như nhau với $E$, $0{,}05E$, $E$, $0{,}05E$, $E$. Tính độ cứng vững của nó khi uốn dọc theo tấm ván, so với một tấm ván đặc có $E$. Rồi tính theo chiều ngang.
4. Làm như thế với ba lớp. Với một tấm kệ gác trên hai giá đỡ, bạn sẽ chọn tấm nào, và đặt nó theo chiều nào?
:::

::: exercise exr:ply-index-of-a-pole {level=3 kind=derivation}
Trong Chương 5, bạn đã chọn một chất rắn cho cây sào nhẹ và cứng vững. Bây giờ *tỉ lệ sợi* cũng là một đại lượng được tự chọn.

1. Viết khối lượng riêng $\rho(V)$ và môđun $E(V)$ dọc theo sợi, cho sợi carbon với 257 GPa và 1,75 g/cm³ trong một thứ nhựa với 3,0 GPa và 1,28 g/cm³.
2. Đưa cả hai vào chỉ số $M_2 = \sqrt{E}/\rho$ @eq:idx-m2. Tính nó cho $V = 0$; 0,6; 0,7 và 1.
3. Từ tỉ lệ nào trở lên thì cây sào tốt hơn cây sào bằng hợp kim nhôm, với $M_2 = 3{,}05$? Thử vài giá trị.
4. Ở $V = 1$, chỉ số vẫn còn tăng. Vì sao không ai làm một cây sào chỉ có sợi mà không có chút nhựa nào? Nêu hai lí do từ chương này.
:::

::: exercise exr:ply-warm-held {level=3 kind=computation}
Trong @ex:ply-warm-pair, một dải nhựa nằm trên một thanh ray thép dày. Bây giờ đó là một dải nhôm. Nó nở $23{,}1\times10^{-6}$ cho mỗi kelvin [@wikipediathermalexpansion2026] và có 68 GPa [@wikipediayoungsmodulus2026]. Thép nở $12\times10^{-6}$. Cả hai nóng thêm 40 K. @fig:ply-warm cho thấy cặp của ví dụ ấy.

1. Tính ứng suất trong nhôm, khi keo giữ chắc ở mọi chỗ.
2. Độ nở của chất nhựa khác thép nhiều gấp mười hai lần so với nhôm. So hai ứng suất. Điều gì làm bạn ngạc nhiên?
3. Bây giờ lấy một lớp phủ bê tông, 30 GPa, trên cùng thanh thép ấy. Hai độ nở khác nhau nhiều nhất là $1\times10^{-6}$. Tính ứng suất. Bê tông rách ở 2 đến 5 MPa [@wikipediatensilestrength2026]. Về mặt này nó có an toàn không, và nếu chênh lệch lớn như với nhôm thì sao?
4. Khi gắn hai chất rắn sẽ nóng lên với nhau, bạn sẽ nhìn vào *hai* tính chất nào trước?
:::

::: exercise exr:ply-half-angle {level=3 kind=data views=true}
Hãy dùng @fig:ply-turn và chín thanh trong `data/M3/turned-fibre`. Mô hình đứng sau đường ấy là
$$ \frac{1}{E(\theta)} = \frac{\cos^4\theta}{E_1} + \frac{\sin^4\theta}{E_2} + \left(\frac{1}{G} - \frac{2\nu}{E_1}\right)\sin^2\theta\cos^2\theta $$
với $E_1 = 210$, $E_2 = 7{,}3$ và $G = \qty{5.15}{GPa}$, còn $\nu = 0{,}26$ [@chamis1978].

1. Ở góc nào thì lớp ấy còn một nửa của 210 GPa? Đọc trên đường trước, rồi tính.
2. Ở 10 độ, số hạng nào trong ba số hạng lớn nhất? Nó thuộc về thành phần nào?
3. Đặt một cây bút chì lên bàn làm "sợi", và xoay một cái thước làm "lực kéo" đi đúng góc ấy. Sau 30 cm, cái thước chỉ lệch khỏi hướng của bút chì bao xa?
4. Một người thợ đặt sợi bằng tay và lệch 3 độ. Tính xem điều đó làm mất bao nhiêu. Bạn sẽ viết gì vào bản hướng dẫn?
:::

::: exercise exr:ply-plates-across {level=3 kind=estimation}
Có bao nhiêu phiến khoáng vật nằm chắn ngang thành của một khúc xương?

1. Thành xương dày 5 mm. Chúng tôi chọn con số này. Một phiến dày 1,5 đến 4 nm, và khoáng vật chiếm 40 phần trăm chỗ. Hãy ước lượng một cây kim đi xuyên qua thành sẽ gặp bao nhiêu phiến, nếu mọi phiến đều nằm phẳng chắn ngang.
2. Con số ấy nằm giữa hai giá trị nào, khi bạn dùng phiến mỏng nhất và phiến dày nhất?
3. Một vết nứt đi cùng đường ấy. Ở mỗi phiến nó lệch khỏi đường thẳng một chút, chẳng hạn 5 nm. Đường đi của nó dài thêm bao nhiêu? Điều này có giải thích được độ dai không?
4. Ở các mặt tiếp giáp còn phải có gì xảy ra nữa? Nêu hai điều từ @sec:ply-weak-wall.
:::
