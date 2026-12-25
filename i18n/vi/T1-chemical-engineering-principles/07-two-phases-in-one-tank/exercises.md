---
title: Bài tập
source: content/T1-chemical-engineering-principles/07-two-phases-in-one-tank/exercises.md
source_hash: 511b9451
translator: agent:vi-2026-12
reviewed_by: ""
---

Một sao là bước đầu tiên. Hai sao cần hai ý, hoặc một hình vẽ. Ba sao có thể mất cả một buổi tối, và mỗi bài ba sao đều có gợi ý ở phần lời giải. Áp suất hơi của các chất tinh khiết nằm trong bảng ở @sec:fls-who-leaves, và mọi áp suất đều là áp suất toàn phần. Ở đâu cũng dùng được đường thẳng @eq:fls-line, trừ khi đề bài nói khác. Các lượng và các dòng là số tròn của chúng tôi. Tất cả đều là việc làm trên giấy.

## Những bước đầu tiên

::: exercise exr:fls-a-gauge {level=1 kind=computation}
Một chất lỏng có 40 phần trăm propane và 60 phần trăm butane đứng trong bồn ở 10 °C.

- *(a)* Nó có áp suất bao nhiêu?
- *(b)* Trong đó propane góp phần nào?
- *(c)* Phần của propane trong hơi là bao nhiêu?
- *(d)* Tính $K$ cho cả hai chất. Kiểm tra rằng các tích $x_\mathrm{J} K_\mathrm{J}$ cộng lại bằng 1.
:::

::: exercise exr:fls-who-is-richer {level=1 kind=context}
Với mỗi cặp, hãy nói chất nào có nhiều hơn trong hơi. Dùng cái bảng hoặc các con số cho ở đây.

- *(a)* Isobutane và butane ở 20 °C.
- *(b)* Nước và muối, phía trên nước biển ấm.
- *(c)* Hai chất A và B. Mẫu chất lỏng có 50 phần trăm A, mẫu hơi có 30.
- *(d)* Nitơ và oxygen. Người ta để không khí lỏng sôi, và phần chất lỏng ở lại giàu oxygen dần lên.
- *(e)* Ở câu (a) bạn cần biết điều gì mà ở câu (c) thì không cần?
:::

::: exercise exr:fls-two-pressures {level=1 kind=data}
Một nguyên liệu có 30 phần trăm propane và 70 phần trăm butane, ở 20 °C. Hãy dùng thấu kính ở @fig:fls-lens-of-pressure với một cây thước, rồi tính.

- *(a)* Bọt đầu tiên xuất hiện ở áp suất nào? Trong bọt có gì?
- *(b)* Giọt cuối cùng biến mất ở áp suất nào? Trong giọt có gì?
- *(c)* Quãng ở giữa dài hơn hay ngắn hơn so với hỗn hợp nửa này nửa kia?
- *(d)* Với những nguyên liệu nào thì quãng ấy bằng không?
:::

::: exercise exr:fls-the-pass {level=1 kind=context}
Ở mực nước biển, không khí có 1,01 bar. Trên một con đèo cao 3000 m, nó có chừng 0,70 bar.

- *(a)* Trời −5 °C. Ở mực nước biển, butane tinh khiết có đủ áp suất để ra khỏi bình không? Còn trên đèo? Hãy lấy 0,85 bar.
- *(b)* Cũng câu hỏi ấy cho isobutane tinh khiết ở −15 °C. Đọc áp suất của nó trên @fig:fls-two-pure-lines, hoặc lấy số ở giữa hai hàng trong bảng.
- *(c)* Áp kế cho biết áp suất trong bình *cao hơn* không khí bao nhiêu. Một người mang bình gas từ biển lên đèo, và nhiệt độ không đổi. Áp kế thay đổi ra sao?
- *(d)* Có người nói: "Lên núi thì gas mạnh hơn." Câu này đúng ở chỗ nào?
:::

## Hai ý cùng một lúc

::: exercise exr:fls-which-mixture {level=2 kind=data}
@fig:fls-problem-night-on-a-mountain cho thấy áp suất trong ba bình gas đầy.

- *(a)* Ở mực nước biển và −15 °C, bình nào không cho khí ra?
- *(b)* Ở mực nước biển và −20 °C, bình nào còn cho khí ra?
- *(c)* Với B, hãy đọc nhiệt độ thấp nhất ở mực nước biển và ở 3000 m. Ngọn núi đáng giá bao nhiêu độ?
- *(d)* Một người đi bộ vượt đèo vào mùa thu, và ban đêm trời 0 °C. Trong ba bình, bình nào bạn *không* nên trả thêm tiền, và vì sao?
- *(e)* Hình này vẽ cho những bình *đầy*. Bình nào giữ nguyên đường của mình cho đến khi cạn, và hai bình kia thì sao?
:::

