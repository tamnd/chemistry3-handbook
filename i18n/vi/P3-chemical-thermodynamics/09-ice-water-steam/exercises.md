---
title: Bài tập
source: content/P3-chemical-thermodynamics/09-ice-water-steam/exercises.md
source_hash: d919a741
translator: agent:vi-2026-12
reviewed_by: ""
---

Một sao là bước đầu tiên. Hai sao cần đến hai ý, hoặc một hình vẽ, hoặc những con số của người khác. Ba sao có thể mất cả một buổi tối, và mỗi bài ba sao có một gợi ý trong phần lời giải. Bút chì và máy tính bỏ túi là đủ cho tất cả. Không bài nào bảo bạn đun, ép hay làm lạnh thứ gì.

Các giá trị sau dùng cho cả trang. Nước: nhiệt nóng chảy 6,01 kJ/mol, nhiệt hoá hơi 40,65 kJ/mol ở 100 °C và 44,0 kJ/mol ở 25 °C. Nước sôi ở 373,12 K tại 1,013 bar. $R = 8{,}314$ J/(mol K). Một mol nước là 18,0 g.

## Những bước đầu

::: exercise exr:ice-unknown-map {level=1 kind=data}
@fig:ice-problem-unknown có bản đồ của một chất tưởng tượng với ba chỗ được đánh dấu.

1. Ở mỗi chỗ là pha nào?
2. Tại 1 bar, chất ấy sôi ở nhiệt độ nào? Hãy đọc trên hình.
3. Chất rắn có đặc hơn chất lỏng không? Làm sao bạn thấy điều đó?
4. Bạn bắt đầu ở chỗ 1 và đun nóng chất rắn tại 0,05 bar. Pha nào đến tiếp theo?
:::

::: figure fig:ice-problem-unknown {fig=p3-09-problem-map-of-an-unknown width=0.9}
Dùng cho @exr:ice-unknown-map. Một chất tưởng tượng. Trục áp suất là trục logarit.
:::

::: exercise exr:ice-mexico {level=1 kind=computation}
Một thành phố lớn nằm cao hơn mặt biển 2250 m. Công thức đứng sau @fig:ice-height cho áp suất ở đó là 0,783 bar. Nước sôi ở thành phố này nóng bao nhiêu? Nó kém nước sôi ở mặt biển bao nhiêu độ?
:::

::: exercise exr:ice-bottle {level=1 kind=context}
Một cái chai lấy từ tủ lạnh ra ở 5 °C và đặt trong căn phòng 28 °C. Áp suất hơi của nước là 0,0087 bar ở 5 °C và 0,0378 bar ở 28 °C.

1. Từ độ ẩm tương đối nào trở lên thì mặt ngoài của chai bị ướt?
2. Căn phòng có độ ẩm 40 phần trăm. Chai có ướt không?
3. Một người hàng xóm nói rằng nước ngấm qua thuỷ tinh ra ngoài. Hãy nêu một quan sát đơn giản trái với điều đó.
:::

::: exercise exr:ice-room-air {level=1 kind=estimation}
Trong không khí của một căn phòng có bao nhiêu nước? Lấy 50 m³ ở 25 °C với độ ẩm 60 phần trăm. Hãy đoán trước: một thìa, một cốc, hay một xô? Rồi tính bằng các con số của @fig:ice-dew.
:::

## Hai ý

::: exercise exr:ice-sulfur-melts {level=2 kind=computation}
Lưu huỳnh đơn tà nóng chảy ở 120 °C tại 1 atm. Đường nóng chảy của nó kết thúc ở góc cao của @fig:ice-sulfur, tại 151 °C và 1288 atm. Làm nóng chảy một mol nguyên tử cần 1,72 kJ.

1. Coi đường này là thẳng. 100 atm nâng điểm nóng chảy lên bao nhiêu?
2. Một mol nguyên tử nở thêm bao nhiêu khi nóng chảy?
3. So độ nghiêng của đường này với độ nghiêng của nước đá. Độ thay đổi thể tích của bên nào lớn hơn, và độ thay đổi entropy của bên nào lớn hơn?
:::

