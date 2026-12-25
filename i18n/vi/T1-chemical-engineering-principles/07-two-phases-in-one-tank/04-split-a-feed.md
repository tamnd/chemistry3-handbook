---
title: Tách một dòng nguyên liệu
source: content/T1-chemical-engineering-principles/07-two-phases-in-one-tank/04-split-a-feed.md
source_hash: 7d19a6d2
translator: agent:vi-2026-12
reviewed_by: ""
---

Trong nhà máy không ai ngồi chờ pít-tông. Ngày cũng như đêm, một ống dẫn hỗn hợp qua một cái van vào một cái bồn có áp suất thấp hơn. Một phần hỗn hợp sôi ngay lập tức. Hơi đi ra ở trên, chất lỏng đi ra ở dưới, còn một máy bơm và một máy nén giữ cho mọi thứ đều đặn. Bao nhiêu đi lên, và bao nhiêu đi xuống?

::: definition def:fls-flash (Bay hơi tức thời) {lean="none: nó đặt tên cho một cái hộp của nhà máy"}
Một dòng nguyên liệu đi vào một cái bồn có nhiệt độ và áp suất cố định. Nó tách thành hơi và chất lỏng cân bằng với nhau, và hai lớp ấy đi ra theo hai lối. Đó là **bay hơi tức thời**, còn cái bồn gọi là *bình bay hơi tức thời*. Tiếng Anh gọi quá trình và cả cái bình bằng một chữ ngắn: *flash*.
:::

Chữ *flash* còn có nghĩa là chớp sáng, nhưng ở đây nó không liên quan gì đến lửa. Khi một chất lỏng gặp áp suất thấp hơn, nó bắt đầu sôi nhanh "như chớp", ngay tức thời.

## Một bồn, ba dòng {#sec:fls-one-tank-three-streams}

::: figure fig:fls-tank-with-streams {fig=t1-07-tank-with-streams width=1}
Số tròn của chúng tôi: 100 mol/s, nửa propane nửa butane, đi vào một cái bồn ở 20 °C và 4,2 bar. Các con số trong bảng là kết quả ở cuối mục này. Bây giờ hãy che hai cột cuối lại.
:::

