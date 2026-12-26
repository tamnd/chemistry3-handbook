---
title: Vài phân tử giữa đám đông
source: content/P3-chemical-thermodynamics/10-the-mixing-problem/02-a-few-among-many.md
source_hash: 250611fc
translator: agent:vi-2026-12
reviewed_by: ""
---

Khoảng năm 1802, ở Manchester, William Henry nén các chất khí vào nước. Ông có một cái bình thuỷ tinh chắc chắn, một cột thuỷ ngân, và đủ kiên nhẫn cho ít nhất năm mươi thí nghiệm. Khi có thêm một atmôtphe, nước nhận gấp đôi lượng khí lúc trước, và khi có thêm hai atmôtphe thì nhận gấp ba [@henry1803]. Rồi ông xả áp suất. Ông viết rằng nước đã nạp khí dưới ba atmôtphe "sủi bọt dữ dội", và phải một lúc sau toàn bộ phần khí thêm vào mới ra hết. Ông đã mở cái chai đầu tiên của chương này.

Kết quả của ông là một đường thẳng, giống như của Raoult. Nhưng đường của ông không chỉ vào áp suất hơi của chất tinh khiết. Ta hãy tìm xem nó chỉ vào đâu, với chất chloroform không nghe lời ở @sec:mix-first-test.

## Đầu hiếm của bảng {#sec:mix-rare-end}

Zawidzki cũng có những hỗn hợp chứa ít chloroform trong nhiều acetone. Đây là ba hỗn hợp đầu tiên, ở 35,17 °C, trung bình của hai lần đo [@zawidzki1900, Table 39]:

| $x$ của chloroform | $p$ của chloroform, mmHg | $p/x$, mmHg | $p$ theo định luật Raoult |
| --- | --- | --- | --- |
| 0,0595 | 9,3 | 156 | 17,4 |
| 0,1217 | 20,1 | 165 | 35,7 |
| 0,1835 | 31,8 | 173 | 53,8 |

Áp suất chỉ hơn một nửa giá trị của định luật Raoult một chút. Nhưng hãy nhìn cột thứ ba. Áp suất chia cho phần mol không phải là 293, và cả ba lần nó gần như cùng một con số. Càng ít phân tử chloroform, nó càng ít thay đổi. Vậy ở đầu hiếm, áp suất lại tỉ lệ với phần mol, với một hệ số khác. @fig:mix-henry-line cho thấy đường mới.

::: figure fig:mix-henry-line {fig=p3-10-henry-line width=1}
Chloroform trong nhiều acetone ở 35,17 °C. Các chấm là giá trị đo được [@zawidzki1900]. Đường của Raoult, vẽ đến 293 mmHg của chloroform tinh khiết, đi rất xa phía trên chúng. Các chấm rời số không theo một đường khác, đường sẽ đạt đến 148 mmHg tại $x = 1$.
:::

Các phân tử làm gì? @fig:mix-solute-among-strangers cho thấy một phân tử chloroform hiếm hoi. Láng giềng của nó toàn là acetone. Một phân tử thứ hai ở xa cũng chỉ thấy acetone. Mỗi phân tử ấy có cùng khả năng rời chất lỏng như phân tử kia. Vậy gấp đôi số phân tử thì gấp đôi áp suất. Đó là đường thẳng. Hệ số không phải là áp suất của chloroform tinh khiết, vì không ở đâu trong chất lỏng này một phân tử chloroform lại có những láng giềng như trong chloroform tinh khiết.

::: figure fig:mix-solute-among-strangers {fig=p3-10-solute-among-strangers width=1}
Một phân tử hiếm chỉ có phân tử lạ ở quanh mình. Gấp đôi số phân tử hiếm thì gấp đôi áp suất, chừng nào chúng không gặp nhau. Trong hình đông hơn ở bên phải, chúng gặp nhau, và đường thẳng kết thúc ở đó.
:::

