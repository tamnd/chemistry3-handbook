---
title: Hai quả cầu và một lò xo
source: content/A2-structure-determination-by-spectroscopy/05-singing-bond/01-two-balls-and-a-spring.md
source_hash: 2693dd6c
translator: agent:vi-2026-12
reviewed_by: ""
---

Một cái túi nhỏ treo vào sợi dây cao su. Có người kéo nó xuống một chút rồi thả ra. Nó đi lên đi xuống theo nhịp riêng của nó. Kéo xa hơn một chút thì nó chạy nhanh hơn, nhưng thời gian cho một lần dao động vẫn như trước. Hai điều quyết định thời gian ấy: dây cao su cứng đến đâu, và cái túi nặng đến đâu. Bạn sẽ làm việc này trong @lab:ifr-rubber, có kính bảo hộ và có người lớn.

Hai nguyên tử có liên kết ở giữa cũng làm đúng như thế.

## Một nốt, đếm trong một xentimét {#sec:ifr-wavenumber}

Liên kết C=O dao động khoảng $5 \times 10^{13}$ lần trong một giây. Ánh sáng cũng là sóng, và ánh sáng có tần số ấy dài 5,83 µm. Sóng này dài hơn sóng ánh sáng lục chừng mười lần, và mắt ta không thấy nó. Đó là [ánh sáng hồng ngoại]{.idx}.

Không ai thích viết $5{,}1 \times 10^{13}$ nhiều lần mỗi ngày. Vì vậy những người đo loại ánh sáng này đếm thứ khác. Họ đặt sóng dọc theo cây thước và hỏi: có bao nhiêu sóng nằm vừa trong một xentimét? Với ánh sáng 5,83 µm, con số là 1715.