::: exercise exr:ice-two-readings {level=2 kind=data}
Ethanol có áp suất hơi 0,0585 bar ở 20 °C, và nó sôi ở 78,3 °C tại 1,013 bar.

1. Tìm nhiệt hoá hơi từ hai số đo này.
2. Nước có 0,0234 bar ở 20 °C và 0,474 bar ở 80 °C. Hãy làm như vậy với nước.
3. Nhiệt hoá hơi của hai chất lỏng gần bằng nhau. Vì sao ethanol vẫn sôi thấp hơn 22 K? Mỗi đường thẳng của bạn đạt đến 1 atm ở $T = \Delta H/\Delta S$. Tìm $\Delta S$ cho cả hai đường.
:::

::: exercise exr:ice-brine {level=2 kind=computation}
Dùng quy tắc pha và @fig:ice-count.

1. Nước muối, nước đá và hơi nước cùng ở trong một bình kín. Có bao nhiêu bậc tự do? Nêu một đại lượng mà bạn có thể chọn, và hai đại lượng suy ra từ nó.
2. Bây giờ dưới đáy còn có cả muối rắn. Còn lại bao nhiêu bậc tự do?
3. Có thể có thêm một loại chất rắn thứ hai, một tinh thể muối có nước ở bên trong, làm pha thứ năm trong trạng thái cân bằng không?
4. Có người cho thêm nước đá vào cái bình của câu 1. Khi đã cân bằng trở lại, ở nhiệt độ bạn đã chọn, thì trong ba đại lượng nhiệt độ, áp suất và độ mặn của nước muối, đại lượng nào đã thay đổi?
:::

::: exercise exr:ice-cooling-curve {level=2 kind=data views=true}
@fig:ice-problem-cooling có hai lộ trình trên bản đồ của nước, đều đi từ phải sang trái. Một mol hơi nước được làm lạnh, và mỗi phút nó mất cùng một nhiệt.

1. Vẽ nhiệt độ theo nhiệt đã mất cho lộ trình A, ở 1 atm từ 120 °C đến −20 °C. Mỗi đoạn dài bao nhiêu, tính bằng kJ? Hơi nước có 37 J/(mol K), nước lỏng 75,3 và nước đá 37,6.
2. Vẽ cho lộ trình B, ở 0,003 bar. Nó có mấy đoạn nằm ngang?
3. Trên bản đồ, cả hai lộ trình đều là những đường thẳng đi với cùng tốc độ. Đồ thị cho bạn biết điều gì mà bản đồ không cho biết?
:::

::: figure fig:ice-problem-cooling {fig=p3-09-problem-cooling-curve width=1}
Dùng cho @exr:ice-cooling-curve. Trái: hai lộ trình trên bản đồ của nước. Phải: các trục trống dành cho đồ thị của bạn.
:::

::: exercise exr:ice-minus-two {level=2 kind=estimation}
Ở độ sâu nào dưới một lớp băng dày thì băng tan tại −2 °C? Băng có 917 kg/m³. Trước hết hãy ước lượng trong đầu từ @fig:ice-glacier. Rồi dùng độ dốc của @eq:ice-minus-13. Đường nóng chảy đo được đến −2 °C tại 25,7 MPa. Giá trị của bạn cách đó bao xa?
:::

::: exercise exr:ice-bent-line {level=2 kind=derivation}
Nhiệt hoá hơi của nước giảm theo nhiệt độ. Một hình ảnh tốt hơn hằng số là một đường thẳng, $\Delta_\mathrm{vap}H = a - bT$, với $a = 57{,}07$ kJ/mol và $b = 0{,}044$ kJ/(mol K).

1. Thử đường thẳng này ở 0 °C và ở 100 °C với các giá trị trong @sec:ice-not-straight.
2. Đưa nó vào @eq:ice-cc-slope rồi lấy tích phân. Viết rõ từng bước.
3. Tính áp suất hơi ở 0 °C từ điểm sôi, một lần bằng công thức của bạn và một lần với nhiệt không đổi. Trong bảng là 0,0061 bar.
4. Trong ba giả định của @der:ice-clausius-clapeyron, công thức của bạn vẫn còn dùng những giả định nào?
:::

::: exercise exr:ice-box {level=2 kind=data}
Lấy hàng −20 °C trong bảng ở @sec:ice-cold-water.

