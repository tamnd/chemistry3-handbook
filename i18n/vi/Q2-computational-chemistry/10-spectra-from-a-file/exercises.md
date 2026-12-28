---
title: Bài tập
source: content/Q2-computational-chemistry/10-spectra-from-a-file/exercises.md
source_hash: "651cfa9b"
translator: agent:vi-2026-12
reviewed_by: ""
---

Nếu bài không nói gì thêm, các sóng tính được là từ B3LYP/6-31G*, và hệ số là 0,960. Các sóng của formaldehyde là lần chạy của chính chúng tôi, còn các sóng của những phân tử khác do người khác tính [@cccbdbwaves2022]. Sau này sẽ có thêm bài về các độ chắn (@rem:irn-shifts-to-come).

::: exercise exr:irn-scale-six {level=1 kind=computation}
Lấy sáu sóng tính được của formaldehyde từ bảng ở Mục 2.

*(a)* Nhân mỗi sóng với 0,960, hệ số của nhiều phân tử, rồi làm tròn thành số nguyên.

*(b)* Mỗi dự báo cách dải của nó bao xa, tính bằng cm⁻¹ và bằng phần trăm?

*(c)* Hệ số tốt nhất của riêng formaldehyde là 0,957, và với nó thì độ lệch lớn nhất là 26 cm⁻¹. Hệ số của người khác kém hơn bao nhiêu? Kết quả nào trong hai kết quả cho bạn biết nhiều hơn về một phân tử chưa biết?
:::

::: exercise exr:irn-which-is-missing {level=1 kind=context}
Với mỗi dải, hãy nói vì sao hàng tính được không có vạch nào ở đó, hoặc vì sao vạch của nó đứng ở chỗ khác.

*(a)* Một màng acetone có một dải yếu ở 3400 cm⁻¹.

*(b)* Màng dimethyl ether có một dải yếu ở 2340 cm⁻¹. (Chất khí nào của không khí có dải ở đó? Xem @sec:ifr-silent.)

*(c)* Methanol lỏng có một dải rộng ở 3328 cm⁻¹, nhưng một phân tử đứng riêng có một dải nhọn ở 3681.

*(d)* Đường cong của một chất khí có một hàng vạch hẹp ở cả hai bên của chỗ mà một vạch tính được đang đứng.
:::

::: exercise exr:irn-best-part {level=2 kind=derivation}
Trong @der:irn-best-factor mỗi độ lệch được tính bằng cm⁻¹. Có người nói rằng mỗi độ lệch nên được tính như một *phần* của dải.

*(a)* Viết $r_i = \omega_i/\tilde\nu_i$. Hãy chứng tỏ rằng tổng các bình phương của $1 - f r_i$ nhỏ nhất khi $f = \sum r_i/\sum r_i^2$.

*(b)* Hai dải đứng ở 1000 và 3000 cm⁻¹, và các sóng tính được là 1020 và 3150. Tìm $f$ theo cả hai cách.

*(c)* Nếu bạn quan tâm đến dải gần 1000 thì bạn chọn cách nào? Độ lệch của nó theo hai cách là bao nhiêu?

*(d)* Khi nào thì hai cách cho cùng một hệ số?
:::

::: exercise exr:irn-acetone-to-formaldehyde {level=2 kind=data}
**Trước hết hãy đoán sai số.** Bạn khớp một hệ số với năm dải của acetone, rồi dùng nó cho formaldehyde. Độ lệch lớn nhất sẽ là bao nhiêu: 10, 30 hay 100 cm⁻¹? Hãy viết ra phỏng đoán của bạn.

| acetone | | | | | |
| --- | ---: | ---: | ---: | ---: | ---: |
| dải của chất khí [@shimanouchi1972] | 3018,5 | 1731 | 1363,5 | 1215,5 | 777 |
| tính được [@cccbdbwaves2022] | 3166 | 1824 | 1411 | 1245 | 786 |

*(a)* Tìm $f$ cho acetone.

*(b)* Dùng nó cho sáu sóng B3LYP của formaldehyde (bảng ở Mục 2). Các độ lệch là bao nhiêu?

*(c)* So với phỏng đoán của bạn, và với các độ lệch sau hệ số của riêng formaldehyde.

*(d)* Vì sao *(b)* là một phép thử công bằng hơn @ex:irn-formaldehyde? Và vì sao thêm một phân tử vẫn chưa nên làm bạn yên tâm?
:::

