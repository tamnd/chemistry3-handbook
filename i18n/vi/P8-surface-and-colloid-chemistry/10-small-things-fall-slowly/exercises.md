---
title: Bài tập
source: content/P8-surface-and-colloid-chemistry/10-small-things-fall-slowly/exercises.md
source_hash: 8059cfed
translator: agent:vi-2026-12
reviewed_by: ""
---

Một sao là một ý trong một trường hợp mới. Hai sao cần hai ý, hoặc một ý và số liệu. Với ba sao, bạn tự tìm đường, và có một gợi ý trong phần lời giải. Hãy viết một lời đoán trước khi tính. Nếu không nói gì khác thì nước có 25 °C, 997 kg/m³ và 0,890 mPa s, thạch anh có 2650 kg/m³, và $k_\mathrm{B}T = 4{,}12\times10^{-21}$ J. Mọi cái cốc, con sông và bản báo cáo ở đây đều do chúng tôi đặt ra.

## Những bước đầu

::: exercise exr:stl-ten-things {level=1 kind=context}
Hãy đặt mười thứ sau vào các ô của @fig:stl-map. Có một thứ không có chỗ trên bản đồ: thứ nào, và vì sao? Khói của một ngọn nến, sốt mayonnaise, bọt cạo râu, miếng bọt biển để tắm, kem đánh răng, kính cửa sổ màu đỏ nhờ vàng mịn, thạch gelatin, làn sương trên mặt hồ, nước biển đã qua một cái lọc mịn, bơ.
:::

::: exercise exr:stl-two-grains-of-silt {level=1 kind=computation}
Hai hạt thạch anh chìm trong một cái ao lặng, sâu 3,0 m. Một hạt rộng 20 µm, hạt kia 0,50 µm.

- *(a)* Tính tốc độ của hạt thứ nhất bằng @eq:stl-stokes.
- *(b)* Tìm tốc độ của hạt thứ hai mà không dùng công thức.
- *(c)* Chúng cần bao lâu cho 3,0 m ấy?
- *(d)* Trong hai thời gian, bạn không tin con số nào, và vì sao?
:::

::: exercise exr:stl-an-hour-of-dance {level=1 kind=computation}
Một quả cầu casein trong sữa pha loãng rộng 100 nm.

- *(a)* Tính $D$ bằng @eq:stl-stokes-einstein.
- *(b)* Trong một giờ, thường thì nó đi được bao xa về một phía?
- *(c)* Trong một ngày thì bao xa?
- *(d)* Sau bao nhiêu ngày thì quãng đường điển hình là 1 cm? Điều này nói gì với bạn về việc khuấy?
:::

::: exercise exr:stl-blue-against-red {level=1 kind=computation}
Một chất lỏng có những hạt 20 nm không nuốt ánh sáng.

- *(a)* Lượng ánh sáng 400 nm rẽ sang bên gấp mấy lần ánh sáng 600 nm?
- *(b)* Các hạt dính vào nhau cho đến khi mỗi cục to bằng một quả cầu 60 nm. *Một* cục làm rẽ sang bên lượng ánh sáng gấp mấy lần một hạt trước đó?
- *(c)* Bây giờ cả chất lỏng làm rẽ sang bên gấp mấy lần?
- *(d)* Một ngọn đèn mờ đứng *phía sau* chất lỏng. Trông nó có màu gì?
:::

## Hai ý cùng lúc

::: exercise exr:stl-marks-on-a-cup {level=2 kind=data views=true}
Một lớp học làm bài thực hành với tinh bột trong nước 20 °C (1,00 mPa s, và giữa tinh bột với nước là 502 kg/m³). Đây là các dấu trên cốc. Các con số là bịa ra.

| Phút | 5 | 10 | 20 | 40 |
| --- | ---: | ---: | ---: | ---: |
| Phần trong, cm | 1,5 | 2,7 | 4,4 | 6,6 |

