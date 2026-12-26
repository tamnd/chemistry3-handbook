---
title: Ba phép thử
source: content/Q1-quantum-chemistry/12-huckel-theory/05-three-tests.md
source_hash: a43386bc
translator: agent:vi-2026-12
reviewed_by: ""
---

Một mô hình có một con số tự do thì thử được bằng một cách đơn giản. Hãy đo con số ấy hai lần, theo hai con đường. Nếu hai kết quả khớp nhau, hãy tin nó thêm một chút. Dưới đây là ba con đường: nhiệt, độ dài và màu sắc.

## Nhiệt {#sec:huc-heat}

Cho hydrogen vào một liên kết đôi thì nhiệt toả ra. Cho nó vào ba liên kết đôi không để ý gì đến nhau thì bạn được gấp ba. Benzene cho ít hơn, vì nó đã tiêu trước một phần. Phần nhiệt còn thiếu là phần lợi của đám mây, và bạn có thể đếm phần ấy theo đơn vị $\beta$.

::: example ex:huc-beta-from-heat (β từ hai nhiệt)
*Benzene và butadiene cho β bằng bao nhiêu?*

*Benzene.* Benzene với ba $\ce{H2}$ cho 206,0 kJ/mol, tính từ các nhiệt tạo thành [@linstrom2026]. Cyclohexene, có một liên kết đôi cũng trong cái vòng ấy, cho 118,8 kJ/mol, và ba lần giá trị chính xác là 356,3. Phần thiếu là 150,3 kJ/mol. Trong mô hình nó là $2\beta$. Vậy độ lớn của $\beta$ là 75 kJ/mol.

*Butadiene.* Butadiene với hai $\ce{H2}$ cho 235,9 kJ/mol. But-1-ene cho 126,5, và hai lần giá trị chính xác là 252,9. Phần thiếu là 17,0 kJ/mol. Trong mô hình nó là $0{,}472\beta$. Vậy độ lớn của $\beta$ là 36 kJ/mol.
:::

Hai phân tử, một chữ cái, và lệch nhau hai lần (@fig:huc-heats-of-six). Lỗi không nằm ở các phép đo. O1 có cùng nhiệt ấy với một giá trị tốt hơn cho butane, và tìm được 15,6 kJ/mol thay cho 17,0 (@ex:cjg-fifteen). Với giá trị đó thì $\beta$ còn nhỏ hơn nữa, 33 kJ/mol. Trong bài thực hành ở cuối chương, bạn tự tính tất cả những điều này và đi tìm lí do (@lab:huc-what-is-beta).

::: figure fig:huc-heats-of-six {fig=q1-12-heats-of-six width=1}
Nhiệt toả ra khi thêm hydrogen, cho bốn phân tử. Phần nhạt là phần còn thiếu so với các liên kết đôi riêng rẽ. Nhiệt tạo thành của các chất khí lấy từ NIST Chemistry WebBook [@linstrom2026].
:::

## Độ dài {#sec:huc-length}

