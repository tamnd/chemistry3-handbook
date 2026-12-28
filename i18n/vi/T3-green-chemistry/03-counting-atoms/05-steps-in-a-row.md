---
title: Nhiều bước nối nhau
source: content/T3-green-chemistry/03-counting-atoms/05-steps-in-a-row.md
source_hash: b256d958
translator: agent:vi-2026-12
reviewed_by: ""
---

Hiếm khi người ta làm ra một loại thuốc chỉ trong một bước. Sản phẩm của bước thứ nhất là chất phản ứng của bước thứ hai, và cứ thế cho đến khi cái chai cuối cùng đầy. Mỗi bước có thùng rác riêng. Bao nhiêu thùng rác thuộc về một kilôgam của sản phẩm *cuối cùng*?

## Ba thùng rác, một cái chai {#sec:cta-add-the-steps}

Có lẽ ý đầu tiên của bạn là cộng các hệ số E. Hãy thử trên con đường ngắn nhất có thể có.

::: example ex:cta-two-steps (Năm với năm không phải là mười)
Bước thứ nhất của một con đường tự nghĩ ra có $E = 5$. Bước thứ hai cũng có $E = 5$. Để được một kilôgam sản phẩm cuối, bước thứ hai lấy 1,2 kg sản phẩm của bước thứ nhất. Hãy tìm E của cả con đường.

Hãy đoán trước. Là 5, là 10, hay là một số khác?

*Phép tính.* Bước thứ hai làm ra 1 kg sản phẩm và 5 kg chất thải. Để phục vụ nó, bước thứ nhất phải làm ra 1,2 kg chứ không phải 1 kg. Vậy thùng rác thứ nhất nhận
$$ 5 \times \qty{1.2}{}\ \text{kg} = \qty{6.0}{}\ \text{kg}. $$
Cả hai thùng cộng lại chứa $6{,}0 + 5{,}0 = 11{,}0$ kg cho một kilôgam sản phẩm cuối, và $E = 11$.

*Thử lại ở cổng.* Bước thứ nhất lấy vào $1{,}2 + 6{,}0 = 7{,}2$ kg. Bước thứ hai lấy vào 6 kg, nhưng 1,2 kg trong số đó đến từ bước thứ nhất chứ không đi qua cổng. Vậy người ta mua $7{,}2 + 4{,}8 = 12{,}0$ kg. Một kilôgam là sản phẩm, 11 kilôgam là chất thải.

*Nhìn lại.* Bước thứ nhất phải làm nhiều hơn bạn nghĩ một chút, vì một phần sản phẩm của nó về sau bị mất. Một bước đứng càng sớm thì càng hay gặp chuyện ấy.
:::

Vậy quy tắc rất đơn giản. Trước khi cộng các thùng rác, hãy hỏi mỗi bước phải làm ra bao nhiêu cho *một kilôgam ở cuối đường*.

::: figure fig:cta-river {fig=t3-03-route-as-a-river width=1}
Một con đường ba bước. Mỗi đống thuộc về một kilôgam sản phẩm cuối. Bước thứ nhất làm ra 1,5 kg, bước thứ hai 1,2 kg, bước thứ ba 1 kg. Mọi ô vuông có cùng một tỉ lệ.
:::

