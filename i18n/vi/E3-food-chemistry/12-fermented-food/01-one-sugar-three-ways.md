---
title: Một loại đường, ba con đường
source: content/E3-food-chemistry/12-fermented-food/01-one-sugar-three-ways.md
source_hash: 0478c97c
translator: agent:vi-2026-12
reviewed_by: ""
---

Một tế bào nấm men và một tế bào vi khuẩn của sữa gặp cùng một phân tử: glucose. Cả hai đều đói. Một giờ sau, quanh nấm men có cồn và khí, còn quanh vi khuẩn có acid. Thức ăn thì như nhau. Vậy cái gì khác nhau?

## Cùng một điểm xuất phát, ba điểm đến {#sec:mbc-three-ends}

Điểm xuất phát không khác. Cả hai tế bào cắt glucose thành hai nửa, mỗi nửa ba nguyên tử carbon, qua mười bước nhỏ. Hai nửa ấy tên là *pyruvate*. Trên đường đi, mỗi glucose cho tế bào hai phân tử ATP, thứ tiền lẻ mà các tế bào dùng để trả. Nó cũng nhường hydrogen, và một chất mang nhận lấy.

Từ đây các con đường tách ra. Chất mang phải trút bỏ hydrogen của mình, nếu không dây chuyền sẽ dừng (@def:fer-redox-balance). Có ba chỗ để trút.

::: figure fig:mbc-three-ways {fig=e3-12-one-sugar-three-ways width=1}
Một glucose, và ba con đường kể từ pyruvate. Tế bào đi đường nào thì tuỳ vào các enzyme của nó và vào oxygen quanh nó.
:::

*Con đường thứ nhất.* Hydrogen trở lại pyruvate, và sản phẩm là lactic acid. Không có gì bay đi. Vi khuẩn trong sữa làm thế, và cơ bắp lúc gấp gáp cũng làm thế.

