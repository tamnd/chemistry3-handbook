---
title: Nước kể nó đã rơi ở đâu
source: content/F3-measurement-and-statistics-for-chemists/12-atomic-weights/06-water-tells-where-it-fell.md
source_hash: c39643de
translator: agent:vi-2026-12
reviewed_by: ""
---

Trên bàn có hai chai nước sông, và cả hai đều đã rơi mất nhãn. Một chai từ Alaska, một chai từ Florida. Nước trông giống hệt nhau, và nó đã được lọc, nên không còn chút bùn nào để đoán. Bạn có còn phân biệt được hai chai không?

Bạn đã có sẵn dụng cụ. Đến giờ, khoảng của hydrogen là một chuyện phiền. Ở đây nó thành một món quà: nếu nước mỗi nơi một khác thì nước mang theo nơi chốn của mình.

## Những giọt đầu tiên là những giọt nặng {#sec:awt-rain-out}

Sao mưa lại phải khác nhau? Gần như toàn bộ mưa đến từ biển, và biển thì được trộn đều. Thay đổi xảy ra trên đường đi. Một phân tử nước có hydrogen nặng ở lại trong chất lỏng nhiều hơn phân tử nhẹ một chút. Vì vậy hơi trên mặt nước nhẹ hơn nước, ở 5 °C là khoảng 100 ‰ [@usgsranges2002, p. 5]. Ta lấy con số này đúng như người ta đã đo.

Bây giờ hãy đi theo một đám mây. Nó rời biển với $-100$ ‰. Khi một phần của nó thành mưa, các giọt nặng hơn phần hơi ở lại. Vậy mỗi trận mưa lấy đi nhiều nguyên tử nặng hơn phần mình đáng có, và phần mây còn lại nhẹ đi. Trận mưa sau được làm từ phần còn lại nhẹ hơn ấy (@fig:awt-rain-on-its-way).

::: figure fig:awt-rain-on-its-way {fig=f3-12-rain-on-its-way width=1 interactive=rain-on-its-way}
Một đám mây và bốn trận mưa, do chúng tôi tính. Trên mỗi đám mây: phần nước còn lại. Trong mây: delta của nó. Phía dưới: delta của mưa. Mỗi trận mưa lấy đi một phần năm lượng nước đang có.
:::