::: definition def:ifr-wavenumber (Số sóng) {lean="none: định nghĩa của một đại lượng đo được"}
**Số sóng** $\tilde{\nu}$ của ánh sáng cho biết có bao nhiêu sóng nằm trong một xentimét. Với bước sóng $\lambda$ và tần số $\nu$ của ánh sáng trong chân không, và tốc độ ánh sáng $c$,
$$ \tilde{\nu} = \frac{1}{\lambda} = \frac{\nu}{c}. $$ {#eq:ifr-wavenumber}
Đơn vị của nó là một trên xentimét, cm⁻¹.
:::

Hãy đọc "1715 cm⁻¹" là "1715 sóng trong một xentimét". Con số này còn một điểm hay nữa. Một gói ánh sáng có năng lượng $E = h\nu$ (@law:lin-photon), tức là $hc\tilde{\nu}$. Vậy số sóng lớn gấp đôi thì gói cũng có năng lượng gấp đôi. Với bước sóng thì ngược lại.

## Lò xo tạo ra nốt như thế nào {#sec:ifr-spring}

Giữa hai nguyên tử có liên kết, có một khoảng cách mà ở đó năng lượng thấp nhất (@mod:bon-curve). Ép hai nguyên tử lại gần nhau hơn thì chúng đẩy ra. Kéo chúng ra xa thì chúng kéo lại. Ở gần điểm thấp nhất, lực tăng đều theo mức thay đổi của độ dài, như ở một lò xo tốt.

::: definition def:ifr-force-constant (Hằng số lực) {lean="none: định nghĩa của một đại lượng đo được"}
Khi độ dài của liên kết thay đổi một lượng nhỏ $s$, lực kéo nó về là $-k_\mathrm{f}\, s$. Số $k_\mathrm{f}$ là **hằng số lực** của liên kết. Đơn vị của nó là niutơn trên mét, N/m.
:::

Liên kết đơn có khoảng 300 đến 800 N/m, liên kết đôi 900 đến 1300, liên kết ba 1500 đến 2300. Bạn sẽ tự tính những số này từ phổ. Một lò xo 500 N/m dài thêm một xentimét khi treo vào nó nửa kilôgam. Loại ấy mua được ngoài cửa hàng. Vậy nếu coi là lò xo thì liên kết chẳng có gì lạ. Điều lạ là thứ treo trên nó nhẹ đến mức nào.

Nhưng khi *mỗi* đầu treo một quả cầu thì tính khối lượng nào? Không phải tổng, cũng không phải khối lượng lớn hơn. Đó là [[reduced-mass>|khối lượng rút gọn]]
$$ m_\mathrm{r} = \frac{m_1 m_2}{m_1 + m_2}. $$ {#eq:ifr-reduced-mass}

::: theorem thm:ifr-spring (Nốt của hai quả cầu trên một lò xo) {lean="none: cơ học của hai chất điểm, suy ra trong bài"}
Hai nguyên tử có khối lượng $m_1$ và $m_2$ được nối bằng một lò xo có hằng số lực $k_\mathrm{f}$, và ngoài ra không có gì tác dụng lên chúng. Khi ấy chúng dao động với số sóng
$$ \tilde{\nu} = \frac{1}{2\pi c}\sqrt{\frac{k_\mathrm{f}}{m_\mathrm{r}}}. $$ {#eq:ifr-spring}
:::

::: derivation der:ifr-spring (Từ định luật Newton đến nốt)
Gọi $x_1$ và $x_2$ là vị trí của hai nguyên tử trên một đường thẳng, còn $s$ là phần liên kết dài thêm so với lúc nghỉ.

*Lực lên từng nguyên tử.* Khi $s$ dương, lò xo kéo nguyên tử 1 sang phải với lực $k_\mathrm{f}\, s$, và kéo nguyên tử 2 sang trái với cùng lực ấy. Lực bằng khối lượng nhân gia tốc, nên $m_1 a_1 = k_\mathrm{f}\, s$ và $m_2 a_2 = -k_\mathrm{f}\, s$.

*Chỉ độ dài là quan trọng.* Lượng $s$ tăng khi nguyên tử 2 đi sang phải và nguyên tử 1 đi sang trái. Vậy gia tốc của nó là
$$ a_2 - a_1 = -k_\mathrm{f}\, s \left( \frac{1}{m_1} + \frac{1}{m_2} \right) = -\frac{k_\mathrm{f}}{m_\mathrm{r}}\, s . $$
Ở bước cuối ta đã dùng $1/m_1 + 1/m_2 = (m_1 + m_2)/(m_1 m_2)$, và đó là $1/m_\mathrm{r}$. Hai nguyên tử đã trở thành *một* quả cầu có khối lượng $m_\mathrm{r}$, treo trên một lò xo gắn vào tường.

*Dao động.* Hãy thử $s = A\cos(2\pi\nu t)$, một dao động có tần số $\nu$. Lấy tốc độ thay đổi của nó hai lần thì được gia tốc $-(2\pi\nu)^2 s$. Nó khớp nếu $(2\pi\nu)^2 = k_\mathrm{f}/m_\mathrm{r}$. Biên độ $A$ đã biến mất: dao động rộng và dao động hẹp có cùng một nốt.

*Sang số sóng.* Lấy căn rồi chia cho $2\pi c$.
:::

Hãy thử nó ở hai đầu mút trước khi tin nó. Nếu hai nguyên tử như nhau, $m_\mathrm{r}$ bằng một nửa của một khối lượng. Điều đó đúng: điểm giữa của lò xo đứng yên, và mỗi nguyên tử treo trên nửa lò xo, mà nửa lò xo thì cứng gấp đôi. Nếu một nguyên tử nặng hơn nguyên tử kia rất nhiều, $m_\mathrm{r}$ là khối lượng của nguyên tử nhẹ. Nguyên tử nặng khi ấy là bức tường.

Để tính bằng bút chì, hãy gom mọi đơn vị vào một con số. Với $k_\mathrm{f}$ tính bằng N/m và $m_\mathrm{r}$ tính bằng đơn vị khối lượng nguyên tử,
$$ \tilde{\nu} = \qty{130.28}{}\ \text{cm}^{-1} \times \sqrt{\frac{k_\mathrm{f}}{m_\mathrm{r}}} . $$ {#eq:ifr-pencil}
Con số ấy là $\sqrt{1/(1{,}66054 \times 10^{-27})}$ chia cho $2\pi \times 2{,}99792 \times 10^{10}$, trong đó có tốc độ ánh sáng tính bằng xentimét trên giây.

::: example ex:ifr-c-o (Một, hai và ba)
Carbon và oxygen có thể nối với nhau bằng một, hai hoặc ba cặp electron. Lần nào khối lượng cũng là 12,000 và 15,995 u, nên
$$ m_\mathrm{r} = \frac{\qty{12.000}{} \times \qty{15.995}{}}{\qty{27.995}{}} = \qty{6.856}{u}. $$

*C-O* với 500 N/m: $130{,}28 \times \sqrt{500/6{,}856} = 130{,}28 \times 8{,}540 = 1113$ cm⁻¹.

*C=O* với 1200 N/m: $130{,}28 \times \sqrt{1200/6{,}856} = 130{,}28 \times 13{,}23 = 1724$ cm⁻¹.

*Carbon monoxide* với 1860 N/m: $130{,}28 \times \sqrt{1860/6{,}856} = 130{,}28 \times 16{,}47 = 2146$ cm⁻¹.

*Kiểm tra.* Với khí carbon monoxide, số đo là 2143 cm⁻¹ [@nistcovib2026]. Các lò xo ở đây là những số tròn mà chúng tôi chọn cho khớp. Điều công thức cho bạn là thứ tự, và khoảng cách giữa ba nốt.
:::

::: example ex:ifr-ch-and-cd (Cùng lò xo, khác quả cầu)
Liên kết C-H có khoảng 500 N/m, bằng C-O. Vì sao nó không hát ở cùng một chỗ? Khối lượng rút gọn của nó là $12{,}000 \times 1{,}0078/13{,}0078 = 0{,}9297$ u. Số này nhỏ hơn bảy lần, nên
$$ \tilde{\nu} = \qty{130.28}{} \times \sqrt{\frac{500}{\qty{0.9297}{}}} = \qty{130.28}{} \times \qty{23.19}{} = 3021\ \text{cm}^{-1}. $$

Bây giờ lấy hydrogen nặng, 2,0141 u. Electron không cảm thấy neutron thêm vào, nên lò xo vẫn thế. Chỉ quả cầu thay đổi: $m_\mathrm{r} = 12{,}000 \times 2{,}0141/14{,}0141 = 1{,}7246$ u, và
$$ \tilde{\nu} = \qty{130.28}{} \times \sqrt{\frac{500}{\qty{1.7246}{}}} = \qty{130.28}{} \times \qty{17.027}{} = 2218\ \text{cm}^{-1}. $$

*Kiểm tra.* Tỉ số phải bằng căn của tỉ số hai khối lượng rút gọn, $\sqrt{1{,}7246/0{,}9297} = 1{,}362$. Và $3021/2218 = 1{,}362$.
:::

@fig:ifr-mass-against-note gom cả hai tác động vào một hình. Đi lên từ đường cong này đến đường cong kia thì lò xo cứng dần. Đi sang phải dọc theo một đường cong thì nguyên tử nặng dần.

::: figure fig:ifr-mass-against-note {fig=a2-05-mass-against-note width=1}
Số sóng theo khối lượng rút gọn, với lò xo 500, 1000 và 1500 N/m, tính bằng @eq:ifr-spring. Các liên kết với hydrogen đều nằm ở đầu dốc bên trái. Vì vậy hydrogen nặng dời một dải đi rất xa, còn carbon nặng thì hầu như không.
:::

::: figure fig:ifr-spring-slider {fig=a2-05-spring-slider interactive=spring-slider width=1}
Chọn một lò xo và hai nguyên tử, rồi đọc nốt ở bên dưới. Trên giấy bạn thấy liên kết C=O với 1200 N/m.
:::

## Câu trả lời cho phần dự đoán {#sec:ifr-heavy-hydrogen}

::: example ex:ifr-oh-od (O-H và O-D)
Một liên kết O-H không có láng giềng nào kéo thì có khoảng 770 N/m. Với khối lượng 15,995 và 1,0078 u, khối lượng rút gọn là 0,9481 u, và nốt là $130{,}28 \times \sqrt{770/0{,}9481} = 3713$ cm⁻¹. Với O-D, khối lượng ấy là 1,7888 u, và nốt là $130{,}28 \times \sqrt{770/1{,}7888} = 2703$ cm⁻¹.

Tỉ số là 1,374. Vậy vùng lõm rộng của alcohol, gần 3340 cm⁻¹, sẽ dời về khoảng $3340/1{,}374 = 2430$ cm⁻¹.
:::

Vùng lõm đi xuống, sang bên phải, hơn chín trăm đơn vị. Nếu bạn chọn "vẫn ở chỗ ấy" thì bạn đã nói một điều đúng về liên kết: lò xo của nó *vẫn* như trước. Nhưng một nốt là do lò xo và các quả cầu cùng làm ra.

Thiên nhiên có đồng ý không? Nước và nước nặng đã được đo ở thể khí. Ba nốt của nước nằm ở 3657, 1595 và 3756 cm⁻¹, còn ba nốt của nước nặng ở 2671, 1178 và 2788 [@nistwatervib2026; @nistheavywatervib2026]. Các tỉ số là 1,369; 1,354 và 1,347. Hai quả cầu trên lò xo nói 1,374. Chúng đúng đến mức hai phần trăm, và chỗ lệch còn lại đến từ những điều mà mô hình bỏ qua. Trong nước, nguyên tử oxygen dao động cùng *hai* nguyên tử hydrogen. Và một liên kết thật không phải là lò xo hoàn hảo, vì khi dài ra nó mềm đi.

Nhà hoá học dùng được điều này. Khi một mẫu đã tiếp xúc với nước nặng, các nguyên tử hydrogen trên oxygen và nitơ đã đổi chỗ với hydrogen nặng, còn những nguyên tử trên carbon thì phần lớn vẫn ở lại. Dải nào đã dời đi thì trước đó là O-H hoặc N-H.

## Vì sao một phần hát, chứ không phải cả phân tử? {#sec:ifr-one-part}

Phân tử không phải là hai quả cầu. Propanone có mười quả, và mọi lò xo đều buộc vào nhau. Vì sao liên kết C=O lại có nốt của riêng nó?

Hãy nghĩ đến một hàng xích đu treo chung trên một thanh ngang. Đẩy một chiếc. Nếu chiếc bên cạnh có dây dài bằng nó, chẳng mấy chốc chiếc ấy cũng đung đưa. Nếu dây của nó dài khác, nó gần như treo yên. Những thứ dao động cùng nốt thì truyền chuyển động cho nhau, còn những thứ khác nốt thì để yên cho nhau.

Lò xo của C=O có 1200 N/m, còn láng giềng của nó, các liên kết C-C, có chừng một phần ba số ấy. Nốt của chúng nằm cách xa, gần 1000 cm⁻¹. Vì thế liên kết C=O giữ chuyển động gần như cho riêng mình. Trong propanone là vậy, và trong một phân tử một trăm nguyên tử cũng vậy. Phần còn lại của phân tử chỉ là bức tường mà liên kết treo vào, và bức tường không làm nốt đổi nhiều. Đó là nửa thứ hai của câu hỏi trong chương này.

Các liên kết với hydrogen ở riêng một mình vì lí do kia. Nguyên tử hydrogen nhẹ đến mức phần còn lại hầu như không nhúc nhích.

Nhưng hãy xếp bốn hay năm liên kết C-C thành dãy, xen vào đó vài liên kết C-O. Tất cả có lò xo gần bằng nhau và khối lượng gần bằng nhau. Lúc này chuyển động nào cũng chạy qua cả mạch, và không nốt nào thuộc về một liên kết. Kết quả là một đám đông các dải ở dưới 1500 cm⁻¹, phụ thuộc vào *toàn bộ* phân tử. Bạn sẽ gặp nó dưới tên khu rừng trong @sec:ifr-forest.

## Ba cách dao động {#sec:ifr-ways}

Hai nguyên tử chỉ có thể kéo dãn liên kết giữa chúng. Có ba nguyên tử thì nhiều cách hơn. Hãy xoay phân tử nước trong @fig:ifr-stretch-and-bend. Trong chuyển động thứ nhất, hai liên kết cùng dài ra. Trong chuyển động thứ hai, liên kết này dài ra trong lúc liên kết kia ngắn lại. Trong chuyển động thứ ba, độ dài liên kết giữ nguyên, còn góc thì mở ra rồi khép lại.

::: figure fig:ifr-stretch-and-bend {fig=a2-05-stretch-and-bend interactive=stretch-and-bend width=1}
Ba dao động của phân tử nước, với các nốt đo được ở thể khí [@nistwatervib2026]. Các mũi tên dài quá mức: trong dao động thật, một nguyên tử chỉ dời đi chừng một phần mười độ dài liên kết, hoặc ít hơn.
:::

Uốn một góc thì dễ hơn kéo dãn một liên kết, nên dao động uốn có nốt thấp: 1595 cm⁻¹ so với 3657 và 3756. Phân tử có $N$ nguyên tử thì có $3N - 6$ cách dao động, hoặc $3N - 5$ nếu mọi nguyên tử nằm trên một đường thẳng. Mỗi nguyên tử đi được theo ba hướng, vậy có $3N$ chuyển động. Trong ba chuyển động, cả phân tử dời chỗ, và trong ba chuyển động khác nó quay, và đó không phải là dao động. Phân tử thẳng chỉ có hai cách quay. Vậy nước có 3, còn propanone đã có đến 24.

## Ai im lặng? {#sec:ifr-silent}

Ánh sáng là một điện trường chỉ lên, rồi chỉ xuống, rồi lại chỉ lên. Trong phân tử, nó nắm được vào cái gì? Chỉ vào thứ có điện tích. Nếu một đầu liên kết hơi dương và đầu kia hơi âm, điện trường kéo hai đầu về hai phía ngược nhau, và nửa nhịp sau nó đẩy chúng lại gần nhau. Nếu ánh sáng có đúng nốt của liên kết, cú đẩy nào cũng đến đúng lúc, và dao động lớn dần. Ánh sáng đã mất một gói, và liên kết có gói ấy.

Trong phân tử nitơ, $\ce{N2}$, hai đầu như nhau, và chúng vẫn như nhau trong lúc dao động. Điện trường không tìm được gì để nắm. Phân tử có dao động, nhưng không ánh sáng hồng ngoại nào làm nó bắt đầu được. Vậy quy tắc là: một chuyển động chỉ hấp thụ ánh sáng hồng ngoại nếu [[dipole-moment|moment lưỡng cực]] của phân tử *thay đổi* trong chuyển động ấy (@fig:ifr-dipole-must-change).

::: figure fig:ifr-dipole-must-change {fig=a2-05-dipole-must-change width=1}
Bốn chuyển động. Nitơ, gần 2330 cm⁻¹, không cho dải nào, còn hydrogen chloride, gần 2885, thì có. Trong carbon dioxide, hai lực kéo triệt tiêu nhau khi hai liên kết cùng dãn, 1333, và không triệt tiêu khi một liên kết dãn còn liên kết kia co lại, 2349 [@nistn2vib2026; @huberherzberg2026; @nistco2vib2026].
:::

Hãy nhìn lại carbon dioxide. Lúc nghỉ, phân tử *không* có moment lưỡng cực. Vậy mà nó vẫn hấp thụ ánh sáng ở 2349 cm⁻¹. Khi một liên kết dài ra và liên kết kia ngắn lại, hai mũi tên không còn triệt tiêu nhau. Điều quan trọng là sự thay đổi, chứ không phải moment lúc nghỉ.

Từ đó có ba điều, và bạn sẽ dùng cả ba:

- liên kết có hai đầu khác nhau, như C=O hay O-H, thì giọng to;
- liên kết có hai đầu như nhau, trong một phân tử có hai nửa như nhau, thì im lặng;
- các liên kết nằm giữa hai loại ấy thì yếu hoặc mạnh, và khó đoán trước là yếu hay mạnh.

## Thiết bị vẽ cái gì {#sec:ifr-valley}

Thiết bị cho ánh sáng của mọi số sóng này đi qua một lớp mỏng của mẫu. Với từng số sóng, nó so phần ánh sáng đi ra với phần đã đi vào. Tỉ lệ đi ra là *độ truyền qua* $T$. Ở đâu không có liên kết nào dao động đúng nốt của ánh sáng thì toàn bộ ánh sáng đi qua, và đường kẻ chạy ở trên cùng, gần 100 %. Ở đâu có liên kết lấy mất ánh sáng thì đường kẻ sụt xuống (@fig:ifr-how-light-is-lost).

::: figure fig:ifr-how-light-is-lost {fig=a2-05-how-light-is-lost width=1}
Ánh sáng của ba nốt chiếu vào một lớp chất. Hai nốt đi qua, còn ở nốt thứ ba, một liên kết lấy mất phần lớn. Bên dưới là đường cong mà thiết bị vẽ ra: vùng lõm là phần ánh sáng bị thiếu. Hình tự đặt cho trang này.
:::

Một đường cong như thế là một **phổ hồng ngoại**. Số sóng đi từ 4000 ở bên *trái* đến 400 hoặc 600 ở bên *phải*. Đó là một thói quen cũ, và bạn sẽ quen với nó. Còn một dải là một *vùng lõm*. Tuy vậy người ta vẫn nói "dải mạnh", có khi nói cả "pic", và ý họ là một vùng lõm sâu.

Với độ sâu thì phải cẩn thận. Vùng lõm sâu bao nhiêu là do liên kết, nhưng cũng do lớp chất dày bao nhiêu. Trong một thiết bị nhỏ, mẫu nằm trên một tinh thể, và độ sâu còn tuỳ mẫu áp vào tinh thể có sát không. Vì vậy hãy so độ sâu của hai vùng lõm trong *cùng một* phổ, và đừng so một vùng lõm của phổ này với một vùng lõm của phổ khác.

::: check chk:ifr-higher-lower
@fig:ifr-check-higher-lower có năm cặp liên kết.

1. Trong mỗi cặp, liên kết nào có nốt cao hơn? Nêu lí do bằng một từ: *lò xo* hoặc *khối lượng*.
2. Ở cặp nào cả hai lí do cùng có mặt, và chúng có kéo về cùng một phía không?
3. Trong không khí của thiết bị có phân tử oxygen, $\ce{O2}$. Nó có cho dải nào không?
4. Trong thiết bị là không khí bình thường. Gần 2350 cm⁻¹ có một vùng lõm, dù trên tinh thể không có mẫu nào. Ai hát ở đó?
:::

::: figure fig:ifr-check-higher-lower {fig=a2-05-check-higher-lower width=1}
Năm cặp liên kết với lò xo và quả cầu của chúng. Hãy quyết định cho từng cặp trước khi tính bất cứ thứ gì.
:::
