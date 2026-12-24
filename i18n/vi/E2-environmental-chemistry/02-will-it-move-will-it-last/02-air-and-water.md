---
title: Không khí và nước
source: content/E2-environmental-chemistry/02-will-it-move-will-it-last/02-air-and-water.md
source_hash: f5ae905b
translator: agent:vi-2026-12
reviewed_by: ""
---

## Một cái bảng có nhiều tên {#sec:mvl-kaw}

Mưa rơi qua không khí bẩn. Nó mang theo những chất khí nào?

Bạn đã gặp câu trả lời hai lần. Trong P2, biển lấy carbon dioxide vào, và nồng độ trong nước bằng một hằng số nhân với áp suất trong không khí, $[\ce{CO2}] = K_\mathrm{H}\,p$ (@sec:sto-six). Trong P3, đó là định luật của William Henry, cho số ít giữa số đông (@law:mix-henry). Nó nói rằng: tăng gấp đôi áp suất của chất khí trên mặt nước thì lượng tan trong nước cũng gấp đôi.

Đó chính là hệ số phân bố của mục trước, mặc một bộ áo khác. Áp suất là nồng độ nhân với $RT$. Với một chất khí loãng, $p = c_\mathrm{air}RT$. Đặt điều này vào $c_\mathrm{water} = K_\mathrm{H}\,p$ thì ra tỉ số.

