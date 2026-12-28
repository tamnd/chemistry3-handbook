---
title: Bài tập
source: content/Q2-computational-chemistry/09-balls-and-springs/exercises.md
source_hash: "e7a754da"
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy dùng $R = 8{,}314$ J/(mol K). Các quả cầu là argon với $m = 39{,}95$ g/mol, $\sigma_\mathrm{LJ} = 0{,}3486$ nm và $\varepsilon_\mathrm{LJ} = 0{,}981$ kJ/mol, và 1 nm³ có 21,25 quả. Nếu bài không nói gì thêm, một phân tử có các lò xo của Mục 2.

::: exercise exr:spr-rahmans-pairs {level=1 kind=computation}
Lần chạy đầu tiên thuộc loại này cho một chất lỏng có 864 quả cầu [@rahman1964].

*(a)* Có bao nhiêu cặp? Gấp bao nhiêu lần số cặp trong cái hộp 108 quả của ta?

*(b)* Một quả cầu có khoảng 46 quả khác trong vòng 0,8 nm. Bao nhiêu cặp của hộp ở gần hơn thế, và đó là phần nào của mọi cặp?

*(c)* Cạnh của một cái hộp như vậy dài bao nhiêu?

*(d)* Một chương trình xét mọi cặp ở mỗi bước. Một chương trình khác giữ một danh sách các cặp ở gần. Bạn làm cho số quả cầu trong hộp lớn gấp mười. Mỗi chương trình chậm đi bao nhiêu lần?
:::

::: exercise exr:spr-price-of-a-shape {level=1 kind=computation}
Trong một hình dạng nào đó của propane, một liên kết CC dài 156,0 pm, góc giữa ba nguyên tử carbon là 117°, và một đầu xoay đến $\varphi = 40°$. Với liên kết, hãy lấy các hằng số của ethane, với phép xoắn lấy $V_3 = 12{,}25$ kJ/mol, $V_1 = V_2 = 0$.

*(a)* Mỗi số hạng trong ba số hạng tốn bao nhiêu?

*(b)* Góc phải mở thêm bao nhiêu để tốn bằng một liên kết dài quá 5 pm?

*(c)* So tổng với $RT$ ở 300 K. Bạn có ngạc nhiên khi gặp một hình dạng như thế trong một chất khí ấm không?
:::

::: exercise exr:spr-flat-ring {level=1 kind=computation}
Có người vẽ cyclohexane thành một hình lục giác phẳng.

*(a)* Những số hạng nào của @eq:spr-terms cao trong hình dạng này?

*(b)* Sáu góc của vòng tốn bao nhiêu? Hãy lấy các hằng số của propane.

*(c)* Mỗi liên kết trong sáu liên kết CC bây giờ có hình dạng của ethane ở đỉnh đồi của nó. Các phép xoắn cùng nhau tốn bao nhiêu, nếu mỗi ngọn đồi cao 12,25 kJ/mol?

*(d)* Vòng thật gập lại thành dạng ghế. Nó thoát được khoản nào trong hai khoản ấy?
:::

::: exercise exr:spr-three-waves {level=1 kind=computation}
Hãy lấy một phần mười chu kì làm bước dài nhất.

*(a)* Tìm chu kì của dao động kéo giãn CH ở 3000 cm⁻¹, dao động kéo giãn C=O ở 1700 cm⁻¹ và một dao động uốn chậm ở 200 cm⁻¹.

*(b)* Trong chương trình, bạn thay mỗi H bằng D. Dao động kéo giãn CH hạ xuống khoảng 2200 cm⁻¹. Bước có thể dài thêm bao nhiêu lần?

*(c)* Một lần chạy dài một nanô giây có bao nhiêu bước 1 fs? Nó mất bao lâu, nếu một bước mất một mili giây?

*(d)* Nhiều người giữ cứng các liên kết CH. Họ được lợi gì, và một lần chạy như thế không còn nói được điều gì?
:::

::: exercise exr:spr-all-alike {level=1 kind=computation}
Lúc bắt đầu một lần chạy, cả 108 quả cầu có cùng một tốc độ, 250 m/s, theo những hướng ngẫu nhiên, và cả cái hộp thì đứng yên.