::: exercise exr:irn-mean-over-shapes {level=2 kind=computation}
Giả sử một vạch carbon của ethanol khác nhau 4 ppm giữa dạng anti và các dạng gauche. (Số 4 là con số cho bài này.) Có một dạng anti và hai dạng gauche.

*(a)* Nếu cả ba hình dạng có cùng năng lượng thì vạch đứng cách độ chuyển dịch của anti bao xa?

*(b)* Còn nếu gauche nằm cao hơn 2 kJ/mol, ở 298 K?

*(c)* Còn ở 150 K?

*(d)* Một đồng nghiệp chỉ tính dạng anti. Trong ba trường hợp này anh ấy sai bao nhiêu? Làm sao bạn biết được chuyện đó có đáng kể không?
:::

::: exercise exr:irn-a-width-that-hides {level=2 kind=estimation views=true}
Hai vạch có cường độ bằng nhau đứng cách nhau một khoảng $d$. Mỗi vạch được đặt hình chuông của @eq:irn-curve với bề rộng $w$.

*(a)* Đoán trước đã: các hình chuông phải rộng bao nhiêu thì hai đỉnh mới hoà thành một?

*(b)* Hãy chứng tỏ rằng ở chính giữa hai vạch, đường cong có một chỗ trũng chừng nào $w < \sqrt3\,d$. (Nhìn dấu của đạo hàm bậc hai của một hình chuông ở khoảng cách $d/2$.)

*(c)* Hai vạch thấp nhất của formaldehyde đứng cách nhau 80 cm⁻¹. Bề rộng nào chắc chắn che mất chúng, nếu chúng mạnh như nhau? Thật ra cường độ của chúng là 1,4 và 12,8 km/mol. Vạch yếu bị che sớm hơn hay muộn hơn?

*(d)* *Công thức, chuyển động, đường cong.* Hãy nói bề rộng là gì trong công thức, trong chuyển động của các nguyên tử, và trên giấy. Trong ba thứ ấy, ở đâu nó thật sự tồn tại?
:::

::: exercise exr:irn-read-the-methods {level=2 kind=context}
**Hãy đọc đoạn văn về phương pháp.** Đoạn này do chúng tôi nghĩ ra, không nhóm nào đã viết nó.

> "Phổ hồng ngoại của sản phẩm được tính bằng lí thuyết phiếm hàm mật độ và nhân với 0,96. Nó phù hợp tốt với phổ đo được của dung dịch (Hình 4). Một dải ở 1870 cm⁻¹, vắng mặt trong phổ tính được, cho thấy có tạp chất. Các độ chuyển dịch của carbon có được bằng cách lấy 184,1 ppm trừ đi các độ chắn. Sai số lớn nhất là 9 ppm. Vì vậy cấu trúc là chắc chắn."

*(a)* Bạn cần những dữ kiện nào để lặp lại công việc này? Hãy tìm ít nhất năm điều còn thiếu.

*(b)* 0,96 hợp với phương pháp và bộ hàm nào? Nếu họ đã dùng PBE thì sao?

*(c)* Bạn nói gì về dải ở 1870?

*(d)* Bạn hỏi gì về con số 184,1, và về 9 ppm?

*(e)* Hãy viết một câu cuối tốt hơn.
:::

::: exercise exr:irn-heavy-water {level=3 kind=derivation}
Một hạt nhân có thêm một neutron làm thay đổi khối lượng chứ không thay đổi đám mây. Vì vậy một bộ độ cong dùng được cho cả H₂O và D₂O. Lấy $m_\mathrm H = 1{,}008$, $m_\mathrm D = 2{,}014$, $m_\mathrm O = 15{,}999$ và góc 104,5°. Trong pha khí, H₂O có các dải ở 3756, 3657 và 1595 cm⁻¹, còn D₂O ở 2788, 2671 và 1178 [@shimanouchi1972].

*(a)* Trong chuyển động có một liên kết dài và một liên kết ngắn, khối lượng được tính đến là $\mu$ với
$$ \frac1\mu = \frac1{m_\mathrm H} + \frac{1-\cos\theta}{m_\mathrm O}. $$
Dải cao nhất là của chuyển động này. Riêng các khối lượng nhân nó với con số nào? Bạn chờ dải của D₂O ở đâu?

*(b)* Hai chuyển động còn lại trộn kéo giãn với uốn. Với chúng, chỉ có tích là đơn giản, và góc biến mất:
$$ \left(\frac{\omega_1'\omega_2'}{\omega_1\omega_2}\right)^2 = \frac{D(m_\mathrm D)}{D(m_\mathrm H)}, \qquad D(m) = \frac1m\left(\frac1m + \frac2{m_\mathrm O}\right). $$
Riêng các khối lượng nhân tích của hai sóng với con số nào?

