---
title: Một hệ số có đơn vị
source: content/F3-measurement-and-statistics-for-chemists/02-the-units-of-chemistry/01-a-factor-with-units.md
source_hash: bc94fd80
translator: agent:vi-2026-12
reviewed_by: ""
---

1,77 là cái gì? Công ty nhiên liệu đưa con số này cho mọi phi hành đoàn hỏi hệ số của ngày hôm đó. Đó là khối lượng của một lít nhiên liệu, tính bằng pound [@lockwood1985, page 80]. Mọi máy bay khác của hãng đều tính nhiên liệu theo pound, và với chúng thì con số ấy đúng. Chiếc Boeing mới là chiếc đầu tiên tính theo kilôgam. Nhưng hệ số đến tay mọi người như một con số trơ trọi, và ở Montreal ai cũng tưởng tích số là kilôgam. Không ai hỏi: 1,77 cái gì?

Bây giờ hãy viết lại bước đầu tiên và đừng bỏ sót gì. Theo @eq:val-number-times-unit, một đại lượng là một con số nhân với một đơn vị, nên trong phép nhân các đơn vị cũng tham gia như những chữ cái:
$$ \qty{7682}{L}\times\frac{\qty{1.77}{}\ \mathrm{lb}}{\qty{1}{L}} = \qty{13597}{}\ \mathrm{lb}. $$
Lít có một lần ở trên và một lần ở dưới, nên cả hai cùng rời đi. Cái còn lại là pound, và bạn không thể không thấy. Bước tiếp theo lấy 22 300 kg trừ đi con số này, mà kilôgam trừ pound thì chẳng ra phép tính nào cả. Các đơn vị đã có thể chặn công việc lại ngay ở đó. @fig:usi-pounds-and-kilograms cho thấy vì sao không ai cảm thấy có gì sai.

::: figure fig:usi-pounds-and-kilograms {fig=f3-02-pounds-and-kilograms width=1}
Nhiên liệu có trong thùng trước khi bơm thêm ở Montreal, vẽ thành một khối với hai thang đo ở hai cạnh. Khối ấy có một khối lượng. Hai cạnh cho nó hai con số.
:::

Con số 13 597 là đúng. Nó nằm trên thang phía trên, và người ta đọc như thể nó nằm trên thang phía dưới.

## Một phân số bằng một {#sec:usi-fraction-that-is-one}

Làm sao đi từ thang phía trên xuống thang phía dưới? Có thể bạn nhớ "nhân với 0,45 hay chia cho 0,45", nhưng nhân hay chia? Ở đây không cần quy tắc nào, vì đơn vị sẽ quyết định.