Phép thử thứ hai hoàn toàn không hỏi đến $\beta$. Một liên kết có bậc cao hơn thì phải ngắn hơn. Trong @fig:huc-order-against-length, chín liên kết của năm chất được vẽ theo độ dài của chúng. Chúng nằm trên một đường thẳng,
$$ \ell = \qty{154.9}{pm} - p \cdot \qty{22.7}{pm}, $$ {#eq:huc-length}
và không liên kết nào lệch quá 3 pm. Với một bảng các số không và số một thì đó là kết quả tốt. Nhờ nó, bạn đoán được độ dài của một liên kết mà chưa ai đo.

::: figure fig:huc-order-against-length {fig=q1-12-order-against-length width=1}
Bậc liên kết từ mô hình và độ dài đo được. Số liệu cho các phân tử lấy từ các bảng hình học của NIST [@nistgeometry2022], cho than chì lấy từ Trucano và Chen [@trucano1975]. Đường thẳng được vẽ cho khớp với chín điểm.
:::

Hãy nhìn cả điểm lệch nhiều nhất. Đó là liên kết giữa của butadiene, dài hơn mức mà đường thẳng nói. Trong thực tế, các liên kết ngắn và dài của phân tử này khác nhau nhiều hơn mô hình tưởng. Cái bảng coi mọi cặp nguyên tử kề nhau là như nhau, mà một cái mạch thì không như vậy. Hãy nhớ điều này cho phép thử tiếp theo.

## Màu sắc {#sec:huc-colour}

Con đường thứ ba là ánh sáng. Nếu đám mây của ethene nhận ánh sáng, một electron đi từ $\alpha + \beta$ lên $\alpha - \beta$. Bước này cao $2\beta$. Một sóng dài 1239,84 nm mang 1 eV, nên một sóng có bước sóng $\lambda$ mang 1239,84 nm/$\lambda$, tính bằng eV.

::: example ex:huc-beta-from-colour (β từ hai màu)
*Ethene và butadiene cho β bằng bao nhiêu nếu bạn nhìn vào ánh sáng mà chúng nhận?*

*Ethene.* Dải mạnh nhất ở 171 nm [@clark2023], tức 7,25 eV. Bước là $2\beta$, nên $\beta$ có độ lớn 3,63 eV, tức 350 kJ/mol.

*Butadiene.* Dải ở 217 nm, tức 5,71 eV. Bước ở đường biên là $2 \cdot 0{,}618\beta = 1{,}236\beta$. Vậy $\beta$ có độ lớn 4,62 eV, tức 446 kJ/mol.
:::

Bây giờ chỗ lệch không còn là hai lần nữa. Ánh sáng cho một $\beta$ lớn gấp khoảng năm đến mười hai lần $\beta$ từ nhiệt. Và từ phân tử này sang phân tử khác, nó lại đổi: hexatriene, với dải ở 252 nm, cho 5,5 eV (@fig:huc-one-letter-four-values).

::: figure fig:huc-one-letter-four-values {fig=q1-12-one-letter-four-values width=1}
Một chữ cái và bốn giá trị. Độ lớn của $\beta$ từ hai nhiệt và từ hai màu, tính bằng kJ/mol và bằng eV.
:::

Khi mạch dài ra thì các mạch nói gì? @fig:huc-colours-of-chains vẽ năng lượng của ánh sáng theo khoảng chênh trong mô hình. Nếu mô hình đúng, các điểm sẽ nằm trên một đường thẳng đi qua số không. Chúng có đi xuống cùng với khoảng chênh, nhưng quá chậm, và chúng không hướng về số không. Trong mô hình, một mạch dài vô tận không có khoảng chênh, còn trong thực tế thì có. Các liên kết của nó ngắn và dài thay phiên nhau [@wikipediapolyacetylene2026], và điều này giữ cho hai mức ở đường biên cách xa nhau, như trong hình chữ nhật ở @sec:huc-square-gives-way.

::: figure fig:huc-colours-of-chains {fig=q1-12-colours-of-chains width=1}
Năng lượng của ánh sáng được nhận vào, vẽ theo khoảng chênh ở đường biên tính theo đơn vị $\beta$, cho ethene và ba mạch. Các đường nét đứt đi qua số không, một đường với $\beta$ từ nhiệt của benzene và một đường với $\beta$ từ ánh sáng của ethene. Số liệu từ hai trang mở [@clark2023; @wikipediaconjugated2026].
:::

## Chữ cái ấy giấu điều gì {#sec:huc-what-beta-hides}

$\beta$ không phải là một hằng số của thiên nhiên như điện tích của electron. Nó là một *chỗ* để mô hình cất vào tất cả những gì nó không nói ra: lực đẩy giữa các electron, cái khung chịu nhường, độ dài của các liên kết, độ xen phủ. Nhiệt so sánh hai phân tử ở trạng thái thấp nhất của chúng, và trong hiệu số thì nhiều phần trong đó triệt tiêu nhau. Ánh sáng so sánh hai trạng thái của một phân tử. Ở đó, hai electron vốn chung một hàm sau đấy lại nằm trong hai hàm khác nhau, và lực đẩy thay đổi nhiều. Vậy những thứ khác nhau chui vào chữ cái ấy, và một con số khác đi ra.

Điều này không làm cho chữ cái ấy thành vô dụng. Hãy lấy $\beta$ từ một loại phép đo, rồi dùng nó cho cùng loại phép đo ấy và cho những phân tử tương tự. Nhiệt của naphthalene cho $\beta$ bằng 71 kJ/mol, gần với 75 của benzene [@linstrom2026]. Với màu của naphthalene thì cả hai đều chẳng có giá trị gì. @fig:huc-check-beta yêu cầu bạn chọn.

::: check chk:huc-beta
1. Với mỗi câu hỏi trong @fig:huc-check-beta, hãy nói bạn sẽ lấy giá trị nào của $\beta$.
2. Phần lợi của naphthalene là $3{,}683\beta$ so với năm liên kết đôi riêng rẽ. Bạn dự đoán bao nhiêu kJ/mol?
3. Hãy dùng @eq:huc-length cho liên kết giữa hai vòng của azulene. Bậc của nó là 0,401. Độ dài đo được là 148,4 pm.
4. Có người viết "$\beta$ bằng −75 kJ/mol" trong một bảng hằng số. Bạn sẽ ghi gì bên cạnh?
:::

::: figure fig:huc-check-beta {fig=q1-12-check-beta width=1}
Cho @chk:huc-beta. Bốn câu hỏi, và bốn giá trị, mỗi giá trị đến từ một phép đo khác nhau.
:::
