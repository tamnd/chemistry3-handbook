---
title: Hai con số quyết định
source: content/B2-metabolism-and-bioenergetics/02-free-energy-in-a-cell/01-two-numbers-decide.md
source_hash: b2ac1519
translator: agent:vi-2026-12
reviewed_by: ""
---

## Nó đang ở đâu, và nó sẽ nghỉ ở đâu {#sec:fre-two-numbers}

Bạn đang ở trên một con đường và muốn biết phải đi về phía nào. Một con số không giúp được gì. "Ngôi nhà ở kilômét 34" chẳng nói lên điều gì, chừng nào bạn chưa biết *mình* đang ở đâu. Bạn cần hai con số. Với một phản ứng cũng vậy. Một con số nói hỗn hợp đang ở đâu, con số kia nói nó sẽ nghỉ ở đâu.

Con số thứ hai là hằng số cân bằng. Cho con số thứ nhất, ta có thương số phản ứng của @def:far-quotient. Trong ngành nghiên cứu tế bào, nó có tên riêng.

::: definition def:fre-mass-action-ratio (Tỉ số tác dụng khối lượng) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Tỉ số tác dụng khối lượng** $Q$ của một bước là thương số phản ứng của nó, tính với các nồng độ đo được trong một tế bào. Nước và ion hydrogen không có mặt trong đó.
:::

Vì sao hai chất này bị bỏ ra ngoài là chuyện của mục sau. Hãy lấy glucose 6-phosphate và fructose 6-phosphate. Trong một hồng cầu có 0,083 mmol/L chất thứ nhất và 0,014 mmol/L chất thứ hai [@wikipediaglycolysis2026]. Vậy

$$ Q = \frac{[\text{fructose 6-phosphate}]}{[\text{glucose 6-phosphate}]} = \frac{\qty{0.014}{}}{\qty{0.083}{}} = \qty{0.17}{}. $$

Còn hỗn hợp sẽ nghỉ ở đâu? Bảng ghi +1,67 kJ/mol, và @eq:far-gibbs-constant biến nó thành hằng số 0,51. Hai con số ấy được vẽ trong @fig:fre-where-is-it. Hỗn hợp đứng bên trái chỗ nghỉ của nó. Vì thế nó đi sang phải, nghĩa là theo chiều thuận.

::: figure fig:fre-where-is-it {fig=b2-02-where-is-the-mixture width=1}
$Q$ và $K'$ của một bước trên cùng một trục. Mỗi vạch gấp mười lần vạch trước. Hỗn hợp của tế bào đứng bên trái chỗ nghỉ. $Q$ lấy từ nồng độ đo được trong hồng cầu, còn $K'$ được tính ra. Số liệu: Wikipedia, "Glycolysis" [@wikipediaglycolysis2026], CC BY-SA 4.0. Chúng tôi đã tính tỉ số.
:::

Bạn có để ý rằng ta chưa dùng đến chữ "lên dốc" không? Dấu của +1,67 chỉ cho ta biết một điều: chỗ nghỉ nằm dưới 1. Nó không cho biết phải đi về phía nào.

## Khoảng cách viết thành năng lượng {#sec:fre-distance}

Bạn đã biết phương trình cho một hỗn hợp chưa nghỉ. Với cách gọi của tập này, nó là