1. Tính $\mu_\text{nước lỏng} - \mu_\text{nước đá}$ từ hai áp suất.
2. Từ nhiệt nóng chảy và các nhiệt dung, người ta được 412 J/mol. Hai giá trị khác nhau bao nhiêu phần trăm?
3. Bảng của Findlay không chính xác hơn 0,02 mmHg. Thay đổi áp suất của nước đá đi chừng ấy, lên và xuống. Khoảng chênh kia có còn nói lên điều gì không?
4. Trong hai cách, bạn tin cách nào hơn, và vì sao?
:::

::: exercise exr:ice-freeze-dry {level=2 kind=context views=true}
Một nhà máy làm bột cà phê mà không đun sôi. Trước hết cà phê được làm đông. Sau đó người ta hút không khí ra, và làm khối cà phê đông ấm lên một chút. Hơi đi đến một tấm lạnh hơn và đọng ở đó thành nước đá (@fig:ice-problem-dry).

1. Vẽ lộ trình của nước trong cà phê trên một bản đồ có điểm ba. Hãy coi cà phê như nước tinh khiết. Gọi tên sự biến đổi ở mỗi đường biên bạn đi qua.
2. Buồng không bao giờ được vượt quá áp suất nào, nếu không muốn có chất lỏng?
3. Khối cà phê ở −20 °C và tấm lạnh ở −50 °C. Nước đá có áp suất hơi 103 Pa ở −20 °C. Vì sao hơi đi đến tấm lạnh? Ước lượng áp suất ở đó, với nhiệt thăng hoa 51,1 kJ/mol.
4. 1 kg nước đá cần bao nhiêu nhiệt để bay đi thành hơi? Vì sao nhà máy phải đun một khối mà lúc nào cũng phải lạnh?
:::

::: figure fig:ice-problem-dry {fig=p3-09-problem-freeze-dry width=0.95}
Dùng cho @exr:ice-freeze-dry. Một buồng sấy lạnh, bổ đôi và không theo tỉ lệ.
:::

## Ba sao

::: exercise exr:ice-engine {level=3 kind=derivation}
Clapeyron không có entropy và không có thế hoá học. Ông có động cơ của Carnot. Hãy dẫn ra phương trình của ông theo cách của ông, với chu trình nhỏ trong @fig:ice-problem-engine.

Một xi lanh chứa một chất lỏng và hơi của nó. Một mol sôi ở nhiệt độ $T$ và áp suất $p$. Rồi xi lanh lạnh đi một bước rất nhỏ $\mathrm{d}T$, và áp suất giảm $\mathrm{d}p$. Một mol trở lại thành chất lỏng ở áp suất thấp hơn. Một bước rất nhỏ cuối cùng khép kín vòng.

1. Diện tích nào là công của một vòng, nếu hai cạnh ngắn rất nhỏ?
2. Động cơ nhận bao nhiêu nhiệt ở $T$?
3. Định luật của Carnot nói gì về tỉ số của hai đại lượng ấy?
4. Ghép tất cả lại. Ở bước nào bạn đã cần đến việc vòng này thuận nghịch?
:::

::: figure fig:ice-problem-engine {fig=p3-09-problem-tiny-engine width=0.9}
Dùng cho @exr:ice-engine. Một mol chất lỏng sôi ở đường trên và trở lại ở đường dưới. Bước áp suất được vẽ lớn hơn thật rất nhiều.
:::

::: exercise exr:ice-own-corner {level=3 kind=computation}
Tìm điểm ba của carbon dioxide mà không cần đến đó. Trên mỗi đường, bạn có hai số đo.

| Đường | $T$, K | $p$, bar |
| --- | --- | --- |
| rắn và hơi | 185,0 | 0,4373 |
| rắn và hơi | 195,0 | 1,0357 |
| lỏng và hơi | 224,6 | 7,234 |
| lỏng và hơi | 240,6 | 13,093 |

1. Tính chỗ cắt nhau của hai đường.
2. So nó với các giá trị ở @sec:ice-three-maps. Trong hai con số, số nào kém hơn, và vì sao?
3. Hiệu của hai độ dốc cho bạn biết gì về sự nóng chảy?
:::

