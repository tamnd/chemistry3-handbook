---
title: Phần lặp lại
source: content/M1-polymer-chemistry/01-the-bottle-the-bag-and-the-jacket/02-the-unit-that-comes-back.md
source_hash: 080f47db
translator: agent:vi-2026-12
reviewed_by: ""
---

Cái bát nói rằng có những chất khác nhau. Nó không nói chúng làm bằng gì. Vậy bây giờ ta nhìn một phân tử, và nó dài. Làm sao vẽ được một thứ dài hơn cả trang giấy?

## Tìm chỗ lặp lại {#sec:btl-look-for-the-repeat}

@fig:btl-find-the-unit cho thấy một đoạn ngắn ở giữa một mạch. Đó là polypropylene, loại nhựa của nhiều cái nắp. Hãy đi theo đường vẽ từ bên trái. Cứ hai góc lại có một nhánh ngắn thò ra, một nhóm $\ce{CH3}$. Rồi mọi thứ bắt đầu lại, rồi lại nữa.

::: figure fig:btl-find-the-unit {fig=m1-01-find-the-unit-in-a-chain width=1 interactive=btl-slide-the-window}
Một đoạn polypropylene có mười hai nguyên tử carbon trong mạch. Một khung cửa sổ chứa phần nhỏ nhất lặp lại. Trong bản chuyển động, bạn trượt khung cửa sổ dọc theo mạch.
:::

Giấy dán tường cũng có mẹo ấy. Trong cuốn mẫu, người ta không cần in cả bức tường. Một ô có hoa văn là đủ, thêm mấy chữ "và cứ thế tiếp tục".

Ở đây phần nhỏ nhất là gì? Một góc có nhánh và một góc không có nhánh: $\ce{-CH2-CH(CH3)}{-}$. Hãy chép lại phần này, đẩy bản chép dọc theo mạch một đoạn đúng bằng chiều dài của nó, và nó nằm khít lên phần kế tiếp. Nếu bạn nới khung cửa sổ, bạn in hoa văn hai lần. Nếu bạn thu nó lại, sẽ thiếu mất một thứ.

::: definition def:btl-repeat-unit (Mắt xích) {lean="none: một định nghĩa"}
**Mắt xích** của một mạch là phần nhỏ nhất mà từ đó bạn dựng được cả mạch, bằng cách đặt các bản sao của nó nối tiếp nhau, luôn theo cùng một chiều.
:::

Bây giờ hãy đẩy khung cửa sổ đi chỉ một góc. Nó bắt đầu ở nhánh và kết thúc ở góc trơn. Nó có thành sai không? Không. Phần ở trong vẫn là phần nhỏ nhất lặp lại, và các bản sao của nó dựng nên cùng một mạch. Giấy dán tường không có ô đầu tiên. Bạn bắt đầu cắt ở đâu là tuỳ bạn.

::: figure fig:btl-where-brackets-cut {fig=m1-01-where-brackets-cut width=1}
Mạch của một chai nước, cắt ở ba chỗ khác nhau. Cả ba phần đều đúng, và cả ba có cùng những nguyên tử.
:::

@fig:btl-where-brackets-cut làm điều ấy với nhựa làm chai, poly(ethylene terephthalate), tức PET. Mắt xích của nó dài hơn. Nó có một vòng, hai nhóm $\ce{C=O}$, hai nguyên tử oxygen (oxi) trong mạch và hai nhóm $\ce{CH2}$. Ba cách cắt trông khác nhau. Hãy đếm nguyên tử ở mỗi cách, và cả ba lần bạn tìm thấy $\ce{C10H8O4}$.

## Hai dấu ngoặc và một chữ cái {#sec:btl-two-brackets}

Bây giờ ta vẽ được một phân tử dài hơn trang giấy. Ta vẽ một mắt xích và để ngỏ một liên kết ở mỗi bên. Ta đặt dấu ngoặc cắt ngang hai liên kết để ngỏ, và viết một chữ $n$ nhỏ ở phía sau. Đây là hình vẽ nhỏ vừa con tem:

