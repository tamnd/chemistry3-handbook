---
title: Hai con lắc và carbon dioxide
source: content/F1-mathematics-for-chemists/09-matrices-and-eigenvalues/03-two-pendulums-and-co2.md
source_hash: aaa761c5
translator: agent:vi-2026-12
reviewed_by: ""
---

Hai con lắc bằng nhau treo trên một sợi dây chùng giữa hai cái ghế. Có người kéo con thứ nhất sang bên rồi thả ra. Nó dao động, còn con kia treo yên. Sau vài lần dao động, con thứ hai bắt đầu nhúc nhích. Nó dao động ngày càng rộng, còn con thứ nhất thì ngày càng hẹp. Sau khoảng nửa phút, con lắc thứ nhất *đứng yên* trong chốc lát, và toàn bộ chuyển động nằm ở con thứ hai (@fig:eig-pendulums). Rồi mọi chuyện quay ngược trở lại.

::: figure fig:eig-pendulums {fig=f1-09-pendulums-on-a-string width=1}
Hai con lắc trên một sợi dây chùng, lúc đầu và nửa phút sau. Sợi dây truyền chuyển động từ con này sang con kia. Hình vẽ các dao động dọc theo sợi dây để bạn nhìn thấy chúng. Trong bài thực hành, hai cái túi dao động ngang qua sợi dây.
:::

Vì sao con lắc thứ nhất dừng lại, khi không ai giữ nó? Chừng nào bạn còn theo dõi một con lắc, chuyển động này còn khó hiểu. Cốc glucose cũng thế, trước khi ta tách nó làm hai phần. Ở đây cũng có hai thứ đáng nhìn hơn.

## Hãy nhìn tổng và nhìn hiệu {#sec:eig-sum}

Trước hết là một điều cần biết về dao động. Một con lắc lệch khỏi chỗ của nó một chút, một đoạn $x$, thì bị kéo trở lại, và lực kéo tỉ lệ với $x$. Vậy gia tốc của nó, tức độ dốc của độ dốc, là $-\omega_0^2\,x$. Chuyển động đi với quy tắc này là một dao động đều đặn có chu kì $2\pi/\omega_0$, và dao động rộng hay hẹp cũng không đổi gì. Chương 10 cho thấy vì sao. Điều quan trọng là con số $\omega_0^2$. Lực kéo mạnh hay khối lượng nhỏ làm cho nó lớn, và dao động nhanh. (Với con lắc thì khối lượng bị triệt tiêu, vì lực hút của Trái Đất tăng cùng với nó.)

