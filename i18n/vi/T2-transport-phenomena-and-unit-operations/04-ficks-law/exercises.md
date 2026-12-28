---
title: Bài tập
source: content/T2-transport-phenomena-and-unit-operations/04-ficks-law/exercises.md
source_hash: b700b059
translator: agent:vi-2026-12
reviewed_by: ""
---

Một sao là bước đầu tiên. Hai sao cần hai ý, hoặc cần số liệu. Ba sao có thể mất cả một buổi tối, và mỗi bài ba sao đều có gợi ý ở phần lời giải. Nếu không nói gì khác thì không khí có 20 °C, hơi nước trong không khí có $D = 2{,}4\times10^{-5}$ m²/s, không khí đầy hơi chứa 0,96 mol/m³ hơi nước, và căn phòng có một nửa số đó. Số nào là bịa ra thì đề bài có nói.

## Những bước đầu tiên

::: exercise exr:mfx-sheet {level=1 kind=computation}
Một cái túi làm bằng loại nhựa ở @sec:mfx-plastic-wrap, nhưng tấm nhựa dày 0,02 mm. Bên trong ướt, bên ngoài khô.

- *(a)* Tính mật độ dòng của nước.
- *(b)* Túi có bề mặt 0,05 m². Trong một ngày, bao nhiêu miligam nước đi qua?
- *(c)* Mật độ dòng thay đổi theo hệ số nào nếu tấm nhựa dày gấp đôi, và phòng không khô mà có độ ẩm 50 phần trăm?
:::

::: exercise exr:mfx-prediction-in-numbers {level=1 kind=data}
Hãy đọc @fig:mfx-loss-against-depth. Miệng cốc có 35 cm².

- *(a)* Ở độ sâu 2 cm, cốc mất bao nhiêu trong một ngày, với mỗi độ ẩm trong ba độ ẩm?
- *(b)* Nếu phòng có 50 phần trăm thì ở độ sâu nào cốc mất 1 g trong một ngày?
- *(c)* Một cái lọ có miệng 70 cm², và mặt nước thấp hơn miệng lọ 4 cm. Hãy tìm lượng nước mất ở 50 phần trăm từ hình, không dùng công thức.
:::

::: exercise exr:mfx-life-of-three-drops {level=1 kind=computation}
Ở 20 °C và 50 phần trăm, tốc độ giảm của bình phương là $b = 1{,}66\times10^{-9}$ m²/s cho một giọt nước luôn ở 20 °C.

- *(a)* Một giọt 3 mm sống được bao lâu?
- *(b)* Một giọt 1 mm sống được bao lâu trong không khí không có hơi ẩm, và bao lâu ở 90 phần trăm?
- *(c)* Sống được nửa đời thì giọt nước ở câu (a) rộng bao nhiêu?
- *(d)* Giọt nước thật thì lạnh đi. Ba thời gian sống ấy thay đổi ra sao?
:::

::: exercise exr:mfx-draw-the-jump {level=1 kind=context views=true}
Một chất khí đi từ không khí vào nước, như ở @fig:mfx-two-films. Trong không khí nó có 2,00 mol/m³, và trong nước đã trộn đều thì không có. Màng không khí có trở lực 100 s/m, và với màng nước thì $\delta_\mathrm{w}/D_\mathrm{w}$ = 10 000 s/m. Tỉ số hoà tan là $s$ = 0,5. Các con số là bịa ra.

- *Kí hiệu:* tính mật độ dòng, rồi tính cả hai nồng độ ở mặt phân cách.
- *Đường cong:* vẽ đường phân bố từ không khí đã trộn đều đến nước đã trộn đều.
- *Các hạt:* vẽ ở mỗi phía của mặt phân cách một cái hộp nhỏ, hai hộp cùng cỡ. Cho 10 phân tử của chất khí vào hộp trong không khí. Hộp kia phải có bao nhiêu? Cái gì qua mặt phân cách theo mỗi chiều?
:::

::: exercise exr:mfx-units-of-a-flux {level=1 kind=derivation}
- *(a)* Chứng tỏ $cu$ và $D\,\mathrm{d}c/\mathrm{d}x$ có cùng đơn vị.
- *(b)* $\delta/D$ có đơn vị gì, và $b$ trong định luật bình phương có đơn vị gì?
- *(c)* Có người viết $J = D\,(c_1-c_2)\,\delta$. Hãy dùng đơn vị để chứng tỏ công thức này sai. Rồi nói xem nó có nghĩa gì với một màng dày.
:::

