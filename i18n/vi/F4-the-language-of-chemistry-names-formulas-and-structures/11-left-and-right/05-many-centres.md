---
title: Nhiều tâm
source: content/F4-the-language-of-chemistry-names-formulas-and-structures/11-left-and-right/05-many-centres.md
source_hash: aefc051e
translator: agent:vi-2026-12
reviewed_by: ""
---

Carvone có một tâm, và có hai carvone. Menthol của bạc hà Âu (*peppermint*) có ba tâm. Vậy có bao nhiêu menthol? Hãy đoán một con số trước khi đọc tiếp.

## Mỗi tâm làm số dạng tăng gấp đôi {#sec:han-doubling}

Bắt đầu với một tâm. Nó có thể là *R* hoặc *S*, thế là có hai dạng. Bây giờ thêm tâm thứ hai. Nó cũng có thể là *R* hoặc *S*, và điều đó đúng với cả hai dạng lúc đầu. Vậy là bốn. Tâm thứ ba lại làm con số tăng gấp đôi. @fig:han-doubling là một cái cây mọc theo cách ấy.

::: figure fig:han-doubling {fig=f4-11-one-to-sixteen width=1}
Mỗi tâm tách mọi cành làm hai. Cành mang các chữ *RSRR* là dạng mạch hở của D-glucose, mà lát nữa bạn sẽ gặp.
:::

