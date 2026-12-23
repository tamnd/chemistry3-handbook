---
title: Độ lớn có hợp lí không?
source: content/F3-measurement-and-statistics-for-chemists/02-the-units-of-chemistry/05-does-the-size-make-sense.md
source_hash: 99f8820e
translator: agent:vi-2026-12
reviewed_by: ""
---

Tờ giấy ở Montreal không ghi đơn vị nào. Liệu vẫn có người nhìn ra chỗ sai được không? Hãy lấy hai con số trong đó: 7682 lít thành 13 597 "kilôgam". Vậy thì một lít nhiên liệu này nặng 1,77 kg. Một lít nước nặng 1 kg, mà nhiên liệu thì nổi trên nước. Vậy một lít nhiên liệu phải nặng *ít hơn* 1 kg. Con số ấy là không thể có, và một phép chia đủ cho thấy điều đó (@fig:usi-a-litre-of-fuel).

::: figure fig:usi-a-litre-of-fuel {fig=f3-02-a-litre-of-fuel width=0.8}
Ba lít chất lỏng và khối lượng của chúng. Nhiên liệu thật nổi trên nước. Thứ nhiên liệu trong phép tính ở Montreal sẽ chìm như đá.
:::

Đơn vị tìm ra chỗ sai trong cách bạn tính. Độ lớn tìm ra chỗ sai trong cái mà bạn tính ra. Bạn cần cả hai, vì cái này thấy điều cái kia bỏ sót. Trong mục này bạn học cách làm hai phép thử ấy thật nhanh, với những công thức nhớ mang máng và những kết quả đáng ngờ.

## Công thức nào trong hai? {#sec:usi-which-formula}

Bạn muốn tính tốc độ của các phân tử nitơ trong phòng. Từ Tập P1 bạn nhớ có một dấu căn, một số ba, $RT$ và khối lượng mol. Nhưng $M$ nằm ở đâu? Là
$$ v = \sqrt{\frac{3RT}{M}} \qquad\text{hay}\qquad v = \frac{\sqrt{3RT}}{M}\ ? $$
Bạn có thể lật lại và dẫn ra từ đầu. Hoặc bạn hỏi các đơn vị, và chúng chỉ cần một dòng. Một joule là một newton nhân một mét, tức là $\unit{kg.m^2/s^2}$. Đơn vị của $RT$ là J/mol. Chia cho kg/mol của khối lượng mol:
$$ \frac{\unit{J/mol}}{\unit{kg/mol}} = \frac{\unit{kg.m^2/s^2}}{\unit{kg}} = \unit{m^2/s^2}. $$
Căn bậc hai của nó là m/s, một tốc độ. Vậy công thức thứ nhất có thể đúng. Trong công thức thứ hai, $M$ không nằm dưới dấu căn, kilôgam không rời đi, và cái tính ra không phải là tốc độ. Nó không thể đúng cho bất cứ khí nào ở bất cứ nhiệt độ nào.

Phép thử ấy đã nhìn vào cái gì? Nó không nhìn vào mét. Với dặm và giờ, câu trả lời vẫn thế. Nó nhìn vào *loại* đại lượng: một độ dài chia cho một thời gian. Loại ấy gọi là [thứ nguyên]{.idx} của đại lượng. Mọi độ dài có cùng một thứ nguyên, dù tính theo đơn vị nào, còn mọi tốc độ có một thứ nguyên khác.

::: model mod:usi-dimensions (Đơn vị trong một công thức phải thế nào) {lean="none: một quy tắc về cách dùng công thức, không phải một mệnh đề trong toán học"}
1. Hai vế của một phương trình có cùng thứ nguyên.
2. Chỉ những đại lượng có cùng thứ nguyên mới cộng, trừ hay so sánh được với nhau. Trước khi làm việc đó với các con số thì đơn vị cũng phải giống nhau.
3. Số mũ không có đơn vị, và thứ mà bạn lấy logarit cũng không có đơn vị.
:::

@fig:usi-adding-apples có ba phép tính. Phép thứ hai là cái bẫy của chương này, vì loại đại lượng thì đúng mà đơn vị thì không.

::: figure fig:usi-adding-apples {fig=f3-02-adding-apples width=1}
Ba phép tính, hai phép từ chuyến bay và một phép từ Tập P2. Phép thứ nhất làm được ngay. Phép thứ hai cần thêm một hệ số ở trước. Phép thứ ba không có câu trả lời trong bất cứ đơn vị nào, vì enthalpy và entropy là hai loại đại lượng.
:::

Phép tính thứ ba là cái bạn gặp khi quên $T$ trong @eq:why-gibbs. Biến thiên entropy có một kelvin ở dưới gạch phân số, và chỉ một nhiệt độ mới lấy nó đi được. Vậy đơn vị nói "ở đây thiếu một thứ", và chúng còn nói thiếu thứ gì.

