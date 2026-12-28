---
title: Lời giải
source: content/Q2-computational-chemistry/10-spectra-from-a-file/solutions.md
source_hash: "76c916bf"
translator: agent:vi-2026-12
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:irn-which-lines
1. A là methanol: nó có một dải trên 3500, và chỉ một liên kết O-H cho dải như thế. B là formaldehyde: dải 1746 của nó là liên kết C=O. C là ethane: chẳng có gì ngoài các liên kết C-H, nên có một nhóm gần 3000, hai dải gần 1400, và ít thứ khác.
2. Ở hàng A, dải 3681. Trong chất lỏng, liên kết O-H bám vào một hàng xóm, và dải của nó tụt xuống vài trăm cm⁻¹.
3. Chương trình không tìm ra bề rộng ấy. Bạn của bạn đã chọn nó.
:::

::: answer chk:irn-factor
1. Từ dải cao nhất đến dải thấp nhất: 0,958, 0,954, 0,943, 0,960, 0,978 và 0,974. Hàng C=O nằm xa nhất ở phía dưới, và hàng 1249 xa nhất ở phía trên. Cả hai cách gần 2 %.
2. Hartree-Fock. Với bộ nhỏ, hệ số của nó là 0,899, và với bộ lớn là 0,910.
3. Chẳng được gì. Một con số cho một hàng thì bao giờ cũng khớp.
:::

::: answer chk:irn-change-mind
A làm bạn chắc hơn: trong phòng thì dimethyl ether là chất khí, còn ethanol là chất lỏng. B làm bạn chắc hơn, vì một phương pháp khác có những sai số khác. Chúng tôi đã làm phép thử này: với PBE/6-31G* và hệ số 0,986 của nó, chai A có 0,63 với ether và 0,23 với ethanol dạng anti, còn chai B có 0,27 và 0,37. (Với Hartree-Fock thì thứ tự của chai A sai, như bạn đã thấy.) C không nói lên gì, vì cả hai ứng viên đều có nhóm CH₃. D làm bạn ngờ: không ứng viên nào có vạch gần 1720, nên trong đó có một chất thứ ba, hoặc đó là một mẫu khác. E làm bạn chắc hơn một chút: không phải bề rộng đã chọn ra kẻ thắng. Nhưng hãy nhìn cả khoảng cách. Ở chai B nó vẫn nhỏ, 0,43 trước 0,37.
:::

::: answer chk:irn-sigma-delta
1. Nó có độ chuyển dịch lớn nhất trong năm nguyên tử, vì cả hai cách đều lật ngược thang.
2. Không. Từ trường trộn được một orbital trống với một orbital đầy, và khi ấy hạt nhân cảm thấy nhiều hơn từ trường của nam châm. Đoán là một nguyên tử carbon của C=O thì hợp lí.
3. Cả năm độ chuyển dịch dời đi cùng một số ppm, bằng hiệu của hai chất chuẩn. Các khoảng cách giữa năm vạch giữ nguyên, và thứ tự của chúng cũng vậy.
:::

::: answer chk:irn-how-many-lines
1. Số vạch carbon: propane hai, propene ba, acetic acid hai. Ở đây, trong một hình dạng cứng, ba proton của một nhóm CH₃ có hai độ chắn khác nhau: một proton nằm trong mặt phẳng gương, và hai proton đứng ở hai bên mặt phẳng ấy.
2. Với proton gắn với oxygen trong acetic acid. Nó nằm trong một liên kết hydrogen mạnh, hoặc lang thang từ phân tử này sang phân tử khác.
3. Không cho biết gì về propane. Nhờ tấm gương, hai nhóm ấy là như nhau. 0,02 ppm là độ thô của phép tính: hình dạng chưa được đưa đến điểm thấp nhất đến chữ số cuối cùng, và các tích phân là những tổng trên một lưới điểm.
:::

::: answer chk:irn-decide
Ở trường hợp 1, bạn nêu được tên A: độ lệch của nó lớn cỡ như trên các phân tử đã biết, còn độ lệch của B lớn gấp năm. Ở trường hợp 2, bạn không nêu được tên nào: cả hai độ lệch đều nằm trong độ phân tán. Ở trường hợp 3, hãy tìm một ứng viên thứ ba. A khá hơn B, nhưng cả hai đều tệ hơn hẳn so với phương pháp ấy trên các phân tử đã biết.
:::

## Những bước đầu tiên

