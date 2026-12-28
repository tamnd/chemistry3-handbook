---
title: Hai photon, một đường thẳng
source: content/P10-nuclear-and-radiochemistry/13-seeing-and-healing/02-two-photons-one-line.md
source_hash: 1046628a
translator: agent:vi-2026-12
reviewed_by: ""
---

Máy ảnh có thấu kính, và thấu kính biết mỗi tia sáng từ đâu đến. Với photon 511 keV thì không có thấu kính nào. Chúng đi thẳng qua thuỷ tinh. Làm sao một vòng máy đếm đơn giản vẫn tìm được một đốm chỉ to bằng hạt đậu?

## Đi ra, rồi một cuộc gặp {#sec:pet-out-and-meet}

Hạt nhân của fluorine-18 (flo) có chín neutron, và với số ấy thì nó thừa một proton. Trong 97 trên 100 phân rã, nó bỏ phần thừa đi dưới dạng một *positron*, còn trong ba phân rã kia nó bắt một electron [@iaealivechart2026]. Positron bay ra và mất năng lượng qua nhiều cú va nhỏ, như mọi hạt [[beta-decay|beta]]. Trong nước, đường đi của nó kết thúc sau trung bình 0,6 mm, và nhiều nhất là sau 2,4 mm [@conti2016].

::: figure fig:pet-out-and-meet {fig=p10-13-out-and-meet width=1}
Từ phân rã đến hai photon. Positron đi một đường ngoằn ngoèo chưa đến một milimét. Ở chỗ dừng lại, nó gặp một electron. Chỉ chỗ cuối cùng này mới phát ra các photon. Đường đi này là vẽ ra, không phải đo được.
:::

Ở cuối đường, positron gặp một electron, mà electron thì phân tử nào cũng có rất nhiều. Cả hai biến mất. Hai photon nhận lấy những gì chúng từng có.

