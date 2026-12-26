---
title: Một tế bào giữ pH của mình
source: content/B1-biochemistry/02-water-weak-bonds-and-ph/04-a-cell-holds-its-ph.md
source_hash: a7fe8e7c
translator: agent:vi-2026-12
reviewed_by: ""
---

Ở @sec:cel-thirty-four, chúng ta đã đếm số $\ce{H+}$ tự do trong một vi khuẩn. Có khoảng 34. Một tế bào làm ra và dùng acid suốt ngày, hàng nghìn phân tử trong mỗi chớp mắt. Làm sao một con số nhỏ như 34 có thể đứng yên khi có nhiều thứ đến và đi đến thế?

Hãy nghĩ đến một cửa hàng có ít tiền trong ngăn kéo và một cái két lớn ở phía sau. Khách trả tiền thì tiền vào két. Có người cần đổi tiền lẻ thì tiền từ két đi ra. Cả ngày, ngăn kéo trông vẫn thế. Các proton tự do là ngăn kéo. Cái két là mọi nhóm có thể nhận hay cho một proton.

## Trong két có những nhóm nào? {#sec:wat-safe}

Một nhóm chỉ làm việc được theo cả hai chiều khi nó có sẵn cả hai dạng. Theo các quy tắc của một đơn vị, điều này xảy ra khi $\mathrm{p}K_\mathrm{a}$ của nó cách pH không quá khoảng một đơn vị. Trong một tế bào ở pH 7,2, như thế chỉ còn ít ứng viên. Phosphate là một, với 7,2. Nó có ở dạng tự do và cũng là một phần của nhiều phân tử nhỏ. Ứng viên kia là histidine, với 6,5, có trong hầu hết các protein.

::: figure fig:wat-with-without {fig=b1-02-with-and-without width=0.95}
Một milimol acid đi vào một lít nước, và đi vào một lít dung dịch đệm phosphate 10 mmol/L. Cả hai bắt đầu gần pH 7,4. Nước xuống đến pH 3,0, còn dung dịch đệm xuống đến pH 7,2. Tính từ @eq:buf-take, không kể ảnh hưởng của muối.
:::

Hãy nhìn @fig:wat-with-without. Trong nước thường, mọi proton đều ở lại tự do, và 1 mmol/L proton là pH 3. Trong dung dịch đệm, $\ce{HPO4^2-}$ nhận chúng:

$$ \ce{HPO4^2- + H+ -> H2PO4-} $$

::: example ex:wat-small-acid (Một lượng nhỏ acid)
Một dung dịch đệm phosphate có tất cả 10 mmol/L, và pH của nó là 7,40. Nó nhận 1,0 mmol/L acid. pH mới là bao nhiêu?

*Lời giải.* Từ @ex:wat-phosphate, 61 phần trăm là $\ce{HPO4^2-}$. Đó là 6,1 mmol/L, và 3,9 mmol/L là $\ce{H2PO4-}$. Acid đổi 1,0 mmol/L của dạng thứ nhất thành dạng thứ hai, nên còn lại 5,1 và 4,9.

$$ \mathrm{pH} = \qty{7.2}{} + \log \frac{\qty{5.1}{}}{\qty{4.9}{}} = \qty{7.22}{} $$

*Kiểm tra.* Hai dạng bây giờ gần bằng nhau, nên pH phải ở gần $\mathrm{p}K_\mathrm{a}$ là 7,2. Bao nhiêu proton mới còn tự do? Ở pH 7,22 có 60 nmol/L, và lúc trước có 40. Vậy trong 1,0 mmol/L chỉ 20 nmol/L còn tự do: một trong 50 000.
:::

Hệ đệm không làm acid biến mất. Nó đổi một dòng lũ proton tự do thành một thay đổi nhỏ của một tỉ số.

Còn tế bào thì sao? Người ta đã đo dung lượng đệm của vi khuẩn *Escherichia coli*. Các nhóm khác nhau tìm được từ 10 đến 100 mmol/L cho mỗi đơn vị pH [@bionumbersph2026].