::: law law:mbc-lactic (Một glucose, hai lactic acid) {evidence=lab:mbc-atom-cards lean="none: sự cân bằng nguyên tử, đếm trong bài thực hành"}
$$ \ce{C6H12O6 -> 2 C3H6O3} $$ {#eq:mbc-lactic}

Tế bào nào chỉ làm ra lactic acid thì được hai phân tử chất này từ một glucose.
:::

*Con đường thứ hai.* Trước hết, một enzyme cắt carbon dioxide ra khỏi pyruvate. Phần còn lại nhận hydrogen và thành ethanol. Nấm men làm thế.

::: law law:mbc-alcohol (Một glucose, hai cồn và hai khí) {evidence=lab:mbc-atom-cards lean="none: sự cân bằng nguyên tử, đếm trong bài thực hành"}
$$ \ce{C6H12O6 -> 2 C2H5OH + 2 CO2} $$ {#eq:mbc-alcohol}

Tế bào nào chỉ làm ra cồn thì được hai phân tử ethanol và hai phân tử carbon dioxide từ một glucose.
:::

*Con đường thứ ba.* Nếu có oxygen, và tế bào có đủ enzyme cho việc này, thì hydrogen đến với oxygen và thành nước. Cả sáu nguyên tử carbon ra đi dưới dạng $\ce{CO2}$:

$$ \ce{C6H12O6 + 6 O2 -> 6 CO2 + 6 H2O} $$ {#eq:mbc-all-the-way}

Bạn đang thở ra chất khí của con đường thứ ba này trong lúc đọc. Vi sinh vật trong thức ăn thường không được chọn. Giữa khối bột nhào hay dưới đáy lọ có ít oxygen, và chẳng mấy chốc thì không còn chút nào.

## Hãy đếm carbon {#sec:mbc-count-carbon}

Một glucose có sáu nguyên tử carbon, và không nguyên tử nào mất đi. Vậy chỉ một câu hỏi hay là đủ để phân loại mọi con đường. Sáu nguyên tử ấy ở đâu?

::: figure fig:mbc-carbon-count {fig=e3-12-carbon-count width=1}
Sáu nguyên tử carbon, và chỗ của chúng ở cuối mỗi con đường. Chấm đen ở lại trong chất lỏng. Vòng tròn rỗng bay đi dưới dạng khí.
:::

Trên con đường đến lactic acid, cả sáu ở lại. Vì thế sữa chua không có bọt khí. Trên con đường đến cồn, hai trong sáu bay đi, tức là một phần ba. Trên con đường có oxygen, cả sáu bay đi.

::: example ex:mbc-one-gram (Một gam glucose)
*Từ 1,00 g glucose, nhiều nhất thì có bao nhiêu lactic acid, hoặc bao nhiêu cồn và khí? Các khối lượng mol là 180,2; 90,1; 46,1 và 44,0 g/mol.*

1,00 g là $1{,}00/180{,}2 = \qty{5.55e-3}{mol}$. Mỗi glucose cho hai phân tử của mọi thứ, vậy là $\qty{1.11e-2}{mol}$. Tức là

$$ \qty{0.0111}{} \times \qty{90.1}{} = \qty{1.00}{g}\ \text{lactic acid} $$

trên con đường thứ nhất, còn trên con đường thứ hai là

$$ \qty{0.0111}{} \times \qty{46.1}{} = \qty{0.51}{g}\ \text{cồn}, \qquad \qty{0.0111}{} \times \qty{44.0}{} = \qty{0.49}{g}\ \text{khí}\ \ce{CO2}. $$

Ở 25 °C và 1 bar, khí ấy chiếm $0{,}0111 \times 24{,}8 = \qty{0.275}{L}$.

*Kiểm tra.* 0,51 g và 0,49 g lại thành 1,00 g. Còn lactic acid thì cộng lại phải đúng bằng khối lượng của glucose, vì hai phân tử của nó có cùng các nguyên tử như một glucose.
:::

## Những con số cho carbon {#sec:mbc-numbers-of-carbon}

Ở đây có thứ bị oxi hoá và có thứ bị khử, dù trong hai con đường đầu không có oxygen nào tham gia. Số oxi hoá cho thấy điều đó. Trong glucose, các nguyên tử carbon có số oxi hoá trung bình là 0. Trong lactic acid, $\ce{C3H6O3}$, cũng là 0. Tính tổng thì không có gì thay đổi, và electron chỉ di chuyển bên trong phân tử: một đầu của lactic acid bị oxi hoá nhiều hơn, đầu kia ít hơn.

Trên con đường thứ hai thì điều đó lộ rõ. Carbon trong $\ce{CO2}$ có +4. Hai carbon trong ethanol, $\ce{C2H6O}$, có trung bình −2. Hai lần +4 và bốn lần −2 cộng lại bằng 0. Những electron mà khí bỏ lại nằm trong cồn. Vì vậy cồn cháy tốt đến thế. Nó đã nhận nhiều hơn phần electron của mình.

Sự lên men chỉ có thể chuyển electron từ mẩu thức ăn này sang mẩu khác. Nó không có chỗ nào ở bên ngoài để gửi chúng đi (@law:fer-books-close).

## Tế bào được lợi gì {#sec:mbc-what-it-gains}

Hai ATP cho mỗi glucose là ít. Khi có oxygen, tế bào được khoảng 30 (@sec:fer-the-price).

::: figure fig:mbc-energy {fig=e3-12-energy-of-three-ways width=1}
Năng lượng của một mol glucose, 2883 kJ, đi về đâu. Phần đậm được giữ lại trong ATP. Phần nhạt đã tiêu mất mà tế bào không giữ được. Phần chỉ có viền vẫn còn nằm trong lactic acid hay trong cồn. Tính với năng lượng Gibbs ở điều kiện chuẩn, và với 30,5 kJ cho mỗi mol ATP.
:::

Trong @fig:mbc-energy, hai thanh đầu cho thấy tế bào giữ được rất ít. Hơn chín phần mười năng lượng lại đi ra khỏi tế bào, nằm trong acid hay trong cồn. Để làm cùng một việc, một tế bào như thế phải lấy vào lượng đường nhiều gấp khoảng mười lăm lần (@ex:fer-fifteen-times).

Với thức ăn của ta, đây là điểm chính. Vi sinh vật nào kiếm được ít từ mỗi phân tử thì phải xử lí rất nhiều phân tử. Một số ít tế bào làm đổi khác cả một thùng sữa trong một đêm. Nếu chúng có oxygen và đủ enzyme cho nó, thì sẽ có ít sản phẩm hơn và nhiều tế bào hơn.

Chúng được lợi gì? Chúng sống được ở nơi không có không khí. Và thứ chúng vứt ra làm hại những loài khác. Ít vi sinh vật mọc tốt trong acid hay giữa cồn. Tế bào không tính trước điều đó. Nhưng những tế bào mà chất thải đuổi được kẻ khác thì giữ đường cho riêng mình, và hôm sau chúng đông hơn.

## Một từ, hai nghĩa {#sec:mbc-two-meanings}

Trong sinh học của tế bào, *lên men* là một cách lấy năng lượng mà không cần oxygen. Thức ăn nhường electron, và chính các mẩu của thức ăn ấy nhận chúng (@def:nrg-fermentation). Theo nghĩa này, chỉ hai con đường đầu là sự lên men.

Trong bếp và trong nhà máy, từ này rộng hơn. Năm 2021, một nhóm nhà nghiên cứu làm việc với những thức ăn như thế đã viết ra định nghĩa. Thực phẩm lên men là "thực phẩm được làm ra nhờ sự phát triển mong muốn của vi sinh vật và nhờ enzyme biến đổi các thành phần của thực phẩm" [@marco2021]. Theo nghĩa này thì giấm là đồ lên men, dù vi khuẩn của nó cần nhiều oxygen. Bước đầu tiên của nước tương cũng thế, ở đó nấm mốc mọc giữa không khí.

Chữ *mong muốn* trong câu ấy không phải là hoá học. Cùng một acid trong cùng một thứ sữa, nhà này gọi là sữa chua, nhà kia coi là sữa hỏng. Điều đó không có nghĩa là với cơ thể thì hai thứ như nhau. Loài vi sinh vật nào đã mọc mới là khác biệt đáng kể, và không ai nhìn thấy nó.

Sách này dùng nghĩa rộng trong tên của chương. Khi cần phân biệt, chúng tôi viết "không có oxygen" hoặc "có oxygen".

::: check chk:mbc-ways
Hãy nhìn @fig:mbc-check-way. Trong bốn cái lọ, người ta chỉ đo các sản phẩm. Trong mỗi lọ, đường đã đi con đường nào?

1. Có lactic acid và không có khí.
2. Có cồn và khí, cứ một phân tử cồn thì có một phân tử khí.
3. Có khí và nước, không có acid và không có cồn.
4. Có lactic acid, cồn và khí, số phân tử của mỗi chất bằng nhau.
:::

::: figure fig:mbc-check-way {fig=e3-12-check-which-way width=1}
Bốn cái lọ và những gì tìm thấy trong mỗi lọ. Các vòng tròn đếm số phân tử cho một glucose.
:::

**Nhìn lại.** Glucose bị cắt thành hai nửa, rồi có ba con đường mở ra. Lactic acid giữ cả sáu nguyên tử carbon. Cồn để một phần ba bay đi dưới dạng khí. Khi có oxygen thì tất cả bay đi. Không có oxygen, tế bào kiếm được ít năng lượng từ mỗi phân tử đường, và vì thế nó làm ra nhiều acid hay nhiều cồn đến vậy. Ở mục sau, con đường thứ nhất gặp protein của sữa.