::: theorem thm:cta-steps-add (Các thùng rác của một con đường cộng lại) {lean="none: cộng các cân bằng vật chất của từng bước; các sản phẩm ở giữa triệt tiêu"}
Một con đường có các bước $1, 2, \ldots, k$. Để được một kilôgam sản phẩm cuối, bước $i$ làm ra $m_i$ kilôgam sản phẩm của riêng nó, nên $m_k = 1$. Xét riêng, bước $i$ có hệ số E là $E_i$. Nếu mỗi sản phẩm ở giữa đi hết vào một bước sau thì
$$ E = E_1 m_1 + E_2 m_2 + \ldots + E_k m_k. $$ {#eq:cta-steps-add}
:::

*Vì sao.* Bước $i$ làm ra $m_i$ kilôgam, và mỗi kilôgam đi kèm $E_i$ kilôgam chất thải. Vậy thùng rác của nó chứa $E_i m_i$. Các thùng đứng cạnh nhau, không có gì nằm trong hai thùng cùng một lúc, nên khối lượng của chúng cộng lại. Chỉ có thế.

Với con đường của @fig:cta-river, hệ số E của các bước là 2, 5 và 3. Tổng là $2 \times 1{,}5 + 5 \times 1{,}2 + 3 \times 1 = 3 + 6 + 3 = 12$. Hãy để ý rằng bước ở giữa làm ra một nửa chất thải. Nên bắt đầu từ thùng rác ấy.

Sheldon viết quy tắc này thành một tổng trơn, $E_1 + E_2 + E_3$ [@sheldon2018]. Điều này cũng đúng, nếu cả ba con số *đã* được tính cho một kilôgam sản phẩm cuối. Khi đọc một tổng như thế, hãy xem người ta muốn nói kilôgam nào.

## Cái gì không được tính hai lần {#sec:cta-counted-twice}

Vì sao ta cộng các thùng rác chứ không cộng phần đi vào? Với PMI, cũng phép cộng ấy cho kết quả sai.

::: figure fig:cta-counted-twice {fig=t3-03-counted-twice width=1}
Con đường của ví dụ, cộng ở các cửa. 1,2 kg sản phẩm thứ nhất cũng đi qua cửa thứ hai, nhưng chúng không hề đi qua cổng lần thứ hai.
:::

Bước thứ nhất lấy vào 7,2 kg, bước thứ hai 6 kg. Tổng là 13,2 kg. Nhưng người ta chỉ mua 12 kg. 1,2 kg ở giữa bị tính hai lần: một lần trong 7,2 kg, là những nguyên tử có người đã mua, và một lần nữa làm chất phản ứng của bước 2. Thùng rác thì không thể mắc lỗi này, vì một kilôgam chỉ nằm trong một thùng. Vậy hãy cộng chất thải, và cuối cùng tìm PMI từ $E + 1$.

Có một cách làm E nhỏ đi mà chất thải không bớt một gam nào. Hãy *mua* sản phẩm thứ nhất của một hãng khác. Khi ấy cổng của bạn chỉ thấy bước thứ hai, và E giảm từ 11 xuống 5. 6 kg kia vẫn còn đó. Chúng nằm sau một hàng rào khác. Vì lí do ấy, Sheldon đòi hỏi một con đường phải bắt đầu từ những thứ mua được với giá rẻ ở khắp nơi, và chất thải của một sản phẩm trung gian mua về phải được cộng vào bảng cân đối [@sheldon2018]. Chương 10 làm cả một phương pháp từ câu hỏi này: bảng cân đối bắt đầu ở đâu?

## Hai con đường đến một viên thuốc {#sec:cta-two-roads}

Đây là một cặp có thật. Ibuprofen là một loại thuốc giảm đau, và rất có thể trong nhà bạn có một ít. Con đường cũ đến nó có sáu bước. Năm 1992 một nhà máy bắt đầu làm việc theo một con đường khác chỉ có ba bước, và năm 1997 cơ quan môi trường của Hoa Kỳ trao giải cho con đường ấy [@epaaward1997]. Ta không cần biết gì về các bước. Tổng của tất cả các công thức là đủ.

::: example ex:cta-two-routes (Sáu bước và ba bước)
Một mol ibuprofen nặng 206,3 g. Trên con đường cũ, công thức của tất cả các chất phản ứng cộng lại là 515,0 g cho một mol ibuprofen, trên con đường năm 1992 là 266,3 g. Hãy lấy hiệu suất 90 phần trăm cho mỗi bước. Đây là số tròn của chúng tôi, không phải số của một nhà máy. Hãy so sánh hai con đường.

*Mức tiết kiệm nguyên tử.* $206{,}3/515{,}0 = 40{,}1$ phần trăm, và $206{,}3/266{,}3 = 77{,}5$ phần trăm.

*Hiệu suất của tất cả các bước.* $0{,}9^6 = 53{,}1$ phần trăm, và $0{,}9^3 = 72{,}9$ phần trăm.

*Phần đi vào cho một kilôgam.* Nếu mọi chất phản ứng đều đi vào ở bước thứ nhất thì đó là
$$ \frac{1}{\qty{0.401}{} \times \qty{0.531}{}} = \qty{4.70}{}\ \text{kg}, \qquad \frac{1}{\qty{0.775}{} \times \qty{0.729}{}} = \qty{1.77}{}\ \text{kg}. $$
Vậy $E = 3{,}70$ và $E = 0{,}77$, không tính dung môi và nước.

*Nhìn lại.* Con đường mới thắng hai lần: ít nguyên tử ra đi hơn, và ít bước đánh mất thứ gì hơn. Nhưng hai khối lượng ấy là giới hạn trên. Một chất phản ứng đi vào ở bước thứ năm chỉ gặp phần mất của hai bước cuối. Nếu mỗi bước lấy một phần chất phản ứng bằng nhau thì ta tìm được 3,67 và 1,60 kg. Thứ tự vẫn thế, các con số thì không. Trong cả hai cách tính, con đường mới cần chưa đến một nửa lượng chất phản ứng.
:::

::: figure fig:cta-two-circles {fig=t3-03-two-circles width=1}
Chất thải của hai con đường cho một kilôgam ibuprofen. Diện tích là khối lượng. Đây là giới hạn trên, với 90 phần trăm cho mỗi bước, không tính dung môi và nước.
:::

Cơ quan ấy đưa ra những phần gần như thế: dưới 40 phần trăm cho con đường cũ, và khoảng 80 phần trăm cho con đường mới [@epaaward1997]. Và họ thêm một con số thứ ba, 99 phần trăm. Con số này từ đâu ra? Bạn sẽ thấy câu trả lời ở @sec:cta-same-salt.

Con đường mới có xanh hơn không? Với đường ranh giới này và kilôgam này, nó làm ra ít chất thải hơn. Ta chưa hỏi đến dung môi, nhiệt và kim loại. Chương 10 đặt tất cả vào một bảng.

## Một hàng hay hai nhánh {#sec:cta-two-arms}

Còn một cách tiết kiệm nữa, và nó không thay đổi phản ứng nào. Nó chỉ thay đổi *thứ tự*.

::: figure fig:cta-arms {fig=t3-03-straight-and-branched width=1}
Bảy mảnh bằng nhau được ghép trong sáu bước, mỗi bước có hiệu suất 90 phần trăm. Bên trên, lần lượt từng mảnh. Bên dưới, trong hai nhánh gặp nhau ở cuối. Con số ở mỗi mảnh cho biết nó phải sống qua bao nhiêu bước.
:::

Trong một hàng, hai mảnh đầu đi qua cả sáu bước, và chỉ $0{,}9^6 = 53$ phần trăm của chúng đến nơi. Với hai nhánh, không mảnh nào đi qua nhiều hơn bốn bước, và mảnh kém may nhất đến nơi với $0{,}9^4 = 66$ phần trăm. Số bước vẫn như thế. Nhưng phần mất rơi vào những thứ nhỏ hơn: khi một chiếc bình bị đổ ở cuối một nhánh ngắn, một nửa công việc vẫn an toàn ở nhánh kia.

Còn khối lượng? Để được một kilôgam ở cuối, bên trên phải cho vào 1,53 kg các mảnh, bên dưới 1,38 kg. E giảm từ 0,53 xuống 0,38, chỉ nhờ vẽ con đường theo cách khác. Những người lập kế hoạch cho các con đường dài tìm những nhánh như thế trước tiên, và @sec:yld-five-steps chỉ ra cùng một điều mà chỉ dùng hiệu suất.

::: figure fig:cta-check-steps {fig=t3-03-check-add-the-steps width=1}
Một con đường hai bước, và ba cách cộng. Hai cách trong đó sai.
:::

::: check chk:cta-steps (Tự kiểm tra)
1. Tổng nào trong ba tổng ở @fig:cta-check-steps cho hệ số E của con đường? Hai tổng kia sai ở đâu?
2. Hãy tìm PMI của con đường, và thử lại ở cổng.
3. Bây giờ hãng của bước 2 mua sản phẩm thứ nhất. Hãng ấy có thể in ra E nào, và những chữ nào phải đứng cạnh con số?
:::
