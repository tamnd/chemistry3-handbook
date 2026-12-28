---
title: Cầu thang từ E đến G
source: content/Q2-computational-chemistry/06-from-one-molecule-to-a-mole/01-from-e-to-g.md
source_hash: "118fc300"
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn có một năng lượng với năm chữ số thập phân, lấy ở cuối một cuộc tìm kiếm. Nó thuộc về *một* phân tử có mọi hạt nhân đứng yên, ở đáy một thung lũng. Không có phân tử nào như thế. Trong bình của bạn có chừng $10^{23}$ phân tử, ở 298 K, và phân tử nào cũng dao động, quay và bay. Từ một phân tử kia, làm sao bạn đến được với chừng ấy phân tử?

## Một con số cho một phân tử đứng yên {#sec:ens-one-number}

Chương 4 kết thúc với $E$ ở một cực tiểu. Nhà hoá học hiếm khi hỏi con số ấy. Họ hỏi bao nhiêu nhiệt toả ra, và đó là $\Delta H$. Họ hỏi vế nào của phản ứng thắng, và đó là $\Delta G$. Giữa $E$ và $G$ có bốn bậc, và một chương trình leo hết bốn bậc khi bạn yêu cầu "frequencies" hoặc "thermochemistry". Nó in mỗi bậc trên một dòng riêng. Gọi được tên các dòng thì bạn kiểm tra được chúng.

::: figure fig:ens-staircase-from-e-to-g {fig=q2-06-staircase-from-e-to-g width=1}
Các bậc từ $E$ đến $G$ cho một mol hơi nước, vẽ đúng tỉ lệ. Các con số lấy từ những dải và hằng số quay đo được [@cccbdb2022]. Số không của trục là đáy thung lũng.
:::

::: remark rem:ens-to-come (Những con số còn sẽ đến)
Chúng tôi định leo cầu thang này với những phân tử do chính chúng tôi tính. Các lần chạy của chúng tôi chưa xong. Đó là bốn chất khí của @sec:ens-four-gases với ba phương pháp và hai bộ hàm, và một nhóm thứ hai, trong đó có acetone, butane và một cặp phân tử nước. Vì thế ở đây bạn không thấy năng lượng nào, cấu trúc nào hay sóng nào đến từ một lần chạy của chúng tôi.

Những chỗ sau đây còn để trống. Ở @sec:ens-two-staircases, một $\Delta E$ tính ra sẽ đứng cạnh mỗi $\Delta H$, và một cặp phân tử nước sẽ là trường hợp thứ ba. Ở @sec:ens-two-gaps, các sóng của những phương pháp sẽ đứng cạnh các sóng đo được. @sec:ens-misfit sẽ cho thấy hằng số của mỗi phương pháp cách bảng số bao xa. Ở @sec:ens-soft, acetone sẽ cho thấy cái nhiễu của một chỗ dừng lỏng lẻo, và butane sẽ có hàng của nó ở đó. Từ giờ đến lúc ấy, chúng tôi không đặt gì vào những chỗ này.

Những con số mà bạn thấy thì có hai loại. Hoặc người khác đã đo chúng, và nguồn đứng ngay bên cạnh. Hoặc chúng là những phép cộng của chương này, làm từ chính những con số đo được ấy.
:::

## Bốn bậc {#sec:ens-four-steps}

