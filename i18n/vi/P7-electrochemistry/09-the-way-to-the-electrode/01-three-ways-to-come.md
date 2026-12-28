---
title: Ba cách để đến nơi
source: content/P7-electrochemistry/09-the-way-to-the-electrode/01-three-ways-to-come.md
source_hash: c4e67046
translator: agent:vi-2026-12
reviewed_by: ""
---

Ta thử tin đúng lời hứa của Chương 7. Một điện cực có dòng trao đổi 0,01 mA/cm². Bạn đẩy nó ra xa lúc nghỉ 0,6 V. Dòng điện lớn bao nhiêu?

## Kim loại đang đói {#sec:way-hungry}

@law:btv-butler-volmer với $\alpha = 0{,}5$ cho $0{,}01\times\mathrm{e}^{0{,}3\times38{,}92}$, tức là khoảng 1200 mA trên mỗi xentimét vuông. Cho rằng mỗi hạt của chất phản ứng cho một electron, và nồng độ là 1 mmol/L. Để có 1,2 A, mỗi giây kim loại cần $1{,}2/96{\,}485 = 1{,}2\times10^{-5}$ mol chất phản ứng. Đó là toàn bộ chất có trong một lớp nước dày 12 cm, và cứ mỗi giây lại phải có từng ấy chất mới đến.

Chất ấy không đến kịp. Vậy lời hứa vỡ, và nó vỡ ở chất phản ứng chứ không ở kim loại. Trong phương trình của Chương 7, nồng độ *ngay ở mặt kim loại* nằm sẵn trong dòng trao đổi. Khi nồng độ ấy về không, không điện áp nào giúp được.

Bây giờ điều quyết định dòng điện là: những hạt mới đến nhanh bao nhiêu?

::: figure fig:way-three-ways {fig=p7-09-three-ways width=1}
Một điện cực dùng hết chất phản ứng của nó, nhìn theo ba cách. Bạn thấy một tấm kim loại trong cốc, và cạnh nó chẳng có gì đặc biệt. Các hạt: gần kim loại thì thưa, ở xa thì đông. Kí hiệu: nồng độ tăng từ không ở mặt kim loại đến giá trị của nó trong cốc. Kích thước không theo tỉ lệ.
:::

## Tự đi, bị kéo và trôi theo dòng {#sec:way-walk-pull-flow}

Một hạt có thể đến kim loại theo ba cách.

- **Nó tự đi.** Hạt nào cũng đi những bước ngẫu nhiên. Nơi bên này đông mà bên kia thưa thì số bước từ bên đông sang bên thưa nhiều hơn. Đó là [[diffusion>]].
- **Nó bị kéo.** Một ion trong điện trường thì trôi đi, như ở Chương 1. Sách gọi đó là *sự điện di*.
- **Nó trôi theo dòng.** Chính nước chuyển động và mang theo mọi thứ. Sách gọi đó là *sự đối lưu*.

