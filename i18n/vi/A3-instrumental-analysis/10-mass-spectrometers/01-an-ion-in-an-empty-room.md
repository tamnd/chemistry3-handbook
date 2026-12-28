---
title: Một ion trong căn phòng trống
source: content/A3-instrumental-analysis/10-mass-spectrometers/01-an-ion-in-an-empty-room.md
source_hash: db9086b0
translator: agent:vi-2026-12
reviewed_by: ""
---

## Lại năm cái hộp {#sec:msp-five-boxes}

Máy đo nào trong tập này cũng có nguồn, mẫu, bộ chọn, đầu dò và con số. Ở đây thứ tự hơi khác: mẫu đến trước, và nguồn tác động lên mẫu.

::: definition def:msp-mass-spectrometer (Máy đo phổ khối lượng) {lean="none: tên của một thiết bị"}
**Máy đo phổ khối lượng** là thiết bị tạo ra ion từ một mẫu, phân loại chúng trong một căn phòng trống theo khối lượng tính cho mỗi điện tích, rồi đếm chúng.
:::

Ba động từ: tạo ra, phân loại, đếm. Hãy nhớ thêm một điều. Máy này làm các ion *chuyển động*, và nó không đặt cái gì lên cân cả. Trong nó không có đĩa cân, cũng không có lò xo. Tất cả những gì nó biết là một ion chuyển động thế nào khi bị một điện trường kéo.

Vì thế, với thiết bị này, một phân tử không mang điện coi như không tồn tại. Phân tử ấy trôi qua căn phòng, rồi bị bơm hút đi.

## Trống là trống đến mức nào? {#sec:msp-how-empty}

Trên đường đi, ion không được va vào cái gì. Mỗi va chạm làm nó lệch hướng hoặc làm nó vỡ. Vậy trong một chất khí, một hạt bay được bao xa thì đụng phải hạt tiếp theo?

::: figure fig:msp-crowded-and-empty {fig=a3-10-crowded-and-empty width=1}
Cùng một ion trong không khí và trong chân không. Trong không khí nó bị xô hết bên này sang bên kia, và không đi được xa. Trong ống trống nó bay thẳng một mạch.
:::

Hãy hình dung phân tử là một cái đĩa đang bay. Một phân tử khác bị đụng khi tâm của nó nằm trong một diện tích $\sigma$ nào đó quanh đường bay. Với các phân tử nhỏ, diện tích này khoảng 0,5 nm². Bây giờ cho phân tử bay một quãng $\ell$. Nó quét ra một cái ống có thể tích $\sigma\ell$. Nếu trong một mét khối có $n$ phân tử, thì trong cái ống này có $n\sigma\ell$ phân tử. Va chạm đầu tiên xảy ra khi số ấy vào khoảng 1. Trong chất khí, mọi phân tử đều chuyển động, nên có thêm một hệ số là căn bậc hai của 2. Với $n = p/k_\mathrm{B}T$, quãng đường tự do trung bình là