$$ \Delta G = \Delta G^{\circ\prime} + RT\ln Q. $$ {#eq:fre-real-gibbs}

Khi nghỉ, $\Delta G$ bằng không và $Q$ bằng $K'$, nên $\Delta G^{\circ\prime} = -RT\ln K'$. Hãy đưa điều này vào phương trình đầu. Hai logarit nhập làm một, và giá trị chuẩn biến mất.

:::: law law:fre-distance-from-rest (Khoảng cách đến chỗ nghỉ) {evidence=lab:fre-ten-steps-first-look lean="none: đó là phương trình của P2 viết dưới dạng khác"}
Một bước trong tế bào chạy theo chiều làm cho tỉ số tác dụng khối lượng của nó đến gần hằng số cân bằng hơn. Năng lượng Gibbs của một mol là khoảng cách giữa hai số ấy, trên thang logarit:

$$ \Delta G = RT\ln\frac{Q}{K'}. $$ {#eq:fre-distance}
::::

Đây là dạng nên giữ trong đầu. Nếu $Q$ nhỏ hơn $K'$ thì logarit âm, và bước ấy chạy theo chiều thuận. Nếu $Q$ lớn hơn, nó chạy ngược. Nếu hai số bằng nhau, tính chung lại không có gì chuyển động. Còn giá trị chuẩn thì sao? Khi bạn đã biết $K'$, nó làm xong việc của mình rồi.

::: example ex:fre-one-third (Một phần ba trong bình, một phần bảy trong tế bào)
Bước từ glucose 6-phosphate sang fructose 6-phosphate có $\Delta G^{\circ\prime} = +1{,}67$ kJ/mol. Trong một cái bình ở 25 °C, nó nghỉ ở đâu? Trong hồng cầu ở 37 °C, $\Delta G$ lớn bao nhiêu?

*Trong bình.* $RT = 2{,}479$ kJ/mol, nên hằng số là $e^{-1{,}67/2{,}479} = 0{,}51$. Gọi $x$ là phần của sản phẩm thì $x/(1-x) = 0{,}51$, và từ đó $x = 0{,}51/1{,}51 = 0{,}34$. Đó là một phần ba.

*Trong tế bào.* Ở 37 °C, $RT = 2{,}579$ kJ/mol, và
$$ \Delta G = \qty{1.67}{} + \qty{2.579}{} \times \ln \qty{0.169}{} = \qty{1.67}{} - \qty{4.59}{} = \qty{-2.9}{kJ/mol}. $$
Bước ấy chạy theo chiều thuận. Phần của sản phẩm là $0{,}014/0{,}097 = 0{,}14$, tức là một phần bảy.

*Chắc đến đâu?* Ta đã dùng giá trị chuẩn của 25 °C ở 37 °C, như hầu hết mọi người vẫn làm. Còn các nồng độ thì có một độ không đảm bảo mà không ai in ra. @sec:fre-true-numbers trở lại chuyện này.
:::

Vậy tế bào không leo dốc giỏi hơn cái bình. Nó không bao giờ leo. Nó giữ hỗn hợp ở một phần bảy, và từ đó, đường đến một phần ba là đường đi xuống. @fig:fre-hill cho thấy điều này với ba hỗn hợp của một phản ứng. Bảng số chỉ vẽ con dốc cho hỗn hợp ở giữa, nơi hai chất có cùng nồng độ.

::: figure fig:fre-hill {fig=b2-02-standard-and-real-hill width=1}
Một phản ứng có +1,67 kJ/mol trong bảng, và ba hỗn hợp ở 37 °C. Bên trái: ít sản phẩm, và dốc đi xuống. Ở giữa: sản phẩm nhiều bằng chất đầu, và dốc đúng như trong bảng. Bên phải: nhiều sản phẩm, và dốc còn đứng hơn nữa. Tính ra.
:::

::: figure fig:fre-slide {fig=b2-02-standard-and-real-hill interactive=slope-of-a-mixture width=1}
Hãy chọn phần của sản phẩm và giá trị chuẩn. Tìm hỗn hợp mà ở đó không có gì chuyển động. Sau đó tăng giá trị chuẩn lên, và tìm lại.
:::

## Gấp mười lần luôn là một bước như nhau {#sec:fre-ten-times}

Logarit biến các hệ số thành các bước. Nhờ vậy bạn có một quy tắc dùng được mà không cần máy tính.

::: example ex:fre-ten-times (Một hệ số mười đáng giá bao nhiêu)
$RT\ln 10 = 2{,}579 \times 2{,}303 = 5{,}94$ kJ/mol ở 37 °C, và 5,71 kJ/mol ở 25 °C. Vậy mỗi lần $Q$ nhỏ đi mười lần thì $\Delta G$ giảm 5,94 kJ/mol, dù bạn bắt đầu từ đâu.

*Hãy dùng nó.* Một bước có +12 kJ/mol. Hai hệ số mười đưa nó về không, nên $Q$ phải ở dưới khoảng 0,01. Một bước có −30 kJ/mol thì cần đến năm hệ số mười theo hướng bất lợi mới quay chiều.
:::

Hãy nhớ con số 6. Nó là con số có ích nhất của chương này. Trong tế bào, các nồng độ đi từ chưa đến một phần nghìn milimol trong một lít đến vài chục milimol, và như vậy có chỗ cho những hệ số một trăm hay một nghìn. Vì thế, nhờ hỗn hợp của mình, tế bào lật được một con dốc 10 hay 15 kJ/mol. Với 40 thì nó không làm được.

Và thêm một lời nhắc. Năng lượng nói *theo chiều nào*, còn *nhanh đến đâu* thì nó không nói gì. Không có enzyme, loại đường của ta sẽ giữ nguyên như thế hàng năm trời, dù nó đang đứng trên dốc. Enzyme mở con đường theo cả hai chiều và không dời một chỗ nghỉ nào (@sec:cou-not-coupled).

::: check chk:fre-which-way
@fig:fre-check-way có ba bước, A, B và C. Với mỗi bước, một chấm tròn chỉ $Q$, và một vạch chỉ $K'$.

1. Mỗi bước chạy theo chiều nào?
2. Bước nào có khoảng cách lớn nhất? $\Delta G$ của nó ở 37 °C khoảng bao nhiêu?
3. Những bước nào có giá trị chuẩn dương? Điều đó có khớp với câu trả lời của bạn ở câu 1 không?
:::

::: figure fig:fre-check-way {fig=b2-02-check-which-way width=1}
Cho @chk:fre-which-way. Ba bước trên cùng một thang logarit. Các con số do chúng tôi đặt ra.
:::
