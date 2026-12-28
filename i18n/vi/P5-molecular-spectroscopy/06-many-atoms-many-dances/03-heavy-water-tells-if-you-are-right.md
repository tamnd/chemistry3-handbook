---
title: Nước nặng nói bạn có đúng không
source: content/P5-molecular-spectroscopy/06-many-atoms-many-dances/03-heavy-water-tells-if-you-are-right.md
source_hash: 32e498c3
translator: agent:vi-2026-12
reviewed_by: ""
---

Một người bạn vẽ một đường cong qua ba điểm rồi nói: "Khớp rồi!" Bạn không ngạc nhiên. Bây giờ cô ấy lấy tay che điểm thứ tư và nói nó phải nằm ở đâu. Nếu cô ấy đúng, bạn bắt đầu lắng nghe. Trong mục này, bạn lấy tay che sáu điểm.

## Ba lò xo từ ba vạch {#sec:nmd-three-springs}

Nước có ba điệu múa. Vậy ba vạch có thể cho ba lò xo: $k$ cho mỗi liên kết, $k_{12}$ giữa hai liên kết, và $k_\theta$ cho góc (@fig:nmd-water-springs).

::: figure fig:nmd-water-springs {fig=p5-06-three-springs-of-water width=1}
Ba lò xo của nước và các con số của chúng. Lò xo của góc được đo bằng aJ cho mỗi radian bình phương. Một attôjun (aJ) là 10⁻¹⁸ J.
:::

Phân tử có một đường giữa. Điệu múa ngược nhau đổi dấu khi bạn đổi bên trái với bên phải, còn hai điệu múa kia thì không. Vậy điệu múa này không trộn được với hai điệu kia, và nó có công thức riêng. Với hai điệu kia, ta có một tổng và một tích. Với góc 104,5° (@exr:nmd-two-sums cho thấy chúng từ đâu ra):

