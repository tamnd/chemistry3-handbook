---
title: Âm mười tám độ
source: content/E2-environmental-chemistry/06-greenhouse-gases/01-minus-eighteen.md
source_hash: 598244cc
translator: agent:vi-2026-12
reviewed_by: ""
---

## Đĩa tròn hứng, quả cầu gửi đi {#sec:ghg-bare}

Không có gì chạm vào Trái Đất. Quanh nó là khoảng không trống rỗng, và qua khoảng không trống rỗng, nhiệt không truyền được như từ bếp sang nồi. Chỉ có một lối vào và một lối ra, và đó là ánh sáng.

Ánh sáng đi vào đến từ Mặt Trời. Các vệ tinh đo nó ở phía trên không khí: qua mỗi mét vuông quay mặt về phía Mặt Trời có 1361 W [@nasaearth2024]. Bằng một chiếc bếp điện đang đỏ trên mỗi mét vuông. Con số này gọi là *hằng số Mặt Trời*, và ta viết là $S_0$.

Nhưng Trái Đất không phải một tấm phẳng quay mặt về phía Mặt Trời. Nó là một quả cầu đang quay. Hãy nhìn cái bóng mà nó sẽ in lên một bức tường ở phía sau: một chiếc đĩa tròn. Ánh sáng lọt qua chiếc đĩa ấy bao nhiêu thì rơi xuống Trái Đất bấy nhiêu, không hơn. Và ánh sáng ấy trải ra trên lớp vỏ của cả một quả cầu. Quả cầu có diện tích gấp bốn lần chiếc đĩa của nó, $4\pi R^2$ so với $\pi R^2$. Vì vậy, trung bình trên ngày và đêm, vùng cực và vùng nhiệt đới, chỉ còn một phần tư: 340 W cho mỗi mét vuông mặt đất (@fig:ghg-quarter).

::: figure fig:ghg-quarter {fig=e2-06-quarter-of-the-sun width=1}
Trái Đất hứng ánh sáng của một chiếc đĩa, và gửi ánh sáng của chính nó đi từ cả một quả cầu. Quả cầu có diện tích gấp bốn lần. Ba con số là số oát trên mỗi mét vuông: lượng đi qua chiếc đĩa, lượng ấy khi trải trên quả cầu, và phần còn lại khi 29 phần trăm quay trở ra. Hình vẽ không theo tỉ lệ.
:::

Trái Đất không giữ lại tất cả. Mây, tuyết, cát và không khí hắt thẳng một phần trở lại, như bạn thấy trên mọi bức ảnh Trái Đất chụp từ vũ trụ. Phần này gọi là *albedo*, và ta viết là $a$. Với Trái Đất, người ta đo được 0,294 [@nasaearth2024]. Vậy Trái Đất nhận vào

$$ \frac{S_0(1 - a)}{4} = \frac{1361 \times \qty{0.706}{}}{4} = 240\ \mathrm{W/m^2}. $$

Giờ đến lối ra. Vật ấm nào cũng phát ra ánh sáng. Bạn nhìn thấy điều đó khi sắt nóng đỏ. Bạn không nhìn thấy khi vật chỉ ấm như bạn, vì khi ấy ánh sáng là hồng ngoại. Một vật đen với thứ ánh sáng này phát ra $\sigma T^4$ oát từ mỗi mét vuông. Ở đây $T$ là nhiệt độ tính bằng kelvin, và $\sigma$ là $5{,}67\times 10^{-8}\ \mathrm{W\,m^{-2}\,K^{-4}}$. Đó là định luật Stefan và Boltzmann. Hãy để ý luỹ thừa bậc bốn. Ấm hơn một chút là nhiều ánh sáng hơn hẳn: $T$ tăng 1 phần trăm thì số oát tăng 4 phần trăm.

