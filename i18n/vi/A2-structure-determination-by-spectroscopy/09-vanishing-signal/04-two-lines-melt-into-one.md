---
title: Hai vạch nhập thành một
source: content/A2-structure-determination-by-spectroscopy/09-vanishing-signal/04-two-lines-melt-into-one.md
source_hash: 3d10f714
translator: agent:vi-2026-12
reviewed_by: ""
---

## Cánh cửa quay {#sec:exh-door}

Hãy nhìn một cánh cửa quay có một cánh trắng và một cánh đen. Quay nó chậm, bạn thấy trắng, đen, trắng, đen. Quay nó nhanh, bạn thấy một cánh cửa xám. Không cánh nào màu xám cả. Mắt bạn cần một ít thời gian cho mỗi hình, và nếu các cánh đổi chỗ trong khoảng thời gian ấy, bạn nhận được trung bình.

::: figure fig:exh-door {fig=a2-09-turning-door width=1}
Một cánh cửa, hai lần chụp. Máy ảnh có thời gian chụp ngắn (bên trái) bắt được một cánh. Máy ảnh có thời gian chụp dài (bên phải) thấy một cái đĩa xám. Tốc độ của cánh cửa trong hai lần như nhau. Hình vẽ nhìn từ trên xuống.
:::

Có hai điều quyết định bạn thấy gì, chứ không phải một: cánh cửa quay nhanh đến đâu, và thời gian chụp của bạn dài bao nhiêu. Một proton ở hai chỗ là một cánh cửa như thế. Máy đo là chiếc máy ảnh. Thời gian chụp của nó là bao nhiêu?

Giả sử một proton đứng ở chỗ A, và tín hiệu của nó có tần số $\nu_\mathrm{A}$. Ở chỗ B, nó có $\nu_\mathrm{B}$. Hai tần số ấy khác nhau $\Delta\nu$ héc. Muốn phân biệt chúng, máy phải nghe được tín hiệu này vượt lên trước tín hiệu kia, và để làm vậy nó cần khoảng một phách, tức thời gian $1/\Delta\nu$. Với 50 Hz, đó là 20 ms. Nếu proton đổi chỗ nhiều lần trong một phách, không ai nói được nó có tần số nào.

*Khoảng cách của hai vạch quyết định thời gian chụp.* Hai vạch ở xa nhau là một máy ảnh nhanh. Hai vạch ở gần nhau là một máy ảnh chậm.

## Chậm, vừa, nhanh {#sec:exh-slow-middle-fast}

@fig:exh-five cho thấy máy tính tìm ra gì khi nó cho một proton nhảy giữa hai chỗ như nhau, ngày càng thường xuyên hơn.

::: figure fig:exh-five {fig=a2-09-slow-middle-fast width=1}
Hai chỗ, cách nhau 60 Hz, và một proton ở mỗi chỗ một nửa thời gian. Tốc độ nhảy tăng dần từ trên xuống dưới. Tính bằng các phương trình của Gutowsky và Holm cho những vạch rộng 1 Hz khi không có lần nhảy nào. Các đường cong được vẽ cao bằng nhau, nên chỉ so hình dạng của chúng.
:::

- *Chậm*, 5 lần mỗi giây: hai vạch sắc nét ở hai chỗ. Mỗi vạch rộng hơn trước.
- *Nhanh hơn*, 40 lần mỗi giây: các vạch rộng ra và nghiêng về phía nhau.
- *Điểm nhập vạch*, 133 lần mỗi giây: thung lũng giữa hai vạch đã mất. Còn một ngọn đồi phẳng.
- *Nhanh*, 1000 lần mỗi giây: một vạch ở giữa, vẫn còn rộng.
- *Nhanh hơn nữa*, 20 000 lần mỗi giây: một vạch sắc nét ở giữa, tại một chỗ mà không proton nào từng đứng.

::: definition def:exh-coalescence (Sự nhập vạch) {lean="none: định nghĩa, không có gì để chứng minh"}
Hai tín hiệu có **sự nhập vạch** khi chỗ của chúng được trao đổi vừa đủ nhanh để thung lũng ở giữa mất đi và chỉ còn một ngọn đồi. Nhiệt độ mà ở đó điều này xảy ra là nhiệt độ nhập vạch.
:::