Hãy công bằng với phép thử này và đừng đòi hỏi quá nhiều. Nó không nhìn thấy một con số thuần tuý. Bạn viết $\sqrt{2RT/M}$ thì nó cũng hài lòng, vì số 2 và số 3 đều không có đơn vị. Nó cũng để lọt một dấu cộng trừ sai. Nếu đơn vị sai thì công thức sai. Nếu đơn vị đúng thì công thức mới chỉ là một ứng viên, không hơn.

## Số mũ không có đơn vị {#sec:usi-exponent}

Vì sao quy tắc thứ ba đúng? Hãy nhìn $10^3$. Nó bảo: viết số mười ba lần rồi nhân lại. Bây giờ hãy nghĩ đến "mười luỹ thừa ba mét". Ba mét cũng là 300 xentimét. Vậy đó là một nghìn, hay là số 1 với 300 số không theo sau? Cùng một độ dài không thể cho cả hai, nên cách viết ấy không có nghĩa gì.

Quy tắc này có ích, vì nó cho biết cái gì phải ở trên và cái gì phải ở dưới. Trong Tập P2, tỉ lệ các va chạm đủ năng lượng vào khoảng $e^{-E_\mathrm{a}/RT}$. Hãy lấy năng lượng hoạt hoá 50 kJ/mol ở 25 °C. Máy tính bấm với các số 50, 8,314 và 298,15 cho
$$ \frac{50}{\qty{8.314}{}\times\qty{298.15}{}} = \qty{0.0202}{} \qquad\text{và}\qquad e^{-\qty{0.0202}{}} = \qty{0.98}{}. $$
Như thế thì gần như va chạm nào cũng dẫn đến phản ứng. Hãy để các đơn vị xem lại. Ở trên là kilôjoule, ở dưới là joule. Mol rời đi, kelvin rời đi, còn kJ/J thì ở lại. Đó không phải là "không có đơn vị". Đó là hệ số 1000 mà ai đó phải viết ra, như trong @fig:usi-exponent-has-no-unit:
$$ \frac{\qty{50000}{J/mol}}{\qty{8.314}{J/(mol K)}\times\qty{298.15}{K}} = \qty{20.2}{} \qquad\text{và}\qquad e^{-\qty{20.2}{}} = \qty{1.7e-9}{}. $$

::: figure fig:usi-exponent-has-no-unit {fig=f3-02-exponent-has-no-unit width=1}
Số mũ trong quy tắc Arrhenius, kèm đơn vị. Mỗi màu rời đi thành một cặp. Giữa kilôjoule và joule là hệ số 1000, thiếu nó thì số mũ nhỏ đi một nghìn lần.
:::

Vậy không phải là 98 trong một trăm, mà là khoảng hai trong một tỉ. Ở ngoài số mũ, quên một chữ "kilô" thì kết quả sai một nghìn lần. Ở trong số mũ, chỗ sai không có giới hạn như thế.

Ở đây độ lớn cũng đã có thể báo cho bạn. Nếu cứ 100 va chạm thì 98 va chạm thành công, phản ứng sẽ xong trước khi bạn kịp bấm đồng hồ.

## Một cây thước trong đầu {#sec:usi-size-ruler}

Muốn đánh giá một độ lớn thì phải có cái để so. Vài điểm là đủ. @fig:usi-size-ruler có một số điểm cho nồng độ của các chất trong nước.

::: figure fig:usi-size-ruler {fig=f3-02-size-ruler width=1}
Trong một lít có bao nhiêu mol của một chất, trên một cây thước mà mỗi vạch nhỏ là gấp mười lần. Đầu bên phải là chính nước, đầu bên trái là một phân tử duy nhất trong cả lít. Chloride là của nước biển, glucose là của máu trong @ex:usi-glucose, nitrate là của sông Mississippi, còn arsenic là giới hạn cho nước uống ở Hoa Kì. Dữ liệu: [@ioc2010; @hem1985; @epadrinking2026].
:::

Cây thước có hai đầu, và cả hai đều có ích. Một lít đủ chỗ cho 55 mol nước, mà phần lớn các phân tử khác cần nhiều chỗ hơn phân tử nước. Vì vậy một dung dịch "có 80 mol/L đường" là một chỗ nhầm. Ở đầu bên trái, một lít mà có chưa đến một phân tử thì chẳng chứa gì cả.

Giữa hai đầu có nhiều chỗ hơn phần lớn chúng ta tưởng. Giới hạn của arsenic là một lượng vết, vậy mà tính từ chính nước thì nó mới đi xuống một phần ba cây thước. Hai phần ba còn lại vẫn nằm bên dưới nó.