::: law law:ghg-balance (Cân bằng của một hành tinh) {evidence=lab:ghg-ice-and-forcing lean="none: bảo toàn năng lượng, phát biểu cho một hành tinh không ấm lên cũng không lạnh đi"}
Khi một hành tinh không ấm lên cũng không lạnh đi, nó gửi ra bao nhiêu thì nhận vào bấy nhiêu:
$$ \frac{S_0(1 - a)}{4} = \sigma T^4 . $$ {#eq:ghg-balance}
$S_0$ là ánh sáng Mặt Trời qua một mét vuông quay mặt về phía nó, và $a$ là phần bị hắt trở lại. $T$ là nhiệt độ của *ánh sáng rời hành tinh*.
:::

Đây lại là cái bồn của Chương 1 (@law:wdg-store). Lượng chứa là nhiệt của Trái Đất. Khi vào nhiều hơn ra, Trái Đất ấm lên. Rồi nó gửi ra nhiều hơn, cho đến khi hai bên lại bằng nhau. Một hành tinh như thế ở *trạng thái dừng*. Nó giữ nguyên vì vào bao nhiêu thì ra bấy nhiêu. Không phải là chẳng có gì xảy ra, và đó cũng không phải cân bằng theo nghĩa của hoá học.

::: example ex:ghg-bare-ball (Một quả cầu trần trụi lạnh đến đâu?)
@eq:ghg-balance cho Trái Đất nhiệt độ nào? Và mặt đất phát ra bao nhiêu, ở nhiệt độ trung bình đo được là 288 K?

Trước hết hãy đoán: Mặt Trời sưởi ấm ta, vậy có lẽ như một ngày xuân mát, 10 °C?

Phép tính. Trái Đất nhận vào 240 W/m². Vậy
$$ T = \left(\frac{\qty{240.2}{}}{\qty{5.67e-8}{}}\right)^{1/4} = 255\ \mathrm{K}, $$
tức là −18 °C. Mặt đất ở 288 K phát ra $5{,}67\times 10^{-8} \times 288^4 = 390$ W/m².

*Điều này có nghĩa là:* một quả cầu trần trụi ở chỗ của ta sẽ lạnh như ngăn đá tủ lạnh. Trung bình của mặt đất thật là +15 °C, cao hơn 33 độ. Và mặt đất phát ra nhiều hơn lượng Trái Đất nhận vào 150 W/m². Trái Đất không lạnh đi, vậy 150 oát này không thể thoát ra được.
:::

::: figure fig:ghg-two-temperatures {fig=e2-06-two-temperatures width=1}
Hai nhiệt độ của cùng một hành tinh. Một quả cầu đen gửi ra đúng lượng mà Trái Đất nhận vào thì có 255 K. Trung bình ở mặt đất đo được là 288 K. Con số thứ nhất tính từ hai con số đo được, hằng số Mặt Trời và albedo [@nasaearth2024].
:::

Hai lời nói thêm cho thẳng thắn. Thứ nhất, quả cầu trần trụi trong phép tính này vẫn có mây của ta, vì ta đã lấy 0,294. Một Trái Đất không có không khí thì không có mây, và sẽ tối hơn. Với albedo 0,15, một con số chúng tôi tự nghĩ ra, nó nhận vào 289 W/m² và có 267 K. Vẫn là dưới điểm đông đặc. Thứ hai, một trung bình trên cả Trái Đất che đi nhiều điều. Một quả cầu không quay, có một mặt nóng và một mặt lạnh, thì có trung bình khác. Con số 33 độ là một số tròn tốt cho độ lớn của hiệu ứng, chứ không phải một định luật.

## Chất khí làm được điều mà kính không làm {#sec:ghg-name}

150 oát kia ở đâu? Ánh sáng của mặt đất không đi thẳng ra vũ trụ. Các chất khí trong không khí hấp thụ một phần lớn. Chúng làm ấm không khí xung quanh, và không khí phát ra ánh sáng của chính nó, lên trên và *xuống dưới*. Vậy mặt đất nhận ánh sáng từ Mặt Trời và ánh sáng từ không khí, và có cả hai thì nó ấm hơn khi chỉ có một.

::: definition def:ghg-greenhouse-effect (Hiệu ứng nhà kính) {lean="none: tên của một thứ đo được"}
**Hiệu ứng nhà kính** là thế này: một số chất khí của không khí cho ánh sáng Mặt Trời đi vào, hấp thụ một phần ánh sáng hồng ngoại mà mặt đất phát ra, và gửi ánh sáng hồng ngoại trở xuống. Mặt đất nhờ vậy ấm hơn khi không có chúng. Độ lớn của hiệu ứng là ánh sáng mặt đất phát ra trừ đi ánh sáng rời hành tinh, với Trái Đất là khoảng 150 W/m².
:::

Một chất khí hấp thụ ánh sáng hồng ngoại gọi là *khí nhà kính*. Cái tên đã cũ và không hay lắm. Nhà kính ấm vì lí do khác. Mặt Trời làm ấm nền đất bên trong, nền đất làm ấm không khí, và không khí ấm ấy không bay lên rồi bay đi được, vì có mái. Mở một cửa sổ ra là hết ấm, dù kính vẫn hấp thụ ánh sáng hồng ngoại. Không khí trên Trái Đất không có mái. Nó bay lên và hoà trộn suốt ngày (@fig:ghg-glasshouse). Cái mà nó giữ lại là ánh sáng.

::: figure fig:ghg-glasshouse {fig=e2-06-glasshouse-is-another-thing width=1}
Hai cách để giữ ấm. Trái, một nhà kính: không khí ấm bay lên, và mái giữ nó lại. Phải, Trái Đất: không khí tự do bay lên, còn các chất khí hấp thụ một phần ánh sáng hồng ngoại và gửi trở lại một phần của nó. Hình vẽ không theo tỉ lệ.
:::

Cách này làm một hành tinh ấm lên được đến đâu? Hãy lấy trường hợp đơn giản nhất. Một lớp khí nằm trên mặt đất. Nó cho mọi ánh sáng Mặt Trời đi qua, và hấp thụ *toàn bộ* ánh sáng hồng ngoại. Mặt trên của nó ấm bằng mặt dưới, nên nó gửi một nửa lên trên và một nửa xuống dưới. Nửa đi lên phải đúng là 240 oát, nếu không hành tinh không ở thế cân bằng. Vậy mặt đất nhận 240 từ Mặt Trời và 240 từ lớp khí. Nó phải phát ra 480 W/m², và muốn thế nó cần 303 K. Với Trái Đất thì thế là quá ấm, vì không khí của ta không hấp thụ toàn bộ ánh sáng hồng ngoại, và vì nó còn đưa nhiệt lên cao bằng gió và mưa. Một bài tập ở cuối chương mời bạn đi từng bước qua phép tính này (@exr:ghg-one-layer).

Vậy hiệu ứng này lớn, và có nó là điều tốt cho ta. Không có nó thì biển sẽ đóng băng. Câu hỏi của chương này không phải là Trái Đất có hiệu ứng nhà kính hay không. Câu hỏi là điều gì xảy ra với hiệu ứng ấy khi một trong các chất khí của nó nhiều lên.

::: check chk:ghg-balance
@fig:ghg-check-balance vẽ hai hành tinh ở cùng một khoảng cách đến cùng một mặt trời. A hắt trở lại 30 phần trăm ánh sáng, còn B 60 phần trăm. Cả hai đều không có chất khí nào hấp thụ ánh sáng hồng ngoại.

1. Mặt đất của hành tinh nào lạnh hơn?
2. B nhận vào 4/7 lượng mà A nhận vào. Nhiệt độ của nó có bằng 4/7 nhiệt độ của A không? Hãy tính cả hai.
3. B có thêm một khí nhà kính, còn mặt đất trắng của nó giữ nguyên. Sau một thời gian, nó lại ở thế cân bằng. Ở mặt đất có gì đã thay đổi, và số oát rời hành tinh có gì đã thay đổi?
:::

::: figure fig:ghg-check-balance {fig=e2-06-check-balance width=1}
Dùng cho @chk:ghg-balance. Hai hành tinh trong cùng một thứ ánh sáng, một tối và một sáng. Các con số do chúng tôi tự nghĩ ra.
:::
