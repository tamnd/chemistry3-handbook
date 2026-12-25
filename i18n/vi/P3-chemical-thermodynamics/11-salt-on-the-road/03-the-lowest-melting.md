---
title: Điểm nóng chảy thấp nhất
source: content/P3-chemical-thermodynamics/11-salt-on-the-road/03-the-lowest-melting.md
source_hash: 08d3c132
translator: agent:vi-2026-12
reviewed_by: ""
---

Nước muối 3 mol/kg đông đặc ở −10,8 °C, và nước muối 4 mol/kg ở −15,1 °C. Vậy thêm muối thì muốn lạnh bao nhiêu cũng được. Không phải. Ở −21,1 °C là hết, và dù có bao nhiêu muối ăn thì dưới nhiệt độ ấy nước cũng không còn lỏng. Cái gì đã chặn lại?

## Hai đường cong phải gặp nhau {#sec:osm-two-curves}

Cho đến giờ ta chỉ hỏi một câu: khi nào *nước đá* tách ra khỏi nước muối? Nhưng nước muối còn chứa một chất thứ hai, và chất ấy cũng có thể tách ra. Ở 20 °C, một kilôgam nước nhận 358 g muối và không hơn. Nước lạnh nhận ít hơn một chút. Vậy có một đường cong thứ hai, đường của muối.

@fig:osm-two-lines có cả hai. Đường của nước đá đi từ 0 °C xuống về bên phải, vì muối kéo điểm đông đặc xuống. Ở bên trái nó, nước đá tách ra. Đường của muối đứng ở tận bên phải và gần như thẳng đứng. Ở bên phải nó, muối tách ra. Nước muối chỉ có thể là chất lỏng ở giữa hai đường. Và khoảng ở giữa ấy hẹp dần, cho đến khi hết trong một điểm.

::: figure fig:osm-two-lines {fig=p3-11-two-lines-meet width=0.95}
Hai đường cong khép kín vùng của nước muối. Ở đường bên trái, nước đá tách ra, ở đường bên phải là một muối có nước trong tinh thể. Chúng gặp nhau ở −21,1 °C và 23,3 phần trăm muối. Dữ liệu: [@hall1928].
:::

::: definition def:osm-eutectic (Điểm eutecti) {lean="none: một định nghĩa, không có gì để chứng minh"}
Điểm mà các đường đông đặc của hai chất rắn gặp nhau là **điểm eutecti** của hai chất. Nhiệt độ của nó là nhiệt độ thấp nhất mà ở đó một chất lỏng làm từ hai chất còn có thể cân bằng với một chất rắn. Một hỗn hợp có đúng thành phần này đông đặc toàn bộ ở đúng nhiệt độ ấy.
:::

Bạn đã gặp một điểm như thế ở tập F2, với hai chất rắn hữu cơ (@sec:mel-first-drop). Benzoic acid và cinnamic acid kéo nhau xuống và gặp nhau ở 86 °C. Nước và muối làm đúng việc ấy. Ở đây chất rắn thứ nhất là nước đá, và chuyện nước đá "tan" trong nước muối cũng là chuyện một chất rắn hoà tan vào một khối nóng chảy.

Có một chi tiết khác. Khi lạnh, thứ tách ra không phải là $\ce{NaCl}$. Dưới 0,15 °C, tinh thể nhận hai phân tử nước cho mỗi đơn vị, $\ce{NaCl.2H2O}$ [@hall1928]. Vậy chất rắn thứ hai của tấm bản đồ này là một hydrate.

## Tấm bản đồ {#sec:osm-map}

Hãy đặt hai đường cong lên cùng một tờ giấy, thành phần theo chiều ngang và nhiệt độ theo chiều đứng. Bạn được bản đồ của muối và nước (@fig:osm-map). Trên đó, mỗi cặp có thể đứng cạnh nhau có một vùng riêng.

::: figure fig:osm-map {fig=p3-11-map-of-salt-and-water width=1}
Bản đồ của muối và nước từ −30 đến 10 °C ở áp suất của không khí. Trong vùng của nước muối có một pha. Trong mọi vùng khác, hai pha đứng cạnh nhau. Dữ liệu: [@hall1928].
:::

Có bao nhiêu bậc tự do? Quy tắc pha của Chương 9 đếm giúp ta (@eq:ice-phase-rule). Có hai cấu tử, nước và muối. Áp suất là áp suất của không khí, và điều đó dùng mất một bậc tự do. Vậy còn lại $3 - P$.

- *Một pha, nước muối:* hai bậc tự do. Bạn chọn nhiệt độ và nồng độ.
- *Hai pha, nước đá và nước muối:* một bậc tự do. Nếu bạn nói −10 °C thì nồng độ của nước muối đã định. Nó là 14,1 phần trăm, dù bạn đã đổ vào những gì.
- *Ba pha, nước đá, nước muối và hydrate:* không có. Việc này chỉ có thể xảy ra ở −21,1 °C, với nước muối 23,3 phần trăm.

