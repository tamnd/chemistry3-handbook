---
title: Đếm phần nước tự do
source: content/E3-food-chemistry/01-water/02-counting-the-free-water.md
source_hash: bac981e6
translator: agent:vi-2026-12
reviewed_by: ""
---

## Hãy hỏi không khí bên trên thức ăn {#sec:jam-ask-the-air}

Đặt một thực phẩm vào cái hộp nhỏ, đậy nắp rồi đợi. Nước rời thực phẩm, đi vào không khí trong hộp. Một phần quay trở lại. Sau một thời gian, nước quay về nhiều bằng nước rời đi, và hơi nước trong không khí có áp suất $p$ không đổi. Bây giờ làm như thế với nước tinh khiết ở cùng nhiệt độ. Lần này áp suất là $p_0$.

::: figure fig:jam-air-above {fig=e3-01-air-above width=1}
Hai cái hộp đậy kín ở 25 °C. Bên trên nước tinh khiết, hơi nước có áp suất 3,17 kPa [@nistwatervapour2026]. Bên trên mứt, áp suất thấp hơn. Giá trị cho mứt được tính ở @ex:jam-the-jar. Hình vẽ.
:::

Nếu nước trong thực phẩm rời đi dễ như nước tinh khiết thì hai áp suất bằng nhau. Nước càng khó rời đi, $p$ càng nhỏ. Vậy thương của hai áp suất chính là con số ta cần (@fig:jam-air-above).

