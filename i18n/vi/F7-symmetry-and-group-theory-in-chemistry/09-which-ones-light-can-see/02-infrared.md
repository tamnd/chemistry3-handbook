---
title: Những dải nào có trong vùng hồng ngoại?
source: content/F7-symmetry-and-group-theory-in-chemistry/09-which-ones-light-can-see/02-infrared.md
source_hash: 9b66422f
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn đã có một câu với một cú đẩy ở trong. Bây giờ ta cần cú đẩy của ánh sáng. Ánh sáng làm gì với một phân tử, và việc ấy thuộc hàng nào?

## Ánh sáng kéo dọc theo một đường thẳng {#sec:see-light-pulls}

Ánh sáng mang theo một điện trường. Điện trường chỉ về một phía, rồi về phía kia, rồi lại về phía thứ nhất. Nó kéo các điện tích dương của phân tử đi cùng chiều với nó và kéo các điện tích âm ngược chiều. Một sóng của ánh sáng hồng ngoại lớn thế nào bên cạnh một phân tử? Carbon dioxide uốn với ánh sáng 667 cm⁻¹, và một sóng của ánh sáng này dài 0,015 mm. Phân tử ngắn hơn sáu mươi nghìn lần. Vậy khi điện trường chỉ lên ở đầu này của phân tử thì nó cũng chỉ lên ở đầu kia. Cả phân tử chỉ chịu một mũi tên.

Nhờ vậy cú đẩy trở nên đơn giản. Một mũi tên trong không gian gồm ba phần, theo $x$, theo $y$ và theo $z$. Một điện tích đi một bước theo $x$ thì lấy một chút từ phần theo $x$ và không lấy gì từ hai phần kia. Vậy cú đẩy có hàng của $x$, của $y$ hoặc của $z$, và là hàng nào thì tuỳ phân tử nằm trong ánh sáng ra sao (@fig:see-light-pulls). Trong chất khí, các phân tử nằm theo mọi hướng. Khi đó cả ba có mặt cùng một lúc.

::: figure fig:see-light-pulls {fig=f7-09-light-pulls-three-ways width=1 interactive=light-pulls-three-ways}
Nước trong ánh sáng. Điện trường kéo phần dương về một phía và phần âm về phía kia. Dọc theo mỗi trục trong ba trục, nó thúc một kiểu rung khác nhau.
:::

Bạn đã biết các hàng của $x$, $y$ và $z$. Ở Chương 8 bạn cần chúng để lấy đi phần dời chỗ. Cũng những hàng ấy bây giờ trở lại với một việc hay hơn. Đặt chúng vào quy tắc của mục trước, bạn có ngay kết quả.

::: proposition prop:see-infrared (Ánh sáng hồng ngoại) {lean="none: suy ra từ mệnh đề đầu tiên của chương này; sẽ nối với Lean sau"}
Một dao động chỉ có thể lấy ánh sáng hồng ngoại trong một bước nếu hàng của nó là hàng của $x$, của $y$ hoặc của $z$. Với mọi hàng khác, tích phân bằng 0.

Điều này đúng cho một phân tử đứng riêng, dao động rất ít quanh hình dạng lúc nghỉ của nó.
:::

Theo cách nói của Tập A2, cùng quy tắc ấy là: [[dipole-moment>|moment lưỡng cực]] phải thay đổi trong khi phân tử dao động (@sec:ifr-silent). Moment lưỡng cực là một mũi tên, nên các phần của nó có hàng của $x$, $y$ và $z$. Nếu một dao động thuộc hàng khác thì nó không thể làm phần nào thay đổi, và ánh sáng không có gì để kéo. Hai quy tắc là một. Cách nói mới có một điều lợi: bạn không phải hình dung các điện tích. Bạn đọc một cái bảng.

## Trở lại với không khí {#sec:see-air}