Trong sách này, chúng tôi cũng nói gọn rằng hai vạch *nhập lại*. Trong bản web, bạn tự chỉnh được tốc độ.

::: figure fig:exh-slider {fig=a2-09-rate-slider interactive=exh-rate-slider width=1}
Bạn chọn tốc độ và khoảng cách của hai vạch. Hình cho thấy tín hiệu, còn các con số cho biết proton nhảy thường xuyên đến đâu, ở lại bao lâu, và bạn được gì khi chia tốc độ cho khoảng cách. Trước hết hãy đoán: hai vạch cách nhau 120 Hz nhập lại ở tốc độ nào? Rồi tìm điểm nhập vạch của những cặp khác, và so con số cuối cùng.
:::

Với hai chỗ có phần bằng nhau, có một quy tắc cho tốc độ tại điểm nhập vạch.

::: law law:exh-melting-rate (Tốc độ tại điểm nhập vạch) {lean="none: tính chất của một dạng vạch, được chứng minh trong tập P15"}
Hai tín hiệu bằng nhau, không có tương tác với nhau, cách nhau $\Delta\nu$ héc, nhập lại khi hằng số tốc độ của sự trao đổi là
$$ k_\mathrm{c} = \frac{\pi\,\Delta\nu}{\sqrt{2}} \approx \qty{2.22}{}\,\Delta\nu. $$ {#eq:exh-melting-rate}
Ở đây $k$ là tốc độ rời khỏi một chỗ, và các vạch phải hẹp so với $\Delta\nu$.
:::

Gutowsky và Holm viết ra điều này năm 1956, trong một bài báo về chính phân tử mà bạn đã được hỏi trước khi vào chương [@gutowsky1956]. Phần chứng minh thuộc về tập P15. @fig:exh-five cho bạn thử quy tắc: ở 133 lần mỗi giây không còn thung lũng, và $2{,}22 \times 60 = 133$.

::: example ex:exh-melting (Từ một khoảng cách đến một thời gian)
Khi lạnh, hai vạch cách nhau 60 Hz. Trong ống ấm, chúng vừa trở thành một ngọn đồi. Một proton ở lại một chỗ bao lâu?

*Tốc độ.* $k_\mathrm{c} = \pi \times 60 / \sqrt{2} = \qty{133}{1/s}$.

*Thời gian.* $1/133 = \qty{7.5}{ms}$, tính trung bình.

*Có hợp lí không?* Một phách của 60 Hz dài 17 ms. Một proton ở lại khoảng nửa phách thì nằm giữa "chậm" và "nhanh". Có.
:::

## Một phân tử, hai vạch {#sec:exh-one-molecule-two-lines}

Bây giờ đến dự đoán của bạn. Trong *N*,*N*-dimethylmethanamide, cả hai nhóm $\ce{CH3}$ ngồi trên một nguyên tử nitơ. Nếu liên kết giữa C và N là một liên kết đơn bình thường, nó sẽ quay như mọi liên kết đơn, khoảng vài tỉ lần trong một giây. Hai nhóm sẽ đổi chỗ liên tục, và bạn sẽ thấy một vạch.

Bạn thấy hai (@fig:exh-dmf-two-lines).

::: figure fig:exh-dmf-two-lines {fig=a2-09-dmf-two-lines width=1}
*N*,*N*-dimethylmethanamide trong benzene ở 25 °C. Hai nhóm $\ce{CH3}$ đứng ở 2,38 và 1,88. Hydrogen của H-C=O đứng ở 7,66, bên trái dung môi. Bản ghi không giải thích vạch nhỏ ở 1,19. Số đo: bản ghi 709 của BMRB, với tên *N*,*N*-dimethylformamide, do Francisca Jofre, Mark Anderson, John Markley và Ravi Rapolu làm, 500 MHz [@bmrb2026].
:::

Tờ phổ là số liệu, còn các chất lỏng ở lại trong phòng thí nghiệm. *N*,*N*-dimethylmethanamide cháy được, có hại khi dính vào da và khi hít phải, và có thể gây hại cho thai nhi [@pubchem2026]. Benzene gây ung thư máu [@ncibenzene2024]. Chỉ những người đã được đào tạo mới làm việc với chúng, trong tủ hút.

Vậy liên kết giữa C và N không quay tự do. Vì sao? Hãy vẽ phân tử theo cách thứ hai (@fig:exh-partial). Cặp electron tự do của nguyên tử nitơ đi vào liên kết với carbon, và một cặp electron của C=O đi sang nguyên tử oxygen. Không hình nào trong hai hình là phân tử thật. Phân tử là một thứ duy nhất ở giữa hai hình, và liên kết C-N của nó có một phần là liên kết đôi. Liên kết đôi thì không quay.

::: figure fig:exh-partial {fig=a2-09-partial-double-bond width=1}
Hai hình vẽ của phân tử. Trong hình bên phải, liên kết giữa C và N là liên kết đôi. Một nhóm $\ce{CH3}$ đứng về phía nguyên tử oxygen, nhóm kia đứng về phía nguyên tử hydrogen.
:::

Điều này cũng trả lời một câu hỏi mà có lẽ bạn đã thấy trong đầu. Tại sao hai nhóm lại có chỗ khác nhau? Chúng ngồi trên cùng một nguyên tử mà! Đúng, nhưng một nhóm nhìn sang nguyên tử oxygen, còn nhóm kia nhìn sang một nguyên tử hydrogen. Khi liên kết chưa quay, đó là hai ngôi nhà khác nhau.

Một liên kết chỉ có một phần là liên kết đôi rốt cuộc cũng quay, nếu bạn cho nó đủ năng lượng. Trong một ống ấm hơn, phân tử vượt ngọn đồi thường xuyên hơn. Các vạch rộng ra, và ở một nhiệt độ nào đó chúng nhập lại.

::: figure fig:exh-dmf-turns {fig=a2-09-dmf-turns interactive=exh-dmf-turns width=1}
Liên kết giữa C và N quay, và hai nhóm $\ce{CH3}$ đổi chỗ. Trong bản web, bạn tự quay nó và theo dõi năng lượng. Ở 90 độ, cặp electron tự do không có láng giềng nào giúp, và đó là đỉnh đồi. Đường cong là một mô hình đơn giản với chiều cao 88 kJ/mol.
:::

## Chiều cao của ngọn đồi {#sec:exh-height}

Mordecai Rabinovitz và Alexander Pines đã đo điều này rất cẩn thận năm 1969 [@rabinovitz1969]. Họ làm ấm chất lỏng nguyên chất trong một máy 60 MHz và so mỗi tờ phổ với các đường cong tính được, như những đường của @fig:exh-five. Đây là vài hằng số tốc độ của họ cho sự trao đổi.

| Nhiệt độ, °C | $k$, 1/s |
| --- | --- |
| 80 | 0,94 |
| 90 | 2,32 |
| 103 | 5,23 |
| 111 | 9,61 |
| 119 (hai vạch nhập lại) | 15,61 |
| 128 | 29,20 |

Table: Sự trao đổi của hai nhóm methyl trong *N*,*N*-dimethylmethanamide lỏng. Sáu trong mười hai giá trị của bài báo. Bài báo tìm $k$ và khoảng cách của hai vạch cùng một lúc, từ toàn bộ đường cong [@rabinovitz1969]. {#tbl:exh-dmf-rates}

Một hằng số tốc độ và một nhiệt độ là đủ để có chiều cao của một ngọn đồi. Tập P4 cho hệ thức ấy trong @eq:pas-height. Chúng tôi nhắc lại nó ở đây:

$$ \Delta G^\ddagger = RT\ln\frac{k_\mathrm{B}T}{h\,k}. $$ {#eq:exh-hill}

Ngọn đồi càng cao thì $k$ càng nhỏ. Thừa số $k_\mathrm{B}T/h$ là số lần thử trong một giây, khoảng $10^{13}$.

::: example ex:exh-hill (Một ngọn đồi từ hai nhóm methyl)
Hai vạch của *N*,*N*-dimethylmethanamide nhập lại ở 119 °C. Bài báo cho khoảng cách của chúng ở 92 °C là 9,4 Hz, và ở 112,5 °C là 8,6 Hz. Khoảng cách ấy co lại một chút khi nhiệt độ lên, nên chúng tôi lấy 8,5 Hz cho 119 °C. Ngọn đồi cao bao nhiêu?

*Tốc độ.* Từ @eq:exh-melting-rate, $k_\mathrm{c} = 2{,}22 \times 8{,}5 = \qty{18.9}{1/s}$.

*Số lần thử.* $T = \qty{392.15}{K}$, nên
$$ \frac{k_\mathrm{B}T}{h} = \frac{\qty{1.3806e-23}{J/K} \times \qty{392.15}{K}}{\qty{6.6261e-34}{J.s}} = \qty{8.17e12}{1/s}. $$

*Ngọn đồi.* $\ln(8{,}17\times10^{12}/18{,}9) = 26{,}79$, và $RT = 8{,}314 \times 392{,}15 = \qty{3260}{J/mol}$. Vậy
$$ \Delta G^\ddagger = \qty{3.260}{} \times \qty{26.79}{} = \qty{87.3}{kJ/mol}. $$

*So sánh.* Toàn bộ đường cong cho 15,61 mỗi giây trong @tbl:exh-dmf-rates, và với tốc độ này ngọn đồi là $3{,}260 \times 26{,}98 = \qty{88.0}{kJ/mol}$. Quy tắc đã cho tốc độ cao hơn một phần năm, mà ngọn đồi chỉ thay đổi chưa đến 1 kJ/mol.

*Vì sao quy tắc lệch?* Nó đòi các vạch hẹp và không có tương tác. Ở đây hydrogen của H-C=O tách mỗi vạch ra một chút, 0,5 và 0,75 Hz. Phép tính của chúng tôi có kể các tương tác ấy cho 17 đến 18 mỗi giây. Vậy đó là một phần của câu trả lời, và phần còn lại vẫn để ngỏ. Một cái đỉnh gần như phẳng thì mắt cũng thấy là phẳng.

*Có hợp lí không?* Bài báo có 21,0 kcal/mol ở 128 °C, tức 87,9 kJ/mol. Một liên kết đơn bình thường, như trong ethane, có ngọn đồi khoảng 12 kJ/mol. Một liên kết đôi C=C trọn vẹn có hơn 250. Liên kết C-N của phân tử này nằm ở giữa.
:::

Hãy nhìn xem thí nghiệm này *không* cần gì. Không ai dùng đồng hồ, và không chất nào bị dùng hết. Trong mỗi giây, số phân tử quay theo chiều này bằng số phân tử quay theo chiều kia. Các nhà hoá học chỉ làm ấm một cái ống và xem lúc nào hai vạch thành một.

Con số ấy chắc đến đâu? Một phần của câu trả lời là tin vui. Tốc độ đứng trong một logarit. Nếu $k$ của bạn sai gấp hai lần, ngọn đồi chỉ thay đổi $RT\ln 2 = 2{,}3$ kJ/mol. Nhiệt độ thì đáng kể hơn: đo thừa 10 độ cho một ngọn đồi cao hơn 2,3 kJ/mol. Nhưng những ngọn đồi lấy từ cả *một dãy* nhiệt độ thì khó hơn. Năm 1956, Gutowsky và Holm lấy độ dốc của đường thẳng Arrhenius và tìm được $7 \pm 3$ kcal/mol cho phân tử này [@gutowsky1956]. Với máy tốt hơn, Rabinovitz và Pines tìm được $20{,}5 \pm 0{,}2$. Con số đầu nhỏ hơn ba lần, dù nó đi kèm một khoảng sai số thành thật. Độ dốc tuỳ vào việc bạn đọc các vạch mới nhập một nửa tốt đến đâu, còn một điểm duy nhất ở nhiệt độ nhập vạch thì không. Hãy đặt điểm nhập vạch của năm 1956 vào hai phương trình của chúng ta, và bạn được 86 kJ/mol; chính bài báo cho khoảng 22 kcal/mol, tức 92 kJ/mol, cho năng lượng Gibbs. Cả hai đều gần giá trị ngày nay. Câu hỏi đơn giản "lúc nào hai vạch thành một?" đã có một câu trả lời tốt ngay từ ngày đầu.

## Nam châm mạnh hơn là máy ảnh nhanh hơn {#sec:exh-bigger-magnet}

Thời gian chụp tuỳ vào $\Delta\nu$ tính bằng *héc*. Tính bằng ppm, khoảng cách của hai tín hiệu luôn như nhau. Tính bằng héc, nó lớn lên theo nam châm, như bạn đã biết từ Chương 7.

::: example ex:exh-bigger-magnet (Cùng một ống trong hai nam châm)
Hai tín hiệu cách nhau 1,00 ppm. Chúng nhập lại ở tốc độ nào tại 100 MHz, và ở tốc độ nào tại 400 MHz?

*Ở 100 MHz*, $\Delta\nu = \qty{100}{Hz}$, và $k_\mathrm{c} = 2{,}22 \times 100 = \qty{222}{1/s}$.

*Ở 400 MHz*, $\Delta\nu = \qty{400}{Hz}$, và $k_\mathrm{c} = \qty{889}{1/s}$.

*Đọc kết quả.* Giả sử ống có nhiệt độ mà ở đó $k$ là 500 mỗi giây. Nam châm nhỏ cho thấy một ngọn đồi. Nam châm lớn cho thấy hai. Các phân tử vẫn như nhau.

*Còn hai nhóm methyl kia?* Trong bản ghi 709, chúng cách nhau $0{,}497 \times 499{,}84 = \qty{248}{Hz}$. Chúng sẽ nhập lại ở 552 mỗi giây. Với một ngọn đồi 88 kJ/mol, điều đó xảy ra gần 175 °C, cao hơn nhiều so với điểm sôi của chất lỏng. Trong một ống kín, áp suất sẽ tăng lên, vì vậy đây là một phép tính, và không ai làm điều đó.
:::

Vậy không ai nói được "hai vạch này nhập lại ở 119 °C" mà không nêu tên nam châm. Ngọn đồi là tính chất của phân tử. Nhiệt độ nhập vạch thuộc về phân tử *và* máy đo.

## Một vòng dường như chỉ có một loại hydrogen {#sec:exh-ring-flip}

Cyclohexane có hai loại hydrogen: sáu hydrogen đứng thẳng và sáu hydrogen chỉ ra phía ngoài. Bạn đã thấy chúng trong O1. Thế mà tờ phổ của cyclohexane ở Chương 7 chỉ có một vạch sắc nét ở 1,43. Chiếc ghế đã nói dối bạn sao?

Vòng tự lật, và mỗi lần lật biến các hydrogen đứng thẳng thành hydrogen chỉ ra ngoài. Ngọn đồi cao 43 kJ/mol (@sec:trn-way-of-the-flip). Ở 25 °C, dùng @eq:exh-hill theo chiều ngược lại, ta được $k = \qty{1.8e5}{1/s}$. Hai loại cách nhau khoảng nửa ppm, tức 29 Hz ở 60 MHz. Chúng nhập lại ở 64 mỗi giây. Vòng nhanh gấp ba nghìn lần mức máy ảnh theo kịp.

::: figure fig:exh-chair {fig=a2-09-chair-flip-lines width=1}
Tốc độ lật của cyclohexane theo nhiệt độ, với một ngọn đồi 43 kJ/mol. Đường gạch đứt là tốc độ mà ở đó hai vạch cách nhau 29 Hz nhập lại. Phía trên nó ta thấy một vạch, phía dưới nó thấy hai. Số tính; nửa ppm là một giá trị làm tròn.
:::

Trong một ống lạnh hơn, các lần lật trở nên hiếm. @fig:exh-chair nói rằng ở khoảng $-66$ °C, vạch ấy tách làm hai. Hai loại có tương tác với nhau, và điều này dời điểm ấy đi vài độ. Những chiếc ghế lúc nào cũng có ở đó. Cái lạnh chỉ làm chúng đứng yên đủ lâu.

::: check chk:exh-rate
@fig:exh-check-rate cho thấy bốn tờ phổ của một chất ở bốn nhiệt độ. Trong ống lạnh nhất, hai vạch cách nhau 40 Hz.

1. Xếp các tờ theo thứ tự từ lạnh đến ấm.
2. Ở tờ nào $k$ vào khoảng 89 mỗi giây? Làm sao bạn biết?
3. Trong những tờ nào bạn còn nói được có bao nhiêu chỗ?
4. Có người đo chính các ống ấy trong một nam châm mạnh gấp năm lần. Tờ nào thay đổi nhiều nhất?
:::

::: figure fig:exh-check-rate {fig=a2-09-check-rate width=1}
Cho @chk:exh-rate. Các tờ từ A đến D của một chất ở bốn nhiệt độ. Tính riêng cho trang này.
:::