$$ \ell = \frac{k_\mathrm{B}T}{\sqrt{2}\,\sigma\,p} . $$ {#eq:msp-mean-way}

Nó tỉ lệ nghịch với áp suất. Những thứ khác trong công thức không thay đổi được bao nhiêu.

::: example ex:msp-mean-way (Từ căn phòng đến chân không)
Ở 25 °C, với $\sigma = \qty{0.50}{nm^2}$, một phân tử bay được bao xa giữa hai lần va chạm: trong không khí ở $10^5$ Pa, và ở $10^{-3}$ Pa?

*Trong không khí.* $k_\mathrm{B}T = \qty{1.381e-23}{J/K} \times \qty{298}{K} = \qty{4.12e-21}{J}$. Vậy
$$ \ell = \frac{\qty{4.12e-21}{J}}{\qty{1.414}{} \times \qty{0.50e-18}{m^2} \times \qty{1e5}{Pa}} = \qty{5.8e-8}{m} . $$
Tức là 58 nm, chưa bằng một phần nghìn bề dày của sợi tóc.

*Trong chân không.* Áp suất nhỏ đi $10^8$ lần, nên quãng đường dài gấp $10^8$: 5,8 m.

*Con số này tốt đến đâu?* Một bảng ghi 68 nm cho không khí [@wikipediameanfreepath2026]. Diện tích $\sigma$ là một ước lượng, và mỗi kiểu va chạm có một diện tích khác nhau. Ở đây ta chỉ cần đúng luỹ thừa của mười.
:::

::: definition def:msp-vacuum (Chân không) {lean="none: định nghĩa một từ, không có gì để chứng minh"}
**Chân không** là một khoảng không gian có ít chất khí đến mức quãng đường trung bình giữa hai va chạm dài hơn chính khoảng ấy.
:::

Đây là định nghĩa dùng cho mục đích của ta. "Trống" không có nghĩa là không còn gì ở đó. Ở $10^{-3}$ Pa, một mililít vẫn chứa $2{,}4 \times 10^{11}$ phân tử. Đám đông vẫn là đám đông, nhưng khoảng trống giữa các thành viên đã rộng ra.

::: figure fig:msp-mean-way-against-pressure {fig=a3-10-mean-way-against-pressure width=1}
Quãng đường tự do trung bình theo áp suất, tính từ @eq:msp-mean-way. Cả hai trục đi theo luỹ thừa của mười. Đường nét đứt là một cái ống dài một mét.
:::

Quãng đường trung bình 5,8 m có đủ cho một cái ống dài 1 m không? Trung bình thì vẫn chỉ là trung bình, và có những ion va chạm sớm hơn. Phần ion đi hết ống mà không va chạm là $\mathrm{e}^{-1/5{,}8} = 0{,}84$. Vậy trong 100 ion có 84 ion bay yên ổn. Ở $10^{-2}$ Pa thì còn 18 trên 100, và ở 0,1 Pa thì trong mười triệu ion không còn ion nào.

::: check chk:msp-empty
Dùng @fig:msp-check-how-empty.

1. Trong ba áp suất được đánh dấu, áp suất nào đủ tốt cho một cái ống dài 1 m, và áp suất nào đủ tốt cho một buồng dài 1 cm?
2. Một chỗ rò nhỏ làm áp suất trong ống tăng từ $10^{-3}$ lên $10^{-2}$ Pa. Bây giờ quãng đường tự do trung bình dài bao nhiêu?
3. Một người bạn nói: "Cái bơm hút các ion về phía đầu dò." Bạn trả lời thế nào?
:::

::: figure fig:msp-check-how-empty {fig=a3-10-check-how-empty width=1}
Dùng cho @chk:msp-empty. Ba áp suất trên đường biểu diễn quãng đường tự do trung bình.
:::

## Hai cách tạo ra một ion {#sec:msp-two-sources}

Phân tử caffeine không mang điện. Cái hộp thứ nhất phải cho nó một điện tích.

::: figure fig:msp-knock-or-spray {fig=a3-10-knock-or-spray width=1}
Hai loại nguồn. Bên trái, một electron bay nhanh gặp một phân tử trong căn phòng trống. Bên phải, một giọt mang điện nhỏ dần ở lối vào, cho đến khi các ion rời khỏi nó.
:::

**Đánh bật.** Bạn đã biết cách này từ @sec:mas-ionise.

::: definition def:msp-electron-ionization (Ion hoá bằng electron) {lean="none: tên của một quá trình"}
Trong **ion hoá bằng electron**, một electron bay nhanh đập vào một phân tử khí trong chân không và đánh bật một electron ra khỏi phân tử. Ion tạo thành có điện tích +1, và nó hay bị vỡ.
:::

Các electron có 70 eV, nhiều hơn hẳn năng lượng giữ một liên kết. Vì thế phân tử hay vỡ, lần nào cũng vỡ theo cách gần giống nhau, và người ta so được các mảnh của nó với một thư viện phổ. Với nguồn này, chất cần đo phải ở thể khí. Nguồn này hợp với một máy sắc kí khí đứng phía trước.

**Phun.** Nhiều chất không chuyển thành khí được. Chúng cháy hoặc vỡ ra trước, như đường trong chảo. Với chúng có một cách thứ hai. Dung dịch chảy ra từ một cái kim mảnh. Giữa kim và lối vào của máy có một điện áp vài nghìn vôn. Điện áp ấy kéo chất lỏng thành một hình nón nhọn, và từ mũi nhọn những giọt nhỏ bay đi. Mỗi giọt mang nhiều ion dương hơn ion âm.

::: definition def:msp-electrospray (Phun điện tích) {lean="none: tên của một quá trình"}
Trong **phun điện tích**, một điện áp kéo dung dịch thành những giọt nhỏ mang điện. Các giọt khô dần trong một chất khí, và ion của chất tan còn lại.
:::

Chuyện gì xảy ra với một giọt đang khô? Nó mất các phân tử nước mà vẫn giữ các điện tích. Các điện tích lại gần nhau hơn mãi và đẩy nhau. Có một giới hạn, và Lord Rayleigh đã tính ra nó vào năm 1882. Quá giới hạn ấy, giọt phóng ra những tia mảnh gồm các giọt còn nhỏ hơn nữa. Việc này cứ tiếp diễn cho đến khi các ion đứng riêng trong chất khí [@wikipediaelectrospray2026]. Về bước cuối cùng có hai mô hình, và với các phân tử nhỏ thì phần lớn các nhà nghiên cứu cho rằng ion tự rời khỏi giọt.

Ion mà bạn tìm thấy không phải là phân tử thiếu một electron. Trong nước có một ít acid thì có nhiều ion $\ce{H+}$, và một ion trong số đó bám vào caffeine:

$$ \ce{C8H10N4O2 + H+ -> C8H11N4O2+} . $$ {#eq:msp-protonated}

Khối lượng của nó là khối lượng của phân tử cộng với khối lượng của một proton, tức là 195,0877. Không có gì bị đánh bật ra, và nó hầu như không vỡ. Một phân tử lớn có thể nhận mười hay hai mươi proton. Khi ấy $m/z$ của nó nhỏ, tuy khối lượng của nó thì không nhỏ.

::: example ex:msp-count-the-charges (Một khối lượng, nhiều vị trí)
Một chất mô hình có khối lượng 5000,0 u. Khi phun, nó nhận 4, 5 hoặc 6 proton (mỗi proton 1,0073 u). Các pic của nó ở đâu?

Với bốn proton là $(5000{,}0 + 4 \times 1{,}0073)/4 = 1251{,}0$. Với năm proton là 1001,0, và với sáu proton là 834,3.

Nếu không biết khối lượng, làm sao đếm được số điện tích? Hãy nhìn các đồng vị. Phân tử có một ¹³C nặng hơn 1,003 u. Với năm điện tích, bước ấy trên trục là 0,20. Vậy một bước 0,20 nói rằng "năm điện tích".
:::

## Mỗi phút một chai hơi nước {#sec:msp-pumps}

Bộ phận phun nằm trong không khí của căn phòng. Bộ phân tích nằm trong chân không. Giữa chúng có một cái cửa phải để mở.

::: example ex:msp-water-becomes-vapour (Một dòng nước nhỏ)
Mỗi phút, một máy sắc kí lỏng đưa 0,2 mL nước vào bộ phận phun. Ở 25 °C và áp suất thường, đó là bao nhiêu hơi nước?

0,2 mL nước là 0,2 g, tức là $0{,}2/18{,}0 = 0{,}0111$ mol. Ở đây một mol khí chiếm 24,5 L. Vậy dòng nước ấy trở thành $0{,}0111 \times 24{,}5 = 0{,}272$ L hơi nước, tức là 272 mL mỗi phút.
:::

::: figure fig:msp-drop-becomes-a-cloud {fig=a3-10-drop-becomes-a-cloud width=1}
Một giọt nước bên cạnh lượng hơi nước mà nó trở thành ở 25 °C và áp suất thường. Các thể tích được vẽ đúng tỉ lệ, 1 so với 1360.
:::

Không cái bơm nào vừa nhận hết chừng ấy hơi vào chân không vừa giữ được chân không.

::: example ex:msp-pump (Bơm phải mạnh đến đâu?)
Mỗi phút chỉ có 1 mL khí (đo ở áp suất thường) lọt qua cửa. Một cái bơm phải giữ áp suất ở $10^{-3}$ Pa. Trong một giây nó phải hút bao nhiêu lít?

Lượng khí tỉ lệ với $pV$. Trong một giây có $\qty{101325}{Pa} \times \qty{1e-6}{m^3}/60 = \qty{1.69e-3}{Pa.m^3}$ đi vào. Ở $10^{-3}$ Pa, lượng này chiếm 1,69 m³. Vậy mỗi giây bơm phải hút 1700 L.

Nếu cả 272 mL đều lọt vào thì sẽ là 460 000 L mỗi giây, bằng không khí của một hội trường lớn. Vì thế phần lớn hơi nước phải ở lại bên ngoài.
:::

Khi một cái bơm không đủ thì làm thế nào? Người ta dùng nhiều bơm, cái này nối sau cái kia. Cái cửa là một lỗ nhỏ như lỗ kim. Sau nó là một căn phòng nhỏ đầu tiên, nơi một cái bơm đơn giản và khoẻ hút đi gần hết khí. Các điện trường dẫn các ion đến lỗ tiếp theo. Ở đó có căn phòng thứ hai, cái bơm thứ hai, và cứ thế. Áp suất giảm dần từ phòng này sang phòng kia, còn các ion thì đi tiếp.

::: figure fig:msp-three-pumps-in-a-row {fig=a3-10-three-pumps-in-a-row width=1}
Từ không khí của căn phòng đến bộ phân tích. Các áp suất là những số tròn do chúng tôi chọn, và mỗi máy có áp suất của riêng nó. Quãng đường ghi dưới mỗi phòng là quãng đường tự do trung bình ở đó.
:::

Ở đây bạn thấy chỗ yếu của thiết bị này. Kim, bộ phận phun và cái lỗ đầu tiên là những chỗ mà mẫu chạm vào. Muối từ mẫu đọng lại ở đó thành một lớp cặn. Bộ phân tích phía sau chúng thì sạch suốt nhiều năm. Nếu tín hiệu yếu đi từng ngày, hãy xem cái cửa trước.

**Hộp nào?** Một máy đo phổ khối lượng cho thấy một pic nhỏ ở 18 và một pic nhỏ ở 28, khi chưa có mẫu nào cả. Đó là gì? Đó là khối lượng của nước và của nitơ. Căn phòng không bao giờ trống hẳn: nước còn thoát ra từ thành phòng suốt nhiều ngày, và không khí lọt vào qua mỗi chỗ rò nhỏ. Người quen máy sáng nào cũng nhìn hai vạch này. Nếu 28 và 32 cùng cao lên thì có một chỗ rò, và lỗi không nằm ở mẫu.