::: law law:mvl-henry (Định luật Henry dưới dạng một tỉ số) {evidence=lab:mvl-henry-ladder lean="none: một định luật tự nhiên cho hỗn hợp loãng, và phần đại số chỉ có một dòng"}
Với một chất khí loãng trong không khí, loãng trong nước, và không phản ứng với nước, tỉ số hai nồng độ là
$$ K_\mathrm{aw} = \frac{c_\mathrm{air}}{c_\mathrm{water}} = \frac{1}{K_\mathrm{H}\,R\,T}. $$ {#eq:mvl-kaw}
Ở đây $K_\mathrm{H}$ là nồng độ trong nước chia cho áp suất trong không khí, $R$ là hằng số khí và $T$ là nhiệt độ tính bằng kelvin.
:::

*Một cái bẫy, trước khi bạn mở bất cứ bảng nào.* Có bảng chia nồng độ cho áp suất. Khi đó số lớn nghĩa là "đi vào nước". Có bảng lại chia áp suất cho nồng độ, và khi đó số lớn nghĩa là "đi vào không khí". Cả hai đều viết $K_\mathrm{H}$ hoặc $H$, và cả hai đều gọi là *hằng số Henry*. P3 dùng loại thứ hai. Rolf Sander đã thu thập hơn 46 000 hằng số như vậy. Ông cảnh báo rằng một câu như "hằng số Henry lớn" chẳng có nghĩa gì nếu không nói rõ là loại nào [@sander2023]. Vậy hãy nhìn đơn vị. Trong tập này, $K_\mathrm{H}$ có áp suất ở mẫu số, và hễ được là ta đổi ngay nó thành $K_\mathrm{aw}$. Đại lượng này không có đơn vị và chỉ có một nghĩa: *không khí trên nước*.

Ở 25 °C, tích $RT$ là $8{,}314 \times 298{,}15 = 2479$ J/mol, và một jun là một pascal nhân với một mét khối. Với benzene, bộ sưu tập ghi $K_\mathrm{H} = 1{,}8\times 10^{-3}$ mol/(m³ Pa) [@sander2023]. Vậy

$$ K_\mathrm{aw} = \frac{1}{\qty{1.8}{}\times 10^{-3} \times 2479} = \qty{0.22}{}. $$

Đây là con số của cái chai. *Điều này có nghĩa là:* một lít không khí chứa bằng một phần năm của một lít nước bên dưới.

## Từ oxygen đến nitric acid {#sec:mvl-ladder}

::: figure fig:mvl-kaw-ladder {fig=e2-02-kaw-ladder width=1}
Tỉ số không khí-nước của 22 chất ở 25 °C, trên một thang luỹ thừa của mười. Mỗi bước sang phải là nhiều gấp mười lần trong không khí. Tính bằng @eq:mvl-kaw từ các hằng số trong Sander 2023 [@sander2023], CC BY 4.0.
:::

@fig:mvl-kaw-ladder trải qua tám luỹ thừa của mười. Từ oxygen ở đầu này đến nitric acid ở đầu kia là một hệ số 160 triệu. Chưa có tính chất nào bạn từng gặp lại kéo các phân tử ra xa nhau đến thế. Hãy vẽ số nhỏ thành một vạch dài một milimét, thì số lớn dài 160 kilômét.

Hãy xem ai đứng ở đâu, và dùng hiểu biết hoá học của bạn.

- *Bên phải:* oxygen, nitrogen monoxide, methane. Chúng nhỏ, không có điện tích ở đâu cả, hoặc gần như không, và không tạo được liên kết hydrogen với nước. Với một phân tử như thế, nước là một đám đông đang nắm tay nhau.
- *Ở giữa:* carbon dioxide, benzene, sulfur dioxide. Bên nào chúng cũng ở được.
- *Bên trái:* ethanol, ethanoic acid, hydrogen peroxide, nitric acid. Chúng có nhóm OH. Chúng cho nước liên kết hydrogen và nhận liên kết hydrogen từ nước. Muốn thoát ra, phân tử phải bẻ gãy vài liên kết như vậy cùng một lúc.

Khối lượng hầu như không liên quan. Nitric acid có 63 gam mỗi mol, và nó ở lại trong nước. Thuỷ ngân có 200 gam mỗi mol, và nó đứng xa về bên phải hơn benzene.

*Giới hạn.* Định luật chỉ đếm những phân tử còn giữ nguyên như cũ. Nhiều phân tử thì không. Nitric acid tách thành ion ngay khi vào nước, và một ion thì không có đường trở lại không khí. Thế là trong giọt nước lại có chỗ, và nó lấy thêm vào nữa. Ammonia nhận một proton và thành $\ce{NH4+}$, còn sulfur dioxide thành $\ce{HSO3-}$. Với những chất này, cái thang chỉ cho thấy bước *đầu tiên*. Nước lấy vào nhiều hơn cái thang nói, không bao giờ ít hơn, và nhiều hơn bao nhiêu thì tuỳ pH của nước.

## Đám mây rửa được những gì {#sec:mvl-cloud}

Đám mây trông như một vật đặc. Đem cân thì thấy nó gần như toàn là không khí. Trong một mét khối mây có khoảng nửa mililít nước, chia thành rất nhiều giọt nhỏ. Ta lấy 0,5 mL.

::: example ex:mvl-cloud (Một mét khối mây)
Trong mây có một ít benzene và một ít nitric acid. Bao nhiêu phần của mỗi chất nằm trong các giọt nước?

Trước hết hãy đoán: các giọt chiếm một phần hai triệu của thể tích. Nếu tỉ số bằng một thì chúng giữ một phần hai triệu lượng khí.

Phép tính cho benzene: một mét khối không khí chứa bằng $0{,}224 \times 1\ \mathrm{m^3} = 0{,}224$ m³ nước. Các giọt là $0{,}5\times 10^{-6}$ m³. Phần của chúng là $0{,}5\times 10^{-6}/0{,}224 = 2\times 10^{-6}$, tức hai phần triệu.

Với nitric acid, $K_\mathrm{aw} = 1{,}9\times 10^{-7}$. Không khí chứa bằng $1{,}9\times 10^{-7}$ m³ nước. Phần của các giọt là
$$ \frac{\qty{0.5}{}\times 10^{-6}}{\qty{0.5}{}\times 10^{-6} + \qty{0.19}{}\times 10^{-6}} = \qty{0.72}{}. $$

*Điều này có nghĩa là:* đám mây có 72 phần trăm nitric acid, khi chưa phân tử nào tách thành ion, và kể cả ion thì gần như có hết. Còn benzene thì mây để yên tại chỗ. Khi các giọt rơi xuống thành mưa, acid đã rời khỏi không khí, còn benzene bay tiếp.
:::

::: figure fig:mvl-cloud {fig=e2-02-cloud-washes-some width=1}
Một mẩu nhỏ của đám mây, vẽ dày đặc hơn thật rất nhiều. Nitric acid nằm trong giọt nước, còn benzene nằm trong không khí. Hình vẽ: giọt nước quá to so với phần không khí của nó.
:::

Bây giờ bạn đọc lại được một dòng của Chương 1. Nước, muối và sulfate rời không khí sau vài ngày, còn methane thì sau nhiều năm (@sec:wdg-five-times). Đó chính là cái thang này. Ranh giới nằm ở đâu? Một đám mây có 0,5 mL nước trong một mét khối lấy đi một nửa chất khí khi $K_\mathrm{aw} = 5\times 10^{-7}$. Trong 22 chất, chỉ hydrogen peroxide và nitric acid tới được mức ấy. Nhưng mưa còn rơi nhiều lần nữa, và ion cũng giúp thêm. Vậy một chất khí có tỉ số $10^{-5}$ cũng bị rửa đi, sau nhiều trận mưa. Một chất khí có tỉ số 0,1 thì không bao giờ.

## Một cái ao và cả bầu trời {#sec:mvl-pond-and-sky}

Hãy trở lại với ammonia. Tỉ số của nó là $6{,}8\times 10^{-4}$, nên một lít nước chứa gấp 1500 lần một lít không khí. "Vậy nó ở lại trong nước," bạn nói. Có thật thế không?

Hãy lấy một cái ao sâu một mét, và bên trên là một kilômét không khí được gió trộn đều. Không khí nhiều gấp một nghìn lần nước. Nó chứa bằng $6{,}8\times 10^{-4} \times 1000 = 0{,}68$ mét nước. Phần của nó là $0{,}68/1{,}68$, tức 41 phần trăm (@fig:mvl-size-of-the-boxes).

::: figure fig:mvl-size-of-the-boxes {fig=e2-02-size-of-the-boxes width=1}
Một tỉ số, hai thế giới. Trái: một cái lọ kín có không khí nhiều bằng nước. Phải: một cái ao sâu một mét dưới một kilômét không khí. Phần sẫm là phần ammonia trong không khí, tính với $K_\mathrm{aw} = 6{,}8\times 10^{-4}$. Chiều cao không vẽ đúng tỉ lệ.
:::

Trong cái lọ, chưa đến một phần nghìn của ammonia ở trong không khí. Trên cái ao thì gần một nửa. Phân tử vẫn thế, tỉ số vẫn thế. Cái đã thay đổi là *chỗ chứa*. Đây là nửa đầu của câu trả lời về chim cánh cụt: không khí thì loãng, nhưng rộng mênh mông.

*Trời lạnh làm con số thay đổi.* Phân tử phải bẻ gãy liên kết mới ra khỏi nước, và khi lạnh thì ít phân tử có đủ năng lượng cho việc đó. Với mỗi chất, bộ sưu tập còn cho một con số thứ hai, nói hằng số thay đổi nhanh thế nào theo nhiệt độ. Với benzene, tỉ số giảm từ 0,22 ở 25 °C xuống 0,076 ở 0 °C, còn một phần ba. Với DDT, nó giảm còn một phần chín. Vậy cũng cái hồ ấy, mùa hè nhả một chất vào không khí, mùa đông lại lấy về. Hãy nhớ điều này. Đó là một cái bơm, và nó đẩy về phía hai cực.

::: check chk:mvl-cloud
Hai chất khí thoát ra từ một nhà máy (tự nghĩ ra). Khí A có $K_\mathrm{aw} = 10$, khí B có $K_\mathrm{aw} = 10^{-6}$. Không chất nào phản ứng với nước.

1. Trời mưa. Bạn sẽ thấy chất nào trong những vũng nước cạnh nhà máy?
2. Một tháng sau, chất nào có thể tìm thấy ở cách đó một nghìn kilômét?
3. Nhà máy lắp một vòi sen trong ống khói, để khói đi qua một trận mưa nước sạch. Vòi sen lấy đi khí nào? Sau đó phải làm gì với nước ấy?
:::