::: answer exr:irn-scale-six
*(a)* 2849, 2800, 1778, 1499, 1227 và 1150. *(b)* Độ lệch lớn nhất là 32 cm⁻¹, ở C=O. *(c)* Chỉ kém một chút.
:::

::: solution exr:irn-scale-six
*(a)* Từ sóng cao nhất đến sóng thấp nhất: 2849, 2800, 1778, 1499, 1227 và 1150 cm⁻¹.

*(b)* Dự báo trừ dải: $+6$, $+18$, $+32$, $-1$, $-22$ và $-17$ cm⁻¹. Tính bằng phần trăm: $+0{,}2$, $+0{,}6$, $+1{,}8$, $-0{,}1$, $-1{,}8$ và $-1{,}5$.

*(c)* Độ lệch lớn nhất đi từ 26 lên 32 cm⁻¹. Kết quả thứ hai cho bạn biết nhiều hơn. Hệ số 0,957 đã thấy sáu dải này từ trước. Với một phân tử chưa biết thì bạn không có dải nào để khớp, nên bạn ở vào vị trí của hệ số 0,960.
:::

::: answer exr:irn-which-is-missing
*(a)* Một dải hoạ âm. *(b)* Carbon dioxide. *(c)* Liên kết hydrogen. *(d)* Chuyển động quay.
:::

::: solution exr:irn-which-is-missing
*(a)* Đó là dải hoạ âm của dải C=O: 3400 kém gấp đôi 1712 một chút. Một thung lũng là cái bát hoàn hảo thì không cho dải hoạ âm nào (@law:irn-no-band).

*(b)* Dải này là của một chất khác. Carbon dioxide có dải mạnh gần 2350 cm⁻¹. Ở đây vạch vắng mặt báo cho bạn biết có một chất thứ hai, nhưng chỉ vì bạn biết một chất khí của không khí khớp với nó. Chính vị trí phân xử, chứ không phải vạch vắng mặt.

*(c)* Liên kết O-H của một phân tử trong chất lỏng bám vào một hàng xóm. Lò xo của nó mềm đi, và dải tụt xuống. Chương trình chỉ có một phân tử không có hàng xóm.

*(d)* Trong một chất khí, các phân tử quay tự do. Khi chuyển động đung đưa lên một bậc thì chuyển động quay cũng thay đổi, và mỗi sự thay đổi cho một vạch riêng. Chương trình giữ phân tử đứng yên.
:::

## Hai ý tưởng cùng một lúc

::: answer exr:irn-best-part
*(b)* 0,955 và 0,966. *(c)* Cách thứ hai: 15 cm⁻¹ thay vì 26. *(d)* Khi mọi $r_i$ bằng nhau.
:::

::: solution exr:irn-best-part
*(a)* $\sum(1-fr_i)^2 = n - 2f\sum r_i + f^2\sum r_i^2$. Độ dốc là $-2\sum r_i + 2f\sum r_i^2$, và nó bằng không khi $f = \sum r_i/\sum r_i^2$.

*(b)* Tính bằng cm⁻¹: $f = (1000\times1020 + 3000\times3150)/(1020^2+3150^2) = 0{,}955$. Tính theo phần: $r = 1{,}020$ và $1{,}050$, nên $f = 2{,}070/2{,}143 = 0{,}966$.

*(c)* Cách thứ hai. Ở 1000 độ lệch là $1000 - 0{,}966\times1020 = 15$ cm⁻¹, còn với hệ số thứ nhất là 26. Cái giá nằm ở 3000: 43 thay vì 8.

*(d)* Khi mọi $r_i$ là cùng một số $r$. Khi ấy cả hai cách đều cho $1/r$, và không còn lại gì.
:::

::: answer exr:irn-acetone-to-formaldehyde
*(a)* 0,957. *(b)* 2, $-10$, $-27$, 5, 26 và 20 cm⁻¹, từ dải cao nhất đến dải thấp nhất. *(c)* Gần như giống với hệ số của chính nó.
:::

::: solution exr:irn-acetone-to-formaldehyde
*(a)* Ở trên: $3018{,}5\times3166 + \ldots + 777\times786 = 16{,}762$ triệu. Ở dưới: $3166^2 + \ldots + 786^2 = 17{,}509$ triệu. Vậy $f = 0{,}957$. Bản thân acetone còn các độ lệch $-12$, $-15$, 13, 24 và 25 cm⁻¹.

