---
title: Cơn đói của nước
source: content/E2-environmental-chemistry/08-oxygen-nutrients-and-dead-rivers/02-the-hunger-of-the-water.md
source_hash: bf6eae0e
translator: agent:vi-2026-12
reviewed_by: ""
---

## Một thìa đường {#sec:bod-spoon-of-sugar}

Đường không phải là chất độc. Bạn ăn được. Có thể dùng đường làm chết một con cá không?

Với vi sinh vật trong sông, đường là thức ăn. Chúng làm với đường điều mà bạn làm với bữa sáng của mình. Chúng lấy oxygen và kết thúc ở carbon dioxide và nước:

$$ \ce{C6H12O6 + 6 O2 -> 6 CO2 + 6 H2O}. $$ {#eq:bod-glucose}

Carbon trong đường có số oxi hoá trung bình là 0. Trong $\ce{CO2}$ nó là +4. Vậy mỗi nguyên tử carbon cho đi bốn electron, và mỗi phân tử oxygen nhận bốn. Sáu nguyên tử carbon cần sáu phân tử (@fig:bod-sugar).

::: figure fig:bod-sugar {fig=e2-08-sugar-and-oxygen width=1}
Việc các vi sinh vật làm, viết thành sổ thu chi của các nguyên tử. Mũi tên thay cho hơn hai mươi bước bên trong một tế bào, và không bước nào được vẽ ra. Hãy đếm carbon, hydrogen và oxygen ở cả hai bên. Hình vẽ.
:::

::: example ex:bod-sugar (Một gam đường)
1 g glucose cần bao nhiêu oxygen?

Trước hết hãy đoán: oxygen và đường đều gồm các nguyên tử nhẹ, vậy có thể cần nhiều bằng chính lượng đường.

Phép tính. Một mol glucose có khối lượng 180,2 g. Nó cần 6 mol oxygen, nặng $6 \times 32{,}0 = 192$ g. Vậy 1 g cần $192/180{,}2 = 1{,}07$ g.

*Điều này có nghĩa là:* một gam đường có thể dùng hết oxygen của $1066/9{,}09 = 117$ lít nước ở 20 °C. Đó là một bồn tắm gần đầy. Đường không làm hại con cá. Cái hại là việc mà đường khiến các vi sinh vật làm.
:::

Với chất nào bạn viết được phương trình thì cũng tính được như thế. Một gam ethanol cần 2,1 g oxygen và một gam methane cần 4,0 g, vì carbon của chúng bắt đầu ở số oxi hoá thấp hơn và có nhiều electron hơn để cho. Vậy ta so sánh được nhiều loại chất thải bằng một con số. Ta không hỏi nó là gì. Ta hỏi nó sẽ lấy đi bao nhiêu oxygen.

::: definition def:bod-oxygen-demand (Nhu cầu oxygen) {lean="none: một định nghĩa"}
**Nhu cầu oxygen** của một chất là khối lượng oxygen được dùng khi 1 g chất ấy bị oxi hoá hoàn toàn, thành $\ce{CO2}$ và $\ce{H2O}$ nếu chất ấy gồm C, H và O. Nhu cầu oxygen của một mẫu nước, tính bằng mg/L, là lượng oxygen mà tất cả các chất trong một lít nước ấy sẽ dùng.
:::

Một người thêm vào bao nhiêu? Từ nước thải của thành phố Washington, Streeter và Phelps lấy 112 g oxygen cho mỗi người mỗi ngày, và từ Chicago là 100 g [@streeterphelps1925]. Đó là trước năm 1925. Hãy lấy 100 g làm số tròn. Khi ấy nước thải của một người trong một ngày dùng hết oxygen trong 11 mét khối nước sông. Một thị trấn 50 000 người cần một con sông lớn, hoặc một nhà máy xử lí nước.

## Một cái chai trong bóng tối {#sec:bod-bottle}

Không ai viết được phương trình cho nước thải. Trong đó có cả nghìn chất. Vậy người ta để vi sinh vật làm phép tính. Người ta đổ nước đầy đến miệng một cái chai, đo oxygen, đậy lại để không khí không vào được, rồi đặt trong bóng tối ở 20 °C. Sau năm ngày họ đo oxygen lần nữa. Phần thiếu là phần đã dùng [@epabod2012]. Con số ấy gọi là BOD₅. Các chữ cái viết tắt của *biochemical oxygen demand*, nhu cầu oxygen sinh hoá, và số 5 là số ngày.

*Vì sao phải tối?* Có ánh sáng thì tảo trong chai sẽ nhả oxygen, và phép tính sẽ sai. *Vì sao không có không khí?* Không khí sẽ bù vào phần đã dùng. Nếu nước bẩn, trước hết người ta trộn nó với nhiều nước sạch có dồi dào oxygen. Nếu không, oxygen sẽ hết trước khi đủ năm ngày, và các vi sinh vật sẽ ngừng.

Cách đo oxygen bằng chuẩn độ thì A1 kể, trong một bài thực hành dành cho phòng học (@lab:rdx-oxygen-in-the-river). Nhiều trạm dùng một cảm biến điện hoặc quang học, như ở sông Stour.

@fig:bod-bottle cho thấy việc dùng oxygen diễn ra thế nào. Trong những ngày đầu có nhiều thức ăn, và nhiều oxygen bị dùng. Rồi thức ăn ít dần. Sự phân huỷ là bậc một, như trong P2:

$$ L = L_0\,\mathrm{e}^{-k_\mathrm{d}t}. $$ {#eq:bod-decay}

Ở đây $L$ là nhu cầu oxygen *còn ở trong nước*, $L_0$ là nhu cầu lúc đầu, và $k_\mathrm{d}$ là [[rate-constant>|hằng số tốc độ]] của sự phân huỷ. Phần đã dùng cho đến thời điểm $t$ là $L_0 - L$.

::: figure fig:bod-bottle {fig=e2-08-bottle-in-the-dark width=1}
Lượng oxygen bị dùng trong chai qua hai mươi ngày, với một mẫu nước có nhu cầu 20 mg/L và $k_\mathrm{d} = 0{,}23$ mỗi ngày. Dấu ở năm ngày là BOD₅. Đường đứt cộng thêm phần của ammonia, phần này bắt đầu muộn hơn. Tính ra; 20 mg/L và lượng ammonia là tự nghĩ ra.
:::

::: example ex:bod-five-days (Năm ngày cho thấy gì)
Với nước thải, Streeter và Phelps dùng $k_\mathrm{d} = 0{,}23$ mỗi ngày ở 20 °C (họ viết 0,100, cho logarit cơ số mười). BOD₅ cho thấy bao nhiêu phần của nhu cầu?

Trước hết hãy đoán: người ta làm ra phép thử này để nó cho thấy phần lớn.

Phép tính. Sau năm ngày còn lại $\mathrm{e}^{-0{,}23 \times 5} = 0{,}32$ của nhu cầu. Vậy 68 phần trăm đã được dùng.

*Điều này có nghĩa là:* BOD₅ bằng 200 mg/L là của một mẫu nước có nhu cầu gần 300 mg/L. Phép thử dừng ở đâu thì con sông đi tiếp từ đó.
:::

## Năm ngày bỏ sót điều gì {#sec:bod-five-days}

Vì sao năm ngày mà không phải hai mươi? Vì người ta muốn có câu trả lời ngay trong tuần này. Đó là một phép thử tốt. Nhưng một con số chỉ tốt bằng mức bạn hiểu nó *không* đếm những gì (@fig:bod-leaves-out).

::: figure fig:bod-leaves-out {fig=e2-08-what-bod5-leaves-out width=1}
Ba thứ mà BOD₅ bỏ sót. Trái: gỗ và lá, những thứ mục quá chậm. Giữa: ammonia, vì lúc đầu có ít vi sinh vật xử lí nó. Phải: một chất làm hại vi sinh vật, nên cái chai trông như sạch. Hình vẽ.
:::

1. **Những thứ mục chậm.** Một mảnh gỗ vụn là thức ăn cho nhiều tháng. Trong năm ngày nó hầu như không dùng chút oxygen nào.
2. **Ammonia.** Trong nước thải, phần lớn nitơ nằm ở dạng ammonia hoặc ammonium. Những vi sinh vật khác oxi hoá nó thành nitrate:
$$ \ce{NH3 + 2 O2 -> HNO3 + H2O}. $$ {#eq:bod-ammonia}
Một gam nitơ trong đó cần 4,6 g oxygen. Những vi sinh vật này lớn chậm, và trong nhiều loại nước, lúc đầu chúng rất ít. Vậy chúng chỉ bắt đầu dùng oxygen khi phép thử đã xong. Hãy nhớ điều này. Trong mục cuối, cả một con sông phải chờ vì nó.
3. **Những thứ làm vi sinh vật ngộ độc.** Nếu nước có chlorine hoặc nhiều kim loại, các vi sinh vật trong chai chết. Không oxygen nào bị dùng, và BOD₅ thấp. Bản báo cáo ghi "2 mg/L", mà thật ra nó có nghĩa là "không gì sống nổi trong đó". Quy tắc của phép thử nói rằng phải loại chlorine ra trước [@epabod2012].

Vậy một BOD₅ thấp có thể có hai nghĩa: có ít thức ăn, hoặc không có ai để ăn.

Và còn một điều nữa mà không cái chai nào cho thấy được: gió, ánh sáng và nước đổ của một con sông thật. Trong chai không có gì đi vào. Trong sông, không khí trả lại suốt. Muốn tính điều này ta cần hai mũi tên, và bây giờ ta dùng đến chúng.

::: check chk:bod-demand
@fig:bod-check-demand cho thấy oxygen trong ba chai đậy kín đặt trong bóng tối.

1. Nước nào có BOD₅ lớn nhất, và lớn bao nhiêu?
2. Ở một chai, phép thử có gì đó sai. Chai nào, và bạn sẽ làm gì?
3. Ở một chai, sau ngày 7 oxygen lại bắt đầu bị dùng. Cái gì có thể đã bắt đầu?
:::

::: figure fig:bod-check-demand {fig=e2-08-check-demand width=1}
Dùng cho @chk:bod-demand. Oxygen còn lại trong chai, tính bằng mg/L, qua mười hai ngày. Các con số là tự nghĩ ra.
:::
