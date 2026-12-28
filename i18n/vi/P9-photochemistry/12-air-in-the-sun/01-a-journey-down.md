---
title: Chuyến đi xuống
source: content/P9-photochemistry/12-air-in-the-sun/01-a-journey-down.md
source_hash: 9faa8d1b
translator: agent:vi-2026-12
reviewed_by: ""
---

Một thang máy đi xuống qua một toà nhà cao, và ở mỗi tầng có vài người ra. Khi cửa mở ở tầng dưới cùng, bạn đếm xem còn lại những ai. Thang máy của chúng ta là một chùm ánh nắng, và người trong đó là các photon. *Ai ra trước tiên?*

## Bốn tầng {#sec:chp-four-floors}

Trong không khí sạch một photon làm được gì? Gần như toàn bộ không khí là nitơ và oxygen, và cả hai không nhận ánh sáng nhìn thấy. Vì thế bạn nhìn xuyên được qua một kilômét không khí. Tia tử ngoại thì khác. Bảng đi từ sóng ngắn nhất đến sóng dài nhất.

| Ánh sáng | Ai nhận | Điều xảy ra với phân tử |
| :--- | :--- | :--- |
| dưới 100 nm | nitơ, ở rất cao | mất một electron hoặc vỡ ra |
| 100 đến 200 nm | oxygen, ở trên cao | vỡ thành hai nguyên tử |
| 200 đến 242 nm | oxygen và ozone cùng nhau | cả hai đều vỡ |
| 242 đến 310 nm | chỉ ozone | vỡ ra |
| 310 đến 400 nm | gần như không ai | phần lớn ánh sáng đến mặt đất |

Hai dòng đầu là kiến thức phổ biến mà chúng tôi lấy từ một bách khoa toàn thư [@wikipediaozonelayer2026]. Với các dòng khác chúng tôi có các số đo [@wmo1985], và từ đây trở đi chúng tôi dùng chúng. Bảng ánh nắng của chúng tôi bắt đầu ở 175 nm, nên câu chuyện dưới đây cũng bắt đầu ở đó.

::: figure fig:chp-four-floors {fig=p9-12-four-floors width=1}
Bốn tầng của không khí, và ở mỗi tầng ai nhận ánh sáng nào. Các mũi tên kết thúc ở độ cao mà 63 phần trăm của một màu đã mất. Tính cho một ngày trung bình, với Mặt Trời ở ngay trên đỉnh đầu. Khí ghi ở mỗi tầng chỉ là khí nhận ánh sáng, vì nitơ và oxygen thì ở đâu cũng có.
:::

Hãy nhìn dòng thứ ba và thứ tư. Ozone chỉ là một chút xíu. Trong một triệu phân tử không khí, tính cả cột, chưa đến một phân tử là ozone. Vậy mà từ 242 nm trở đi một mình nó làm hết công việc, và không ai làm thay. Oxygen không làm được, vì photon 250 nm quá nhỏ để làm vỡ nó. Có đúng thế không? Chúng ta hãy tính.

::: example ex:chp-break-oxygen (Photon nào làm vỡ oxygen?)
Liên kết trong $\ce{O2}$ giá 498,3 kJ/mol ở 25 °C [@demore1997]. Một photon trả nổi giá ấy cho đến bước sóng nào?

*Đoán trước đã.* Liên kết O-H ở Chương 1 cần 258 nm, mà liên kết này bền hơn. Vậy sóng phải ngắn hơn một chút.

*Tính.* Một mol photon có $119\,627/\lambda$ kilôjun, theo @eq:mea-mole-of-photons. Vậy
$$ \lambda = \frac{\qty{119627}{}}{\qty{498.3}{}} = \qty{240.1}{}\ \text{nm}. $$

*Nhưng sách ghi 242 nm.* Cả hai đều đúng. Nhiệt 498,3 kJ/mol được tính giữa các khí ấm. Một phân tử đứng yên cần ít hơn một chút, và một phân tử ấm mang sẵn vài kilôjun của mình. 242 nm là 494,3 kJ/mol, nên hai con số chỉ cách nhau 4 kJ/mol. Như thế là chưa đến một phần trăm. Một giới hạn như vậy là một con dốc chứ không phải một vách đá.

