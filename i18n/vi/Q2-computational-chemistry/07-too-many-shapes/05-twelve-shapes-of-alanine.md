---
title: Mười hai hình dạng của alanine
source: content/Q2-computational-chemistry/07-too-many-shapes/05-twelve-shapes-of-alanine.md
source_hash: "b9475a3c"
translator: agent:vi-2026-12
reviewed_by: ""
---

Bây giờ trở lại với chùm khí lạnh. Hai hình dạng được nhìn thấy, và mười hai hình dạng đứng trong danh sách của phép tính. Chúng ta đi qua vụ này theo thứ tự của một công việc thật: vẽ các hình dạng, tính năng lượng của chúng, so với một con số đo được, và chỉ sau đó mới nói chuyện gì đã xảy ra.

## Một phân tử trong pha khí {#sec:cnf-free-molecule}

Trong tinh thể và trong nước, alanine là một cặp điện tích. Nhóm $\ce{COOH}$ đã đưa ion hydrogen của nó cho nitơ (@sec:ami-two-charges). Trong pha khí, không có hàng xóm nào giữ được hai điện tích ấy, và ion hydrogen quay về. Phân tử tự do thì trung hoà, $\ce{CH3CH(NH2)COOH}$.

::: figure fig:cnf-gas-crystal {fig=q2-07-gas-shape-is-not-the-crystal width=1}
Alanine trong tinh thể và trong pha khí. Trong tinh thể, điện tích của các hàng xóm giữ cặp điện tích ấy. Trong pha khí, phân tử trung hoà, và chính các phần của nó giữ lấy nhau. Hình vẽ.
:::

Vậy hình dạng trong pha khí không phải là hình dạng trong tinh thể, cũng không phải là hình dạng trong nước. Một phép tính cho một phân tử không có hàng xóm trả lời một câu hỏi về chất khí.

Cái gì quyết định hình dạng của phân tử tự do? Nitơ có hai nguyên tử hydrogen và một cặp electron riêng. Nhóm acid có một nguyên tử hydrogen và hai nguyên tử oxygen. Chúng có thể giữ lấy nhau theo hai cách tốt.

::: figure fig:cnf-two-bonds {fig=q2-07-two-bonds-to-hold width=1}
Hai hình dạng được nhìn thấy. Ở hình dạng I, cả hai nguyên tử hydrogen của nitơ nhìn về oxygen có liên kết đôi. Ở hình dạng IIa, nguyên tử hydrogen của nhóm acid nhìn về nitơ. Các độ dài, tính bằng ångström, là đo được [@blanco2004]. Chỗ của các nguyên tử trong hình là từ GFN2-xTB, chúng tôi tự tính.
:::

Ở *hình dạng I*, nhóm $\ce{NH2}$ giữ oxygen bằng hai liên kết hydrogen dài và yếu. Ở *hình dạng IIa*, nhóm acid giữ nitơ bằng một liên kết ngắn. Để làm vậy, nó phải quay hydrogen của mình sang phía mà bình thường hydrogen của một acid không đứng, và việc đó tốn năng lượng. Hai hình dạng trả giá theo hai cách khác nhau để được lợi gần như bằng nhau. Một thế cân bằng như vậy là khó với một phương pháp: nó phải tính đúng hai thứ lớn và khác nhau để cho ra một hiệu nhỏ.

## Ba danh sách {#sec:cnf-three-lists}

::: figure fig:cnf-shapes {fig=q2-07-shapes-of-alanine width=1}
Chín thung lũng của GFN2-xTB, xếp theo năng lượng, với các liên kết hydrogen là nét đứt. Các số là số thứ tự trong danh sách của chúng tôi. Chúng tôi tự tính.
:::

Cuộc tìm kiếm của chính chúng tôi cuối cùng có chín hình dạng khác nhau. Nghiên cứu năm 2023 có mười hai [@barone2023]. Cuộc tìm kiếm của chúng tôi không quên ba chỗ. Một số hình dạng đi thành cặp, chỉ khác nhau ở chỗ xoắn một chút sang trái hay sang phải so với một cách sắp xếp phẳng. Giữa hai bên có một ngọn đồi tí hon, phương pháp này có nó còn phương pháp kia thì không.

Trong chính nghiên cứu ấy, một trong mười hai hình dạng tách làm hai khi được tối ưu hoá. Ngọn đồi ở giữa nhỏ đến mức các tác giả đếm hai cái là một. Đây là câu trả lời cho câu hỏi vì sao có mười hai chứ không phải mười ba: phải có người quyết định. **Một phân tử có bao nhiêu hình dạng là tuỳ vào phương pháp và vào một giới hạn do con người đặt ra.**

::: figure fig:cnf-energies {fig=q2-07-energies-of-the-shapes width=1}
Các hình dạng của alanine theo hai phương pháp rẻ, tính từ hình dạng I. Ô vuông cam: MMFF94. Vòng tròn xanh ngọc: GFN2-xTB. Cả hai do chúng tôi tự tính. Các tam giác là giá trị của nghiên cứu năm 2023 [@barone2023], ở những chỗ bài báo có cùng hình dạng ấy.
:::

