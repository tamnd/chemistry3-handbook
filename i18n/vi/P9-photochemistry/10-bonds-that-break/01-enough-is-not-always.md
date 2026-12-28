---
title: Đủ chưa phải là luôn luôn
source: content/P9-photochemistry/10-bonds-that-break/01-enough-is-not-always.md
source_hash: c4d4455e
translator: agent:vi-2026-12
reviewed_by: ""
---

Kéo một nhóm methyl (metyl) ra khỏi acetone thì tốn bao nhiêu? Không ai phải kéo cả. Nhiệt tạo thành của phân tử và của hai mảnh đều đã đo được, và cái giá là hiệu của chúng.

## Photon như một tấm vé {#sec:ktn-ticket}

$$\ce{CH3COCH3 -> CH3 + CH3CO}$$

Gốc methyl có nhiệt tạo thành 147 kJ/mol, gốc acetyl −12, và acetone −217 [@nistpieces2026]. Vậy liên kết tốn

$$ 147 + (-12) - (-217) = 352\ \mathrm{kJ/mol}, $$

với độ không đảm bảo khoảng 3. Chia 119 627 cho con số này: ánh sáng 340 nm mang đến đúng chừng ấy. Các sóng ngắn hơn mang đến nhiều hơn.

::: figure fig:ktn-photons-bonds {fig=p9-10-photons-against-bonds width=1}
Bên trái là năng lượng của một mol photon, bên phải là giá của các liên kết, trên cùng một trục. Liên kết của acetone được tính trong bài [@nistpieces2026], Cl-Cl lấy từ [@cox1989], còn C-C và C-H là các giá trị trung bình [@wagman1968].
:::