*(a)* Năng lượng chuyển động của cái hộp lớn bao nhiêu?

*(b)* Theo @eq:spr-temperature, nhiệt độ của nó là bao nhiêu?

*(c)* Cô bạn của bạn viết $N$ thay cho $N - 1$. Cô sai bao nhiêu? Còn với một triệu quả cầu thì sao?

*(d)* Sau vài picô giây, các tốc độ trông ra sao?
:::

::: exercise exr:spr-guess-three-errors {level=2 kind=estimation}
**Hãy đoán sai số trước.** MMFF94 không có electron. Nó sai bao nhiêu, tính bằng kJ/mol, với ngọn đồi của ethane, với thung lũng gauche của butane, và với ngọn đồi của butane ở 0°? Viết ra ba phỏng đoán. Rồi mới đọc tiếp.

*(a)* Với ethane, MMFF94 cho 13,45 kJ/mol, còn ngọn đồi lấy từ phép đo là 12,25 (@fig:trn-ethane-curve). Với butane, hãy xem bảng ở @sec:spr-trust. Các phỏng đoán của bạn quá dễ dãi hay quá khắt khe?

*(b)* Ở 298 K, phần nào của các phân tử ở dạng gauche nếu dùng 2,8 kJ/mol, và phần nào nếu dùng 3,3? Có hai hình dạng gauche. Chỉ tính năng lượng.

*(c)* Tốc độ của một phép xoay có thừa số $\mathrm{e}^{-E/(RT)}$, với $E$ là chiều cao của ngọn đồi. Nó sai bao nhiêu lần khi ngọn đồi cao quá 5,2 kJ/mol?

*(d)* Vậy cùng một trường lực thì tốt cho câu hỏi này và kém cho câu hỏi kia. Hãy nói đó là những câu hỏi nào.
:::

::: exercise exr:spr-push-from-the-curve {level=2 kind=derivation}
*(a)* Hãy suy ra @eq:spr-push từ @eq:spr-pair.

*(b)* Ở khoảng cách nào lực hút mạnh nhất? Hãy tìm nó dưới dạng một bội số của $\sigma_\mathrm{LJ}$, rồi cho argon.

*(c)* Ở đó nó mạnh bao nhiêu?

*(d)* Chỗ của lực hút mạnh nhất và chỗ của năng lượng thấp nhất khác nhau ở điều gì?
:::

::: exercise exr:spr-floor-of-the-valley {level=2 kind=derivation}
*(a)* Hãy chứng tỏ rằng điểm thấp nhất của @eq:spr-pair nằm ở $2^{1/6}\sigma_\mathrm{LJ}$, và năng lượng ở đó là $-\varepsilon_\mathrm{LJ}$.

*(b)* Hãy chứng tỏ rằng đạo hàm cấp hai ở điểm này là $k = 72\,\varepsilon_\mathrm{LJ}/(2^{1/3}\sigma_\mathrm{LJ}^2)$. (Vậy ở gần đáy, năng lượng bằng $\tfrac12k$ nhân bình phương của độ lệch.)

*(c)* Hai quả cầu đung đưa ở đáy này. Khối lượng được tính là $m/2$. Tìm chu kì cho argon.

*(d)* Một phần mười của chu kì này là 130 fs, mà cái hộp đã hỏng ở 80 fs. Vì sao đáy của thung lũng không kể hết câu chuyện?
:::

::: exercise exr:spr-weak-charges {level=2 kind=estimation}
Hai nguyên tử mang các điện tích +0,1 và −0,1. Trong các đơn vị của chương này, năng lượng của chúng là $138{,}9\,q_1q_2/r$ kJ/mol, với $r$ tính bằng nm.

*(a)* Hãy đoán trước: ở khoảng cách nào nó bằng độ sâu thung lũng của cặp argon? Rồi tính.

*(b)* Ở khoảng cách nào nó giảm còn 0,1 kJ/mol?

*(c)* Một hộp nước có cạnh 3 nm. Ý (b) nói gì về một quy tắc quên đi mọi cặp ở xa hơn 1 nm?

*(d)* Hai phân tử *trung hoà* có điện tích trên các nguyên tử thì cảm thấy nhau ít hơn nhiều so với điều mà (b) gợi ra. Vì sao?
:::

