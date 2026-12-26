---
title: Ánh sáng từ một tinh thể
source: content/E1-chemistry-of-everyday-things/11-batteries-lamps-and-screens/03-light-from-a-crystal.md
source_hash: 919492d4
translator: agent:vi-2026-12
reviewed_by: ""
---

Suốt một trăm năm, đèn là một vật nóng. Ngọn lửa thì nóng, và sợi dây trong bóng đèn cũ cũng nóng. Muốn sợi dây sáng hơn, bạn làm nó nóng hơn, cho đến khi nó chảy ra. Bóng đèn ở đầu chương làm một việc khác. Nó phát sáng mà không cần nóng đỏ, từ một tinh thể nhỏ như hạt muối.

::: remark rem:led-from-zero-light (Từ số không: ánh sáng đi thành từng phần)
Ánh sáng là sóng, và độ dài của sóng là màu của nó. Ánh sáng xanh lam ở gần 450 nm, xanh lục gần 530 nm, vàng gần 580 nm và đỏ gần 650 nm.

Ánh sáng đi thành từng phần gọi là photon, và sóng càng ngắn thì một photon càng có nhiều năng lượng.
:::

@fig:led-three-kinds-of-lamp cho thấy ba loại đèn mà bạn có thể còn gặp ở nhà. Trong bóng đèn sợi đốt, một sợi dây mảnh được làm nóng cho đến khi nó rực lên. Trong đèn ống, thẳng hoặc gập lại, một chất khí có chút thuỷ ngân phát ra ánh sáng mà mắt không thấy, rồi lớp bột trắng trên thuỷ tinh đổi nó thành ánh sáng mà mắt thấy được. Trong loại thứ ba, một tinh thể phát sáng. Nó tên là đi-ốt phát quang, viết tắt theo tiếng Anh là LED.

::: figure fig:led-three-kinds-of-lamp {fig=e1-11-three-kinds-of-lamp width=1}
Ba cách làm ra ánh sáng từ dòng điện. Hình vẽ cho thấy phần phát sáng; tinh thể được vẽ to hơn thật rất nhiều.
:::

## Một electron rơi xuống một bậc {#sec:led-step}

Trong kim loại, electron đi lại tự do. Trong thuỷ tinh, chúng không đi đâu được. Tinh thể của đèn LED ở giữa hai thứ ấy. Electron của nó có thể ở tầng dưới hoặc ở tầng trên, còn giữa hai tầng thì không có gì để chúng đứng lên. Khoảng cao trống không ấy là *bậc* (@fig:led-step-in-a-crystal).

::: figure fig:led-step-in-a-crystal {fig=e1-11-step-in-a-crystal width=1}
Hai tầng của một tinh thể. Ở một bên, dòng điện đưa electron vào tầng trên, còn ở bên kia nó lấy electron khỏi tầng dưới. Chỗ hai bên gặp nhau, một electron rơi xuống, và một photon đi ra.
:::

Dòng điện nâng electron lên tầng trên và để lại những chỗ trống ở tầng dưới. Chúng gặp nhau ở giữa. Một electron rơi vào một chỗ trống, và năng lượng của cú rơi rời khỏi tinh thể thành một photon. Một electron, một bậc, một photon.

Vậy độ cao của bậc quyết định màu sắc. Bậc cao cho photon nhiều năng lượng, và đó là ánh sáng xanh lam. Bậc thấp cho màu đỏ. Nếu bậc còn thấp hơn nữa thì ánh sáng là hồng ngoại, và không mắt nào thấy nó. Bóng đèn trong bộ điều khiển từ xa hoạt động như thế.

Ta đo bậc bằng electronvôn, eV. Một electronvôn là năng lượng mà một electron nhận từ một viên pin một vôn. Khi đó chỉ cần một con số là đủ. Lấy 1240 chia cho năng lượng tính bằng eV thì ra bước sóng tính bằng nm. Lấy 1240 chia cho bước sóng thì trở lại năng lượng.

::: example ex:led-step (Từ sóng đến bậc)
Một photon của ánh sáng xanh lam có bước sóng 450 nm thì có bao nhiêu năng lượng? Còn một photon của ánh sáng vàng ngả lục 560 nm, chỗ giữa của những gì mà lớp bột ở @sec:led-powder phát ra?
$$ \frac{1240}{450} = \qty{2.76}{} \qquad\text{và}\qquad \frac{1240}{560} = \qty{2.21}{}. $$
Photon xanh lam có 2,76 eV và photon vàng có 2,21 eV. Vậy đèn LED xanh lam cần một bậc khoảng 2,8 eV. Nó không sáng được bằng một viên pin 1,5 vôn, vì viên pin như thế chỉ cho mỗi electron 1,5 eV.

Bây giờ đi ngược lại. Một tinh thể có bậc 1,9 eV. Nó có màu gì?
$$ \frac{1240}{\qty{1.9}{}} = 653 $$
Sóng dài 653 nm, và ánh sáng có màu đỏ.
:::

Hãy thử các độ cao khác trong @fig:led-height-to-colour.

::: figure fig:led-height-to-colour {fig=e1-11-height-to-colour width=1 interactive=step-to-colour}
Bốn bậc và ánh sáng đi ra từ chúng. Bước sóng là 1240 chia cho độ cao tính bằng eV.
:::

Ai chọn độ cao? Nhà hoá học chọn, bằng các nguyên tử của tinh thể. Gallium và nitơ tạo ra một tinh thể có bậc 3,4 eV, và ánh sáng của nó là tử ngoại. Nếu thay một số nguyên tử gallium bằng indium thì bậc thấp xuống, và ánh sáng đi xuống vùng xanh lam [@nobelphysics2014background].

