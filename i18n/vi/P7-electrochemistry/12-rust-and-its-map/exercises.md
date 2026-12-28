---
title: Bài tập
source: content/P7-electrochemistry/12-rust-and-its-map/exercises.md
source_hash: 716da101
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn cần $F = \qty{96485}{C/mol}$ và 59,16 mV cho một lần nhân mười ở 25 °C. Một năm có $3{,}156\times10^{7}$ s. Thứ sắt trong các hình cho 1 µA/cm² ở −0,610 V và gấp mười lần cho mỗi 0,118 V. Nước đứng yên mang tới lượng oxygen ứng với 21,6 µA/cm². Trên sắt, 1 µA/cm² làm thành 11,6 µm trong một năm. Nếu không nói gì khác thì kim loại tan có $10^{-6}$ mol/L. Mọi việc ở đây đều làm trên giấy.

## Bài ngắn {#sec:pou-short-ones}

::: exercise exr:pou-count-and-divide {level=1 kind=computation}
Ở 25 °C, mỗi đường biên giảm bao nhiêu cho một đơn vị pH? (a) $\ce{MnO2 + 4H+ + 2e- -> Mn^2+ + 2H2O}$, (b) $\ce{Cu2O + 2H+ + 2e- -> 2Cu + H2O}$, (c) $\ce{Cu^2+ + 2e- -> Cu}$, (d) $\ce{Fe3O4 + 8H+ + 2e- -> 3Fe^2+ + 4H2O}$.
:::

::: exercise exr:pou-two-roofs {level=1 kind=computation}
Một cây cột thép trần mất kim loại với 3,4 µA/cm², và một tấm kẽm với 0,10 µA/cm². Mỗi năm mất bao nhiêu micrômét? Một lớp phủ kẽm dày 60 µm bền được bao lâu?
:::

::: exercise exr:pou-name-the-field {level=1 kind=data}
Hãy đọc @fig:pou-map-of-iron. Sắt ở trong vùng nào tại (a) pH 3 và −0,30 V, (b) pH 12 và −0,20 V, (c) pH 7 và −0,70 V, (d) pH 1 và +0,90 V? Trong bốn trường hợp, trường hợp nào đứng được trong nước mà không cho ra hydrogen hay oxygen?
:::

::: exercise exr:pou-ten-grams {level=1 kind=computation}
Bao nhiêu điện tích rời khỏi một ống sắt mất 10 g? Dòng điện 1 mA cần bao nhiêu ngày để làm việc ấy? Một viên pin khô nhỏ cho được chừng 2 ampe giờ. Bao nhiêu viên thì chứa cùng lượng điện tích ấy?
:::

## Mỗi bài hai ý {#sec:pou-two-ideas}

::: exercise exr:pou-acid-crossing {level=2 kind=computation}
Thứ sắt do chúng tôi đặt ra đứng trong acid có pH 2. Ion hydrogen lấy electron của nó. Ở điện thế nghỉ của riêng chúng, −0,118 V, chúng có mật độ dòng trao đổi 0,50 µA/cm², và đường của chúng giảm 0,118 V cho mỗi lần nhân mười. Tìm $A_2$, giao điểm, và phần mất trong một năm. Một vết của chất khác làm dòng trao đổi của hydrogen nhỏ đi một trăm lần. Phần mất ra sao, và điện thế ra sao?
:::

::: exercise exr:pou-aluminium {level=2 kind=data}
Năng lượng Gibbs tạo thành là −485 kJ/mol cho $\ce{Al^3+(aq)}$, −1582,3 cho $\ce{Al2O3(s)}$, −1297,7 cho $\ce{Al(OH)4-(aq)}$ và −237,13 cho nước [@wagman1968]. Oxide bền giữa hai giá trị pH nào? Hai đường biên ấy thuộc loại đường nào? Bây giờ hãy dùng câu trả lời: vì sao một cái chảo nhôm chịu được món súp mà không chịu được bồn soda giặt ở pH 11,6? Và vì sao *quá nhiều* dòng điện bảo vệ lại có thể làm hại nhôm?
:::

::: exercise exr:pou-thick-enough {level=2 kind=estimation}
Bạn muốn một bức vách sắt mất không quá 10 µm trong một năm. Như thế là mật độ dòng điện bao nhiêu? Lớp nước đứng yên phải dày bao nhiêu, nếu 1 mm cho 21,6 µA/cm² đi qua? Bây giờ thay nước bằng một chất rắn, trong đó $Dc$ của thứ băng qua nhỏ hơn một triệu lần. Chất rắn phải dày bao nhiêu? Câu trả lời của bạn nói gì về những lớp màng mà bạn không thấy được?
:::

::: exercise exr:pou-too-little-zinc {level=2 kind=context}
Một con tàu nhỏ có 200 m² thép đã sơn nằm dưới nước. Có lớp sơn ấy, nó cần 5 mA cho mỗi mét vuông. (Các con số do chúng tôi đặt ra.) Dòng điện lớn bao nhiêu? Bao nhiêu kẽm đi mất trong một năm? Chủ tàu treo 6 kg kẽm vào tàu. Sau bao lâu thì hết? Trong những ngày sau đó, điện thế của vỏ tàu ra sao, và một máy đo có thể báo trước cho chủ tàu bằng cách nào?
:::