::: figure fig:fls-problem-night-on-a-mountain {fig=t1-07-problem-night-on-a-mountain width=1}
Áp suất trong ba bình gas đầy, tính bằng đường thẳng. A là butane tinh khiết. B có 25 phần trăm propane và 75 phần trăm butane, C có 25 phần trăm propane và 75 phần trăm isobutane. Hai đường gạch đứt là áp suất của không khí.
:::

::: exercise exr:fls-three-gases {level=2 kind=computation}
Một nguyên liệu có 30 phần trăm propane, 30 phần trăm isobutane và 40 phần trăm butane. Nó đi vào một cái bồn có 20 °C và 3,4 bar.

- *(a)* Tính áp suất của bọt đầu tiên và áp suất của giọt cuối cùng. Nguyên liệu có tách ra không?
- *(b)* Tính ba tỉ số $K$.
- *(c)* Tìm vế trái của @eq:fls-split tại $\beta = 0{,}50$ và tại $\beta = 0{,}60$. Rồi lấy điểm mà đoạn thẳng nối hai giá trị ấy cắt số không.
- *(d)* Trong hai dòng có gì?
- *(e)* Trong ba chất, cái bồn hầu như không làm thay đổi phần của chất nào? Làm sao thấy được điều đó từ $K$ của nó mà không cần tính?
:::

::: exercise exr:fls-from-a-point-to-a-tank {level=2 kind=data views=true}
Một cái bồn ở 20 °C và 5,22 bar có tất cả 60 phần trăm propane. Còn lại là butane.

- *(a)* Phác hoạ thấu kính, đặt điểm vào đó, rồi kẻ đoạn thẳng sang hai bên.
- *(b)* Đọc hoặc tính thành phần của cả hai lớp và phần hơi.
- *(c)* Bây giờ hãy vẽ *cái bồn* với tất cả 30 phân tử, vòng đặc cho propane và vòng rỗng cho butane. Mỗi lớp được bao nhiêu vòng, và là những loại nào?
- *(d)* Hãy đếm trong hình của bạn. Có đúng 60 phần trăm propane không?
- *(e)* Áp suất giảm xuống 4,2 bar, và không có gì bị lấy ra. Mỗi đầu của đoạn thẳng dịch về phía nào, và lớp nào lớn lên?
:::

::: exercise exr:fls-a-fourth-tank {level=2 kind=computation}
Hơi của bồn thứ ba trong @ex:fls-three-tanks là 12,5 mol với 91,9 phần trăm propane. Nó sang bồn thứ tư có 4,2 bar. Ở đó các tỉ số là 1,114 cho propane và 0,241 cho butane.

- *(a)* Chứng tỏ rằng một nửa của nó thành hơi.
- *(b)* Trong hơi có gì, và còn lại bao nhiêu mol propane?
- *(c)* Để có một mol hơi từ bồn thứ mười, bạn cần bao nhiêu mol nguyên liệu ban đầu?
- *(d)* Có người đổ chung chất lỏng của ba bồn đầu tiên. Trong 100 mol của hỗn hợp này có bao nhiêu propane? Vì sao đó là ý tồi, dù không mất đi thứ gì?
:::

::: exercise exr:fls-two-winters {level=2 kind=data}
Nước biển, mỗi kilôgam có 35 g muối, đóng băng chậm chậm và không có gì chảy đi. Nước muối cân bằng với nước đá có 72,5 g/kg ở −4 °C và 123,2 g/kg ở −8 °C [@notz2009].

- *(a)* Ở −4 °C, bao nhiêu phần là nước đá? Còn ở −8 °C?
- *(b)* Từ một kilôgam, mỗi lần còn lại bao nhiêu nước muối đặc?
- *(c)* Băng ấm trở lại từ −8 lên −4 °C. Chuyện gì xảy ra trong các túi?
- *(d)* Một tảng băng cắt ra có 6 g/kg. Người ta làm nó tan. Bao nhiêu kilôgam nước biển thì có nhiều muối bằng một kilôgam của tảng băng? Có uống được nước ấy không, nếu nước uống tốt có ít hơn 0,5 g/kg?
:::

::: exercise exr:fls-from-a-tank-to-a-line {level=2 kind=data views=true}
@fig:fls-problem-two-brines vẽ hai cái bồn làm nước ngọt, và ở dưới là thang độ muối của bồn A. Ba điểm trên thang là hơi nước, nguyên liệu và nước muối.

- *(a)* Kiểm tra độ muối của bồn A bằng một phép cân bằng.
- *(b)* Vẽ thang cho bồn B với ba điểm của nó.
- *(c)* Tìm phần hơi nước của cả hai bồn từ hai cánh tay.
- *(d)* Bồn thứ ba chỉ được biết qua thang của nó: hơi nước 0, nguyên liệu 50, nước muối 80 g/kg. Hãy vẽ cái bồn, và ghi các dòng của nó cạnh mũi tên, cho 1000 kg/h nguyên liệu.
- *(e)* Kĩ sư muốn lấy ngày càng nhiều hơi nước từ cùng một lượng nguyên liệu. Điểm của nước muối đi về phía nào? Có điểm dừng không?
:::

