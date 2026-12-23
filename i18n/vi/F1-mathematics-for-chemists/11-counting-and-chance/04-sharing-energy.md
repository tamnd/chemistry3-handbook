---
title: Chia nhau năng lượng
source: content/F1-mathematics-for-chemists/11-counting-and-chance/04-sharing-energy.md
source_hash: 23e3413e
translator: agent:vi-2026-12
reviewed_by: ""
---

Năm nguyên tử chia nhau năm gói năng lượng. Bạn dự tính sẽ thấy gì: mỗi nguyên tử một gói chăng? Đó là cách công bằng. Nhìn 126 lần thì bạn thấy nó một lần.

Tự nhiên không có gì chống lại sự công bằng. Chỉ là có một cách để công bằng, và có 125 cách để không công bằng.

Bạn đã biết các gói từ @sec:why-packets. Một nguyên tử trong chất rắn nhận năng lượng dao động thành từng gói cùng một cỡ, và một liên kết đang dao động cũng thế. Bất cứ thứ gì có thể giữ những gói như vậy, ta gọi là một *chỗ*. Ta cũng lấy lại giả thiết @mod:why-equal-arrangements: mọi cách chia cùng một năng lượng tổng cộng đều có xác suất như nhau. Phần còn lại là đếm.

## Năm gói, năm chỗ {#sec:cha-five-packets}

Làm sao đếm số cách mà không cần liệt kê? Hãy viết mỗi cách thành một hàng dấu. Một chấm là một gói, và một vạch đứng là bước sang chỗ kế tiếp. Ở @fig:cha-quanta-share, bốn trong số các cách có hàng dấu của mình ở bên dưới.

::: figure fig:cha-quanta-share {fig=f1-11-quanta-share width=1}
Bốn trong 126 cách chia năm gói cho năm chỗ. Bên dưới mỗi cách là chính cách ấy viết thành hàng: năm chấm, và bốn vạch đứng giữa năm chỗ.
:::

Mỗi cách là một hàng, và mỗi hàng là một cách. Một hàng có chín dấu, trong đó bốn dấu là vạch đứng. Vậy đây chính là câu hỏi về các dấu đặt vào các chỗ ở đầu chương, và @eq:cha-ways trả lời:
$$ W = \frac{9!}{4!\,5!} = 126. $$

@fig:cha-quanta-count xếp 126 cách ấy thành từng loại.

::: figure fig:cha-quanta-count {fig=f1-11-quanta-count width=1}
Bảy loại cách chia và số cách của mỗi loại. Chỗ giàu nhất đứng trước. Cách chia đều là loại cuối cùng, và nó chỉ có một cách.
:::

Bây giờ hãy chỉ nhìn một chỗ, chẳng hạn chỗ thứ nhất. Bao nhiêu lần nó không có gì? Khi ấy bốn chỗ kia giữ cả năm gói, và chúng có 56 cách để làm việc đó. Bao nhiêu lần nó có cả năm gói? Khi ấy các chỗ kia không giữ gì, và chỉ có một cách. *Chỗ nào lấy nhiều thì để lại ít thứ cho các chỗ khác sắp xếp.* Cả dãy là 56, 35, 20, 10, 4 và 1, cộng lại thành 126. @fig:cha-quanta-bars viết dãy ấy bằng phần trăm, bên cạnh một phỏng đoán hay gặp.

::: figure fig:cha-quanta-bars {fig=f1-11-quanta-bars width=1}
Xác suất để thấy từ 0 đến 5 gói ở một chỗ khi năm chỗ chia nhau năm gói. (a) Một phỏng đoán hay gặp. (b) Kết quả đếm trên cả 126 cách.
:::

Số gói hay gặp nhất ở một chỗ không phải là trung bình. Đó là số không. Trung bình là một gói, và 44 phần trăm số chỗ không có gói nào.

::: pitfall pit:cha-poor (Chúng muốn ở dưới thấp)
"Phần lớn chúng ở dưới đáy vì năng lượng thấp thì bền." Câu này nghe rất hoá học, và ở đây nó sai. Năng lượng tổng cộng là cố định. Một chỗ đi xuống thì một chỗ khác đi lên. Không chỗ nào thích thứ này hơn thứ kia. Ta hay gặp chỗ trống vì nó để lại nhiều cách hơn cho tất cả các chỗ khác.
:::