Cả ba có thể cùng xảy ra, và các dòng hạt của chúng cộng lại. Gọi $J$ là lượng chất đi qua một mét vuông trong một giây. Với một loại ion B đi dọc một đường thẳng,
$$ J = -D\frac{\mathrm{d}c}{\mathrm{d}x} \;\mp\; u_\mathrm{B}\,c\,\frac{\mathrm{d}\varphi}{\mathrm{d}x} \;+\; c\,v. $$ {#eq:way-three-ways}
Số hạng thứ nhất là phần tự đi, với hệ số [[diffusion>|khuếch tán]] $D$. Số hạng thứ hai là phần bị kéo, với độ linh động $u_\mathrm{B}$ của @def:mob-mobility; dấu trên dành cho ion dương, dấu dưới cho ion âm. Số hạng thứ ba là phần trôi theo dòng, với tốc độ $v$ của nước.

::: example ex:way-one-second (Một giây đi được bao xa?)
Một ion có $D = \qty{7e-10}{m^2/s}$. Nó ở trong potassium chloride 0,1 mol/L ở 25 °C, và chất lỏng ấy đang mang 1 mA/cm². Trong một giây, ion đi được bao xa khi tự đi, khi bị kéo, và khi ở trong nước mà một cái thìa đẩy đi 1 cm/s?

*Tự đi.* Dọc một đường thẳng, quãng đường thường gặp là $\sqrt{2Dt} = \sqrt{1{,}4\times10^{-9}} = 3{,}7\times10^{-5}$ m, tức là 37 µm.

*Bị kéo.* Chất lỏng có độ dẫn điện 1,28 S/m [@shreiner2004]. Điện trường là $E = j/\kappa = 10/1{,}28 = 7{,}8$ V/m. Độ linh động là $u = DF/RT = \qty{2.7e-8}{m^2/(V s)}$ (@der:mob-einstein). Vậy ion trôi $2{,}7\times10^{-8}\times7{,}8 = 2{,}1\times10^{-7}$ m, tức là 0,2 µm.

*Trôi theo dòng.* Một xentimét, 10 000 µm.

*So sánh.* 37 với 0,2 với 10 000. Sau 100 giây, quãng tự đi chỉ dài gấp mười, 0,37 mm. Hai quãng kia dài gấp một trăm.
:::

Dòng nước thắng rất xa. Vậy cớ sao ta lại nói chuyện tự đi? Vì nước dính vào một bức tường rắn. Lớp nước chạm kim loại không chuyển động, và những lớp kế tiếp thì chuyển động chậm. Dòng nước đưa chất phản ứng đến *gần* kim loại, nhưng không đưa đến tận nơi được. *Đoạn cuối của con đường bao giờ cũng phải tự đi.*

## Một đám đông nhận lấy điện trường {#sec:way-extra-salt}

Điện trường chỉ kéo ion, và nó kéo mọi ion. Từ đó ta có một mẹo. Giả sử ta muốn thấy ion bạc tự đi mà không bị kéo. Ta thêm thật nhiều một thứ muối không phản ứng.

::: example ex:way-silver-in-a-crowd (Bạc giữa những người lạ)
Một dung dịch có 1 mmol/L silver nitrate và 100 mmol/L potassium nitrate ở 25 °C. Ở xa kim loại, ion bạc mang phần nào của dòng điện?

*Các phần.* Phần của một ion tỉ lệ với $c_\mathrm{B}\lambda_\mathrm{B}$ (@def:mob-transport-number). Tính theo $10^{-4}$ S m²/mol, các viên gạch là 63,5 cho $\ce{Ag+}$, 74,5 cho $\ce{K+}$ và 70,6 cho $\ce{NO3-}$ [@fowle1920].

*Tổng.* Bạc có $1\times63{,}5$, potassium $100\times74{,}5$ và nitrate $101\times70{,}6$. Cộng lại là 14 644.

*Kết quả.* $63{,}5/14{\,}644 = 0{,}43$ phần trăm. Không có potassium nitrate thì phần ấy là $63{,}5/(63{,}5 + 70{,}6) = 47$ phần trăm.
:::

::: figure fig:way-extra-salt-takes-the-field {fig=p7-09-extra-salt-takes-the-field width=1}
Bên trái: chỉ có silver nitrate. Ion bạc mang khoảng một nửa dòng điện, và điện trường mạnh. Bên phải: với potassium nitrate nhiều gấp một trăm lần, những ion lạ mang gần hết, và điện trường yếu. Số ion vẽ trong hình không theo tỉ lệ.
:::

Giờ hãy nhìn ngay ở kim loại. Ở đó chỉ bạc nhận electron, nên *toàn bộ* dòng điện là bạc. Ở xa, bạc mang chưa đến nửa phần trăm dòng điện. Phần bạc còn lại mà kim loại cần thì phải tự đi đến. Vậy khi có nhiều muối thêm vào, ta được phép quên số hạng thứ hai của @eq:way-three-ways. Sách gọi muối thêm này là *chất điện li nền*; tên tiếng Anh của nó là *supporting electrolyte*, chất điện li nâng đỡ. Nó chẳng nâng đỡ gì. Nó nhận lấy điện trường về phần mình.

Còn khi không có muối thêm thì sao? Khi ấy lực kéo giúp cho việc tự đi, và ở gần một kim loại đang ăn bạc, hai phần này mạnh đúng bằng nhau. Dòng điện lớn nhất khi ấy lớn gấp đôi. @exr:way-no-extra-salt suy ra hệ số hai này.

Vậy kế hoạch cho những trang tới rất đơn giản. Ta thêm muối, và lực kéo mất đi. Ta giữ chất lỏng yên, và dòng nước mất đi. Còn lại là một đám đông đi lung tung. Ta có tính được một đám đông lung tung làm gì không?

::: figure fig:way-check-which-way {fig=p7-09-check-which-way width=1}
Cho câu 1. Năm tình huống. Với mỗi tình huống, bạn gọi tên cách, hay những cách, đưa phần lớn chất phản ứng đến nơi.
:::

::: check chk:three-ways-to-come
1. Điền cột trống của @fig:way-check-which-way.
2. Bạn tăng thời gian lên gấp đôi. Quãng tự đi tăng mấy lần, và quãng bị kéo tăng mấy lần?
3. Một người bạn nói: "Có thêm potassium nitrate thì ion bạc không mang dòng điện nữa, nên bạc không thể bám lên kim loại." Chỗ nào đúng, và chỗ nào sai?
4. Có người thêm muối vào một dung dịch đường, và đường phản ứng ở kim loại. Muối thêm vào có làm thay đổi cách đường đi đến không?
:::