## Hai ý cùng một lúc

::: exercise exr:mfx-puddle {level=2 kind=estimation}
Một vũng nước trong bóng râm sâu 2 mm. Nó khô trong một ngày hay trong một giờ?

- *(a)* Lấy một màng đứng yên 5 mm ở trên vũng nước, nước và không khí đều có 20 °C. Mất bao lâu?
- *(b)* Màng phải mỏng đến đâu thì vũng nước hết trong một giờ?
- *(c)* Mặt trời ló ra và mặt đá lên 40 °C. Không khí đầy hơi ở 40 °C chứa 2,84 mol/m³. Thời gian ở câu (a) thay đổi ra sao?
- *(d)* Hãy nêu hai điều mà ước lượng này bỏ qua, và nói mỗi điều làm lệch về phía nào.
:::

::: exercise exr:mfx-lid-with-a-hole {level=2 kind=estimation}
Một cái cốc có miệng 35 cm², và mặt nước thấp hơn miệng cốc 5 cm. Trên cốc có một cái nắp dày 1 mm. Nắp có một lỗ tròn rộng 4 mm. Với một cái ống có diện tích $A$ và chiều dài $L$, hãy gọi $L/(DA)$ là trở lực của nó *cho cả dòng*. Ở hai đầu một cái lỗ nhỏ, hơi nước toả ra thành những lớp vỏ, như quanh một giọt nước. Hai đầu ấy có tác dụng như thể cái lỗ dài thêm 0,8 lần bề rộng của nó. Chúng tôi đưa quy tắc này ra mà không chứng minh.

- *(a)* Tính trở lực của không khí trong cốc, và trở lực của cái lỗ kể cả hai đầu.
- *(b)* Cái nắp làm lượng nước mất nhỏ đi bao nhiêu lần? Cốc để hở mất 1,26 g trong một ngày.
- *(c)* Bây giờ lỗ rộng 8 mm. Diện tích của nó gấp bốn. Lượng nước mất tăng lên bao nhiêu lần?
- *(d)* Hãy nhìn @fig:mfx-leaf-pores. Vì sao có nhiều lỗ nhỏ lại khôn ngoan hơn có vài lỗ lớn với cùng diện tích?
:::

::: exercise exr:mfx-another-liquid {level=2 kind=data}
Một chất lỏng sôi ở 78 °C ở áp suất thường. Phần của hơi nó ở bề mặt là 0,06 ở 20 °C; 0,29 ở 50 °C và 0,71 ở 70 °C. Đây là số tròn của chúng tôi. Trong phòng không có hơi này.

- *(a)* Tính hệ số trôi cho ba nhiệt độ.
- *(b)* So với quy tắc $1 + \tfrac12 y_1$. Từ nhiệt độ nào trở đi thì quy tắc này kém?
- *(c)* Có người dùng một cái ống như ở @fig:mfx-history-stefan ở 50 °C và quên dòng trôi. Giá trị của $D$ tìm được quá lớn hay quá nhỏ, và lệch bao nhiêu phần trăm?
:::

::: exercise exr:mfx-oxygen-into-a-pond {level=2 kind=computation}
Nước 25 °C dưới không khí chứa 0,27 mol/m³ oxygen khi đã no. Một cái ao có một nửa số này. Màng nước đứng yên của nó dày 0,1 mm, và oxygen trong nước có $D = 2{,}1\times10^{-9}$ m²/s.

- *(a)* Ở đây màng không khí không đáng kể. Hãy chứng tỏ điều đó. Lấy 1 mm không khí, $D_\mathrm{g} = 2\times10^{-5}$ m²/s và $s$ = 0,032.
- *(b)* Bao nhiêu oxygen đi vào một mét vuông trong một giây, và trong một ngày?
- *(c)* Ao sâu 1 m. Nếu mật độ dòng cứ giữ nguyên thì bao lâu ao mới no oxygen? Nó có giữ nguyên không?
- *(d)* Một thác nước nhỏ chảy vào ao. Nó thay đổi con số nào của định lí? Nó còn thay đổi điều gì nữa mà định lí không nói đến?
:::