::: law law:ktn-energy-is-a-ticket (Năng lượng là một tấm vé) {lean="none: một bảng cân đối năng lượng với các nhiệt đo được, và một giới hạn suy ra từ đó"}
Một photon chỉ có thể làm đứt một liên kết nếu năng lượng của nó, cộng với năng lượng mà phân tử ấm đã có sẵn, ít nhất lớn bằng năng lượng của liên kết:
$$ E_\mathrm{ph} + E_\text{ấm} \ge D . $$ {#eq:ktn-ticket}
Điều kiện này là *cần*. Nó chưa *đủ*.
:::

Tấm vé cho bạn vào nhà ga. Nó không đưa bạn lên tàu. Trước hết phân tử phải nhận photon, và bạn đã gặp những chất dẻo trong suốt từ chối nó (@sec:mea-paying-is-not-enough). Lần này ta xem một phân tử có nhận. Khi ấy điều gì xảy ra?

::: example ex:ktn-tickets (Bốn tấm vé cho một liên kết)
*Câu hỏi.* Ánh sáng 280, 302, 320 và 327,5 nm đi vào hơi acetone. Còn lại bao nhiêu năng lượng sau khi đã trả cho liên kết 352 kJ/mol? Và liên kết mở ra thường xuyên đến đâu?

*Giá của các photon.* $119\,627/280 = 427$. Cũng theo cách ấy, 302 nm cho 396, 320 nm cho 374 và 327,5 nm cho 365 kJ/mol.

*Phần còn lại.* Bớt đi 352: 75, 44, 22 và 13 kJ/mol. Cả bốn photon đều có đủ.

*Điều người ta đo được.* Hiệu suất của gốc acetyl nguyên vẹn khi không có khí nào khác, từ kho dữ liệu mở của các chương trước [@link2025]: 1,07 ở 302 nm; 0,11 ở 320 nm và 0,05 ở 327,5 nm.

*Nhìn lại.* Năng lượng của ba photon sau cùng khác nhau 8 phần trăm. Hiệu suất khác nhau 22 lần.
:::

Như mọi khi, vẫn có hàng chữ nhỏ. Các hiệu suất này nằm trên một thang mà ở đó ánh sáng 248 nm cho 0,37, và các phòng thí nghiệm khác có những thang khác (@sec:qyd-shape-and-height). Một hiệu suất 1,07 không thể đúng. Nhưng *hệ số* 22 thì như nhau trên mọi thang, và ở đây ta chỉ cần có thế.

::: figure fig:ktn-enough {fig=p9-10-enough-is-not-always width=1}
Trên: phần còn lại của photon sau khi đã trả cho liên kết của acetone. Dưới: số gốc acetyl tìm thấy cho mỗi photon, trên thang 0,37 [@link2025]. Ở 280 nm không có hiệu suất nào, vì kho dữ liệu của chúng tôi không có điểm ở đó.
:::

Bây giờ bạn biết câu trả lời cho phần dự đoán. Với ánh sáng 320 nm, khoảng một phần mười số photon làm liên kết mở ra (0,11; 0,13 hoặc 0,16 trên ba thang), dù photon nào trong số đó cũng có đủ.

## Vì sao phần kia không đứt? {#sec:ktn-why-not}

Hãy nghĩ về năng lượng trong phân tử. Nó đi vào dưới dạng một cú nhảy của một electron. Chẳng mấy chốc nó trải ra trên nhiều kiểu rung và xoắn của mười nguyên tử. Để mở một liên kết, phải có đủ năng lượng tụ lại ở *chính* liên kết ấy. Khi còn dư 44 kJ/mol, việc này xảy ra nhanh. Khi chỉ còn dư 13, nó cần may mắn, mà may mắn cần thời gian. Bạn đã biết ý này từ P4, nơi một phân tử khí có nhiều năng lượng rã ra sớm hơn một phân tử có ít (@law:alo-lindemann).

Và phân tử không có nhiều thời gian. Trong lúc nó chờ, các lối khác vẫn mở. Nó có thể phát ra ánh sáng. Nó có thể đổi spin. Nó có thể trượt về trạng thái cơ bản, với năng lượng thành sự rung lắc và không có gì đứt. Mỗi lối có một tốc độ. Gọi tốc độ của việc đứt là $k_\mathrm{r}$, và cộng các tốc độ khác lại thành $k_\text{khác}$. Khi đó phần các phân tử bị đứt là

$$ \Phi = \frac{k_\mathrm{r}}{k_\mathrm{r} + k_\text{khác}} . $$ {#eq:ktn-share}

Vậy hiệu suất là kết quả của một *cuộc đua*. Năng lượng quyết định một trong những người chạy nhanh đến đâu. Khi bạn thấy một hiệu suất giảm từ 1 xuống 0,05, bạn không thấy năng lượng cạn đi. Bạn thấy một người chạy chậm lại, trong khi những người khác vẫn chạy như trước.

Vậy nó có dừng ở một mép sắc, ở 340 nm, không? Không. Một phân tử ở nhiệt độ phòng không trống rỗng. Nó rung và quay, và nó có thể góp thêm vài kilôjun của mình. Trong bài thực hành của chương này, bạn sẽ tìm cái mép ấy trong mười một hiệu suất đo được.

## Một chất khí biết làm dịu {#sec:ktn-gas-calms}

Người ta có thể quấy cuộc đua từ bên ngoài. Hãy cho helium (heli) vào bình. Một nguyên tử helium không có gì để cho và không có gì để đứt. Nhưng mỗi lần va vào một phân tử kích thích, nó có thể mang đi một ít năng lượng dưới dạng chuyển động.

::: figure fig:ktn-calm {fig=p9-10-a-gas-that-calms width=1 interactive=a-gas-that-calms}
Một phân tử acetone kích thích giữa các nguyên tử helium, trong bốn bước. Mỗi va chạm lấy đi một phần năng lượng dư. Khi còn lại quá ít, phân tử giữ nguyên vẹn, và nó dừng lại với năng lượng của photon đã tản ra thành nhiệt. Các thanh là hình vẽ phác. Trên trang web, bạn đi từ va chạm này đến va chạm khác.
:::

Khi có helium, các lối khác có thêm một tốc độ nữa, $k_\text{va}$ nhân với nồng độ của khí. Lật ngược @eq:ktn-share, và chất khí nằm trong một đường thẳng:

$$ \frac{1}{\Phi} = \frac{1}{\Phi_0}\,\bigl(1 + K\,[\ce{He}]\bigr). $$ {#eq:ktn-gas-line}

Ở đây $\Phi_0$ là hiệu suất khi không có khí, và $K$ cho biết khí làm dịu tốt đến đâu. Đó là đường thẳng mà bạn đã biết từ đối tác dập tắt sự phát sáng (@sec:glw-partner). Ở đây thứ được dập tắt là một *phản ứng*.

Định luật đơn giản hơn phân tử. Ở trên 300 nm, các điểm đo được cong một chút, và với 325 nm chúng cong nhiều. Những người đo chúng coi đó là dấu hiệu cho thấy acetone có thể đứt từ hai trạng thái kích thích [@blitz2006]. Một bài tập của chương này xem xét điều đó (@exr:ktn-lines-that-bend).

::: example ex:ktn-gas-calms (Bao nhiêu khí thì còn một nửa?)
*Câu hỏi.* Với ánh sáng 302 nm, các điểm đo được cho $K = 142 \pm 10$ L/mol [@link2025]. Bao nhiêu helium làm hiệu suất còn một nửa ở 295 K?

*Tính.* Hiệu suất còn một nửa khi $K[\ce{He}] = 1$. Vậy $[\ce{He}] = 1/142 = 0{,}00704$ mol/L, tức 7,0 mmol/L. Tính ra áp suất, đó là $p = [\ce{He}]\,RT = 0{,}00704 \times 0{,}08314 \times 295 = 0{,}17$ bar.

*Kiểm tra.* Không khí quanh bạn có khoảng 40 mmol/L phân tử. Một phần sáu chừng ấy không phải là khí đặc.

*Còn với những tấm vé yếu hơn?* Trong các điểm cho 325 nm, hiệu suất ở khoảng 0,01 bar đã chỉ còn một nửa hiệu suất ở điểm đo đầu tiên. Phân tử còn dư ít thì chờ lâu, và kẻ chờ lâu thì bị va phải.
:::

Vậy một hiệu suất cho phân tử trong chất khí cần thêm một từ nữa: *trong bao nhiêu khí, và khí nào?* Trên cao trong không khí, khí loãng, và ở đó acetone dễ đứt hơn. Vì vậy người ta mới đo tất cả những điều này.

::: check chk:ktn-enough
1. Trong @fig:ktn-check-enough, photon nào trong bốn photon có thể làm đứt liên kết của phân tử mình? Trường hợp nào thì ngay cả một phân tử ấm cũng không thể?
2. "Hiệu suất ở 327,5 nm nhỏ vì photon có quá ít năng lượng." Trong câu này, điều gì sai và điều gì đúng?
3. Một liên kết mở ra với tốc độ $2 \times 10^{8}$ trong một giây, và mọi lối khác cộng lại có $6 \times 10^{8}$. Hiệu suất là bao nhiêu? Nó là bao nhiêu khi một chất khí thêm vào $8 \times 10^{8}$ nữa?
4. Có người tìm được hiệu suất 0,9 cho một photon mang đến *ít hơn* giá của liên kết 30 kJ/mol. Hãy kể hai điều bạn sẽ kiểm tra.
:::

::: figure fig:ktn-check-enough {fig=p9-10-check-has-it-enough width=1}
Cho câu hỏi 1. Bốn phân tử tự nghĩ ra với liên kết yếu nhất của chúng, và bốn photon. RT là 2,5 kJ/mol.
:::