::: derivation der:usi-factor-one (Vì sao hệ số đổi đơn vị không làm thay đổi gì) {lean="none: chứng minh chỉ là chia một số cho chính nó"}
Pound được định nghĩa qua kilôgam, và con số là chính xác [@thompson2008, Appendix B.8]:
$$ 1\ \mathrm{lb} = \qty{0.45359237}{kg}. $$
Bên trái và bên phải là cùng một khối lượng. Hãy chia cả hai vế cho khối lượng ấy, một lần viết là 1 lb, một lần viết là 0,45359237 kg:
$$ \frac{\qty{0.45359237}{kg}}{1\ \mathrm{lb}} = 1 \qquad\text{và}\qquad \frac{1\ \mathrm{lb}}{\qty{0.45359237}{kg}} = 1. $$ {#eq:usi-factor-one}
Mỗi phân số có cùng một thứ ở trên và ở dưới (@fig:usi-factor-is-one), nên mỗi phân số là số một. Một đại lượng nhân với một thì vẫn như cũ. Chỉ có con số và đơn vị thay đổi, và cả hai thay đổi cùng nhau.
:::

::: figure fig:usi-factor-is-one {fig=f3-02-factor-is-one width=0.8}
Một phân số có hai thứ bằng nhau ở trên và ở dưới. Giá trị của nó là một, dù 0,4536 không phải là 1.
:::

Vì vậy lúc nào bạn cũng được phép nhân với một trong hai phân số của @eq:usi-factor-one. Cả hai đều được phép, nhưng chỉ một cái có ích. Hãy lấy cái làm cho đơn vị cũ rời đi:
$$ \qty{13597}{}\ \mathrm{lb}\times\frac{\qty{0.4536}{kg}}{1\ \mathrm{lb}} = \qty{6168}{kg}. $$
Nếu lấy cái kia thì sao? Bạn được gần 30 000, với đơn vị là pound nhân pound chia cho kilôgam. Như thế thậm chí không sai. Đó là một giá trị đúng của cùng khối lượng ấy, viết theo một đơn vị mà chẳng ai dùng. Cái đơn vị lạ lùng báo cho bạn biết phân số đang đứng lộn đầu. Lật nó lại, rồi làm tiếp.

@fig:usi-units-cancel vẽ cả con đường thành một hàng ô.

::: figure fig:usi-units-cancel {fig=f3-02-units-cancel width=1 interactive=units-cancel}
Từ lít đến kilôgam trong một dòng. Đơn vị nào có một lần ở trên và một lần ở dưới thì rời khỏi dòng. Cái còn lại ở cuối phải là đơn vị mà bạn đang tìm.
:::

## Tính lại nhiên liệu {#sec:usi-fuel-once-more}

::: example ex:usi-glider (Phép tính ấy, có đơn vị)
**Hệ số theo kilôgam.** Một lít nhiên liệu có
$$ \frac{\qty{1.77}{}\ \mathrm{lb}}{\qty{1}{L}}\times\frac{\qty{0.45359}{kg}}{1\ \mathrm{lb}} = \qty{0.8029}{kg/L}. $$

**Có trong thùng trước khi bơm thêm.** $\qty{7682}{L}\times\qty{0.8029}{kg/L} = \qty{6168}{kg}$.

**Còn thiếu.** $\qty{22300}{kg}-\qty{6168}{kg} = \qty{16132}{kg}$. Lần này cả hai đều là kilôgam, nên phép trừ có nghĩa.

**Tính theo lít,** vì vòi bơm đếm lít. Bây giờ kilôgam phải rời đi, nên ta lật phân số lại:
$$ \qty{16132}{kg}\times\frac{\qty{1}{L}}{\qty{0.8029}{kg}} = \qty{20090}{L}. $$
Uỷ ban điều tra tính ra 20 036 L, vì họ chia cho 2,2, trong khi 2,2046 thì đúng hơn. Hệ số của ngày hôm đó có ba chữ số, nên câu trả lời trung thực là "khoảng 20 100 L".

**Lượng có thật.** Cộng cả 5000 L mà họ yêu cầu, trong thùng có 12 682 L. Đó là 10 180 kg, tức 46 phần trăm của 22 300 kg. @fig:usi-flight-added-fuel đặt hai con số tính theo lít cạnh nhau.
:::

::: figure fig:usi-flight-added-fuel {fig=f3-02-flight-added-fuel width=0.85}
Số nhiên liệu người ta yêu cầu ở Montreal, và số nhiên liệu còn thiếu. Mỗi ô là 1000 L.
:::

Rồi chuyện ấy lặp lại. Khi máy bay dừng ở Ottawa, nhiên liệu được đo lần thứ hai để kiểm tra. Trong thùng có 11 430 L, có người cho biết hệ số là 1,78, và tích số hơn 20 000 một chút đúng là điều ai cũng chờ đợi [@lockwood1985, page 43]. Kiểm tra mà lặp lại đúng bước cũ thì cũng lặp lại đúng chỗ sai cũ. Một sai số lần nào cũng như nhau thì không lộ ra khi bạn làm lại công việc. Chương 4 nói về loại sai số này.

## Hai loại hệ số {#sec:usi-two-sorts}

Ta đã dùng hai hệ số, và chúng không cùng một loại.

Hệ số thứ nhất, 0,45359237 kg cho mỗi pound, là một câu về từ ngữ. Con người đã thoả thuận với nhau như vậy. Nó đúng cho nhiên liệu cũng như cho bơ, và không có độ không đảm bảo nào. Hai bên là cùng một thứ, nên phân số bằng một.

Hệ số thứ hai, 1,77 lb cho mỗi lít, là một câu về một chất lỏng. Một lít không phải là cùng một thứ với 1,77 pound, và phân số này không bằng một. Đó là khối lượng riêng của loại nhiên liệu này, ở nhiệt độ của ngày hôm ấy. Có người đã đo, nên nó có độ không đảm bảo. Ở Ottawa nó là 1,78. Với nước, nó sẽ là 2,20. Khi nhân với nó, bạn đi từ đại lượng này sang đại lượng khác, ở đây là từ thể tích sang khối lượng.

| | Giữa hai đơn vị | Giữa hai đại lượng |
| ---------------- | ------------------------------ | --------------------------------- |
| Ví dụ | 0,45359237 kg cho 1 lb | 0,803 kg cho 1 L nhiên liệu |
| Giá trị | đúng bằng một | là khối lượng riêng, không bao giờ "bằng một" |
| Từ đâu ra? | một thoả thuận | một phép đo |
| Đúng cho | mọi thứ | chất này, ở nhiệt độ này |
| Độ không đảm bảo | không có, nếu do định nghĩa | là của phép đo |

Ở cả hai loại, đơn vị triệt tiêu theo cùng một cách, nên cả hai có thể đứng chung một dòng. Nhưng loại thứ hai cần có tên chất bên cạnh đơn vị. Đừng viết "0,803 kg/L", hãy viết "0,803 kg nhiên liệu cho mỗi lít nhiên liệu, hôm nay". Trong hoá học, phần lớn những hệ số quan trọng thuộc loại thứ hai này. Khối lượng mol đưa bạn từ gam sang mol, khối lượng riêng từ mililít sang gam, còn các hệ số của phương trình thì từ số mol chất này sang số mol chất khác. Trong Tập S15 bạn làm việc đó bằng ba quy tắc riêng. Thật ra chỉ có một quy tắc.

## Một hệ số ba lần {#sec:usi-three-times}

Có một chỗ nguy hiểm ngay cả với người cẩn thận. Một lít là một khối lập phương có cạnh 1 dm. Trong đó có bao nhiêu xentimét khối? Một đêximét có 10 cm, nhưng câu trả lời không phải là 10. Số ³ nhỏ thuộc về đơn vị, nên hệ số xuất hiện ba lần, mỗi chiều một lần, như trong @fig:usi-cube-of-factors:
$$ \qty{1}{dm^3} = 1\times\qty{1}{dm}\times\qty{1}{dm}\times\qty{1}{dm}\times\left(\frac{\qty{10}{cm}}{\qty{1}{dm}}\right)^{3} = \qty{1000}{cm^3}. $$

::: figure fig:usi-cube-of-factors {fig=f3-02-cube-of-factors width=0.8}
Một lít vẽ thành khối lập phương. Mỗi cạnh dài 10 cm, mỗi mặt có 100 cm², và cả khối có 1000 cm³.
:::

::: example ex:usi-density-cubed (Khối lượng riêng của nước theo kg/m³)
Một bảng số ghi 998 kg/m³ cho nước ở 20 °C, còn chai của bạn ghi g/mL. Một mililít là một xentimét khối. Có hai đơn vị phải rời đi, kilôgam một lần và mét ba lần:
$$ \frac{\qty{998}{kg}}{\qty{1}{m^3}}\times\frac{\qty{1000}{g}}{\qty{1}{kg}}\times\left(\frac{\qty{1}{m}}{\qty{100}{cm}}\right)^{3} = \frac{998\times1000}{\qty{1000000}{}}\,\unit{g/cm^3} = \qty{0.998}{g/cm^3}. $$
**Thử lại.** Một mét khối nước nặng khoảng một tấn, một mililít nước nặng khoảng một gam. Khối lượng thứ nhất gấp một triệu lần khối lượng thứ hai, và thể tích cũng vậy.
:::

Bây giờ hãy trở lại ba câu trả lời ở đầu chương. Hệ số không sai, vì với nhiên liệu này thì 1,77 lb cho một lít là đúng. Cách tính cũng không sai, vì thể tích nhân với khối lượng riêng là khối lượng. Câu thứ ba mới là câu trúng. Bảng tính là một dãy con số, còn thứ có thể làm lộ chỗ sai thì bị bỏ đi như thể không quan trọng. Sau tai nạn, công ty đổi dòng chữ trên phiếu nhiên liệu từ "tỉ trọng" thành "hệ số đổi khối lượng nhiên liệu" [@lockwood1985, page 128]. Cái tên mới nói con số dùng để làm gì. Nhưng nó vẫn không nói pound hay kilôgam, nên nếu là chúng tôi thì chúng tôi sẽ ghi thêm.

::: check chk:a-factor-with-units
1. Một công thức làm bánh cần 8 ounce bột mì. Một ounce là 28,35 g. Viết hai phân số bằng một, rồi dùng cái thích hợp.
2. Một học sinh đổi 250 mL ra lít và được 250 000 L. Bạn ấy đã lấy phân số nào, và đơn vị cho thấy điều đó ra sao?
3. Những hệ số nào sau đây bằng một? 60 s cho 1 min; 18,0 g nước cho 1 mol nước; 1000 mL cho 1 L; 0,998 g nước cho 1 mL nước ở 20 °C.
4. Một mét vuông có bao nhiêu cm²?
:::