::: law law:ens-staircase (Từ năng lượng của một phân tử đến năng lượng Gibbs của một mol) {lean="none: một tổng gồm những phần mà P3 và P6 đã định nghĩa; việc một mol khí loãng cư xử như vậy là do đo mà biết"}
Với một mol khí loãng ở nhiệt độ $T$ và áp suất $p$,
$$ G(T) = E + E_\mathrm{zp} + [H(T) - H(0)] - TS(T). $$ {#eq:ens-staircase}
Ở đây $E_\mathrm{zp}$ là năng lượng mà các hạt nhân vẫn giữ ở 0 K, $H(T) - H(0)$ là nhiệt mà chất khí nhận vào trên đường đến $T$ ở áp suất không đổi, và $S(T)$ là entropy của nó. Tổng của hai số hạng đầu là $E_0$, và tổng của ba số hạng đầu là $H(T)$.
:::

*Bậc một: năng lượng điểm không.* Một cái lò xo không bao giờ nghỉ. Mức thấp nhất của nó nằm cao hơn đáy nửa bậc, nên một phân tử giữ $\tfrac12 hc\sum\tilde\nu_i$ ngay cả ở 0 K (@sec:nmd-count nói có bao nhiêu sóng). Bậc này chỉ cần các sóng.

*Bậc hai: nhiệt.* Từ 0 K đến $T$, các phân tử nhận năng lượng. Mỗi hướng bay và mỗi trục quay nhận $\tfrac12RT$, còn mỗi lò xo nhận phần mà các mức của nó cho phép. Bậc này cần các sóng và nhiệt độ.

*Bậc ba: cú đẩy.* Một chất khí ở áp suất không đổi đẩy không khí ra. Với một mol khí loãng, $pV = RT$, tức là 2,48 kJ/mol ở 298,15 K. Nhiều chương trình lặng lẽ cộng nó vào bậc hai, và khi đó bạn thấy một dòng thay vì hai.

*Bậc bốn: entropy.* $-TS$ đi xuống, và đi xuống rất xa. Bậc này cần tất cả những gì chương trình có: khối lượng, hình dạng, các sóng, nhiệt độ và áp suất. Đây là bậc lớn nhất với mọi chất khí nhỏ, và cũng là bậc mà các sai số trú ngụ.

::: example ex:ens-zero-point (Hai sóng ở 0 K)
Một đơn vị số sóng đáng giá $\qty{0.011963}{kJ/mol}$, và năng lượng điểm không có một nửa của nó.

*Một dao động kéo giãn ở 3000 cm⁻¹:* $\tfrac12\times0{,}011963\times3000 = \qty{17.9}{kJ/mol}$.

*Một dao động xoắn ở 100 cm⁻¹:* $\tfrac12\times0{,}011963\times100 = \qty{0.6}{kJ/mol}$.

*Nhìn lại.* Một phản ứng cắt đứt một liên kết với hydrogen thì mất đi một dao động kéo giãn, và riêng dao động ấy dời $\Delta E_0$ chừng 18 kJ/mol. Các sóng cứng cai quản bậc một. Ở bậc bốn thì ngược lại: ở đó, các sóng mềm cai quản.
:::

## Hai cầu thang {#sec:ens-two-staircases}

Với một phản ứng, ta lấy cầu thang của các sản phẩm trừ đi cầu thang của các chất phản ứng. Phần nào hai vế cùng có thì triệt tiêu. Phần còn lại nhiều hay ít tuỳ vào một điều hơn mọi điều khác: số phân tử có thay đổi không?

::: figure fig:ens-same-staircase-two {fig=q2-06-same-staircase-two-reactions width=1}
Nhiệt, entropy và năng lượng Gibbs của hai phản ứng ở 298,15 K và 1 bar, từ nhiệt đo được và các bảng entropy [@cox1989]. Bên trái, số phân tử giữ nguyên. Bên phải, bốn phân tử thành hai. Chỗ dành cho một $\Delta E$ tính ra còn để trống (@rem:ens-to-come).
:::

Phản ứng thứ nhất là $\ce{CO + H2O -> CO2 + H2}$. Hai phân tử đi vào và hai phân tử đi ra. Nhiệt của nó là $-41{,}2$ kJ/mol, và entropy lấy lại 12,5 trong số ấy. Phản ứng thứ hai tạo ra ammonia, $\ce{N2 + 3 H2 -> 2 NH3}$. Nhiệt của nó lớn hơn gấp đôi, $-91{,}9$ kJ/mol. Nhưng bốn phân tử thành hai, và entropy lấy lại 59,1. Rốt cuộc, hai phản ứng có $\Delta G$ gần như nhau, $-28{,}6$ và $-32{,}8$ kJ/mol. Chỉ nhìn vào nhiệt thì bạn sẽ không đoán ra điều này.

Ở đây, cả hai phản ứng bắt đầu bằng một $\Delta H$ chứ không bằng một $\Delta E$. Điều đó có lí do. Không phân tử nào nằm yên ở đáy thung lũng của mình, nên không ai đo được $\Delta E$. Nó chỉ có trong một phép tính. Năng lượng điểm không và nhiệt đứng giữa hai đại lượng ấy.

Mỗi phân tử bay tự do có chừng 150 J/(mol K) nhờ chuyển động bay, và có thể thêm đến 40 nữa nhờ chuyển động quay. Ở nhiệt độ phòng, đó là khoảng 50 kJ/mol trong $TS$. Khi hai phân tử thành một, một nửa của phần ấy mất đi. Vì thế $\Delta G$ nằm cao hơn $\Delta E$ hàng chục kJ/mol, dù dùng phương pháp nào. *Một cặp có thể gắn với nhau trong $E$ mà rời nhau trong $G$.* Nhà hoá học nào đem $\Delta E$ so với một hằng số đo được là đã quên mất bậc lớn nhất.

::: misconception mis:ens-e-is-g (Năng lượng âm nghĩa là phản ứng xảy ra)
**Ý nghĩ.** $\Delta E$ từ chương trình là số âm, nên các sản phẩm thắng.

**Vì sao nghe có lí.** Nước chảy xuống dốc, và thung lũng của các sản phẩm sâu hơn. Với một phản ứng có số phân tử bằng nhau ở hai vế, hai dấu thường giống nhau.

**Sai ở đâu.** $\Delta E$ so hai cái đáy thung lũng. Một cái bình còn so cả số cách nữa. Khi hai phân tử thành một, entropy lấy đi hàng chục kJ/mol, và một thung lũng nông không trả nổi món ấy. Chúng tôi không tìm thấy nghiên cứu nào về người học với các năng lượng tính ra. Tập P3 có những điều đã biết về chính năng lượng Gibbs. @sec:ens-two-staircases đặt hai trường hợp cạnh nhau.

**Một phép thử.** Hãy lấy phản ứng tạo ammonia. Giữ cố định $\Delta H = \qty{-91.9}{kJ/mol}$ và $\Delta S = \qty{-198}{J/(mol K)}$. Hãy nói dấu của $\Delta G$ ở 298 K và ở 1000 K. ($-91{,}9 + 59{,}1$ là số âm, còn $-91{,}9 + 198$ thì không.)
:::

## Các công thức đúng ở đâu {#sec:ens-where-it-holds}

::: law law:ens-minimum-only (Chỉ ở một chỗ không có độ dốc) {lean="none: một điều kiện để dùng các công thức, và một quy tắc cho báo cáo"}
Các bậc đúng với một cấu trúc mà ở đó độ dốc của năng lượng bằng không, tính bằng cùng một phương pháp với các sóng. Ở một cực tiểu, tất cả $3N-6$ sóng đều thực, hoặc $3N-5$ với một hàng nguyên tử thẳng. Một sóng ảo không phải là lò xo: nó không có mức nào, và chương trình bỏ nó ra khỏi mọi tổng. Nếu có một sóng như vậy, báo cáo phải nói ra.
:::

Một con đèo có một sóng ảo, và ở đó thì phải bỏ sóng ấy ra; Chương 5 dùng điều này. Còn trong một cấu trúc mà bạn muốn là cực tiểu, một sóng ảo là một lời nhắn. Bạn đang đứng trên đồi theo một hướng, và cái $G$ mà chương trình in ra không thuộc về chất nào cả.

Quy tắc có một nửa thứ hai hay bị vi phạm: *cùng một phương pháp cho cuộc tìm kiếm và cho các sóng*. Cấu trúc của phương pháp này không phải là cực tiểu của phương pháp khác. Ở đó độ dốc không bằng không, và các "sóng" là độ cong ở sườn một thung lũng. Một *năng lượng* tốt hơn tại cùng chỗ ấy thì không sao, và nhiều bài báo làm vậy. Chương 2 nói họ viết điều đó ra sao.

::: figure fig:ens-check-name-the-step {fig=q2-06-check-name-the-step width=1}
Năm con số của methane, từ các dải và hằng số quay đo được [@cccbdb2022], dành cho câu hỏi thứ nhất. Bốn con số là các bậc của cầu thang, và một con số là chỗ nó kết thúc.
:::

::: check chk:the-staircase
1. @fig:ens-check-name-the-step có năm con số của một chất khí. Con số nào là bậc nào, và con số nào là chỗ kết thúc?
2. Một chương trình in ra "thermal correction to $H$". Những bậc nào trong bốn bậc nằm trong đó?
3. Với $\ce{H2 + I2 <=> 2 HI}$ trong pha khí, $\Delta G - \Delta E$ là vài kJ/mol hay chừng năm mươi? Không có máy tính thì làm sao bạn biết?
:::
