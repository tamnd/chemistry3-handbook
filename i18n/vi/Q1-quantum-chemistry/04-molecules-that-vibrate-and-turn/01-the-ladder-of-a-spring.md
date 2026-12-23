---
title: Cái thang của một lò xo
source: content/Q1-quantum-chemistry/04-molecules-that-vibrate-and-turn/01-the-ladder-of-a-spring.md
source_hash: 4e182c81
translator: agent:vi-2026-12
reviewed_by: ""
---

Một quả nặng nhỏ treo ở đầu sợi dây chun. Có người kéo nó xuống một chút rồi thả ra. Nó nhún lên nhún xuống, mỗi lần một yếu đi, và sau một phút thì đứng yên. Chuyển động đã đi đâu? Vào không khí và vào cao su, dưới dạng nhiệt. Cuối cùng không còn gì chuyển động mà bạn nhìn thấy được.

Liên kết cũng dao động. Hai nguyên tử rời xa nhau rồi trở lại, chừng $10^{14}$ lần trong một giây. Nhưng ở một phân tử lạnh, liên kết không bao giờ đứng yên, và nó cũng không nhận năng lượng với lượng nào tuỳ thích. Khí hydrogen chloride để cho hầu hết ánh sáng hồng ngoại đi qua. Chỉ một phần hẹp quanh 3,46 µm bị nó hấp thụ. @fig:vib-three-views-vibration nhìn cùng một sự việc ấy theo ba cách.

::: figure fig:vib-three-views-vibration {fig=q1-04-three-views-vibration width=1}
Ba cách nhìn một bước. Bên trái, ánh sáng đi qua một ống chứa hydrogen chloride, và ở phía sau thiếu mất một loại ánh sáng hồng ngoại. Ở giữa, hai nguyên tử gắn vào một lò xo dao động rộng hơn trước. Bên phải, một bước lên trên cái thang.
:::

## Đáy của thung lũng nào cũng là một parabol {#sec:vib-parabola}

Hai nguyên tử liên kết với nhau thì nằm trong một thung lũng năng lượng (@sec:bon-two-numbers). Chính các electron làm ra thung lũng ấy. Với các hạt nhân, đó là mặt đất để chúng chuyển động trên đó.

