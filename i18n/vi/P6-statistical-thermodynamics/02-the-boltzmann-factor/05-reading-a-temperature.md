---
title: Đọc một nhiệt độ
source: content/P6-statistical-thermodynamics/02-the-boltzmann-factor/05-reading-a-temperature.md
source_hash: b6690c82
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy đảo ngược @eq:bol-ratio. Nếu biết khoảng cách và đếm được số phân tử ở hai bên khoảng ấy, bạn biết nhiệt độ:
$$ T = \frac{\varepsilon_j - \varepsilon_i}{k\,\ln(n_i/n_j)}. $$ {#eq:bol-read-t}

Không ống thuỷ tinh nào phải chạm vào mẫu. Chỉ cần có ánh sáng từ mẫu đi tới. Bằng cách này, các nhà hoá học đo nhiệt độ của một ngọn lửa, của chất khí trong một buồng lạnh, và của những đám mây giữa các vì sao.

## Một cái thang quen thuộc: iodine {#sec:bol-iodine}

Liên kết của phân tử $\ce{I2}$ (iodine, tên cũ là iot) yếu và các nguyên tử của nó nặng. Vì thế các bậc của nó nhỏ, và ở nhiệt độ phòng nó cũng dao động (@ex:vib-who-shakes).

::: example ex:bol-iodine (Một nghìn phân tử iodine)
Theo bảng của Huber và Herzberg, bậc thứ nhất là 213,3 cm⁻¹ [@huberherzberg2026]. Chia cho $k$, đó là năng lượng $\varepsilon/k = \qty{306.9}{K}$. Ở $T = \qty{298.15}{K}$, mỗi bậc giữ lại
$$ \mathrm{e}^{-\qty{306.9}{}/\qty{298.15}{}} = \qty{0.357}{} $$
số phân tử. Trong một nghìn phân tử có 643 ở mức thấp nhất, rồi 230, 82, 29, 10, và 6 ở tất cả các mức cao hơn (@fig:bol-iodine-ladder).

Bây giờ đi ngược lại. Phổ của một mẫu khác cho thấy cứ một nghìn phân tử ở mức thứ nhất thì có 300 ở mức thứ hai. Khi ấy
$$ \frac{\qty{306.9}{}}{\ln(1000/300)} = \qty{254.9}{}, $$
vậy hơi iodine này ở 255 K.

*Nhìn lại.* Ta đã coi mọi bậc bằng nhau. Các bậc thật của iodine nhỏ dần, mỗi bậc chừng 0,6 %, và chữ số thứ ba của các kết quả sẽ thấy được điều đó.
:::

::: figure fig:bol-iodine-ladder {fig=p6-02-iodine-ladder width=1}
Một nghìn phân tử iodine trên cái thang của liên kết ở 298 K, theo thừa số Boltzmann. Mỗi chấm là mười phân tử.
:::

Năng lượng chia cho $k$ là một nhiệt độ, và nhìn cái thang như thế thì rất tiện. Nó cho biết khi nào cái thang tỉnh giấc. Iodine có 307 K. Thấp hơn nhiều thì tất cả nằm ở mức thấp nhất. Cao hơn nhiều thì có nhiều mức đông phân tử. Với nitơ, con số ấy là 3352 K, và ở 300 K cứ 71 000 phân tử thì có một rời khỏi mặt đất.

::: figure fig:bol-population-gap {fig=p6-02-population-against-gap width=1}
Thừa số Boltzmann theo khoảng cách chia cho $kT$. Đường này như nhau cho mọi phân tử. Các dấu là bậc thứ nhất của ba liên kết ở 300 K.
:::

@fig:bol-population-gap là một đường duy nhất cho cả hoá học. Có ba chỗ trên đó đáng nhớ. Ở khoảng cách $0{,}7\,kT$ còn lại một nửa. Ở $kT$ là 37 %. Ở $4{,}6\,kT$ là một phần trăm. Với khoảng cách $10{,}3\,kT$, như của carbon monoxide ở 300 K, bạn phải tìm một phân tử trong 29 000.

## Một nhiệt kế giữa các vì sao {#sec:bol-cyanogen}

Trong những đám mây loãng giữa các vì sao có một phân tử nhỏ, $\ce{CN}$. Nó có hai nguyên tử và biết quay. Khi ánh sáng của một ngôi sao đi qua đám mây, các phân tử ở mức quay thấp nhất lấy đi một màu, còn các phân tử ở mức kế tiếp lấy đi một màu khác ngay bên cạnh. Vậy người ta đếm được cả hai bằng kính thiên văn.

Mức kế tiếp chỉ cao hơn một chút. Sóng vô tuyến 2,64 mm đưa một phân tử từ mức thấp nhất lên mức kế tiếp [@roth1993], và đó là năng lượng $\varepsilon/k = 5{,}45$ K. Trong một căn phòng, khoảng cách ấy chẳng là gì. Nhưng ở ngoài kia lạnh đến đâu?

::: example ex:bol-cyanogen (Một đám mây lạnh bao nhiêu?)
Mức kế tiếp có *ba* trạng thái cùng năng lượng, còn mức thấp nhất có một. Vậy theo @eq:bol-ratio, $n_1/n_0 = 3\,\mathrm{e}^{-\varepsilon/(kT)}$. Ở phía trước ngôi sao Zeta Persei, nhiệt độ đo được là 2,79 K [@kaiser1990]. Các nhà thiên văn đã đếm được gì?
$$ 3\times\mathrm{e}^{-\qty{5.45}{}/\qty{2.79}{}} = \qty{0.425}{}. $$
Cứ một trăm phân tử ở mức thấp nhất thì ở mức kế tiếp có 42 hoặc 43. @fig:bol-two-numbers cho thấy đường đi ngược lại.

*Nhìn lại.* Đây là một phép tính ngược, không phải một phép thử, vì con số 2,79 K vốn lấy từ một phép đếm như thế. Nhưng hãy xem nó nói gì về phương pháp. Ở 2,6 K, con số sẽ là 0,369, và ở 3,0 K là 0,488. Vậy một phép đếm đúng đến 2 % cho nhiệt độ đúng đến khoảng 0,03 K.
:::

::: figure fig:bol-two-numbers {fig=p6-02-two-lines-one-temperature width=1}
Từ hai con số đến một nhiệt độ. Đường cong là tỉ số các phân tử ở hai mức quay đầu tiên của CN. Từ tỉ số đo được, đi ngang đến đường cong, rồi đi xuống.
:::

Vì sao lại đúng nhiệt độ này? Cái kho chính của các phân tử ấy không phải là đám mây, vì mây thì loãng. Đó là một bức xạ yếu tràn ngập cả bầu trời. Các va chạm trong mây góp thêm một chút, và phải trừ phần ấy đi. Năm 1993, Katherine Roth, David Meyer và Isabel Hawkins đã làm việc ấy cho năm đám mây. Họ tìm được 2,73 K, với sai số chừng 0,03 K. Một vệ tinh đã đo chính bức xạ ấy, và được 2,726 K [@roth1993]. (Chúng tôi đã đọc phần tóm tắt của cả hai bài báo.) Hai nguyên tử trong bóng tối và một dụng cụ trên quỹ đạo nói cùng một nhiệt độ.

::: pitfall pit:bol-states-and-levels (Trạng thái hay mức?)
Thừa số Boltzmann thuộc về một *trạng thái*. Một mức có thể có nhiều trạng thái cùng năng lượng, và khi ấy bạn phải đếm từng trạng thái. Quên con số 3 trong ví dụ thì cũng phép đếm ấy cho 6,4 K, hơn gấp đôi. Trong một bảng các mức, trước hết hãy tìm số trạng thái. Chương 3 viết số ấy bằng chữ $g$.
:::

::: check chk:bol-read-temperature
@fig:bol-check-read có các mức đầu tiên của một phân tử. Một bậc là $\varepsilon/k = 200$ K. Hãy đọc nhiệt độ từ hai cột. Rồi lấy hai cột khác, và xem bạn có được cùng kết quả không.
:::

::: figure fig:bol-check-read {fig=p6-02-check-read-temperature width=1}
Tỉ lệ số phân tử ở năm mức đầu tiên của một cái thang có các bậc bằng nhau. Một bậc chia cho $k$ là 200 K.
:::