## Một trăm chỗ {#sec:cha-hundred-places}

Hãy xem việc đó diễn ra. @fig:cha-quanta-shuffle bắt đầu với 100 chỗ, mỗi chỗ một gói. Ở mỗi lượt, chương trình rút ra hai chỗ, và chỗ thứ nhất đưa một gói cho chỗ thứ hai, nếu nó có. Chương trình không để ý chỗ nào giàu.

::: figure fig:cha-quanta-shuffle {fig=f1-11-quanta-shuffle width=1}
Một trăm gói trên 100 chỗ, mô phỏng với số khởi đầu 3. Mỗi lượt chuyển một gói từ một chỗ sang một chỗ khác, cả hai rút ngẫu nhiên. Các ô trắng là chỗ trống.
:::

Sau một trăm lượt thì sự chia đều lúc đầu đã mất, và nó không trở lại. Nó là một cách trong $4{,}5\times10^{58}$ cách. Sau mười nghìn lượt, 50 chỗ trống, 27 chỗ có một gói và 8 chỗ có hai gói. Trung bình của nhiều hình vuông như thế là một phần hai, một phần tư và một phần tám. Các gói vẫn chuyển đi chuyển lại, và mọi con số trong các hình vuông đều thay đổi. Chỉ có *hình mẫu* là ở lại.

Một phép đếm chính xác cho cùng kết quả: 49,7; 25,1; 12,6 và 6,3 phần trăm. Mỗi bậc đi lên thì nhân với một thừa số gần bằng một phần hai. Một dãy có thừa số cố định là một hàm mũ, và trên trục logarit nó là một đường thẳng, như ở @fig:cha-quanta-exponential.

::: figure fig:cha-quanta-exponential {fig=f1-11-quanta-exponential width=1}
Một nghìn chỗ. (a) Trung bình mỗi chỗ một gói. (b) Cũng đám đông ấy, một đám giàu hơn với 3 gói cho mỗi chỗ, và một đám nghèo hơn với một phần ba gói, trên trục logarit. Con số ở mỗi đường là số gói cho mỗi chỗ.
:::

Ở mỗi bậc, đám giàu giữ lại ¾, còn đám nghèo chỉ giữ lại ¼. Vậy độ dốc của đường thẳng cho biết đám đông giàu đến đâu. Ta có sẵn một từ cho điều này. Ta nói nó *nóng* đến đâu.

## Hàm mũ từ đâu ra {#sec:cha-exponential}

Vì sao thừa số ở mỗi bậc lại như nhau? Vì đám đông lớn. Hãy nghĩ đến một chỗ, và gọi tất cả các chỗ khác là cái kho, như ở @fig:cha-store.

::: figure fig:cha-store {fig=f1-11-store width=1}
Một chỗ lấy 0, 1, 2 hay 3 gói từ một cái kho lớn. Mỗi gói làm số cách của kho giảm đi cùng một thừa số $x$. Ở đây $x$ là một phần hai, ứng với một gói cho mỗi chỗ.
:::

