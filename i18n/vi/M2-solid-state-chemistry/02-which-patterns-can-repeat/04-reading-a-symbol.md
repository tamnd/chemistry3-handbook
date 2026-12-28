---
title: Đọc một kí hiệu
source: content/M2-solid-state-chemistry/02-which-patterns-can-repeat/04-reading-a-symbol.md
source_hash: 2a5ffc01
translator: agent:vi-2026-12
reviewed_by: ""
---

Bây giờ ta có đủ các mảnh: mười bốn mạng, các phép quay, mặt gương, phép nghịch đảo, trục xoắn và mặt trượt. Một tinh thể có một bộ nhất định trong số đó, tất cả cùng một lúc. Có thể có bao nhiêu bộ, và làm sao ghi một bộ lại mà không cần vẽ?

## Hai trăm ba mươi {#sec:rpt-two-hundred-and-thirty}

Bạn không được tuỳ ý chọn các phép. Nếu tinh thể có hai phép thì nó cũng có phép "làm phép này trước, rồi phép kia". Hãy lấy một mặt gương, và một mặt gương thứ hai vuông góc với nó. Khi ấy bạn có luôn cả phép quay nửa vòng, muốn hay không cũng thế. Vậy các phép đi thành những bộ khép kín.

::: definition def:rpt-space-group (Nhóm không gian) {lean="none: định nghĩa của một từ"}
**Nhóm không gian** của một tinh thể là tập hợp mọi phép đưa tinh thể về trùng với chính nó: các bước của mạng, các phép quay, phép gương và phép nghịch đảo, các phép xoắn và phép trượt gương. Hai tinh thể có cùng loại [[space-group|nhóm không gian]] nếu ta kéo dãn và xoay được bộ này thành bộ kia, nhưng không được soi gương.
:::

::: proposition prop:rpt-count (Số nhóm không gian) {lean="none: một phép đếm lấy từ bảng phân loại đã công bố, ở đây chỉ nêu ra mà không chứng minh"}
Trong ba chiều có 230 loại nhóm không gian. Nếu một nhóm và ảnh trong gương của nó được đếm là một thì có 219.
:::

Con số này thuộc về toán học. Không ai đo nó, và không tinh thể mới nào thay đổi được nó. Lần đầu người ta đếm nó bằng tay, vào năm 1891: Fedorov ở Nga và Schönflies ở Đức, mỗi người tự làm. Fedorov đã bỏ sót hai nhóm và ghi một nhóm hai lần. Schönflies bỏ sót bốn nhóm và cũng ghi một nhóm hai lần. Họ viết thư cho nhau, so các danh sách, và đến năm 1892 thì danh sách đã đúng. Barlow ở Anh đến sau một chút, và ông bỏ sót bốn nhóm [@wikipediaspacegroup2026]. Một con số mà hai người tìm ra theo hai đường, với những chỗ sai khác nhau, là một con số đáng tin. Năm 2001, Conway và ba đồng nghiệp đếm lại theo một cách mới, với những hình vẽ dựa trên 17 hình mẫu phẳng, và lại được 219: 35 nhóm có nhiều đối xứng và 184 nhóm khác [@conway2001].

Chỗ chênh 11 từ đâu ra? Từ những cầu thang có tay. Một nhóm có $3_1$ thì có một nhóm bạn với $3_2$, và các cặp kia cũng thế. Có mười một cặp như vậy, tức là 22 nhóm [@fecher2022]. Đếm mỗi cặp là một, ta được $230-11 = 219$.

::: figure fig:rpt-map-of-230 {fig=m2-02-map-of-230 width=1}
Số nhóm không gian trong mỗi hệ. Phần sẫm chỉ có phép quay, phép xoắn và các bước, nên bàn tay trái vẫn là bàn tay trái. Mọi phần sẫm cộng lại là 65.
:::

Bây giờ hãy trở lại với điều bạn đã đoán. Mười bốn là số mạng. Ba mươi hai là số lớp còn lại khi ta quên mọi phép đẩy (@prop:wlp-count-of-classes). Còn 230 là số loại hình mẫu của các phép. Và "bao nhiêu cũng được" là câu trả lời đúng cho một câu hỏi khác: có thể có bao nhiêu tinh thể khác nhau? Vì trong ô mạng thì đặt gì cũng được.