*Điều này có nghĩa là gì.* Một tầng của toà nhà do một liên kết cai quản. Nếu liên kết trong oxygen yếu hơn một phần năm, ánh sáng 300 nm đã làm vỡ được nó. Khi ấy ở dưới thấp sẽ có nhiều ozone hơn hẳn, và một bầu không khí khác.
:::

::: check chk:chp-floors
1. Một photon 230 nm đi vào từ trên cùng. Hai khí nào có thể nhận nó?
2. Một photon 280 nm gặp một phân tử $\ce{O2}$. Điều gì xảy ra?
3. Vì sao bảng không ghi rằng nitơ nhận ánh sáng 220 nm? Liên kết trong $\ce{N2}$ cần 945 kJ/mol.
:::

## Số ít làm được nhiều {#sec:chp-few-can}

Chúng ta đang nói về bao nhiêu photon? Hãy lấy một xentimét vuông ở trên cùng của không khí, ngay dưới Mặt Trời, và đếm trong một giây.

::: example ex:chp-few-can (Bao nhiêu photon đủ lớn?)
Bảng ánh nắng có 158 dải từ 175 đến 852 nm [@wmo1985]. Chúng tôi cộng các dải ở dưới một giới hạn. Trong một giây, bao nhiêu photon có thể làm vỡ $\ce{O2}$, và bao nhiêu photon có thể làm vỡ ozone theo cách của Mục 4, cách cần khoảng 310 nm?

*Tính.* Dưới 242 nm có $1{,}7\times 10^{14}$. Dưới 310 nm có $2{,}7\times 10^{15}$. Trong ánh sáng nhìn thấy, từ 400 đến 700 nm, có $1{,}5\times 10^{17}$.

*Các phần.* Cứ mỗi photon làm vỡ được oxygen thì có 16 photon dưới 310 nm, và khoảng 850 photon trong ánh sáng nhìn thấy.

*Điều này có nghĩa là gì.* Các photon mạnh thì ít. Toàn bộ ozone của Trái Đất bắt đầu từ chúng, và như thế tầng ozone treo trên một photon trong một nghìn. Điều này cũng cho bạn biết vì sao lượng ozone đi theo tính khí của Mặt Trời: ánh sáng mạnh của Mặt Trời thay đổi nhiều hơn hẳn ánh sáng vàng.
:::

::: figure fig:chp-sun-above-below {fig=p9-12-sun-above-and-below width=1}
Số photon của ánh nắng cho mỗi nanômét, ở trên cùng của không khí và ở mặt đất. Thang đi theo luỹ thừa của mười. Giữa hai đường là những gì oxygen và ozone đã nhận. Tính từ các bảng đo [@wmo1985; @noaa1976], với Mặt Trời ở ngay trên đỉnh đầu và không có tán xạ.
:::

@fig:chp-sun-above-below trả lời nửa đầu của câu hỏi mở đầu. Trên 330 nm hai đường nằm chồng lên nhau. Rồi đường dưới rơi xuống. Ở 300 nm còn lại ba photon trong một trăm, ở 290 nm ba trong một triệu, và dưới 280 nm không còn photon nào mà bạn đếm được. *Ánh sáng ở mặt đất không thưa dần. Nó bị cắt cụt.*

## Còn lại gì ở mỗi lần dừng {#sec:chp-stops}

Bây giờ đến nửa thứ hai: chúng đã ở lại đâu? Chúng ta dừng thang máy bốn lần và đếm.

