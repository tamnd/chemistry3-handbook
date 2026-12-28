---
title: Bài tập
source: content/T2-transport-phenomena-and-unit-operations/05-convection-and-dimensionless-numbers/exercises.md
source_hash: ca08b728
translator: agent:vi-2026-12
reviewed_by: ""
---

Một sao là bước đầu tiên. Hai sao cần hai ý, hoặc cần số liệu. Ba sao có thể mất cả một buổi tối, và mỗi bài ba sao đều có gợi ý ở phần lời giải. Hãy bắt đầu mỗi bài bằng câu hỏi "cái màng ở đâu?". Nếu không nói gì khác thì nước có 998 kg/m³, 1,00 mPa s và 0,60 W/(m K), còn không khí có 1,20 kg/m³, 0,0182 mPa s và 0,0257 W/(m K), cả hai ở 20 °C. Số nào là bịa ra thì đề bài có nói.

## Những bước đầu tiên

::: exercise exr:cnv-five-flows {level=1 kind=computation}
Tính số Reynolds và nói dòng chảy êm, rối hay ở giữa. Các kích thước và tốc độ là số tròn của chúng tôi.

- *(a)* Mật ong có 1400 kg/m³ và 10 Pa s chảy 2 cm/s qua một ống 10 mm.
- *(b)* Nước đi 0,20 m/s qua một ống hút 5 mm.
- *(c)* Nước đi 1,5 m/s qua một ống tưới vườn 13 mm.
- *(d)* Không khí đi 2,0 m/s qua khí quản 18 mm.
- *(e)* Không khí đi 3,0 m/s qua một ống dẫn 10 cm.
:::

::: exercise exr:cnv-film-from-h {level=1 kind=computation}
- *(a)* Nước có $h$ = 500 W/(m² K) ở một bức vách. Màng dày bao nhiêu?
- *(b)* Không khí có $h$ = 10 W/(m² K). Màng dày bao nhiêu?
- *(c)* Một loại dầu với $\lambda$ = 0,14 W/(m K) có $h$ = 50 W/(m² K). Màng dày bao nhiêu?
- *(d)* Màng trong một dòng nước dày 0,10 mm. $h$ bằng bao nhiêu, và bao nhiêu nhiệt rời 1 m² của một bức vách ấm hơn nước 5 °C?
- *(e)* Đường rời một tinh thể với $k$ = 2,0 × 10⁻⁵ m/s. Màng của nó dày bao nhiêu?
:::

::: exercise exr:cnv-falling-ball {level=1 kind=derivation}
Một quả cầu rơi qua một chất lỏng. Chất lỏng ghì nó lại bằng một lực $F$. Lực này phụ thuộc vào đường kính $d$, tốc độ $u$, và vào $\rho$ và $\eta$ của chất lỏng.

- *(a)* Hãy đếm. Quy luật cần bao nhiêu con số thuần tuý?
- *(b)* Một số là $\mathrm{Re}$. Hãy lập số kia từ $F$, $\rho$, $u$ và $d$.
- *(c)* Khi quả cầu tí hon và chậm, khối lượng riêng của chất lỏng không còn quan trọng. Hãy đếm lại. Bây giờ bạn nói được gì về $F$ mà không cần đo?
:::

::: exercise exr:cnv-cloth-from-chart {level=1 kind=data views=true}
Bốn cặp nhiệt kế treo ở bốn nơi. Các số đọc được tính bằng mô hình của chương này.

| Nơi | Khô | Ướt |
| --- | ---: | ---: |
| K | 25 °C | 13,9 °C |
| L | 35 °C | 25,8 °C |
| M | 15 °C | 9,4 °C |
| N | 45 °C | 20,4 °C |

- *Đường cong:* đọc độ ẩm tương đối của từng nơi trên @fig:cnv-wet-bulb.
- *Kí hiệu:* ở độ ẩm nào thì cả hai vế của @eq:cnv-wet-bulb bằng không? Khi ấy hai nhiệt kế chỉ gì?
- *Các hạt:* ở nơi N, nước rời miếng vải nhanh nhất. Vì sao miếng vải không cứ lạnh đi mãi?
:::