::: exercise exr:mfx-wet-skin {level=2 kind=estimation}
*Trở lực nào?* Da ướt có 34 °C. Không khí sát mặt nước chứa 2,08 mol/m³ hơi nước, và căn phòng 25 °C có 0,64 mol/m³. Lấy một màng đứng yên 3 mm và $D = 2{,}5\times10^{-5}$ m²/s. Một mol nước mang theo 43,6 kJ.

- *(a)* Tính trở lực của màng không khí, mật độ dòng, và lượng nhiệt rời một mét vuông trong một giây.
- *(b)* Da khô cho ra ít nước hơn nhiều. Lấy 6 g cho một mét vuông trong một giờ, đây là số tròn của chúng tôi. Bây giờ toàn bộ trở lực là bao nhiêu, và phần của chính lớp da là bao nhiêu?
- *(c)* Quạt làm màng không khí mỏng đi một nửa. Điều này thay đổi gì với da ướt, và thay đổi gì với phần nước đi qua da khô?
:::

::: exercise exr:mfx-two-layers {level=2 kind=context views=true}
Một chất khí đi qua hai lớp dày như nhau, mỗi lớp 1 mm. @fig:mfx-problem-two-layers vẽ đường phân bố. Giữa hai lớp không có bước nhảy.

- *Kí hiệu:* lớp nào có $D$ lớn hơn, và lớn gấp bao nhiêu? Trong lớp thứ nhất, $D$ là $1\times10^{-9}$ m²/s. Tính mật độ dòng.
- *Đường cong:* vẽ đường phân bố cho hai lớp ấy đặt theo thứ tự ngược lại, với cùng các nồng độ ở ngoài. Mật độ dòng thay đổi ra sao?
- *Các hạt:* trong hai thứ tự ấy, ở thứ tự nào hai lớp chứa nhiều phân tử của chất khí hơn, và gấp bao nhiêu lần?
:::

::: figure fig:mfx-problem-two-layers {fig=t2-04-problem-two-layers width=1}
Đường phân bố ở trạng thái dừng qua hai lớp dày như nhau. Lớp nào có $D$ lớn hơn?
:::

::: exercise exr:mfx-can-it-be-true {level=2 kind=context}
*Điều này có đúng được không?* Chúng tôi viết câu này cho cuốn sách: "Một giọt nước 0,01 mm sống một giờ trong không khí khô, vì vậy nó có thể bay qua cả căn nhà."

- *(a)* Một giọt như thế sống được bao lâu trong không khí đứng yên không có hơi ẩm? Trong không khí khô, giọt nước lạnh có $b = 1{,}28\times10^{-9}$ m²/s.
- *(b)* Giọt cỡ nào thì sống đúng một giờ trong không khí khô? Nó có bay qua căn nhà không?
- *(c)* Trong không khí nào thì giọt nhỏ có thể sống một giờ? Hãy nói bằng độ chênh $c_\mathrm{s}-c_\infty$.
- *(d)* Sau một giờ, cái gì của một giọt nước bọt còn có thể ở trong không khí? Hãy viết một câu đúng.
:::

## Cho một buổi tối dài

::: exercise exr:mfx-another-square-law {level=3 kind=derivation}
Trong gió mạnh, màng quanh giọt nước có bề dày $\delta$ gần như nhau cho mọi cỡ giọt. Cho giọt nước giữ nguyên một nhiệt độ.

- *(a)* Lập cân bằng cho một lớp mỏng, như ở @der:mfx-square-law. Chứng tỏ bây giờ chính *đường kính* giảm đều.
- *(b)* Chứng tỏ thời gian sống là $4d_0\delta/b$, với $b$ của định luật bình phương.
- *(c)* Một giọt 1 mm bắt đầu với màng 0,5 mm, như trong không khí đứng yên. Hãy so thời gian sống của nó với thời gian sống trong không khí đứng yên. Vì sao nó sống lâu hơn, dù lúc đầu hai giọt mất như nhau?
- *(d)* Bạn có một đoạn phim quay một giọt nước đang khô, và bạn không biết đó là trường hợp nào. Bạn vẽ đồ thị của cái gì? Hãy dùng @fig:mfx-square-law.
:::

::: exercise exr:mfx-equal-and-opposite {level=3 kind=derivation}
Oxygen đi qua một màng đứng yên dày $L$ đến một cục than nóng, và bị dùng hết ở bề mặt than. Cứ mỗi phân tử oxygen đến nơi thì có $m$ phân tử của một chất khí khác đi ra.