- *(a)* Tính một kích thước cho mỗi dấu bằng @eq:stl-clock.
- *(b)* Bốn kích thước không bằng nhau. Chúng tăng hay giảm, và điều đó nói gì về thứ bột này?
- *(c)* Đường nào trong @fig:stl-lab-expected gần nhất?
- *(d)* Hãy nói theo ba cách nhìn: ta thấy gì, các hạt làm gì, và các dấu sẽ đi theo luỹ thừa nào của $t$ nếu mọi hạt bằng nhau?
:::

::: exercise exr:stl-a-grain-in-oil {level=2 kind=estimation}
Dầu ô liu có khoảng 910 kg/m³ và 80 mPa s. Trong đó có một hạt thạch anh.

- *(a)* Đoán trước: với một giây, sự rơi và điệu nhảy bằng nhau ở kích thước nào, lớn hơn hay nhỏ hơn 1 µm của nước?
- *(b)* Đặt $ut = \sqrt{2Dt}$ và giải để tìm $d$. Bạn thấy luỹ thừa nào của $d$?
- *(c)* Tính kích thước cho $t = 1$ s, và quãng đường.
- *(d)* Dầu làm chậm cả sự rơi lẫn điệu nhảy. Vậy vì sao đường biên lại dời đi?
:::

::: exercise exr:stl-half-height {level=2 kind=computation views=true}
Các quả cầu latex rộng 0,50 µm và có 1050 kg/m³. Chúng ở trong nước trong một cái cốc cao, và đã đạt trạng thái dừng.

- *(a)* Tính $l_\mathrm{g}$ và quãng độ cao làm đám đông giảm một nửa.
- *(b)* Làm như thế cho thạch anh cùng kích thước. Hai kết quả hơn kém nhau mấy lần, và con số ấy từ đâu ra?
- *(c)* Vẽ cả hai đám đông trong một lớp 0,5 mm, mỗi đám 20 chấm, và viết bên cạnh điều mà một người sẽ thấy.
- *(d)* Một quả cầu latex phải to bao nhiêu để có cùng quãng giảm một nửa như thạch anh?
:::

::: exercise exr:stl-which-mean {level=2 kind=computation}
Trong một chất lỏng, cứ mỗi hạt 50 nm thì có 100 hạt 10 nm, tất cả cùng một chất. Hãy dùng @eq:stl-means.

- *(a)* Tính trung bình theo số hạt, theo khối lượng và theo ánh sáng.
- *(b)* Bao nhiêu phần khối lượng nằm trong các hạt lớn, và bao nhiêu phần ánh sáng đến từ chúng?
- *(c)* Trong @fig:stl-three-means, ba dấu nằm xa nhau. Trong trường hợp nào chúng trùng vào một điểm?
- *(d)* Một công ty muốn bán chất lỏng này là "mịn". Một công ty khác muốn bán một cái lọc để loại các hạt lớn của nó. Mỗi bên sẽ in trung bình nào?
:::

::: exercise exr:stl-from-flicker {level=2 kind=computation}
Một máy đo ở 90° có $q = 1{,}87\times10^{7}$ 1/m. Độ giống của độ sáng giảm còn $1/\mathrm{e}$ sau 0,060 ms.

- *(a)* Tìm $D$ và đường kính.
- *(b)* Nước ở 26 °C, còn chương trình tưởng là 25 °C. Kích thước sai về phía nào, và sai khoảng bao nhiêu?
- *(c)* Một bức ảnh từ kính hiển vi electron cho thấy các hạt 15 nm. Hãy nêu hai lí do, mà không bên nào nhất thiết phải sai.
:::

::: exercise exr:stl-dust-in-the-beam {level=2 kind=estimation}
Một chất lỏng sạch có các hạt 20 nm. Một hạt bụi 1,0 µm rơi vào chùm sáng. Hãy tính như thể luỹ thừa bậc sáu cũng đúng cho hạt bụi.

- *(a)* Bao nhiêu hạt nhỏ mới gửi ra lượng ánh sáng bằng hạt bụi?
- *(b)* Bao nhiêu hạt nhỏ mới có khối lượng bằng hạt bụi, nếu khối lượng riêng như nhau?
- *(c)* Trong chùm sáng có $1{,}5\times10^{11}$ hạt nhỏ. Bao nhiêu phần ánh sáng đến từ hạt bụi?
- *(d)* Định luật Rayleigh hết đúng từ rất lâu trước khi đến 1 µm, và một mảnh lớn gửi sang bên *ít hơn* mức luỹ thừa bậc sáu nói. Câu trả lời của bạn cho (a) quá lớn hay quá nhỏ?
:::