Gọi $R$ là khoảng cách giữa hai hạt nhân và $R_\mathrm{e}$ là khoảng cách ở điểm thấp nhất. Ta chỉ cần biết chúng ở cách điểm ấy bao xa, nên ta viết $x = R - R_\mathrm{e}$. Ở gần điểm thấp nhất, thung lũng trơn nào cũng trông như một parabol (@fig:vib-spring-potential):
$$ V(x) = \tfrac12 k_\mathrm{f}\,x^2 . $$ {#eq:vib-spring}

Lực bằng độ dốc của đường cong này với dấu đảo lại, $-k_\mathrm{f}x$. Lực luôn hướng về nhà, và đi xa gấp đôi thì lực mạnh gấp đôi. Đó là định luật của lò xo. Con số $k_\mathrm{f}$ là *hằng số lực* của liên kết, tính bằng niutơn cho mỗi mét. Liên kết cứng có thung lũng hẹp và $k_\mathrm{f}$ lớn.

::: figure fig:vib-spring-potential {fig=q1-04-spring-potential width=0.95}
Năng lượng của một lò xo và lực của nó. Với một năng lượng cho trước, quả bóng đi được đến hai điểm đổi chiều và không đi xa hơn. Ở đó nó đã dùng hết năng lượng chuyển động.
:::

Liên kết cứng đến mức nào? Ở các trang sau, bạn sẽ tìm được 516 N/m cho $\ce{HCl}$. Một lò xo thép có con số này dài thêm 1,9 cm khi ta treo vào nó một túi 1 kg. Vậy liên kết không cứng hay mềm theo một kiểu lạ lùng nào của thế giới nguyên tử. Nó là một lò xo như loại bạn mua được ngoài cửa hàng. Cái lạ là khối lượng treo vào nó.

## Hai nguyên tử, một khối lượng {#sec:vib-one-mass}

Cả hai nguyên tử đều chuyển động, mà ta chỉ có một khoảng cách. Vậy khối lượng nào đi với nó?

::: derivation der:vib-reduced-mass (Hai nguyên tử trên một lò xo dao động như một vật)
Nguyên tử 1 ở $x_1$ và nguyên tử 2 ở $x_2$. Lò xo kéo chúng lại gần nhau bằng hai lực lớn như nhau:
$$ m_1\frac{\mathrm{d}^2x_1}{\mathrm{d}t^2} = k_\mathrm{f}\,x, \qquad m_2\frac{\mathrm{d}^2x_2}{\mathrm{d}t^2} = -k_\mathrm{f}\,x, \qquad x = x_2 - x_1 - R_\mathrm{e}. $$
Chia mỗi phương trình cho khối lượng của nó, rồi lấy phương trình thứ hai trừ phương trình thứ nhất:
$$ \frac{\mathrm{d}^2x}{\mathrm{d}t^2} = -k_\mathrm{f}\left(\frac{1}{m_1} + \frac{1}{m_2}\right)x = -\frac{k_\mathrm{f}}{m_\mathrm{r}}\,x, \qquad m_\mathrm{r} = \frac{m_1m_2}{m_1 + m_2}. $$ {#eq:vib-reduced-mass}
Đó là chuyển động của một khối lượng $m_\mathrm{r}$ duy nhất trên cùng lò xo ấy. Nó dao động đều đặn với
$$ \omega = \sqrt{\frac{k_\mathrm{f}}{m_\mathrm{r}}}. $$ {#eq:vib-omega}
:::

Bạn đã gặp $m_\mathrm{r}$ ở Chương 1, cho một electron và một hạt nhân. Với hai nguyên tử giống nhau, nó bằng nửa một nguyên tử. Với một nguyên tử nhẹ và một nguyên tử nặng, nó gần bằng nguyên tử nhẹ: trong $\ce{HCl}$ nó là 0,980 u, còn nguyên tử H có 1,008 u. Hầu như chỉ có nguyên tử nhẹ chuyển động.

Con số $\omega$ là tần số góc, bằng $2\pi$ lần số lượt dao động trong một giây. Trong các bảng, bạn không gặp số nào trong hai số ấy. Ở đó, mỗi dao động có một *số sóng* $\tilde\nu$ tính bằng cm⁻¹, tức là một chia cho bước sóng của thứ ánh sáng dao động nhanh như nó. Nhân nó với $c$ thì được số lượt dao động, nhân tiếp với $2\pi$ thì được $\omega$. Một mol bước, mỗi bước 1 cm⁻¹, đáng giá 0,01196 kJ, và 8066 cm⁻¹ là 1 eV.

## Hình chuông thì vừa {#sec:vib-bell}

Bây giờ đến phương trình sóng của Chương 2. Ta thay khối lượng của electron bằng $m_\mathrm{r}$, và đặt parabol vào:
$$ -\frac{\hbar^2}{2m_\mathrm{r}}\frac{\mathrm{d}^2\psi}{\mathrm{d}x^2} + \tfrac12k_\mathrm{f}x^2\,\psi = E\,\psi . $$ {#eq:vib-equation}

Các bức tường đều mềm và cứ cao dần lên. Ở giữa, $E$ nằm trên $V$ và hàm phải cong về phía trục. Ra ngoài các điểm đổi chiều, nó phải cong ra xa trục và hạ dần về không. Hàm thấp nhất không có nút. Vậy ta tìm một ngọn đồi duy nhất, thoai thoải ở cả hai bên, và ta đã biết một ngọn đồi như thế từ sai số của các phép đo: hình chuông.

::: derivation der:vib-bell (Hình chuông là nghiệm của phương trình)
Hãy thử $\psi_0 = \mathrm{e}^{-x^2/(2b^2)}$ với một độ dài $b$ mà ta chưa biết. Đạo hàm cấp một làm xuất hiện thừa số $-x/b^2$. Đạo hàm cấp hai cho
$$ \frac{\mathrm{d}^2\psi_0}{\mathrm{d}x^2} = \left(\frac{x^2}{b^4} - \frac{1}{b^2}\right)\psi_0 . $$ {#eq:vib-bend-of-bell}
Đặt nó vào @eq:vib-equation rồi chia cho $\psi_0$:
$$ -\frac{\hbar^2}{2m_\mathrm{r}b^4}\,x^2 + \frac{\hbar^2}{2m_\mathrm{r}b^2} + \tfrac12k_\mathrm{f}x^2 = E . $$
Vế phải không phụ thuộc vào $x$. Vậy hai số hạng có $x^2$ phải triệt tiêu nhau, ở mọi vị trí. Điều này định ra độ dài:
$$ b^4 = \frac{\hbar^2}{m_\mathrm{r}k_\mathrm{f}}, \qquad b = \sqrt{\frac{\hbar}{m_\mathrm{r}\omega}} . $$ {#eq:vib-length}
Phần còn lại là năng lượng:
$$ E_0 = \frac{\hbar^2}{2m_\mathrm{r}b^2} = \tfrac12\hbar\omega . $$ {#eq:vib-lowest}
:::

Hãy nhìn lại điều đã xảy ra ở phương trình thứ hai. Trong độ cong của hình chuông có một parabol mang dấu sai, và lò xo đem đến đúng parabol ấy với dấu đúng. Hai thứ này sinh ra là để cho nhau (@fig:vib-bell-fits-the-equation).

::: figure fig:vib-bell-fits-the-equation {fig=q1-04-bell-fits-the-equation width=1}
Năng lượng chuyển động mà độ cong cho, tính trên mỗi đơn vị độ cao của hàm, và parabol của lò xo. Cái này hạ xuống nhanh bao nhiêu thì cái kia đi lên nhanh bấy nhiêu, nên tổng ở đâu cũng là cùng một con số. Con số ấy là năng lượng.
:::

Độ dài $b$ có một ý nghĩa mà bạn nhìn thấy được. Một quả bóng có năng lượng $\tfrac12\hbar\omega$ sẽ quay lại ở chỗ $\tfrac12k_\mathrm{f}x^2 = \tfrac12\hbar\omega$, và đó là $x = b$. Sóng thì không dừng ở đó. Trong 100 lần đo, có 16 lần liên kết dài hơn hoặc ngắn hơn giới hạn dành cho quả bóng.

## Một cái máy biết leo {#sec:vib-climb}

Ta đã tìm được một mức. Có phải đoán lại từ đầu cho từng mức khác không? Không. Có một mẹo ngắn biến mỗi nghiệm thành nghiệm kế tiếp.

Hãy đo độ dài bằng đơn vị $b$, tức là $q = x/b$, và đo năng lượng bằng đơn vị $\hbar\omega$, tức là $\epsilon = E/(\hbar\omega)$. Khi đó mọi hằng số trong @eq:vib-equation biến mất, và bạn giải nó ra độ cong được:
$$ \frac{\mathrm{d}^2\psi}{\mathrm{d}q^2} = (q^2 - 2\epsilon)\,\psi . $$ {#eq:vib-plain}

::: derivation der:vib-ladder (Từ một mức sang mức kế tiếp)
Giả sử $\psi$ là nghiệm của @eq:vib-plain với con số $\epsilon$. Từ nó, hãy dựng một hàm mới, $\phi = q\psi - \psi'$, trong đó dấu phẩy trên chỉ độ dốc. Độ dốc của độ dốc của hàm mới là
$$ \phi'' = 2\psi' + q\psi'' - \psi''' . $$
@eq:vib-plain cho $\psi''$, và độ dốc của nó cho $\psi''' = 2q\psi + (q^2 - 2\epsilon)\psi'$. Đặt cả hai vào rồi sắp xếp lại:
$$ \phi'' = (q^2 - 2\epsilon)(q\psi - \psi') - 2(q\psi - \psi') = \bigl(q^2 - 2(\epsilon + 1)\bigr)\phi . $$
Vậy $\phi$ là nghiệm của cùng phương trình ấy, với $\epsilon + 1$. Đó là mức kế tiếp, cao hơn một bước $\hbar\omega$.

Với dấu kia, $\phi = q\psi + \psi'$, cũng những dòng ấy cho $\epsilon - 1$. Cái máy này leo xuống. Nó không thể leo xuống mãi, vì năng lượng nằm dưới đáy thung lũng là chuyện không thể có. Vậy ở một mức nào đó, nó phải cho số không: $q\psi + \psi' = 0$. Chỉ một hàm có tính chất này, đó là hình chuông, và nó có $\epsilon = \tfrac12$. Cái thang nào cũng kết thúc ở bậc ấy, nên chỉ có một cái thang, và không có mức nào nằm giữa các bậc.
:::

::: law law:vib-ladder (Các mức của một lò xo) {evidence=lab:vib-co-and-its-lines lean="none: phần dẫn ra có trong bài, với một cái mẹo chỉ cần đến đạo hàm"}
Một hạt có khối lượng $m_\mathrm{r}$ gắn vào lò xo có hằng số lực $k_\mathrm{f}$ có các mức
$$ E_v = \hbar\omega\left(v + \tfrac12\right), \qquad v = 0, 1, 2, \ldots, \qquad \omega = \sqrt{\frac{k_\mathrm{f}}{m_\mathrm{r}}} . $$ {#eq:vib-ladder}
Mọi bước đều bằng nhau, và mức thấp nhất nằm trên đáy nửa bước.
:::

Mô hình này là **dao động tử điều hoà**. Nó là một trong số ít bài toán của tập này có câu trả lời chính xác trong một dòng. Cái hộp phẳng có các bước lớn dần, còn nguyên tử có các bước nhỏ dần. Lò xo nằm giữa hai thứ ấy, và các bước của nó đều như nhau.

Hãy cho máy bắt đầu với hình chuông rồi để nó chạy. Lần thứ nhất cho $2q\,\mathrm{e}^{-q^2/2}$, lần thứ hai cho $(4q^2 - 2)\,\mathrm{e}^{-q^2/2}$. Mỗi lần thêm một nút, giống như trong cái hộp (@fig:vib-functions-of-the-ladder).

::: figure fig:vib-functions-of-the-ladder {fig=q1-04-functions-of-the-ladder width=0.95}
Bốn hàm đầu tiên của một lò xo, mỗi hàm vẽ trên đường năng lượng của nó. Con số $v$ đếm các nút. Ra ngoài parabol, hàm nào cũng hạ dần về không.
:::

::: example ex:vib-spring-of-hcl (Cái lò xo trong hydrogen chloride)
$\ce{HCl}$ với chlorine-35 (clo-35) hấp thụ ánh sáng ở 2886 cm⁻¹ và đi từ $v = 0$ lên $v = 1$ [@huberherzberg2026]. Bước của một lò xo là $\hbar\omega$, nên
$$ \omega = 2\pi \times \const[5]{c} \times \qty{2.886e5}{1/m} = \qty{5.436e14}{1/s}. $$
Khối lượng là $m_\mathrm{r} = 0{,}9796$ u, tức là $\qty{1.6267e-27}{kg}$. Từ đó có
$$ k_\mathrm{f} = m_\mathrm{r}\,\omega^2 = \qty{1.6267e-27}{kg} \times (\qty{5.436e14}{1/s})^2 = \qty{481}{N/m}. $$
Hãy giữ con số này một lúc. Ở @sec:vib-second-line, một vạch thứ hai của cùng chất khí nâng nó lên 516 N/m, vì liên kết không phải là một lò xo hoàn hảo.
:::

## Hai quy tắc cho độ lớn của một bước {#sec:vib-stiff-and-heavy}

Bước chỉ phụ thuộc vào hai thứ (@fig:vib-stiff-and-heavy). Lò xo cứng hơn làm nó lớn lên, khối lượng nặng hơn làm nó nhỏ đi, và cả hai đều qua căn bậc hai. Cứng gấp bốn thì bước gấp đôi. Nặng gấp bốn thì bước còn một nửa. Vì thế hydrogen có những vạch cao nhất: không có gì nhẹ hơn nó. Và vì thế ba cặp electron của $\ce{N2}$ cho một vạch ở gần 2330 cm⁻¹, dù N nặng gấp mười bốn lần H. Lò xo của nó có 2295 N/m, cứng nhất trong bảng của chúng ta.

::: figure fig:vib-stiff-and-heavy {fig=q1-04-stiff-and-heavy width=1}
Một cái thang và những gì có thể xảy ra với nó. Lò xo cứng gấp bốn làm mỗi bước lớn gấp đôi, còn khối lượng lớn gấp bốn làm mỗi bước còn một nửa.
:::

## Quả bóng ở đâu? {#sec:vib-ball-and-cloud}

Quả bóng gắn vào lò xo đi nhanh ở giữa và đi chậm ở hai đầu. Hãy chụp ảnh nó vào một lúc ngẫu nhiên, và thường thì bạn sẽ thấy nó ở gần một điểm đổi chiều. Đám mây thấp nhất thì ngược lại. Nó dày nhất ở *giữa* (@fig:vib-ball-against-cloud).

::: figure fig:vib-ball-against-cloud {fig=q1-04-ball-against-cloud width=0.95}
Nơi tấm ảnh tìm thấy quả bóng, và nơi trạng thái thấp nhất tìm thấy liên kết. Quả bóng ở lại lâu nhất tại các điểm đổi chiều. Đám mây dày nhất ở chỗ quả bóng đi nhanh nhất.
:::

Vậy bức tranh quả bóng có sai không? Có, ở mức thấp nhất. Hãy leo lên cái thang, và nó đúng dần. Trong @fig:vib-climb-the-ladder, đám mây của mức 12 có một dãy đồi, và những ngọn đồi ngoài cùng cao nhất. Lấy trung bình trên các ngọn đồi nhỏ thì bạn có đường cong của quả bóng. Cái lò xo cổ điển mà bạn quen thuộc từ sợi dây chun là đầu trên của cùng cái thang ấy. Một quả nặng 100 g dao động 2 cm ngồi ở gần bậc thứ $10^{30}$ và không hề nhận ra các bước.

::: figure fig:vib-climb-the-ladder {fig=q1-04-climb-the-ladder interactive=climb-the-ladder width=1}
Đám mây của bốn mức, và màu xám là đường cong của một quả bóng có cùng năng lượng. Mức càng cao, đám mây càng giống quả bóng. Trong bản web, bạn có thể leo lên đến mức 30 và lấy trung bình trên các ngọn đồi nhỏ.
:::

::: check chk:vib-ladder
1. Một liên kết có vạch đầu tiên ở 1600 cm⁻¹. Nếu liên kết ấy là một lò xo hoàn hảo, mức thấp nhất của nó nằm trên đáy thung lũng bao nhiêu cm⁻¹?
2. Trong ba cái thang ở @fig:vib-check-ladder, cái nào thuộc về lò xo cứng nhất, nếu cả ba có cùng khối lượng?
3. Cái máy $q\psi + \psi'$ biến hình chuông thành gì?
:::

::: figure fig:vib-check-ladder {fig=q1-04-check-ladder width=0.95}
Dành cho câu hỏi thứ hai. Ba thung lũng và cái thang của chúng. Các con số đã được bỏ đi.
:::