::: exercise exr:pou-still-and-moving {level=2 kind=data}
**Phần nào chậm?** Ba miếng kim loại mất, trong nước đứng yên rồi trong nước chảy nhanh, tính bằng µm trong một năm: (P) 250 và 1000, (Q) 900 và 940, (R) 0,2 và 0,2. Các con số do chúng tôi đặt ra. Trong mỗi trường hợp, cái gì định nhịp: đường đi của oxygen, bước qua ở kim loại, hay việc tự đi xuyên qua lớp màng? Trong nước chảy nhanh, điện thế của P ra sao, và đổi bao nhiêu? Bạn sẽ thay đổi điều gì để làm chậm từng trường hợp?
:::

::: exercise exr:pou-volts-in-the-soil {level=2 kind=computation}
**Số vôn ở đâu?** Một chiếc ống có 20 cm² thép trần trong các lỗ của lớp phủ. Một khối kẽm trong đất giữ ở −0,75 V. Bạn muốn ống ở −0,536 V. Dòng điện lớn bao nhiêu, và điện trở của dây và đất cộng lại được phép lớn đến đâu? Mùa hè đất khô đi, và điện trở là 3000 Ω. Hãy chỉ ra rằng khi ấy ống ngồi ở gần −0,465 V. Phần mất còn lại bao nhiêu so với lúc đầu?
:::

::: exercise exr:pou-one-state-two-drawings {level=2 kind=data views=true}
Bốn trạng thái của sắt, mỗi trạng thái có pH, điện thế và mật độ dòng điện mà sắt ra đi: (A) 7,5; −0,453 V; 21,6 µA/cm²; (B) 7,5; −0,536 V; 4,2; (C) 2,0; −0,382 V; 86; (D) 11,6; 0,00 V; 0,10. Hãy đặt mỗi trạng thái lên hai hình, lên bản đồ của sắt và lên một tờ giấy có $\lg j$ dọc theo cạnh dưới và $E$ dọc theo cạnh bên. Những trạng thái nào ở cùng một vùng mà vẫn khác nhau hai mươi lần? Bạn cần hình này cho hai câu hỏi nào, và hình kia cho hai câu hỏi nào?
:::

## Bài dài {#sec:pou-longer-ones}

::: exercise exr:pou-another-iron {level=3 kind=data}
Hãy vẽ lại bản đồ của sắt, với bảng năm 1995 [@robie1995]. Tính bằng kJ/mol, bảng ấy có: $\ce{Fe^2+}$ −90,0 ± 2,0; $\ce{Fe^3+}$ −16,7 ± 2,0; $\ce{Fe2O3}$ −744,4; $\ce{Fe3O4}$ −1012,7; nước −237,1. Tính mọi đường biên cho $10^{-6}$ mol/L và hai điểm gặp nhau. Đặt bản đồ của bạn lên trên @fig:pou-map-of-iron. Những đường biên nào dời đi và những đường nào không? Sai số ±2,0 có thể dời đường của sắt bao nhiêu? Trong chương này có câu nào bạn phải rút lại không?
:::

::: exercise exr:pou-copper-in-the-sea {level=3 kind=data}
Muối có đưa được đồng ra khỏi vùng an toàn của nó không? Cũng bảng ấy, tính bằng kJ/mol, có: $\ce{Cu^2+(aq)}$ 65,1; $\ce{Cu2O(s)}$ −147,8; $\ce{CuCl(s)}$ −119,9 ± 10,0; $\ce{Cl-(aq)}$ −131,2. Tìm các đường biên của đồng với $\ce{Cu^2+}$, với $\ce{Cu2O}$ và với $\ce{CuCl}$, cho nước biển có 0,6 mol/L chloride. Chất rắn nào hiện ra trước khi điện thế tăng, ở pH 8,1 và ở pH 3? Sai số lớn ấy có làm đổi câu trả lời của bạn không?
:::

::: exercise exr:pou-neighbour {level=3 kind=context}
Một công ty bảo vệ ống P của mình bằng một nguồn 2,0 A. Cực kia là một cục graphite trong đất, cách đó 50 m. Một ống khác, N, của người khác, chạy trong đất ở giữa hai thứ ấy. Một phần trăm dòng điện đi theo lối qua N. Hãy vẽ lối đi của dòng điện. Nó đi vào N ở đâu và đi ra ở đâu, và ở mỗi chỗ nó làm gì với sắt? Nó đi ra qua những cái lỗ có 100 cm² thép cả thảy. Trong một năm mất một lớp dày bao nhiêu, và bao nhiêu gam? Chủ của N muốn sơn ống kĩ hơn ở chỗ dòng điện đi ra. Như thế có khôn ngoan không? Hãy nêu hai cách tốt hơn.
:::

::: exercise exr:pou-rivet-and-plate {level=3 kind=derivation}
Một miếng sắt có diện tích $S_1$ chạm vào một miếng đồng có diện tích $S_2$ trong nước mặn đứng yên. Oxygen tới cả hai ở mức trần của nó, và chỉ sắt tan. Hãy chỉ ra rằng phần mất của sắt tăng $(S_1 + S_2)/S_1$ lần. Tính phần mất trong một năm cho một đinh tán sắt 1 cm² trong tấm đồng 100 cm², và cho một đinh tán đồng 1 cm² trong tấm sắt 100 cm². Tìm điện thế của đinh tán sắt. Hãy nêu hai điều làm phần mất thật nhỏ hơn con số của bạn.
:::
