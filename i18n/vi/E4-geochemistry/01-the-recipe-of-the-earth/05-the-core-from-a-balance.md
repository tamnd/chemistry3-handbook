---
title: Tìm ra lõi bằng một phép cân bằng
source: content/E4-geochemistry/01-the-recipe-of-the-earth/05-the-core-from-a-balance.md
source_hash: 017b063b
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn đi chợ về. Hoá đơn ghi 3 kg trái cây. Trên bàn có 2 kg. Cái túi vẫn còn buộc kín. Bạn biết trong túi nặng bao nhiêu, mà không ai phải mở nó ra.

## Một ẩn số {#sec:wtc-one-unknown}

@fig:wtc-one-unknown đặt cái túi của bạn cạnh Trái Đất.

::: figure fig:wtc-one-unknown {fig=e4-01-the-balance-with-one-unknown width=1}
Một hoá đơn, một cái bàn và một cái túi buộc kín. Bên dưới là chuyện tương tự với sắt của Trái Đất. Cái gì toàn thể có, mà phần ta nhìn thấy không có, thì phải nằm trong phần ta không nhìn thấy.
:::

Để tìm ra lõi, ta chỉ cần chừng ấy. Đây không phải phỏng đoán, cũng không phải mẹo. Nếu biết toàn thể và biết mọi phần trừ một, bạn biết phần cuối cùng. Câu hỏi duy nhất là bạn biết những phần kia chắc đến đâu.

Trước hết là một cái tên cho phần ta nhìn thấy. Lớp manti và lớp vỏ gộp lại là đá, và khoáng vật của chúng là silicate. Kim loại không nằm trong đó.

::: definition def:wtc-bulk-silicate-earth (Phần silicate của Trái Đất) {lean="none: một định nghĩa bằng lời, không có gì để chứng minh"}
**Phần silicate của Trái Đất** là cả Trái Đất trừ lõi: lớp manti, lớp vỏ, biển và không khí, trong ý nghĩ được trộn đều làm một. Nó giữ 67,5 phần trăm khối lượng của Trái Đất.
:::

Điểm mấu chốt là "trong ý nghĩ được trộn đều". Riêng lớp vỏ là một mẫu kém, như bạn đã thấy. Nó chiếm chưa đến một phần trăm khối lượng Trái Đất, và nó là thứ thoát ra khỏi lớp manti khi một ít của lớp này nóng chảy. Chương 4 kể việc ấy diễn ra thế nào. Muốn biết phần silicate của Trái Đất, bạn cần đá của lớp manti, và một ít đá ấy lộ ra trong các dãy núi và núi lửa. Oxide sắt trong chúng là 8,1 phần trăm, gần như nơi nào cũng thế [@sossi2025]. Tính riêng sắt, bỏ oxygen ra, đó là 6,3 phần trăm.

Bây giờ đến phép cân bằng. Gọi $x$ là phần khối lượng nằm trong lõi, và $w$ là phần của một nguyên tố trong mỗi phần. Khối lượng sắt trong toàn thể là tổng của hai phần:

$$ w_\mathrm{Earth} = x\,w_\mathrm{core} + (1 - x)\,w_\mathrm{mantle} . $$ {#eq:wtc-balance}

Bạn đã quen phương trình này. Đó là phép cân bằng của @def:mbl-mass-balance, với một dòng cho toàn thể và hai dòng cho hai phần. Ở đây các chỉ số tiếng Anh nghĩa là: Earth, cả Trái Đất; core, lõi; mantle, lớp manti. Hãy xoay phương trình lại để tìm ẩn số:

$$ w_\mathrm{core} = \frac{w_\mathrm{Earth} - (1 - x)\,w_\mathrm{mantle}}{x} . $$ {#eq:wtc-core}

## Phần còn lại nằm trong lõi {#sec:wtc-the-rest}

::: example ex:wtc-iron-in-the-core (Sắt của lõi)
*Trái Đất có 32,68 phần trăm sắt, lớp manti có 6,30 phần trăm, và lõi chiếm 32,5 phần trăm khối lượng [@sossi2025]. Trong lõi có bao nhiêu sắt?*

Hãy lấy 1000 kg Trái Đất, vì như thế bạn đếm được bằng kilôgam.

- Trong toàn thể có 326,8 kg sắt.
- 675 kg là lớp manti và lớp vỏ. Chúng giữ $675 \times 0{,}0630 = 42{,}5$ kg sắt.
- Vậy lõi giữ $326{,}8 - 42{,}5 = 284{,}3$ kg.
- Lõi nặng 325 kg. Phần sắt trong nó là $284{,}3/325 = 0{,}875$.

Lõi có 87,5 phần trăm là sắt. Và nó giữ $284{,}3/326{,}8 = 0{,}870$ toàn bộ sắt, tức 87 phần trăm.

*Kiểm tra bằng phương trình.* $(32{,}68 - 0{,}675 \times 6{,}30)/0{,}325 = 87{,}5$ phần trăm.
:::

Vậy đây là câu trả lời cho phần dự đoán. Hơn bốn phần năm toàn bộ sắt nằm trong lõi. Bạn có thể đếm trong @fig:wtc-where. Thứ sắt bạn cầm trên tay, mọi mỏ sắt, mọi cây cầu, và toàn bộ sắc đỏ của đất, đều thuộc về phần nhỏ còn lại. Bạn đã đoán ít hơn? Phần lớn chúng ta chỉ nghĩ đến thứ sắt mình nhìn thấy.

::: figure fig:wtc-where {fig=e4-01-where-the-iron-lies width=1}
Nơi cất giữ 100 kg sắt của Trái Đất. Được tính trong @ex:wtc-iron-in-the-core. Lớp vỏ có khối lượng nhỏ đến mức không nhìn thấy phần của nó.
:::

Phép tính ấy dùng được cho mọi nguyên tố mà ta biết cả trong toàn thể lẫn trong lớp manti.

::: example ex:wtc-nickel (Còn nickel?)
*Cả Trái Đất có 1,87 phần trăm nickel [@sossi2025]. Lớp manti chỉ có một ít. Nếu dồn hết nickel vào lõi thì lõi có bao nhiêu?*

$$ w_\mathrm{Ni} = \frac{\qty{1.87}{%}}{\qty{0.325}{}} = \qty{5.8}{%} . $$

*Kiểm tra bằng một hòn đá từ trời.* Trong lõi có $87{,}5/5{,}8 = 15$ phần sắt ứng với một phần nickel. Chondrite CI có $18{,}5/1{,}118 = 16{,}5$. Hai con số gần nhau, và phải như thế, vì cả hai kim loại đều đã đi vào lõi. Còn các thiên thạch sắt, lõi của những thiên thể nhỏ, có từ 5 phần trăm nickel trở lên. Lõi của ta đứng cạnh chúng thì hợp lắm.
:::

## Con số 32,68 từ đâu ra? {#sec:wtc-where-from}

*Bây giờ hãy khắt khe. Chưa ai phân tích cả Trái Đất. Ai bảo rằng nó có 32,68 phần trăm sắt?*

Đây là chỗ yếu của phép cân bằng, và bạn hỏi như thế là tốt. Con số đến từ vật liệu xây dựng. Người ta lấy những nguyên tố ở lại trong đá và không bay đi, như magnesium và nhôm, đo chúng trong đá của lớp manti, rồi nhân chondrite lên theo một tỉ lệ cho đến khi các nguyên tố này khớp. Sau đó họ chỉnh lại bằng nhiều nguyên tố hơn.

Hãy tự làm một phép tính thô. Trong một chondrite CI có $18{,}5/9{,}56 = 1{,}94$ phần sắt ứng với một phần magnesium. Cả hai đều không phải chất khí. Magnesium không đi vào kim loại. Trái Đất có 15,78 phần trăm magnesium [@sossi2025]. Vậy nếu tỉ số ấy vẫn như thế, Trái Đất có $1{,}94 \times 15{,}78 = 30{,}5$ phần trăm sắt, và lõi có 81 phần trăm.

Vậy: 87,5 phần trăm theo cách này, 81 theo cách kia. Cũng bài báo năm 2025 ấy, trong một bảng khác, có một giá trị thứ hai cho cả Trái Đất, 33,5 phần trăm. Nó cho 90. *Con số nào đúng?* Ta không biết rõ hơn thế này: lõi có từ 80 đến 90 phần trăm sắt. Mọi cách đều nói hơn bốn phần năm, và không cách nào nói một nửa.

Nếu lõi lớn hơn hay nhỏ hơn ta nghĩ thì sao? Sóng cho biết kích thước của nó chính xác đến vài kilômét, nên với Trái Đất thì $x$ là một con số tốt. Nhưng với một hành tinh không có máy đo thì không. Hãy thử trong @fig:wtc-core-from-the-rest.

::: figure fig:wtc-core-from-the-rest {fig=e4-01-core-from-the-rest width=1 interactive=core-from-the-rest}
Sắt trong lõi theo phần khối lượng nằm trong lõi, từ @eq:wtc-core với các con số của Trái Đất. Chấm tròn là Trái Đất với cái lõi đo được. Trên trang web, bạn có thể thay đổi phần khối lượng ấy. Bên trái đường nét đứt, lõi sẽ cần hơn 100 phần trăm.
:::

Trong hình này có một ranh giới. Nếu lõi chỉ chiếm 25 phần trăm khối lượng, nó sẽ cần 112 phần trăm sắt. Không thể như thế. Vậy phép cân bằng còn cho ta biết những cái lõi nào là *không thể*. Một cái lõi toàn sắt cần chiếm $(32{,}68 - 6{,}30)/(100 - 6{,}30) = 28{,}2$ phần trăm. Không có Trái Đất nào theo công thức này mà lõi nhỏ hơn thế.

## Phần nhẹ là gì? {#sec:wtc-light-part}

Sắt 87,5 và nickel 5,8 cộng lại là 93,3 phần trăm. Còn 6,7 phần trăm. Phép tính có lỗ hổng, hay trong lõi còn có thứ khác?

Sóng trả lời từ một phía khác. Lõi ngoài có khối lượng riêng thấp hơn 5 đến 10 phần trăm so với sắt ở cùng áp suất và nhiệt độ [@wikipediaoutercore2026]. Sắt có nickel thì quá nặng. Có thứ gì đó nhẹ đã tan trong nó. @fig:wtc-light-part nêu các ứng viên.

::: figure fig:wtc-light-part {fig=e4-01-what-is-the-light-part width=1}
Các ứng viên cho phần nhẹ của lõi ngoài. Các con số là những giá trị có trong tài liệu khoa học đến năm 2023, theo danh sách của nguồn [@wikipediaoutercore2026]. Chưa có gì được quyết định.
:::

Ta có vài ứng viên và chưa có phán quyết. Lưu huỳnh gắn với sắt, hạt pyrite nào cũng cho thấy điều đó. Nhưng lưu huỳnh cũng dễ bay đi, và có lẽ Trái Đất chưa bao giờ nhận được nhiều. Silicon và oxygen thì có bao nhiêu cũng được. Nhưng chúng có chịu đi vào kim loại không? Điều đó tuỳ vào nhiệt độ và áp suất vào cái ngày lõi hình thành. Để tìm hiểu, người ta ép những mẫu nhỏ giữa hai viên kim cương. Hydrogen và carbon cũng có trong danh sách.

Hãy xem đây là loại câu hỏi nào. Phép cân bằng đã cho ta biết còn thiếu *bao nhiêu*. Nó không thể nói đó *là gì*, vì ứng viên nào cũng lấp được cùng một khoảng trống. Muốn biết "là gì", ta cần một phép đo khác.

::: remark rem:wtc-balance-limits (Điều mà phép cân bằng không biết)
Phép cân bằng biết trong túi buộc kín có bao nhiêu. Nó không biết các thứ đã vào đó bằng cách nào, khi nào, hay vì sao. Và câu trả lời của nó nhận lấy sai sót của mọi phần khác: hoá đơn sai thì cái túi cũng sai.
:::

::: check chk:wtc-balance-a-loaf
@fig:wtc-check-loaf làm cùng phép tính ấy với một ổ bánh mì.

1. Trong ruột bánh, phần mềm ở bên trong, có bao nhiêu muối?
2. Người làm bánh đã nhầm, và trong bột chỉ có 15 g muối. Bây giờ câu trả lời là bao nhiêu? Nó đã thay đổi bao nhiêu phần trăm?
3. Bạn rút ra điều gì cho lõi Trái Đất?

::: figure fig:wtc-check-loaf {fig=e4-01-check-balance-a-loaf width=1}
Một ổ bánh mì với công thức tự nghĩ ra, dùng cho câu tự kiểm tra.
:::
:::

Bây giờ bạn tìm được thành phần của một thứ chưa ai chạm tới, và gọi tên được những điều bạn đã phải giả định. *Cách này có dùng được cho các hành tinh khác không?*