$$ \ce{[-CH2-CH(CH3)-]_n} $$

::: definition def:btl-bracket (Dấu ngoặc hứa điều gì) {lean="none: một quy ước khi vẽ"}
Một phần nằm giữa hai dấu ngoặc thay cho một mạch trong đó phần ấy có mặt $n$ lần, nối đuôi nhau. Liên kết đi ra ở bên phải nối vào bên trái của phần kế tiếp. Chữ $n$ là một số trung bình, vì trong một mẫu thật, các mạch không dài bằng nhau.
:::

Có hai điều dễ bị bỏ qua. Dấu ngoặc cắt ngang một *liên kết*, không bao giờ cắt ngang một nguyên tử. Và ở hai bên, liên kết bị cắt phải cùng một loại, nếu không thì các phần không khớp vào nhau. @exr:btl-which-bracket có một hình vẽ mắc lỗi này.

Mắt xích trong @fig:btl-where-brackets-cut có một khối lượng, và cùng với nó là phép tính đầu tiên của cuốn sách này.

::: example ex:btl-units-in-pet (Một mạch PET có bao nhiêu mắt xích?)
Một mol mạch PET nặng 20 000 g. Một mắt xích, $\ce{C10H8O4}$, có
$$ 10 \times \qty{12.011}{} + 8 \times \qty{1.008}{} + 4 \times \qty{15.999}{} = \qty{192.17}{g/mol}. $$
Vậy mạch có
$$ n = \frac{\qty{20000}{g/mol}}{\qty{192.17}{g/mol}} = 104 $$
mắt xích. Mỗi mắt xích có mười nguyên tử xếp thành một hàng trong mạch chính, nếu bạn đi qua vòng theo lối ngắn. Vậy đây là một phân tử mà từ đầu này đến đầu kia có một nghìn bước.
:::

::: example ex:btl-chains-in-a-bottle (Một cái chai có bao nhiêu mạch?)
Một chai rỗng nặng 25 g. Ta cho mọi mạch của nó có 20 000 g/mol như ở ví dụ trước. Khi đó trong chai có
$$ \frac{\qty{25}{g}}{\qty{20000}{g/mol}} \times \const[4]{N_A} = \qty{7.5e20}{} $$
mạch. Chia cho mỗi người trên Trái Đất, đó là khoảng chín mươi tỉ mạch. Con số này còn cho bạn biết một điều về một phân tử "khổng lồ". Bên cạnh nước, một mạch là người khổng lồ, và nó vẫn quá nhỏ, không sao nhìn thấy được.
:::

## Ở hai đầu có gì? {#sec:btl-what-sits-at-the-ends}

Hình vẽ có dấu ngoặc có hai liên kết để ngỏ. Một mạch thật không thể có liên kết để ngỏ. Nó phải dừng ở đâu đó, và ở chỗ ấy có một thứ gì đó.

::: definition def:btl-end-group (Nhóm cuối mạch) {lean="none: một định nghĩa"}
**Nhóm cuối mạch** là nhóm nguyên tử ở một đầu của mạch. Nó không thuộc về mắt xích nào. Một mạch không phân nhánh có hai nhóm như thế.
:::

@fig:btl-the-two-ends có một mạch PET ngắn. Bên trái nó kết thúc bằng $\ce{H}$, nên ở đó có một nhóm alcohol. Bên phải nó kết thúc bằng $\ce{OH}$, và như vậy thành một nhóm acid. Hai phần ấy cộng lại là một phân tử nước, 18,02 g/mol.

::: figure fig:btl-the-two-ends {fig=m1-01-the-two-ends width=1}
Một mạch PET với hai đầu được tô màu. Phần giữa hai dấu ngoặc có mặt 104 lần, còn mỗi đầu có mặt một lần.
:::