::: exercise exr:cnv-race-in-a-strip {level=1 kind=context}
Trong một que thử, chất lỏng chạy qua một rãnh dẹt dài 10 cm. Một vách của rãnh có chất màu phải bắt lấy các phân tử đường. Chất lỏng đi 1,0 cm/s. Các kích thước là số tròn của chúng tôi.

- *(a)* Chất lỏng ở trong rãnh bao lâu?
- *(b)* Một phân tử ở giữa phải đi 0,5 mm mới đến vách. Theo đồng hồ của Chương 1, với $D = 5{,}2\times10^{-10}$ m²/s, việc ấy mất bao lâu?
- *(c)* Ai thắng cuộc đua? Que thử cho thấy gì?
- *(d)* Que thử sau có rãnh mà quãng đường đến vách là 0,05 mm. Bây giờ ai thắng?
:::

## Hai ý cùng một lúc

::: exercise exr:cnv-air-and-water {level=2 kind=derivation}
Nước và không khí chạy qua cùng một ống nhẵn ở cùng một số Reynolds, lớn hơn 10 000.

- *(a)* Dùng @eq:cnv-pipe để chỉ ra rằng tỉ số của hai $h$ bằng tỉ số của hai $\lambda$ nhân với căn bậc ba của tỉ số hai $\mathrm{Pr}$.
- *(b)* Hãy đặt số vào.
- *(c)* Không khí phải nhanh gấp mấy lần?
- *(d)* Chất nào kéo vách mạnh hơn, và gấp mấy lần?
:::

::: exercise exr:cnv-two-tanks-cool {level=2 kind=estimation}
Một bể 1 L và một bể 1000 L, cả hai có hình dạng như ở @fig:cnv-cooling-jacket-loses, đựng đầy nước nóng 60 °C và được khuấy. Chúng đứng trong một dòng nước 10 °C. Lấy 500 W/(m² K) cho vách của cả hai.

- *(a)* Chỉ ra rằng thời gian nguội trung bình là $\rho c_p V/(hA)$, với diện tích vách $A$ và thể tích $V$.
- *(b)* Tính nó cho cả hai bể.
- *(c)* Sau bao lâu thì mỗi bể còn 30 °C?
- *(d)* Điều gì thay đổi khi cả hai bể đứng trong không khí, với 10 W/(m² K)?
:::

::: exercise exr:cnv-dry-with-friction {level=2 kind=computation}
Không khí 20 °C, độ ẩm tương đối 50 phần trăm, thổi 10 m/s qua một rãnh nhẵn. Các vách rãnh ướt và được giữ ở 20 °C. Một dụng cụ đo cho biết ma sát ở vách là 0,30 Pa. Ở nhiệt độ này, không khí đầy hơi có 17,3 g nước trong mỗi mét khối.

- *(a)* Tính $f/8$.
- *(b)* Tính hệ số truyền khối $k$ với $\mathrm{Sc}$ = 0,61.
- *(c)* Trong một giờ có bao nhiêu nước rời một mét vuông?
- *(d)* Bây giờ quạt chạy nhanh gấp đôi. Hệ số ma sát giảm một chút, khoảng 16 phần trăm. Lúc này có bao nhiêu nước rời đi?
:::

::: exercise exr:cnv-points-to-one-line {level=2 kind=data views=true}
@fig:cnv-problem-points-to-one-line có ba bộ phép đo, mỗi ống hai phép [@stantonpannell1914].

::: figure fig:cnv-problem-points-to-one-line {fig=t2-05-problem-points-to-one-line width=1}
Bên trái là sáu phép đo như lúc đo. Bên phải là các trục trống với đường cho dòng chảy rối. Sáu điểm ấy đi đâu?
:::

| Bộ | Chất lưu | $d$, mm | $\bar u$, m/s | $\tau_\mathrm s$, Pa | $\eta/\rho$, m²/s |
| --- | --- | ---: | ---: | ---: | ---: |
| 1 | nước | 12,55 | 1,70 và 2,43 | 9,66 và 17,7 | 1,14 và 1,11 × 10⁻⁶ |
| 2 | không khí | 28,55 | 6,07 và 16,45 | 0,170 và 1,00 | 1,48 × 10⁻⁵ |
| 3 | không khí | 126,2 | 10,04 và 13,42 | 0,292 và 0,484 | 1,49 × 10⁻⁵ |