::: exercise exr:stl-river-of-clay {level=2 kind=estimation}
Một con sông chảy vào một cái hồ dài, lặng, sâu 4,0 m. Nước đi tiếp qua hồ với 0,050 m/s. Nó mang theo các hạt thạch anh 50; 5 và 0,5 µm.

- *(a)* Trong @fig:stl-problem-delta, hạt nào ứng với đường đi nào? Hãy trả lời trước khi tính.
- *(b)* Với mỗi kích thước, một hạt đi được bao xa cho đến khi rơi hết 4,0 m?
- *(c)* Hồ dài 20 km. Những hạt nào rời hồ cùng dòng sông?
- *(d)* Biển thì mặn, và ở đó cả những hạt mịn nhất cũng lắng xuống, ngay gần cửa sông. Điều kiện nào của @law:stl-stokes hết đúng ở đó? (Chương 11 nói thêm.)
:::

::: figure fig:stl-problem-delta {fig=p8-10-problem-delta width=1}
Ba hạt vào một cái hồ lặng ở mặt nước, và ba đường đi. Đường nào là của hạt nào? Độ cao và chiều dài vẽ theo hai tỉ lệ khác nhau.
:::

## Một buổi tối dài

::: exercise exr:stl-two-flows {level=3 kind=derivation}
Bạn suy ra định luật độ cao mà không dùng từ năng lượng. Các hạt như nhau ở trong một chất lỏng đứng yên, ít và xa nhau. Ở độ cao $z$ có $n(z)$ hạt trong một mét khối. Trong @fig:stl-atmosphere đó là bức tranh bên phải.

- *(a)* Hạt nào cũng rơi với tốc độ $u$. Trong một giây có bao nhiêu hạt đi xuống qua một mét vuông ở độ cao $z$?
- *(b)* Điệu nhảy đưa các hạt từ chỗ đông đến chỗ vắng. Dòng ấy bằng $D$ nhân với độ dốc của $n$ (định luật Fick). Hãy viết nó ra cùng với chiều của nó.
- *(c)* Ở trạng thái dừng, hai dòng triệt tiêu nhau ở mọi độ cao. Từ đó có hàm $n(z)$ nào, và trong đó có độ dài nào?
- *(d)* Tính độ dài này cho thạch anh 1 µm từ các con số trong @ex:stl-fall và @ex:stl-dance. So nó với @ex:stl-length. Điều gì đáng ngạc nhiên?
:::

::: exercise exr:stl-law-of-the-dance {level=3 kind=derivation}
Bây giờ hãy đi theo chiều ngược lại, như Einstein đã làm. Bạn tin định luật độ cao với $l_\mathrm{g} = k_\mathrm{B}T/F$, và bạn tin rằng nó sinh ra từ hai dòng.

- *(a)* Một lực $F$ kéo một quả cầu qua một chất lỏng với lực cản $3\pi\eta d\,u$. Tốc độ không đổi của nó là bao nhiêu?
- *(b)* Đặt nó vào độ dài mà bạn tìm được ở @exr:stl-two-flows. Tìm $D$.
- *(c)* Lực $F$ đã biến mất khỏi kết quả. Vì sao phải như vậy?
- *(d)* Có người tìm thấy những hạt có $D$ gấp đôi $D$ của định luật này. Anh ấy nói có một lực mới đẩy các hạt ra xa nhau. Một người khác nói chất lỏng không đứng yên. Mỗi người phải thấy điều gì trong định luật độ cao?
:::

::: exercise exr:stl-paint-for-a-year {level=3 kind=context}
Một thùng sơn trắng có 1,0 kg hạt cho mỗi lít nước. Các hạt rộng 0,30 µm và có 4200 kg/m³. Nó đứng trong hầm nhà một năm, và sơn vẫn là một khối đều xuống tận đáy thùng.