## Một câu có ba phần {#sec:rpt-sentence}

Một kí hiệu có một chữ cái ở đầu, rồi đến nhiều nhất ba chỗ. Hãy đọc nó trong ba bước.

1. *Chữ cái.* Nó gọi tên mạng: P, C, I, F hoặc R. A và B thì như C, với các điểm nằm trên những mặt khác.
2. *Các chỗ.* Mỗi chỗ thuộc về một phương trong ô mạng. Nó cho biết có gì nằm dọc theo phương ấy hoặc vuông góc với nó. Một con số là phép quay hay phép xoắn *dọc theo* phương ấy. Một chữ $m$, $a$, $b$, $c$, $n$ hay $d$ là mặt gương hay mặt trượt *vuông góc* với nó. Có dấu gạch chéo thì có cả hai: $4/m$ là một trục bậc 4 với một mặt gương vuông góc với trục. Dấu gạch trên đầu con số thêm vào một phép nghịch đảo, nên $\bar 1$ là phép nghịch đảo và không có gì khác.
3. *Cái còn lại.* Hãy bỏ hết các phép đẩy. Phép xoắn thành phép quay, phép trượt gương thành phép gương. Cái còn lại là lớp tinh thể, và nó cho biết hệ.

::: figure fig:rpt-symbol-as-a-sentence {fig=m2-02-symbol-as-a-sentence width=1}
Kí hiệu $P2_1/c$ được tháo rời. Chữ cái nói về mạng, con số nói về trục dọc theo $b$, chữ sau dấu gạch chéo nói về mặt phẳng vuông góc với $b$. Phía dưới là danh sách bốn phép của nó.
:::

Phương nào được nói đến? Điều đó tuỳ vào hệ, và đó là thứ duy nhất bạn phải tra (@fig:rpt-places-in-the-symbol).

::: figure fig:rpt-places-in-the-symbol {fig=m2-02-places-in-the-symbol width=1}
Mỗi chỗ trong kí hiệu nói về điều gì. Trong hệ lập phương, chỗ thứ hai lúc nào cũng có số 3. Nhờ thế bạn nhận ra ngay một kí hiệu lập phương.
:::

Hãy thử với ba kí hiệu.

*$Fm\bar 3m$, tên của muối.* F: điểm ở các đỉnh và trên các mặt. Chỗ thứ hai là $\bar 3$, vậy tinh thể thuộc hệ lập phương. Chỗ thứ nhất nói: có mặt gương vuông góc với các cạnh. Chỗ cuối nói: có mặt gương vuông góc với đường chéo của các mặt. Nhiều đối xứng đến thế thì danh sách nguyên tử có thể rất ngắn.

*$P2_1/c$, tên của aspirin.* P: chỉ có các đỉnh. Chỉ có một chỗ, nên có một phương đặc biệt, và tinh thể thuộc hệ đơn tà. Dọc theo phương ấy là $2_1$. Vuông góc với nó là một mặt trượt, đẩy dọc theo $c$. Trục xoắn cùng với mặt trượt làm ra luôn một phép nghịch đảo, dù không ai ghi nó ra.

*$P4_2/mnm$, tên của rutile.* Lại là P. Con số đầu là 4, nên tinh thể thuộc hệ tứ phương, và chỗ thứ nhất nói về cạnh $c$: quay một phần tư, leo một nửa, với một mặt gương vuông góc. Chỗ thứ hai nói về các cạnh $a$ và $b$: mặt trượt với phép đẩy theo đường chéo. Chỗ thứ ba nói về các đường chéo của đáy: mặt gương.