Nitơ có một dao động. Hai nguyên tử đi ra xa nhau rồi lại gần nhau. Hãy làm phép nghịch đảo với kiểu này: nguyên tử bên trái đến chỗ của nguyên tử bên phải, mũi tên của nó quay ngược lại, và trước đó nguyên tử bên phải cũng làm đúng như thế. Không có gì thay đổi. Hàng này mang chữ g nhỏ. Nhưng với phép nghịch đảo thì $x$, $y$ và $z$ thành $-x$, $-y$ và $-z$. Hàng của chúng mang chữ u nhỏ. Vậy không hàng nào khớp, và tích phân bằng 0 với mọi hướng của ánh sáng. Đó là một số 0 cứng. Bạn cứ việc chiếu bao nhiêu ánh sáng 2330 cm⁻¹ vào nitơ cũng được. Oxygen cũng thế.

::: figure fig:see-nitrogen {fig=f7-09-nitrogen-has-nothing-to-pull width=1 interactive=nitrogen-has-nothing-to-pull}
Dao động duy nhất của nitơ. Lúc nào hai đầu cũng giống nhau, nên không có mũi tên nào từ trừ sang cộng để mà dài ra.
:::

Đó là lời giải cho câu đố về không khí. Không phải nitơ rung quá chậm hay quá ít. Dao động của nó thuộc sai hàng.

Còn carbon dioxide?

::: example ex:see-co2 (Carbon dioxide trong ánh sáng hồng ngoại)
*Nhóm.* Phân tử thẳng và quay góc nào cũng được, nên không thể kê hết các phép của nó. Ta lấy tám phép của $\mathrm{D_{2h}}$, với phân tử nằm dọc theo $z$ (@exr:wig-straight-in-a-box). Ở đây như vậy là đủ.

*Các dao động.* Cả hai liên kết dài ra: không phép nào làm kiểu này thay đổi, $\mathrm{A_g}$. Một liên kết dài ra, liên kết kia ngắn lại: nó đi cùng $z$, $\mathrm{B_{1u}}$. Uốn lên xuống thì đi cùng $y$, $\mathrm{B_{2u}}$. Uốn ra trước và ra sau thì đi cùng $x$, $\mathrm{B_{3u}}$.

*Cú đẩy.* Trong nhóm này, $z$ là $\mathrm{B_{1u}}$, $y$ là $\mathrm{B_{2u}}$ và $x$ là $\mathrm{B_{3u}}$.

*Kết quả.* Ba trong bốn dao động có thể lấy ánh sáng hồng ngoại. Hai dao động uốn là cùng một chuyển động nhìn từ hai phía, và chúng chung nhau một chỗ. Vậy ta dự đoán có hai dải.

*So sánh.* Phổ hồng ngoại có hai dải dao động mạnh, ở 667 và 2349 cm⁻¹ [@nistco2vib2026]. Ở 1333, nơi hai liên kết cùng dãn ra, nó không có dải nào.
:::

## Lúc nghỉ thì không có lưỡng cực {#sec:see-at-rest}

Nhiều người vấp ở chỗ này, và có lí do chính đáng. Họ đã học rằng carbon dioxide *không có* moment lưỡng cực. Hai liên kết kéo về hai phía ngược nhau, và tổng bằng 0. Vậy thì ánh sáng nắm vào đâu?

::: figure fig:see-at-rest {fig=f7-09-at-rest-or-in-motion width=1 interactive=at-rest-or-in-motion}
Carbon dioxide trong ba kiểu rung, với mũi tên lưỡng cực ở từng lúc. Lúc nghỉ, mũi tên bằng 0. Ở hai trong ba kiểu, nó không đứng mãi ở 0.
:::

Hãy cho phân tử trong @fig:see-at-rest chuyển động. Ở giữa mỗi lần đung đưa thì mũi tên biến mất. Nhưng khi một liên kết dài còn liên kết kia ngắn, hai lực kéo của chúng không triệt tiêu nhau. Khi phân tử cong, chúng không nằm trên một đường thẳng. Vậy là có một mũi tên, nó dài ra, ngắn lại, rồi quay ngược. Ánh sáng kéo được chính cái ấy. Nó không bao giờ hỏi về mũi tên lúc nghỉ.

