---
title: Từ mười chín vạch đến một độ dài
source: content/P5-molecular-spectroscopy/05-shake-and-spin-together/03-the-ruler-of-the-milestone.md
source_hash: 2784347d
translator: agent:vi-2026-12
reviewed_by: ""
---

Bây giờ là lúc thu hoạch. Bạn có hai hằng số cho một liên kết, mỗi trạng thái dao động một hằng số. Hằng số nào cho độ dài "đúng" của liên kết? Không hằng số nào cả, nhưng cả hai cùng nhau cho một thứ tốt hơn.

## Hai hằng số, một chiều hướng {#sec:hcl-coupling}

Trong $v$ = 0, phân tử đã dao động rồi, nửa bậc phía trên đáy thung lũng của nó. Trong $v$ = 1, nó dao động ở một bậc rưỡi phía trên đáy. Mỗi bậc làm hằng số nhỏ đi cùng một lượng, hoặc gần như thế. Ta đặt tên cho lượng này.

::: definition def:hcl-coupling-constant (Sự ghép quay-dao động) {lean="none: một định nghĩa"}
**Sự ghép quay-dao động** nghĩa là hằng số quay phụ thuộc vào trạng thái dao động:
$$ \tilde B_v = \tilde B_\mathrm{e} - \tilde\alpha_\mathrm{e}\,(v + \tfrac12). $$ {#eq:hcl-coupling}
$\tilde B_\mathrm{e}$ thuộc về điểm thấp nhất của thung lũng, và $\tilde\alpha_\mathrm{e}$ là phần mất đi cho mỗi bậc dao động.
:::

Với $v$ = 0 và $v$ = 1, ta có
$$ \tilde\alpha_\mathrm{e} = \tilde B_0 - \tilde B_1, \qquad \tilde B_\mathrm{e} = \tilde B_0 + \tfrac12\tilde\alpha_\mathrm{e}. $$ {#eq:hcl-back-to-floor}

Vậy từ $v$ = 0 bạn đi lùi nửa bậc, và bạn đứng ở đáy, nơi không phân tử nào từng đứng. Bạn đến đó bằng suy nghĩ, nhờ hai trạng thái có thật.

Nhưng vì sao hằng số lại nhỏ đi? Thung lũng dốc đứng ở phía khoảng cách ngắn và thoai thoải ở phía khoảng cách dài (Chương 4). Một phân tử dao động mạnh hơn thì đi vào thêm một chút và đi ra xa thêm *nhiều*. Tính trung bình, liên kết của nó dài hơn. Với một lò xo hoàn hảo, thung lũng giống nhau ở hai phía. Khi ấy liên kết không dài ra, và phần còn lại thậm chí mang dấu ngược lại. Phần mất đi $\tilde\alpha_\mathrm{e}$ là dấu vết của thung lũng méo.

::: figure fig:hcl-band-to-bond {fig=p5-05-from-band-to-bond width=1}
Đường đi từ mười chín vạch đến một độ dài. Mỗi ô chỉ cần ô đứng trước nó. Các khối lượng chỉ vào cuộc ở cuối.
:::

::: example ex:hcl-length (Độ dài của liên kết)
Phép làm khớp cho $\tilde B_0$ = 10,4405 và $\tilde B_1$ = 10,1371 cm⁻¹. Khối lượng của hydrogen là 1,007825 u và của ³⁵Cl là 34,968853 u [@nistisotopes2015]. Ở điểm thấp nhất của thung lũng, liên kết dài bao nhiêu?

Trước hết là ước đoán. Chlorine lớn hơn carbon nhiều, còn hydrogen là nguyên tử nhỏ nhất. Một độ dài từ 110 đến 150 pm sẽ không làm ai ngạc nhiên.

Phép tính. $\tilde\alpha_\mathrm{e} = 0{,}3034$, nên $\tilde B_\mathrm{e} = 10{,}4405 + 0{,}1517 = 10{,}5922$ cm⁻¹. Khối lượng rút gọn là $m_\mathrm{r} = 1{,}007825 \times 34{,}968853/35{,}976678 = 0{,}979593$ u. Với công thức của Chương 3,
$$ R_\mathrm{e}^2 = \frac{\qty{168576}{}}{\qty{0.979593}{} \times \qty{10.5922}{}} = \qty{16247}{}, \qquad R_\mathrm{e} = \qty{127.46}{}\ \mathrm{pm}. $$

*Điều này nghĩa là:* bạn có một độ dài với năm chữ số, từ vị trí của mười chín vạch và hai khối lượng. Bảng của Huber và Herzberg cũng ghi 127,46 pm [@huberherzberg2026].
:::

Nếu chỉ dùng $\tilde B_0$, bạn đã tìm ra 128,39 pm. Từ $\tilde B_1$, bạn được 130,29 pm. Ba độ dài cho một liên kết, và không độ dài nào sai. Mỗi độ dài trả lời một câu hỏi khác (@fig:hcl-lengths).

::: figure fig:hcl-lengths {fig=p5-05-three-lengths-of-one-bond width=1}
Thung lũng của hydrogen chloride ở gần đáy, với ba độ dài. Hai độ dài phía trên lấy từ hằng số của các trạng thái $v$ = 0 và $v$ = 1, và chúng dài hơn vì thung lũng thoai thoải hơn ở phía phải. Thung lũng được tính theo đường cong Morse với các hằng số trong bảng [@huberherzberg2026].
:::

## Độ cứng {#sec:hcl-stiffness}

Điểm giữa của dải cho biết phân tử dao động nhanh đến đâu. Từ đó bạn tính được độ cứng của lò xo, bằng công thức của Q1: $k = m_\mathrm{r}(2\pi c\tilde\nu)^2$.

::: example ex:hcl-stiffness (Liên kết cứng đến đâu?)
Điểm giữa của dải nằm ở 2885,98 cm⁻¹. Hãy tính độ cứng.

Trước hết là ước đoán. Lò xo của một chiếc cân nhà bếp có độ cứng vài trăm hay vài nghìn newton trên mét. Độ cứng của liên kết chắc cũng vào cỡ ấy, dù nghe thật lạ.

Phép tính. Khối lượng là $0{,}979593 \times 1{,}660539\times 10^{-27} = 1{,}626652\times 10^{-27}$ kg. Tần số là $c\tilde\nu = 2{,}997925\times 10^{10}\ \mathrm{cm/s} \times 2885{,}98\ \mathrm{cm^{-1}} = 8{,}65195\times 10^{13}$ Hz. Khi ấy
$$ k = \qty{1.626652e-27}{} \times (2\pi \times \qty{8.65195e13}{})^2 = \qty{480.7}{}\ \mathrm{N/m}. $$

*Điều này nghĩa là:* đây là độ cứng mà một lò xo *hoàn hảo* phải có để bậc đầu tiên của nó cao chừng này. Bậc đầu tiên thật thì nhỏ hơn nhịp dao động ở đáy, vì các bậc ngắn dần. Với các dải hoạ âm của Chương 4, ở đáy ta có 2990,95 cm⁻¹ [@huberherzberg2026], và độ cứng ở đó là 516 N/m. Hai con số khác nhau 7 phần trăm. Vậy hãy luôn nói bạn đưa ra con số nào.
:::

Còn một phép thử nữa chẳng tốn gì. Một liên kết mềm bị dãn nhiều hơn khi phân tử quay. Quy tắc của Chương 3 nói $\tilde D = 4\tilde B^3/\tilde\nu^2$. Với 10,592 và 2990,95, nó cho $5{,}31\times 10^{-4}$ cm⁻¹. Phép làm khớp mười chín vạch cho $5{,}3\times 10^{-4}$. Các vạch quay biết liên kết cứng đến đâu, dù chưa ai hỏi chúng điều đó.

## Chắc chắn đến đâu? {#sec:hcl-doubt}

Một con số không kèm độ không chắc chắn chỉ là nửa con số. Vậy hãy đi dọc theo chuỗi phép tính một lần nữa và mang theo sự nghi ngờ.

Bản báo cáo năm 1960 nói rằng các vạch của nó chính xác đến khoảng 0,02 cm⁻¹. Điều đó làm gì với các hằng số? Với cặp đầu tiên, hai sai số 0,02 làm hiệu số sai 0,03, rồi con số này được chia cho 6: $\tilde B_0$ sai 0,005. Cặp cuối, R(8) và P(10), được chia cho 38. Cùng sai số ấy, ở đó chỉ còn 0,0007. *Vạch ở xa là đòn bẩy dài.* Mọi cặp cùng nhau cho 0,001.

::: figure fig:hcl-doubt {fig=p5-05-each-step-and-its-doubt width=1}
Mỗi bước của phép tính, với con số, độ không chắc chắn, và lí do của nó. Các độ không chắc chắn được tính cho những vạch chính xác đến 0,02 cm⁻¹.
:::

Bước cuối cùng thì tử tế. Độ dài đi theo $1/\sqrt{\tilde B_\mathrm{e}}$, nên độ không chắc chắn tính bằng phần trăm giảm một nửa. Một phần vạn ở $\tilde B_\mathrm{e}$ là nửa phần vạn ở độ dài. Rốt cuộc, vị trí của các vạch chỉ để lại một độ không chắc chắn 0,01 pm.

Và có một loại sai số chẳng gây hại gì. Giả sử thang đo của máy lệch 0,1 cm⁻¹, như nhau cho mọi vạch. Khi ấy điểm giữa sai 0,1. Nhưng mọi hiệu số giữ nguyên, và độ dài cũng vậy. Đó là một lí do tốt để thích các hiệu số.

Cái còn lại là sự nghi ngờ mà không máy nào tốt hơn xoá đi được. Ta đã viết $\tilde B_v$ thành một đường thẳng theo $v$, mà ta chỉ có hai điểm của nó. Hai điểm thì lúc nào cũng nằm trên một đường thẳng. Số hạng tiếp theo rất nhỏ: độ dài của ta và độ dài trong bảng, vốn biết nhiều trạng thái hơn, khác nhau chưa tới 0,01 pm.

## Điều không ai làm {#sec:hcl-nobody}

Hãy dừng lại nghĩ xem bạn đang có gì. Sóng mà ta dùng dài khoảng 3,5 phần triệu mét. Như thế là dài gấp 27 000 lần liên kết. Một kính hiển vi dùng ánh sáng này sẽ không cho thấy gì của phân tử, đến một vệt nhoè cũng không. Ta không hề nhìn vào liên kết. Ta đếm các bậc năng lượng, và cơ học lượng tử nói cho ta biết độ dài nào ứng với chúng.