::: derivation der:awt-rain (Một trận mưa làm gì với một đám mây) {lean="none: một phép cân bằng các nguyên tử nặng với một phép chia; nội dung nằm ở mô hình"}
Trước trận mưa, đám mây có tỉ số $R$ giữa nguyên tử nặng và nguyên tử nhẹ. Một phần $f$ của nước trong mây ở lại dạng hơi, với tỉ số mới $R'$. Phần còn lại rơi xuống. Hơi nhẹ hơn mưa 100 ‰, nên mưa có $R'/0{,}9$. Các nguyên tử nặng ít đến mức ta có thể đếm nước theo các nguyên tử nhẹ. Không nguyên tử nặng nào mất đi, và vì thế
$$ R = f R' + (1 - f)\,\frac{R'}{\qty{0.9}{}}, \qquad \frac{R'}{R} = \frac{1}{f + (1-f)/\qty{0.9}{}}. $$ {#eq:awt-rain}
Với $f = 0{,}8$ thì được 0,9783. Mỗi trận mưa như thế nhân tỉ số với 0,9783, cả trong mây lẫn trong trận mưa tiếp theo.
:::

Trận mưa thứ nhất có $0{,}9783 - 1$, tức $-22$ ‰. Trận thứ hai có $0{,}9783^2 - 1$, tức $-43$ ‰, và trận thứ tư có $-84$ ‰. Sau tám trận mưa, đám mây còn 17 phần trăm lượng nước, và mưa ở $-161$ ‰.

Đám mây này còn nghèo nàn. Nó giữ một nhiệt độ từ bãi biển đến ngọn núi, và dọc đường nó không nhận thêm nước. Nhưng nó đoán trước ba điều mà bạn có thể đi tìm. Mưa phải nhẹ dần khi đi sâu vào lục địa. Mưa phải nhẹ dần khi lên núi, vì không khí đi lên thì lạnh đi và mất nước. Và mưa phải nhẹ dần về phía hai cực, nơi không khí đã qua một quãng đường dài và lạnh. Bản báo cáo về khoảng của các nguyên tố kể đúng ba điều ấy: khoảng cách đến bờ biển, độ cao và vĩ độ. Trên sườn núi đón gió, cứ 100 m độ cao thì chênh 1,5 đến 4 ‰ [@usgsranges2002, p. 5].

## Một bản đồ làm bằng hydrogen {#sec:awt-river-map}

Trong nhiều năm, Cục Khảo sát Địa chất Hoa Kỳ giữ lại mẫu nước từ các con sông của nước này và đo đồng vị trong đó. Bản báo cáo có 4791 giá trị cho hydrogen từ 391 nơi [@usgsrivers2000]. @fig:awt-river-map có một chấm cho mỗi nơi, và không vẽ gì khác. Chúng tôi không vẽ bờ biển, cũng không vẽ biên giới.

::: figure fig:awt-river-map {fig=f3-12-river-map width=1}
Delta trung bình của hydrogen trong các con sông của Hoa Kỳ. Dữ liệu: [@usgsrivers2000].
:::

Bạn thấy bờ vịnh Mexico là một chuỗi chấm đỏ sẫm, còn các dãy núi miền Tây thì xanh sẫm. Gần như có thể vẽ cả đất nước từ độ nặng của hydrogen. Hãy nhìn cả bờ phía tây nữa. Nhiều con sông gần đại dương có màu cát, và vào sâu vài trăm kilômét thì chúng xanh sẫm. Ở giữa là những dãy núi.

::: example ex:awt-rivers (Hai cái chai)
Sông Tanana ở Nenana, Alaska, được lấy mẫu mười lần, và trung bình các delta là $-167{,}6$ ‰. Fisheating Creek ở Florida có mười hai mẫu với trung bình $+0{,}6$ ‰. Đó là trung bình thấp nhất và cao nhất trong cả 391 nơi. Các nguyên tử khối là bao nhiêu, và một mẫu có đủ để phân biệt hai cái chai không?

*Giải.* Theo @der:awt-from-delta, hydrogen của sông Tanana có nguyên tử khối 1,0079555, còn của con lạch là 1,0079818. Trong một triệu nguyên tử hydrogen có 130 nguyên tử nặng ở Alaska và 156 ở Florida.

*Một mẫu.* Con sông thay đổi theo mùa. Từng giá trị phân tán quanh trung bình 2,6 ‰ ở sông Tanana và 6,1 ‰ ở con lạch (@fig:awt-two-rivers). Chênh lệch là 168 ‰. Một giọt là đủ.

*Nhìn lại.* Trên thang của bảng, cả hai đều là "1,0080". Chúng khác nhau ở chữ số thập phân thứ năm, và chênh lệch bằng một phần mười khoảng của hydrogen. Vậy tất cả các con sông này gộp lại chỉ dùng một phần nhỏ của khoảng, và phần còn lại là cho các chất khí ở @fig:awt-interval-of-hydrogen.
:::

::: figure fig:awt-two-rivers {fig=f3-12-two-rivers width=0.85}
Hai con sông qua ba năm. Các đường đứt là trung bình, và bên cạnh là các nguyên tử khối. Dữ liệu: [@usgsrivers2000].
:::

Alaska với Florida là trường hợp dễ. Bây giờ hãy lấy một chai có $-100$ ‰. Trong bộ dữ liệu này, mười nơi ở Nevada có trung bình $-104$ ‰, mười nơi ở North Dakota $-102$ ‰, và 21 nơi ở Washington $-99$ ‰. Vậy hydrogen không cắm một cái đinh ghim lên bản đồ. Nó gạch bỏ phần lớn bản đồ, và nhiều khi bạn chỉ cần có thế. Nó nói: chai này không phải từ Florida.

Và một con sông không phải là một cái ca hứng mưa. Nước ở chân cầu đến từ cả vùng đất phía trên, từ tuyết cũ và từ mưa đêm qua. Delta thuộc về cả vùng đất ấy, không thuộc về cây cầu.

## Hai nhân chứng {#sec:awt-two-witnesses}

Còn một cái bẫy thứ hai. Nước đứng dưới nắng thì bay hơi. Các phân tử nhẹ rời đi dễ hơn một chút, nên phần còn lại nặng lên. Khi ấy một cái ao ở xứ lạnh có thể bị coi là mưa của xứ ấm. Bạn có phát hiện được không?

Oxygen cũng có một đồng vị nặng hiếm, ¹⁸O, và mưa đối xử với nó như với hydrogen nặng, có điều nhẹ tay hơn. Hơi nhẹ hơn 11 ‰ chứ không phải 100 [@usgsranges2002, p. 41]. Vậy mỗi loại nước có hai delta. @fig:awt-two-heavy-atoms vẽ chúng cho mọi con sông.

::: figure fig:awt-two-heavy-atoms {fig=f3-12-two-heavy-atoms width=0.85}
Hai delta của mỗi con sông. Đường thẳng đi qua mọi mẫu, trừ bốn mẫu nằm rất xa. Chấm bên phải là nước từ một lòng chảo ở tây bắc Sahara. Dữ liệu: [@usgsrivers2000; @usgsranges2002, pp. 5 and 41].
:::

Các con sông nằm trên một đường thẳng. Độ dốc của nó là 8,2: cứ mỗi phần nghìn ở oxygen thì hydrogen đổi khoảng tám phần nghìn. Đám mây nghèo nàn của ta cho 9,2 sau tám trận mưa, nên nó đã nắm được điều chính. Điều nó không giải thích là đường ấy đi cao hơn nước biển, ở điểm 0 và 0, một đoạn 9 ‰.

Sự bay hơi đi một lối khác. Trong lòng chảo sa mạc, oxygen ở $+31{,}3$ ‰. Trên đường thẳng, như thế hydrogen phải là $+265$ ‰, nhưng ở đó nó chỉ là $+129$ ‰. Nước đã rời khỏi đường. Vậy hai delta kể nhiều hơn một. Nếu chúng khớp nhau, bạn thấy mưa. Nếu không, nước đã đứng dưới nắng, hoặc đã gặp chuyện gì khác. (Bốn mẫu nước sông cũng nằm xa đường thẳng, cách khoảng 40 đến 65 ‰. Bản báo cáo không giải thích chúng, và chúng tôi cũng không giải thích được.)

## Ai muốn biết nước từ đâu đến? {#sec:awt-who-asks}

Nước cam ở đầu chương là một câu trả lời. Cây cam hút nước mưa của nơi nó sống, rồi lá cây làm bay hơi một phần. Vì vậy nước trong quả nặng hơn mưa ở đó, có khi đến 40 ‰ [@usgsranges2002, p. 6]. Ai pha đầy xi rô bằng nước của một nơi mát hơn thì kéo delta xuống.

Tuyết cũng giữ delta của mình. Vào thời lạnh, các đám mây mất nhiều nước hơn trước khi tới vùng băng, và tuyết nhẹ hơn. Một lõi băng dài lấy từ sông băng giữ các lớp chồng lên nhau, và các delta phân biệt thời lạnh với thời ấm. Với nước ngầm, ta có thể hỏi nó đã rơi thành mưa ở đâu và khi nào [@usgsranges2002, p. 5]. @fig:awt-who-asks-for-origin đặt ba câu hỏi ấy cạnh nhau.

::: figure fig:awt-who-asks-for-origin {fig=f3-12-who-asks-for-origin width=1}
Ba loại nước và câu hỏi dành cho chúng.
:::

Bây giờ hãy trở lại ô hydrogen trong bảng tuần hoàn. Ô ấy ghi [1,00784; 1,00811], và lúc đầu trông như người ta đã đo không xong. Đọc lại bây giờ, bạn thấy một thế giới có mưa rơi, có lá cây thở, có sông băng dày lên, và mỗi thứ để lại một dấu vết ở chữ số thập phân thứ năm.

::: check chk:water-tells-where-it-fell
1. Vì sao trận mưa thứ hai của một đám mây nhẹ hơn trận thứ nhất?
2. Hai thị trấn ở cùng độ cao và cách bờ biển như nhau. Theo chiều gió thổi, một thị trấn ở trước dãy núi và một ở sau. Mưa ở thị trấn nào nhẹ hơn?
3. Một chai nước có $-60$ ‰ cho hydrogen và $-8{,}5$ ‰ cho oxygen. Nó có giống nước mưa chưa ai làm thay đổi không? Hãy dùng độ dốc 8,2 và đoạn cao hơn 9 ‰.
4. Ở một nơi, mưa mùa đông nhẹ hơn mưa mùa hè. Muốn được như thế, bạn sẽ đổi phần nào trong mô hình của chúng ta?
:::
