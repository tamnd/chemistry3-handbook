---
title: Mặt phẳng và độ xoắn
source: content/F1-mathematics-for-chemists/08-vectors/03-planes-and-twists.md
source_hash: c8ec4540
translator: agent:vi-2026-12
reviewed_by: ""
---

Để dựng một phân tử hydrogen peroxide, bạn hỏi các số đo của nó. Câu trả lời rất ngắn: O-O là 1,452 Å, mỗi liên kết O-H là 0,962 Å, và mỗi góc O-O-H là 100,0° [@herberth2021]. Ba người bạn của bạn, mỗi người dựng một mô hình. Cả ba đo rất cẩn thận, và @fig:vec-missing-number có kết quả của họ.

::: figure fig:vec-missing-number {fig=f1-08-missing-number width=1}
Ba mô hình của $\ce{H2O2}$ có cùng các độ dài liên kết và cùng các góc liên kết. Mũi tên ghi khoảng cách giữa hai H, tính bằng Å.
:::

Danh sách số đo có một lỗ hổng, và bạn đếm được nó. Bốn nguyên tử có mười hai toạ độ. Ba trong số đó nói phân tử nằm ở đâu, và ba số nữa nói nó xoay về phía nào. Vậy riêng hình dạng có $12 - 6 = 6$ con số. Ba độ dài và hai góc mới chỉ là năm. Số thứ sáu là một độ xoắn, và mục này tính nó từ các toạ độ.

## Một mũi tên thay cho một mặt phẳng {#sec:vec-upright}

Độ xoắn là góc giữa hai mặt phẳng. Ta đã có công cụ cho góc giữa hai mũi tên, nên ta muốn có một mũi tên thay mặt cho cả một mặt phẳng. Một mũi tên nằm *trong* mặt phẳng thì không dùng được, vì có quá nhiều mũi tên như thế. Nhưng chỉ có một đường đứng thẳng góc trên mặt phẳng, như cột cờ trên quảng trường. Hãy lấy một mũi tên dọc theo đường ấy.

Hai mũi tên $\mathbf{a}$ và $\mathbf{b}$ bắt đầu từ cùng một điểm, theo hai hướng khác nhau, thì căng ra một mặt phẳng. Ta tìm một mũi tên $\mathbf{n}$ vuông góc với cả hai. Bạn đã biết phép thử cho góc vuông: tích vô hướng bằng không.

::: derivation der:vec-cross (Một mũi tên vuông góc với hai mũi tên khác)
1. *Hai điều kiện.*
$$ a_1 n_1 + a_2 n_2 + a_3 n_3 = 0, \qquad b_1 n_1 + b_2 n_2 + b_3 n_3 = 0. $$
Có hai phương trình cho ba số chưa biết. Vậy còn một điều để tự do, và như thế là phải: mũi tên vuông góc dài bao nhiêu cũng được.
2. *Khử $n_3$.* Nhân phương trình thứ nhất với $b_3$, phương trình thứ hai với $a_3$, rồi lấy hiệu:
$$ (a_1 b_3 - a_3 b_1)\,n_1 + (a_2 b_3 - a_3 b_2)\,n_2 = 0. $$
3. *Chọn.* Dòng này đúng khi $n_1 = a_2 b_3 - a_3 b_2$ và $n_2 = a_3 b_1 - a_1 b_3$, vì khi đó hai phần triệt tiêu nhau.
4. *Thành phần thứ ba.* Đặt cả hai vào điều kiện thứ nhất. Phần còn lại là $n_3 = a_1 b_2 - a_2 b_1$.

