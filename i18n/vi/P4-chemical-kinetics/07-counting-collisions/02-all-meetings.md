---
title: Mọi cuộc gặp
source: content/P4-chemical-kinetics/07-counting-collisions/02-all-meetings.md
source_hash: 4db2d413
translator: agent:vi-2026-12
reviewed_by: ""
---

Trong định luật tốc độ có các nồng độ, và nó tính cho cả bình. Vậy bạn cần mọi cuộc gặp trong một thể tích, chứ không phải các cuộc gặp của một phân tử. Bước này ngắn, và nó chứa lí do của một định luật mà bạn đã dùng từ P2: vì sao tốc độ của một giai đoạn có hai hạt lại tỉ lệ với *cả hai* nồng độ?

## Đếm các cặp {#sec:hit-pairs}

Hãy bỏ bốn phân tử khí 1 và ba phân tử khí 2 vào một cái hộp. Một cuộc gặp cần mỗi loại một phân tử. Có bao nhiêu cặp khác nhau? Mỗi phân tử trong bốn phân tử có thể gặp từng phân tử trong ba phân tử kia, vậy có mười hai cặp. Thêm phân tử thứ tư của khí 2 thì có mười sáu.

::: figure fig:hit-square {fig=p4-07-square-of-pairs width=0.85}
Bốn phân tử khí 1 và ba phân tử khí 2. Mỗi ô của bảng là một cặp có thể có. Nếu bạn gấp đôi một khí thì bảng lớn gấp đôi. Nếu bạn gấp đôi cả hai thì số ô nhiều gấp bốn.
:::

Đó là tất cả những gì đứng sau $r = k[\ce{A}][\ce{B}]$ khi A gặp B trong một giai đoạn. Tốc độ đi theo số cặp, và số cặp là một tích.