::: exercise exr:spr-a-run-that-heats {level=2 kind=data}
Một đồng nghiệp cho bạn xem @fig:spr-heats. Không ai chạm vào cái hộp, và nó có khối lượng riêng và nhiệt độ của lần chạy yên.

*(a)* Đường này đáng lẽ phải trông ra sao?

*(b)* Hãy nêu ba lỗi khác nhau có thể tạo ra một đường như thế này.

*(c)* Phép thử nào, chỉ một phép thôi, cho bạn biết có phải lỗi ở bước không?

*(d)* Lúc đầu, một nửa năng lượng được thêm vào đi vào chuyển động và một nửa đi vào vị trí. Trong picô giây đầu tiên, cái hộp ấm lên bao nhiêu kelvin?

*(e)* Người đồng nghiệp nói: "Cứ mỗi nửa picô giây tôi lại đặt các tốc độ trở lại, nên nhiệt độ vẫn ổn." Bạn nói gì?
:::

::: figure fig:spr-heats {fig=q2-09-problem-a-run-that-heats width=1}
Năng lượng toàn phần của một cái hộp 108 quả cầu trong một picô giây, lần chạy của chúng tôi.
:::

::: exercise exr:spr-two-programs {level=2 kind=estimation views=true}
Chương trình A dùng $k_r(r-r_0)^2$ cho một liên kết, còn chương trình B dùng $\tfrac12k_r(r-r_0)^2$. Bạn chép $k_r = 0{,}131$ kJ/(mol pm²) và $r_0 = 152{,}3$ pm của ethane từ A sang B.

*(a)* Mỗi chương trình nói gì về một liên kết dài quá 10 pm?

*(b)* $k_r$ nào mới thuộc về B?

*(c)* *Công thức, quả cầu, phổ.* Vẽ hai đường cong năng lượng. Vẽ các quả cầu của A và của B ở một khoảnh khắc mà mỗi liên kết có 5 kJ/mol. Rồi nói xem sóng của dao động kéo giãn CC sẽ bị dời thế nào trong B.

*(d)* Không chương trình nào in ra lời cảnh báo. Phép thử nhỏ nào đã có thể tìm ra lỗi này?
:::

::: exercise exr:spr-is-the-twist-needed {level=2 kind=context}
Một sinh viên viết: "Khi ethane hoặc butane xoay, các nguyên tử ở hai đầu đến gần nhau và đẩy nhau. Các cặp ở xa đã có lực đẩy này rồi. Vậy không cần số hạng xoắn, và tôi cho nó bằng không."

*(a)* Hãy dùng bảng của @ex:spr-read-terms. Bạn ấy sẽ tìm được chiều cao nào cho ngọn đồi của butane ở 120°?

*(b)* Còn cho ngọn đồi ở 0°? Vì sao ngọn đồi này ít bị ảnh hưởng hơn?

*(c)* Thay vào đó, bạn ấy có thể làm cho các cặp ở xa mạnh hơn không? Trong butane lỏng, điều gì khác sẽ thay đổi?

*(d)* Bạn sinh viên ấy đúng ở một điều. Điều nào?
:::

::: exercise exr:spr-read-the-methods {level=2 kind=context}
**Đọc đoạn phương pháp.** Đoạn này là do chúng tôi nghĩ ra, không nhóm nào đã viết nó.

> "Chúng tôi mô phỏng 500 phân tử của một chất lỏng bằng một trường lực thông dụng ở 300 K. Bước thời gian là 4 fs và lần chạy dài 1 ns. Các lực ở xa hơn 1 nm được bỏ qua. Khối lượng riêng là 0,7813 g/cm³. Nhờ lần chạy dài, giá trị này là chính xác tuyệt đối."

*(a)* Bạn cần những thông tin nào để làm lại công trình này? Tìm ít nhất năm thông tin còn thiếu.

*(b)* Điều gì phải đúng về các liên kết với nguyên tử hydrogen thì mới dùng được bước ấy?

*(c)* Bạn hỏi gì về câu nói đến 1 nm?

*(d)* Hãy sửa hai câu cuối.
:::

::: exercise exr:spr-error-of-a-long-run {level=3 kind=derivation}
Hãy dùng các đơn vị của @der:spr-second-order: bước là $h$, và một lần đung đưa mất $2\pi$.