::: misconception mis:see-no-dipole (Không có lưỡng cực thì không có dải hồng ngoại)
**Ý nghĩ ấy:** "Carbon dioxide không có moment lưỡng cực, nên nó không có phổ hồng ngoại."

**Sự thật:** Điều đáng kể là moment lưỡng cực *thay đổi* trong khi dao động. Carbon dioxide không có moment lưỡng cực lúc nghỉ, vậy mà dải của nó ở 2349 cm⁻¹ là dải mạnh nhất trong cả danh sách độ mạnh đo được của chúng tôi. Methane, boron trifluoride và sulfur hexafluoride cũng không có moment lưỡng cực lúc nghỉ, và chất nào cũng có dải hồng ngoại (@sec:see-six).

Với phân tử có hai nguyên tử giống nhau, quy tắc rút ngắn kia cho câu trả lời đúng nhờ may mắn. Phân tử ấy không có moment lưỡng cực lúc nghỉ, và cũng không bao giờ có.

Chúng tôi đã tìm một nghiên cứu đếm xem bao nhiêu học sinh nghĩ như vậy, và không tìm thấy. Chúng tôi chỉ biết rằng các thầy cô hay nhắc về lỗi này.

**Một phép thử cho chính bạn.** Phân tử $\ce{BF3}$ phẳng, và ba liên kết của nó kéo về ba phía, tổng bằng 0. Nguyên tử boron đi lên và ba nguyên tử fluorine đi xuống. Bây giờ có moment lưỡng cực không? Dọc theo trục nào?
:::

::: figure fig:see-no-dipole {fig=f7-09-error-no-dipole-no-band width=1}
Cách hỏi sai và cách hỏi đúng. Bên trái, người ta nhìn phân tử lúc nghỉ. Bên phải, người ta nhìn nó giữa lúc đang đung đưa.
:::

Chỗ nhầm này có một anh em sinh đôi. Người ta nhớ rằng dao động kéo dãn *đối xứng* của carbon dioxide không hiện ra. Rồi họ nói rằng kéo dãn đối xứng thì không bao giờ hiện ra. Hãy nhìn nước. Dao động kéo dãn đối xứng của nó ở 3657 cm⁻¹ thuộc hàng toàn số 1, $\mathrm{A_1}$. Nhưng trong nhóm của nước, $z$ cũng thuộc hàng toàn số 1: phân tử gấp góc, trục có đầu trên và đầu dưới, và không phép nào đổi chỗ hai đầu ấy. Khi cả hai liên kết dài ra, moment lưỡng cực dọc theo $z$ lớn lên. Dải ấy có mặt (@fig:see-not-dark). Ở carbon dioxide thì tâm cấm nó. Vậy không phải chữ "đối xứng" quyết định. Lần nào bạn cũng phải nhìn vào bảng.

::: figure fig:see-not-dark {fig=f7-09-symmetric-stretch-is-not-dark width=1}
Cùng một chuyển động ở hai phân tử: cả hai liên kết dài ra. Ở nước, mũi tên lưỡng cực lớn lên theo chúng. Ở carbon dioxide thì không có mũi tên nào.
:::

## Sáu phân tử, từng hàng một {#sec:see-six}

Đã có hàng của các dao động từ Chương 8 thì phần còn lại chỉ là đọc (@fig:see-six-molecules). Đi dọc danh sách các dao động, và đánh dấu mỗi dao động có hàng của $x$, $y$ hoặc $z$.

::: figure fig:see-six-molecules {fig=f7-09-infrared-of-six-molecules width=1}
Sáu phân tử. Hàng của các dao động được so với hàng của $x$, $y$ và $z$. Cột cuối là số dải hồng ngoại mà bạn dự đoán.
:::