*(c)* So cả hai con số với các dải đo được.

*(d)* Cả hai tỉ số đo được đều lệch khỏi các con số của bạn về cùng một phía. Vì sao? Hãy nghĩ đến sai số thứ hai ở @sec:irn-two-gaps, và đến mức thấp nhất của phân tử nặng hơn.
:::

::: exercise exr:irn-how-large-a-spread {level=3 kind=estimation}
Hai ứng viên có các vạch tính được khác nhau $d$. Phương pháp có độ phân tán $s$ trên các phân tử đã biết. Vạch đo được nằm đúng trên dự báo của ứng viên A.

*(a)* Nếu các sai số theo đường cong hình chuông thì từ vạch này, tỉ lệ khả năng của A so với B là $\mathrm e^{d^2/(2s^2)}$. Nó bằng bao nhiêu với $d = s$, $2s$ và $3s$?

*(b)* Bạn muốn tỉ lệ 100 chọi 1. Bạn cần $d$ bằng bao nhiêu?

*(c)* Với $n$ vạch, mỗi vạch có cùng $d$, và các sai số không liên quan gì đến nhau, các số mũ cộng lại. Bao nhiêu vạch có $d = s$ thì cho 100 chọi 1?

*(d)* Thật ra các sai số của một phân tử thường đi về cùng một phía. Khi ấy (c) làm ta tin quá nhiều hay quá ít?
:::

::: exercise exr:irn-high-and-low {level=3 kind=data}
Lấy sáu sóng của formaldehyde với B3LYP/6-31G* và các dải của chúng từ Mục 2.

*(a)* Ba chuyển động làm thay đổi độ dài của một liên kết: hai kéo giãn CH và kéo giãn C=O. Ba chuyển động còn lại uốn phân tử. Hãy khớp một hệ số với ba kéo giãn, và một hệ số khác với ba chuyển động uốn.

*(b)* Bây giờ độ lệch lớn nhất là bao nhiêu, và với một hệ số duy nhất thì là bao nhiêu?

*(c)* Vì sao kéo giãn có thể cần một hệ số nhỏ hơn uốn? Hãy nghĩ đến sai số thứ hai ở @sec:irn-two-gaps.

*(d)* Với sáu hệ số thì mọi độ lệch đều bằng không. Vì sao đó không phải là thành công? Với một phân tử có 21 sóng, bạn sẽ cho phép bao nhiêu hệ số?
:::

::: exercise exr:irn-error-of-the-reference {level=3 kind=estimation views=true}
Giả sử một chương trình phạm sai số 4 ppm trong độ chắn của tetramethylsilane, và không sai ở phân tử nào khác.

*(a)* Theo cách thứ nhất, chuyện gì xảy ra với độ chuyển dịch của mỗi nguyên tử carbon? Và với *hiệu* của hai độ chuyển dịch?

*(b)* Theo cách thứ hai thì chuyện gì xảy ra, nếu tetramethylsilane không nằm trong số các phân tử đã biết?

*(c)* *Bảng, hình vẽ, công thức.* Vẽ độ chuyển dịch tính được theo độ chuyển dịch đo được, cho một chương trình đúng hết trừ sai số này. Sau đó nói nó làm gì với $a$ và với $b$ trong @eq:irn-line, nếu bạn đưa vào các độ chuyển dịch của cách thứ nhất.

*(d)* Một độ lệch có cùng dấu và cùng độ lớn ở mọi nguyên tử carbon. Một độ lệch thứ hai lớn dần theo độ chuyển dịch. Bạn đổ lỗi cho chất chuẩn về độ lệch nào?
:::

::: exercise exr:irn-spectrum-of-a-mixture {level=3 kind=context}
Một bình khí chứa dimethyl ether và một phần hơi ethanol chưa biết là bao nhiêu. Bạn có các vạch tính được của cả hai.

*(a)* Bạn tính đường cong của hỗn hợp thế nào? Hãy viết nó với $x$ là phần của ethanol.

*(b)* Các cường độ của bạn có thể sai gấp 1,5 lần. Điều đó làm gì với số $x$ mà bạn có được từ một phép khớp?

*(c)* Nếu có mẫu tinh khiết của cả hai thì bạn làm được tốt hơn nhiều. Bạn sẽ đo gì, và không còn cần gì nữa?

*(d)* Với câu hỏi nào về cái bình thì phép tính là đủ tốt?
:::