::: definition def:jam-water-activity (Hoạt độ nước) {lean="none: một định nghĩa"}
**Hoạt độ nước** $a_\mathrm{w}$ của một thực phẩm là áp suất của hơi nước nằm cân bằng với thực phẩm, chia cho áp suất hơi bên trên nước tinh khiết ở cùng nhiệt độ:
$$ a_\mathrm{w} = \frac{p}{p_0}. $$ {#eq:jam-activity}
Nó không có đơn vị. Nước tinh khiết có hoạt độ 1, và một thứ không nhả chút nước nào có hoạt độ 0.
:::

Bạn đã biết con số này dưới một tên khác. Bản tin thời tiết nói "độ ẩm tương đối 60 phần trăm" khi áp suất hơi nước trong không khí bằng 60 phần trăm áp suất bên trên nước tinh khiết. Thực phẩm có $a_\mathrm{w} = 0{,}60$ thì cân bằng với không khí như vậy. Trong không khí ẩm hơn, nó hút nước vào, còn trong không khí khô hơn, nó nhả nước ra. Người ta cũng đo hoạt độ theo cách ấy: mẫu nằm trong một hộp nhỏ đậy kín, và máy đọc độ ẩm bên trên mẫu. Nhiệt độ phải đứng yên. Nếu máy lệch 0,1 °C, hoạt độ có thể sai 0,005 [@fdawater1984].

Trong P3, hoạt độ là phần thật sự có tác dụng của một chất trong hỗn hợp (@def:mix-activity). Ở đây cũng là nó, chỉ thêm một chữ w. Người ta hay gọi nó là "nước tự do", như thể một số phân tử được tự do còn số khác bị trói. Chúng tôi dùng chữ này một lần, vì nó dễ nhớ, rồi xin nhắc bạn cẩn thận. Trong si-rô không có phân tử nào bị trói mãi. Phân tử nào cũng đổi chỗ hết lần này đến lần khác, và áp suất là giá trị trung bình của tất cả. Chính xác điều gì làm hoạt độ giảm thì những người nghiên cứu vẫn còn bàn cãi [@zuorro2021].

## Ít phân tử rời đi hơn {#sec:jam-fewer-can-leave}

Vì sao đường làm áp suất giảm? Hãy nhìn bề mặt trong @fig:jam-fewer. Ở nước tinh khiết, chỗ nào trên bề mặt cũng là nước. Ở si-rô, một số chỗ là đường, mà đường thì không bay đi. Vì thế mỗi giây có ít phân tử nước rời đi hơn. Áp suất trong không khí giảm cho đến khi lượng quay về cũng ít như lượng rời đi.

::: figure fig:jam-fewer {fig=e3-01-fewer-leave width=1}
Bề mặt của nước tinh khiết và của si-rô. Ở cả hai, một nửa số phân tử nước trên bề mặt rời đi. Ở si-rô, trên bề mặt có ít nước hơn. Hình vẽ, với những con số tự nghĩ ra.
:::

Nếu chỉ có thế, hoạt độ sẽ bằng phần của nước trong tổng số phân tử của chất lỏng và chất tan, tức là phần mol của nước:

$$ a_\mathrm{w} \approx x_\mathrm{w} = \frac{n_\mathrm{w}}{n_\mathrm{w} + n_\mathrm{s}}. $$ {#eq:jam-raoult}

Đó là định luật Raoult (@law:mix-raoult). Hãy đọc lại một lần nữa, vì nó nói một điều lạ. Nó đếm *phân tử* chứ không đếm gam. Một phân tử lớn làm hoạt độ giảm nhiều bằng một phân tử nhỏ. Vì vậy 10 g glucose (glucozơ) có tác dụng mạnh hơn 10 g sucrose (saccarozơ), vì số phân tử gần gấp đôi. Và 10 g muối ăn còn mạnh hơn nữa, vì mỗi đơn vị muối tách thành hai ion. Tinh bột thì hầu như không làm gì. Một thìa tinh bột có nhiều gam mà chẳng có mấy phân tử.

## Phần hiệu chỉnh cho đường {#sec:jam-correction}

Định luật Raoult dành cho hỗn hợp lí tưởng, trong đó phân tử nước không để ý hàng xóm của mình là nước hay là đường. Thật ra nước có để ý. Phân tử đường có nhiều nhóm OH, và mỗi nhóm giữ được một phân tử nước bằng liên kết hydrogen. Vì thế nước rời đi khó hơn mức mà phép đếm cho biết. Khó hơn bao nhiêu thì người ta đã đo với nhiều loại đường, và một công thức ngắn khớp tốt với các số đo.

::: law law:jam-norrish (Phương trình Norrish) {lean="none: một quy tắc khớp từ số đo"}
Trong dung dịch của một loại đường trong nước, hoạt độ nước là
$$ a_\mathrm{w} = x_\mathrm{w}\,\mathrm{e}^{-k_\mathrm{N}(1 - x_\mathrm{w})^2}. $$ {#eq:jam-norrish}
Hằng số $k_\mathrm{N}$ được khớp từ các số đo. Nó bằng 6,78 với sucrose, 2,92 với glucose và 2,35 với fructose (fructozơ) [@zuorro2021].
:::

Đây là quy tắc có được nhờ khớp số liệu, không phải định luật của tự nhiên. Với sucrose, nó đã được kiểm tra đến khoảng 60 phần trăm đường theo khối lượng [@zuorro2021]. Vượt quá đó, bạn dùng thì phải tự chịu rủi ro. Hãy nhìn hình dạng của công thức, bạn sẽ hiểu vì sao nó dùng được. Khi không có đường, số mũ bằng không và $a_\mathrm{w} = 1$. Khi có ít đường, $(1 - x_\mathrm{w})^2$ rất nhỏ và Raoult đúng. Chỉ trong si-rô đặc thì phần hiệu chỉnh mới đáng kể (@fig:jam-raoult-norrish).

::: figure fig:jam-raoult-norrish {fig=e3-01-raoult-norrish width=1}
Hoạt độ nước của dung dịch sucrose. Đường đứt nét là định luật Raoult, đường cong liền là phương trình Norrish. Cả hai chấm đều thuộc về si-rô có 65 phần trăm sucrose theo khối lượng. Số liệu tính ra, với hằng số của [@zuorro2021].
:::

::: example ex:jam-the-jar (Cái nhãn của lọ mứt)
Một loại mứt có 65 g sucrose và 35 g nước. Ta bỏ qua phần trái cây. Hoạt độ nước của nó là bao nhiêu?

Đoán trước đã: chỉ một phần ba là nước, vậy khoảng 0,35 chăng? Đó là cách đoán của người đếm gam. Hãy đếm phân tử.

Phép tính: nước cho $35/18{,}015 = 1{,}943$ mol, còn sucrose cho $65/342{,}3 = 0{,}190$ mol. Vậy
$$ x_\mathrm{w} = \frac{\qty{1.943}{}}{\qty{1.943}{} + \qty{0.190}{}} = \qty{0.911}{}. $$
Cứ một phân tử đường thì có mười phân tử nước. Bây giờ đến phần hiệu chỉnh:
$$ a_\mathrm{w} = \qty{0.911}{}\,\mathrm{e}^{-\qty{6.78}{} \times \qty{0.089}{}^2} = \qty{0.863}{}. $$

*Điều này có nghĩa là:* hai phần ba lọ là đường, mà nước vẫn rời đi dễ bằng 86 phần trăm so với nước tinh khiết. Bên trên lọ mứt, hơi nước có $0{,}863 \times 3{,}17 = 2{,}74$ kPa. Công thức đơn giản cho kết quả cao hơn 0,05. Mứt này hơi đặc hơn vùng mà phép khớp đã dùng, nên chữ số cuối cùng không chắc.
:::

Mứt thật được nấu với trái cây chua, và acid tách một phần sucrose thành glucose và fructose. Giả sử một nửa đã bị tách. Mỗi lần tách dùng một phân tử nước và biến một phân tử đường thành hai. Bây giờ có 0,285 mol đường và 1,848 mol nước, và $x_\mathrm{w}$ giảm còn 0,866, chưa kể phần hiệu chỉnh nào. Số gam không đổi. Chỉ là có nhiều phân tử hơn, nên nước rời đi khó hơn. Đàn ong cũng biết mẹo này: mật ong gần như chỉ có glucose và fructose, và hầu như không có sucrose.

::: example ex:jam-salt (Nước đã no muối)
100 g nước ở 25 °C hoà tan được 35,9 g muối ăn, không hơn. Hoạt độ bên trên thứ nước ấy, dung dịch muối bão hoà, là bao nhiêu?

Đoán trước đã: một đơn vị muối nhẹ hơn một phân tử đường và lại tách thành hai ion. Vậy muối phải thắng mứt, với một nửa khối lượng.

Phép tính: nước cho 5,551 mol. Muối cho $35{,}9/58{,}44 = 0{,}614$ mol, tức 1,229 mol ion. Khi đó
$$ x_\mathrm{w} = \frac{\qty{5.551}{}}{\qty{5.551}{} + \qty{1.229}{}} = \qty{0.819}{}. $$
Giá trị đã công bố là 0,753 [@kashiwakura2024].

*Điều này có nghĩa là:* phép đếm đơn thuần lại cho kết quả quá cao, lần này cao hơn 0,07. Các ion giữ nước quanh mình, và giữ rất chắc. Con số đo được đáng để bạn nhớ. Dù làm gì với muối ăn và nước, bạn cũng không xuống dưới 0,75 được. Muối cho thêm vào sau điểm ấy chỉ nằm lại dưới đáy.
:::

## Các thực phẩm trên một trục số {#sec:jam-scale}

Bây giờ ta vẽ được cái hàng ở trang đầu (@fig:jam-scale).

::: figure fig:jam-scale {fig=e3-01-scale width=1}
Các thực phẩm trên thang hoạt độ nước, từ 0,5 đến 1. Các giá trị đã công bố [@fdawater1984; @polatidou2025; @kashiwakura2024], và lọ mứt của @ex:jam-the-jar. Ngũ cốc ăn sáng không còn giòn từ khoảng 0,65 trở lên [@wikipediawateractivity2026].
:::

Phần lớn thực phẩm tươi chen nhau ở đầu bên phải, trên 0,95 [@fdawater1984]. Dưa chuột cũng ở đó, sát bên nước máy. Kế đến là đống muối ướt với 0,75, rồi mật ong với 0,53 đến 0,60. Những thứ giòn nằm gần mật ong hoặc thấp hơn. Vậy cái hàng là: nước máy, dưa chuột, muối ướt, rồi đến mật ong và bánh quy, hai thứ này có thể đổi chỗ cho nhau. Bạn có đặt muối ướt cạnh nước máy, vì thấy nó ướt không? Nhiều người sẽ làm như vậy. Nó ướt thật, mà nước của nó lại khó rời đi.

Hãy nhìn cả các con số, đừng chỉ nhìn thứ tự. Muốn đi từ 1 xuống 0,86, cần một lọ có hai phần ba là đường. Trên trục số này, những bước đầu tiên là đắt nhất.

::: check chk:jam-scale
@fig:jam-check-scale cho thấy thang hoạt độ với ba dấu.

1. Một dấu là salami, một dấu là xúc xích gan, một dấu là mật ong. Dấu nào là thứ nào?
2. Trong căn phòng có độ ẩm 70 phần trăm, thứ nào mất nước? Thứ nào hút nước?
3. Cả ba nằm chung trong một hộp đậy kín. Mật ong sẽ ra sao?
:::

::: figure fig:jam-check-scale {fig=e3-01-check-scale width=1}
Cho @chk:jam-scale. Ba thực phẩm không ghi tên.
:::

::: figure fig:jam-three-views {fig=e3-01-three-views width=1}
Một thứ si-rô theo ba cách: bạn thấy gì, các hạt làm gì, và kí hiệu nói gì. Con số là của @ex:jam-the-jar.
:::

@fig:jam-three-views gom cả mục này vào một hình. Bạn thấy một cái lọ trông yên ắng. Bên trong, lúc nào nước cũng rời đi rồi quay về, còn đường thì không bao giờ rời đi. Và kí hiệu nói điều đó bằng một thương của hai áp suất.
