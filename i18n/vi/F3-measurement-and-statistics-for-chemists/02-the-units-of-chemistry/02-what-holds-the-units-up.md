---
title: Cái gì giữ các đơn vị đứng vững?
source: content/F3-measurement-and-statistics-for-chemists/02-the-units-of-chemistry/02-what-holds-the-units-up.md
source_hash: bdf1c89e
translator: agent:vi-2026-12
reviewed_by: ""
---

Một kilôgam nặng bao nhiêu? Suốt 130 năm chỉ có một câu trả lời tốt: nặng bằng một miếng kim loại nhất định. Đó là một hình trụ nhỏ bằng platinum và iridium, đánh bóng, đúc năm 1879, và đặt trong một căn hầm có ba ổ khoá gần Paris [@nistkilogram2026]. Hình trụ ấy không *có* khối lượng một kilôgam như một gói đường có. Nó *là* kilôgam.

Định nghĩa như thế thì rõ ràng, nhưng có một mặt kì lạ. Giả sử ai đó chạm tay vào hình trụ và để lại một vết mỡ. Bây giờ nó nặng hơn, mà nó lại không thể nặng hơn được, vì nó là kilôgam. Vậy là mọi thứ khác trên đời đã nhẹ đi.

Đây không chỉ là chuyện đùa. Cũng vào khoảng thời gian ấy người ta làm bốn mươi bản sao, và các nước mang về. Năm 1946, rồi một lần nữa vào khoảng năm 1990, các bản sao trở lại để so với bản gốc. Sau một trăm năm, một bản sao điển hình lệch khỏi bản gốc khoảng 25 µg [@sibrochure2019, Appendix 4]. Các bản sao nặng thêm, hay bản gốc nhẹ đi? Không ai nói được. Chẳng có vật thứ ba nào để hỏi (@fig:usi-who-has-changed).

::: figure fig:usi-who-has-changed {fig=f3-02-who-has-changed width=1}
Hai câu chuyện và một bức hình. Bên trái là bản gốc và một bản sao sau một trăm năm, trước hết là trường hợp bản sao nặng thêm, rồi đến trường hợp bản gốc nhẹ đi. Cái cân bên phải trong cả hai trường hợp đều chỉ như nhau. Thay đổi vẽ lớn hơn thật rất nhiều.
:::

## Ấn định con số, đừng ấn định đồ vật {#sec:usi-fix-the-number}

Nếu không thì kilôgam còn có thể là cái gì? Trước hết hãy xem mét đã thoát khỏi thanh kim loại của mình ra sao, vì ở đó dễ thấy hơn.

Trong chân không, ánh sáng đi với tốc độ như nhau với mọi người. Một thời gian dài người ta đo tốc độ này, tính bằng mét trong mỗi giây, với đồng hồ và thước ngày càng tốt. Năm 1983 họ lật ngược câu hỏi. Họ nói rằng tốc độ ánh sáng *là* 299 792 458 mét trong một giây, và sẽ không bao giờ đo con số này nữa. Làm sao có thể tự quyết định kết quả của một phép đo? Có thể, nếu bạn chịu từ bỏ một thứ khác. Từ nay mét không còn tự do. Mét phải là quãng đường ánh sáng đi trong 1/299 792 458 giây, vì chỉ khi đó con số kia mới ra đúng.

Vậy cách cũ là: đây là một vật, nó là đơn vị, hãy dùng nó mà đo tự nhiên. Cách mới là: đây là một con số cho một thứ trong tự nhiên, và đơn vị phải làm sao cho con số ấy đúng. Từ ngày 20 tháng 5 năm 2019, mọi đơn vị của SI đều được ấn định theo cách thứ hai.