::: law law:hit-all (Mọi cuộc gặp trong một thể tích) {lean="none: một phép đếm các cặp trong mô hình các quả cầu cứng"}
Thể tích $V$ chứa $N_1$ phân tử khí 1 và $N_2$ phân tử khí 2, với tiết diện $\sigma$ giữa chúng. Trong mỗi đơn vị thể tích, hai khí có
$$ Z_{12} = \sigma\,\bar v_\mathrm{r}\,\frac{N_1}{V}\,\frac{N_2}{V} $$ {#eq:hit-all-unlike}
cuộc gặp với nhau trong một giây, trong đó $\bar v_\mathrm{r}$ là tốc độ tương đối trung bình của @eq:hit-relative-speed. Trong một chất khí chỉ có một loại phân tử thì có
$$ Z_{11} = \tfrac12\,\sqrt2\,\sigma\,\bar v\left(\frac{N}{V}\right)^2. $$ {#eq:hit-all-like}
:::

Cả hai dòng đều từ cái ống mà ra. Trong một giây, một phân tử khí 1 gặp $\sigma\bar v_\mathrm{r}N_2/V$ phân tử khí 2. Hãy nhân với số phân tử khí 1 trong một đơn vị thể tích. Trong một chất khí chỉ có một loại, làm như thế thì bạn đếm mỗi cuộc gặp hai lần, mỗi bên một lần. Thừa số $\tfrac12$ từ đó mà ra. Có một điều nhỏ nên biết: nếu mỗi cuộc gặp của hai phân tử giống nhau dùng hết *cả hai* thì một cuộc gặp lấy đi hai phân tử, và $\tfrac12$ lại biến mất.

::: example ex:hit-one-ml (Mọi cuộc gặp trong một cái đê khâu)
Trong một mililít nitơ, ở 25 °C và $\const[4]{p_std}$, mỗi giây có bao nhiêu cuộc gặp?

Một phân tử có $7{,}1 \times 10^9$ cuộc gặp (@ex:hit-one-molecule), và trong $\qty{1}{mL}$ có $2{,}46 \times 10^{19}$ phân tử. Vậy
$$ Z_{11} = \tfrac12 \times \qty{7.1}{} \times 10^{9}\ \mathrm{s}^{-1} \times \qty{2.46}{} \times 10^{19}\ \mathrm{mL}^{-1} = \qty{8.7}{} \times 10^{28}\ \mathrm{mL}^{-1}\,\mathrm{s}^{-1}. $$
Đây là con số đầu tiên của @fig:hit-opening. Nếu mỗi giây bạn đếm được một tỉ cuộc gặp, bạn sẽ phải đếm trong một thời gian dài gấp 200 lần tuổi của vũ trụ, và như thế mới xong một giây của không khí.
:::

::: figure fig:hit-dial {fig=p4-07-all-meetings-dial width=0.85}
Mọi cuộc gặp trong một mililít nitơ ở 25 °C theo áp suất. Cả hai trục đi theo luỹ thừa của mười. Áp suất còn một phần mười thì số cuộc gặp còn một phần trăm.
:::

Ở một phần triệu của áp suất ấy, mỗi mililít vẫn còn $10^{17}$ cuộc gặp trong một giây. Trong một chất khí, "hầu như không có" là một lời lạ lùng.

## Từ một diện tích đến một hằng số tốc độ {#sec:hit-constant}

Bây giờ hãy giả sử rằng *mỗi* cuộc gặp của hai khí là một phản ứng. Khi ấy tốc độ là $Z_{12}$. Hãy so nó với $r = k[\ce{A}][\ce{B}]$. Định luật tốc độ đếm bằng mol và bằng lít, vậy hãy chia cho hằng số Avogadro và viết $N_1/V = N_\mathrm{A}[\ce{A}]$. Trong ba thừa số $N_\mathrm{A}$ còn lại một:
$$ k_\text{all} = \sigma\,\bar v_\mathrm{r}\,N_\mathrm{A}. $$ {#eq:hit-k-all}

::: figure fig:hit-area-to-constant {fig=p4-07-from-area-to-constant width=1}
Từ một diện tích đến một hằng số tốc độ. Diện tích nhân với tốc độ là một thể tích trong một giây: khoảng không gian mà một phân tử quét qua. Nhân thêm với hằng số Avogadro thì được một thể tích chia cho mol và giây, đúng đơn vị của hằng số tốc độ bậc hai.
:::

Hãy đọc các đơn vị như một câu văn. Diện tích nhân với tốc độ là một thể tích trong một giây. Đó là khoảng không gian mà một phân tử lục tìm trong một giây. Thể tích này có đơn vị của hằng số tốc độ cho *một* cặp, và những người nghiên cứu không khí dùng nó ở dạng ấy, tính bằng $\mathrm{cm^3}$ trên phân tử và giây. Để đổi sang $\mathrm{L/(mol\,s)}$, hãy nhân với $6{,}022 \times 10^{23}$ rồi chia cho 1000.

::: example ex:hit-if-all-count (Nếu mỗi cuộc gặp đều có tác dụng)
Hai chất khí có phân tử lớn và nặng như nitơ gặp nhau ở 25 °C. Hằng số tốc độ lớn bao nhiêu nếu mỗi cuộc gặp là một phản ứng? Một phân tử sẽ sống được bao lâu trong khí kia nguyên chất ở $\const[4]{p_std}$?

$$ k_\text{all} = \qty{0.43}{} \times 10^{-18}\ \mathrm{m}^2 \times \qty{1.414}{} \times 475\ \mathrm{m/s} \times N_\mathrm{A} = \qty{1.7}{} \times 10^{8}\ \mathrm{m^3/(mol\,s)} = \qty{1.7}{} \times 10^{11}\ \mathrm{L/(mol\,s)}. $$
Theo đơn vị kia, nó là $2{,}9 \times 10^{-10}\ \mathrm{cm^3}$ trên phân tử và giây. Áp suất của khí kia cho 0,041 mol/L, nên hằng số tốc độ cho một phân tử là $1{,}7 \times 10^{11} \times 0{,}041 = 7{,}1 \times 10^{9}\ \mathrm{s}^{-1}$. Đó lại là $z$, đúng như nó phải thế. Phân tử sống được 0,14 nanogiây.
:::

Hãy giữ lấy con số này: $10^{11}$ L/(mol s), hay $10^{-10}\ \mathrm{cm^3}$ trên phân tử và giây. Đó là giới hạn tốc độ cho hai phân tử khí phải chạm vào nhau. Nếu một cái bảng cho bạn một hằng số lớn hơn thế nhiều thì một trong hai đơn vị không phải là cái bạn nghĩ, hoặc hai hạt với tay ra kéo nhau. @sec:hit-pull có một cặp như vậy.

::: figure fig:hit-life {fig=p4-07-if-every-meeting-counted width=0.85}
Thời gian sống của một phân tử theo lượng chất kia trong không khí. Đường dưới là giới hạn, nếu mỗi cuộc gặp đều có tác dụng. Đường trên là đo được, cho nitrogen monoxide trong không khí có ozone. Khoảng chênh là mười một nghìn lần.
:::

Còn các hằng số đo được thì lớn bao nhiêu? Ozone và nitrogen monoxide có $1{,}8 \times 10^{-14}\ \mathrm{cm^3}$ trên phân tử và giây ở 25 °C [@atkinson2004, trang 1574]. Với khối lượng của chúng và tiết diện 0,35 nm², giới hạn là $2{,}0 \times 10^{-10}$. Vậy cứ 11 000 cuộc gặp thì một cuộc có tác dụng. Với nitrogen *dioxide* và ozone thì năm triệu cuộc mới có một.

::: check chk:all-meetings
1. Trong một cái hộp, bạn gấp đôi lượng khí 1 và giảm lượng khí 2 còn một nửa. Số cuộc gặp của hai khí thay đổi thế nào?
2. Bạn nén một hỗn hợp hai khí vào một nửa thể tích của nó, ở cùng một nhiệt độ. Số cuộc gặp *trong mỗi lít* thay đổi thế nào, và số cuộc gặp trong cả bình thay đổi thế nào?
3. Một cái bảng cho $\qty{3e14}{L/(mol.s)}$ với hai phân tử nhỏ trong một chất khí. Bạn nghĩ gì?
4. Trong @fig:hit-check-pairs, một khí bị bớt đi một nửa. Trong ba bảng các cặp, bảng nào thuộc về cái hộp mới?
:::

::: figure fig:hit-check-pairs {fig=p4-07-check-pairs width=1}
Cho câu 4 của phần tự kiểm tra. Cái hộp bên trái có sáu phân tử khí 1 và bốn phân tử khí 2. Rồi một nửa khí 2 bị lấy đi.
:::

Vậy số cuộc gặp nhiều quá mức. Có cái gì đó sàng lọc chúng, và nó rất ngặt. Nó nhìn vào điều gì?