::: exercise exr:ice-two-paths {level=3 kind=computation}
*Hai con đường.* Cần bao nhiêu nhiệt để biến một mol nước đá thành hơi ở gần 0 °C?

- *Đường 1.* Đi qua chất lỏng. Nhiệt nóng chảy là 6,01 kJ/mol, và nhiệt hoá hơi ở 0 °C là 45,05 kJ/mol.
- *Đường 2.* Dùng áp suất hơi của nước đá, 259,9 Pa ở −10 °C và 611,2 Pa ở 0 °C.

1. Hai con đường có khớp nhau không?
2. Lấy các áp suất cũ của Findlay cho đường 2, là 1,999 và 4,602 mmHg. Bạn được bao nhiêu?
3. Sai số nào của áp suất ở −10 °C giải thích được khoảng chênh ở câu 2?
4. Trên bản đồ của nước ở gần điểm ba, đường của nước đá dốc hơn đường của nước lỏng. Hãy chứng tỏ rằng với chất nào cũng phải như thế.
:::

::: exercise exr:ice-hidden-corner {level=3 kind=data views=true}
Lưu huỳnh tà phương, khi đun nhanh, nóng chảy ở một điểm mà tại đó một chất rắn khác nằm thấp hơn. Hãy tìm điểm ấy mà không đun gì cả.

Với một mol nguyên tử, bạn biết hai điều. Dạng tà phương chuyển thành dạng đơn tà ở 368,3 K, với $\Delta S = 1{,}09$ J/(mol K). Dạng đơn tà nóng chảy ở 393,15 K, với 1,72 kJ. Coi cả hai entropy là không đổi.

1. Vẽ $\mu$ của ba pha từ 350 đến 400 K trên giấy kẻ ô. Lấy $\mu$ của lưu huỳnh đơn tà làm mức không, như @fig:ice-moved-crossing đã làm với nước lỏng.
2. Đọc nhiệt độ mà ở đó đường của lưu huỳnh tà phương và đường của lưu huỳnh lỏng cắt nhau. Rồi tính nó.
3. Chỗ cắt nhau ấy cao hơn đường của lưu huỳnh đơn tà bao nhiêu?
4. So với giá trị 114,5 °C của Findlay.
:::

::: exercise exr:ice-hundred-bar {level=3 kind=derivation}
Không khí có làm áp suất hơi của nước thay đổi không? Lấy nước ở 25 °C, bên trên có một chất khí trơ ép lên chất lỏng với áp suất $p$. Chất khí ấy không hoà tan, và hơi nước là khí lí tưởng.

1. Áp suất lên chất lỏng tăng $\mathrm{d}p$. $\mu$ của nó tăng bao nhiêu?
2. Hơi phải tăng theo. Áp suất $p_\mathrm{w}$ của chính nó tăng bao nhiêu?
3. Lấy tích phân và tính $p_\mathrm{w}/p^*$ cho 1 bar và cho 100 bar khí. Một mol chất lỏng chiếm 18,07 cm³.
4. Không khí thật còn có một tác dụng khác theo chiều ngược lại. Đó là gì?
:::

::: exercise exr:ice-kitchen-report {level=3 kind=context}
*Ranh giới ở đâu?* Một bài trên mạng viết: "Trong bếp nhà mình, chúng mình đã làm nước sôi ở 30 °C. Chúng mình khuấy một thứ bột vào một cốc nước, và nó sủi bọt mạnh ngay lập tức. Áp suất trong phòng là 1,0 bar. Vậy áp suất hơi của nước phụ thuộc vào thứ mà bạn cho vào, và các bảng số là sai."

1. Bảng nói gì về nước ở 30 °C? Giá trị là 0,0425 bar.
2. Vẽ một ranh giới quanh cái mà bài viết gọi là "nước". Thứ gì có thể đi qua ranh giới hoặc sinh ra bên trong nó?
3. Nêu một phép thử phân biệt được hơi nước với một chất khí khác. Hãy nghĩ xem điều gì xảy ra khi bọt gặp nước lạnh.
4. Trong bài viết có câu nào bạn chấp nhận không? Hãy xét từng câu trong bốn câu.
:::