Boron trifluoride đáng được nhìn lại lần nữa. Nó có bốn loại dao động, $\mathrm{A_1'} + \mathrm{A_2''} + 2\mathrm{E'}$. Hàng của $z$ là $\mathrm{A_2''}$, còn hàng của $x$ và $y$ là $\mathrm{E'}$. Vậy ba chỗ có thể hiện ra, còn nhịp thở $\mathrm{A_1'}$ thì không. Ba chỗ ấy nằm ở 691, 1449 và 480 cm⁻¹. Nhịp thở nằm ở 888 cm⁻¹, và ở đó ta dự đoán không có gì trong vùng hồng ngoại (@fig:see-bf3). Muốn nói được điều này, bạn không cần biết gì về boron, chỉ cần biết rằng phân tử phẳng và có ba đỉnh như nhau.

::: figure fig:see-bf3 {fig=f7-09-bf3-one-band-missing width=1}
Boron trifluoride. Có bốn loại dao động, nhưng chỉ ba loại có hàng mà ánh sáng dùng được.
:::

::: figure fig:see-how-many {fig=f7-09-check-how-many-bands width=1}
Cho phần tự kiểm tra: methane, và chloroform, trong đó chlorine thay chỗ ba nguyên tử hydrogen của methane. Mỗi chất có bao nhiêu dải hồng ngoại?
:::

## Được phép không có nghĩa là mạnh {#sec:see-allowed}

Một hàng khớp thì mở được cửa. Bao nhiêu ánh sáng đi qua cửa ấy? Nhìn độ mạnh đo được của các chất khí trong @fig:see-allowed, bạn thấy ngay rằng cái bảng không thể biết điều này.

::: figure fig:see-allowed {fig=f7-09-error-allowed-means-strong width=1}
Độ mạnh của các dải hồng ngoại được phép, đo bằng kilômét trên mol. Mọi dao động ở đây đều có hàng mà ánh sáng dùng được.
:::

::: misconception mis:see-allowed-strong (Được phép nghĩa là mạnh)
**Ý nghĩ ấy:** "Bảng nói rằng dao động này được phép trong vùng hồng ngoại, vậy ta sẽ thấy một dải mạnh."

**Sự thật:** Bảng chỉ nói rằng tích phân không buộc phải bằng 0. Cả ba dao động của nước đều được phép. Độ mạnh đo được của chúng là 62,5 cho dao động uốn, 41,7 cho dao động kéo dãn cao hơn và 2,9 cho dao động kéo dãn thấp hơn [@cccbdbfundamentals2022]. Dao động uốn lấy ánh sáng nhiều hơn dao động kéo dãn thấp hơn trên hai mươi lần. Ở ammonia, dải được phép mạnh nhất và yếu nhất khác nhau 32 lần. Độ lớn từ đâu ra là chuyện của @sec:see-size.

Chúng tôi không biết nghiên cứu nào về lỗi này. Rất dễ mắc nó, vì "bị cấm" và "được phép" nghe như hai chữ cùng một loại. Không phải vậy. "Bị cấm" là một con số, chính là số 0. "Được phép" thì không phải là con số nào cả.

**Một phép thử cho chính bạn.** Có người thay một nguyên tử oxygen của carbon dioxide bằng một nguyên tử oxygen nặng hơn. Bây giờ dao động kéo dãn đối xứng được phép. Bạn có nghĩ sẽ thấy một dải mạnh không?
:::

## Cũng câu ấy cho các màu {#sec:see-colours}

Với mọi ánh sáng, cú đẩy đều như nhau, cả với ánh sáng mà mắt bạn thấy. Chỉ trạng thái đầu và trạng thái cuối là thứ khác. Ánh sáng nhìn thấy và tử ngoại không làm rung các nguyên tử. Nó đưa một electron từ đám mây này sang đám mây khác. Câu của ta không bận tâm chuyện đó. Nó cần hàng của trạng thái đầu, hàng của cú đẩy và hàng của trạng thái cuối.