Vì sao ta bỏ chúng đi? Hãy nhìn độ lớn. Mạch trong ví dụ có $104 \times \qty{192.17}{g/mol} = \qty{19986}{g/mol}$ ở các mắt xích và 18 g/mol ở hai đầu. Thế là chưa đến một phần nghìn. Khối lượng riêng, nhiệt độ nóng chảy hay độ cứng không nhận ra một phần nhỏ như vậy.

Nhưng đừng quên chúng. Mỗi mạch có hai đầu, nên ai đếm được các đầu thì đếm được các mạch. Lần đầu tiên người ta đo độ dài của một mạch chính là nhờ cách ấy, và Chương 2 kể chuyện đó. Còn trong Chương 4, các đầu mạch làm hết mọi việc.

## Mắt xích từ đâu ra? {#sec:btl-where-from}

Một mạch được làm từ những phân tử nhỏ, và nhìn mắt xích vẫn thấy được đó là phân tử nào. Có hai con đường.

::: figure fig:btl-from-monomer-to-unit {fig=m1-01-from-monomer-to-unit width=1}
Hai con đường từ một phân tử nhỏ đến một mắt xích. Trên: liên kết đôi của ethene (etilen) mở ra, và không có gì tách ra. Dưới: một acid có hai đầu và một alcohol có hai đầu nối với nhau, và ở mỗi mối nối có nước tách ra.
:::

*Một liên kết đôi mở ra.* Ethene là $\ce{CH2=CH2}$. Một trong hai liên kết giữa hai nguyên tử carbon mở ra và thành hai liên kết mới, một liên kết với hàng xóm bên trái và một với hàng xóm bên phải. Không mất nguyên tử nào. Vì vậy mắt xích $\ce{-CH2-CH2}{-}$ có cùng công thức với ethene, và muốn trở lại phân tử nhỏ, bạn chỉ việc đóng liên kết ấy lại. Polypropylene, PVC và polystyrene thuộc họ này. Nhóm bên vẫn treo ở chỗ cũ: một $\ce{CH3}$, một nguyên tử chlorine (clo), một vòng.

*Hai nhóm nối với nhau, và nước tách ra.* Mắt xích của PET có một phần đến từ một acid có hai nhóm acid, và một phần đến từ một alcohol có hai nhóm alcohol. Ở mỗi mối nối đã hình thành một ester (@sec:acy-bottle). Muốn đi ngược lại, hãy đặt một phân tử nước vào mỗi mối nối: $\ce{OH}$ vào $\ce{C=O}$, còn $\ce{H}$ vào oxygen.

Phân tử nhỏ ấy gọi là [[monomer>|monomer]]. Ở đây có một chỗ vướng, và ta nói thẳng ra. Trong polyethylene, phần nhỏ nhất lặp lại chỉ là một $\ce{-CH2}{-}$. Theo @def:btl-repeat-unit thì nó mới là mắt xích. Nhưng các nhà hoá học vẫn viết $\ce{-CH2-CH2}{-}$, vì như thế thấy được ethene, chất đã làm ra mạch. Cuốn sách này cũng viết như vậy.

::: figure fig:btl-six-units {fig=m1-01-six-units width=1}
Mắt xích của sáu loại nhựa. Hai liên kết đi tiếp là hai liên kết bị dấu ngoặc cắt ngang.
:::

@fig:btl-six-units có sáu mắt xích. Bạn chưa cần học thuộc chúng. Hãy tìm điểm giống nhau: bốn trong số đó có mạch chính gồm hai nguyên tử carbon, và chỉ khác nhau ở thứ treo trên mạch. Chỉ một nhóm bên ấy quyết định mạch sẽ thành cái túi, cái nắp, cái ống hay cái cốc trong.