## Ba mươi năm cho một màu {#sec:led-blue}

Đèn LED đỏ đã có từ lâu. Chúng ra đời cuối những năm 1950, rồi đến đèn xanh lục. Người ta biết từ sớm còn thiếu gì: không có xanh lam thì không có trắng. Nhưng xanh lam cần một bậc cao, và tinh thể có bậc ấy không chịu mọc cho tốt. Nhiều phòng thí nghiệm đã thử mà không thành công.

@fig:led-why-blue-was-hard kể lại câu chuyện. Năm 1986, Isamu Akasaki và Hiroshi Amano nuôi được một tinh thể gallium nitride tốt, trên một lớp mỏng của một tinh thể khác. Shuji Nakamura tìm ra một cách của riêng mình. Năm 1992, ánh sáng xanh lam rực rỡ đã có, và năm 2014 cả ba nhận giải Nobel Vật lí [@nobelphysics2014]. Màu từng bị thiếu nay ở trong hầu hết các bóng đèn trắng và hầu hết các màn hình.

::: figure fig:led-why-blue-was-hard {fig=e1-11-why-blue-was-hard width=1}
Từ đỏ đến xanh lam mất hơn ba mươi năm [@nobelphysics2014].
:::

## Năng lượng đi đâu {#sec:led-energy}

Một sợi dây nóng sáng cho đủ loại sóng cùng một lúc, và phần lớn quá dài đối với mắt. Bạn cảm thấy chúng như hơi ấm. Cứ 100 phần năng lượng đi vào bóng đèn sợi đốt thì chỉ khoảng 4 phần đi ra thành ánh sáng. Những đèn LED trắng tốt nhất năm 2014 cho lại hơn 50 phần [@nobelphysics2014background]. @fig:led-energy-of-a-lamp so sánh chúng. (Ở nơi khác bạn có thể đọc thấy 10 phần cho bóng đèn sợi đốt [@doelighting2021]. Điều đó tuỳ vào việc người ta còn tính những gì là ánh sáng.)

::: figure fig:led-energy-of-a-lamp {fig=e1-11-energy-of-a-lamp width=1}
Trong 100 phần năng lượng, bao nhiêu phần thành ánh sáng [@nobelphysics2014background]? Đèn LED ở đây là một trong những đèn tốt nhất năm 2014, làm trong phòng thí nghiệm. Bóng đèn ở cửa hàng thì thấp hơn.
:::

Đèn LED cũng ấm lên, vì phần không thành ánh sáng thì thành nhiệt. Phần ấy ít, nhưng nó dồn cả vào một tinh thể bé xíu. Vì vậy tinh thể nằm trên một miếng kim loại, và kim loại đưa nhiệt đi.

Nhìn vào nó có an toàn không? Điểm sáng của đèn LED thì nhỏ, và người ta hay nhìn lâu hơn mức nên nhìn. Không ai nhìn gần vào một đèn LED để trần hay vào đèn chiếu sáng của điện thoại. Hãy nhìn vào vật mà đèn chiếu sáng.

## Bóng đèn cũ có thuỷ ngân {#sec:led-broken-lamp}

Nhiều nhà vẫn còn một bóng đèn huỳnh quang thẳng hoặc một bóng gập lại, từng được bán với tên đèn tiết kiệm điện. Trong đó có nhiều nhất khoảng 5 mg thuỷ ngân. Một nhiệt kế thuỷ ngân kiểu cũ có nhiều gấp khoảng một trăm lần [@poisoncontrolcfl2026]. Khi thuỷ tinh còn nguyên thì không có thuỷ ngân nào ra ngoài. Đèn LED thì không có thuỷ ngân.

::: pitfall pit:led-broken-tube (Khi một bóng đèn ống hay đèn tiết kiệm điện bị vỡ)
Một ít thuỷ ngân bay ngay vào không khí trong phòng. Vì thế trung tâm chống độc dặn làm theo thứ tự này [@poisoncontrolcfl2026]: mọi người ra khỏi phòng, mở cửa sổ, và tắt máy sưởi hay máy lạnh có thổi gió. Sau 15 phút, một người lớn nhặt các mảnh vỡ bằng giấy cứng, băng dính và khăn giấy ẩm. Không dùng chổi, và lúc đầu không dùng máy hút bụi. Tất cả vào một cái lọ hay một cái túi đậy kín được, rồi ra khỏi nhà. Sau đó rửa tay. Nơi thu gom rác ở nơi bạn ở biết cái túi phải đi đâu. Trung tâm nói rằng mối nguy từ một bóng đèn vỡ là nhỏ. @fig:led-broken-lamp có thứ tự ấy bằng hình.
:::

::: figure fig:led-broken-lamp {fig=e1-11-broken-lamp width=1}
Thứ tự việc làm sau khi một bóng đèn ống cũ bị vỡ, theo lời dặn của trung tâm chống độc [@poisoncontrolcfl2026]: trước hết ra ngoài, rồi thoáng khí, rồi chờ, rồi mới nhặt.
:::

::: check chk:light-from-a-crystal
1. Một tinh thể có bậc 2,3 eV. Sóng ánh sáng của nó dài bao nhiêu, và đó là màu gì?
2. Vì sao một tinh thể có bậc 1,2 eV trông tối, dù nó đang phát sáng?
3. Bóng đèn sợi đốt và đèn LED cho ánh sáng như nhau. Sau một giờ bạn chạm được vào bóng nào, và năng lượng của bóng kia đã đi đâu?
4. Một bóng đèn tiết kiệm điện cũ rơi xuống sàn và vỡ. Việc gì đến trước: máy hút bụi, cửa sổ hay cái hót rác?
:::