Hãy vẽ đường bao quanh cái bồn. Dòng 1 là nguyên liệu, dòng 2 là hơi, dòng 3 là chất lỏng. Không có phản ứng nào, và bên trong không có gì thay đổi. Vậy mỗi chất có một phép cân bằng. Gọi $\beta = \dot n_2/\dot n_1$ là phần đã thành hơi, thì cho một mol nguyên liệu, phép cân bằng ấy là
$$ z_\mathrm{J} = \beta\,y_\mathrm{J} + (1 - \beta)\,x_\mathrm{J} . $$ {#eq:fls-balance}

Những gì chưa biết? Hai phần trong hơi, hai phần trong chất lỏng, và $\beta$. Thế là năm ổ khoá (@fig:fls-locks-of-the-split). Hãy đếm chìa: hai phép cân bằng. Chưa đủ. Các phần trong mỗi dòng cộng lại bằng 1. Như thế thêm được hai chìa, nhưng trong bốn chìa ấy có một chìa không cho tin gì mới, vì hai phép cân bằng cộng lại thành phép cân bằng của tất cả. Vậy loại chìa này có ba, cho năm ổ khoá.

::: figure fig:fls-locks-of-the-split {fig=t1-07-locks-of-the-split width=1}
Năm ổ khoá. Các phép cân bằng và các tổng mở được ba ổ. Hai chìa cuối cùng là các tỉ số $K$: chúng đến từ một bảng số đo, và không phép cân bằng nào thay được chúng.
:::

Hai chìa còn thiếu là hai tỉ số, $y_\mathrm{J} = K_\mathrm{J}\,x_\mathrm{J}$. Bây giờ là năm chìa cho năm ổ. Đây là điều cốt lõi của cả chương. *Một mình phép cân bằng không tách được nguyên liệu.* Nó cần biết chất lỏng và hơi thoả thuận với nhau thế nào, và chỉ thí nghiệm mới nói được điều đó.

## Một phương trình cho một phần {#sec:fls-one-equation}

Hãy đặt $y_\mathrm{J} = K_\mathrm{J}\,x_\mathrm{J}$ vào phép cân bằng:
$$ z_\mathrm{J} = x_\mathrm{J}\,\bigl(\beta K_\mathrm{J} + 1 - \beta\bigr), \qquad\text{vậy}\qquad x_\mathrm{J} = \frac{z_\mathrm{J}}{1 + \beta\,(K_\mathrm{J} - 1)}, \quad y_\mathrm{J} = \frac{K_\mathrm{J}\,z_\mathrm{J}}{1 + \beta\,(K_\mathrm{J} - 1)} . $$ {#eq:fls-x-and-y}

Nếu biết $\beta$ thì bạn biết hết. Thế khi nào $\beta$ đúng? Khi các phần trong chất lỏng cộng lại bằng 1, và các phần trong hơi cũng vậy. Khi ấy hiệu của hai tổng bằng 0, và ta được một dòng chung cho mọi chất. Hai kĩ sư của một công ty dầu mỏ đã viết nó ra năm 1952, cho một trong những máy tính đầu tiên của ngành mình [@rachford1952].

::: theorem thm:fls-split (Phương trình tách) {lean="none: cách suy ra nằm ngay trên trang này, còn hai phần về số nghiệm là hai bài tập có lời giải đầy đủ"}
Một dòng nguyên liệu có các phần $z_\mathrm{J}$ tách ra trong một cái bồn thành hơi và chất lỏng, với các tỉ số $K_\mathrm{J} > 0$. Phần $\beta$ của nguyên liệu trở thành hơi thoả mãn
$$ \sum_\mathrm{J} \frac{z_\mathrm{J}\,(K_\mathrm{J} - 1)}{1 + \beta\,(K_\mathrm{J} - 1)} = 0 . $$ {#eq:fls-split}
Giả sử có ít nhất một chất với $z_\mathrm{J} > 0$ mà $K_\mathrm{J} \neq 1$. Khi ấy từ 0 đến 1 có nhiều nhất một nghiệm. Có đúng một nghiệm khi và chỉ khi vế trái không nhỏ hơn 0 tại $\beta = 0$ và không lớn hơn 0 tại $\beta = 1$.
:::

Hãy nhìn hai đầu, vì bạn đã quen chúng rồi. Tại $\beta = 0$, vế trái là $\sum z_\mathrm{J} K_\mathrm{J} - 1$. Nó bằng 0 ở bọt đầu tiên. Tại $\beta = 1$, vế trái là $1 - \sum z_\mathrm{J}/K_\mathrm{J}$, và nó bằng 0 ở giọt cuối cùng. Vậy điều kiện ấy nói bằng dấu đúng điều mà thấu kính nói bằng hình: nguyên liệu phải nằm giữa hai đường. Ra ngoài thì không có sự tách nào, và nguyên liệu ở nguyên trong một lớp.

## Nhiều quá, ít quá {#sec:fls-guess}

Với hai chất, bạn có thể giải @eq:fls-split bằng bút chì. Nguyên liệu trong nhà máy có mười chất, hoặc năm mươi. Khi ấy không ai giải ra $\beta$ được nữa. Gặp một phương trình không giải được thì làm gì? Bạn đoán.

::: figure fig:fls-split-curve {fig=t1-07-split-curve width=1 interactive=fls-guess-the-split}
Vế trái của phương trình cho nguyên liệu trong @fig:fls-tank-with-streams. Nó đi xuống suốt từ đầu đến cuối. Chỗ nó cắt mức 0 là câu trả lời. Hãy kéo số đoán của bạn, và đường cong sẽ nói "quá ít hơi" hoặc "quá nhiều hơi".
:::

Vế trái giảm từ trái sang phải, không có đồi cũng không có thung lũng nào. Điều đó rất quý, vì nhờ vậy số đoán nào cũng cho bạn biết phải đi hướng nào. *Lớn hơn 0: quá ít hơi, hãy đi lên. Nhỏ hơn 0: quá nhiều hơi, hãy đi xuống.* Nó không bao giờ chỉ sai đường cho bạn.

::: example ex:fls-split (Cái bồn ở 4,2 bar)
*Câu hỏi.* Nguyên liệu của @fig:fls-tank-with-streams, 20 °C và 4,2 bar. Bao nhiêu là hơi, và trong hai dòng có gì?

*Các tỉ số,* từ @eq:fls-k-line: $K = 8{,}36/4{,}2 = 1{,}990$ cho propane và $K = 2{,}08/4{,}2 = 0{,}495$ cho butane.

*Số đoán đầu tiên,* $\beta = 0{,}50$. Vế trái là
$$ \frac{\qty{0.50}{} \times \qty{0.990}{}}{1 + \qty{0.50}{} \times \qty{0.990}{}} + \frac{\qty{0.50}{} \times (-\qty{0.505}{})}{1 - \qty{0.50}{} \times \qty{0.505}{}} = \qty{0.3312}{} - \qty{0.3376}{} = -\qty{0.0064}{} . $$
Quá nhiều hơi, nhưng chỉ một chút thôi.

*Những số đoán tiếp theo.* Ở 0,40 vế trái là $+0{,}0385$. Vậy câu trả lời nằm ở giữa, và gần 0,50 hơn nhiều. Đoạn thẳng nối hai số đoán cắt mức 0 ở 0,486. Tại đó vế trái bằng 0 đến ba chữ số. Vậy 48,6 phần trăm nguyên liệu là hơi.

*Các dòng,* từ @eq:fls-x-and-y: phần propane của chất lỏng là $x = 0{,}50/(1 + 0{,}486 \times 0{,}990) = 0{,}34$, còn của hơi là $1{,}990 \times 0{,}338 = 0{,}67$.

*Kiểm tra.* Propane đi vào là 50 mol/s. Hơi lấy $48{,}58 \times 0{,}672 = 32{,}6$ mol/s, chất lỏng lấy $51{,}42 \times 0{,}338 = 17{,}4$. Cộng lại là 50,0.

*Nhìn lại.* Đây lại là cái điểm trong @fig:fls-read-the-lens. Với hai chất, thấu kính và phương trình nói cùng một điều. Thấu kính nhanh hơn, còn phương trình dùng được cho năm mươi chất.
:::

Nếu bạn không muốn tự tay đoán thì sao? Hãy lấy điểm giữa của một số đoán quá nhỏ và một số đoán quá lớn, rồi xem câu trả lời nằm ở bên nào. Mỗi bước thu khoảng cách lại còn một nửa. Sau mười bước, bạn biết $\beta$ đến một phần nghìn. Chương 11 có những mẹo hay hơn, cho cả một nhà máy.

::: figure fig:fls-check-too-much {fig=t1-07-check-too-much width=1}
Cho câu hỏi 2 và 3. Một nguyên liệu khác, một đường cong khác. Ba số đoán được đánh dấu.
:::

::: check chk:fls-split
1. Trong một hỗn hợp ba chất, cả ba $K$ đều lớn hơn 1. Điều đó nói gì về cái bồn?
2. Trong ba số đoán ở @fig:fls-check-too-much, số nào cho quá nhiều hơi? Từ số đoán A thì phải đi về hướng nào?
3. Câu trả lời nằm ở khoảng nào?
4. Một cái bồn ở 20 °C và 4,2 bar nhận lượng nguyên liệu gấp đôi, với cùng thành phần. $\beta$ thay đổi ra sao, và dòng hơi thay đổi ra sao?
:::