$$ \begin{aligned} \lambda_3 &= (k - k_{12})\,b, \\ \lambda_1 + \lambda_2 &= (k + k_{12})\,a + 2q\,b, \\ \lambda_1\lambda_2 &= 2\,(k + k_{12})\,q\,c. \end{aligned} $$ {#eq:nmd-water}

Ở đây $q = k_\theta/R^2$ là lò xo của góc tính bằng N/m, và $R$ là độ dài của liên kết. Các số $a$, $b$ và $c$ chỉ chứa khối lượng:
$$ a = \frac1{m_\ce{H}} + \frac{1+\cos\theta}{m_\ce{O}}, \qquad b = \frac1{m_\ce{H}} + \frac{1-\cos\theta}{m_\ce{O}}, \qquad c = \frac1{m_\ce{H}^2} + \frac2{m_\ce{H}m_\ce{O}}. $$ {#eq:nmd-abc}

| | $a$ | $b$ | $c$ |
| --- | ---: | ---: | ---: |
| với H (1,00783 u) | 1,03911 | 1,07041 | 1,10861 |
| với D (2,01410 u) | 0,54337 | 0,57467 | 0,30859 |

::: example ex:nmd-water-three-springs (Các lò xo của nước)
Các vạch nằm ở 3656,65; 1594,59 và 3755,79 cm⁻¹ [@nistwatervib2026]. Liên kết dài 95,8 pm [@nistgeometry2022]. Các lò xo cứng đến đâu?

Trước hết là ước đoán. Góc cứng hơn hay mềm hơn liên kết?

Phép tính. Chia mỗi vạch cho 130,279 rồi bình phương: $\lambda_1$ = 787,8; $\lambda_2$ = 149,8 và $\lambda_3$ = 831,1.

- Điệu múa ngược nhau cho $k - k_{12} = 831{,}12/1{,}07041 = 776{,}4$ N/m.
- Đặt $p = k + k_{12}$. Khi ấy $1{,}03911\,p + 2{,}14082\,q = 937{,}6$ và $p\,q = 118\,027/2{,}21722 = 53\,232$. Hai phương trình này có nghiệm $p$ = 757,6 và $q$ = 70,3 N/m.
- Vậy $k = 767$ N/m và $k_{12} = -9$ N/m. Và $k_\theta = qR^2 = 70{,}26\ \text{N/m} \cdot (95{,}8 \times 10^{-12}\ \text{m})^2 = 0{,}645$ aJ/rad².

*Nhìn lại.* Lò xo của góc mềm hơn lò xo của liên kết mười một lần. Vì thế dao động uốn nằm thấp hơn dao động kéo dãn, trong nước và trong gần như mọi phân tử. Còn $k_{12}$ thì nhỏ và mang dấu *trừ*: khi liên kết này dài ra, liên kết kia cũng muốn dài ra một chút. Hãy thử như lần trước và bỏ đi một nguyên tử H. Liên kết của mảnh còn lại, OH, dài 97,0 pm ở điểm thấp nhất của thung lũng [@huberherzberg2026], còn liên kết của nước dài 95,8 pm. Dấu lại khớp.
:::

Hai phương trình có bình phương thì có hai nghiệm. Nghiệm kia là $p$ = 144,8 và $q$ = 367,7 N/m. Nó sẽ làm cho góc cứng gần bằng liên kết, và hai liên kết sẽ kéo nhau với hai phần ba lực của cả một liên kết. Chúng tôi đã bỏ nó vì nó vô lí, còn @exr:nmd-other-solution bỏ nó bằng một vạch đo được.

Còn một nỗi ngờ nghiêm trọng hơn. Làm sao ta biết 3656,65 là điệu múa *cùng nhịp* và 3755,79 là điệu múa ngược nhau? Nếu bạn đổi chỗ hai vạch, bạn cũng tìm được các lò xo: 768 và *cộng* 32 N/m, với cùng một góc. Cả hai bộ đều cho đúng ba vạch của nước. Các vạch của nước không phân xử được giữa hai bộ.

## Lật sang trang {#sec:nmd-turn-the-page}

Nhưng nước nặng thì được. Trong $\ce{D2O}$, cả hai nguyên tử H được thay bằng D. Hạt nhân của D có thêm một neutron. Các electron không để ý đến nó, mà lò xo là do electron làm ra. Vậy các lò xo vẫn như cũ, và chỉ bảng khối lượng là mới.

Hãy làm ngay bằng bút chì, trước khi đọc tiếp. Lấy $p$ = 757,6; $q$ = 70,26 và $k - k_{12}$ = 776,4 N/m cùng hàng thứ hai của bảng. Viết ba vạch của bạn ra.

::: example ex:nmd-heavy-water (Dự báo)
$$ \lambda_3 = \qty{776.4}{} \cdot \qty{0.57467}{} = \qty{446.2}{}, \qquad \lambda_1 + \lambda_2 = \qty{492.4}{}, \qquad \lambda_1\lambda_2 = \qty{32850}{} . $$
Hai số có tổng và tích này là 412,8 và 79,6. Các số sóng là $130{,}28\sqrt\lambda$: 2647, 1162 và 2752 cm⁻¹.

Còn đây là điều người ta tìm thấy [@nistwatervib2026]: 2671,46; 1178,33 và 2788,05 cm⁻¹. Cả ba dự báo đều đúng trong vòng 1,4 phần trăm.

Với bộ lò xo đổi chỗ, dự báo là 2679, 1162 và 2719. Khi ấy hai vạch trên cách nhau 39 cm⁻¹. Người ta tìm thấy 117, còn bộ thứ nhất của chúng ta nói 105. Vậy bộ thứ nhất đúng: trong nước, điệu múa cùng nhịp là điệu nằm thấp hơn.
:::

Hãy so với điều bạn dự đoán ở đầu chương. Ba vạch tụt xuống theo các thừa số 1,369; 1,353 và 1,347. Nếu chỉ có H và D chuyển động, mỗi thừa số sẽ là $\sqrt{2{,}01410/1{,}00783} = 1{,}414$. Oxygen cũng chuyển động một chút, và khối lượng của nó không đổi. Vì thế các vạch tụt ít hơn một chút, và không phải tất cả theo cùng một thừa số.

::: figure fig:nmd-forecast {fig=p5-06-forecast-of-heavy-water width=1}
Chín vạch. Ba vạch trên cùng đã dùng để tìm các lò xo. Sáu vạch còn lại được báo trước và đã được đo [@nistwatervib2026].
:::

::: figure fig:nmd-forecast-line {fig=p5-06-forecast-against-finding width=1}
Dự báo so với điều tìm thấy. Trên đường thẳng, hai bên bằng nhau. Hình nhỏ cho thấy mỗi dự báo lệch bao nhiêu phần trăm.
:::

Phần nào của thành công này là nhờ các lò xo? Hãy nghiêm khắc. Với điệu múa ngược nhau, lò xo biến mất khỏi tỉ số, như trong carbon dioxide: $\sqrt{1{,}07041/0{,}57467} = 1{,}365$, dù lò xo là bao nhiêu. Vạch này chỉ thử bức hình của chuyển động. Hai vạch kia thử cả các lò xo.

## Nước nặng một nửa {#sec:nmd-hod}

Hãy thay chỉ *một* nguyên tử H. Phân tử HDO không còn hai bên bằng nhau nữa. Chính các lò xo ấy bây giờ cho 1395, 2697 và 3709 cm⁻¹. Người ta tìm thấy 1402,20; 2726,73 và 3707,47 [@nistwatervib2026].

Hãy nhìn hai vạch trên và chuyển động của chúng (@fig:nmd-half-heavy). Trong điệu múa ở 2727 cm⁻¹, liên kết O-D giữ 99,7 phần trăm độ dãn. Trong điệu múa ở 3707 cm⁻¹, liên kết O-H giữ 99,8 phần trăm. Bây giờ thì mỗi liên kết có một vạch gần như của riêng mình!

::: figure fig:nmd-half-heavy {fig=p5-06-half-heavy-water width=1}
Các điệu múa kéo dãn của nước và của nước nặng một nửa. Các mũi tên tính ra từ các lò xo của @fig:nmd-water-springs và vẽ dài gấp khoảng mười lần. Các vị trí tính bằng cm⁻¹ là số đo.
:::

Chuyện gì đã xảy ra? Trong nước thường, hai liên kết có cùng một nốt, nên liên kết này đón lấy sự đung đưa của liên kết kia. Trong HDO, hai nốt cách nhau 1000 cm⁻¹. Liên kết O-D bị đẩy theo một nhịp quá nhanh đối với nó, và nó gần như nằm yên. Sự ghép vẫn còn đó, nhưng không tìm được bạn nhảy.

Điều này trả lời câu hỏi ở đầu chương. Vạch của một liên kết O-H được để yên nằm ở 3707 cm⁻¹. Trong hơi của nước thường, sự ghép đã tách nó làm hai, một vạch thấp hơn 51 cm⁻¹ và vạch kia cao hơn 48 cm⁻¹.

## Vì sao lúc nào cũng hơi thấp? {#sec:nmd-one-percent}

Năm trong sáu dự báo quá thấp, phần lớn thấp khoảng một phần trăm. Một sai lệch gần như luôn nghiêng về cùng một phía thì phải có lí do. Các lò xo của chúng ta kéo tỉ lệ với độ dãn. Một liên kết thật thì mệt dần (Chương 4), và nguyên tử nhẹ đung đưa xa hơn nguyên tử nặng. Vậy H cảm thấy phần mệt của liên kết nhiều hơn D.

::: figure fig:nmd-tired {fig=p5-06-why-one-percent width=1}
Thung lũng của liên kết O-H với mức thấp nhất và bậc đầu tiên, cho H và cho D. Đường cong nét đứt là một lò xo không bao giờ mệt. Hai mũi tên cho thấy mỗi bậc đã mất bao nhiêu.
:::

::: example ex:nmd-what-is-one-percent (Tính ra một phần trăm ấy)
Mảnh OH tự do đã được đo kĩ. Một lò xo không bao giờ mệt sẽ đặt vạch của nó ở 3737,8 cm⁻¹, và số hiệu chỉnh cho sự mệt là 84,88 cm⁻¹ [@huberherzberg2026]. Nếu bạn không biết đến số hiệu chỉnh này thì dự báo cho OD sai bao nhiêu?

*Với H:* bậc đầu tiên là $3737{,}8 - 2 \cdot 84{,}88 = 3568{,}0$ cm⁻¹. Phần mất đi là 4,5 phần trăm.

*Với D:* khối lượng rút gọn lớn hơn theo thừa số 1,887. Lò xo thuần tuý tụt đi $\sqrt{1{,}887} = 1{,}3736$ lần, còn 2721,1, và số hiệu chỉnh nhỏ đi 1,887 lần, còn 44,99. Bậc đầu tiên là 2631,2 cm⁻¹. Phần mất đi chỉ là 3,3 phần trăm.

*Dự báo khi không biết điều này:* $3568{,}0/1{,}3736 = 2597{,}5$ cm⁻¹. Nó thấp hơn 1,3 phần trăm.

*Nhìn lại.* Đó đúng là cỡ của sai lệch trong @ex:nmd-heavy-water. Các lò xo mà chúng ta tìm được hơi mềm quá, vì chúng được làm ra từ vạch của những liên kết đã mệt.
:::

::: figure fig:nmd-check-isotope {fig=p5-06-check-isotope-shift width=1}
Cho phần tự kiểm tra: các điệu múa của carbon dioxide. Khi nguyên tử carbon nặng lên thì những vạch nào dịch chuyển?
:::

::: check chk:nmd-isotope (Tự kiểm tra)
1. Trong @fig:nmd-check-isotope, nguyên tử carbon-12 được thay bằng carbon-13. Vạch nào đứng yên, những vạch nào dịch chuyển, và về phía nào?
2. Một mô hình có ba lò xo và khớp đúng ba vạch. Điều này chứng minh được đến đâu?
3. Trong phân tử nào thì dao động kéo dãn O-H gần như là việc của một liên kết, $\ce{H2O}$ hay HDO, và vì sao?
4. Bạn dùng các lò xo lấy từ vạch của nước nhẹ cho nước tritium, $\ce{T2O}$. Dự báo của bạn sẽ quá cao hay quá thấp?
:::