::: example ex:usi-arsenic (Một lượng vết là bao nhiêu nguyên tử?)
Giới hạn của arsenic trong nước uống ở Hoa Kì là 0,010 mg trong một lít [@epadrinking2026], và arsenic có 74,92 g/mol. Theo @eq:usi-mass-to-amount, đó là
$$ \frac{\qty{0.010}{mg/L}}{\qty{74.92}{mg/mmol}} = \qty{1.33e-4}{mmol/L} = \qty{133}{nmol/L}. $$
Vậy một lít nước ở đúng giới hạn có
$$ \qty{1.33e-7}{mol}\times\qty{6.022e23}{mol^{-1}} = \qty{8.0e16}{}\ \text{nguyên tử}. $$
**Độ lớn có hợp lí không?** Tám mươi triệu tỉ nguyên tử nghe như nhầm luỹ thừa của mười. Hãy so với nước ở xung quanh. Một lít có $55{,}3\times6{,}022\times10^{23} = 3{,}3\times10^{25}$ phân tử nước. Vậy cứ 400 triệu phân tử nước mới có một nguyên tử arsenic. Đó là một lượng vết, và đó cũng là một con số khổng lồ. Cả hai đều đúng.
:::

Hãy nhớ điều này khi có người nói rằng một cốc nước "không có lấy một phân tử" của chất độc nào đó. Không dụng cụ nào chỉ ra được điều ấy. Câu nói trung thực cho biết người ta đã tìm cái gì, và phương pháp thấy được lượng nhỏ đến đâu. @sec:close-to-nothing nói thêm về chuyện này.

## Hai dòng {#sec:usi-two-lines}

Sau mỗi kết quả, hãy viết hai dòng bên dưới. Chúng tốn chưa đến một phút.

1. **Đơn vị.** Khi mọi cặp đã rời đi thì còn lại gì? Đó có phải là đơn vị của thứ mà đề bài hỏi không?
2. **Độ lớn.** Kết quả không được vượt qua giá trị nào, hoặc bạn biết giá trị nào gần với nó?

Với dòng thứ hai, bạn không cần một trí nhớ đầy con số. Phần lớn các giới hạn suy ra từ việc thứ ấy *là gì*:

| Bạn đã tính | Kết quả phải |
| ------------------------------------------ | -------------------------------- |
| một phần khối lượng hay phần mol | nằm giữa 0 và 1 |
| hiệu suất của một sản phẩm tinh khiết và khô | không vượt quá 100 phần trăm |
| khối lượng mol của một hợp chất | trên 1 g/mol, tức một nguyên tử hydrogen |
| khối lượng riêng của một chất lỏng nổi trên nước | dưới 1 kg/L |
| nồng độ của một chất trong nước | dưới 55 mol/L |
| nhiệt độ cuối khi trộn nước nóng với nước lạnh | nằm giữa hai nhiệt độ ban đầu |

@fig:usi-allowed-zones vẽ chính những giới hạn ấy, mỗi giới hạn kèm một chỗ nhầm.

::: figure fig:usi-allowed-zones {fig=f3-02-allowed-zones width=1}
Những gì có thể có, và mỗi dòng một chỗ nhầm. Kết quả rơi vào dấu nhân thì không cần xem lại phép tính, vì nó không thể đúng. Mỗi dòng có thang đo riêng. Các chỗ nhầm là do chúng tôi nghĩ ra, trừ 1,77 kg/L, là nhiên liệu của phép tính ở Montreal.
:::

Bây giờ hãy dùng hai dòng ấy cho chuyến bay. Số nhiên liệu cần bơm thêm là 4917 L. *Đơn vị:* kilôgam trừ đi một thứ không có tên. *Độ lớn:* máy bay cần 22 300 kg, mà một lít nhiên liệu nặng chưa đến 1 kg. Vậy trong thùng cần có *hơn* 22 300 L. Máy bay có 7682 L, thêm 5000 L nữa thì được 12 682 L. Như thế là thiếu rất nhiều, và bạn biết điều đó mà không cần khối lượng riêng, không cần pound và không cần máy tính.

::: check chk:does-the-size-make-sense
1. Áp suất ở độ sâu $h$ dưới một chất lỏng có khối lượng riêng $\rho$ là một trong ba biểu thức: $\rho g h$, $\rho g/h$, $\rho h/g$. Một pascal là $\unit{kg/(m.s^2)}$, và $g$ có đơn vị m/s². Biểu thức nào có thể đúng?
2. Một người bạn tính được $\sqrt{3RT/M} = 16{,}3$ cho nitơ ở 25 °C và gọi đó là mét trên giây. Âm thanh đi 340 m/s trong không khí, và chính các phân tử mang nó đi. Độ lớn nói gì? Sau đó hãy dùng đơn vị để tìm chỗ sai.
3. Phép thử nào tìm ra từng chỗ sai sau đây, đơn vị hay độ lớn? (a) Có người nhân với khối lượng riêng ở chỗ phải chia. (b) Có người ghi 80 °C cho nhiệt độ cuối khi trộn nước 20 °C với nước 60 °C. (c) Có người quên số 3 trong $\sqrt{3RT/M}$.
4. Có người viết "$\ln(\qty{5}{min})$". Phải làm gì trước rồi mới lấy được logarit?
:::