*(b)* Từ dải cao nhất đến dải thấp nhất, các dự báo là 2841, 2792, 1773, 1495, 1223 và 1147 cm⁻¹. Dải trừ dự báo: 2, $-10$, $-27$, 5, 26 và 20 cm⁻¹.

*(c)* Phỏng đoán đúng là 30. Với hệ số của riêng formaldehyde, các độ lệch là 2, $-9$, $-26$, 6, 26 và 21. Không mất gì cả, vì hai hệ số giống nhau đến chữ số thập phân thứ ba.

*(d)* Hệ số của acetone chưa thấy dải nào của formaldehyde, nên cả sáu độ lệch đều là một phép thử. Nhưng hai phân tử là họ hàng gần: cả hai có một liên kết C=O và các liên kết C-H, và không có gì khác cứng cả. Với một phân tử có những liên kết khác thì bạn biết ít hơn. Ở đó hệ số 0,960 của nhiều phân tử là lựa chọn an toàn hơn.
:::

::: answer exr:irn-mean-over-shapes
*(a)* 2,7 ppm. *(b)* 1,9 ppm. *(c)* 1,1 ppm. *(d)* Bằng chính các con số này.
:::

::: solution exr:irn-mean-over-shapes
*(a)* Gauche có hai trong ba hình dạng, nên vạch đứng cách độ chuyển dịch của anti $\tfrac23\times4 = 2{,}7$ ppm.

*(b)* $RT = 2{,}478$ kJ/mol, và mỗi dạng gauche được tính $e^{-2/2{,}478} = 0{,}446$. Phần của gauche là $0{,}892/1{,}892 = 0{,}47$, nên vạch đứng cách 1,9 ppm.

*(c)* $RT = 1{,}247$ kJ/mol, và mỗi dạng gauche được tính 0,201. Phần ấy là $0{,}402/1{,}402 = 0{,}29$, và vạch đứng cách 1,1 ppm.

*(d)* Anh ấy sai 2,7, 1,9 và 1,1 ppm. Chuyện đó có đáng kể không thì tuỳ vào độ phân tán của cách làm của anh ấy trên các phân tử đã biết. Nếu độ phân tán là 1 ppm thì hình dạng thứ hai là sai số lớn hơn. Nếu là 5 ppm thì anh ấy sẽ không thấy sự khác biệt.
:::

::: answer exr:irn-a-width-that-hides
*(b)* Ở $w = \sqrt3\,d$ thì chỗ trũng biến mất. *(c)* 139 cm⁻¹. Vạch yếu bị che sớm hơn nhiều. *(d)* Chỉ trên giấy của một thiết bị thật, và trong lựa chọn của bạn.
:::

::: solution exr:irn-a-width-that-hides
*(b)* Một hình chuông có dạng $1/(1+u^2)$ với $u = x/(w/2)$. Đạo hàm bậc hai của nó có dấu của $3u^2 - 1$. Ở chính giữa, cả hai hình chuông có cùng $u = d/w$, và các độ dốc của chúng triệt tiêu nhau. Nếu $3d^2/w^2 > 1$ thì ở đó cả hai cong lên trên, nên chỗ chính giữa là một chỗ trũng. Điều này đúng chừng nào $w < \sqrt3\,d$.

*(c)* $\sqrt3\times80 = 139$ cm⁻¹. Các cường độ là 1,4 và 12,8. Chân của hình chuông mạnh dốc lên gắt ở chỗ hình chuông yếu có đỉnh, nên đỉnh yếu mất sớm hơn. Chúng tôi đã thử bằng một chương trình: từ bề rộng khoảng 48 cm⁻¹ trở lên, vạch yếu không còn đỉnh riêng.

*(d)* Trong công thức, $w$ là một con số do ai đó đặt vào. Trong chuyển động tính được thì không có bề rộng: một phân tử đứng yên có một vạch nhọn. Trên giấy của một thiết bị thì bề rộng là thật, và nó đến từ các hàng xóm, từ các cú va chạm và từ chuyển động quay của các phân tử.
:::

::: answer exr:irn-read-the-methods
*(b)* B3LYP/6-31G*; với PBE là 0,986. *(c)* Trước hết hãy tìm một nửa của nó: một vạch vắng mặt không phải là tạp chất. *(d)* Nó có đến từ cùng phương pháp và cùng bộ hàm không?
:::

::: solution exr:irn-read-the-methods
*(a)* Chẳng hạn, năm điều bất kì trong số này:

