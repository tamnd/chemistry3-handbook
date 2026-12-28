---
title: Cái màng được đặt tên
source: content/T2-transport-phenomena-and-unit-operations/05-convection-and-dimensionless-numbers/01-the-film-gets-a-name.md
source_hash: 5e8bd005
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn đưa một cái chai ấm vào dưới vòi nước. Nước mang nhiệt đi. Bao nhiêu nhiệt? Bạn biết nhiệt độ của thuỷ tinh và nhiệt độ của nước. Bạn không biết lớp giữ nhiệt lại dày bao nhiêu.

## Chia cho thứ đo được {#sec:cnv-divide}

Với một lớp đứng yên, mật độ dòng là $J_q = \lambda\,\Delta T/\delta$. Trong một dòng nước, bạn không thể đưa thước vào đo $\delta$. Nhưng bạn có thể đo mật độ dòng $J_q$ bằng nhiệt kế và đồng hồ, và đo được độ chênh $\Delta T$ giữa vách và nước ở xa vách. Vậy hãy chia số này cho số kia, rồi đặt tên cho kết quả.

::: definition def:cnv-heat-transfer-coefficient (Hệ số truyền nhiệt) {lean="none: một định nghĩa"}
**Hệ số truyền nhiệt** $h$ của một bức vách trong chất lưu là mật độ dòng nhiệt ứng với mỗi độ chênh lệch giữa vách và chất lưu ở xa vách:
$$ h = \frac{J_q}{T_\mathrm{wall} - T_\mathrm{fluid}} . $$ {#eq:cnv-h}
Đơn vị của nó là W/(m² K).
:::

Trong công thức, chữ *wall* chỉ bức vách, chữ *fluid* chỉ chất lưu ở xa vách. Đây không phải một định luật của tự nhiên. Đây là một phép chia, và chia thì lúc nào cũng được. Định luật thì phải nói $h$ lớn bao nhiêu, và đó là việc của ba mục sau. Có một lời nhắc về kí hiệu: Tập T1 viết $h$ cho enthalpy của một kilôgam. Trong tập này, $h$ luôn là hệ số truyền nhiệt.

Với phân tử, chúng ta làm y như vậy. Bây giờ mật độ dòng đếm số mol, và độ chênh là độ chênh nồng độ.

::: definition def:cnv-mass-transfer-coefficient (Hệ số truyền khối) {lean="none: một định nghĩa"}
**Hệ số truyền khối** $k$ là mật độ dòng mol ứng với mỗi đơn vị chênh lệch nồng độ giữa bề mặt và chất lưu ở xa bề mặt:
$$ k = \frac{J}{c_\mathrm{surface} - c_\mathrm{fluid}} . $$ {#eq:cnv-k}
Đơn vị của nó là m/s.
:::

Chữ *surface* chỉ bề mặt. Đơn vị của $k$ là đơn vị của tốc độ, và bạn có thể coi nó là một tốc độ. Nó cho biết trong một giây, một lớp chất lưu dày bao nhiêu được lấy cạn hay làm đầy. Với $h$, bạn cũng có hình ảnh ấy khi chia cho $\rho c_p$, tức là nhiệt mà một mét khối cần để ấm lên một độ.

## Như thể có một màng đứng yên trên vách {#sec:cnv-as-if}

Nói hệ số bằng 2900 W/(m² K) thì phần lớn mọi người chẳng hình dung được gì. Một bề dày thì dễ hình dung hơn. Vậy hãy hỏi: một lớp *đứng yên* phải dày bao nhiêu để cho đúng bấy nhiêu nhiệt đi qua? Với nhiệt thì $\lambda\,\Delta T/\delta = h\,\Delta T$, với phân tử thì $D\,\Delta c/\delta = k\,\Delta c$. Từ đó có
$$ \delta = \frac{\lambda}{h} \quad\text{cho nhiệt}, \qquad \delta = \frac{D}{k} \quad\text{cho phân tử}. $$ {#eq:cnv-film}

::: figure fig:cnv-film-as-if {fig=t2-05-film-as-if width=1}
Nhiệt độ ở gần thành ống, với nước 20 °C chảy 0,8 m/s, thành ấm hơn 10 °C. Đường cong được tính bằng một mô hình thông dụng về các lớp sát vách. Đường thẳng là cái màng mang cùng lượng nhiệt. Trong mô hình này nó dày 0,16 mm. Đường cong đo được ở @sec:cnv-correlation cho 0,21 mm.
:::

Không có cái màng nào như thế nằm trên vách. Nhiệt độ thật giảm theo một đường cong, dốc ở sát vách rồi thoải dần (@fig:cnv-film-as-if). Cái màng là hình ảnh cho một con số: "như thể có một lớp đứng yên dày 0,2 mm nằm trên vách". Hình ảnh này tốt vì độ dốc *ngay tại* vách là độ dốc thật, và chính độ dốc tại vách tạo ra mật độ dòng.

::: example ex:cnv-film-and-back (Từ hệ số sang màng và ngược lại)
Không khí ở cửa sổ trong phòng có $h$ = 8 W/(m² K), và $\lambda$ = 0,026 W/(m K) cho không khí đứng yên. Màng là
$$ \delta = \frac{\qty{0.026}{W/(m.K)}}{\qty{8}{W/(m^2 K)}} = \qty{0.0033}{m} , $$
khoảng 3 mm. Trong ống có nước chảy 0,8 m/s, $h$ là 2900 W/(m² K) và $\lambda$ = 0,60 W/(m K). Ở đó màng dày 0,21 mm.

Bây giờ đi ngược lại. Đáy nồi đưa 6 W cho mỗi xentimét vuông súp, tức là 60 000 W/m², và nó nóng hơn súp 30 °C. Vậy $h = 60\,000/30$ = 2000 W/(m² K). Súp phần lớn là nước, nên màng dày 0,3 mm.

*Nhìn lại.* Màng trong không khí đo bằng milimét, màng trong nước chuyển động đo bằng phần mười milimét. Nếu bạn ra một cái màng dày một mét hay một nanômét, hãy tìm chỗ nhầm đơn vị.
:::

## Một thứ nước, bốn giá trị {#sec:cnv-four-values}

Rất dễ nghĩ rằng $h$ là của nước, giống như khối lượng riêng. Hãy xem bốn giá trị, lấy từ một bảng trong sách giáo khoa [@lienhard2024] và từ cái ống mà chương này dùng.

::: figure fig:cnv-same-water-four-values-of-h {fig=t2-05-same-water-four-values-of-h width=1}
Cùng một chất lỏng ở bốn bức vách. Trục chia theo luỹ thừa của mười. Ba giá trị là giá trị điển hình trong sách giáo khoa, còn giá trị cho cái ống được tính trong chương này.
:::

Ở một cái ống ấm nằm trong nước đứng yên, $h$ là 570 W/(m² K). Trong ống 25 mm với nước chảy 0,8 m/s, nó là 2900. Trong ấm đun nước, nơi các bọt giật lớp nước khỏi vách, nó là 4000. Trong ống 20 mm với nước chảy 10 m/s, nó là 34 500. Giữa bốn chỗ ấy, độ dẫn nhiệt của nước không đổi. Cái đổi là *lớp nước*, từ 1 mm xuống 0,02 mm (@fig:cnv-same-water-four-values-of-h).

Vậy hệ số này không phải tính chất của một chất. Nó thuộc về một chất *cùng với* một dòng chảy *cùng với* một hình dạng. Một bảng số có thể cho bạn $\rho$ và $\lambda$ của nước. Không bảng nào cho được "$h$ của nước".

::: figure fig:cnv-ladder-of-h {fig=t2-05-ladder-of-h width=1}
Từ không khí đứng yên đến hơi nước đọng thành giọt trên vách lạnh. Đây là các giá trị điển hình [@lienhard2024], và với bức vách của bạn, giá trị nào cũng có thể sai gấp đôi. Con số bên phải là cái màng ứng với nó.
:::

@fig:cnv-ladder-of-h có cả cái thang. Có hai bậc đáng nhớ. Không khí đứng yên và không khí có gió nằm giữa 4 và 100, còn nước chảy thì nằm ở hàng nghìn. Vì thế khi vách có không khí ở một bên và nước ở bên kia, phía không khí giữ lại gần như tất cả, và chẳng ai cần biết chính xác $h$ của phía nước.

## Hệ số che giấu điều gì {#sec:cnv-hides}

Một con số duy nhất đứng thay cho mọi cái xoáy ở vách. Gặp giá trị nào của $h$ cũng nên hỏi ba câu.

*Độ chênh nào?* Trong ống, chúng ta lấy thành ống và nhiệt độ trung bình của dòng. Với bức tường trong phòng, chúng ta lấy không khí ở xa tường. Chọn cách khác thì ra $h$ khác.

*Ở chỗ nào?* Gần miệng ống, lớp còn mỏng, nên $h$ ở đó lớn hơn ở phía trong. Phần lớn các bảng cho giá trị trung bình của một đoạn vách dài.

*Độ chênh có làm thay đổi dòng chảy không?* Vách ấm làm nước bên cạnh nhẹ đi, và nước ấy nổi lên. Vì vậy với chất lưu đứng yên, $h$ tăng khi vách ấm hơn. Trong một dòng nhanh do bơm đẩy thì $h$ hầu như không đổi. Ở đó, độ chênh gấp đôi thì mật độ dòng gấp đôi.

::: figure fig:cnv-check-film {fig=t2-05-check-film width=1}
Ba bức vách có cùng độ chênh 10 °C. Các đường cho biết nhiệt độ của nước ở gần vách.
:::

::: check chk:the-film-gets-a-name
1. Vách nào trong @fig:cnv-check-film có màng mỏng nhất, và vách nào toả nhiều nhiệt nhất?
2. Một loại dầu có $\lambda$ = 0,14 W/(m K) chảy qua một bức vách với $h$ = 70 W/(m² K). Màng dày bao nhiêu?
3. Một đồng nghiệp nói: "Hệ số truyền nhiệt của nước là 3000." Bạn hỏi lại điều gì?
4. Đường rời bề mặt một tinh thể trong nước được khuấy, với $k$ = 2,6 × 10⁻⁵ m/s. Với $D$ = 5,2 × 10⁻¹⁰ m²/s, màng dày bao nhiêu?
:::