::: derivation der:cha-boltzmann (Năng lượng làm mất bao nhiêu cách)
1. Cho chỗ ấy lấy một gói. Bây giờ kho có ít cách hơn. Gọi thừa số là $x$, tức là $W_0$ thành $x\,W_0$.
2. Cho nó lấy gói thứ hai. Kho lớn đến nỗi bớt một gói thì trạng thái của nó không đổi. Vậy thừa số lại là $x$, và còn $x^2\,W_0$ cách. Sau $j$ gói thì còn $x^j\,W_0$.
3. Mọi cách của toàn bộ đều có xác suất như nhau, và chỗ ấy chỉ có một cách để giữ $j$ gói của mình. Vậy xác suất để thấy $j$ gói ở đó tỉ lệ với $x^j$.
4. $x$ là gì? Kho cho đi năng lượng $E$ dưới dạng nhiệt, ở nhiệt độ $T$. Theo @eq:why-heat-over-t, entropy của kho giảm đi $E/T$. Theo @eq:why-boltzmann, entropy là $k_\mathrm{B}\ln W$. Vậy $\ln W$ giảm đi $E/(k_\mathrm{B}T)$, và $W$ được nhân với thừa số $\mathrm{e}^{-E/(k_\mathrm{B}T)}$.
5. Do đó một cách sắp xếp của phân tử cần đến năng lượng $E$ có xác suất
$$ P \propto \mathrm{e}^{-E/(k_\mathrm{B}T)}. $$ {#eq:cha-boltzmann}
:::

::: lean der:cha-boltzmann
**Một máy tính đã kiểm tra điều này.** Lean đã kiểm tra phép đếm trong các bước 1 đến 3, trước hết với một cái kho không lớn. Khi $N$ chỗ chia nhau $q$ gói thì có $\binom{N+q-1}{q}$ cách. Thêm một gói vào một chỗ đang giữ $j$ gói thì xác suất của nó nhân với thừa số $\frac{q-j}{q-j+N-2}$. Vậy trong một cái kho nhỏ, thừa số thay đổi một chút theo $j$. Rồi Lean để cho kho lớn lên, với trung bình $m$ gói cho mỗi chỗ. Xác suất của $j$ gói đi đến $x^j(1-x)$ với $x = \frac{m}{m+1}$. Nó cũng đã kiểm tra rằng một dãy có một thừa số cố định từ mỗi giá trị sang giá trị kế tiếp là một hàm mũ. Bước 4 là vật lí và được đưa vào như nó vốn có: entropy là $k_\mathrm{B}\ln W$, và nó giảm đi $E/T$.
:::

Đây là [định luật Boltzmann]{.idx}. Hãy nhìn xem những gì đã đi vào đó: một cái kho lớn có một nhiệt độ, và một phép đếm. Không có gì nói phân tử là cái gì. Đó có thể là một nguyên tử trong tinh thể, một liên kết đang dao động hay một phân tử đang bay, và kho có thể là nước ở quanh nó. Vì thế một công thức có mặt trong nhiều chương đến vậy. Bạn đã gặp nó ở @eq:gas-tail và trong định luật Arrhenius, @eq:fas-arrhenius. Tập P6 được dựng trên nó.

Độ dốc của một đám đông bây giờ cũng có tên. Một chỗ với các gói cỡ $E$ có $x = \mathrm{e}^{-E/(k_\mathrm{B}T)}$, nên đám đông giàu là đám đông nóng. Và nếu bạn biết cỡ của gói rồi đếm các chỗ, bạn đọc được nhiệt độ. Không nhiệt kế nào phải chạm vào đám đông.

Có hai giới hạn. Công thức nói về *một* cách sắp xếp của phân tử. Nếu nhiều cách sắp xếp có cùng năng lượng thì hãy đếm tất cả, như @eq:gas-maxwell làm với thừa số $v^2$. Và kho phải lớn. Với năm gói, các thừa số là $\frac{35}{56}$, $\frac{20}{35}$, $\frac{10}{20}$, $\frac{4}{10}$ và $\frac14$. Chúng giảm dần, vì mỗi gói lấy đi làm cái kho nhỏ này nghèo đi nhiều.

## Lên thang được bao xa? {#sec:cha-ladder}

Công thức so sánh hai năng lượng. Một là $E$, và một là $k_\mathrm{B}T$. Với một mol thì năng lượng thứ hai là $RT$, bằng 2,48 kJ/mol ở 25 °C. Một mức nằm cao hơn một $RT$ thì có số phân tử bằng 37 phần trăm. Ở 2,3 $RT$ là một phần mười, và ở 4,6 $RT$ là một phần trăm.

::: example ex:cha-iodine (Liên kết nào dao động?)
Gói của liên kết trong $\ce{I2}$ là 2,551 kJ/mol, và gói của liên kết trong $\ce{N2}$ là 27,87 kJ/mol [@huberherzberg2026]. Ở 25 °C, bao nhiêu phân tử có ít nhất một gói?

Với iodine, $x = \mathrm{e}^{-2{,}551/2{,}479} = 0{,}357$. Các tỉ lệ là 1, $x$, $x^2$ và cứ thế, chia cho tổng của chúng. Tổng ấy là $1/(1-x)$, nên 64,3 phần trăm không có gói nào, và 35,7 phần trăm có một gói hay nhiều hơn.

Với nitơ, $x = \mathrm{e}^{-27{,}87/2{,}479} = 0{,}000013$. Trong một triệu phân tử có 13 phân tử có một gói.

*Nhìn lại.* Tỉ lệ các phân tử có một gói hay nhiều hơn bằng $x$. Đó không phải là tình cờ: bỏ bậc thấp nhất của cái thang đi thì phần còn lại vẫn là cái thang ấy, nhân với thừa số $x$. Ta đã coi mọi gói của một liên kết bằng nhau. Các gói thật của iodine nhỏ dần, mỗi bậc chừng 0,6 phần trăm.
:::

@fig:cha-boltzmann-levels vẽ cả hai liên kết thành hai cái thang, từ bậc này sang bậc kia là một gói.

::: figure fig:cha-boltzmann-levels {fig=f1-11-boltzmann-levels width=1 interactive=boltzmann-levels}
Một trăm phân tử trên cái thang dao động của chúng, theo @eq:cha-boltzmann. Mỗi chấm là một phân tử. Bậc thứ nhất của nitơ nằm ngoài tầm với của một đám đông ở 25 °C.
:::

Ở 600 K, các chấm của iodine đã leo lên, nhưng bậc thấp nhất vẫn đông nhất. Ở mọi nhiệt độ đều như vậy. Nhiệt độ cao hơn làm các bậc đều nhau hơn, và không bao giờ đảo ngược thứ tự.

Với nitơ thì cái thang có cũng như không. Khi khí ấm lên một chút, các liên kết không nhận được năng lượng, và năng lượng đi vào chuyển động bay và quay.

Còn nếu các mức nằm gần nhau hơn các mức của iodine? @fig:cha-one-curve đặt mọi trường hợp lên một đường cong.

::: figure fig:cha-one-curve {fig=f1-11-one-curve width=1}
Số phân tử ở mức trên trong hai mức, chia cho số phân tử ở mức dưới, theo khoảng cách $E$ của hai mức. Các điểm là ở 25 °C. Dưới khoảng 0,01 $k_\mathrm{B}T$ thì hai mức gần như bằng nhau, và trên 5 $k_\mathrm{B}T$ thì mức trên gần như trống.
:::

::: example ex:cha-spins (Ba mươi hai trong một triệu)
Hạt nhân của nguyên tử hydrogen có hai mức khi ở trong nam châm. Trong từ trường 9,4 T, khoảng cách của chúng là $h\nu$ với $\nu = \qty{400}{MHz}$, tức là \qty{2.65e-25}{J} [@codata2022]. Ở 25 °C, số hạt nhân ở hai mức chênh nhau bao nhiêu?

Ở 25 °C, $k_\mathrm{B}T$ là $4{,}12\times10^{-21}$ J, và tỉ số là $E/(k_\mathrm{B}T) = 6{,}44\times10^{-5}$. Với một số nhỏ như thế, $\mathrm{e}^{-u}$ là $1 - u$. Trong một triệu hạt nhân, 500 016 ở mức dưới và 499 984 ở mức trên. Phần dôi là 32.

*Nhìn lại.* Máy đo phổ NMR chỉ thấy phần dôi. Tất cả phần còn lại triệt tiêu nhau từng cặp. Đó là một lí do vì sao nó cần nhiều mẫu hơn máy đo phổ khối lượng, và vì sao nam châm của nó mạnh đến thế.
:::

::: check chk:sharing-energy
1. Ba chỗ chia nhau ba gói. Có bao nhiêu cách? Xác suất để chỗ thứ nhất trống là bao nhiêu?
2. Trong hình vuông cuối cùng của @fig:cha-quanta-shuffle, bạn thấy một chỗ có nhiều gói. Chỗ ấy có gì đặc biệt không? Sau mười nghìn lượt nữa, bạn sẽ thấy gì ở đó?
3. Một đám đông có $x = \tfrac12$. Số chỗ không có gói nào gấp mấy lần số chỗ có ba gói? Tỉ lệ các chỗ có ba gói hay nhiều hơn là bao nhiêu?
4. Một phản ứng cần các phân tử có trên 40 kJ/mol. Từ 298 K đến 308 K, $\mathrm{e}^{-E/(RT)}$ tăng gấp mấy lần? Còn với 80 kJ/mol?
5. Bạn muốn phần dôi là 64 hạt nhân trong một triệu chứ không phải 32. Hãy nêu hai cách khác nhau để có được điều đó.
:::

Các xác suất trong mục này giảm ngay từ cột đầu tiên. Các xác suất của đồng xu thì lên đến một đỉnh rồi hạ xuống ở cả hai bên. Đằng sau mọi cái dốc có một đường cong chung. Vậy đằng sau mọi quả đồi có một đường cong chung không?