- *(a)* Một hạt như thế cần bao lâu cho 10 cm trong nước tinh khiết? $l_\mathrm{g}$ dài bao nhiêu? Đáng lẽ bạn phải thấy gì trong thùng?
- *(b)* Các hạt chiếm bao nhiêu phần thể tích?
- *(c)* Nêu hai điều kiện của @law:stl-stokes không đúng trong thùng.
- *(d)* Một người thợ sơn nói: "Nó đặc, nên nó rơi chậm." Một người khác nói: "Nó không rơi chút nào, có gì đó giữ nó lại." Hãy nghĩ ra một quan sát phân xử được giữa hai người.
:::

::: exercise exr:stl-claim-five-nanometres {level=3 kind=context}
Một quảng cáo viết: "Hạt của chúng tôi nhỏ 5 nm. Hãy tự mình xem chúng bằng kính hiển vi quang học!" Bên dưới là một bức ảnh có những đốm tròn sáng trên nền tối, mỗi đốm rộng khoảng 300 nm.

- *(a)* Các đốm ấy có thể là *hình ảnh* của những hạt 5 nm không? Cái gì quyết định kích thước của một đốm?
- *(b)* So sánh lượng ánh sáng mà một hạt 5 nm và một hạt 50 nm làm rẽ sang bên.
- *(c)* Nếu bức ảnh là thật thì các đốm có thể là gì?
- *(d)* Các đốm nhảy múa. Làm sao bạn tìm được kích thước thật của các mảnh từ một đoạn phim, mà không nhìn thấy rìa của chúng?
- *(e)* Viết cho quảng cáo một câu nói đúng sự thật.
:::

::: exercise exr:stl-curve-of-clearing {level=3 kind=data}
Một cái đĩa cân nhỏ treo ở đáy một cái cốc, sâu 10 cm dưới mặt nước. Lúc đầu bột thạch anh phân bố đều. Đĩa cân cân những gì đã rơi xuống. Các con số là bịa ra.

| Phút | 4 | 8 | 12 | 16 | 20 | 40 | 60 | 80 | 100 | 120 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Phần trăm trên đĩa | 16,1 | 32,3 | 48,4 | 64,5 | 67,8 | 75,5 | 83,3 | 91,1 | 98,9 | 100 |

- *(a)* Vẽ các điểm. Vì sao một thứ bột có *một* kích thước cho một đường thẳng kết thúc ở một chỗ gãy?
- *(b)* Bạn thấy bao nhiêu chỗ gãy, và ở những thời điểm nào? Chúng ứng với những kích thước nào?
- *(c)* Tìm phần của mỗi kích thước. (Hãy đi ngược theo đoạn thẳng thứ hai về thời điểm 0.)
- *(d)* Một thứ bột có mọi kích thước giữa 4 và 10 µm. Đường cong sẽ trông thế nào, và bạn sẽ làm gì thay cho (c)?
:::

::: exercise exr:stl-evening-sun {level=3 kind=derivation views=true}
Ánh sáng mặt trời đi qua không khí. Hãy coi không khí là một đám đông những mảnh nhỏ hơn bước sóng ánh sáng rất nhiều.

- *(a)* Trong mỗi mét, chùm sáng mất một phần cố định. Hãy chứng tỏ rằng sau quãng đường $s$ thì còn lại phần $\mathrm{e}^{-as}$. $a$ đi theo bước sóng như thế nào?
- *(b)* Lúc giữa trưa, 80 phần trăm ánh sáng xanh 450 nm đi lọt qua không khí sạch. Với ánh sáng đỏ 650 nm thì bao nhiêu?
- *(c)* Vào buổi chiều tối, quãng đường qua không khí dài gấp khoảng 35 lần. Hãy tính lại cả hai phần. Mặt trời có màu gì?
- *(d)* Một đám mây trước bầu trời xanh thì trắng, và vào buổi chiều tối rìa của nó có thể đỏ. Hãy giải thích cả hai điều, bằng một hình vẽ cho thấy các giọt nước làm gì.
:::