- phiếm hàm và bộ hàm cho phổ hồng ngoại, và cũng như thế cho các độ chắn;
- hình dạng dùng để tính từng thứ, và nó có phải là một điểm thấp nhất không;
- những hình dạng nào của phân tử đã được tính đến, và với tỉ lệ nào;
- dung môi, bề rộng của các dải đã vẽ, và phân tử đứng sau con số 184,1;
- những hạt nhân nào đã bị bỏ ra, và những ứng viên nào khác đã được thử.

*(b)* Với B3LYP/6-31G*. Với PBE/6-31G* thì hệ số là 0,986. Ở 1700 cm⁻¹ hai hệ số khác nhau 44 cm⁻¹.

*(c)* Tệp không có dải hoạ âm và không có các tổng. Hãy tìm một dải mạnh gần 935 cm⁻¹, hoặc hai dải có tổng 1870. Sau đó mới nghĩ đến một chất khác.

*(d)* 184,1 có phải là độ chắn của tetramethylsilane theo cùng phương pháp, với cùng bộ hàm không? Và 9 ppm có nhiều không? Điều đó tuỳ vào độ phân tán trên các phân tử đã biết, mà bài không cho.

*(e)* Chẳng hạn: "Trong ba cấu trúc mà chúng tôi đã so, chỉ cấu trúc này có mọi độ lệch nằm trong độ phân tán mà phương pháp cho thấy ở các phân tử đã biết."
:::

## Mỗi bài một buổi tối

::: answer exr:irn-heavy-water
*(a)* 0,733, vậy 2752 cm⁻¹. *(b)* 0,528. *(c)* Đo được: 0,742 và 0,539. *(d)* Phân tử nặng hơn nằm thấp hơn trong thung lũng.
:::

::: hint exr:irn-heavy-water
Một sóng đi theo căn bậc hai của $k/\mu$, và $k$ là như nhau cho cả hai. Vậy bạn chỉ cần căn của một tỉ số. Với (d), hãy vẽ một thung lũng càng lên cao càng rộng, rồi đặt vào đó hai mức thấp nhất.
:::

::: answer exr:irn-how-large-a-spread
*(a)* 1,6, 7,4 và 90. *(b)* $d = 3{,}03\,s$. *(c)* Mười vạch. *(d)* Quá nhiều.
:::

::: hint exr:irn-how-large-a-spread
Trước hết hãy lấy logarit của 100. Với (d), hãy nghĩ đến một phương pháp đặt mọi nguyên tử carbon cạnh oxygen cao quá 5 ppm.
:::

::: answer exr:irn-high-and-low
*(a)* 0,954 cho các kéo giãn và 0,969 cho các chuyển động uốn. *(b)* 20 cm⁻¹ thay vì 26. *(d)* Không còn con số nào để thử bạn.
:::

::: hint exr:irn-high-and-low
Hãy dùng @eq:irn-best-factor hai lần, mỗi lần với ba hàng. Với (d), hãy đếm những con số mà bạn khớp, và những con số còn lại để thử bạn.
:::

::: answer exr:irn-error-of-the-reference
*(a)* Mỗi độ chuyển dịch lớn thêm 4 ppm, còn hiệu của hai độ chuyển dịch vẫn như cũ. *(b)* Không có gì xảy ra. *(c)* Mọi điểm dời đi cùng một bước. Độ dốc $b$ giữ nguyên, và hằng số $a$ nhận lấy sai số. *(d)* Độ lệch thứ nhất.
:::

::: hint exr:irn-error-of-the-reference
Viết $\sigma_\mathrm{ref} + 4$ thay cho $\sigma_\mathrm{ref}$, rồi xem nó đi đến đâu.
:::

::: answer exr:irn-spectrum-of-a-mixture
*(a)* $\varepsilon = (1-x)\,\varepsilon_\mathrm{ether} + x\,\varepsilon_\mathrm{ethanol}$. *(b)* Tỉ số $x/(1-x)$ sai theo cùng số lần ấy. *(c)* Các đường cong đo được của hai chất khí tinh khiết. Bạn không còn cần cường độ tính được nào. *(d)* Với câu hỏi trong đó có ethanol hay không, và để chọn những dải cần đo.
:::

::: hint exr:irn-spectrum-of-a-mixture
Trong định luật Beer-Lambert, các phần cộng lại với nhau. Trong mỗi số hạng, con số nào của phép khớp đứng cạnh $x$?
:::