Với kilôgam thì cần thêm một bước. Hằng số của kilôgam là hằng số Planck $h$, cho biết năng lượng của ánh sáng phụ thuộc vào tần số ra sao. Giá trị của $h$ có một đơn vị chứa kilôgam:
$$ h = \qty{6.62607015e-34}{}\ \unit{kg.m^2/s}. $$
Mét và giây đã được ấn định. Con số cũng đã được ấn định, do thoả thuận. Vậy trong dòng này chỉ còn một thứ tự do, và bạn có thể giải ra nó:
$$ \qty{1}{kg} = \frac{h}{\qty{6.62607015e-34}{}}\ \unit{s/m^2}. $$ {#eq:usi-solve-for-kilogram}
Đây là một phép tính với đơn vị như trong @sec:a-factor-with-units, nhưng đọc ngược. Ở đó đơn vị nói cho bạn biết kết quả là gì. Ở đây kết quả nói cho bạn biết đơn vị là gì. @fig:usi-kilogram-then-and-now đặt hai cách cạnh nhau.

::: figure fig:usi-kilogram-then-and-now {fig=f3-02-kilogram-then-and-now width=1}
Cái gì được ấn định, và cái gì phải đo. (a) Đến năm 2019, miếng kim loại là chính xác, còn hằng số Planck có độ không đảm bảo. (b) Bây giờ hằng số Planck là chính xác, còn miếng kim loại có độ không đảm bảo. Hình dạng của hình trụ là hình vẽ minh hoạ.
:::

## Bảy con số {#sec:usi-seven-numbers}

::: law law:usi-si (Bảy hằng số của SI) {lean="none: một thoả thuận của con người về bảy con số, không có gì để chứng minh"}
SI là hệ đơn vị trong đó bảy hằng số này có đúng những giá trị sau đây [@sibrochure2019, Section 2.2]:

| Hằng số | Giá trị | Nhờ đó có |
| ---------------------------- | ------------------------------------------------ | ----------------- |
| Tần số của nguyên tử caesium | 9 192 631 770 Hz | giây |
| Tốc độ ánh sáng trong chân không | 299 792 458 m/s | mét |
| Hằng số Planck | $6{,}626\,070\,15\times10^{-34}$ J s | kilôgam |
| Điện tích nguyên tố | $1{,}602\,176\,634\times10^{-19}$ C | ampe |
| Hằng số Boltzmann | $1{,}380\,649\times10^{-23}$ J/K | kelvin |
| Hằng số Avogadro | $6{,}022\,140\,76\times10^{23}$ mol⁻¹ | mol |
| Hiệu suất sáng của ánh sáng lục $540\times10^{12}$ Hz | 683 lm/W | candela |
:::

Bảy đơn vị ở cột cuối là các **đơn vị cơ bản**. Đơn vị cơ bản là một trong bảy đơn vị mà từ đó ta dựng nên mọi đơn vị khác, bằng cách nhân và chia. Một newton là một kg m/s², một joule là một newton nhân với một mét, còn một pascal là một newton trên một mét vuông. Bảy cái tên là do thói quen và không thay đổi. Cái thay đổi là thứ nằm bên dưới chúng. @fig:usi-seven-constants cho thấy đơn vị nào đứng trên đơn vị nào.

::: figure fig:usi-seven-constants {fig=f3-02-seven-constants width=1}
Bảy đơn vị cơ bản, mỗi đơn vị có hằng số riêng. Mũi tên đi từ một đơn vị đến đơn vị cần dùng đến nó. Mol và giây không cần đơn vị nào khác.
:::

Hãy đi theo các mũi tên trong @fig:usi-seven-constants một lượt. Mét cần giây, vì trong tốc độ có giây. Kilôgam cần cả hai. Kelvin cần joule, nên cần cả ba. Còn mol thì đứng một mình. Mol là một số đếm, và để đếm thì không cần thước, không cần đồng hồ, cũng không cần cân.

## Mol đã đổi chỗ {#sec:usi-mole}

Đây là thay đổi thuộc về hoá học. Đến năm 2019, mol được định nghĩa bằng một khối lượng: bằng số nguyên tử có trong 12 g carbon-12. Con số 12 g là chính xác, và người ta phải tìm xem trong đó có bao nhiêu nguyên tử. Năm 2014, câu trả lời tốt nhất là $6{,}022\,140\,857(74)\times10^{23}$ [@codataolder2026]. Bây giờ con số ấy là chính xác, và người ta phải tìm xem một mol carbon-12 nặng bao nhiêu, như trong @fig:usi-mole-before-and-after.

::: figure fig:usi-mole-before-and-after {fig=f3-02-mole-before-and-after width=1}
Hai vế của một câu về carbon-12. Ổ khoá cho biết vế nào chính xác. Vế kia phải đo, và mang độ không đảm bảo.
:::

Bạn lật ngược định nghĩa mà chẳng có gì đổ vỡ, vì hai vế nối với nhau trong một câu: 12 g carbon-12 có $6{,}022\times10^{23}$ nguyên tử. Trong hai con số của câu ấy, bạn được ấn định một con số, còn con số kia do tự nhiên quyết định. Con người chỉ đổi con số mà mình ấn định.

Bây giờ nó có còn nặng 12 g không? Các giá trị tốt nhất của năm 2018 và năm 2022 là 11,999 999 995 8(36) g và 12,000 000 012 6(37) g [@codataolder2026; @codata2022]. Các chữ số trong ngoặc là độ không đảm bảo của những chữ số cuối. @fig:usi-how-far-the-mole-moved vẽ hai giá trị ấy trên một thang mà mỗi bước là một phần tỉ.

::: figure fig:usi-how-far-the-mole-moved {fig=f3-02-how-far-the-mole-moved width=0.85}
Khối lượng của một mol carbon-12, vẽ thành khoảng cách tới 12 g. Trước năm 2019, khoảng cách này bằng không theo định nghĩa. Mỗi thanh kéo dài một độ không đảm bảo đo chuẩn về mỗi phía. Dữ liệu: [@codataolder2026; @codata2022].
:::

::: example ex:usi-mole-2019 (Cân của bạn có nhận ra không?)
Một mol nước có khối lượng khoảng 18 g. Giá trị của năm 2022 đẩy mọi khối lượng mol lên 1,05 phần tỉ (một tỉ là $10^9$). Với nước thì đó là
$$ \qty{18}{g}\times \qty{1.05e-9}{} = \qty{1.9e-8}{g}, $$
tức 19 nanôgam. Một chiếc cân tốt trong phòng thí nghiệm có bước 0,1 mg, bằng 100 000 nanôgam. Muốn thấy sự thay đổi, bước của nó phải nhỏ hơn khoảng 5000 lần.
:::

Vì vậy cứ giữ bảng khối lượng mol của bạn. Giá trị 18,015 g/mol của nước không đổi ở chữ số nào mà bạn dùng được. Trong Chương 12 bạn sẽ thấy chính các nguyên tử, qua tỉ lệ pha trộn các đồng vị, làm nó đổi nhiều hơn hẳn.

Thế thì thay đổi để làm gì? Người ta đã chọn các con số mới sao cho không ai nhận ra. Một đơn vị nhảy từ giá trị này sang giá trị khác thì cửa hàng cũng như phòng thí nghiệm đều không dùng được. Khi kilôgam chuyển sang định nghĩa mới, hình trụ có một kilôgam, đúng đến 1 phần 100 triệu [@sibrochure2019, Section 2.3.1], và như thế còn nhỏ hơn điều chưa chắc về chính các bản sao. Cái được là không còn căn hầm nào phải khoá kín. Một phòng thí nghiệm có đủ thiết bị có thể tạo ra kilôgam từ ba hằng số, ở bất cứ nước nào, cả một trăm năm sau, và không phải hỏi xem có ai đã chạm vào miếng kim loại hay chưa.

Có một điều *không* đạt được, và người ta hay nói sai chỗ này. "Từ năm 2019 kilôgam là chính xác." Định nghĩa thì chính xác. Các quả cân của bạn thì không, và chiếc cân trong bếp nhà bạn vẫn tốt hay kém như ngày hôm trước. Một định nghĩa chính xác nói ta so với cái gì. Ta so tốt đến đâu, đó là việc của phần còn lại của cuốn sách này.

::: check chk:what-holds-the-units-up
1. Trước năm 1983, tốc độ ánh sáng có độ không đảm bảo, từ đó về sau thì không. Ánh sáng có thay đổi không? Bây giờ cái gì có độ không đảm bảo?
2. Ngày nay cái nào sau đây là chính xác, cái nào phải đo? Khối lượng của hình trụ gần Paris; số nguyên tử trong một mol; khối lượng của một mol carbon-12; số xentimét trong một inch.
3. Một người bạn nói: "Nếu không ai dùng hình trụ nữa thì có thể nung chảy nó, và thế là mất luôn kilôgam." Hãy trả lời bằng hai câu.
4. Trong @eq:usi-solve-for-kilogram, đơn vị s/m² đứng sau phân số. Hãy thay đơn vị của $h$ vào và chỉ ra rằng còn lại kilôgam.
:::
