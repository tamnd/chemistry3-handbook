---
title: Chiếc vỏ sò
source: content/P2-general-chemistry-reactions-and-energy/13-one-glass-of-sea-water/04-the-shell.md
source_hash: 926916ec
translator: agent:vi-2026-12
reviewed_by: ""
---

Chiếc vỏ sò đã chờ đủ lâu. Bề mặt của nó là một đám đông $\ce{Ca^2+}$ và $\ce{CO3^2-}$. Lúc nào cũng có ion rời đi và có ion khác đi đến. Dòng nào đang hơn?

Số rời đi không phụ thuộc vào nước. Số đi đến thì có: một mẩu chất rắn mới cần cả hai ion, nên dòng ấy tăng theo tích của hai lượng. Khi hai dòng bằng nhau, tích này có một giá trị cố định, là [[solubility-product|tích số tan]] $K_\mathrm{sp}$ của @law:sto-ksp. Con số so sánh nước với giá trị ấy là
$$ \Omega = \frac{[\ce{Ca^2+}]\,[\ce{CO3^2-}]}{K_\mathrm{sp}}. $$ {#eq:sea-omega}
Đó là tỉ số bão hoà của @sec:sto-will-it-fall. Cho ngắn, ta gọi nó là [độ bão hoà]{.idx} của nước. Trên 1 thì chất rắn có thể lớn lên. Dưới 1 thì nó tan (@fig:sea-pitted-shell).

::: figure fig:sea-pitted-shell {fig=p2-13-pitted-shell width=1}
Mũi tên xanh lục là ion đi đến, mũi tên đỏ là ion rời đi. Mũi tên dày hơn thì thắng. Đây là hình vẽ, không phải ảnh chụp.
:::

Còn một điều nữa phải biết. Calcium carbonate có hai loại tinh thể thường gặp với cùng công thức, là calcite và aragonite. Nhiều loại vỏ sò, và mọi san hô đang xây rạn ngày nay, làm bằng aragonite, và aragonite dễ tan hơn. Trong chương này, $\Omega$ luôn là của aragonite.

::: example ex:sea-omega-today (Ngày nay vỏ sò có an toàn không?)
Trong nước gần Hawaii năm 2023, lượng calcium là $293{,}86 \times 35{,}00 = 10\,285$ µmol/kg và lượng carbonate là 215,4 µmol/kg. Với aragonite ở 25,75 °C và độ muối 35, $K_\mathrm{sp} = 6{,}46\times10^{-7}$ [@jiang2015]. Vậy
$$ \Omega = \frac{(\qty{10.285e-3}{})(\qty{215.4e-6}{})}{\qty{6.46e-7}{}} = \qty{3.43}{}. $$
Tích ấy lớn hơn ba lần mức cần có. Vỏ sò không tan.
:::

Vậy câu trả lời 1 của trang mở đầu là sai cho chiếc cốc này: một khí tạo acid đã đi vào, mà vỏ sò vẫn an toàn. Nhưng nó có an toàn như trước không?

## Vì sao carbonate giảm {#sec:sea-why-carbonate-falls}

Lượng calcium không đổi. Tất cả phụ thuộc vào carbonate. Ở @sec:the-gas-goes-in, ta đọc từ một phương trình rằng nó giảm. Đó là một phỏng đoán tốt chứ chưa phải một chứng minh, vì nhiều phản ứng xảy ra cùng lúc. Đây là chứng minh, và nó không cần đến đạo hàm.

::: derivation der:sea-why-carbonate-falls (Thêm carbon dioxide, bớt carbonate)
Các lượng chất lại là những con số thuần tuý. Viết $x$ thay cho $[\ce{CO2}]$, $y$ cho $[\ce{CO3^2-}]$ và $z$ cho $[\ce{HCO3-}]$. Lúc đầu hãy bỏ qua borate và các ion của nước.

1. *Cân bằng của @rxn:sea-main đúng:* $z^2 = K\,x\,y$, với $K = K_1/K_2$.
2. *Độ kiềm không đổi:* $z + 2y = A$. Khí không mang điện tích đến.
3. *Cho $x$ tăng, và giả sử $y$ không giảm.* Khi đó theo 2, $z$ không thể tăng, vậy $z^2/y$ không thể tăng. Nhưng theo 1, $z^2/y = K x$, và số này đã tăng. Hai điều ấy mâu thuẫn. Vậy $y$ phải giảm.
4. *Giảm bao nhiêu?* Lấy một thay đổi nhỏ đến mức cộng được các phần trăm với nhau. Theo 1, hai lần phần trăm của $z$ bằng tổng các phần trăm của $x$ và $y$. Theo 2, phần $z$ tăng thêm gấp đôi phần $y$ mất đi. Thay điều thứ hai vào điều thứ nhất, và
$$ \frac{\Delta y}{y} = -\,\frac{1}{1 + 4y/z}\;\frac{\Delta x}{x}. $$ {#eq:sea-fall}
Với $y = 215$ và $z = 1776$, hệ số là $1/1{,}485 = 0{,}67$.
5. *Bây giờ đưa borate trở lại.* Giả sử $x$ tăng $q^2$ lần và $y$ đứng yên. Khi đó $K_1K_2 = h^2y/x$ nói rằng $h$ tăng $q$ lần, và $z = K_1x/h$ cũng tăng $q$ lần. Borate và hydroxide co lại, nhưng nhiều nhất là $q$ lần. Trong nước biển, $z$ là 1776 còn hai chất kia cộng lại là 98. Phần được lớn hơn phần mất rất nhiều, nên sẽ có nhiều điện tích hơn chỗ trong khoảng hở. Để điện tích giảm xuống, $h$ phải tăng thêm nữa, và khi đó $y = K_1K_2\,x/h^2$ nhỏ hơn trước. Carbonate vẫn giảm.
:::

::: lean der:sea-why-carbonate-falls
**Máy tính đã kiểm tra điều này.** Lean đã kiểm tra rằng carbonate giảm, khi borate có mặt trong sổ, và với thay đổi lớn hay nhỏ bất kì. Nó cần một điều kiện: lúc đầu, hydrogencarbonate phải ít nhất bằng borate, hydroxide và các proton tự do cộng lại. Trong biển nó nhiều gấp 18 lần. Lean không kiểm tra các phần trăm ở bước 4.
:::

Khi có borate trong sổ, hệ số là 0,62 chứ không phải 0,67, vì borate nhận một phần proton. Vậy hãy nhớ lấy một câu. **Không khí thêm 1 phần trăm carbon dioxide thì nước bớt 0,6 phần trăm carbonate.** Cũng trong thay đổi ấy, tổng lượng carbon tăng 0,10 phần trăm và pH giảm 0,0035.

Điều này trả lời câu hỏi ở trang mở đầu. Câu trả lời 2 nói rằng nhiều carbon hơn thì nhiều carbonate hơn. Nó sai dấu. @fig:sea-seesaw vẽ cả hai đường.

::: figure fig:sea-seesaw {fig=p2-13-seesaw width=1}
Carbon dioxide và carbonate khi tổng lượng carbon tăng mà độ kiềm giữ ở 2305 µmol/kg. Đường này lên thì đường kia xuống. Tính cho 25,75 °C.
:::

Có một cách nhớ ngắn. Lấy tổng $A = z + 2y$ trừ đi $C_\mathrm{T} = x + y + z$. Còn lại $y - x = A - C_\mathrm{T}$. (Ở đây $A$ là phần độ kiềm thuộc về carbon. Trong ví dụ, nó là 2206 chứ không phải 2305, vì borate và hydroxide giữ 98 kia. Vậy khoảng cách là $2206 - 2002 = 204$.) Khí đi vào làm $C_\mathrm{T}$ tăng. Nó để $A$ nguyên như cũ, hoặc khi nước có borate thì làm $A$ tăng, nhưng ít hơn một phần ba mức tăng của $C_\mathrm{T}$. Vậy khoảng cách mà carbonate hơn carbon dioxide hẹp lại. Trong hình, hai đường cong tiến lại gần nhau.

## Giảm đến đâu? {#sec:sea-how-far-down}

Bây giờ ta có thể theo chiếc vỏ sò qua thời gian. Giữ nước ở 25 °C, độ muối 35 và độ kiềm 2305 µmol/kg, và chỉ thay đổi không khí bên trên.

| $p\ce{CO2}$, µatm | khi nào | pH | carbonate, µmol/kg | $\Omega$ |
| --- | --- | --- | --- | --- |
| 282 | không khí năm 1800 | 8,16 | 262 | 4,2 |
| 330 | biển gần Hawaii năm 1988 | 8,11 | 239 | 3,8 |
| 406,5 | cũng nơi ấy năm 2023 | 8,04 | 211 | 3,3 |
| 560 | gấp đôi không khí năm 1800 | 7,92 | 170 | 2,7 |
| 800 | nếu cứ tiếp tục | 7,79 | 132 | 2,1 |

Cả đường cong nằm trong @fig:sea-omega-against-co2.

::: figure fig:sea-omega-against-co2 {fig=p2-13-omega-against-co2 width=1}
Độ bão hoà của nước biển ấm theo lượng carbon dioxide ở trên nó, tính ở 25 °C. Trong dải đỏ, aragonite tan. Đường cong gặp dải ấy ở gần 1970 µatm.
:::

Đường cong nói hai điều. Điều thứ nhất làm ta yên lòng: trong nước ấm, không khí phải có hơn bốn lần lượng carbon dioxide ngày nay thì vỏ sò mới tan. Điều thứ hai thì không: từ năm 1800 đến năm 2023, độ bão hoà đi từ 4,2 xuống 3,3, vậy một phần năm của nó đã mất. (Nước thật năm 2023 ấm hơn 25 °C một chút, và vì thế ví dụ ở trên cho 3,4.)

Mà nước ấm là trường hợp thuận lợi nhất. Nước lạnh giữ được nhiều khí hơn. Đặt cũng thứ nước ấy ở 2 °C dưới không khí ngày nay, mô hình cho $\Omega = 1{,}4$. Đó là điều các con tàu gặp: ở nhiều nơi gần hai cực, mặt nước có độ bão hoà dưới 1,5 [@jiang2015]. Ở đó chỗ dư còn lại rất nhỏ.

## Vỏ sò ra sao khi độ bão hoà gần 1? {#sec:sea-near-one}

Gần Nam Cực có những con bướm biển, loài ốc nhỏ biết bơi. Con non chỉ dài 0,3 mm. Vỏ của chúng làm bằng aragonite. Các nhà nghiên cứu đã thả những con đang sống vào những loại nước có độ bão hoà khác nhau và xem vỏ của chúng sau 14 ngày [@bednarsek2014]. @fig:sea-shell-loss là kết quả.

::: figure fig:sea-shell-loss {fig=p2-13-shell-loss width=1}
Bao nhiêu phần của vỏ đã mất sau 14 ngày, theo ước lượng của các tác giả. Các thanh cho một độ lệch chuẩn. Số liệu lấy từ bảng thứ hai của Bednaršek và các tác giả khác [@bednarsek2014].
:::

Không ai cân được phần đã mất của một chiếc vỏ nhỏ như vậy. Các nhà nghiên cứu nhìn nó bằng kính hiển vi điện tử và đo xem bao nhiêu phần bề mặt bị hỏng. Phần mất được tính từ diện tích ấy, với một độ sâu mà họ giả định.

Hãy nhìn cột ở giữa. Khi độ bão hoà khoảng 1, quy tắc của ta nói rằng không có gì xảy ra. Vậy mà 7 phần trăm của vỏ đã mất, với sai số 4. Một phần có thể là do nước, vì độ bão hoà của nó lên xuống, $1{,}06 \pm 0{,}2$, và có lúc xuống dưới 1. Các tác giả nhìn thấy một phần khác. Quy tắc nói về toàn bộ khối nước và một tinh thể sạch. Vỏ của một con vật sống có những chỗ yếu, và nước nằm giữa các lớp vỏ không phải là nước trong chai. Quy tắc chỉ cho bạn nên nhìn vào đâu. Nó không nói hết mọi điều về một con vật. Xây vỏ trong thứ nước như thế cũng vất vả hơn, và trong $\Omega$ không có gì nói về việc ấy.

## Nơi vỏ sò đã tan từ lâu {#sec:sea-deep}

Muốn thấy một chiếc vỏ sò tan, bạn không phải chờ thêm một thế kỉ. Bạn có thể để nó chìm xuống. Ngày 28 và 29 tháng 12 năm 2023, con tàu đóng các chai của nó ở 15 độ sâu, xuống đến tận đáy [@hotbottles2025]. Từ hai số đếm của mỗi chai, chúng tôi tính $\Omega$. Lần này các hằng số còn cần cả áp suất [@orr2015]. @fig:sea-depth-profile là đường đi xuống.

::: figure fig:sea-depth-profile {fig=p2-13-depth-profile width=1}
Độ bão hoà của aragonite bên dưới con tàu ở chuyến đi 348 [@hotbottles2025]. Bên trái là kilômét trên cùng, bên phải là cả quãng đường xuống đáy. Trong dải đỏ, aragonite tan. Một dbar của máy đo được coi là một mét.
:::

Xuống đến 100 mét, nước được trộn đều, và mọi thứ như ở mặt biển. Sau đó độ bão hoà giảm, và nó đi qua 1 ở khoảng 460 mét. Từ đó trở xuống, nó khoảng 0,6. Một chiếc vỏ sò chìm quá độ sâu ấy thì nằm trong thứ nước làm nó tan dần.

Vì sao dưới đó lại khác đến thế? Có ba nguyên nhân cùng tác động. Hãy theo chai nước ở 600 mét. Ở 25 °C, dưới không khí năm 1800, thứ nước này sẽ có $\Omega = 4{,}2$.

*Lạnh.* Nước ở đó chỉ 5,5 °C, và lần cuối còn ở mặt biển, nước lạnh ấy đã nhận nhiều khí hơn. Cũng dưới không khí cũ ấy, điều này đưa $\Omega$ xuống 2,2.

*Hơi thở.* Mọi sinh vật chết ở phía trên đều chìm xuống và bị ăn trên đường đi, và những con vật ăn chúng thở ra carbon dioxide, khí này ở lại đó. Vẫn là phản ứng chính của chúng ta, nhưng do hơi thở chứ không do ống khói. Với lượng carbon mà con tàu tìm thấy trong chai, $\Omega$ là 0,7.

*Áp suất.* Các ion đã tan cùng với nước quanh chúng chiếm ít chỗ hơn chất rắn, nên áp suất cao giúp chất rắn tan. Ở 600 mét điều này làm được ít, từ 0,69 xuống 0,61. Ở 4500 mét thì nó quyết định: không có áp suất, $\Omega$ ở đó sẽ là 1,2, còn có áp suất thì là 0,5.

Vậy biển có một cái sàn cho vỏ sò, một độ sâu mà bên dưới đó chúng không còn lâu. Khi thêm khí đi vào từ phía trên, cái sàn ấy dâng lên.

::: check chk:the-shell
1. Một thứ nước có 10,3 mmol/kg calcium và 60 µmol/kg carbonate. $\Omega$ của aragonite có trên 1 không, ở 25 °C, nơi $K_\mathrm{sp} = 6{,}48\times10^{-7}$?
2. Carbon dioxide của không khí tăng 5 phần trăm. Lượng carbonate thay đổi khoảng bao nhiêu?
3. Vì sao $\Omega$ ở ngoài khơi hầu như không phụ thuộc vào calcium, dù calcium có trong công thức của nó?
4. Ở bước 3 của chứng minh, định luật nào không cho $z$ tăng?
:::