::: figure fig:fls-problem-two-brines {fig=t1-07-problem-two-brines width=1}
Hai cái bồn với những con số tự nghĩ ra. Các dòng tính bằng kg/h, muối tính bằng g/kg. Thang của bồn B còn trống.
:::

## Ba sao

::: exercise exr:fls-derive-the-split {level=3 kind=derivation}
Hãy suy ra @eq:fls-split mà không nhìn lại trang sách.

- *(a)* Viết phép cân bằng của một chất cho một mol nguyên liệu, rồi đặt $y_\mathrm{J} = K_\mathrm{J} x_\mathrm{J}$ vào.
- *(b)* Giải ra $x_\mathrm{J}$, và viết $y_\mathrm{J}$.
- *(c)* Vì sao $\sum y_\mathrm{J} - \sum x_\mathrm{J}$ phải bằng không? Chứng tỏ rằng đó chính là @eq:fls-split.
- *(d)* Có người chỉ dùng $\sum x_\mathrm{J} = 1$. Chứng tỏ rằng $\beta = 0$ *luôn* là nghiệm của phương trình này, với bất kì các $K$ nào. Vì sao điều đó gây phiền cho một chương trình?
:::

::: exercise exr:fls-only-one-answer {level=3 kind=derivation}
Gọi vế trái của @eq:fls-split là $f(\beta)$.

- *(a)* Chứng tỏ rằng khi $\beta$ đi từ 0 đến 1, không số hạng nào của tổng có mẫu số bằng không, nếu mọi $K_\mathrm{J}$ đều lớn hơn 0 và bạn để ý hai đầu.
- *(b)* Lấy đạo hàm của $f$. Nó mang dấu gì?
- *(c)* Vì sao từ 0 đến 1 có nhiều nhất một nghiệm?
- *(d)* Chứng tỏ rằng với những chất nằm trên đường thẳng, $f(0) \geq 0$ nói "áp suất không cao hơn bọt đầu tiên", còn $f(1) \leq 0$ nói "áp suất không thấp hơn giọt cuối cùng".
:::

::: exercise exr:fls-how-long-does-it-last {level=3 kind=estimation}
Một bình gas đun sôi được bao nhiêu lít nước? Đây là phép tính trên giấy.

- *(a)* Hãy đoán trước.
- *(b)* Một bình có 230 g gas, một phần tư là propane và còn lại là butane. Khi cháy mà nước trong khói vẫn ở thể hơi, 1 kg propane cho 46,3 MJ và 1 kg butane cho 45,7 MJ. Cả bình được bao nhiêu?
- *(c)* Bao nhiêu phần của số ấy vào được trong nước? Chọn một con số và bảo vệ nó.
- *(d)* Để nóng từ 10 lên 100 °C, 1 L nước cần bao nhiêu nhiệt? Vậy cả bình đun được bao nhiêu lít?
- *(e)* Đêm 0 °C, và lúc đầu bình có 30 phần trăm propane và 70 phần trăm butane. Hãy dùng @fig:fls-cartridge-empties: ở mực nước biển, câu trả lời của bạn thay đổi thế nào?
:::

::: exercise exr:fls-packed-tighter {level=3 kind=context}
**Có thể đúng không?** Một người bán hàng nói: "Gas mùa đông của chúng tôi có áp suất cao hơn vì nó được nén chặt hơn trong bình."

- *(a)* Phía trên chất lỏng trong bình gas là cái gì, và áp suất của nó phụ thuộc vào đâu?
- *(b)* Hai bình có cùng một hỗn hợp, một bình đầy ba phần tư, một bình đầy một nửa. Ở 0 °C, bình nào có áp suất cao hơn?
- *(c)* Nhà sản xuất có thể đã thay đổi điều gì?
- *(d)* Hãy nêu một số đo phân xử được giữa bạn và người bán hàng, và nói ai được phép đo nó.
- *(e)* Một bình gas nạp chất lỏng đầy đến miệng thì có gì không hay? Hãy nghĩ đến một ngày nóng.
:::

::: exercise exr:fls-more-than-all {level=3 kind=computation}
**Tìm chỗ hỏng.** Một chương trình giải @eq:fls-split cho hỗn hợp nửa propane nửa butane ở 20 °C và 3,0 bar. Nó in ra $\beta = 1{,}35$.

- *(a)* Kiểm tra rằng con số này là nghiệm của phương trình.
- *(b)* Nó ứng với những $x$ và $y$ nào? Chúng có cộng lại bằng 1 không, và phép cân bằng có khép kín không?
- *(c)* Vậy mọi thứ đều ổn, chỉ trừ việc 135 phần trăm nguyên liệu là hơi. Thế thật ra trong bồn có gì?
- *(d)* Cũng chương trình ấy in ra một số nhỏ hơn 0 ở 5,5 bar. Con số đó có nghĩa gì?
- *(e)* Viết một dòng mà chương trình nên kiểm tra trước khi bắt đầu.
:::