::: derivation der:rpt-inversion-comes-free (Vì sao $P2_1/c$ có phép nghịch đảo)
Hãy lấy một trục xoắn dọc theo $b$ và một mặt trượt vuông góc với $b$. Cuốn sách ghi mọi nhóm đặt gốc toạ độ sao cho chúng có dạng
$$ S: (x,y,z)\to(-x,\ y+\tfrac12,\ \tfrac12-z), \qquad G: (x,y,z)\to(x,\ \tfrac12-y,\ z+\tfrac12) . $$ {#eq:rpt-p21c}
Hãy làm $S$ trước, rồi làm $G$. Từ $(-x,\ y+\tfrac12,\ \tfrac12-z)$, phép trượt gương làm ra
$$ \left(-x,\ \tfrac12-y-\tfrac12,\ \tfrac12-z+\tfrac12\right) = (-x,\,-y,\ 1-z) . $$
Đó là $(-x,-y,-z)$ cùng một bước dọc theo $c$. Vậy phép nghịch đảo qua gốc toạ độ có mặt trong bộ. Cùng với "không làm gì", ta có bốn phép, và hai phép bất kì trong số đó làm liền nhau lại cho một trong bốn phép, sai khác nhau vài bước của mạng.
:::

Điều này cũng cho thấy từ "khép kín" có ích gì. Một kí hiệu gọi tên hai hay ba phép, đủ để làm ra mọi phép khác. $Fm\bar 3m$ có một chữ cái và ba chỗ, và nó đứng thay cho 192 phép trong một ô mạng.

## Tinh thể dùng những nhóm nào? {#sec:rpt-most-used}

Có 230 loại. Các tinh thể có dùng chúng đều nhau không? Ta đếm được. Ngày 28 tháng 12 năm 2026, Crystallography Open Database có 535 110 mục, và trang tìm kiếm của nó cho biết mỗi kí hiệu có bao nhiêu mục [@codgroups2026].

::: figure fig:rpt-most-used-groups {fig=m2-02-most-used-groups width=1}
Phần của các mục trong Crystallography Open Database cho tám nhóm không gian hay gặp và cho nhóm của muối, đếm ngày 28 tháng 12 năm 2026 [@codgroups2026]. Ba nhóm đầu chiếm khoảng 61 trong 100 mục. Những cách viết khác nhau của cùng một nhóm được cộng lại.
:::

Còn xa mới đều (@fig:rpt-most-used-groups). Riêng một nhóm $P2_1/c$ đã có 30 trong 100 mục, và $P\bar 1$ có 23. Nhóm $Fm\bar 3m$ của muối, có mặt khắp các sách giáo khoa, chưa được một phần trăm.

Hãy đọc hình này một cách thận trọng. Cơ sở dữ liệu chứa những gì người ta đã đo. Phần lớn các mục là những phân tử có carbon, và nhà hoá học nào làm ra một phân tử mới thì cũng làm ra thêm mười phân tử giống nó. Vậy hình này không cho biết "tự nhiên" chọn như thế nào. Nó cho biết người ta đã cất gì vào ngăn kéo. Một ngăn kéo chỉ có khoáng vật sẽ cho một hình khác.

::: remark rem:rpt-two-names (Một nhóm, nhiều tên)
$P2_1/n$ có phải là một nhóm khác với $P2_1/c$ không? Không. Các cạnh $a$ và $c$ của đáy đơn tà có thể chọn theo nhiều cách. Mặt trượt đẩy dọc theo $c$ trong cách chọn này thì đẩy theo đường chéo trong cách chọn kia. Chúng tôi tìm thấy 92 200 mục với kí hiệu thứ nhất và 65 639 mục với kí hiệu thứ hai. Ai quên kí hiệu thứ hai sẽ xếp $P\bar 1$ lên hàng đầu. Trước khi đếm các tên, hãy hỏi những tên nào chỉ cùng một thứ.
:::

::: figure fig:rpt-check-read-three {fig=m2-02-check-read-three width=1}
Ba kí hiệu và sáu câu. Mỗi kí hiệu có hai câu đúng.
:::

::: check chk:reading-a-symbol
1. Ghép các câu trong @fig:rpt-check-read-three với các kí hiệu.
2. $I4_1/a$, $P6_3/mmc$, $C2/c$ và $Ia\bar 3d$ thuộc những hệ nào?
3. $Pbca$ có ba chữ sau chữ P. Vuông góc với ba cạnh có gì? Khi bỏ các phép đẩy đi thì còn lại lớp nào?
4. Trong cơ sở dữ liệu, 551 mục có $P3_121$ và 453 mục có $P3_221$. Hai nhóm này quan hệ với nhau thế nào? Bạn có nghĩ hai con số sẽ bằng nhau không?
:::