- *Kí hiệu:* tính $\mathrm{Re}$ và $f$ cho sáu điểm. Các khối lượng riêng là 999; 1,226 và 1,219 kg/m³.
- *Đường cong:* đặt sáu điểm vào các trục trống. Bộ nào nằm xa nhất về bên phải, và vì sao đó không phải là bộ có dòng nhanh nhất?
- *Các hạt:* các điểm của bộ 1 và bộ 2 xen vào nhau. Khi hai điểm nằm chồng lên nhau thì trong nước và trong không khí có gì giống nhau?
:::

::: exercise exr:cnv-wind-chill {level=2 kind=context}
Bản tin thời tiết nói: "Không khí 2 °C, nhưng trong gió có cảm giác như −5 °C." Hai con số này là bịa ra.

- *(a)* Gió làm gì với màng không khí trên da bạn?
- *(b)* Một nhiệt kế khô treo trong làn gió ấy. Nó chỉ bao nhiêu?
- *(c)* Một người bạn sợ ống nước trong vườn bị đóng băng, vì có cảm giác như −5 °C. Bạn trả lời thế nào?
- *(d)* Vẫn làn gió ấy thổi vào một cái ống *ướt*, và không khí khô. Câu trả lời của bạn ở (c) còn đúng không?
:::

::: exercise exr:cnv-which-resistance {level=2 kind=context}
*Trở lực nào?* Một cái quạt làm $h$ ở một bức vách tăng gấp ba, từ 10 lên 30 W/(m² K).

- *(a)* Bức vách là tấm khăn trải giường ướt phơi trên dây. Nó khô nhanh hơn bao nhiêu lần, chừng nào còn ướt khắp mọi chỗ?
- *(b)* Bức vách là tường một ngôi nhà. Nó có 10 cm bông khoáng với $\lambda$ = 0,040 W/(m K), và ở bên trong, không khí có 8 W/(m² K). Nhiệt mất đi tăng bao nhiêu phần trăm?
- *(c)* Hãy nói bằng một câu cái gì làm nên sự khác nhau.
:::

## Cho một buổi tối dài

::: exercise exr:cnv-drop-breaks {level=3 kind=derivation}
Những giọt mưa lớn vỡ ra trong lúc rơi. Sức căng bề mặt $\sigma$ giữ giọt nước lại thành một khối. Đơn vị của nó là N/m. Gió do rơi thì xé nó ra.

- *(a)* Sức xé của gió liên quan đến khối lượng riêng $\rho$ của không khí, tốc độ $u$ và đường kính $d$. Từ $\rho$, $u$, $d$ và $\sigma$, bạn lập được con số thuần tuý nào? Hãy nói nó như một cuộc đua hay một cuộc đấu tay đôi.
- *(b)* Giọt đang rơi đạt tốc độ của nó khi lực cản, khoảng $\rho u^2d^2$, đỡ được trọng lượng, khoảng $\rho_\mathrm w g d^3$. Hãy đặt điều này vào con số ở (a).
- *(c)* Giọt vỡ khi con số ở (a) gần một giá trị cố định nào đó. Hãy chỉ ra rằng khi ấy giọt lớn nhất không hề phụ thuộc vào không khí, và cho biết độ dài thu được. Nước có $\sigma$ = 0,072 N/m.
- *(d)* Bạn còn phải đo cái gì?
:::

::: exercise exr:cnv-price-of-time {level=3 kind=derivation}
Bạn muốn một bể lớn được trộn trong *cùng thời gian* như bể nhỏ của @ex:cnv-ten-times. Mọi chiều dài tăng $s$ lần.

- *(a)* Theo @eq:cnv-mixing-time, số vòng quay phải thế nào?
- *(b)* Chỉ ra rằng công suất tăng theo $s^5$ và công suất cho mỗi lít tăng theo $s^2$.
- *(c)* Bể nhỏ cần 0,31 W cho một lít của nó. Ở thể tích nào thì mỗi lít cần gấp mười?
- *(d)* Hãy kiểm tra chiều cao các thanh trong @fig:cnv-choose-what-stays cho cách chọn này.
:::

