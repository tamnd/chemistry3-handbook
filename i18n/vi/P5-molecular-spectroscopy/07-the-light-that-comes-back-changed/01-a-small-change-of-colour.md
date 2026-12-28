---
title: Một sự đổi màu nho nhỏ
source: content/P5-molecular-spectroscopy/07-the-light-that-comes-back-changed/01-a-small-change-of-colour.md
source_hash: bc9ef01b
translator: agent:vi-2026-12
reviewed_by: ""
---

Phần lớn ánh sáng đi ngang một phân tử không hề chạm đến nó. Một ít bị hắt sang bên. Và một chút trong số đó trở về với một màu khác; phần nhỏ này đã gặp phân tử trong lúc nó đang múa.

## Một vạch mờ sau hai ngày {#sec:ram-two-days}

Năm 1928, C. V. Raman và K. S. Krishnan kể trong một bức thư ngắn về một loại ánh sáng mới [@raman1928]. Ánh sáng một màu đi vào một chất lỏng, và ở bên cạnh đi ra một chút ánh sáng có những màu khác [@wikipediaramanscattering2026]. Hai người ở Moskva, Landsberg và Mandelstam, tìm thấy đúng điều ấy trong cùng những tuần đó [@wikipediaramanscattering2026]. Raman nhận giải Nobel cho việc này năm 1930 [@nobelraman1930], và ánh sáng ấy mang tên ông.

Chất khí loãng hơn chất lỏng nhiều, nên dấu vết của nó yếu hơn nhiều. Franco Rasetti thử việc này vào mùa đông sau đó, ở Pasadena, California. Đèn của ông là một đèn thuỷ ngân (mercury). Chúng tôi chỉ kể về cái đèn này, và không ai làm theo: ánh sáng tử ngoại của nó làm bỏng da và mắt [@wikipediagermicidal2026], còn hơi thuỷ ngân thì độc [@epamercuryhealth2026]. Ông cho ánh sáng của đèn chiếu vào một chất khí và đặt một tấm kính ảnh ở chỗ ánh sáng đi ra bên cạnh. Rồi ông đợi, hai ngày và hơn nữa [@rasetti1929].

Sau thời gian ấy, tấm kính ảnh có các vạch của đèn, đen và dày. Và bên cạnh chúng có vài vạch mờ mà đèn không có.

| Chất khí | Vạch của đèn | Vạch mới, cm⁻¹ | Khoảng cách, cm⁻¹ |
| --- | --- | ---: | ---: |
| nitơ | 404,7 nm, tím | 22 374 | 2330 |
| nitơ | 435,8 nm, xanh lam | 20 598 | 2339 |
| oxygen | 435,8 nm, xanh lam | 21 384 | 1553 |
| carbon monoxide | 404,7 nm, tím | 22 550 | 2154 |
| carbon monoxide | 435,8 nm, xanh lam | 20 781 | 2156 |

: Các vạch mới năm 1929 [@rasetti1929]. Rasetti nói rằng các con số của ông có thể sai đến mười cm⁻¹.

(Carbon monoxide có mặt trong bảng này với tư cách một phân tử, và chúng ta chỉ gặp nó trên giấy. Không ai nhìn thấy hay ngửi thấy chất khí này, và nó giết người. Mỗi ngôi nhà có đốt một thứ gì đó đều cần một máy báo khí này [@epaco2026].)

Hãy nhìn hai hàng của nitơ. Hai vạch mới đứng ở hai chỗ khác nhau. Nhưng cột cuối nói gần như cùng một con số hai lần. Bạn có nhận ra con số ấy không? Dao động của nitơ có bậc 2330 cm⁻¹ [@huberherzberg2026]. Trong ánh sáng hồng ngoại, chúng ta không thấy được bậc này, vì hai nguyên tử bằng nhau không có lưỡng cực. Nó đây rồi.

## Hai cái đèn, một khoảng cách {#sec:ram-two-lamps}

Một photon đi vào với năng lượng của ánh sáng tím. Một photon khác đi ra với ít năng lượng hơn. Phần còn lại đã ở lại trong phân tử: một bậc của điệu múa. Phân tử không để ý đến màu của photon. Nó lấy đúng giá của một bậc từ mỗi cái đèn.

