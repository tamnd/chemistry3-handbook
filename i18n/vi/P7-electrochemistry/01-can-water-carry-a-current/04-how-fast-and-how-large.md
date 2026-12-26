---
title: Nhanh bao nhiêu, và lớn bao nhiêu?
source: content/P7-electrochemistry/01-can-water-carry-a-current/04-how-fast-and-how-large.md
source_hash: 13b72b95
translator: agent:vi-2026-12
reviewed_by: ""
---

Đóng công tắc là đèn sáng. Nếu trong chất lỏng ion mang điện, thì chúng có nhanh đến thế không? Hãy đoán trước khi đọc tiếp: trong một giờ, một ion potassium đi được bao xa, khi trên mỗi xentimét nước có 1 V? Một mét? Một kilômét?

## Từ một phần góp đến một tốc độ {#sec:mob-speed}

Một ion trong điện trường lúc nào cũng bị đẩy, nhưng không phải lúc nào cũng nhanh thêm. Nước cản nó, và nó đi với tốc độ không đổi. Điện trường gấp đôi thì lực đẩy gấp đôi và tốc độ gấp đôi. Vậy ta chỉ cần một con số: tốc độ khi điện trường là 1 V/m.

::: definition def:mob-mobility (Độ linh động của ion) {lean="none: một định nghĩa"}
Một ion B đi với tốc độ không đổi $v_\mathrm{B}$ trong một điện trường có độ lớn $E$ thì có **độ linh động của ion**
$$ u_\mathrm{B} = \frac{v_\mathrm{B}}{E}. $$ {#eq:mob-mobility}
Đơn vị của nó là $\mathrm{(m/s)/(V/m)}$, tức là $\mathrm{m^2/(V\,s)}$. Tốc độ và độ linh động đều tính là số dương, dù ion mang dấu nào.
:::

Muốn tìm nó, chẳng ai phải ngồi nhìn một ion. Tốc độ đã nằm sẵn trong những viên gạch của @sec:mob-bricks.

::: derivation der:mob-mobility (Tốc độ nằm trong viên gạch) {lean="none: một phép đếm ngắn, kiểm tra bằng đơn vị"}
*Câu hỏi.* Một loại ion có nồng độ $c_\mathrm{B}$ và đi với tốc độ $v_\mathrm{B}$. Nó chở một dòng điện bao nhiêu qua một ô cửa có diện tích $A$?

*Đếm.* Trong một giây, mọi ion ở gần cửa hơn $v_\mathrm{B}\cdot\qty{1}{s}$ đều đi qua. Chúng chiếm một khối có thể tích $A v_\mathrm{B}\cdot\qty{1}{s}$. Vậy mỗi giây có lượng chất $c_\mathrm{B}Av_\mathrm{B}$ đi qua.

*Điện tích.* Một mol ion có số điện tích $z_\mathrm{B}$ thì mang điện tích $|z_\mathrm{B}|F$. Mật độ dòng điện là
$$ j_\mathrm{B} = |z_\mathrm{B}|F\,c_\mathrm{B}v_\mathrm{B} = |z_\mathrm{B}|F\,c_\mathrm{B}u_\mathrm{B}E. $$

*So sánh.* Theo @eq:mob-field, $j_\mathrm{B}/E$ là phần độ dẫn điện thuộc về B. Theo ý nghĩa của các viên gạch, phần ấy là $c_\mathrm{B}\lambda_\mathrm{B}$. Nồng độ tự mất đi:
$$ \lambda_\mathrm{B} = |z_\mathrm{B}|F\,u_\mathrm{B}. $$ {#eq:mob-lambda}

*Đơn vị.* C/mol nhân với m²/(V s) là (C/s)/V nhân với m²/mol. Một ampe cho mỗi vôn là một siemens, nên đây là S m²/mol.
:::

::: example ex:mob-speed-of-an-ion (Một giờ đi bộ)
Hệ là nước ở 25 °C có một ít potassium chloride. Trong nước có điện trường 1 V/cm, tức là 100 V/m. $\ce{K+}$ và $\ce{H+}$ đi nhanh bao nhiêu?

*Potassium.* $u = 74{,}5\times10^{-4}/96{\,}485 = \qty{7.72e-8}{m^2/(V s)}$. Vậy $v = 7{,}72\times10^{-8} \times 100 = 7{,}7\times10^{-6}$ m/s. Trong một giây đó là 7,7 micrômét, bằng một phần mười sợi tóc. Trong một giờ là 2,8 cm.

*Hydrogen.* $u = 350\times10^{-4}/96{\,}485 = \qty{36.3e-8}{m^2/(V s)}$, nên mỗi giây 36 micrômét và mỗi giờ 13 cm.

*So sánh.* Trong mắt một con ốc sên, cả hai đều đang đứng yên.
:::

::: figure fig:mob-race-of-an-hour {fig=p7-01-race-of-an-hour width=1}
Chín loại ion đi được bao xa trong một giờ ở 25 °C, trong điện trường 1 V/cm. Tính từ các độ dẫn điện giới hạn của [@fowle1920], riêng lithium lấy từ [@wikipediamolarconductivity2026]. Thứ tự xuất phát xếp theo điện tích.
:::

@fig:mob-race-of-an-hour có đủ cả đoàn chạy. Bảy ion đi sát nhau, trong khoảng từ 1,4 đến 2,8 cm. Hai ion bỏ xa cả đoàn. Ta để dành hai ion này cho mục sau.

Thế còn cái đèn? Nó không chờ ion nào đi tới nơi cả. Khi bạn đóng công tắc, *điện trường* dựng lên khắp mạch gần như ngay lập tức, và mọi ion cùng xuất phát, kể cả những ion ở sát bản cực. Ion đầu tiên gặp kim loại là ion vốn đứng cạnh nó từ đầu. Giống như một ống nước đã đầy: bạn mở vòi thì nước chảy ra ở đầu kia ngay, nhưng đó không phải là nước vừa ra khỏi vòi.

## Một chút trôi trong điệu nhảy hỗn loạn {#sec:mob-dance}

Đừng hình dung các ion này đi thẳng hàng. Một ion trong nước bị va từ mọi phía và nhảy lung tung, dù có điện trường hay không.

::: example ex:mob-push-against-heat (Lực đẩy đấu với nhiệt)
Hệ là một ion $\ce{K+}$ trong cùng điện trường 100 V/m ấy. Trên quãng đường 1 nm, chừng ba phân tử nước, điện trường cho nó bao nhiêu năng lượng? Hãy so với năng lượng của chuyển động nhiệt.

*Điện trường.* $e E \cdot \qty{1}{nm} = 1{,}602\times10^{-19} \times 100 \times 10^{-9} = \qty{1.6e-26}{J}$.

*Nhiệt.* $k_\mathrm{B}T = \qty{4.1e-21}{J}$ ở 25 °C.

*Tỉ số.* $3{,}9\times10^{-6}$. Điện trường chỉ có bốn phần triệu so với nhiệt.
:::

Vậy ở mỗi bước mà nhiệt gây ra, điện trường chỉ làm lệch cơ may đi vài phần triệu. Trong @fig:mob-drift-in-the-dance, nếu mỗi bước dài 1 nm, điện trường phải mạnh hơn chừng một trăm nghìn lần. Nếu không, bạn sẽ chẳng thấy trôi đi chút nào trong ít bước như vậy.

::: figure fig:mob-drift-in-the-dance {fig=p7-01-drift-in-the-dance width=1}
Mô phỏng bước đi ngẫu nhiên của mười hai ion với các bước dài bằng nhau, tất cả từ một điểm. Bên trái không có điện trường. Bên phải có một điện trường mạnh đến mức cơ may ở mỗi bước là 60 trên 40. Hai nửa dùng cùng một dãy số ngẫu nhiên. Điện trường thật trong một bình đo yếu hơn rất nhiều. Dấu chữ thập là vị trí trung bình lúc cuối.
:::

Một lực đẩy yếu đến thế thì làm sao thắng được? Nhờ kiên nhẫn. Một bước đi ngẫu nhiên không nhớ mình định đi đâu, nên nó chỉ loang rộng theo căn bậc hai của thời gian. Còn sự trôi thì cộng dồn theo chính thời gian. Với $\ce{K+}$ ở 1 V/cm, trong một giây nó loang ra 63 micrômét và chỉ trôi 7,7. Sau 67 giây, cả hai đều là nửa milimét. Sau một giờ, nó loang ra 4 mm, còn trôi được 28 mm.

## Lực cản cho biết kích thước {#sec:mob-drag}

Tốc độ không đổi nghĩa là có hai lực bằng nhau. Điện trường đẩy với lực $|z_\mathrm{B}|eE$. Nước cản lại. Với một viên bi bán kính $r$ trong chất lỏng có độ nhớt $\eta_\mathrm{v}$, lực cản là $6\pi\eta_\mathrm{v}rv$, tức định luật Stokes mà bạn đã dùng trong P4 cho sự khuếch tán, @eq:cro-stokes-einstein. @fig:mob-drag-balance có cả hai lực. Hãy cho chúng bằng nhau và dùng $v = uE$:
$$ r = \frac{|z_\mathrm{B}|e}{6\pi\eta_\mathrm{v}u_\mathrm{B}}. $$ {#eq:mob-radius}

::: figure fig:mob-drag-balance {fig=p7-01-drag-balance width=0.9}
Một ion đang đi với tốc độ không đổi. Lực đẩy của điện trường và lực cản của nước dài bằng nhau. Nếu ion nhanh hơn, lực cản sẽ thắng và làm nó chậm lại.
:::

::: example ex:mob-radius-from-drag (Ba kích thước từ ba tốc độ)
Tính theo lực cản ở 25 °C thì $\ce{Na+}$, $\ce{K+}$ và $\ce{H+}$ có bán kính bao nhiêu? Độ nhớt của nước là $\qty{0.890e-3}{Pa s}$ [@iapws2011].

*Sodium.* $u = \qty{5.28e-8}{m^2/(V s)}$, và
$$ r = \frac{\qty{1.602e-19}{}}{6\pi \times \qty{0.890e-3}{} \times \qty{5.28e-8}{}} = \qty{1.81e-10}{m} = \qty{181}{pm}. $$

*Potassium.* Nó nhanh hơn $7{,}72/5{,}28 = 1{,}46$ lần, nên bán kính nhỏ hơn đúng bấy nhiêu lần: 124 pm.

*Hydrogen.* $181 \times 5{,}28/36{,}3 = \qty{26}{pm}$.

*Hãy nhìn các kết quả.* Trong tinh thể, ion sodium có bán kính 102 pm, còn potassium là 138 pm [@wikipediaionicradius2026]. Trong nước, thứ tự bị đảo ngược. Và 26 pm thì nhỏ hơn mọi nguyên tử.
:::

Điều lạ thứ nhất có một lí do mà bạn thấy được trong @fig:mob-ion-with-its-water. Ion nhỏ có cùng điện tích với ion lớn, nhưng tâm của nó ở gần nước hơn. Vì vậy nó hút các phân tử nước mạnh hơn và giữ lại vài phân tử. Thứ đang đi không phải là ion trong tinh thể. Đó là ion cùng với nước của nó. Lithium nhỏ nhất trong nhóm, và nó phải mang nặng nhất. @fig:mob-size-that-moves đặt hai bán kính cạnh nhau.

::: figure fig:mob-ion-with-its-water {fig=p7-01-ion-with-its-water width=0.95}
Ion lithium và ion potassium với nước ở bên cạnh. Phía oxygen của nước quay về ion. Các quả cầu ion có bán kính như trong tinh thể, còn vòng gạch đứt có bán kính tính từ lực cản. Số phân tử nước chỉ là hình vẽ, không phải số đo.
:::

::: figure fig:mob-size-that-moves {fig=p7-01-size-that-moves width=0.95}
Hai bán kính của cùng một ion. Bán kính trong tinh thể tăng từ lithium đến potassium [@wikipediaionicradius2026]. Bán kính từ lực cản trong nước ở 25 °C thì giảm. Tính từ các độ dẫn điện giới hạn.
:::

Bây giờ hãy cẩn thận với chính con số. Theo lực cản, potassium có 124 pm, *nhỏ hơn* 138 pm của tinh thể, trong khi có thêm nước thì nó không thể nhỏ hơn lúc không có nước. Định luật Stokes dành cho một viên bi trong một chất lỏng trơn mịn. Ở đây viên bi chỉ to bằng chính các mẩu của chất lỏng. Vậy thứ tự của các bán kính này đáng tin, và những khác biệt lớn cũng thế. Các chữ số cuối thì không có giá trị gì. Điều lạ thứ hai, 26 pm của $\ce{H+}$, thì hoàn toàn không phải là một kích thước. Nó cho bạn biết rằng $\ce{H+}$ không đi như một viên bi.

## Cùng một ion, hai lí do để đi {#sec:mob-two-jobs}

Một giọt mực loang ra trong nước lặng, mà chẳng ai đẩy nó. Ion cũng loang ra như vậy. Ở S7 và P4 bạn đã có một con số cho việc này, hệ số khuếch tán $D$. Có phải đo lại nó cho từng ion không? Hãy nghĩ xem cái gì cản một ion đang loang ra: vẫn thứ nước ấy, với cùng lực cản ấy. Vậy hai con số đáng ra phải là một.

::: figure fig:mob-same-ion-two-jobs {fig=p7-01-same-ion-two-jobs width=1}
Một cái ống, hai con dốc. Nồng độ của một ion dương giảm dần về bên phải, nên ion loang sang phải. Điện trường hướng sang trái và đưa chúng trở lại. Khi hai dòng bằng nhau, không còn gì thay đổi nữa.
:::

::: derivation der:mob-einstein (Từ đi đến loang) {lean="none: lập luận là sự cân bằng của hai dòng; phần đại số ngắn"}
*Chuẩn bị.* Một cái ống có ion dương B, bên trái nhiều hơn bên phải, và một điện trường đẩy ion ấy sang trái (@fig:mob-same-ion-two-jobs). Hãy chờ đến khi không còn gì thay đổi.

*Hai dòng.* Theo định luật Fick, ion loang sang phải với $-D_\mathrm{B}\,\mathrm{d}c/\mathrm{d}x$ trên mỗi đơn vị diện tích. Điện trường chở $c\,u_\mathrm{B}|E|$ sang trái. Khi đứng yên, hai dòng bằng nhau:
$$ -D_\mathrm{B}\,\frac{\mathrm{d}c}{\mathrm{d}x} = c\,u_\mathrm{B}|E|. $$

*Vẫn sự đứng yên ấy, nhìn từ năng lượng.* Khi đứng yên, thế điện hoá ở @eq:pot-electrochemical có cùng giá trị ở mọi chỗ. Trong dung dịch loãng, phần do nồng độ thay đổi $RT\,\mathrm{d}\ln c$, còn phần do điện thế thay đổi $z_\mathrm{B}F\,\mathrm{d}\varphi$. Tổng của chúng bằng 0, và $|\mathrm{d}\varphi/\mathrm{d}x| = |E|$, nên
$$ -\frac{\mathrm{d}c}{\mathrm{d}x} = \frac{z_\mathrm{B}F}{RT}\,c\,|E|. $$

*Thay vào.* Bây giờ $c$ và $|E|$ có ở cả hai vế và tự mất đi:
$$ D_\mathrm{B} = \frac{u_\mathrm{B}RT}{|z_\mathrm{B}|F}. $$ {#eq:mob-einstein}
Với ion âm, điện trường hướng ngược lại, và nhờ $|z_\mathrm{B}|$ mà công thức vẫn như cũ.
:::

Đây là hệ thức Einstein cho ion. Nó đổi một điện trở thành một tốc độ loang. Với $\ce{K+}$,
$$ D = \frac{\qty{7.72e-8}{} \times \qty{8.314}{} \times \qty{298.15}{}}{\qty{96485}{}} = \qty{1.98e-9}{m^2/s}. $$
Đây là danh sách cho các ion mà tập này dùng, ở 25 °C và trong dung dịch loãng vô cùng.

| Ion | $u$, $10^{-8}$ m²/(V s) | $D$, $10^{-9}$ m²/s | $r$ từ lực cản, pm |
| --- | --- | --- | --- |
| $\ce{H+}$ | 36,27 | 9,32 | (26) |
| $\ce{OH-}$ | 19,90 | 5,11 | (48) |
| $\ce{Cl-}$ | 7,83 | 2,01 | 122 |
| $\ce{K+}$ | 7,72 | 1,98 | 124 |
| $\ce{NO3-}$ | 7,32 | 1,88 | 131 |
| $\ce{Ag+}$ | 6,58 | 1,69 | 145 |
| $\ce{Na+}$ | 5,28 | 1,36 | 181 |
| $\ce{CH3COO-}$ | 4,23 | 1,09 | 226 |

Với một ion thường gặp, hãy nhớ "hơn $10^{-9}$ m²/s một chút". Chương 9 cần đến nó ở mọi trang, vì ở đó các ion phải loang tới điện cực.

::: check chk:how-fast-and-how-large
1. Độ linh động của một ion có *hai* điện tích được tính từ $\lambda^\circ = 120\times10^{-4}$ S m²/mol. Ion ấy có nhanh hơn $\ce{K+}$ không?
2. Nước ở 0 °C nhớt gấp đôi nước ở 25 °C. Bạn nghĩ tốc độ của $\ce{Na+}$ sẽ thế nào?
3. Điện trường 1 V/cm tác dụng một phút lên một lớp mỏng $\ce{K+}$. Cái nào lớn hơn, đoạn trôi hay độ loang?
4. Trong tinh thể, $\ce{Li+}$ nhỏ hơn $\ce{Na+}$. Trong nước, ion nào đi nhanh hơn, và vì sao?
:::