::: derivation der:han-two-to-the-n (Số dạng) {lean="none: một phép đếm chữ cái; phần chữ nói khi nào nó không đúng"}
Một phân tử có $k$ tâm, và ở mỗi tâm có thể có hai chữ cái. Lựa chọn ở tâm này không hạn chế lựa chọn ở tâm kia. Vậy số hàng chữ là
$$ \underbrace{2 \times 2 \times \dots \times 2}_{k} = 2^k. $$ {#eq:han-two-to-the-n}
Nếu hai hàng khác nhau luôn là hai phân tử khác nhau thì đó cũng là số dạng.
:::

Hãy đọc lại câu cuối. Trong đó có một chữ "nếu". Ta sẽ trở lại với nó, vì ở một số phân tử thì điều ấy không đúng.

Các liên kết đôi của Mục 11.4 cũng được đếm như thế. Một liên kết đôi cần chữ cái thì cũng có hai chữ có thể có. Vậy $k$ là số tâm cộng với số liên kết đôi như thế.

::: example ex:han-menthol (Tám menthol)
Menthol là 5-methyl-2-(propan-2-yl)cyclohexan-1-ol. Các tâm là carbon 1, 2 và 5 của vòng, nên @eq:han-two-to-the-n cho $2^3 = 8$ dạng. Cả tám nằm trong @fig:han-menthol-eight.

Menthol của bạc hà Âu là (1*R*,2*S*,5*R*) [@pubchem2026]. Bạn có thể tự tìm ra các chữ ấy. Ở carbon 1, giải đấu cho $\ce{OH}$, rồi carbon 2 với (C, C, H), rồi carbon 6 với (C, H, H), rồi H. $\ce{OH}$ nằm trên nét nêm đậm, nên H ở sau trang giấy. Từ $\ce{OH}$ qua carbon 2 đến carbon 6, bạn đi theo chiều kim đồng hồ: *R*.

*Dạng nào là ảnh của nó trong gương?* Gương đổi tay của mọi tâm, nên cả ba chữ cái đều đổi: (1*S*,2*R*,5*S*). Sáu dạng còn lại không phải là menthol, cũng không phải ảnh của menthol trong gương.
:::

::: figure fig:han-menthol-eight {fig=f4-11-menthol-eight width=1}
Tám dạng trên một khung. Mỗi hình ở hàng dưới là ảnh trong gương của hình ngay trên nó. Dạng trong khung chữ nhật có trong bạc hà Âu.
:::

Tám dạng làm thành bốn cặp ảnh trong gương. Trong cùng một cặp, hai chất nóng chảy và sôi ở cùng nhiệt độ, như hai carvone. Giữa các cặp với nhau thì không. Hãy lấy hai hình đầu của hàng trên. Ở hình này, $\ce{OH}$ và nhóm lớn nằm trên hai mặt khác nhau của vòng, ở hình kia chúng nằm trên cùng một mặt. Khoảng cách giữa các nguyên tử khác nhau, nên đó là hai chất khác nhau về mọi mặt.

## Loại đường có mười sáu dạng {#sec:han-glucose}

::: example ex:han-glucose (Các chữ cái của D-glucose)
Trong mạch hở của glucose, carbon 1 là $\ce{CHO}$ và carbon 6 là $\ce{CH2OH}$. Các carbon 2, 3, 4 và 5 là tâm. Vậy một mạch như thế có $2^4 = 16$ dạng.

Bạn đã biết chiếc thang của D-glucose từ Chương 6. Các nhóm $\ce{OH}$ của nó là phải, trái, phải, phải. Mục 11.3 đã chỉ cách đọc chữ cái từ một chữ thập. Ở mỗi bậc của mạch này, các hạng là $\ce{OH}$, carbon ở trên, carbon ở dưới, rồi H. H nằm trên vạch ngang, nên câu trả lời phải đổi lại.

*$\ce{OH}$ ở bên phải.* Từ bên phải lên trên rồi xuống dưới, bạn đi ngược chiều kim đồng hồ. Đổi lại thì là *R*. $\ce{OH}$ ở bên trái là *S*. Vậy D-glucose là (2*R*,3*S*,4*R*,5*R*).

*Đổi chỗ hai nhóm ở một bậc.* Ở carbon 2, bạn được mannose, (2*S*,3*S*,4*R*,5*R*). Ở carbon 4, bạn được galactose, (2*R*,3*S*,4*S*,5*R*). Mỗi chất là một loại đường khác, có tên riêng của mình.
:::

Ở D-glucose, các chữ cái trông như hướng của các bậc thang: *R* là phải và *S* là trái. Đó có phải là quy tắc không? Không. Ở đây nó đúng vì tại bậc nào carbon ở trên cũng thắng carbon ở dưới. Trong chữ thập của L-cysteine, $\ce{NH2}$ ở bên trái như ở L-alanine, mà chữ cái là *R*, vì ở đó carbon bên dưới thắng. Vậy bao giờ cũng phải đấu giải trước.

## Khi phép đếm không đúng {#sec:han-meso}

Tartaric acid (axit tactric) có trong quả nho. Công thức của nó là $\ce{HOOC-CH(OH)-CH(OH)-COOH}$. Nó có hai tâm, nên @eq:han-two-to-the-n hứa bốn dạng. @fig:han-tartaric có đủ bốn hàng chữ. Hãy tìm hai hình vẽ cùng một phân tử.

::: figure fig:han-tartaric {fig=f4-11-tartaric-three width=1}
Bốn chữ thập của tartaric acid. Đường đứt nét ở hai hình sau chia mỗi hình thành hai nửa.
:::

::: example ex:han-tartaric (Ba tartaric acid)
*Hai chữ thập đầu* là (2*R*,3*R*) và (2*S*,3*S*). Mọi chữ cái đều đã đổi, và xoay tờ giấy cách nào cũng không đưa được hình này trùng với hình kia. Chúng là ảnh trong gương của nhau và là hai chất. Acid của quả nho là chất thứ nhất [@pubchem2026].

*Hai chữ thập sau* là (2*R*,3*S*) và (2*S*,3*R*). Ở đây mọi chữ cái cũng đã đổi, nên hình thứ hai là ảnh trong gương của hình thứ nhất. Nhưng bây giờ hãy xoay tờ giấy nửa vòng. Chương 6 cho phép xoay chữ thập như thế. $\ce{COOH}$ ở trên đi xuống, $\ce{COOH}$ ở dưới đi lên, phải và trái đổi cho nhau. Bạn được chữ thập kia. Vậy ảnh trong gương chính là phân tử ấy.

Hai đầu của tartaric acid giống nhau. Không ai nói được phải đánh số từ đầu nào. Hai hàng *RS* và *SR* là một phân tử, đọc từ hai đầu. Có ba tartaric acid chứ không phải bốn.
:::

::: definition def:han-meso (Dạng meso) {lean="none: một định nghĩa bằng lời; phép đếm cho tartaric acid đã làm trong phần chữ"}
**Dạng meso** là một phân tử có tâm mà vẫn trùng với ảnh của mình trong gương.
:::

Làm sao một phân tử có hai tâm lại không phân trái phải? Nửa này của nó là ảnh trong gương của nửa kia. Tâm *R* làm gì với ánh sáng thì tâm *S* làm ngược lại đúng như thế. Bạn thấy rõ nhất khi xoay phân tử quanh liên kết ở giữa cho đến khi hai nhóm $\ce{COOH}$ nằm cùng một phía, như trong @fig:han-meso-model.

::: figure fig:han-meso-model {fig=f4-11-meso-model width=0.85}
Dạng meso của tartaric acid. Ở đây tấm gương không đứng bên cạnh phân tử. Nó đứng ở bên trong.
:::

Vậy @eq:han-two-to-the-n cho con số lớn nhất có thể có. Bạn được ít dạng hơn khi phân tử có hai nửa giống nhau. Trước khi đếm, hãy so sánh hai đầu.

## Một chất, ảnh trong gương, hay không phải cả hai? {#sec:han-same-or-not}

Trên bàn bạn có hai hình vẽ. Chúng có cùng một khung, và bạn muốn biết chúng là một chất hay hai chất. Bạn có thể cầm mô hình mà xoay trong tay. Dùng chữ cái thì nhanh hơn, và @fig:han-same-or-not có hai câu hỏi cần đặt ra.

::: figure fig:han-same-or-not {fig=f4-11-mirror-or-not width=1}
Hai câu hỏi cho hai hình vẽ có cùng một khung.
:::

Hình này nói về các tâm. Nếu còn có một liên kết đôi mang chữ cái, hãy xét nó riêng. Gương không đổi *E* thành *Z*, vì hai nhóm nằm cùng phía thì trong gương vẫn nằm cùng phía. Vậy hai ảnh trong gương có cùng chữ cái ở mọi liên kết đôi. Nếu các chữ ấy khác nhau thì hai hình vẽ không phải là một chất, cũng không phải là ảnh trong gương của nhau.

::: check chk:han-count
1. Amino acid tên là threonine, $\ce{CH3-CH(OH)-CH(NH2)-COOH}$, có bao nhiêu dạng?
2. Butane-2,3-diol, $\ce{CH3-CH(OH)-CH(OH)-CH3}$, có bao nhiêu dạng?
3. Một hình vẽ menthol là (1*R*,2*S*,5*R*) và một hình khác là (1*R*,2*R*,5*S*). Một chất, ảnh trong gương của nhau, hay không phải cả hai?
4. Một mạch có một liên kết đôi mang chữ cái và một tâm, và không đối xứng. Nó có bao nhiêu dạng?
5. Một phân tử có hai đầu giống nhau và bốn tâm trong mạch. Hình vẽ này có hàng chữ *RRSR*, hình kia có hàng chữ *RSRR*. Một chất hay hai chất?
:::