::: definition def:ram-shift (Độ dời Raman) {lean="none: một định nghĩa"}
Ánh sáng có số sóng $\tilde\nu_0$ chiếu vào một mẫu, và ánh sáng có số sóng $\tilde\nu_\mathrm{out}$ đi ra. **Độ dời Raman** là
$$ \Delta\tilde\nu = \tilde\nu_0 - \tilde\nu_\mathrm{out}. $$ {#eq:ram-shift}
Đó là năng lượng mà ánh sáng đã để lại trong phân tử, viết thành số sóng. Nó dương khi ánh sáng mất năng lượng, và âm khi ánh sáng được thêm năng lượng.
:::

::: figure fig:ram-shift-stays {fig=p5-07-shift-stays-when-the-lamp-changes width=1 interactive=shift-stays-when-the-lamp-changes}
Nitơ với hai cái đèn, tính cho một bậc 2330 cm⁻¹. Thang trên tính bằng số sóng: hai mũi tên dài như nhau. Thang dưới tính bằng nanômét: chính hai mũi tên ấy dài 42 và 49 nm.
:::

Vậy lời đáp cho câu hỏi ở trang đầu của chương là: vạch mới *đi theo đèn*. Cái ở lại là khoảng cách. Và nó chỉ ở lại trên thang năng lượng, tính bằng số sóng. Tính bằng nanômét thì ngay cả khoảng cách cũng thay đổi. Đây là một phép tính cho thấy điều đó.

::: example ex:ram-two-lamps (Vạch mới sẽ đứng ở đâu?)
Nitơ lấy một bậc 2330 cm⁻¹. Vạch mới của nó đứng ở đâu với ánh sáng 404,66 nm, và ở đâu với ánh sáng 435,83 nm?

Trước hết là ước đoán. Ánh sáng mới đỏ hơn hay tím hơn ánh sáng của đèn? Nó đã mất năng lượng, nên nó đỏ hơn, và bước sóng của nó dài hơn.

Phép tính. Đổi sang số sóng, trừ, rồi đổi trở lại.
$$ \frac{10^7}{\qty{404.66}{}} = \qty{24712}{}, \quad \qty{24712}{} - 2330 = \qty{22382}{}, \quad \frac{10^7}{\qty{22382}{}} = \qty{446.8}{}\ \text{nm}. $$
$$ \frac{10^7}{\qty{435.83}{}} = \qty{22945}{}, \quad \qty{22945}{} - 2330 = \qty{20615}{}, \quad \frac{10^7}{\qty{20615}{}} = \qty{485.1}{}\ \text{nm}. $$

*Nhìn lại.* Khoảng cách thứ nhất là 42,1 nm, khoảng cách thứ hai là 49,3 nm. Nếu trừ các số nanômét, bạn được một "dao động" sai, thay đổi theo đèn. Vì thế hãy luôn đi qua số sóng. (Một phòng thí nghiệm cẩn thận còn hiệu chỉnh cho không khí. Sóng ánh sáng trong không khí ngắn hơn trong chân không 3 phần 10 000. Ở đây điều đó không thay đổi gì mà bạn thấy được.)
:::

Vì thế trục của một phổ Raman mang độ dời, chứ không mang màu của ánh sáng. Khi ấy hai phòng thí nghiệm với hai cái đèn in ra cùng một bức hình. Chính cái đèn đứng ở số 0.

## Ba cách đi tiếp {#sec:ram-three-fates}

Điều gì có thể xảy ra với một photon gặp một phân tử mà màu của nó không hợp?

::: figure fig:ram-three-fates {fig=p5-07-three-fates-of-light width=1}
Ba cách đi tiếp, do chúng tôi vẽ. Gần như toàn bộ ánh sáng đi qua. Một phần nhỏ bị hắt sang bên với màu của chính nó. Một phần tí xíu đi ra với một màu khác, và khi ấy phân tử có thêm một bậc.
:::

Phần lớn các photon đi qua mà không thay đổi. Một số đi sang bên và giữ màu của mình. Đó là ánh sáng làm cho bầu trời xanh, và tên nó là *ánh sáng Rayleigh*. Và một vài photon đi sang bên với màu đã đổi. Đó là ánh sáng Raman.

Vài là bao nhiêu? Trong một chất rắn trong suốt hay một chất lỏng, có từ một phần nghìn đến một phần mười nghìn số photon bị hắt sang bên. Chỉ khoảng một trong một *triệu* photon đi ra với màu đã đổi [@wikipediaramanscattering2026].

::: figure fig:ram-one-in-a-million {fig=p5-07-one-in-many-millions width=1}
Bên trái là một triệu photon vẽ thành một hình vuông đúng tỉ lệ, và bên phải là góc của nó, phóng to 18 lần. Cái góc nhỏ màu xám là phần bị hắt sang bên với màu của chính nó, ở đây là một phần nghìn. Photon đã đổi màu là dấu chấm duy nhất.
:::

Con số này giải thích hai ngày của Rasetti, vì trong một chất khí, số phân tử nằm trên đường đi ít hơn trong một chất lỏng hàng trăm lần. Nó cũng giải thích vì sao phương pháp này ngủ yên một thời gian dài, cho đến khi có những cái đèn chỉ một màu thuần khiết mà đủ mạnh, tức là laser. Những cái đèn như thế thuộc về một cái máy đóng kín, và chúng ta sẽ đến với nó ở @sec:ram-machine.

Có một điều đã *không* xảy ra trong tất cả chuyện này: phân tử không nuốt photon. Ánh sáng tím có 24 712 cm⁻¹, và nitơ không có mức nào ở độ cao ấy. Không có chỗ nào để photon ở lại. Làm sao ánh sáng có thể để lại năng lượng mà không bị lấy mất? Đó là câu hỏi của mục sau.

::: figure fig:ram-check-find {fig=p5-07-check-find-the-line width=1}
Cho phần tự kiểm tra: một đèn xanh lục 532 nm chiếu vào oxygen, chất có bậc 1556 cm⁻¹. Có ba chỗ được đánh dấu. Chỗ nào đúng?
:::

::: check chk:ram-find-the-line (Tự kiểm tra)
1. Vạch mới của oxygen đứng ở chỗ nào trong ba chỗ của @fig:ram-check-find?
2. Có người tìm thấy một vạch cách đèn 500 nm một khoảng 30 nm, và với một cái đèn khác thì tìm thấy một vạch cách 40 nm. Cả hai có thể thuộc về cùng một điệu múa không? Bạn tính gì?
3. Một vạch mới đứng ở phía *bên kia* của đèn, với năng lượng nhiều hơn. Trước đó phân tử hẳn phải có gì?
:::