::: law law:mix-henry (Định luật Henry) {evidence=lab:mix-zawidzki lean="none: một định luật tự nhiên đúng ở một giới hạn; bằng chứng là bảng số năm 1900 và các thí nghiệm của Henry"}
Khi B hiếm trong một chất lỏng, áp suất của nó ở trên chất lỏng tỉ lệ với phần mol của nó:
$$ p_\mathrm{B} = K_\mathrm{H}\,x_\mathrm{B} \qquad (x_\mathrm{B} \to 0). $$ {#eq:mix-henry}
Đây là **định luật Henry**. Hằng số Henry, $K_\mathrm{H}$, là một áp suất. Nó phụ thuộc vào B, vào dung môi và vào nhiệt độ.
:::

Nếu các phân tử lạ giữ B chặt hơn B tự giữ mình thì $K_\mathrm{H}$ nhỏ hơn $p_\mathrm{B}^*$. Nếu chúng giữ lỏng hơn thì nó lớn hơn. Trong một dung dịch lí tưởng, chúng giữ như nhau, hai hằng số bằng nhau, và hai định luật là một.

::: example ex:mix-henry-constant (Đường thẳng chỉ vào đâu?)
Định luật Henry đúng ở giới hạn khi không còn chloroform. Vậy hãy lấy $K = p/x$ ở hai hỗn hợp hiếm rồi đi tiếp đến số không theo một đường thẳng. Tại $x_1 = 0{,}0595$, nó là $K_1 = \qty{9.3}{mmHg}/x_1 = \qty{156.3}{mmHg}$, và tại $x_2 = 0{,}1217$, nó là $K_2 = \qty{20.1}{mmHg}/x_2 = \qty{165.2}{mmHg}$. Độ dốc là
$$ s = \frac{K_2 - K_1}{x_2 - x_1} = \qty{142}{mmHg}, $$
và tại số không, đường thẳng có giá trị
$$ K_\mathrm{H} = K_1 - s\,x_1 = \qty{148}{mmHg}. $$

*Chắc chắn đến đâu?* Sai số 0,1 mmHg ở áp suất thứ nhất làm giá trị thứ nhất dời đi 1,7 mmHg, và làm kết quả dời đi 3. Hàng thứ ba của bảng cho gần như cùng một đường, với 148,3. Ta sẽ dùng 148 mmHg và tin nó đến khoảng 5. Chloroform tinh khiết có 293,1. Trong acetone, nó cư xử như một chất có áp suất hơi chỉ bằng một nửa.
:::

## Khi chất này nghe lời, chất kia phải theo {#sec:mix-one-gives-other}

Trong cùng cái bình ấy, acetone là số đông, và @sec:mix-first-test đã thấy số đông nghe theo định luật Raoult. Chloroform thì hiếm và nghe theo Henry. Hai định luật cùng đúng ở một chỗ, đó có phải là tình cờ không? Không. Định luật Gibbs-Duhem buộc hai điều ấy vào nhau.

::: derivation der:mix-raoult-gives-henry (Từ Raoult cho A đến Henry cho B)
Ta biết A nghe theo định luật Raoult từ $x_\mathrm{A} = 1$ xuống đến một giá trị nhỏ hơn nào đó. Ta cần $p_\mathrm{B}$ trong cùng khoảng ấy.

*Bước 1. Viết định luật Gibbs-Duhem cho một thay đổi nhỏ của thành phần,* ở nhiệt độ và áp suất không đổi:
$$ x_\mathrm{A}\,\mathrm{d}\mu_\mathrm{A} + x_\mathrm{B}\,\mathrm{d}\mu_\mathrm{B} = 0. $$

*Bước 2. Đưa các áp suất vào.* Theo @eq:mix-mu-from-pressure, mỗi $\mu$ là một hằng số cộng với $RT\ln p$, nên $\mathrm{d}\mu = RT\,\mathrm{d}\ln p$. Chia cho $RT$:
$$ x_\mathrm{A}\,\mathrm{d}\ln p_\mathrm{A} + x_\mathrm{B}\,\mathrm{d}\ln p_\mathrm{B} = 0. $$ {#eq:mix-duhem-pressures}

*Bước 3. Dùng định luật Raoult cho A.* Từ $p_\mathrm{A} = x_\mathrm{A}\,p_\mathrm{A}^*$ suy ra $\ln p_\mathrm{A} = \ln x_\mathrm{A} + \ln p_\mathrm{A}^*$, và số hạng cuối là hằng số. Vậy $\mathrm{d}\ln p_\mathrm{A} = \mathrm{d}x_\mathrm{A}/x_\mathrm{A}$, và số hạng thứ nhất của bước 2 chỉ còn là $\mathrm{d}x_\mathrm{A}$.

*Bước 4. Đổi sang B.* Hai phần mol cộng lại bằng 1, nên $\mathrm{d}x_\mathrm{A} = -\mathrm{d}x_\mathrm{B}$. Bước 2 trở thành
$$ x_\mathrm{B}\,\mathrm{d}\ln p_\mathrm{B} = \mathrm{d}x_\mathrm{B}, \qquad \mathrm{d}\ln p_\mathrm{B} = \frac{\mathrm{d}x_\mathrm{B}}{x_\mathrm{B}} = \mathrm{d}\ln x_\mathrm{B}. $$

*Bước 5. Lấy tích phân.* Hai logarit có những bước bằng nhau thì chỉ khác nhau một hằng số. Gọi hằng số ấy là $\ln K_\mathrm{H}$. Khi đó $\ln p_\mathrm{B} = \ln x_\mathrm{B} + \ln K_\mathrm{H}$, và vì thế
$$ p_\mathrm{B} = K_\mathrm{H}\,x_\mathrm{B}. $$

Vì sao hằng số ấy không phải lúc nào cũng là $p_\mathrm{B}^*$? Ta chỉ có thể tìm được nó tại $x_\mathrm{B} = 1$, nơi B tinh khiết. Khoảng của ta không đi xa đến thế. Nếu A nghe theo định luật Raoult ở mọi nơi thì khoảng ấy đi đến tận B tinh khiết. Khi đó hằng số là $p_\mathrm{B}^*$, và B cũng nghe theo Raoult. Một bạn đồng hành lí tưởng làm cho bạn kia cũng lí tưởng.
:::

::: lean der:mix-raoult-gives-henry
**Máy tính đã kiểm tra điều này.** Lean đã kiểm tra các bước cho mọi khoảng bắt đầu từ A tinh khiết, dù khoảng ấy ngắn đến đâu. Nó tìm được một hằng số cho cả khoảng. Nó cũng kiểm tra nhận xét cuối: nếu khoảng ấy đi đến tận B tinh khiết và áp suất không nhảy bậc ở đó thì hằng số là $p_\mathrm{B}^*$. Định luật Gibbs-Duhem được đưa vào nguyên như thế, cùng với giả định rằng hơi là khí lí tưởng.
:::

Bước 1 cần áp suất không đổi, mà áp suất chung ở trên chất lỏng lại thay đổi một chút theo thành phần. Sai số cũng nhỏ như ở @der:mix-raoult-to-mu, và vì cùng một lí do.

## Chất khí trong nước {#sec:mix-gas-in-water}

Phần lớn những lần dùng định luật Henry là với chất khí. Oxygen ở 25 °C nóng hơn nhiệt độ tới hạn của nó rất nhiều, nên không có oxygen lỏng để mà so, và không có $p_\mathrm{B}^*$. Ở đây định luật Raoult không nói được gì. Định luật Henry không cần chất lỏng tinh khiết. Nó cần một hằng số đo được.

Các bảng in hằng số này dưới nhiều dạng. WebBook của NIST cho $k$, lượng chất tan trong 1 kg nước khi áp suất của chất khí là 1 bar [@linstrom2026]. Với một dung dịch loãng trong nước, hai hằng số liên hệ với nhau: 1 kg nước là 55,51 mol, nên

$$ x_\mathrm{B} \approx \frac{k\,p_\mathrm{B}}{\qty{55.51}{mol/kg}}, \qquad K_\mathrm{H} \approx \frac{\qty{55.51}{mol/kg}}{k}. $$ {#eq:mix-two-constants}

Những bảng khác viết định luật với nồng độ, $c_\mathrm{B} = k_c\,p_\mathrm{B}$, tính bằng mol/L. Với nước nguội, 1 L nặng khoảng 1 kg, nên $k_c$ gần như cùng một con số với $k$.

$K_\mathrm{H}$ lớn khi $k$ nhỏ. Trước khi tính, hãy xem bảng có hằng số nào, nếu không bạn sẽ cho sai lượng khí vào nước.

| Chất khí | $k$ ở 25 °C, mol/(kg bar) | $K_\mathrm{H}$ ở 25 °C, bar | $k$ ở 5 °C, mol/(kg bar) |
| --- | --- | --- | --- |
| nitơ | 0,00065 | 85 000 | 0,00089 |
| oxygen | 0,0013 | 43 000 | 0,0020 |
| carbon dioxide | 0,035 | 1600 | 0,062 |

Bảng của NIST ghi nhiều giá trị đo được cho mỗi chất khí, và chúng khác nhau đến khoảng 10 %. Chúng tôi lấy một giá trị cho mỗi chất. Các giá trị ở 5 °C được tính từ độ thay đổi theo nhiệt độ mà cũng bảng ấy cho.

Bảng này nói hai điều. Carbon dioxide tan vào nước tốt gấp 27 lần oxygen. Vì thế người ta nạp nó vào đồ uống. Và chất khí nào cũng tan *tốt hơn trong nước lạnh*. Ở 5 °C, nước nhận oxygen gấp 1,5 lần so với ở 25 °C (@fig:mix-gas-in-water). Một phân tử đi từ chất khí vào nước thì cho bớt năng lượng đi, vì các phân tử nước giữ nó một chút. Vậy nhiệt lại đuổi nó ra, như nhiệt đuổi hơi ra khỏi một chất lỏng.

::: figure fig:mix-gas-in-water {fig=p3-10-gas-in-water width=1}
1 kg nước nhận bao nhiêu khí khi áp suất của chất khí ấy là 1 bar, theo các hằng số trong WebBook [@linstrom2026]. Đường nào cũng đi xuống khi nước ấm lên. Thang ở phía trên chỉ dùng cho carbon dioxide.
:::

::: example ex:mix-oxygen-in-water (Oxygen cho một con cá)
Nước ngọt ở dưới không khí có áp suất 1 atm và 25 °C. Trong nước có bao nhiêu oxygen?

Không khí khô có 20,95 % oxygen. Ở trên mặt nước, một phần của áp suất là hơi nước, $p_\mathrm{w} = \qty{3.17}{kPa}$. Vậy áp suất của oxygen là
$$ p_\mathrm{B} = \qty{0.2095}{}\,(\const[4]{atm} - p_\mathrm{w}) = \qty{20.6}{kPa}. $$
Với $k = \qty{0.0013}{mol/(kg bar)}$, nước chứa
$$ b = k\,p_\mathrm{B} = \qty{2.67e-4}{mol/kg}, $$
và với $M = \qty{32.00}{g/mol}$, đó là $b\,M = \qty{8.6}{mg/kg}$.

*So sánh.* Công thức của Cục Khảo sát Địa chất Hoa Kỳ, dựa trên nhiều phép đo, cho 8,26 mg/L ở 25 °C và 12,77 mg/L ở 5 °C [@usgs2011]. Một lít nước ở 25 °C nặng 0,997 kg, nên giá trị của ta là 8,5 mg/L. Ta cao quá 3 %, ít hơn mức chênh lệch giữa các giá trị trong bảng của NIST với nhau.
:::

@fig:mix-fish-in-warm-water vẽ công thức này từ 0 đến 35 °C.

::: figure fig:mix-fish-in-warm-water {fig=p3-10-fish-in-warm-water width=1}
Lượng oxygen nhiều nhất mà nước ngọt giữ được dưới không khí ở 1 atm, theo công thức của [@usgs2011]. Mùa hè, nó bằng hai phần ba giá trị của mùa đông. Một con sông thật có thể có ít hơn, vì các sinh vật dùng oxygen, hoặc trong vài giờ có nhiều hơn, vì cây cỏ tạo ra oxygen khi có ánh sáng.
:::

::: misconception mis:mix-warm-holds-more (Nước ấm giữ được nhiều khí hơn)
*"Đường tan tốt hơn trong nước nóng, vậy chất khí cũng thế. Mà nhìn là thấy: khi nước ấm lên thì bọt hiện ra."*

Những cái bọt nói điều ngược lại. Chúng bám ở thành nồi ngay từ 50 °C, rất lâu trước khi nước sôi. Phần không khí tan trong nước lạnh không còn chỗ trong nước ấm nữa và phải đi *ra*. @fig:mix-misconception-gas-hides-in-warm tính điều đó cho một cái nồi, còn trong @lab:mix-fizzy thì chính cái cân của bạn cho thấy. Đường và oxygen đi ngược chiều nhau, và không có một quy tắc chung nào cho mọi thứ biết tan.
:::

::: figure fig:mix-misconception-gas-hides-in-warm {fig=p3-10-misconception-gas-hides-in-warm width=1}
Một cái nồi, hai nhiệt độ. Ở 20 °C, nước giữ được 9,1 mg oxygen trong một lít. Ở 35 °C, nó giữ được 6,9 mg, và phần thừa đi ra thành bọt. Tính bằng công thức của [@usgs2011].
:::

## Trở lại với cái chai {#sec:mix-bottle-account}

Bây giờ bạn trả lời được câu hỏi ở trang đầu. Trong cái chai đóng kín, ở khoảng trống dưới nắp có carbon dioxide. Áp suất của nó cân bằng với chất khí ở trong nước: thế hoá học của $\ce{CO2}$ ở trên và ở dưới mặt nước bằng nhau. Vì vậy không có gì thay đổi, suốt nhiều tháng.

Cái nắp mở ra. Chất khí ở trên mặt nước đi vào căn phòng, nơi carbon dioxide chỉ có áp suất khoảng 0,0004 bar. Nước vẫn như trước, và $\mu$ của $\ce{CO2}$ ở trong nước cũng vậy. Nhưng $\mu$ của $\ce{CO2}$ ở *trên* mặt nước thì đã giảm. Một chất dời chỗ khi $\mu$ của nó ở hai nơi khác nhau, và bây giờ thì chúng khác nhau (@fig:mix-bottle-account). Cái đã thay đổi không phải là chất lỏng. Đó là phía bên kia của cân bằng.

::: example ex:mix-bottle (Trong chai có bao nhiêu khí?)
Giả sử chất khí dưới nắp có áp suất 3,0 bar ở 25 °C. Một chai nước ngọt có 3 đến 5 bar ở dưới nắp [@kuntzleman2021], và ta lấy đầu thấp. Trong 1 kg nước có
$$ b = \qty{0.035}{mol/(kg bar)} \times \qty{3.0}{bar} = \qty{0.105}{mol/kg}, $$
và với $M = \qty{44.01}{g/mol}$, đó là $b\,M = \qty{4.6}{g/kg}$. Khi nước đã cân bằng với không khí của căn phòng thì còn lại
$$ b_2 = \qty{0.035}{mol/(kg bar)} \times \qty{4e-4}{bar} = \qty{1.4e-5}{mol/kg} $$
tức là chưa đến một phần nghìn gam. Vậy hơn 99,9 % chất khí ra đi. Việc này mất nhiều giờ.
:::

::: figure fig:mix-bottle-account {fig=p3-10-bottle-account width=1}
Cuốn sổ của cái chai, khi đóng và khi mở. Nước đã được nạp ở 3 bar, còn căn phòng chỉ có 0,0004 bar.
:::

Vì sao có bọt, sao chất khí không lặng lẽ đi ra qua mặt nước? Trong một cái bọt ở bên trong nước, áp suất ít nhất bằng áp suất của không khí, 1 bar. Nước đã được nạp ở 3 bar. Vậy với chất khí, một cái bọt carbon dioxide tinh khiết ở hơn 1 bar một chút là chỗ tốt hơn ở trong nước, và cái bọt lớn lên. Khi nắp còn đóng, áp suất trong bọt phải là 3 bar hoặc hơn, và cái bọt chẳng được lợi gì. Một cái bọt mới cần một chỗ khởi đầu, một túi khí tí hon trong một vết xước hay trong một sợi xơ. Trong bia, nó phải có bán kính khoảng 0,7 µm thì mới lớn lên được [@ligerbelair2021]. Vì thế các bọt nối nhau thành chuỗi từ cùng những điểm ấy trên thành chai.

Bạn cũng có thể gọi bọt ra mà không cần thêm một chút khí mới nào. Chỉ cần giảm áp suất: khi áp suất ở trên mặt nước hạ xuống, ngay cả nước đã để hở một giờ cũng lại cho bọt. Chúng tôi chỉ kể lại điều này chứ không bảo bạn làm, vì cách làm thông thường dùng một ống tiêm bịt kín, mà bình kín không phải là chỗ cho thứ nước đang sinh ra khí.

::: check chk:a-few-among-many
1. Trong @fig:mix-check-henry, chất khí nào có $k$ lớn hơn, và chất nào có $K_\mathrm{H}$ lớn hơn?
2. Một cái chai đóng kín đứng ngoài nắng và ấm lên. Lượng khí trong chai không đổi. Áp suất dưới nắp thay đổi thế nào, và vì sao?
3. Trong một dung dịch loãng, dung môi nghe theo định luật Raoult. Một bạn học sinh viết: "Vậy theo Gibbs-Duhem, chất tan cũng nghe theo định luật Raoult." Bạn ấy đã đọc quá nhanh ở bước nào của @der:mix-raoult-gives-henry?
:::

::: figure fig:mix-check-henry {fig=p3-10-check-henry width=0.8}
Dùng cho các câu hỏi. Lượng của hai chất khí R và S trong 1 kg nước ở 25 °C, theo áp suất của mỗi chất khí.
:::