Dòng thứ hai là dòng làm người ta ngạc nhiên. Hãy lấy một thứ nước muối loãng và một thứ đặc hơn, rồi giữ cả hai ở −10 °C. Sau đó, chất lỏng trong hai cốc giống hệt nhau. Hai cốc chỉ khác nhau ở chỗ có bao nhiêu chất lỏng ấy.

## Có bao nhiêu nước đá? {#sec:osm-how-much-ice}

Tấm bản đồ trả lời được cả câu này. Trong nước đá không có muối. Vậy tất cả muối bạn đã đổ vào vẫn ở trong nước muối. Giả sử cả cốc có phần khối lượng muối là $w$, và nước muối ở nhiệt độ này có phần khối lượng là $w_\text{nước muối}$. Khi đó

$$ \frac{m_\text{nước muối}}{m_\text{cả cốc}} = \frac{w}{w_\text{nước muối}}. $$ {#eq:osm-lever}

Đó là đòn bẩy của @sec:fug-lever, bây giờ dùng với khối lượng. Cái cốc đứng ở điểm tựa, và cánh tay dài hơn thuộc về phần nhỏ hơn (@fig:osm-how-much-ice).

::: figure fig:osm-how-much-ice {fig=p3-11-how-much-ice width=0.95}
Một cốc có 10 phần trăm muối ở −10 °C. Cánh tay về phía nước đá dài 10, cánh tay về phía nước muối dài 4,1. Vậy 71 phần trăm của cốc là nước muối và 29 phần trăm là nước đá.
:::

Bây giờ hãy làm cốc này lạnh đi từ từ và đi theo nó (@fig:osm-cool). Ở −6,5 °C, nước đá đầu tiên xuất hiện. Nó lấy nước đi, nước muối đặc lên, và vì thế phải lạnh hơn nữa mới đông tiếp. Nước muối đi xuống dọc theo đường của nước đá:

| nhiệt độ, °C | −6,5 | −8 | −10 | −15 | −20 | −21,1 |
| --- | --- | --- | --- | --- | --- | --- |
| muối trong nước muối, phần trăm | 10,0 | 11,8 | 14,1 | 18,8 | 22,6 | 23,3 |
| phần của cốc là nước muối, phần trăm | 100 | 85 | 71 | 53 | 44 | 43 |

Vì thế mà nước muối không có một điểm đông đặc duy nhất. Nó có một nhiệt độ mà ở đó sự đông đặc *bắt đầu*. Nước tinh khiết đông đến hết ở 0 °C. Trong nước muối, sự đông đặc kéo dài, và ngay ở −20 °C, gần một nửa cốc vẫn lỏng.

::: figure fig:osm-cool {fig=p3-11-cool-one-brine width=1}
Nước muối 10 phần trăm lạnh đi. Bên trái là lối đi của nó trên bản đồ, bên phải là nhiệt độ theo lượng nhiệt đã rời đi. Đường này gãy ở chỗ nước đá bắt đầu xuất hiện. Nó chỉ nằm ngang ở −21,1 °C, khi phần nước muối cuối cùng biến thành nước đá và hydrate.
:::

Ở −21,1 °C, nước muối có 23,3 phần trăm. Nếu nhiệt tiếp tục rời đi thì nước đá *và* hydrate cùng tách ra, và nồng độ của chất lỏng không thay đổi được nữa. Nhiệt độ chờ cho đến khi giọt cuối cùng thành rắn. Dưới đó có hai chất rắn và không còn gì ướt.

::: example ex:osm-activity-at-the-end (Hoạt độ ở điểm thấp nhất)
Nước đá tinh khiết cân bằng với nước muối ở −21,1 °C. Hoạt độ của nước trong nước muối ấy là bao nhiêu?

Bạn không cần biết gì về muối. Nước đá quyết định. @eq:osm-freezing-exact, với $T = \qty{252.05}{K}$ và $\Delta T = \qty{21.1}{K}$, cho
$$ \ln a_\mathrm{w} = -\frac{\qty{6010}{J/mol} \times \qty{21.1}{K}}{\const[4]{R} \times \qty{252.05}{K} \times \qty{273.15}{K}} = -\qty{0.222}{}, $$
nên $a_\mathrm{w} = 0{,}80$. Khi lạnh, nhiệt nóng chảy nhỏ hơn, khoảng 5,2 kJ/mol ở nhiệt độ này. Tính cả điều đó thì kết quả là 0,814.

*Có đúng không?* Các nhà hoá học còn đo nước muối bằng những cách khác. Với $b = 5{,}20$ mol/kg, công thức @eq:osm-phi đòi $\varphi = 1{,}10$ để cho ra 0,814. Bảng của Pitzer, Peiper và Busey [@pitzer1984] có 1,18 ở 0 °C và 5,2 mol/kg, và $\varphi$ giảm khi lạnh đi. Hai số cùng cỡ với nhau, nhưng đây là một phép kiểm tra yếu, vì bảng không có giá trị nào ở −21 °C.
:::

## Vì sao chiếc xe nằm nhà {#sec:osm-truck}

Bây giờ ta trả lời được câu hỏi ở trang đầu. Một hạt muối khô nằm trên lớp băng khô. Khi chưa có nước muối nào thì chuyện bắt đầu ra sao?

Trên −21,1 °C, nước đá và muối khô không thể đứng cạnh nhau mà cân bằng. Hãy nhìn bản đồ: ở đó không vùng nào có cả hai thứ ấy. Nơi chúng chạm nhau, cả hai đi vào một lớp nước muối mỏng, vì ở trong đó $\mu$ của nước thấp hơn trong nước đá. Lớp nước dày lên chừng nào còn muối và băng, và còn nhiệt đi vào.

Ở −25 °C, nước đá nằm thấp hơn. Muốn làm nó tan, nước muối phải có $a_\mathrm{w}$ dưới 0,783. Thứ nước muối đặc nhất mà muối ăn làm được có khoảng 0,81. Không có nước muối nào như thế, nên không có gì xảy ra. Các hạt muối nằm trên băng như cát.

Và từ rất lâu trước đó, một điều thứ hai đã làm muối yếu đi. Để có một kilôgam băng tan, bạn cần bao nhiêu muối?

| nhiệt độ, °C | −3 | −5 | −10 | −15 | −20 |
| --- | --- | --- | --- | --- | --- |
| $\ce{NaCl}$ cho 1 kg nước, g | 52 | 86 | 164 | 232 | 291 |

Ở −3 °C, một gam muối làm tan 19 g băng. Ở −15 °C, nó làm tan bốn gam. @fig:osm-three-salts so muối ăn với hai muối khác. Với calcium chloride và magnesium chloride, điểm thấp nhất lạnh hơn rất nhiều, vì ba ion cùng với sức giữ nước mạnh kéo $a_\mathrm{w}$ xuống 0,6 hay 0,7. Hãy nhìn cả dòng cuối: muối Epsom bỏ cuộc ở −3,9 °C.

::: figure fig:osm-three-salts {fig=p3-11-three-road-salts width=1}
Ba thứ muối cho đường đi và một thứ chẳng dùng được vào việc ấy. Dữ liệu: [@hall1928].
:::

Đến mùa xuân, muối đi đâu? Nó không biến mất. Nó chảy vào mương, vào sông và vào nước ngầm. Ở miền bắc Hoa Kỳ, phần lớn các đường cao tốc nhận từ 1,5 đến 4,6 kg cho mỗi mét vuông trong một năm, nếu tính một làn đường rộng 3,7 m. Ở đó, trong 100 lưu vực sông thì có 15 nơi mà nước có lúc chứa nhiều chloride hơn giới hạn bảo vệ sự sống trong nước [@mullaney2009]. Định luật của chương này cũng hoạt động trong dòng sông, và đó là một lí do để không rắc nhiều hơn số muối mà lớp băng cần.

## Số không của một thang đo cũ {#sec:osm-fahrenheit}

Thang Fahrenheit có số không ở −17,8 °C. Nhiều sách kể rằng đó là hỗn hợp nước đá và muối lạnh nhất mà ông làm được. Tấm bản đồ không đồng ý hẳn: nước đá và muối ăn xuống đến −21,1 °C, tức là −6 °F (@fig:osm-fahrenheit). Sách khác lại nêu một muối khác, ammonium chloride. Có sách kể về một mùa đông lạnh ở Danzig. Chính chúng tôi chưa mở một bài báo nào của Fahrenheit, nên bạn hãy coi tất cả những điều này là chuyện kể. Tấm bản đồ thì không phải chuyện kể. Nó nói rằng một hỗn hợp nước đá, nước muối và hydrate lần nào cũng cho cùng một nhiệt độ, và đó là thứ bạn cần để làm điểm cố định của một thang đo.

::: figure fig:osm-fahrenheit {fig=p3-11-fahrenheit-and-brine width=0.95}
Hai thang đo đặt cạnh nhau. Điểm thấp nhất của nước đá và muối ăn là −21,1 °C hay −6 °F. Nó không phải là số không của thang nào cả.
:::

::: check chk:osm-map
@fig:osm-check-map có bản đồ của muối và nước với bốn chấm.

1. Ở mỗi chấm, trong cốc có những gì? Hãy gọi tên các pha.
2. Ở áp suất của không khí, mỗi chấm có bao nhiêu bậc tự do?
3. Chấm B là một cốc có 10 phần trăm muối ở −15 °C. Nước muối của nó đặc bao nhiêu, và nước muối là bao nhiêu phần của cốc?
4. Cốc ở chấm D được làm ấm lên. Chất lỏng đầu tiên xuất hiện ở nhiệt độ nào, và nó đặc bao nhiêu?
:::

::: figure fig:osm-check-map {fig=p3-11-check-map width=0.9}
Dùng cho @chk:osm-map.
:::