::: example ex:btl-chlorine-in-pvc (Hơn một nửa là chlorine)
Mắt xích của poly(vinyl chloride) (poli(vinyl clorua)) là $\ce{-CH2-CHCl}{-}$. Khối lượng của nó là $2 \times 12{,}011 + 3 \times 1{,}008 + 35{,}45 = \qty{62.50}{g/mol}$. Phần của chlorine là
$$ \frac{\qty{35.45}{g/mol}}{\qty{62.50}{g/mol}} = \qty{0.567}{}. $$
Vậy 57 phần trăm của loại nhựa này không đến từ dầu mỏ. Nó đến từ muối. Và bạn thấy ngay vì sao PVC nặng hơn nước còn polypropylene thì không: so với chỗ mà nó chiếm, một nguyên tử chlorine nặng.
:::

## Dài là dài bao nhiêu? {#sec:btl-how-long}

::: example ex:btl-stretched (Một nghìn mắt xích, kéo thẳng)
Mạch chính của polyethylene là một đường gấp khúc. Mỗi liên kết dài 0,154 nm, và hai liên kết cạnh nhau tạo một góc 112°. Dọc theo mạch, một liên kết đưa bạn tiến lên $\qty{0.154}{nm} \times \sin(56°) = \qty{0.128}{nm}$. Một mắt xích có hai liên kết, nên nó chiếm 0,255 nm. Với một nghìn mắt xích, đó là
$$ 1000 \times \qty{0.255}{nm} = \qty{255}{nm}. $$
Chừng ấy hơn nửa bước sóng của ánh sáng xanh lam một chút.
:::

::: figure fig:btl-stretched-to-scale {fig=m1-01-stretched-chain-to-scale width=1}
Một mạch kéo thẳng gồm một nghìn mắt xích ethene, bên cạnh một bước sóng của ánh sáng xanh lam (470 nm) và một con vi khuẩn dài 2000 nm. Các chiều dài vẽ theo cùng một tỉ lệ. Bề dày của mạch thì được vẽ lớn hơn thật rất nhiều.
:::

Kính hiển vi quang học không cho thấy được một mạch như thế, vì nó ngắn hơn bước sóng ánh sáng và chỉ rộng nửa nanômét. Mà mạch cũng không bao giờ nằm thẳng. Quanh mỗi liên kết đơn, mạch xoay được, như bạn đã thấy ở butane trong Tập O1. Với một nghìn liên kết, nó có nhiều hình dạng hơn số mà ai đó đếm được, và gần như tất cả đều là những nút rối và những vòng lượn (@fig:btl-chain-of-ethene).

::: figure fig:btl-chain-of-ethene {fig=m1-01-chain-of-ethene width=1 interactive=btl-chain-of-ethene-turn}
Mười hai mắt xích ethene, 24 nguyên tử carbon. Trái: kéo thẳng. Phải: cùng phân tử ấy sau vài lần xoay quanh các liên kết của nó. Trong bản chuyển động, bạn xoay nó và bẻ cong nó.
:::

::: figure fig:btl-check-find-the-monomer {fig=m1-01-check-find-the-monomer width=1}
Bốn mắt xích cho câu hỏi thứ nhất.
:::

::: check chk:btl-the-unit
1. Tìm phân tử nhỏ, hoặc các phân tử nhỏ, của mỗi mắt xích trong @fig:btl-check-find-the-monomer. Ở những mắt xích nào nước đã tách ra?
2. Có người đặt dấu ngoặc quanh $\ce{-CH2-CH2-CH2-CH2}{-}$ và nói đó là một mắt xích của polyethylene. Mạch mà người ấy mô tả có sai không? Bạn sẽ nói gì với người ấy?
3. Trong một mol mạch có 104 mắt xích có bao nhiêu nhóm cuối mạch? Còn với 1040 mắt xích thì sao?
4. Hai mạch PET có 50 và 500 mắt xích. Bạn bỏ qua các đầu. Với mỗi mạch, sai số là bao nhiêu phần trăm khối lượng?
:::