Trước hết hãy nhìn các hình dạng III và I′. Chúng tự giữ mình theo cùng một cách như hình dạng I, với nhóm $\ce{NH2}$ ở cạnh một oxygen. Ở đây GFN2-xTB và nghiên cứu khớp nhau trong vòng 0,6 kJ/mol. Bây giờ hãy nhìn II và IIa, có kiểu liên kết kia. Trường lực đặt chúng *dưới* hình dạng I 17 kJ/mol. GFN2-xTB đặt chúng *trên* nó 10 và 13 kJ/mol. Các tam giác nằm gần số không.

Một sai số triệt tiêu khi cả hai hình dạng đều có nó. Giữa hai kiểu liên kết hydrogen khác nhau thì nó ở lại. Các lần chạy của chính chúng tôi với những phương pháp tốt hơn còn chưa đến (@rem:cnf-to-come), nên với II và IIa, chúng tôi đi tiếp với nghiên cứu ấy.

Nghiên cứu cho chúng ta một thước đo. Các năng lượng tốt nhất của nó là 1,2 kJ/mol cho hình dạng II và chỉ 0,4 kJ/mol cho hình dạng IIa. Xét theo năng lượng, IIa nằm gần thấp bằng hình dạng I, và một sai số nửa kJ/mol có thể làm đổi thứ tự của chúng. Rồi đến lượt các dao động, và chúng làm bức tranh thay đổi.

::: example ex:cnf-eighty (Từ năng lượng đến phần đo được)
*Với các năng lượng tốt nhất, nghiên cứu có IIa ở 0,43 kJ/mol phía trên I, còn theo năng lượng Gibbs ở nhiệt độ phòng thì ở 2,89 kJ/mol. Phần của I là bao nhiêu, nếu trong pha khí chỉ có hai hình dạng này?*

*Với năng lượng.* $1/(1 + \mathrm e^{-0{,}43/2{,}479}) = 54$ phần trăm.

*Với năng lượng Gibbs.* $1/(1 + \mathrm e^{-2{,}89/2{,}479}) = 76$ phần trăm.

*Phép đo.* Tín hiệu của hai hình dạng cho khoảng 80 phần trăm cho I.

*Đọc nó.* Các dao động của hai hình dạng khác nhau, vì một hình dạng có một liên kết hydrogen ngắn và cứng. Điều này dời cán cân đi 2,5 kJ/mol. Với butane, chúng ta đã bỏ được các dao động ra ngoài. Giữa những hình dạng có liên kết hydrogen khác nhau thì không bỏ được.
:::

## Ai đây? {#sec:cnf-who}

Năng lượng không chứng minh được hình dạng nào đang ở trong chùm khí. Muốn biết thì cần một dấu vân tay. Một phân tử quay trong pha khí phát ra các vạch, và chỗ của các vạch cho ba hằng số quay (@def:rgd-rotational-constant). Chúng phụ thuộc vào việc các khối lượng nằm cách tâm bao xa, và mỗi hình dạng có ba hằng số riêng.

::: figure fig:cnf-rotation {fig=q2-07-rotation-from-a-shape width=1}
Ba hằng số quay, tính bằng MHz, của hai hình dạng được nhìn thấy: đo được [@blanco2004], do nghiên cứu năm 2023 tính [@barone2023], và do chúng tôi tự tính bằng GFN2-xTB. Cột cuối có sai số lớn nhất trong ba cái.
:::

Nghiên cứu đúng đến 1,2 phần trăm ở cả sáu con số. Các hằng số đo được của hai hình dạng khác nhau từ 2 đến 4 phần trăm. Vì thế nghiên cứu phân biệt được chúng.

Các hình dạng rẻ của chúng tôi không làm được việc này. Với hình dạng I, sai số lớn nhất của GFN2-xTB là 1,5 phần trăm. Với hình dạng IIa, nó là 3,6 phần trăm, và hai hình dạng sai trong danh sách của chính chúng tôi lại khớp với các số đo hơn. Hình dạng III có sai số nhiều nhất là 1,5 phần trăm, và số 9 có 2,0. Với GFN2-xTB, chúng tôi đã gọi nhầm tên các vạch đo được. Một phương pháp đủ tốt cho một danh sách các chỗ không nhất thiết đủ tốt cho một dấu vân tay.

Nhóm ở Tây Ban Nha không dừng ở đó. Hạt nhân của nitơ tách mỗi vạch thành một hoa văn nhỏ, và hoa văn ấy phụ thuộc vào hướng của nhóm $\ce{NH2}$. Họ cũng đo alanine có nguyên tử nặng hơn ở từng chỗ một. Mỗi nguyên tử nặng làm các vạch dời đi một lượng, và lượng ấy cho biết nó cách tâm bao xa. Nhờ vậy, họ tìm ra chỗ của các nguyên tử từng cái một. Phép tính đặt tên cho các vạch, còn phép đo cho các độ dài.

