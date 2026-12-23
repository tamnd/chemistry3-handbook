---
title: Khối lượng mol và công thức
source: content/P1-general-chemistry-the-structure-of-matter/02-counting-by-weighing/03-molar-mass-and-formula.md
source_hash: f485e737
translator: agent:vi-2026-12
reviewed_by: ""
---

Năm 1928, ở Cambridge, Albert Szent-Györgyi có trong tay một ít tinh thể trắng mà không ai gọi được tên. Ông lấy chúng từ tuyến thượng thận, mỗi kilôgam được 300 mg. Nước cam cũng cho ông những tinh thể ấy, chừng 100 mg mỗi lít [@szentgyorgyi1928]. Đó là chất gì? Nhà hoá học hỏi câu này là hỏi về công thức: có những nguyên tử nào, và trong một phân tử mỗi loại có bao nhiêu.

Ông không nhìn thấy phân tử. Ông cân được. Đến cuối mục này, bạn sẽ tìm ra công thức từ chính những con số của ông, chỉ bằng phép tính của mấy đồng xu.

## Giá của một mol

Với thìa muối, bạn đã chia cho 58,44 g, khối lượng của một mol. Ta cần con số này thường xuyên đến mức nó có tên riêng.

::: definition def:mol-molar-mass (Khối lượng mol) {lean="none: một định nghĩa, không có gì phải chứng minh"}
**Khối lượng mol** $M$ của một chất là khối lượng ứng với mỗi mol chất ấy,
$$ M = \frac{m}{n}. $$ {#eq:mol-molar-mass}
Nhà hoá học tính nó bằng \unit{g/mol}. Với sodium chloride (natri clorua), $M = \qty{58.44}{g/mol}$.
:::

Nó giống như giá tiền. Táo giá 3 euro một kilôgam: có giá, bạn đổi được từ kilôgam sang tiền và từ tiền sang kilôgam. Khối lượng mol là số gam cho mỗi mol, nên $m = n\,M$ và $n = m/M$. Bạn không phải học thuộc ba công thức. Cứ viết đơn vị ra, đơn vị sẽ chỉ đường: gam chia cho gam trên mol thì còn lại mol.

Khối lượng mol đọc được từ công thức. Lấy glucose, thứ đường có trong nho và trong máu bạn, $\ce{C6H12O6}$. Mỗi chỉ số nhỏ đếm số nguyên tử của loại đứng ngay trước nó trong một phân tử. Hãy xoay phân tử trong @fig:mol-glucose và tự đếm.

::: figure fig:mol-glucose {fig=p1-02-glucose width=0.75 interactive=glucose-turn}
Một phân tử glucose dạng vòng. Trong nước, gần như mọi phân tử glucose đều ở dạng vòng. Màu đỏ là oxygen, màu xám là carbon, những quả cầu trắng nhỏ là hydrogen. Vị trí các nguyên tử là do tính toán.
:::

Sáu carbon, mười hai hydrogen, sáu oxygen. Hãy cộng khối lượng của chúng, như trong @fig:mol-molar-mass-from-formula, rồi đọc tổng ra gam:

$$ M = 6 \times \qty{12.011}{} + 12 \times \qty{1.008}{} + 6 \times \qty{15.999}{} = \qty{180.156}{g/mol}. $$

::: figure fig:mol-molar-mass-from-formula {fig=p1-02-molar-mass-from-formula width=1}
Khối lượng mol của glucose, tách ra từng phần. Ở trên, mỗi quả cầu là một nguyên tử của phân tử. Ở dưới là khối lượng mà mỗi nguyên tố góp vào một mol. Mười hai hydrogen chiếm một nửa số nguyên tử, vậy mà trong thanh gần như không thấy.
:::

::: pitfall pit:mol-brackets (Dấu ngoặc và dấu chấm)
Chỉ số đứng sau dấu ngoặc đếm mọi thứ trong ngoặc. Một đơn vị $\ce{Ca(OH)2}$ có một calcium (canxi), *hai* oxygen và *hai* hydrogen, nên $M = 40{,}078 + 2 \times 15{,}999 + 2 \times 1{,}008 = 74{,}09$ g/mol. Con số to đứng sau dấu chấm đếm mọi thứ viết sau nó. Tinh thể xanh $\ce{CuSO4 * 5H2O}$ có năm phân tử nước cho mỗi $\ce{CuSO4}$. Nước ấy cũng nằm trên cân: $159{,}60 + 5 \times 18{,}015 = 249{,}68$ g/mol.
:::

## Một tấm bản đồ cho cả chương

Nhiều người lạc đường trong các bài toán về mol vì học mỗi dạng bài như một mẹo mới. Thật ra chỉ có một tấm bản đồ, trong @fig:mol-map. Trên đó có những thị trấn và những con đường, mỗi con đường ghi một con số. Đi chiều này thì nhân, đi chiều kia thì chia.

::: figure fig:mol-map {fig=p1-02-mole-map width=1}
Lượng chất, tính bằng mol, là thị trấn ở giữa, và mọi con đường đều đi qua nó. Muốn đi theo mũi tên nào thì làm đúng điều ghi bên cạnh. Con đường nét đứt, dẫn đến thể tích của chất khí, sẽ thông ở mục sau.
:::

Bạn đang ở đâu, và muốn đến đâu? Từ khối lượng đến số phân tử phải đi hai con đường, hết đường này đến đường kia. Nếu không biết bắt đầu thế nào, hãy đi đến mol trước.

## Trong nước có bao nhiêu hydrogen?

Trong $\ce{H2O}$, hai trên ba nguyên tử là hydrogen. Vậy nước có 67 phần trăm hydrogen. Phải thế không?

Hãy cân. Một mol nước nặng 18,015 g, và hydrogen trong đó là $2 \times 1{,}008 = 2{,}016$ g. Như vậy là $2{,}016/18{,}015 = 11{,}2$ phần trăm. @fig:mol-two-shares đặt hai câu trả lời cạnh nhau, và cả hai đều đúng.

::: figure fig:mol-two-shares {fig=p1-02-mass-share-and-atom-share width=1}
Phần của hydrogen trong nước, bên trái đếm theo nguyên tử, bên phải tính theo khối lượng. Vẫn là một thứ nước.
:::

Nói phần trăm mà không nói "của cái gì" thì chẳng nói được gì. Khi một phép phân tích cho phần trăm, hầu như lúc nào đó cũng là phần trăm khối lượng, vì cân cho ra khối lượng. Với glucose, theo khối lượng thì carbon chiếm 40,0 phần trăm, hydrogen 6,7 phần trăm và oxygen 53,3 phần trăm.

## Cân các nguyên tử trong tinh thể bằng cách nào

Vậy từ công thức ra được phần trăm. Szent-Györgyi thì cần đi ngược lại. Trước hết ông cần chính các phần trăm ấy, và ông gửi tinh thể đến một phòng thí nghiệm ở Tübingen, nơi chỉ cần một mẩu vụn là tìm ra được.

Cách làm là đốt. Trong oxygen tinh khiết, tất cả carbon của chất biến thành $\ce{CO2}$ và tất cả hydrogen biến thành nước. Khí sau đó đi qua hai ống nhỏ, như @fig:mol-burn-and-weigh cho thấy. Ống thứ nhất chứa một thứ muối giữ nước lại, ống thứ hai chứa một hỗn hợp giữ $\ce{CO2}$ lại. Người ta cân từng ống trước và sau. Fritz Pregl đã làm cho cách này chạy được với 2 đến 4 mg chất, trên một cái cân cảm nhận được một phần nghìn miligam [@pregl1923].

::: figure fig:mol-burn-and-weigh {fig=p1-02-burn-and-weigh width=1}
Phân tích bằng cách đốt, vẽ giản lược. Các con số là của năm 1928 [@szentgyorgyi1928]. Hai ống bên phải nặng thêm, và nặng thêm bao nhiêu chính là toàn bộ kết quả.
:::

::: example ex:mol-burn (Từ hai ống nhỏ ra ba phần trăm)
Mẫu tinh thể nặng 4,600 mg. Nó cho 6,865 mg $\ce{CO2}$ và 1,97 mg nước [@szentgyorgyi1928]. Trong mẫu có bao nhiêu carbon, hydrogen và oxygen?

Một mol $\ce{CO2}$ nặng 44,009 g, trong đó 12,011 g là carbon. Vậy khối lượng carbon là
$$ m(\ce{C}) = \qty{6.865}{mg} \times \frac{\qty{12.011}{}}{\qty{44.009}{}} = \qty{1.874}{mg}. $$
Cũng theo cách ấy, khối lượng hydrogen là
$$ m(\ce{H}) = \qty{1.97}{mg} \times \frac{\qty{2.016}{}}{\qty{18.015}{}} = \qty{0.220}{mg}. $$
Phòng thí nghiệm không tìm thấy nitơ, lưu huỳnh, chlorine hay phosphorus (photpho). Phần còn lại phải là oxygen: $4{,}600 - 1{,}874 - 0{,}220 = 2{,}506$ mg. So với 4,600 mg thì được 40,7 phần trăm carbon, 4,8 phần trăm hydrogen và 54,5 phần trăm oxygen.
:::

Hãy để ý điều chưa hề được đo. Không ai cân oxygen cả. Nó là phần còn lại, và nó gánh sai số của hai phần kia.

## Từ phần trăm đến công thức

Tinh thể lấy từ nước cam cũng qua phép phân tích ấy: 40,9 phần trăm carbon, 4,5 phần trăm hydrogen, 54,6 phần trăm oxygen. Có phải trong phân tử, oxygen nhiều nguyên tử hơn carbon không? Nhìn khối lượng thì có vẻ thế. Nhưng nguyên tử oxygen nặng hơn nguyên tử carbon, nên so khối lượng sẽ đánh lừa bạn. Ta phải đếm, mà muốn đếm thì đi đến mol.

::: example ex:mol-vitamin-c (Công thức của tinh thể)
Lấy 100 g tinh thể. Khi đó phần trăm chính là số gam.
$$ n(\ce{C}) = \frac{\qty{40.9}{g}}{\qty{12.011}{g/mol}} = \qty{3.41}{mol} $$
$$ n(\ce{H}) = \frac{\qty{4.5}{g}}{\qty{1.008}{g/mol}} = \qty{4.46}{mol} $$
$$ n(\ce{O}) = \frac{\qty{54.6}{g}}{\qty{15.999}{g/mol}} = \qty{3.41}{mol} $$
Carbon và oxygen bằng nhau. Chia cả ba cho số nhỏ nhất: $1 : 1{,}31 : 1{,}00$. Phân tử chỉ có nguyên tử nguyên vẹn, nên ta tìm một số nhân làm cho mọi số thành số nguyên. Nhân 2 thì hydrogen là 2,62. Nhân 3 thì được 3,93, gần 4. Các nguyên tử theo tỉ lệ $3 : 4 : 3$, và công thức đơn giản nhất là $\ce{C3H4O3}$.
:::

@fig:mol-vitamin-c vẽ ba bước ấy bằng các thanh.

::: figure fig:mol-vitamin-c {fig=p1-02-vitamin-c-analysis width=1}
Từ phép phân tích đến tỉ lệ. Khi đếm nguyên tử, thanh oxygen dài co lại bằng carbon, còn thanh hydrogen bé xíu trở thành dài nhất.
:::

::: definition def:mol-empirical-formula (Công thức đơn giản nhất) {lean="none: một định nghĩa, không có gì phải chứng minh"}
**Công thức đơn giản nhất** của một chất cho tỉ lệ các nguyên tử bằng những số nguyên nhỏ nhất. Với tinh thể này, đó là $\ce{C3H4O3}$.
:::

Tiếng Anh gọi nó là *empirical formula*, và *empirical* nghĩa là "rút ra từ kinh nghiệm": một mình phép phân tích chỉ nói được đến thế.

## 3,93 có phải là 4 không?

Đừng cho qua dễ dàng như vậy. Ai mong gặp số 4 thì sẽ gặp số 4. Còn những tinh thể *kia*, lấy từ tuyến thượng thận, thì nói gì? Các phần trăm 40,7; 4,8 và 54,5 của chúng cho $1 : 1{,}405 : 1{,}005$. Nhân ba thì hydrogen là 4,2. Nhân năm thì được 7,0, và công thức là $\ce{C5H7O5}$. Còn khớp hơn!

Vậy phép phân tích này nói $\ce{C3H4O3}$, phép kia nói $\ce{C5H7O5}$. Chỗ yếu là hydrogen. Nó nhẹ đến mức một sai số bằng 0,4 phần trăm mẫu đã là một phần mười hai toàn bộ hydrogen có trong đó. Mà phòng thí nghiệm giỏi vẫn có những sai số lớn hơn thế. Trong một nghiên cứu năm 2022, năm chất tinh khiết được gửi đến 18 phòng thí nghiệm. Trong 436 kết quả, 47 kết quả lệch hơn 0,4 phần trăm mẫu [@kuveke2022]. @fig:mol-is-it-a-four vẽ những thanh sai số cỡ ấy cho cả hai phép phân tích. Hãy nhìn chỗ ba nguyên tử carbon và chỗ năm nguyên tử: lần nào cả hai thanh cũng chạm tới số nguyên. Cả hai công thức đều có thể đúng.

::: figure fig:mol-is-it-a-four {fig=p1-02-is-it-a-four width=1}
Có bao nhiêu nguyên tử hydrogen ứng với một, hai, ba nguyên tử carbon hoặc nhiều hơn? Các chấm là hai phép phân tích năm 1928 [@szentgyorgyi1928]. Các thanh cho thấy một sai số bằng 0,4 phần trăm mẫu gây ra điều gì. Hai vạch đậm là 4 và 7.
:::

Có cân tốt hơn thì đỡ. Có một phép đo khác thì đỡ hơn nhiều.

## Từ tỉ lệ đến phân tử

Hãy nhìn @fig:mol-same-empirical-formula. Formaldehyde (fomanđehit), một chất khí độc, có công thức $\ce{CH2O}$. Acetic acid (axit axetic), phần chua của giấm, là $\ce{C2H4O2}$. Glucose là $\ce{C6H12O6}$. Ở cả ba chất, cứ một carbon thì có một oxygen và hai hydrogen, nên phép phân tích cho các phần trăm giống hệt nhau. Muốn phân biệt chúng, bạn cần biết một phân tử nặng bao nhiêu.

::: figure fig:mol-same-empirical-formula {fig=p1-02-same-empirical-formula width=1}
Ba chất có chung công thức đơn giản nhất, $\ce{CH2O}$. Phân tử của chúng gồm một, hai và sáu đơn vị như thế. Xám là carbon, đỏ là oxygen, nhỏ và trắng là hydrogen.
:::

Có những cách đo khối lượng mol mà không cần công thức, và các chương sau có vài cách. Szent-Györgyi dùng ba cách. Cách nào cũng cho chừng 178 g/mol, và ông ước lượng sai số của cách cuối là 2 phần trăm [@szentgyorgyi1928]. Bây giờ hãy hỏi hai ứng viên của ông.

- $\ce{C3H4O3}$ nặng 88,06 g/mol, và $178/88{,}06 = 2{,}02$. Hai đơn vị là vừa.
- $\ce{C5H7O5}$ nặng 147,11 g/mol. Một đơn vị thì quá nhẹ, hai đơn vị thì quá nặng.

Phân tử gồm hai đơn vị $\ce{C3H4O3}$. Nó là $\ce{C6H8O6}$, với $M = \qty{176.12}{g/mol}$. Đây là [công thức phân tử]{.idx}. Nó đếm các nguyên tử trong một phân tử thật, chứ không chỉ cho tỉ lệ.

Ngày nay những tinh thể ấy có tên là ascorbic acid [@nobel1937]. Bạn quen gọi chúng là vitamin C. Chất bột trắng trong viên thuốc mua ở hiệu thuốc có đúng công thức mà bạn vừa tìm ra ở đây.

::: check chk:molar-mass-and-formula
1. Tìm khối lượng mol của $\ce{CO2}$ và của ethanol (etanol), $\ce{C2H6O}$.
2. \qty{0.250}{mol} một chất rắn màu trắng nặng 10,0 g. Khối lượng mol của nó là bao nhiêu?
3. Chất nào có phần khối lượng hydrogen lớn hơn, nước hay methane, $\ce{CH4}$? Hãy tính cả hai.
4. Phép phân tích một chất bột trắng cho 40,0 phần trăm carbon, 6,7 phần trăm hydrogen và 53,3 phần trăm oxygen. Một cô bạn nói: "Đó là glucose." Bạn trả lời thế nào?
5. Một chất bột đỏ có 69,9 phần trăm sắt và 30,1 phần trăm oxygen theo khối lượng. Tìm công thức đơn giản nhất của nó.
6. Szent-Györgyi cũng có thể đi thẳng đến phân tử. Lấy 178 g tinh thể từ nước cam, tức một mol theo chính phép đo của ông. Trong đó có bao nhiêu mol carbon, hydrogen và oxygen?
:::