- *(a)* Gọi $J$ là mật độ dòng của oxygen về phía than. Chứng tỏ cả khối khí chuyển động về phía than với $u = (1-m)\,J/c_\mathrm{t}$.
- *(b)* Nếu tạo ra carbon dioxide thì $u$ bằng bao nhiêu? Chứng tỏ khi ấy đường phân bố là đường thẳng.
- *(c)* Ở nhiệt độ cao hơn thì tạo ra carbon monoxide, hai phân tử cho mỗi phân tử oxygen. Chứng tỏ $J = \dfrac{Dc_\mathrm{t}}{L}\ln(1+y)$, với $y$ là phần của oxygen ở ngoài, còn ở than thì không có oxygen.
- *(d)* Tính $JL/Dc_\mathrm{t}$ cho $y$ = 0,21 trong cả hai trường hợp, và cho trường hợp thứ ba, khi không có gì đi ra. Hãy xếp ba số theo thứ tự và giải thích bằng chiếc thang cuốn.
:::

::: exercise exr:mfx-narrow-half {level=3 kind=derivation}
Một cái ống dài $L$ đứng trên mặt nước. Nửa dưới của nó có diện tích $A$. Nửa trên hẹp hơn và có diện tích $A/4$.

- *(a)* Đại lượng nào như nhau ở mọi độ cao, mật độ dòng hay mật độ dòng nhân với diện tích?
- *(b)* Phần nào của độ giảm nồng độ nằm ở nửa hẹp?
- *(c)* Lượng nước mất nhỏ hơn bao nhiêu lần so với một cái ống rộng suốt chiều dài?
- *(d)* Bây giờ hãy lật ngược ống, để nửa hẹp ở dưới. Lượng nước mất có gì thay đổi, và lượng hơi nước trong ống có gì thay đổi?
- *(e)* Nếu nghĩ đến @exr:mfx-lid-with-a-hole thì bạn đã bỏ qua đoạn nào của quãng đường?
:::

::: exercise exr:mfx-a-deep-well {level=3 kind=estimation}
Một cái giếng để hở. Trên mặt nước chỉ có không khí đứng yên.

- *(a)* Mặt nước phải thấp hơn miệng giếng bao nhiêu thì trong một năm nó chỉ mất 1 mm? Lấy 20 °C và 50 phần trăm.
- *(b)* Bao lâu thì một đường phân bố như thế đến trạng thái dừng?
- *(c)* Ban đêm, không khí ở miệng giếng lạnh hơn không khí trong giếng. Không khí lạnh thì nặng hơn. Điều gì xảy ra, và nó làm gì với câu trả lời của bạn?
- *(d)* Bây giờ nước có 10 °C, và không khí đầy hơi ở nhiệt độ ấy chứa 0,52 mol/m³. Vào một ngày hè, không khí bên ngoài có 0,77 mol/m³. Hơi nước đi theo hướng nào? Bạn thấy gì trên mặt nước và trên thành giếng?
:::

::: exercise exr:mfx-break-the-film {level=3 kind=data}
Có người cân bốn cái cốc giống nhau trong hai căn phòng, cốc nào cũng có miệng 35 cm², ở 20 °C và 50 phần trăm. Các con số là bịa ra. Đó là lượng nước mất trong một ngày, tính bằng gam.

| Độ sâu, tính bằng cm | 1 | 2 | 5 | 8 |
| --- | ---: | ---: | ---: | ---: |
| phòng yên tĩnh | 3,94 | 2,42 | 1,13 | 0,73 |
| phòng có quạt | 15,8 | 4,50 | 1,43 | 0,85 |

- *(a)* Tính xem mô hình màng đứng yên dự đoán điều gì cho bốn độ sâu. Nó sai ở đâu?
- *(b)* Vẽ đồ thị của một chia cho lượng nước mất theo độ sâu, cho cả hai phòng. Bạn được gì?
- *(c)* Đọc độ sâu mà ở đó mỗi đường xuống đến 0. Độ dài này cho bạn biết gì ở mỗi phòng?
- *(d)* Bạn muốn đo $D$ bằng một cái cốc, và cả hai tác dụng ấy chỉ được gây sai nhiều nhất 5 phần trăm. Mặt nước phải sâu bao nhiêu?
- *(e)* Cái quạt đã làm gì với *độ dốc* của đường thẳng, và vì sao?
:::