::: figure fig:wat-count {fig=b1-02-cell-buffer-count width=1}
Các proton của một vi khuẩn, đếm từng cái. Bên trái là những proton tự do ở pH 7,2 và ở pH 7,1. Bên phải là những proton mà tế bào phải nhận vào thì pH mới giảm 0,1. Ở bên phải, một chấm là 10 000 proton: các chấm sẫm là dung lượng đo được thấp nhất, và thêm các chấm nhạt thì được dung lượng cao nhất. Dung lượng là số đo, còn thể tích là 0,9 fL của tế bào mẫu của chúng ta.
:::

Hãy lấy một phần mười đơn vị. Theo dung lượng đệm, đó là 1 đến 10 mmol/L, và trong 0,9 fL là nửa triệu đến năm triệu proton. Trong khi ấy, số proton tự do đi từ 34 lên 43. *Cứ mỗi proton mà bạn thấy tự do thì hơn năm mươi nghìn proton đã vào két.* Vậy con số nhỏ 34 chẳng có gì đáng lo. Nó chỉ là phần nhìn thấy được của một kho lớn.

Hệ đệm có một điểm yếu. Nó làm cú đánh nhẹ đi chứ không xoá được cú đánh. Nếu acid đến cả ngày thì cái két lớn nhất cuối cùng cũng đầy. Vì vậy tế bào sống còn bơm proton ra ngoài và đốt acid thành carbon dioxide. Hệ đệm cho chúng thời gian để làm việc đó.

## Một nhóm đứng ngay ở mép {#sec:wat-histidine}

Bây giờ hãy trở lại với dòng lạ trong bảng của @sec:wat-which-one.

::: example ex:wat-histidine (Histidine giữa 7,4 và 6,8)
Histidine trong một chuỗi có $\mathrm{p}K_\mathrm{a} = 6{,}54$. Bao nhiêu phần của nó mang điện ở pH 7,4, và bao nhiêu ở pH 6,8?

*Lời giải.* Histidine mang điện khi *có* proton. Ở pH 7,4, phần không có proton là $1/(1 + 10^{6{,}54 - 7{,}4}) = 1/(1 + 0{,}138) = 0{,}88$, nên 12 phần trăm mang điện. Ở pH 6,8, phần không có proton là $1/(1 + 10^{-0{,}26}) = 0{,}65$, nên 35 phần trăm mang điện.

*Kiểm tra.* Cả hai lần pH đều ở trên $\mathrm{p}K_\mathrm{a}$, nên phần mang điện phải dưới một nửa. Tỉ số giữa có và không có proton đi từ 0,138 đến 0,550, tức gấp $10^{0{,}6} = 4{,}0$ lần, đúng như phải thế với 0,6 đơn vị.
:::

Hãy làm như vậy với các nhóm khác. Giữa 7,4 và 6,8, glutamic acid vẫn có hơn 99 phần trăm mang điện âm, và lysine vẫn có hơn 99 phần trăm mang điện dương. Chỉ histidine thay đổi, và nó thay đổi gấp ba lần.

::: figure fig:wat-histidine {fig=b1-02-histidine-at-the-edge width=0.95}
Điện tích của ba nhóm theo pH: glutamic acid, histidine và lysine trong một chuỗi. Dải xám đi từ pH 6,8 đến 7,4. Trong dải này, hai đường cong nằm ngang, còn histidine đang ở giữa dốc. Tính từ các giá trị $\mathrm{p}K_\mathrm{a}$ đo được [@thurlkill2006].
:::

Điều đó làm cho nó thành một *cảm biến*. Protein nào phải nhận ra khi pH giảm một chút thì cần một nhóm sẵn sàng ngả sang bên kia. Ở Chương 6 bạn sẽ thấy haemoglobin buông oxygen ra ở nơi máu acid hơn một chút, và các histidine có góp phần. Ở Chương 7, cũng nhóm này chuyền proton qua lại nhiều lần trong một giây, vì nó nhận vào và buông ra đều dễ như nhau.

::: check chk:a-cell-holds-its-ph
1. Vì sao acetic acid, với $\mathrm{p}K_\mathrm{a} = 4{,}76$, là một hệ đệm kém cho tế bào?
2. Một dung dịch đệm có mọi thứ gấp đôi. pH của nó ra sao, và dung lượng đệm ra sao?
3. pH của một tế bào giảm 0,1. Số $\ce{H+}$ tự do tăng lên bao nhiêu lần?
4. Vì sao histidine là cảm biến cho pH của máu tốt hơn lysine?
:::