*(a)* Với quy tắc đơn giản, mỗi bước nhân năng lượng với $1 + h^2$. Hãy chứng tỏ rằng sau thời gian $t$, năng lượng lớn lên theo thừa số $\mathrm{e}^{ht}$, nếu $h$ nhỏ.

*(b)* Vậy sai số của *một bước* đi theo $h^2$. Sai số của một lần chạy có độ dài cố định thì đi theo luỹ thừa nào? Hãy tìm nó trong @fig:spr-square.

*(c)* Bạn cho phép sai số 1 % sau mười lần đung đưa. Quy tắc đơn giản cần bao nhiêu bước cho mỗi lần đung đưa?

*(d)* Quy tắc tốt hơn cần bao nhiêu cho cùng 1 % ấy?

*(e)* Hai con số ấy thay đổi ra sao nếu bạn muốn một nghìn lần đung đưa?
:::

::: exercise exr:spr-seven-points {level=3 kind=data}
MMFF94 cho butane các năng lượng sau, tính từ dạng anti, do chúng tôi tự tính:

| $\varphi$ | 0° | 30° | 60° | 90° | 120° | 150° | 180° |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| kJ/mol | 21,80 | 12,80 | 3,52 | 8,22 | 16,56 | 8,22 | 0 |

*(a)* Tìm $V_1$, $V_2$ và $V_3$ từ các điểm ở 0°, 60° và 120°, như trong @ex:spr-butane-by-terms.

*(b)* Các chiều cao của bạn cho gì ở 30°, 90° và 150°?

*(c)* Một máy tính khớp cả bảy điểm và tìm được 5,73, −1,89 và 16,13. Hãy so các sai số của nó với của bạn: sai số lớn nhất, và căn của trung bình các bình phương.

*(d)* MMFF94 có những chiều cao riêng cho phép xoắn này, và chúng không phải là các con số ấy. Vì sao?
:::

::: exercise exr:spr-how-many-at-the-wall {level=3 kind=estimation}
Một quả cầu được tính là "sát vách" nếu nó cách một cái vách không quá 0,37 nm.

*(a)* Một cái hộp không có bản sao cần bao nhiêu quả cầu, để chỉ 1 % số quả nằm sát vách?

*(b)* Hãy xét một giọt tròn thay cho một cái hộp. Phần nào của các nguyên tử nằm ở bề mặt của một giọt có đường kính 10 nm, và của một giọt có đường kính 1 µm?

*(c)* Vậy với một giọt thật 10 nm thì dùng các bản sao là sai. Vì sao?

*(d)* Một cái hộp có bản sao và cạnh 1,7 nm không cho thấy được điều gì, dù không quả cầu nào cảm thấy một cái vách? Nêu hai điều.
:::

::: exercise exr:spr-time-runs-back {level=3 kind=derivation views=true}
Hãy dừng một lần chạy, quay ngược mọi vận tốc, rồi đi tiếp.

*(a)* Lấy một quả cầu và một bước của @eq:spr-verlet. Hãy chứng tỏ rằng một bước sau khi quay ngược đưa quả cầu về đúng chỗ cũ, với vận tốc cũ đã đổi chiều.

*(b)* Quy tắc đơn giản có làm được như thế không?

*(c)* Chúng tôi đã làm điều đó với cái hộp 108 quả cầu. Sau 0,5, 3, 5 và 10 ps, chúng tôi quay ngược các vận tốc và đi lui trong cùng khoảng thời gian. Các quả cầu lệch chỗ xuất phát $1{,}0\times10^{-15}$, $5{,}8\times10^{-14}$, $1{,}5\times10^{-12}$ và $3{,}4\times10^{-9}$ nm. Độ lệch đến từ đâu, nếu (a) là chính xác? Sau thời gian nào thì nó là 0,1 nm?

*(d)* *Cái cốc, quả cầu, quy tắc.* Bạn xem một đoạn phim về một giọt mực loang ra trong nước, chiếu ngược. Bạn biết ngay là nó sai. Với một đoạn phim về 108 quả cầu, bạn có biết không? Còn với quy tắc? Viết một câu cho mỗi thứ.
:::
