---
title: Một nửa nằm bên dưới bạn
source: content/E2-environmental-chemistry/03-the-air-we-have/02-half-of-it-is-below-you.md
source_hash: 1fd73996
translator: agent:vi-2026-12
reviewed_by: ""
---

## Một chồng những lát {#sec:atm-slices}

Không khí kết thúc ở đâu?

Hãy hỏi áp suất giảm ra sao, và bạn sẽ thấy câu hỏi trên không có câu trả lời hay. Hãy lấy một chồng mười chiếc chăn bông nặng. Chiếc dưới cùng đỡ chín chiếc kia, và bị ép dẹp. Chiếc trên cùng không đỡ gì, và nó dày và xốp. Không khí là một chồng như thế. Phần ở dưới đỡ tất cả phần ở trên, nên bị ép lại. Một lít không khí ở mực nước biển có nhiều phân tử hơn một lít không khí trên núi.

Hãy cắt cột thành những lát, mỗi lát dày một kilômét (@fig:atm-slices). Khi bạn lên cao thêm một lát, tải nhẹ đi bao nhiêu? Đúng bằng trọng lượng của lát ấy. Và một lát nặng bao nhiêu? Điều đó tuỳ nó bị ép đến đâu, tức là tuỳ tải ở bên trên. *Lát chịu tải gấp đôi thì có khối lượng gấp đôi.* Vậy mỗi lát lấy đi cùng một *phần* của áp suất. Với nhiệt độ trung bình của vùng không khí thấp, phần ấy là khoảng 13 phần trăm cho một kilômét.

::: figure fig:atm-slices {fig=e2-03-thin-layers width=1}
Cột không khí trong những lát một kilômét. Lát càng đặc thì màu càng đậm, và con số trên mỗi ranh giới là áp suất ở đó, tính với mức mất 1/7,5 cho mỗi lát. Mỗi lát đỡ tất cả các lát ở trên nó.
:::

Bây giờ hãy lên từng bước. Bắt đầu với 1000 hPa. Mỗi bước để lại 86,7 phần trăm của những gì đã có.

| Độ cao, km | Áp suất, hPa, từng bước một | Mất trong kilômét kế tiếp |
| ---: | ---: | ---: |
| 0 | 1000 | 133 |
| 1 | 867 | 116 |
| 2 | 751 | 100 |
| 3 | 651 | 87 |
| 4 | 564 | 75 |
| 5 | 489 | 65 |

Kilômét đầu lấy đi 133 hPa, còn kilômét thứ sáu chỉ lấy đi một nửa số ấy. Áp suất không bao giờ xuống đến 0, vì một phần của một thứ thì luôn ít hơn cả thứ ấy. Vì thế không khí không có mép trên. Nó loãng dần, loãng dần, và đến một chỗ nào đó thì bạn thôi đếm.

Bạn đã biết loại bảng này. Đó là sự giảm theo bậc nhất, với độ cao ở chỗ của thời gian (@sec:wdg-same-door).

## Độ cao đặc trưng {#sec:atm-scale-height}

Con số 13 phần trăm từ đâu ra? Hơn nữa, một lát dày cả kilômét là quá dày. Nó lấy phần của mình từ áp suất ở mặt dưới, mà lên cao hơn trong lát thì có ít hơn để lấy. Vì thế các số trong bảng hơi nhỏ quá. Hãy lấy những lát mỏng dần, mỏng dần, và dùng định luật khí lí tưởng.