## Những hình dạng kia đã đi đâu {#sec:cnf-went}

Bây giờ chúng ta trả lời được phần mở đầu. Có ba câu trả lời cho mười hình dạng ấy, và mỗi câu đúng với một số trong chúng.

*Quá cao.* Bốn trong mười hai hình dạng có nguyên tử hydrogen của nhóm acid ở phía xa mà không có nitơ nào giữ nó. Năng lượng Gibbs của chúng nằm cao hơn hình dạng I từ 20 đến 25 kJ/mol. Thừa số ứng với 20 kJ/mol là $3 \times 10^{-4}$. Chúng có mặt, và không ai nghe thấy chúng.

*Đã trượt đi.* Sáu hình dạng còn lại không cao như thế. Ở nhiệt độ phòng, một số có vài phần trăm. Nhưng chúng không ở lại. Chùm khí lúc đầu ấm, rồi nguội đi trong một thời gian ngắn, vì các phân tử va vào các nguyên tử của một chất khí nhẹ. Trong khi khí đang nguội, các hình dạng vẫn đổi thành nhau ở bất cứ chỗ nào có đèo thấp. Mỗi phân tử trượt vào thung lũng sâu nhất mà nó tới được qua những con đèo thấp [@barone2023]. Theo nghiên cứu, năm trong sáu hình dạng ấy chảy vào hình dạng I theo cách này, và hình dạng cuối cùng chảy vào IIa.

::: figure fig:cnf-slides {fig=q2-07-third-shape-slides-away width=1}
Chuyển động quay của liên kết giữa carbon ở giữa và nhóm acid, chúng tôi tự tính bằng GFN2-xTB. Một phân tử ở một trong các thung lũng cao hơn vượt qua con đèo thấp và kết thúc ở hình dạng I.
:::

Chúng tôi giữ liên kết này ở từng góc một, như ở @sec:cnf-held với butane, và thả phần còn lại. Từ thung lũng của hình dạng thứ ba, con đèo thấp nhất chỉ cao 2,1 kJ/mol, và sau nó đường cong đi xuống hình dạng I. Đi vòng phía bên kia tốn 2,9 kJ/mol. Những con số này là của một phương pháp rẻ, và chúng mang một sai số cỡ bằng chính chúng. Nhưng một con đèo 2, 4 hay thậm chí 6 kJ/mol vẫn là thấp, và câu trả lời không đổi.

*Bị giữ lại.* Giữa hình dạng I và hình dạng IIa, hydrogen của nhóm acid phải lật sang phía kia. Con đèo này cao. Trong chùm khí lạnh, không ai vượt qua được nó, nên còn lại hai hình dạng chứ không phải một.

::: example ex:cnf-pass (Đèo thấp và đèo cao trong cái lạnh)
*Một phân tử ở 100 K vượt qua một con đèo 4 kJ/mol bao nhiêu lần, và một con đèo 40 kJ/mol bao nhiêu lần?*

*Bước này.* Công thức Eyring cho $k = (k_\mathrm BT/h)\,\mathrm e^{-E/RT}$ (@law:pas-eyring). Ở 100 K, thừa số đầu là $2{,}1 \times 10^{12}$ trong một giây, và $RT = 0{,}831$ kJ/mol.

*Đèo thấp.* $2{,}1 \times 10^{12} \times \mathrm e^{-4{,}81} = 1{,}7 \times 10^{10}$ trong một giây.

*Đèo cao.* $2{,}1 \times 10^{12} \times \mathrm e^{-48{,}1} = 3 \times 10^{-9}$ trong một giây. Tức là khoảng mười hai năm một lần.

*Đọc nó.* Trong chùm khí, một mili giây là một thời gian dài. Đèo thấp thì mở, và đèo cao thì đóng.
:::

Vậy không ai sai cả. Phép tính cho mười hai thung lũng, và đó đúng là các thung lũng. Phép đo cho hai hình dạng, và đó là hai hình dạng còn lại trong cái lạnh. Danh sách các thung lũng và danh sách các vạch trả lời hai câu hỏi khác nhau. **Muốn so chúng với nhau, bạn cần cả các con đèo nữa.**

::: check chk:cnf-alanine
1. @fig:cnf-check-who có các hằng số đo được của một hình dạng chưa biết và các hằng số tính ra của hai ứng viên. Ai đây?
2. Một chùm khí nặng hơn nguội nhanh hơn. Bạn chờ đợi nhiều hình dạng hơn hay ít hơn?
3. Một bài báo tính hình dạng của alanine trong pha khí và nói rằng protein có hình dạng này. Bạn nói gì?
:::

::: figure fig:cnf-check-who {fig=q2-07-check-who-is-it width=1}
Dành cho câu 1 của @chk:cnf-alanine. Một dòng đo được và hai dòng tính ra, tính bằng MHz.
:::
