---
title: Pascal và cái bước
source: content/A2-structure-determination-by-spectroscopy/08-talking-neighbours/02-pascal-and-the-step.md
source_hash: 5edba903
translator: agent:vi-2026-12
reviewed_by: ""
---

## Thêm một láng giềng {#sec:cpl-one-more}

Bạn đã có cái lược của hai láng giềng. Làm sao có cái lược của ba? Bạn không phải bắt đầu lại từ đầu. Hãy lấy từng vạch đã có, và để láng giềng mới tác động lên nó. Láng giềng mới hoặc lên hoặc xuống, nên mỗi vạch tách làm hai, nửa bước sang trái và nửa bước sang phải.

Hãy làm với 1, 2, 1. Vạch trái cho 1 và 1. Vạch giữa cho 2 và 2, còn vạch phải cho 1 và 1. Chỗ nào có hai vạch gặp nhau thì chiều cao của chúng cộng lại. Bạn được 1, 1 + 2, 2 + 1, 1, tức là 1, 3, 3, 1. Bốn vạch, và đó là nhóm $\ce{CH2}$ của 4-ethylphenol với ba láng giềng của nó.

Vậy mỗi số trong một hàng là tổng của hai số ở phía trên. Đây là tam giác Pascal (@fig:cpl-pascal), mà bạn đã gặp cùng với các đồng xu (@sec:cha-triangle). Nhà hoá học dùng các hàng của nó thường xuyên đến mức mỗi hàng có một cái tên.

::: figure fig:cpl-pascal {fig=a2-08-pascal-rows width=1}
Bảy hàng, từ không láng giềng đến sáu láng giềng. Các cột cao theo các con số, và cột cao nhất của mỗi hàng được vẽ cao bằng nhau. Bên phải là chữ cái và tên của cái lược.
:::

Trong @fig:cpl-coin-builder bạn thêm các láng giềng từng người một. Hãy để ý hai điều: số vạch, và chuyện gì xảy ra với các vạch ngoài cùng.

::: figure fig:cpl-coin-builder {fig=a2-08-coin-builder width=1 interactive=coin-builder}
Cái lược của một nhóm có từ 0 đến 6 láng giềng giống nhau. Mỗi láng giềng mới tách mọi vạch làm hai, và những vạch gặp nhau thì cộng lại. Trang này có bốn trong bảy bước. Tính với bước 7 Hz ở 500 MHz.
:::