::: law law:pet-back-to-back (Hai photon, quay lưng vào nhau) {lean="none: một định luật vật lí rút ra từ sự bảo toàn năng lượng và động lượng"}
Một positron và một electron đứng yên trở thành hai photon. Cả hai có năng lượng
$$ E = m_\mathrm{e}c^2 = \qty{511}{keV}, $$ {#eq:pet-back-to-back}
và chúng bay đi theo hai hướng ngược nhau.
:::

::: derivation der:pet-back-to-back (Vì sao hai, vì sao 511, và vì sao ngược nhau) {lean="none: năng lượng và động lượng của ánh sáng là phần vật lí ở đây"}
Trước đó, cặp hạt đứng yên. Động lượng của nó bằng không, và năng lượng của nó là $2m_\mathrm{e}c^2$. Sau đó chỉ còn ánh sáng, và một photon có năng lượng $E$ thì có động lượng $E/c$.

*Có thể là một photon không?* Nó sẽ có động lượng $2m_\mathrm{e}c$, mà con số này không bằng không. Vậy là không.

*Hai photon* có động lượng bằng không nếu chúng bằng nhau và ngược nhau: $E_1/c = E_2/c$. Vậy $E_1 = E_2$, và mỗi photon nhận một nửa của $2m_\mathrm{e}c^2$:
$$ E = \qty{9.109e-31}{}\ \mathrm{kg}\times (\qty{2.998e8}{}\ \mathrm{m/s})^2 = \qty{8.19e-14}{}\ \mathrm{J} = \qty{511}{keV}. $$

*Kiểm tra, từ bảng khối lượng.* Electron nặng 0,00054858 đơn vị khối lượng nguyên tử, và một đơn vị như thế đáng giá 931,494 MeV. Tích của chúng là 0,5110 MeV.
:::

Electron không hoàn toàn đứng yên, vì nó thuộc về một phân tử. Vì vậy hai hướng lệch khỏi một đường thẳng một chút, thường chưa đến nửa độ. Cuối mục này ta sẽ quay lại điều đó.

## Một đường thẳng không cần thấu kính {#sec:pet-one-line}

Bây giờ hãy đặt người ấy vào một vòng máy dò. Hai máy dò kêu lách tách cách nhau chỉ vài phần tỉ giây. Cả hai đều báo 511 keV. Khi đó, rất có thể cả hai photon đến từ cùng một cuộc gặp, và cuộc gặp ấy nằm *ở đâu đó trên đường thẳng nối hai máy dò*.

Đó là tất cả những gì một cặp nói được. Nó không nói là ở chỗ nào trên đường. Nhưng cặp sau cho một đường khác, và cặp sau nữa cho đường thứ ba. Mọi đường từ cùng một đốm đều cắt nhau ở đốm ấy.

::: figure fig:pet-many-lines {fig=p10-13-many-lines-one-spot width=1 interactive=many-lines-one-spot}
Một đốm trong một vòng gồm bốn mươi máy dò, sau 4, 16 và 64 cặp. Bốn đường để lại một lời đoán. Với 64 đường, ai cũng thấy đốm ở đâu. Vòng tròn đỏ nhỏ đánh dấu chỗ thật. Mô phỏng: một chương trình đã chọn các hướng một cách ngẫu nhiên.
:::

::: definition def:pet-tomography (Chụp cắt lớp phát xạ positron) {lean="none: một định nghĩa, không có gì phải chứng minh"}
**Chụp cắt lớp phát xạ positron**, viết tắt là PET, là một cách để có bức hình cho biết một chất đang ở đâu trong cơ thể. Chất ấy mang một nuclit phóng ra positron. Các máy dò ở hai phía đối diện đếm các cặp photon, và một máy tính tìm ra những chỗ mà mọi đường thẳng đã xuất phát.
:::

Một bức hình thật có nhiều đốm mạnh yếu khác nhau và hàng triệu đường. Máy tính tìm tấm bản đồ khớp nhất với mọi số đếm. Chỗ nào có nhiều đường chạy qua thì được nhiều, chỗ nào nhiều đường tránh thì không được gì. Bài thực hành ở cuối chương cho bạn làm điều đó bằng bút chì (@lab:pet-lines-that-cross).

## Cả hai phải ra được {#sec:pet-both-must-get-out}

Các photon phải đi qua cơ thể, và không phải photon nào cũng qua được. Nước cho một nửa số photon 511 keV đi qua 7,2 cm (Chương 5). Một cặp chỉ được tính nếu *cả hai* ra được.

::: example ex:pet-through-twenty (Qua hai mươi xentimét)
Một đường thẳng chạy qua 20 cm mô. Chúng ta coi mô như nước, với $\mu = 0{,}096\ \mathrm{cm}^{-1}$ ở năng lượng này [@nistwaterattenuation2026]. Tỉ lệ nào của các cặp ra được ở cả hai phía, nếu đốm nằm chính giữa? Còn nếu nó nằm dưới da 5 cm?

*Ở chính giữa*, mỗi photon phải đi 10 cm:
$$ \mathrm{e}^{-\qty{0.096}{}\times 10}\times \mathrm{e}^{-\qty{0.096}{}\times 10} = \qty{0.383}{}\times \qty{0.383}{} = \qty{0.147}{}. $$
*Gần da*, một photon phải đi 5 cm và photon kia 15 cm:
$$ \mathrm{e}^{-\qty{0.096}{}\times 5}\times \mathrm{e}^{-\qty{0.096}{}\times 15} = \qty{0.619}{}\times \qty{0.237}{} = \qty{0.147}{}. $$

*Điều đó nghĩa là gì.* Cả hai lần đều là 15 phần trăm, và đó không phải là tình cờ. Với một đốm ở độ sâu $a$ trên một đường dài $L$, hai hệ số là $\mathrm{e}^{-\mu a}$ và $\mathrm{e}^{-\mu(L-a)}$. Tích của chúng là $\mathrm{e}^{-\mu L}$, và $a$ đã biến mất.
:::

Đây là một món quà. Mỗi đường có một hệ số, và đốm ở đâu trên đường ấy cũng không quan trọng. Vì vậy ta đo được hệ số từ bên ngoài: cho photon đi dọc theo đường và đếm xem bao nhiêu photon qua được. Tấm hình tia X được chụp cùng với hình PET cho các con số này. Khi đó mỗi đường nhận lại những cặp đã mất, và một đốm nằm sâu trong cơ thể không bị tưởng là một đốm yếu.

## Photon nào đến trước? {#sec:pet-which-came-first}

Nếu đốm không nằm giữa đường thẳng, một photon có quãng đường ngắn hơn và đến trước. Có dùng được điều đó không?

::: example ex:pet-one-centimetre (Một xentimét tính bằng picôgiây)
Một đốm nằm bên phải điểm giữa 1 cm. Photon bên phải đến sớm hơn bao nhiêu?

Đường của nó ngắn hơn 1 cm, và đường của photon kia dài hơn 1 cm. Vậy hiệu số là 2 cm đường đi của ánh sáng:
$$ \Delta t = \frac{2x}{c} = \frac{\qty{0.02}{m}}{\qty{2.998e8}{}\ \mathrm{m/s}} = \qty{6.7e-11}{}\ \mathrm{s} = \qty{67}{ps}. $$ {#eq:pet-which-came-first}

*Kiểm tra.* Ánh sáng cần 3,3 ns cho một mét, tức 33 ps cho một xentimét. Gấp đôi lên là 67 ps.
:::

Một picôgiây là một phần triệu của một phần triệu giây. Những máy đầu tiên thuộc loại này trong bệnh viện, năm 2006, phân biệt được hai thời điểm cách nhau khoảng 585 ps, và các máy về sau phân biệt được 300 đến 500 ps [@vandenberghe2016]. Hãy đọc ngược @eq:pet-which-came-first, và bạn thấy 400 ps là 6 cm. Vậy đồng hồ không tìm ra đốm, nhưng nó nói đốm nằm ở đoạn nào của đường. Khi đó mỗi đường đặt trọng lượng của mình lên 6 cm chứ không lên cả cơ thể, và bức hình rõ ra với ít cặp hơn.

::: figure fig:pet-which-came-first {fig=p10-13-which-came-first width=1}
Hiệu số của hai thời điểm theo chỗ trên đường thẳng. Một đồng hồ không chắc đến 400 ps để lại một dải rộng 6 cm. Tính từ tốc độ ánh sáng.
:::

## Vì sao bức hình mềm {#sec:pet-soft}

Ba điều làm cho các mép mềm đi, và không điều nào là do thấu kính tồi.

::: figure fig:pet-blur {fig=p10-13-three-reasons-for-blur width=1}
Ba lí do khiến bức hình mềm. Positron đi khỏi hạt nhân của nó một đoạn trước khi gặp một electron. Hai photon không nằm trên cùng một đường thẳng. Một máy dò có bề rộng. Các kích thước không vẽ theo tỉ lệ.
:::

| Lí do | Bao nhiêu | Có làm tốt hơn được không? |
| :------------------------ | :---------------------- | :-------------------------------- |
| quãng đi của positron | trung bình 0,6 mm với fluorine-18 [@conti2016] | một nuclit khác, nhưng phần lớn chúng đi xa hơn |
| góc giữa hai photon | 1,9 mm với một vòng 80 cm [@shibuya2007] | một vòng nhỏ hơn |
| bề rộng của một máy dò | khoảng 4 mm ở nhiều máy [@vandenberghe2016] | máy dò nhỏ hơn, nhiều máy hơn |

: Điều gì làm cho một đốm rộng hơn thật. Dòng thứ hai bằng 0,0024 lần đường kính của vòng.

Vì vậy một máy cho cả cơ thể thấy được những đốm từ khoảng 4 mm trở lên [@conti2016]. Một cụm vài nghìn tế bào thì nhỏ hơn thế nhiều, và bức hình không cho thấy nó. *Một bức hình trống không nói rằng không có gì.*

Và có những đường là giả. Một photon có thể bật khỏi một electron trên đường đi và đến từ một phía sai. Khi đó đường thẳng chạy cạnh đốm. Hoặc hai photon của hai phân rã khác nhau tình cờ đến cùng lúc, và máy kẻ một đường ở nơi chẳng có gì. Một photon đã bật có năng lượng thấp hơn 511 keV, và điều đó làm lộ nhiều photon như thế. Trong một bức hình bình thường, khoảng bốn trên mười cặp đã bị tán xạ [@shukla2006]. Chương trình phải tính xem còn lại bao nhiêu cặp như thế, rồi trừ đi.

::: figure fig:pet-true-or-chance {fig=p10-13-check-true-or-chance-pair width=1}
Ba cặp tiếng lách tách, dùng cho @chk:pet-true-or-chance. Các đường lượn sóng màu xanh lục là đường đi thật của các photon. Đường nét đứt là đường mà máy kẻ.
:::

::: check chk:pet-true-or-chance
1. Trong các cặp A, B và C của @fig:pet-true-or-chance, cặp nào là cặp thật? Hai cặp kia hỏng ở đâu?
2. Một trong ba cặp có một photon quá ít năng lượng. Cặp nào?
3. Có người cho gấp đôi lượng chất có dấu vào một hình nhân chứa đầy nước. Số cặp thật thay đổi thế nào, và số cặp tình cờ thay đổi thế nào?
:::