Vậy mũi tên sau đây vuông góc với cả hai:
$$ \mathbf{n} = (a_2 b_3 - a_3 b_2,\;\; a_3 b_1 - a_1 b_3,\;\; a_1 b_2 - a_2 b_1). $$ {#eq:vec-cross}

*Nó dài bao nhiêu?* Khai triển bình phương của ba thành phần, rồi cộng thêm bình phương của tích vô hướng. Mọi thứ có dấu trừ đều triệt tiêu, và còn lại chín tích:
$$ |\mathbf{n}|^2 + (\mathbf{a}\cdot\mathbf{b})^2 = (a_1^2 + a_2^2 + a_3^2)(b_1^2 + b_2^2 + b_3^2) = a^2 b^2. $$
Với $\mathbf{a}\cdot\mathbf{b} = ab\cos\theta$ thì $|\mathbf{n}|^2 = a^2 b^2 (1 - \cos^2\theta)$, và do đó
$$ |\mathbf{n}| = ab\sin\theta. $$ {#eq:vec-cross-length}
:::

::: definition def:vec-cross (Tích có hướng) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Tích có hướng** $\mathbf{a}\times\mathbf{b}$ là mũi tên của @eq:vec-cross. Nó vuông góc với $\mathbf{a}$ và với $\mathbf{b}$, và độ dài của nó là $ab\sin\theta$.
:::

Trong tiếng Anh, tích này còn có tên là *cross product*, vì cái dấu của nó. Ba thành phần trông khó hơn thực chất. Ở thành phần thứ nhất, bạn thấy các số 2 và 3, ở thành phần thứ hai là 3 và 1, ở thành phần thứ ba là 1 và 2. Lần nào cũng vậy, tích theo thứ tự ấy mang dấu cộng, còn tích đổi chéo mang dấu trừ.

Bạn đã gặp $ab\sin\theta$ ở một chỗ khác. Trong @fig:vec-cross-product, hai mũi tên là hai cạnh của một hình bốn cạnh nghiêng, tức là hình bình hành. Đáy của nó là $a$, và chiều cao là $b\sin\theta$. Vậy độ dài của $\mathbf{a}\times\mathbf{b}$ là một diện tích. Tích vô hướng lớn nhất khi hai mũi tên đi cùng hướng. Khi ấy, tích có hướng bằng không, vì không có diện tích và cũng không có mặt phẳng.

::: figure fig:vec-cross-product {fig=f1-08-cross-product width=1 interactive=cross-turn}
Hai mũi tên dài 3 và 2 nằm trên sàn, với góc $\theta$ giữa chúng. Mũi tên thứ ba là $\mathbf{a}\times\mathbf{b}$. Độ dài của nó là diện tích của hình màu xám.
:::

Thẳng góc với sàn thì có hai hướng, lên và xuống. Công thức chọn hướng nào? Hãy thử với $\mathbf{a} = (1, 0, 0)$ và $\mathbf{b} = (0, 1, 0)$. Kết quả là $(0, 0, 1)$. Đổi chỗ hai mũi tên thì kết quả là $(0, 0, -1)$. *Thứ tự là quan trọng.* Đây là điều mới, vì $\mathbf{b}\cdot\mathbf{a}$ thì vẫn bằng $\mathbf{a}\cdot\mathbf{b}$.

Bạn không cần công thức nào để thấy nó đi về phía nào. Hãy nghĩ đến nắp của một cái lọ, như trong @fig:vec-lid-rule. Vặn nắp từ $\mathbf{a}$ đến $\mathbf{b}$, theo đường ngắn hơn. Nếu làm vậy mà lọ mở ra thì nắp đi lên, và $\mathbf{a}\times\mathbf{b}$ chỉ lên. Nếu làm vậy mà lọ đóng lại thì nắp đi xuống, và $\mathbf{a}\times\mathbf{b}$ chỉ xuống.

::: figure fig:vec-lid-rule {fig=f1-08-lid-rule width=1}
Quy tắc cái nắp. Nắp di chuyển theo $\mathbf{a}\times\mathbf{b}$ khi bạn vặn nó từ $\mathbf{a}$ đến $\mathbf{b}$. Bên phải, hai cái tên đã đổi chỗ.
:::

Quy tắc này đúng với những trục như của ta: khi trục thứ nhất đi sang phải và trục thứ hai đi ra xa bạn thì trục thứ ba đi lên. Các sách khác gọi nó là quy tắc bàn tay phải.

## Ammonia phẳng đến đâu? {#sec:vec-ammonia}

Trong ammonia, $\ce{NH3}$, ba nguyên tử hydrogen làm thành một tam giác, và nitơ không nằm trong mặt phẳng của chúng. Nó ở trên mặt phẳng ấy bao nhiêu? Không một liên kết nào cho thấy độ cao này. Nhưng bây giờ bạn đã có một mũi tên thay cho mặt phẳng, như @fig:vec-ammonia-height cho thấy.

::: example ex:vec-ammonia (Độ cao của nitơ)
Nitơ ở điểm không. Ba nguyên tử hydrogen ở (−0,9377; −0,3816; 0), (0,4689; −0,3816; 0,8121) và (0,4689; −0,3816; −0,8121), tính bằng Å.

1. *Hai mũi tên trong mặt phẳng.* Từ H thứ nhất đến hai H kia: $\mathbf{a} = (1{,}4066;\, 0;\, 0{,}8121)$ và $\mathbf{b} = (1{,}4066;\, 0;\, -0{,}8121)$.
2. *Mũi tên vuông góc.* Thành phần thứ nhất và thứ ba của $\mathbf{a}\times\mathbf{b}$ bằng không, vì $a_2 = b_2 = 0$. Thành phần thứ hai là
$$ a_3 b_1 - a_1 b_3 = \qty{0.8121}{} \times \qty{1.4066}{} + \qty{1.4066}{} \times \qty{0.8121}{} = \qty{2.2846}{}. $$
3. *Cái bóng.* Mũi tên từ N đến H thứ nhất là liên kết, (−0,9377; −0,3816; 0). Bóng của nó trên hướng vuông góc là
$$ \frac{0 + (-\qty{0.3816}{}) \times \qty{2.2846}{} + 0}{\qty{2.2846}{}} = -\qty{0.3816}{}. $$

Vậy các nguyên tử hydrogen nằm thấp hơn nitơ 0,382 Å. Bạn thấy ngay điều đó trong danh sách, vì toạ độ thứ hai của cả ba H là −0,3816. Ta đã chọn một danh sách dễ để thử. Khi phân tử bị xoay đi, ba bước ấy vẫn làm được y như vậy, và lúc đó thì không con mắt nào đọc được độ cao từ các con số.

*Có luôn cả diện tích.* Một nửa hình bình hành là tam giác của ba H, $\qty{1.142}{Å^2}$.
:::

::: figure fig:vec-ammonia-height {fig=f1-08-ammonia-height width=1}
Hai mũi tên trong mặt phẳng của ba H cho ra mũi tên vuông góc. Bóng của một liên kết trên mũi tên ấy là độ cao của N so với mặt phẳng.
:::

Cách làm này như nhau cho mọi câu hỏi có dạng "nguyên tử này lệch khỏi mặt phẳng kia bao nhiêu?" Một cái vòng có phẳng không? Một nguyên tử kim loại nằm giữa bốn nguyên tử kề bên, hay ở phía trên chúng? Ba nguyên tử cho mặt phẳng, và nguyên tử thứ tư cho cái bóng.

## Độ xoắn của một chuỗi {#sec:vec-dihedral}

Trở lại với ba mô hình. Hydrogen peroxide là một chuỗi, H-O-O-H. Ba nguyên tử đầu nằm trong một mặt phẳng, và ba nguyên tử cuối cũng vậy. Hai mặt phẳng có chung liên kết ở giữa, như hai nửa của một cuốn sách mở có chung gáy sách. Độ xoắn là góc mở của cuốn sách, như trong @fig:vec-two-planes.

::: figure fig:vec-two-planes {fig=f1-08-two-planes width=0.9}
Hydrogen peroxide với hai mặt phẳng của nó. Mỗi mặt phẳng có ba trong bốn nguyên tử. Chúng gặp nhau ở liên kết O-O.
:::

::: definition def:vec-dihedral (Góc nhị diện) {lean="none: một định nghĩa, không có gì để chứng minh"}
Bốn nguyên tử A, B, C và D làm thành một chuỗi. **Góc nhị diện** của chuỗi là góc giữa mặt phẳng của A, B, C và mặt phẳng của B, C, D. Nó bằng 0° khi A và D ở cùng một phía của liên kết giữa, và bằng 180° khi chuỗi duỗi ra.

Hãy nhìn dọc theo liên kết giữa, với B ở phía trước. Góc là dương khi bạn đi từ A đến D cùng chiều kim đồng hồ, và âm khi bạn đi ngược chiều.
:::

Đây là góc xoay của hình vẽ mà bạn đã biết từ @def:dep-newman. Ở đó, bạn đọc nó từ một bức hình. Ở đây, nó có được từ những con số.

::: derivation der:vec-dihedral (Độ xoắn từ bốn vị trí)
Lấy ba mũi tên dọc theo chuỗi: $\mathbf{a}$ từ A đến B, $\mathbf{b}$ từ B đến C, và $\mathbf{c}$ từ C đến D.

1. *Hai mũi tên vuông góc.* $\mathbf{m} = \mathbf{a}\times\mathbf{b}$ đứng trên mặt phẳng thứ nhất, và $\mathbf{n} = \mathbf{b}\times\mathbf{c}$ đứng trên mặt phẳng thứ hai.
2. *Góc giữa chúng.* Cả hai đều vuông góc với liên kết giữa. Nhìn dọc theo liên kết ấy, bạn thấy cả hai với đủ độ dài. Khi mặt phẳng thứ hai quay một góc nào đó, mũi tên vuông góc của nó quay cũng góc ấy. Vậy góc giữa hai mặt phẳng là góc giữa hai mũi tên, nếu hai góc khớp nhau trong một trường hợp.
3. *Thử một trường hợp.* Đặt A, B, C và D vào một mặt phẳng, với A và D ở cùng một phía. Khi đó, đường đi từ A đến D rẽ hai lần về cùng một phía. Vậy cái nắp quay theo cùng một chiều cả hai lần, và $\mathbf{m}$ với $\mathbf{n}$ chỉ cùng một hướng. Góc bằng 0°, đúng như định nghĩa.

Với @eq:vec-dot, ta được
$$ \cos\varphi = \frac{\mathbf{m}\cdot\mathbf{n}}{m\,n}, \qquad \mathbf{m} = \mathbf{a}\times\mathbf{b}, \quad \mathbf{n} = \mathbf{b}\times\mathbf{c}. $$ {#eq:vec-dihedral}

*Dấu.* Côsin không phân biệt được $+\varphi$ với $-\varphi$. Nhưng con số $\mathbf{a}\cdot\mathbf{n}$ thì được. Nó bằng không khi A nằm trong mặt phẳng của ba nguyên tử kia. Nó đổi dấu khi A đi từ phía này sang phía kia của mặt phẳng ấy. Với thứ tự các mũi tên của ta, dấu cộng nghĩa là cùng chiều kim đồng hồ.
:::

::: lean der:vec-dihedral
**Một máy tính đã kiểm tra điều này.** Lean đã kiểm tra rằng góc giữa $\mathbf{m}$ và $\mathbf{n}$ là góc mà bạn thấy khi nhìn dọc theo liên kết giữa. Đó là góc giữa mũi tên từ B đến A và mũi tên từ C đến D. Để kiểm tra dấu, nó đặt liên kết giữa lên một trục và quay D một góc $\varphi$ cùng chiều kim đồng hồ. Khi đó, $\mathbf{a}\cdot\mathbf{n}$ là một số dương nhân với $\sin\varphi$. Với tích có hướng, nó đã kiểm tra độ dài trong @eq:vec-cross-length. Nó cũng đã kiểm tra rằng mũi tên nào vuông góc với cả $\mathbf{a}$ và $\mathbf{b}$ cũng là một bội của mũi tên trong @eq:vec-cross. Có một điều kiện được đưa vào nguyên như thế: không có ba nguyên tử liền nhau nào nằm trên một đường thẳng, vì khi đó không có mặt phẳng.
:::

::: example ex:vec-peroxide (Con số còn thiếu của hydrogen peroxide)
Đây là bốn nguyên tử theo thứ tự của chuỗi, tất cả tính bằng Å:

- H ở (0,8929; 0,5181; 0,7932),
- O ở (0,7259; 0; 0),
- O ở (−0,7259; 0; 0),
- H ở (−0,8929; 0,5181; −0,7932).

1. *Dọc theo chuỗi.* $\mathbf{a} = (-0{,}1670;\, -0{,}5181;\, -0{,}7932)$, $\mathbf{b} = (-1{,}4518;\, 0;\, 0)$, $\mathbf{c} = (-0{,}1670;\, 0{,}5181;\, -0{,}7932)$.
2. *Vuông góc.* $\mathbf{m} = (0;\, 1{,}1516;\, -0{,}7522)$ và $\mathbf{n} = (0;\, -1{,}1516;\, -0{,}7522)$.
3. *Góc.* Tích vô hướng là $-1{,}3261 + 0{,}5658 = -0{,}7604$. Cả hai mũi tên có bình phương độ dài $1{,}3261 + 0{,}5658 = 1{,}8919$. Vậy
$$ \cos\varphi = \frac{-\qty{0.7604}{}}{\qty{1.8919}{}} = -\qty{0.4019}{}, \qquad \varphi = \qty{113.7}{}°. $$
4. *Dấu.* $\mathbf{a}\cdot\mathbf{n} = 0{,}5966 + 0{,}5966 = 1{,}193$. Số này dương, nên bạn quay cùng chiều kim đồng hồ.

*Cách thứ hai.* Liên kết O-O nằm trên trục thứ nhất. Nhìn dọc theo trục này thì toạ độ thứ nhất biến mất. Phần bạn thấy của hai liên kết O-H là (0,5181; 0,7932) và (0,5181; −0,7932). Mỗi liên kết làm với trục thứ hai một góc $\arctan(0{,}7932/0{,}5181) = 56{,}85°$, một ở phía trên và một ở phía dưới trục. Cộng lại là 113,7°.
:::

@fig:vec-along-the-bond vẽ cách thứ hai. Ở đó, bạn không cần công thức nào, nhưng bạn cần may mắn: liên kết phải nằm trên một trục. Với @eq:vec-dihedral thì phân tử nằm thế nào cũng được.

::: figure fig:vec-along-the-bond {fig=f1-08-along-the-bond width=1 interactive=peroxide-3d}
Hydrogen peroxide trong lúc mắt bạn đi về phía đầu của liên kết O-O. Nhìn từ bên cạnh, hai liên kết O-H gần như thẳng hàng. Nhìn từ đầu liên kết, bạn thấy độ xoắn 113,7°.
:::

Vậy số thứ sáu là 113,7°, và mô hình thứ hai trong ba mô hình là đúng. Hai nguyên tử H cách nhau 2,39 Å. Hai mô hình kia không phải là phân tử của một chất khác. Chúng là hydrogen peroxide trong một hình dạng mà nó không giữ lâu, vì ở đó năng lượng của nó cao hơn.

## Cộng và trừ {#sec:vec-twist-sign}

Còn một mô hình nữa có đủ các con số đúng. Hãy quay H ở phía sau một góc 113,7° *ngược* chiều kim đồng hồ. Mọi độ dài, mọi góc và khoảng cách giữa hai H đều như trước. Chỉ có dấu của độ xoắn là khác. @fig:vec-twist-sign vẽ cả hai.

::: figure fig:vec-twist-sign {fig=f1-08-twist-sign width=1}
Hydrogen peroxide với độ xoắn +113,7° và với −113,7°, nhìn dọc theo liên kết O-O. Mỗi hình là ảnh trong gương của hình kia.
:::

Có thể xoay một trong hai mô hình để nó trùng lên mô hình kia không? Nhìn từ đầu bên kia cũng chẳng ích gì. Từ đó, mô hình thứ nhất cũng có độ xoắn +113,7°. Chứng minh nằm ngay trong công thức: đọc chuỗi theo chiều ngược lại thì mỗi mũi tên đổi dấu và thứ tự đảo lại, nên $\mathbf{m}$ và $\mathbf{n}$ đổi chỗ cho nhau. Côsin giữ nguyên, và dấu cũng giữ nguyên. Xoắn phải thì nhìn từ đầu nào cũng là xoắn phải, như ren của một con ốc vít. Hai dạng này quan hệ với nhau như bàn tay trái và bàn tay phải, và @sec:turn-and-mirror sẽ trở lại với chúng.

::: pitfall pit:vec-twist-order (Thứ tự của bốn nguyên tử)
Bạn bấm vào bốn nguyên tử của hydrogen peroxide trong một chương trình, và nó báo 113,7°. Hôm sau, bạn bấm vào đúng bốn nguyên tử ấy, và nó báo −113,7°. Có ai đã đổi phân tử lấy ảnh của nó trong gương không?

Không, bạn đã đổi chỗ hai O. Góc nhị diện thuộc về một chuỗi theo thứ tự của nó, A-B-C-D, và mỗi nguyên tử phải có liên kết với nguyên tử kế tiếp. Chuỗi đọc ngược, D-C-B-A, có cùng góc ấy. Mọi thứ tự khác là một câu hỏi khác, và chương trình trả lời câu hỏi đó.
:::

Một chuỗi mười nguyên tử có chín liên kết, tám góc và bảy độ xoắn. Cộng lại là $24 = 3 \times 10 - 6$ con số, vừa đúng số mà hình dạng cần. Khi một protein cuộn lại, các độ dài và các góc thay đổi rất ít. Gần như mọi thay đổi nằm ở các độ xoắn. Vì thế, hình dạng của một chuỗi có hàng nghìn nguyên tử có thể viết thành một danh sách góc nhị diện.

::: check chk:planes-and-twists
1. Tính $(1, 2, 0)\times(3, 1, 0)$. Đó là diện tích nào?
2. $\mathbf{a}\times\mathbf{a}$ là gì? Hãy trả lời từ công thức và từ diện tích.
3. Hai mũi tên trong mặt phẳng của một vòng benzene đi từ tâm đến hai nguyên tử carbon cạnh nhau. Cả hai dài 1,397 Å, và góc là 60°. Tích có hướng của chúng dài bao nhiêu? Diện tích của cả vòng lớn bao nhiêu?
4. Chuỗi $(0, 1, 0)$, $(0, 0, 0)$, $(1, 0, 0)$, $(1, 0, 1)$ có góc nhị diện nào? Hãy vẽ trước, rồi tính.
:::

Mọi con số trong mục này đều đứng trên ba trục vuông góc. Với một phân tử, bạn được phép chọn như thế. Tinh thể thì mang theo trục của riêng nó, và các trục ấy muốn nằm thế nào thì nằm. Hãy lấy lá phiếu của bạn về nước đá ra.