Bây giờ đến sợi dây. Khi cả hai con lắc cùng lệch đi một đoạn như nhau, nó không làm gì. Khi một con lệch xa hơn con kia, nó kéo hai con lại gần nhau. Với hai con lắc bằng nhau, lực kéo phụ thuộc vào hiệu $x_1 - x_2$:
$$ \frac{\mathrm{d}^2 x_1}{\mathrm{d}t^2} = -\omega_0^2\,x_1 - \kappa\,(x_1 - x_2), \qquad \frac{\mathrm{d}^2 x_2}{\mathrm{d}t^2} = -\omega_0^2\,x_2 - \kappa\,(x_2 - x_1). $$ {#eq:eig-pendulums}
Không giải riêng được phương trình nào, vì trong mỗi phương trình đều có con lắc kia. Số $\kappa$ (kappa) nói sợi dây ghép chúng với nhau mạnh đến mức nào.

::: derivation der:eig-pendulums (Tổng và hiệu không lẫn vào nhau)
*Cộng* hai phương trình. Các phần có $\kappa$ triệt tiêu:
$$ \frac{\mathrm{d}^2 (x_1 + x_2)}{\mathrm{d}t^2} = -\omega_0^2\,(x_1 + x_2). $$
*Trừ* phương trình thứ hai khỏi phương trình thứ nhất. Lần này các phần có $\kappa$ cộng lại:
$$ \frac{\mathrm{d}^2 (x_1 - x_2)}{\mathrm{d}t^2} = -(\omega_0^2 + 2\kappa)\,(x_1 - x_2). $$
Mỗi dòng chỉ chứa một đại lượng. Vậy tổng là một dao động đều đặn với $\omega^2 = \omega_0^2$. Hiệu cũng là một dao động đều đặn, nhưng nhanh hơn, với $\omega^2 = \omega_0^2 + 2\kappa$.
:::

Khi hai con lắc dao động cùng chiều, hiệu lúc nào cũng bằng không. Khi chúng dao động ngược chiều nhau, tổng lúc nào cũng bằng không. Hai chuyển động ấy giữ nguyên dạng của mình (@fig:eig-sum-difference). Trong mọi chuyển động khác, cả hai đại lượng cùng có mặt.

::: figure fig:eig-sum-difference {fig=f1-09-sum-and-difference width=1}
Hai chuyển động giữ nguyên dạng. Ở chuyển động thứ nhất, sợi dây không có việc gì để làm. Ở chuyển động thứ hai, nó góp sức kéo cả hai con lắc trở lại, nên chúng dao động nhanh hơn.
:::

Bạn đã thấy điều này rồi. Hãy viết @eq:eig-pendulums thành một bảng nhận các vị trí và cho các gia tốc:
$$ \begin{pmatrix} \omega_0^2 + \kappa & -\kappa \\ -\kappa & \omega_0^2 + \kappa \end{pmatrix}\begin{pmatrix} x_1 \\ x_2 \end{pmatrix}, \quad\text{với một dấu trừ đứng trước.} $$ {#eq:eig-pendulum-matrix}
Nó có dạng của @ex:eig-two: hai số bằng nhau trên đường chéo và hai số bằng nhau ở hai bên. Các vectơ riêng của nó là (1; 1) và (1; −1). Các giá trị riêng của nó là $\omega_0^2$ và $\omega_0^2 + 2\kappa$, tức bình phương của hai tần số. Tổng và hiệu không phải là một ý nghĩ may mắn. Chính ma trận có hai hướng ấy.

::: definition def:eig-mode (Mode chuẩn)
Một **mode chuẩn** là một chuyển động trong đó mọi phần dao động với cùng một tần số và đi qua vị trí cân bằng của mình vào cùng một lúc. Nó là một vectơ riêng của ma trận các lực kéo, và giá trị riêng của nó là $\omega^2$.
:::

## Vì sao dao động đi từ con này sang con kia {#sec:eig-beats}

Lúc đầu, chỉ có con lắc thứ nhất được kéo ra, chẳng hạn 6 cm. Điểm xuất phát là (6; 0), và nó là tổng của hai mode:
$$ \begin{pmatrix} 6 \\ 0 \end{pmatrix} = 3\begin{pmatrix} 1 \\ 1 \end{pmatrix} + 3\begin{pmatrix} 1 \\ -1 \end{pmatrix}. $$
Mỗi phần đi tiếp một cách độc lập, như hai phần của glucose. Nhưng ở đây không có gì tắt dần. Hãy lấy hai con lắc dài 0,50 m, với $\omega_0^2 = 19{,}6$ trên giây bình phương, và một sợi dây chùng với $\kappa = 0{,}43$ trên giây bình phương. Khi cùng chiều, chúng cần 1,419 s cho một lần dao động, còn khi ngược chiều thì cần 1,389 s. Mode thứ hai đi trước một chút, và mỗi lần dao động lại vượt thêm một chút. Sau 32,7 s, mode thứ nhất đã dao động 23,0 lần và mode thứ hai 23,5 lần. Chúng lệch nhau nửa lần dao động. Bây giờ, ở con lắc thứ nhất, hai phần triệt tiêu nhau, còn ở con lắc thứ hai, chúng cộng lại. @fig:eig-beats kể trọn câu chuyện.

::: figure fig:eig-beats {fig=f1-09-beats width=1 interactive=two-pendulums}
Vị trí của hai con lắc trong 70 s, sau khi con thứ nhất được kéo ra. Không có chuyển động nào mất đi. Nó đi từ con này sang con kia rồi trở về trong 65 s.
:::

Ở đây không con lắc nào quyết định điều gì. Hai dao động đều đặn có chu kì gần bằng nhau lệch dần khỏi nhau rồi lại gặp nhau. Trong @lab:eig-pendulums, bạn làm việc này bằng dây và đồng xu, và bạn đoán trước thời gian trao đổi từ hai phép đo ngắn.

## Hai liên kết chung một nguyên tử {#sec:eig-co2}

Bây giờ hãy cất sợi dây đi và lấy một phân tử. Trong carbon dioxide, mỗi liên kết C-O là một lò xo có cùng độ cứng $k$. Cho $s_1$ và $s_2$ nói hai liên kết dài hơn bình thường bao nhiêu. Liên kết thứ nhất, khi bị dãn, kéo oxygen của nó vào trong. Nó cũng kéo cả carbon, mà carbon lại là một đầu của liên kết *kia*. Đó chính là sợi dây giữa hai con lắc, và @fig:eig-co2-table sẽ cho thấy nó thành một con số.

::: derivation der:eig-co2 (Hai dao động kéo dãn của một chuỗi ba nguyên tử)
Cho các nguyên tử nằm trên một đường thẳng, và lấy chiều sang phải là chiều dương. Gia tốc là lực chia cho khối lượng.

*Bước 1. Các nguyên tử.* Oxygen bên trái chỉ chịu liên kết thứ nhất: $+k s_1/m_\mathrm{O}$. Oxygen bên phải chỉ chịu liên kết thứ hai: $-k s_2/m_\mathrm{O}$. Carbon chịu cả hai: $(k s_2 - k s_1)/m_\mathrm{C}$.

*Bước 2. Các liên kết.* Liên kết thứ nhất dài ra khi carbon đi sang phải nhanh hơn oxygen bên trái. Vậy hãy trừ hai gia tốc:
<!-- chb:allow U003 x and s are the places and stretches of this section -->
$$ \frac{\mathrm{d}^2 s_1}{\mathrm{d}t^2} = \frac{k s_2 - k s_1}{m_\mathrm{C}} - \frac{k s_1}{m_\mathrm{O}} = -k\left(\frac{1}{m_\mathrm{O}} + \frac{1}{m_\mathrm{C}}\right) s_1 + \frac{k}{m_\mathrm{C}}\,s_2. $$
Liên kết thứ hai có cùng phương trình ấy, với $s_1$ và $s_2$ đổi chỗ cho nhau.

*Bước 3. Ma trận.* Đưa dấu trừ ra đứng trước, như với hai con lắc:
$$ \begin{pmatrix} k/m_\mathrm{O} + k/m_\mathrm{C} & -k/m_\mathrm{C} \\ -k/m_\mathrm{C} & k/m_\mathrm{O} + k/m_\mathrm{C} \end{pmatrix}. $$ {#eq:eig-co2-matrix}

*Bước 4. Hai mode.* Nó lại có dạng ấy, nên (1; 1) và (1; −1) là các vectơ riêng, và các giá trị riêng là tổng và hiệu của hai con số trong đó:
<!-- chb:allow U003 x and s are the places and stretches of this section -->
$$ \omega_\mathrm{s}^2 = \frac{k}{m_\mathrm{O}}, \qquad \omega_\mathrm{a}^2 = k\left(\frac{1}{m_\mathrm{O}} + \frac{2}{m_\mathrm{C}}\right). $$ {#eq:eig-co2-modes}
:::

::: figure fig:eig-co2-table {fig=f1-09-co2-table width=1}
Bốn con số của ma trận từ đâu mà có. Con số nằm ngoài đường chéo chỉ chứa khối lượng của carbon, vì carbon là thứ mà hai liên kết có chung.
:::

::: lean der:eig-co2
**Một máy tính đã kiểm tra điều này.** Lean đã kiểm tra rằng tổng và hiệu của $s_1$ và $s_2$ là hai dao động đều đặn, với các bình phương trong @eq:eig-co2-modes. Với hai con lắc, Lean cũng đã kiểm tra điều tương tự. Nó còn kiểm tra cả đường cong của từng con lắc, sau khi con thứ nhất được kéo ra và cả hai bắt đầu từ lúc đứng yên. Mô hình được đưa vào như giả thiết: mỗi lực kéo tỉ lệ với một độ dãn, ba nguyên tử luôn ở trên một đường thẳng, và không có gì hãm chúng lại. Một liên kết thật chỉ gần giống một lò xo như thế.
:::

Hãy đọc kết quả trong @fig:eig-co2-modes. Khi hai liên kết cùng dài ra, carbon bị kéo về hai phía như nhau và đứng yên tại chỗ. Chỉ có hai oxygen chuyển động, nên trong công thức chỉ có khối lượng của chúng. Đó là dao động *kéo dãn đối xứng*. Khi một liên kết dài ra và liên kết kia ngắn lại, carbon đi qua đi lại giữa hai oxygen. Nó chịu cả hai lò xo cùng một lúc, và chuyển động nhanh hơn. Đó là dao động *kéo dãn phản đối xứng*.

::: figure fig:eig-co2-modes {fig=f1-09-co2-modes width=1 interactive=co2-motions}
Hai mode kéo dãn của carbon dioxide; các bước đi của nguyên tử được vẽ lớn hơn thật rất nhiều. Đó là hai hướng của ma trận trong @fig:eig-co2-table.
:::

Ba nguyên tử trên một đường thẳng có thể chuyển động theo ba cách độc lập, mà ta mới có hai. Cách thứ ba là gì? Cả ba nguyên tử cùng đi sang phải với cùng tốc độ. Không liên kết nào thay đổi, không có gì kéo, và $\omega^2$ bằng không. Nếu bạn viết ma trận cho ba vị trí của các nguyên tử, nó có 3 hàng, và một trong các giá trị riêng của nó là 0. Bạn sẽ làm việc này trong phần bài tập.

## Thử mô hình bằng một con số {#sec:eig-test}

Vậy đáp án cho câu hỏi ở đầu chương là câu thứ ba. Hai liên kết bằng nhau, và cả 1333 lẫn 2349 đều không phải là của một liên kết. Mỗi con số là của một chuyển động của *cả phân tử*. Giữa "hai lò xo bằng nhau" và "hai con số khác nhau" có một dòng đại số, và dòng ấy là nguyên tử carbon dùng chung.

Mô hình có cho cả những con số đúng không? Nó có một ẩn, là độ cứng $k$. Một phép đo định ra ẩn ấy, và phép đo kia là phép thử.

::: example ex:eig-co2 (Một số vào, một số ra)
<!-- chb:allow U003 x and s are the places and stretches of this section -->
*Từ số sóng đến tần số.* Một sóng có số sóng $\tilde\nu$ dao động $c\tilde\nu$ lần trong một giây, nên $\omega = 2\pi c\tilde\nu$. Với 1333 cm⁻¹, đó là
$$ \omega_\mathrm{s} = 2\pi \times \const[4]{c} \times \qty{1.333e5}{m^{-1}} = \qty{2.511e14}{s^{-1}}. $$

*Độ cứng.* Một nguyên tử ¹⁶O có khối lượng 15,995 u, tức là $\qty{2.656e-26}{kg}$. Khi đó
<!-- chb:allow U003 x and s are the places and stretches of this section -->
$$ k = m_\mathrm{O}\,\omega_\mathrm{s}^2 = \qty{2.656e-26}{kg} \times (\qty{2.511e14}{s^{-1}})^2 = \qty{1675}{N/m}. $$

*Dự đoán.* Trong tỉ số của hai tần số, độ cứng bị giản ước:
$$ \frac{\tilde\nu_\mathrm{a}}{\tilde\nu_\mathrm{s}} = \sqrt{1 + \frac{2 m_\mathrm{O}}{m_\mathrm{C}}} = \sqrt{1 + \frac{2 \times \qty{15.995}{}}{\qty{12.000}{}}} = \qty{1.915}{}. $$
Với thêm một chữ số, mô hình nói $1{,}9146 \times \qty{1333}{cm^{-1}} = \qty{2552}{cm^{-1}}$. Giá trị đo được là 2349 cm⁻¹, và tỉ số là 1,762.
:::

Mô hình cao hơn thực tế 9 phần trăm (@fig:eig-model-measured). Thế là tốt hay xấu? Với một mô hình chẳng biết gì ngoài hai khối lượng và một lò xo thì thế là tốt. Nó cho đúng thứ tự, và đúng cỡ của khoảng cách. Nhưng 9 phần trăm lớn hơn độ không đảm bảo của phép đo rất nhiều. Còn thiếu một thứ gì đó.

::: figure fig:eig-model-measured {fig=f1-09-model-and-measured width=0.9}
Một giá trị đo được định ra độ cứng, và giá trị kia thử mô hình. Mũi tên cho thấy độ lệch.
:::

Thứ còn thiếu là hoá học. Một liên kết không phải là một lò xo bằng thép. Độ cứng của nó đến từ các electron, và hai liên kết của $\ce{CO2}$ dùng chung một số electron. Khi một liên kết dài ra, liên kết kia cũng thay đổi. Bạn có thể đưa điều này vào ma trận bằng một hằng số thứ hai. Độ cứng chính 1547 N/m và sự ghép 128 N/m giữa hai liên kết cho đúng cả hai con số đo được.

::: pitfall pit:eig-two-for-two (Hai hằng số cho hai con số)
"Mô hình tốt hơn khớp hoàn toàn, vậy nó đúng." Với hai hằng số, bạn khớp được hai con số bất kì, và sự khớp ấy không nói lên điều gì. Một phép thử cần đến một con số thứ ba chưa dùng tới. Với carbon dioxide, bạn có thể lấy nó từ một đồng vị nặng hơn. Ở đó các lò xo vẫn thế, chỉ có một khối lượng khác đi. Một bài tập ở cuối chương cho bạn thử điều này.
:::

Chính con số 1333 cũng có một điều phải hỏi. Không vạch nào của khí nằm đúng ở đó. Ánh sáng tán xạ bởi $\ce{CO2}$ cho *hai* vạch, ở 1285 và 1388 cm⁻¹. Bảng số liệu giải thích chúng bằng sự ghép giữa dao động kéo dãn đối xứng và một bậc đôi của dao động uốn, và nó cho 1333 cho riêng dao động kéo dãn [@nistco2vib2026]. Hai chuyển động có tần số gần bằng nhau ghép với nhau và bị đẩy ra xa nhau. Trong @sec:eig-levels, bạn sẽ làm phép tính này, cho hai orbital.

## Những chuyển động mà tia hồng ngoại nhìn thấy {#sec:eig-infrared}

Phân tử này còn một cách dao động nữa. Nó có thể uốn cong, như trong @fig:eig-bend. Uốn thì dễ hơn kéo dãn một liên kết, và số sóng của nó thấp, 667 cm⁻¹. Phân tử có thể uốn lên và xuống, và nó có thể uốn ra trước và ra sau. Hai chuyển động ấy có cùng tần số. Vậy có tất cả bốn mode: hai dao động kéo dãn và hai dao động uốn.

::: figure fig:eig-bend {fig=f1-09-bend width=1}
Hai dao động uốn của carbon dioxide. Dấu chéo là một nguyên tử đi ra xa bạn, và dấu chấm là một nguyên tử đi về phía bạn.
:::

Mode nào trong số ấy lấy đi được một phần của ánh sáng hồng ngoại? Trường của ánh sáng kéo các điện tích, nên nó chỉ lay được một chuyển động làm cho phần dương dời đi so với phần âm. Mỗi liên kết có một lưỡng cực nhỏ, với đầu âm ở oxygen. Khi đứng yên, hai lưỡng cực ngược nhau và bằng nhau, nên tổng bằng không (@sec:vec-dipole). Trong dao động kéo dãn đối xứng, cả hai thay đổi như nhau, và tổng *vẫn* bằng không. Trong dao động kéo dãn phản đối xứng, một lưỡng cực lớn lên khi lưỡng cực kia nhỏ đi. Trong dao động uốn, chúng không còn nằm trên một đường thẳng. Vậy ánh sáng lay được hai loại sau. Bảng ghi 667 là mạnh và 2349 là mạnh nhất, còn dao động kéo dãn đối xứng thì hoàn toàn không có trong phổ hồng ngoại [@nistco2vib2026]. Số vạch trong một phổ không phải là số liên kết, và cũng không phải là số mode.

::: check chk:eig-modes
1. Hai con lắc bắt đầu ở (4; 4). Sau nửa phút, bạn sẽ thấy gì? Và nếu chúng bắt đầu ở (4; −4)?
2. Viết điểm xuất phát (0; 6) thành tổng của hai mode.
3. Người ta đổi sợi dây, và $\kappa$ lớn gấp đôi. Mode nào nhận ra điều đó? Sự trao đổi dao động nhanh lên hay chậm đi?
4. Trong hai mode kéo dãn, khối lượng của carbon có mặt ở mode nào? Số sóng nào thay đổi khi ¹³C thay chỗ ¹²C?
5. Carbon disulfide, S=C=S, có cùng hình dạng với $\ce{CO2}$. Trong mô hình của ta, tỉ số của hai số sóng kéo dãn của nó phải là bao nhiêu? Nguyên tử ³²S có khối lượng 31,97 u.
:::

Hai con lắc và phân tử đều có một sự đối xứng. Hai phần bằng nhau cho ta (1; 1) và (1; −1) gần như chẳng mất công. Một chuỗi phản ứng không có hai phần như thế. Ma trận của nó lệch, và các vectơ riêng của nó cũng lệch.
