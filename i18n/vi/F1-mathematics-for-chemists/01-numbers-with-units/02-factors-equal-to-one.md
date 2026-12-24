---
title: Những thừa số bằng một
source: content/F1-mathematics-for-chemists/01-numbers-with-units/02-factors-equal-to-one.md
source_hash: 52f6e0cb
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy tra hằng số khí $R$ trong bốn cuốn sách. Cuốn thứ nhất ghi 8,314, cuốn thứ hai ghi 0,08314, cuốn thứ ba ghi 62,36 và cuốn thứ tư ghi 1,987. Cuốn nào ghi đúng?

Sau mục vừa rồi, bạn không vội trả lời. Bạn hỏi đơn vị, và đây là đơn vị:

| | con số | đơn vị |
| --- | ---: | --- |
| cuốn thứ nhất | 8,314 | J/(mol K) |
| cuốn thứ hai | 0,08314 | L bar/(mol K) |
| cuốn thứ ba | 62,36 | L Torr/(mol K) |
| cuốn thứ tư | 1,987 | cal/(mol K) |

Torr là một đơn vị áp suất cũ, với 760 Torr = 101 325 Pa. Calo là một đơn vị năng lượng cũ, với $\qty{1}{cal} = \qty{4.184}{J}$ [@thompson2008, Appendix B.8]. Nếu bốn cuốn sách nói cùng một điều thì phải có đường đi từ dòng đầu tới từng dòng còn lại. Mục này chỉ con đường ấy.

## Một lít nhân một bar là năng lượng {#sec:uni-litre-bar}

Dòng thứ hai trông hơi lạ. Dòng đầu có jun, còn dòng này lại có lít và bar. Thể tích thì liên quan gì đến năng lượng? Câu trả lời nằm trong @fig:uni-litre-bar.

::: figure fig:uni-litre-bar {fig=f1-01-litre-bar width=0.85}
Khí đẩy pit-tông ra, chống lại không khí, với áp suất 1 bar. Khi đã chiếm thêm được một lít chỗ trống, nó đã sinh công 100 J.
:::

Cứ để khí đẩy pit-tông ra. Pit-tông có diện tích $A$ và đi được đoạn $h$. Áp suất là lực trên một đơn vị diện tích, vậy lực bằng $pA$. Công là lực nhân quãng đường, $pA \times h$, mà $A \times h$ chính là phần thể tích mới $V$. Vậy công bằng $p \times V$: áp suất nhân thể tích *là* năng lượng.