::: theorem thm:cpl-n-plus-one (Cái lược của những láng giềng giống nhau) {lean="none: phép đếm mặt ngửa và mặt sấp, được chứng minh bằng lời ở bên dưới"}
Một nhóm có $n$ láng giềng, và tất cả tương tác với nó bằng cùng một bước. Độ chuyển dịch của nó ở xa độ chuyển dịch của họ. Khi ấy tín hiệu của nó có
$$ n + 1 $$ {#eq:cpl-lines}
vạch cách đều nhau. Các chiều cao tỉ lệ với các số
$$ \binom nk = \frac{n!}{k!\,(n-k)!}, \qquad k = 0, 1, \dots, n . $$ {#eq:cpl-heights}
:::

::: derivation der:cpl-n-plus-one (Vì sao cái lược là một hàng của Pascal)
1. *Một phân tử.* Cho $k$ trong $n$ láng giềng của nó lên và $n - k$ xuống. Mỗi láng giềng lên dời tần số đi $+J/2$, và mỗi láng giềng xuống dời đi $-J/2$. Vậy khoảng dời so với chính giữa là
$$ k\,\frac J2 - (n-k)\,\frac J2 = \left(k - \frac n2\right)J . $$
2. *Các chỗ.* Chỉ con số $k$ là đáng kể, chứ không phải *những láng giềng nào* lên. Nó chạy từ 0 đến $n$. Vậy có $n + 1$ chỗ, và từ chỗ này đến chỗ kế tiếp là một bước $J$.
3. *Các chiều cao.* Với mỗi láng giềng, lên và xuống có khả năng như nhau, và các láng giềng không hỏi ý nhau. Vậy tất cả $2^n$ trường hợp thường gặp như nhau. Số trường hợp có $k$ láng giềng lên là số cách chọn $k$ trong $n$, và đó là $\binom nk$.
:::

Hãy đọc lại các điều kiện, vì câu "$n+1$ luôn đúng" là lỗi lớn thứ hai của chương này. Tất cả láng giềng phải có *cùng một bước*. Nếu không, bạn cần một cái cây (@sec:cpl-tree). Và độ chuyển dịch của họ phải ở *xa* độ chuyển dịch của ta. Nếu không, cái lược nghiêng đi, và cuối cùng nó tan rã (@sec:cpl-roof).

## Cái bước có tên {#sec:cpl-step}

::: definition def:cpl-coupling-constant (Hằng số tương tác) {lean="none: tên gọi của một con số đo được"}
**Hằng số tương tác** $J$ giữa hai hạt nhân là bước, tính bằng héc, mà hạt nhân này tách tín hiệu của hạt nhân kia. Nhìn từ hai phía thì đó là cùng một con số, và nó không tuỳ vào nam châm.
:::

Vì sao hai phía có cùng một con số? Tương tác là một phần năng lượng thuộc về *cả cặp*. Cặp có nhiều hơn một chút khi hai spin chỉ cùng chiều, và ít hơn một chút khi chúng ngược chiều. Bạn lật hạt nhân nào trong hai hạt nhân thì cũng trả đúng chừng ấy. Vậy nhóm $\ce{CH2}$ cho nhóm $\ce{CH3}$ thấy bước của mình, và nhóm $\ce{CH3}$ đáp lại bằng chính bước ấy.

Còn vì sao tính bằng héc mà không bằng ppm? Độ chuyển dịch là một *phần* của từ trường, nên nó lớn theo nam châm, và ppm bỏ sự lớn lên ấy đi. Còn bước thì đến từ láng giềng, và láng giềng không mạnh lên. Vậy trên máy nào bước cũng có cùng số héc. Tính bằng ppm, nó co lại khi nam châm mạnh lên (@fig:cpl-hertz-stay).

::: figure fig:cpl-hertz-stay {fig=a2-08-hertz-stay width=1}
Một vạch bốn và một vạch ba trên hai máy. Tính bằng ppm, các cái lược rộng ở 60 MHz và hẹp ở 500 MHz. Dưới mỗi cái lược là bước của nó tính bằng héc, và bước ấy không đổi. Tính từ các độ chuyển dịch của bản ghi 681 với bước 7,5 Hz.
:::

Điều này cho bạn một phép thử. Hai vạch đứng gần nhau, và bạn không biết đó là một vạch đôi hay hai tín hiệu của hai nhóm. Hãy đo trên một nam châm thứ hai. Nếu khoảng cách giữ nguyên tính bằng héc, đó là một cái lược. Nếu nó giữ nguyên tính bằng ppm, đó là hai tín hiệu.

::: example ex:cpl-ethyl (Nhóm ethyl của 4-ethylphenol)
*Các vạch, ở 500 MHz.* Nhóm $\ce{CH3}$: 1,083; 1,067 và 1,052 ppm. Nhóm $\ce{CH2}$: 2,421; 2,406; 2,391 và 2,376 ppm [@bmrb2026].

*Từ ppm ra héc.* Một ppm là 500 Hz. Các khoảng cách của nhóm $\ce{CH3}$ là $0{,}016 \times 500 = 8{,}0$ Hz và $0{,}015 \times 500 = 7{,}5$ Hz. Các khoảng cách của nhóm $\ce{CH2}$ là 7,5 Hz, ba lần.

*8,0 có phải là một bước khác 7,5 không?* Không. Hãy nhìn danh sách. Nó có ba chữ số thập phân, và chữ số cuối ứng với $0{,}001 \times 500 = 0{,}5$ Hz. Mỗi chỗ đã được làm tròn đến 0,25 Hz, nên khoảng cách giữa hai chỗ có thể sai đến 0,5 Hz. Một danh sách như vậy đi theo từng nấc 0,5 Hz, và nó không phân biệt được 7,5 với 8,0.

*Một cách tốt hơn.* Lấy vạch đầu và vạch cuối của cái lược rồi chia cho số khoảng cách. Với vạch ba, đó là $(1{,}083 - 1{,}052) \times 500/2 = 7{,}75$ Hz, bây giờ sai nhiều nhất 0,25 Hz. Với vạch bốn, đó là $(2{,}421 - 2{,}376) \times 500/3 = 7{,}5$ Hz. Hai số khớp nhau trong phạm vi làm tròn.

*Ta viết gì.* 2,40 (q, 7,5 Hz, 2H) và 1,07 (t, 7,5 Hz, 3H). *Ta nói gì.* Điều này khớp với một nhóm ethyl, $\ce{CH3-CH2-}$, mà $\ce{CH2}$ của nó không có hydrogen nào khác ở nhà bên cạnh.
:::

::: figure fig:cpl-ethyl-measured {fig=a2-08-ethyl-measured width=1}
Hai cái lược của ví dụ, với các khoảng cách tính bằng héc. Bên cạnh mỗi cái lược là hàng của Pascal. Số đo: bản ghi 681 của BMRB, do Francisca Jofre, Mark Anderson, John Markley và Ravi Rapolu làm, 500 MHz, trong benzene có hydrogen nặng [@bmrb2026]; chúng tôi cắt lấy hai đoạn.
:::

Hãy nhìn kĩ các chiều cao trong @fig:cpl-ethyl-measured. Hai vạch trong của vạch bốn là 0,97 và 1, hai vạch ngoài là 0,33 và 0,35. Quy tắc nói một phần ba. Tốt.

## Tìm bạn cặp {#sec:cpl-partners}

Bây giờ bạn có thể dùng cái com-pa ở đầu chương cho cả một tờ phổ. Mỗi cái lược có một bước. Hai cái lược *không* có bước nào chung thì không phải là bạn cặp, và bạn được gạch bỏ cặp ấy. Hai cái lược có *cùng* bước thì có thể là bạn cặp (@fig:cpl-same-step).

::: figure fig:cpl-same-step {fig=a2-08-same-step-two-sides width=1}
Bạn cặp có cùng một bước. Hai cặp trò chuyện, một cặp với 7,1 Hz và một cặp với 6,2 Hz. Vạch đơn không trò chuyện với ai. Tự đặt cho trang này.
:::

Vì sao chỉ là "có thể"? Vì bước của phần lớn các nhóm $\ce{CH3-CH2}$ nằm gần 7 Hz. Phân tử có hai nhóm ethyl cho hai cặp có bước gần như nhau, và com-pa không biết ai thuộc về ai. Một manh mối thứ hai giúp được: các con số phải khớp theo cả hai chiều. Nếu A là vạch bốn có hai hydrogen, thì bạn cặp của nó có *ba* hydrogen, và bạn cặp ấy phải là vạch ba, vì A có *hai*. Vậy mỗi phía báo trước phía kia.

::: law law:cpl-two-way (Phép thử hai bạn cặp) {evidence=lab:cpl-measure-j lean="none: quy tắc để đọc một phép đo"}
Hai tín hiệu chỉ có thể là bạn cặp nếu cả hai cho cùng một bước, trong phạm vi sai số của danh sách. Số vạch của tín hiệu này phải khớp với số hydrogen của tín hiệu kia, và ngược lại.
:::

Còn một manh mối thứ ba, dễ bị bỏ sót. Cái lược của hai bạn cặp nghiêng một chút về phía nhau. Trong hai vạch đáng lẽ cao bằng nhau, vạch ở phía bạn cặp cao hơn một chút. @sec:cpl-roof nêu lí do.

::: check chk:cpl-partners
@fig:cpl-check-partners có năm tín hiệu, từ A đến E, với bước và diện tích của chúng.

1. Ai trò chuyện với ai?
2. Tín hiệu nào không có láng giềng?
3. Từ các cái lược, không dùng độ chuyển dịch, bạn có nói được hai mảnh nối với nhau thế nào không?
:::

::: figure fig:cpl-check-partners {fig=a2-08-check-partners width=1}
Cho bài tự kiểm tra. Năm tín hiệu của một phân tử ở 500 MHz. Tự đặt cho trang này.
:::

## Bảy vạch, mà bạn thấy ba {#sec:cpl-septet}

Bạn đã dự đoán gì cho propan-2-ol? Hydrogen trên carbon ở giữa có hai nhóm $\ce{CH3}$ ở nhà bên cạnh. Đó là sáu láng giềng, và cả sáu giống nhau. Vậy $n = 6$, và có *bảy* vạch: một vạch bảy.

::: example ex:cpl-septet (Các vạch ngoài cao bao nhiêu?)
*Hàng của sáu.* 1 : 6 : 15 : 20 : 15 : 6 : 1. Tổng là $2^6 = 64$.

*Các phần.* Mỗi vạch ngoài cùng có $1/64 = 1{,}6\,\%$ diện tích, và vạch giữa có $20/64 = 31\,\%$. So với vạch giữa, vạch ngoài cùng cao $1/20 = 5\,\%$.

*Trên màn hình điều đó nghĩa là gì?* Tín hiệu thuộc về một hydrogen duy nhất, và bảy vạch chia nhau diện tích của nó. Vạch ngoài cùng được chưa đến hai phần trăm. Một chút nhiễu là đủ che nó đi. Khi ấy bạn đếm được năm.
:::

Đây không phải là mối nguy bịa ra. Chất carvacrol có đúng mảnh ấy trong phân tử, một hydrogen giữa hai nhóm $\ce{CH3}$. Trong danh sách của bản ghi 1154 của BMRB, tín hiệu của nó có *ba* vạch: 2,830; 2,816 và 2,803 ppm. "Vạch ba," bạn nói, "vậy là hai láng giềng." Đường cong đo được của chính bản ghi ấy kể chuyện khác (@fig:cpl-septet-hidden). Cả bảy vạch đều ở đó. Chương trình làm ra danh sách chỉ lấy những vạch cao nhất.

::: figure fig:cpl-septet-hidden {fig=a2-08-septet-hidden width=1}
Phía trên là ba vạch của danh sách. Phía dưới là đường cong đo được của cùng bản ghi, và bên dưới nó là hàng của Pascal cho sáu láng giềng. Số đo: bản ghi 1154 của BMRB, do Nesterova, Clos, Stancic, Anderson và Markley làm, 500 MHz, trong CDCl₃ [@bmrb2026]; chúng tôi cắt lấy một đoạn.
:::

Không có đường cong thì làm sao bạn biết được? Nhờ bạn cặp. Hai nhóm $\ce{CH3}$ cho một vạch đôi ở 1,21 ppm với sáu hydrogen và bước 6,9 Hz. Sáu hydrogen có bước này phải tách bạn cặp của chúng làm bảy. Và nhờ các chiều cao: vạch ba có 1, 2, 1, còn ba vạch của danh sách có 0,75; 1 và 0,79. Khi các vạch trong của một cái lược cao gần bằng nhau, hãy tìm thêm vạch ở phía ngoài.