| Photon cho mỗi cm² và giây | 74 km | 50 km | 25 km | mặt đất |
| :--- | ---: | ---: | ---: | ---: |
| 175 đến 242 nm | $1{,}7\times 10^{14}$ | $1{,}5\times 10^{14}$ | $2{,}8\times 10^{12}$ | chưa đến 1 |
| 242 đến 290 nm | $1{,}1\times 10^{15}$ | $9{,}2\times 10^{14}$ | $4{,}5\times 10^{11}$ | $1\times 10^{7}$ |
| 290 đến 310 nm | $1{,}4\times 10^{15}$ | $1{,}4\times 10^{15}$ | $3{,}7\times 10^{14}$ | $8{,}9\times 10^{13}$ |
| 310 đến 330 nm | $2{,}3\times 10^{15}$ | $2{,}3\times 10^{15}$ | $2{,}0\times 10^{15}$ | $1{,}6\times 10^{15}$ |
| 330 đến 400 nm | $1{,}3\times 10^{16}$ | $1{,}3\times 10^{16}$ | $1{,}3\times 10^{16}$ | $1{,}3\times 10^{16}$ |

: Tổng do chúng tôi tự cộng trên các dải. Một dải được tính ở nơi điểm giữa của nó nằm. Ở đây chỉ oxygen và ozone nhận ánh sáng.

Hãy đọc từng dòng. Dòng cuối không đổi chút nào. Dòng phía trên nó mất 30 photon trong một trăm, và phần lớn mất ở dưới 25 km. Dòng thứ ba vẫn nguyên vẹn ở 50 km và mất ba phần tư ở trên 25 km. Dòng thứ hai ở 25 km không còn gì đáng kể: một photon trong 2000.

Còn dòng đầu có một điều bất ngờ. Ở 25 km, ánh sáng dưới 242 nm còn lại *nhiều hơn* ánh sáng từ 242 đến 290 nm. Ánh sáng mạnh hơn lại xuống sâu hơn. Sao lại thế được? Hãy giữ câu hỏi này cho Mục 2. Nó có liên quan đến một khoảng trống giữa hai chất khí.

::: check chk:chp-what-is-left
@fig:chp-check-left cho thấy số photon giữa 280 và 340 nm ở ba độ cao, thành ba đường.

1. Đường nào thuộc về mặt đất, đường nào về 25 km và đường nào về 74 km?
2. Ba đường gặp nhau ở bước sóng nào?
3. Có người nói: "Ở 25 km bạn ở phía trên ozone, vì tầng ozone nằm ở 25 km." Hình nói gì?

::: figure fig:chp-check-left {fig=p9-12-check-what-is-left width=1}
Ba độ cao, một Mặt Trời. Tính như trong @fig:chp-sun-above-below.
:::
:::

## Hơi ấm trên đường đi {#sec:chp-warmth}

Năng lượng đi đâu? Năng lượng không thể mất. Một photon 255 nm đem 469 kJ/mol đến cho một phân tử ozone, mà tách một nguyên tử oxygen ra chỉ tốn 107. Phần còn lại đi vào các mảnh, chúng bay đi rất nhanh hoặc có năng lượng dư ở dạng khác. Chúng va vào hàng xóm, và sau vài va chạm không khí ở đó ấm hơn một chút. Chẳng bao lâu nguyên tử nối với một $\ce{O2}$ để lại thành ozone, và giá của liên kết cũng trở lại thành hơi ấm (@sec:ozn-four).

Vậy ozone không phải là một tấm gương. *Nó nhận ánh sáng, và làm ấm không khí ở chính tầng của mình.* Vì thế trên 20 km càng lên cao càng ấm, cho đến khoảng 50 km. Trong một không khí chuẩn, nhiệt độ là −56,5 °C ở 20 km và −2,5 °C ở 50 km [@noaa1976].

*Đôi lời về các từ.* "Ngăn", "hấp thụ", "lọc", "chặn", "che chắn": năm từ cho một sự kiện, và hai trong số đó là hình ảnh tồi. Một tấm khiên hất trở lại những gì đập vào nó. Ozone nhận photon, và photon không còn nữa.

Bây giờ bạn biết cái gì bị thiếu và đại khái nó đã ở lại đâu. *Bạn có tính được tầng của một màu bằng một cây bút chì không?*