Một lít nhân một bar là bao nhiêu? Hãy thay mỗi đơn vị bằng điều nó nói:
$$ \qty{1}{L} \times \qty{1}{bar} = 10^{-3}\,\mathrm{m^3} \times 10^{5}\,\mathrm{\frac{N}{m^2}} = 100\,\mathrm{N\,m} = \qty{100}{J}. $$ {#eq:uni-litre-bar}

## Nhân với một {#sec:uni-multiply-by-one}

100 J và 1 L bar là cùng một năng lượng, viết bằng hai đơn vị. Một thứ chia cho chính nó thì được một:
$$ \frac{\qty{1}{L} \times \qty{1}{bar}}{\qty{100}{J}} = 1. $$

Mà nhân với một thì không có gì thay đổi. Toàn bộ phương pháp chỉ có thế. Muốn đổi đơn vị, hãy nhân với một thừa số bằng một, và chọn thừa số sao cho đơn vị cũ bị giản ước. @sec:a-factor-with-units có phần chứng minh, và ở đó ta cũng hỏi thừa số nào chính xác tuyệt đối, thừa số nào do đo mà có. @fig:uni-gas-constant-map vẽ lại bốn cuốn sách, cùng những thừa số dẫn từ cuốn này sang cuốn kia.

::: derivation der:uni-gas-constant (Bốn giá trị của hằng số khí) {lean="none: phép tính số học với đơn vị"}
Bắt đầu từ cuốn thứ nhất. Jun đứng ở tử số, nên trong thừa số nó phải đứng ở mẫu số:
$$ \qty{8.314}{}\,\frac{\mathrm{J}}{\mathrm{mol\,K}} \times \frac{1\,\mathrm{L\,bar}}{100\,\mathrm{J}} = \qty{0.08314}{}\,\frac{\mathrm{L\,bar}}{\mathrm{mol\,K}}. $$

Từ bar sang torr. 101 325 Pa và 760 Torr là cùng một áp suất, còn một bar là 100 000 Pa:
$$ \qty{0.08314}{}\,\frac{\mathrm{L\,bar}}{\mathrm{mol\,K}} \times \frac{\qty{100000}{}\,\mathrm{Pa}}{1\,\mathrm{bar}} \times \frac{760\,\mathrm{Torr}}{\qty{101325}{}\,\mathrm{Pa}} = \qty{62.36}{}\,\frac{\mathrm{L\,Torr}}{\mathrm{mol\,K}}. $$

Và từ jun sang calo:
$$ \qty{8.314}{}\,\frac{\mathrm{J}}{\mathrm{mol\,K}} \times \frac{1\,\mathrm{cal}}{\qty{4.184}{}\,\mathrm{J}} = \qty{1.987}{}\,\frac{\mathrm{cal}}{\mathrm{mol\,K}}. $$
Cả bốn cuốn sách đều đúng. Chúng ghi một đại lượng với bốn đơn vị.
:::

::: figure fig:uni-gas-constant-map {fig=f1-01-gas-constant-map width=1}
Một hằng số khí với bốn đơn vị. Mỗi mũi tên là một phép nhân với một. Thừa số được viết sao cho đơn vị ở đầu mũi tên bị giản ước.
:::

Vậy nên dùng số nào? Số nào có đơn vị giản ước được trong phép tính của bạn. Nếu áp suất tính bằng bar và thể tích bằng lít, hãy lấy số thứ hai. Nếu cần năng lượng, hãy lấy số thứ nhất. Trong @sec:real-gases, áp suất tính bằng bar và thể tích bằng lít, nên số thứ hai đứng sẵn ở đó mà chẳng ai nói gì.

## Lộn ngược {#sec:uni-upside-down}

Mỗi thừa số bằng một có một anh em sinh đôi. Nếu $a/b = 1$ thì $b/a = 1$. Vậy phải viết chiều nào? Không cần quy tắc, vì đơn vị sẽ quyết định. @fig:uni-upside-down vẽ cùng một bước với thừa số viết theo cả hai chiều. Ở bên phải, jun không bị giản ước. Nó có mặt hai lần, và một hằng số khí tính bằng $\mathrm{J^2}$ trên lít và bar thì chẳng ai dùng được. Kết quả ấy không sai, vì ta chỉ nhân với một. Nhưng bạn thấy ngay đó không phải là thứ mình tìm.

::: figure fig:uni-upside-down {fig=f1-01-upside-down width=1}
Thừa số giữa jun và lít bar, viết theo hai chiều. Bên trái, jun bị giản ước. Bên phải thì không, và đơn vị của kết quả cho bạn thấy điều đó trước khi bạn chạm vào máy tính bỏ túi.
:::

Đây là cái lợi lớn nhất của phương pháp. Lần nào máy tính cũng cho một con số, 0,08314 hoặc 831,4, và nhìn vào thì không số nào có vẻ sai. Chỉ đơn vị mới biết.

## Một chuỗi dài {#sec:uni-long-chain}

Người nghiên cứu không khí đếm số phân tử trong một xentimét khối. Người nghiên cứu phản ứng trong bình đếm số mol trong một lít. Hai nhóm đo cùng một thứ, và họ phải đọc được bảng của nhau. @fig:uni-chain vẽ một con đường từ đơn vị này sang đơn vị kia.

::: example ex:uni-rate (Một hằng số từ không khí)
*Nitrogen monoxide (nitơ monoxit) và ozone phản ứng với nhau trong không khí,* $\ce{NO + O3 -> NO2 + O2}$*. Ở 298 K, hằng số tốc độ phản ứng là* $k = 1{,}8 \times 10^{-14}$ *cm³/(phân tử s) [@atkinson2004, page 1574]. Tính bằng L/(mol s) thì* $k$ *là bao nhiêu?*

Có hai đơn vị phải ra đi. "Phân tử" đứng ở mẫu số, và mol phải thế chỗ nó. Hằng số Avogadro nói rằng $6{,}022 \times 10^{23}$ phân tử là một mol. Xentimét khối đứng ở tử số, và 1000 xentimét khối là một lít:
$$ k = \qty{1.8}{} \times 10^{-14}\,\frac{\mathrm{cm^3}}{\text{phân tử}\ \mathrm{s}} \times \frac{\qty{6.022}{} \times 10^{23}\,\text{phân tử}}{1\,\mathrm{mol}} \times \frac{1\,\mathrm{L}}{1000\,\mathrm{cm^3}} = \qty{1.1}{} \times 10^{7}\,\frac{\mathrm{L}}{\mathrm{mol\ s}}. $$

*Thử lại:* Con số lớn lên $6 \times 10^{20}$ lần. Có thể như thế không? Một mol nhiều hơn một phân tử rất nhiều, nên hằng số "trên một mol" phải lớn hơn hằng số "trên một phân tử" rất nhiều. Một lít lớn hơn một xentimét khối, và điều đó làm con số nhỏ đi một nghìn lần. Cả hai chiều đều khớp.
:::

::: figure fig:uni-chain {fig=f1-01-chain width=1 interactive=turn-the-factors}
Chuỗi thừa số của @ex:uni-rate. Đơn vị nào xong việc thì ra đi theo cặp, một ở tử số và một ở mẫu số. Phần còn lại là đơn vị của kết quả.
:::

Bạn lập được một chuỗi như vậy cả khi không biết gì về lĩnh vực ấy. Viết đơn vị đang có ở bên trái, viết đơn vị muốn có ở bên phải, rồi tìm những thừa số nối hai bên. Khi mọi đơn vị thừa đã đi hết thì dừng. Trong @fig:uni-chain, bạn có thể lật ngược từng thừa số và xem còn lại gì.

## Ba loại thừa số {#sec:uni-three-sorts}

Có phải thừa số nào trong chuỗi cũng bằng một không? Hãy xem phép tính này:
$$ \qty{18}{mL} \times \frac{\qty{0.997}{g}}{\qty{1}{mL}} \times \frac{\qty{1}{mol}}{\qty{18.02}{g}} = \qty{1.0}{mol}. $$
Các đơn vị giản ước rất gọn. Nhưng một mililít không phải là 0,997 g, và thể tích không bao giờ bằng khối lượng. Hai thừa số này đúng cho nước, thừa số đầu là ở 25 °C [@iapws2011], và không đúng cho thứ gì khác. Với dầu ăn, thừa số đầu sai, dù đơn vị của nó vẫn giản ước y như vậy.

Vì thế, trước khi tin một chuỗi, hãy hỏi từng thừa số: nó từ đâu ra?

| Loại | Ví dụ | Đúng cho |
| --- | --- | --- |
| cùng một đại lượng với hai đơn vị | 100 J / 1 L bar | mọi thứ, mọi lúc |
| một định luật tự nhiên với hằng số của nó | $hc$ trong $E = hc/\lambda$ | trường hợp mà định luật nói tới |
| một tính chất của một chất | 0,997 g / 1 mL | chất ấy, ở nhiệt độ ấy |

Loại thứ hai rất dễ bị bỏ qua, vì nhà hoá học dùng nó quá thường. Một trang sách về ánh sáng ghi năng lượng của ánh sáng 500 nm là 239 kJ/mol. Nhưng 500 nm là một độ dài. Không thừa số nào bằng một mà biến được độ dài thành năng lượng. Định luật Planck làm việc đó, và @fig:uni-energy-ladder cho kết quả với mọi màu.

::: example ex:uni-green-light (Một mol ánh sáng lục)
*Ánh sáng 500 nm có màu lục. Một mol photon của nó mang năng lượng bao nhiêu?*

Với một photon, định luật là $E = hc/\lambda$ (@sec:light-comes-in-packets). Lấy $h = 6{,}626 \times 10^{-34}$ J s và $c = 2{,}998 \times 10^{8}$ m/s:
$$ \frac{hc}{\lambda} \times N_\mathrm{A} = \frac{\qty{6.626}{} \times 10^{-34}\,\mathrm{J\,s} \times \qty{2.998}{} \times 10^{8}\,\mathrm{m/s}}{500 \times 10^{-9}\,\mathrm{m}} \times \frac{\qty{6.022}{} \times 10^{23}}{1\,\mathrm{mol}} = \qty{2.39}{} \times 10^{5}\,\mathrm{\frac{J}{mol}}. $$
Đó là 239 kJ/mol. Mét bị giản ước, giây cũng vậy. Tiền tố "nanô" được thay bằng $10^{-9}$, vì trong tốc độ ánh sáng là mét chứ không phải nanômét.

*Thử lại:* Muốn cắt đứt một mol liên kết giữa hai nguyên tử chlorine (clo) cần 243 kJ (@sec:breaking-costs-making-pays). Vậy ánh sáng lục ở gần độ lớn này, và ánh sáng lam vượt qua nó. Kết quả 239 J/mol hay 239 000 kJ/mol thì không khớp với bất cứ điều gì ánh sáng làm được.
:::

::: figure fig:uni-energy-ladder {fig=f1-01-energy-ladder width=1 interactive=energy-in-four-units}
Một năng lượng trên bốn thang đo. Ba thang lớn lên cùng nhau: kilôjun trên một mol, electronvolt trên một phân tử và số sóng trên một xentimét. Bước sóng thì chạy ngược lại, vì trong định luật nó đứng dưới gạch phân số.
:::

Người đo quang phổ đếm xem một xentimét chứa bao nhiêu bước sóng, và gọi con số ấy là *số sóng*, $\tilde\nu = 1/\lambda$. Một electronvolt cho mỗi phân tử là 96,485 kJ/mol, hay 8065,5 sóng trên một xentimét. Bạn không cần thuộc bốn con số. Bạn chỉ cần biết hai thang đầu khác nhau một thừa số bằng một, còn hai thang sau cần đến định luật Planck.

::: check chk:factors-equal-to-one
1. Một áp suất là 2,50 bar. Hãy đổi sang torr bằng một thừa số bằng một.
2. Một tốc độ là 340 m/s. Hãy viết chuỗi đổi nó sang km/h và gạch bỏ các đơn vị.
3. Có người đổi 5,0 kJ sang calo và được 21 kcal. Thừa số đã đứng theo chiều nào, và kết quả đúng là bao nhiêu?
4. Thừa số nào sau đây bằng một: 1000 g / 1 kg, 44,01 g / 1 mol với $\ce{CO2}$, 60 s / 1 min, 1,2 g / 1 mL với một dung dịch muối?
:::