::: example ex:see-forbidden-colour (Một màu đáng lẽ không có)
*Câu hỏi.* Trong formaldehyde, $\ce{H2CO}$, ánh sáng có thể đưa một electron từ một đám mây ở nguyên tử oxygen, nằm *trong* mặt phẳng của phân tử, đến một đám mây trống ở phía trên và phía dưới mặt phẳng. Việc ấy có được phép không?

*Các hàng.* Phân tử nằm trong mặt phẳng $yz$. Đám mây thứ nhất chỉ theo $y$. Nó có hàng $\mathrm{b_2}$. Đám mây thứ hai chỉ theo $x$ và có hàng $\mathrm{b_1}$. (Với đám mây của một electron, người ta viết chữ thường.)

*Tích của đầu và cuối:* 1; −1; −1; 1 nhân với 1; −1; 1; −1 cho 1; 1; −1; −1. Đó là $\mathrm{A_2}$.

*Cú đẩy.* Trong $\mathrm{C_{2v}}$, các hàng của $x$, $y$ và $z$ là $\mathrm{B_1}$, $\mathrm{B_2}$ và $\mathrm{A_1}$. Trong đó không có $\mathrm{A_2}$. Tích phân bằng 0 với mọi hướng của ánh sáng. Bước này bị cấm.

*So sánh.* Vậy mà dải ấy vẫn có, gần 4 eV trong vùng tử ngoại, nhưng yếu. Sao lại thế được? Phân tử rung. Trong một dao động thuộc hàng $\mathrm{B_1}$ hoặc $\mathrm{B_2}$, có lúc nó còn ít phép hơn, mà $\mathrm{A_2} \times \mathrm{B_1} = \mathrm{B_2}$ là một hàng của cú đẩy. Vậy một dao động có thể cho bước này mượn một ít độ mạnh. Formaldehyde có các dao động $3\mathrm{A_1} + \mathrm{B_1} + 2\mathrm{B_2}$. Ba dao động thuộc hàng toàn số 1 không giúp được, vì $\mathrm{A_2} \times \mathrm{A_1}$ vẫn là $\mathrm{A_2}$. Còn lại ba dao động giúp được. Một phép tính từ các electron cũng thấy như vậy: độ mạnh của dải này đến từ ba trong sáu dao động [@torres2026].

*Ta học được gì?* Phép đếm được làm cho một phân tử lúc nghỉ. Một dải bị cấm mà vẫn có, dù yếu, cho bạn biết rằng phân tử không đứng yên.
:::

Nhiều dung dịch có màu của kim loại nhạt màu cũng vì một lí do loại này. Tập I2 đi tiếp từ đây.

::: check chk:see-infrared
1. Trong @fig:see-how-many, bạn dự đoán bao nhiêu dải cho methane và bao nhiêu dải cho chloroform, $\ce{CHCl3}$? Hãy dùng $\Gamma_\mathrm{vib} = \mathrm{A_1} + \mathrm{E} + 2\mathrm{T_2}$ và $3\mathrm{A_1} + 3\mathrm{E}$. Trong $\mathrm{T_d}$, hàng của $x$, $y$, $z$ là $\mathrm{T_2}$. Trong $\mathrm{C_{3v}}$, các hàng ấy là $\mathrm{A_1}$ và $\mathrm{E}$.
2. Hydrogen chloride và oxygen đều có hai nguyên tử. Chất nào lấy ánh sáng hồng ngoại? Hãy nói một lần bằng moment lưỡng cực và một lần bằng phép nghịch đảo.
3. Dao động $\mathrm{B_2}$ của nước được thúc bởi phần điện trường theo $y$. Ánh sáng có điện trường chỉ theo $x$ có thúc được nó không, nếu phân tử nằm yên?
4. Hãy nêu một phân tử không có moment lưỡng cực lúc nghỉ mà có dải hồng ngoại, và một phân tử không có dải nào.
:::