::: derivation der:atm-barometer (Từ những lát mỏng đến định luật) {lean="none: những lát mỏng và định luật của chất khí, các bước nằm trong bài"}
1. Một lát có bề dày $\Delta z$ và khối lượng riêng $\rho$ thì có khối lượng $\rho\,\Delta z$ trên mỗi mét vuông. Vậy áp suất bên trên lát thấp hơn áp suất bên dưới một lượng $\rho g\,\Delta z$.
2. Định luật khí lí tưởng cho khối lượng riêng. Một mol có khối lượng $M$ và thể tích $RT/p$, nên $\rho = pM/(RT)$.
3. Thay vào. Áp suất thay đổi một lượng
$$ \Delta p = -p\,\frac{Mg}{RT}\,\Delta z = -p\,\frac{\Delta z}{H}, \qquad\text{với}\quad H = \frac{RT}{Mg}. $$ {#eq:atm-slice}
4. Nếu nhiệt độ như nhau ở mọi độ cao thì $H$ là một con số cố định. Khi đó mỗi lát mỏng lấy đi cùng một phần $\Delta z/H$, và áp suất giảm theo $\mathrm{e}^{-z/H}$.
:::

::: law law:atm-barometer (Định luật khí áp) {evidence=lab:atm-stairs lean="none: định luật này dựa vào định luật của chất khí, một định luật của tự nhiên; đường đi tới nó là @der:atm-barometer"}
Trong không khí yên, có cùng một nhiệt độ $T$ ở mọi độ cao, áp suất ở độ cao $z$ là
$$ p = p_0\,\mathrm{e}^{-z/H}, \qquad H = \frac{RT}{Mg}. $$ {#eq:atm-barometer}
Ở đây $p_0$ là áp suất ở mặt đất và $M$ là khối lượng mol trung bình của không khí, 0,02897 kg/mol.
:::

::: definition def:atm-scale-height (Độ cao đặc trưng) {lean="none: một định nghĩa"}
**Độ cao đặc trưng** $H$ là đoạn đường đi lên mà trên đó áp suất giảm còn $1/\mathrm{e}$, tức là 37 phần trăm.
:::

Hãy đọc phân số $H = RT/(Mg)$ thật chậm, vì nó kể một câu chuyện. Trên vạch là $RT$, chuyển động của các phân tử, thứ làm chúng tản ra. Dưới vạch là $Mg$, trọng lượng của một mol, thứ kéo chúng xuống. Không khí ấm vươn lên cao hơn. Chất khí nặng ở thấp hơn. Còn nếu các phân tử không chuyển động chút nào thì $H$ sẽ bằng 0, và toàn bộ không khí sẽ nằm trên mặt đất thành một lớp vỏ đông cứng.

::: example ex:atm-scale-height (Không khí cao bao nhiêu?)
$H$ của không khí ta là bao nhiêu, và bao nhiêu phần không khí nằm dưới một ngọn núi hay một chiếc máy bay?

Trước hết hãy đoán: máy bay bay ở độ cao mười kilômét, và người ngồi trong cần một khoang có áp suất. Vậy ở mười kilômét phần lớn không khí phải đã hết, và $H$ nhỏ hơn mười.

Phép tính: ở mặt đất, với 288 K,
$$ H = \frac{\qty{8.314}{} \times 288}{\qty{0.02897}{} \times \qty{9.81}{}} = 8430\ \text{m}. $$
Lên cao mười kilômét thì còn khoảng 223 K. Khoảng giữa của hai số là 255 K, và với nó $H = 7{,}5$ km. Ta dùng số này cho cả vùng không khí thấp.

Một nửa còn lại ở chỗ $\mathrm{e}^{-z/H} = \tfrac12$, tức ở $z = 0{,}693 \times 7{,}5 = 5{,}2$ km. Ở mười kilômét còn lại $\mathrm{e}^{-10/7{,}5} = 0{,}26$.

*Điều này có nghĩa là:* một nửa toàn bộ không khí nằm dưới 5,2 km. Trên máy bay ở độ cao mười kilômét, bạn có ba phần tư không khí dưới chân. Nếu đi bộ thẳng lên trời được thì sau một hai giờ bạn đã ở giữa không khí.
:::

::: figure fig:atm-pressure-height {fig=e2-03-pressure-with-height width=1}
Áp suất theo độ cao. Đường cong là @eq:atm-barometer với $H = 7{,}5$ km, tính ra. Các dấu chữ thập nhỏ là khí quyển chuẩn, một mô hình cho ngày trung bình trong đó không khí lạnh dần khi lên cao [@noaa1976]. Cho đến 12 km, hai bên lệch nhau nhiều nhất là 6 phần trăm.
:::

*Đúng đến mức nào?* Định luật có một nhiệt độ, còn không khí thật có nhiều. Khí quyển chuẩn tính cả việc lạnh dần, và đặt mức một nửa ở 5,5 km chứ không phải 5,2 (@fig:atm-pressure-height). Ngày 30 tháng 6 năm 2026, một quả bóng thám không bay lên ở Hilo thuộc Hawaii, nơi không khí ấm. Nó gặp mức một nửa áp suất mặt đất ở 5,8 km [@igra2026]. Vậy ở đó định luật với một con số duy nhất đúng trong khoảng mười phần trăm, mà bạn lại tính nhẩm được.

::: figure fig:atm-half-and-half {fig=e2-03-half-and-half width=1}
Một trăm phân tử ở chỗ của chúng theo độ cao. Năm mươi ở dưới 5,2 km, và năm mươi ở trên đó, tản ra trong một khoảng rộng hơn nhiều. Các độ cao được rút ngẫu nhiên theo định luật khí áp với $H = 7{,}5$ km. Tính ra.
:::

## Leo lên {#sec:atm-climb}

Trở lại cầu thang. Bạn còn giữ dự đoán của mình chứ?

::: example ex:atm-stairs (Mười tầng với một chiếc điện thoại)
Mỗi tầng cao 3 m, và không khí ở 15 °C. Qua mười tầng, áp suất giảm bao nhiêu?

Trước hết hãy đoán: 30 m là một phần nhỏ của 8,4 km, giữa một phần ba trăm và một phần hai trăm. Vậy mức giảm phải là vài phần nghìn của 1013 hPa, tức là vài hPa.

Phép tính: trên mỗi mét vuông, một mét không khí này nặng $p/H = 101\,325/8430 = 12{,}0$ Pa. Một tầng là 36 Pa. Mười tầng là 360 Pa, hay 3,6 hPa.

*Điều này có nghĩa là:* câu trả lời ở giữa, 4 hPa, là câu đúng. Một đợt áp thấp đi qua làm áp suất thay đổi gấp năm lần như thế. Vậy điện thoại có thể cho bạn biết bạn ở tầng mấy, nếu nó so với tầng trệt trong cùng khoảng mười lăm phút.
:::

Còn trên đỉnh một ngọn núi cao thì sao? Phần cho mỗi mét gần như vẫn thế, nhưng đó là phần của một thứ ít hơn. Ở 5,5 km áp suất là 505 hPa và không khí ở 252 K, nên $H = 7{,}4$ km. Một mét lấy đi 6,8 Pa, và mười tầng lấy đi 2,1 hPa. Ngôi nhà trên ấy có cầu thang y như vậy, mà thay đổi chỉ hơn một nửa một chút.

Ở @fig:atm-climb bạn có thể tự đặt độ cao và nhiệt độ. Trước hết hãy thử điều này: lên 5 km, rồi làm không khí ấm lên. Áp suất trên ấy tăng hay giảm? Nhiều người nghĩ là giảm.

::: figure fig:atm-climb {fig=e2-03-climb width=1 interactive=climb-the-air}
Hãy đặt một độ cao và một nhiệt độ, rồi đọc áp suất. Hình lúc đứng yên cho thấy hai cột ở 220 K và 300 K, với cùng một khối lượng trong mỗi cột. Trong không khí ấm các phân tử vươn lên cao hơn, nên có nhiều phân tử ở trên bạn hơn. Tính bằng @eq:atm-barometer.
:::

::: check chk:atm-mountain
Hãy dùng @fig:atm-check-mountain. Hình vẽ định luật với $H = 7{,}5$ km và 1000 hPa ở mặt đất.

1. Trên một ngọn núi, áp kế chỉ 450 hPa. Núi cao bao nhiêu?
2. Ở độ cao nào thì còn một nửa số ấy, 225 hPa? Chỗ này cách đáp số thứ nhất bao xa?
3. Trên ấy bạn hít một hơi thật sâu. So với một hơi thở ở mực nước biển, bạn nhận được bao nhiêu phân tử? (Nhiệt độ gần như nhau.)
:::

::: figure fig:atm-check-mountain {fig=e2-03-check-mountain width=1}
Dùng cho @chk:atm-mountain. Áp suất theo độ cao, tính với $H = 7{,}5$ km. Các đường kẻ của giấy cách nhau 1 km và 50 hPa.
:::