::: exercise exr:cnv-cloth-at-45 {level=3 kind=computation}
Ở một xứ khô, không khí có 45 °C và độ ẩm tương đối 10 phần trăm. Có người quấn vải ướt quanh một bình nước. Nước có những áp suất hơi sau: 2,34 kPa ở 20 °C; 2,49 kPa ở 21 °C; 2,65 kPa ở 22 °C, và 9,6 kPa ở 45 °C. Áp suất của không khí là 101,3 kPa.

- *(a)* Tính $\omega = 0{,}622\,p/(P - p)$ cho không khí này.
- *(b)* Thử 20 °C, 21 °C và 22 °C trong @eq:cnv-wet-bulb với hệ số 0,90. Miếng vải dừng ở giữa hai độ nguyên nào? Lấy $c_p$ = 1006 J/(kg K) và $\Delta_\mathrm{vap}h$ = 2,45 MJ/kg.
- *(c)* Một giản đồ với hệ số 1 cho giá trị khác. Cao hơn hay thấp hơn?
- *(d)* Tuần sau, không khí có 45 °C và 60 phần trăm. Mô hình cho 36,8 °C. Điều này có nghĩa gì với bình nước?
:::

::: exercise exr:cnv-what-to-keep {level=3 kind=context}
Bốn công thức đi từ 1 L lên 1000 L. Với mỗi công thức, hãy nói phép thử nhỏ nên có chung đại lượng nào với bể lớn, và bạn sẽ làm phép thử ra sao. @fig:cnv-test-that-tells là một ví dụ.

- *(a)* Hai chất lỏng gặp nhau và phản ứng trong vòng một giây. Nếu gặp nhau không tốt, chúng tạo ra một sản phẩm phụ màu nâu.
- *(b)* Một phản ứng chạy sáu giờ và toả 20 W ở mỗi lít.
- *(c)* Những tinh thể mỏng trôi trong chất lỏng, và đầu cánh khuấy làm vỡ chúng.
- *(d)* Một phản ứng chạy sáu giờ, gần như không toả nhiệt, và mọi thứ đều đã tan.
:::

::: exercise exr:cnv-ten-times-larger {level=3 kind=context}
*Điều này có đúng được không?* Một người bán bể nói: "Lớn gấp mười về mọi chiều, cùng công thức, cùng công suất cho mỗi lít: cùng kết quả."

- *(a)* Kể năm đại lượng không giống nhau trong hai cái bể, mỗi đại lượng kèm theo hệ số của nó.
- *(b)* Mô tả một công thức mà với nó câu nói ấy vẫn đúng, có con số.
- *(c)* Mô tả một công thức mà với nó câu nói ấy sai.
- *(d)* Viết một câu mà người bán có thể nói mà không áy náy.
:::

::: exercise exr:cnv-behind-a-pipe {level=3 kind=data}
*Hãy phá vỡ sự tương tự.* Gió 10,1 m/s thổi ngang một ống tròn có đường kính ngoài 30 mm, nên $\mathrm{Re}$ là 20 000. Với một sợi dây hay một thanh nằm ngang gió, hệ số cản vào khoảng 1 [@wikipediadragcoefficient2026]. Điều đó nghĩa là gió đẩy một mét ống với lực $F = \tfrac12\rho u^2\times d\times\qty{1}{m}$. Nhiều người đã đo nhiệt, và một công thức thực nghiệm trong sách giáo khoa của chúng tôi cho $\mathrm{Nu}$ = 79 [@lienhard2024].

- *(a)* Tính $F$ rồi trải nó ra khắp bề mặt của một mét ống. Đó sẽ là "ma sát" bao nhiêu?
- *(b)* Dùng sự tương tự để tính $h$ từ đó.
- *(c)* Tính $h$ từ $\mathrm{Nu}$. (b) sai bao nhiêu lần?
- *(d)* Nếu sự tương tự đúng cho ma sát thật thì ma sát chiếm phần nào trong lực cản?
- *(e)* Cái ống bị ướt. Bạn còn đoán được $k$ từ $h$ không? Hãy làm thử.
:::
