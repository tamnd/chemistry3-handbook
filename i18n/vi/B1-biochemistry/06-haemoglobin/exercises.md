---
title: Bài tập
source: content/B1-biochemistry/06-haemoglobin/exercises.md
source_hash: c7874d55
translator: agent:vi-2026-12
reviewed_by: ""
---

Một sao là bước đầu tiên. Hai sao cần hai ý, hoặc một bức hình, hoặc những con số của người khác. Ba sao có thể mất cả một buổi tối, và mỗi bài như thế có một gợi ý trong phần lời giải. Ba áp suất trở lại nhiều lần: 13,3 kPa ở phổi; 5,3 kPa trong máu trở về lúc nghỉ; và 2,7 kPa trong một cơ bắp làm việc nặng. Máu có áp suất nửa đầy 3,55 kPa và hệ số Hill 2,7, nếu bài không nói gì khác.

Không bài nào ở đây là lời khuyên cho một cơ thể. Các áp suất là mô hình, và các phân tử ở trên giấy.

## Những bước đầu tiên

::: exercise exr:hbn-two-loads {level=1 kind=computation}
Một chất chở có một chỗ có $p_{50}$ = 2,0 kPa.

1. Tính độ bão hoà của nó ở 8,0 kPa và ở 2,0 kPa. Giữa hai áp suất ấy, nó giao được bao nhiêu?
2. Làm như vậy với máu.
3. Chất nào trong hai chất đầy hơn ở 8,0 kPa, và chất nào đầy hơn ở 2,0 kPa?
4. Hãy cố tìm bốn giá trị này trong @fig:hbn-slide-hill. Hình giúp được cho giá trị nào, và vì sao không giúp được cho các giá trị kia?
:::

::: exercise exr:hbn-count-oxygen {level=1 kind=computation}
**Có bao nhiêu?** Một lít máu có 150 g haemoglobin với khối lượng mol 64 458 g/mol.

1. Một lít gắn được bao nhiêu phân tử oxygen?
2. Một hồng cầu có khoảng 270 triệu phân tử haemoglobin [@wikipediaredbloodcell2026]. Nó chở được bao nhiêu phân tử oxygen?
3. Theo hai con số này, một lít máu phải có bao nhiêu hồng cầu?
:::

::: exercise exr:hbn-neighbours {level=1 kind=context views=true}
Hãy nhìn @fig:hbn-pocket. Hình cho thấy các nguyên tử trong không gian.

1. Đổi hình thành một danh sách: viết ra sáu láng giềng của sắt, và với mỗi láng giềng, nói nó thuộc về vòng, về chuỗi hay về khách.
2. Đổi danh sách thành một hình phác nhìn từ bên cạnh, với vòng là một vạch. Ghi hai khoảng cách trong bài vào cạnh hai liên kết của bạn.
3. Bạn sẽ lấy đi nguyên tử nào để được dạng sẫm? Trong hình phác của bạn, còn gì thay đổi nữa?
4. Histidine thứ hai, ở gần khách, không nằm trong sáu láng giềng. Nó làm gì?
:::

::: exercise exr:hbn-left-or-right {level=1 kind=context}
Với mỗi thay đổi, hãy nói đường cong của máu dời sang trái, sang phải, hay đứng yên. Nêu lí do trong một câu.

1. pH giảm từ 7,4 xuống 7,3.
2. Nhiệt độ giảm từ 37 °C xuống 34 °C.
3. Hồng cầu chứa nhiều BPG hơn.
4. Ở phổi, carbon dioxide rời khỏi máu.
5. Máu chỉ có một nửa số hồng cầu.
:::

## Hai ý cùng một lúc

::: exercise exr:hbn-high-mountain {level=2 kind=data}
Càng lên cao không khí càng loãng. Ở khoảng 5000 m, áp suất của nó bằng một nửa ở mặt biển, và ở 8848 m thì bằng một phần ba [@wikipediahighaltitude2026]. Hãy giả sử áp suất oxygen trong phổi cũng giảm như thế (@fig:hbn-mountain). Đây là một mô hình trên giấy. Một cơ thể thật thay đổi hơi thở và máu của nó, và trang này không cho lời khuyên nào về việc leo núi.

1. Tính ba áp suất trong phổi từ 13,3 kPa, và độ bão hoà của máu ở mỗi áp suất.
2. Trong mỗi trường hợp, máu giao bao nhiêu cho một cơ bắp ở 2,7 kPa?
3. Ở 5000 m, áp suất đã mất 50 phần trăm. Máu đã mất bao nhiêu phần oxygen nó chở? Phần nào của đường cong giải thích điều này?
4. Làm câu 1 và câu 2 với một chất chở có một chỗ, cùng áp suất nửa đầy. Chất chở nào bị thiệt nhiều hơn?
:::

::: figure fig:hbn-mountain {fig=b1-06-problem-high-mountain width=1}
Cho @exr:hbn-high-mountain. Áp suất oxygen trong phổi ở ba độ cao, nếu nó giảm giống như áp suất không khí.
:::

::: exercise exr:hbn-two-points {level=2 kind=computation}
Một mẫu máu đầy 25 phần trăm ở 2,36 kPa và đầy 75 phần trăm ở 5,33 kPa.

1. Từ @eq:hbn-hill, hãy chỉ ra rằng $Y/(1 - Y) = (p/p_{50})^{n_\mathrm{H}}$.
2. Tìm hệ số Hill từ hai điểm.
3. Tìm áp suất nửa đầy. Bạn làm được bằng hai cách. Hai cách có cho cùng kết quả không?
4. Có người chỉ đọc được các áp suất với độ nghi ngờ 5 phần trăm. Khi đó ta biết hệ số Hill chắc đến đâu?
:::

::: exercise exr:hbn-firm-carrier {level=2 kind=data}
Lấy những chất chở có hệ số Hill của máu, 2,7, và bốn áp suất nửa đầy khác nhau. Bảng này cho độ bão hoà của chúng.

| $p_{50}$ theo kPa | ở 13,3 kPa | ở 5,3 kPa | ở 2,7 kPa |
| ------------ | ------------ | ------------ | ------------ |
| 1,0 | 0,999 | 0,989 | 0,936 |
| 3,55 | 0,973 | 0,747 | 0,323 |
| 6,0 | 0,896 | 0,417 | 0,104 |
| 10,0 | 0,684 | 0,153 | 0,028 |

1. Tính xem mỗi chất giao được bao nhiêu lúc nghỉ và lúc làm việc nặng.
2. Chất thứ nhất có một đường cong chữ S đẹp. Vì sao nó vẫn thất bại?
3. Lúc làm việc nặng, chất thứ ba thắng máu. Hãy nêu hai lí do vì sao có nó thì vẫn là liều.
4. "Chỗ ngồi càng tốt thì chất chở càng tốt." Hãy sửa câu này.
:::

::: exercise exr:hbn-before-birth {level=2 kind=context}
Máu của em bé trước khi ra đời có áp suất nửa đầy khoảng 20 mmHg [@woyke2022], còn máu người lớn là 26,6 mmHg. (Nguồn của @sec:acid-lets-go ghi 2,5 kPa, thấp hơn 20 mmHg này một chút.) Trong bức vách giữa hai dòng máu, oxygen có áp suất khoảng 4,0 kPa. Lấy 2,7 làm hệ số Hill cho cả hai.

1. Tính độ bão hoà của cả hai loại máu ở 4,0 kPa.
2. Vì sao oxygen đi từ mẹ sang con mà không đi ngược lại?
3. Em bé phải trả giá gì cho việc giữ chặt hơn? Tính độ bão hoà của cả hai ở 2,7 kPa.
4. Trong khe giữa các chuỗi, có một amino acid khác đi. Hãy giải thích trong ba câu vì sao điều này làm thay đổi được việc giữ oxygen ở một chỗ cách xa đó.
:::

::: exercise exr:hbn-without-carrier {level=2 kind=computation}
Không có chất chở, máu chỉ có phần oxygen tan trong nó. Ở 13,3 kPa, đó là 0,138 mmol/L, và nó tỉ lệ với áp suất.

1. Một lít sẽ giao được bao nhiêu oxygen giữa 13,3 và 5,3 kPa?
2. Một cơ thể đang nghỉ dùng khoảng 10,5 mmol oxygen mỗi phút. Tim sẽ phải bơm bao nhiêu lít mỗi phút?
3. Lúc nghỉ, một quả tim bơm khoảng 5 lít mỗi phút. Haemoglobin giúp được bao nhiêu lần?
4. Con số này lớn hơn hay nhỏ hơn 65 của @ex:hbn-per-litre? Vì sao hai số không bằng nhau?
:::

::: exercise exr:hbn-change-one-side-chain {level=2 kind=context views=true}
**Thay một mạch bên, trên giấy.** @fig:hbn-protons cho thấy gốc cuối cùng của chuỗi β, His 146. Hãy đặt vào chỗ của nó một mạch bên như dầu, loại không bao giờ nhận proton.

1. Vẽ đầu chuỗi trong hình dạng T và trong hình dạng R, một lần với histidine và một lần với mạch bên như dầu. Đánh dấu mỗi điện tích ở pH 7,4.
2. Chỗ tiếp xúc nào đã mất, và mất trong hình dạng nào?
3. Đường cong dời về phía nào, và vì sao?
4. Điều gì xảy ra với con số 0,48 của @eq:hbn-bohr: nó tăng, giảm hay giữ nguyên? Nó có bằng 0 không?
:::

## Những câu hỏi dài hơn

::: exercise exr:hbn-factor-for-all {level=3 kind=derivation}
**Hệ số 81 và họ hàng của nó.**

1. Từ @eq:hbn-hill, hãy dẫn ra xem áp suất phải tăng bao nhiêu lần để đi từ $Y = 0{,}1$ đến $Y = 0{,}9$, với hệ số Hill bất kì.
2. Tìm con số tương tự cho quãng từ $Y = y$ đến $Y = 1 - y$. Nó cho bao nhiêu với $y = 1/4$ và máu?
3. Chỉ ra rằng độ dốc của đường cong trên trục lôgarit, $\mathrm{d}Y/\mathrm{d}\ln p$, là $n_\mathrm{H}\,Y\,(1 - Y)$. Nó lớn nhất ở đâu?
4. Hai chất chở có cùng một tỉ số áp suất giữa 10 và 90 phần trăm. Chúng có nhất thiết giao như nhau giữa phổi và cơ bắp không?
:::

::: exercise exr:hbn-one-second {level=3 kind=estimation}
**Có bao nhiêu?** Trong một cơ thể đang nghỉ, mỗi giây có bao nhiêu phân tử haemoglobin rời khỏi tim?

1. Hãy ước lượng từ những gì bạn biết: lượng máu tim bơm trong một phút (khoảng 5 L), lượng haemoglobin trong một lít, và số Avogadro.
2. Cũng trong giây ấy, những phân tử haemoglobin này cho cơ thể bao nhiêu phân tử oxygen?
3. Kiểm tra các con số của bạn bằng một cách khác. Mỗi phút, máu mang đến cho một cơ thể đang nghỉ khoảng 1 L khí oxygen, và cơ thể dùng khoảng một phần tư [@wikipediacardiacoutput2026].
4. Con số nào của bạn kém chắc nhất, và kết quả có thể sai bao nhiêu?
:::

::: exercise exr:hbn-not-more-than-seats {level=3 kind=derivation}
**Hệ số Hill không thể lớn hơn số chỗ.** Một phân tử có $N$ chỗ. Gọi $w_k$ là trọng số của các trạng thái có $k$ khách ở áp suất 1. Ở áp suất $p$, phần số phân tử có $k$ khách là $w_k\,p^k/Z$ với $Z = \sum_k w_k\,p^k$. Mọi $w_k$ đều dương hoặc bằng 0.

1. Chỉ ra rằng số khách trung bình, $\bar k = N Y$, thoả mãn $\mathrm{d}\bar k/\mathrm{d}\ln p = \overline{k^2} - \bar k^{\,2}$. Đây là phương sai của $k$.
2. Định nghĩa hệ số Hill tại chỗ là độ dốc của $\ln\!\big(Y/(1 - Y)\big)$ theo $\ln p$. Chỉ ra rằng nó bằng $(\overline{k^2} - \bar k^{\,2})/\big(N\,Y\,(1 - Y)\big)$.
3. Chỉ ra rằng nó không bao giờ lớn hơn $N$. Khi nào nó bằng $N$?
4. Nếu bạn không biết gì khác về phân tử, con số 2,7 của máu cho bạn biết gì về số chỗ?
:::

::: exercise exr:hbn-flat-curve {level=3 kind=data}
**Một đường cong quá thoải.** Có người có một dung dịch protein gắn oxygen và đo độ bão hoà của nó. Các con số là số tự đặt ra cho bài này.

| $p$ theo kPa | 0,1 | 0,25 | 0,5 | 1 | 2 | 4 | 8 | 16 | 40 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $Y$ | 0,09 | 0,18 | 0,28 | 0,39 | 0,50 | 0,61 | 0,72 | 0,82 | 0,91 |

1. Đọc áp suất nửa đầy. Áp suất phải tăng khoảng bao nhiêu lần để đi từ 10 đến 90 phần trăm? So với 81.
2. Tính hệ số Hill từ các điểm ở 1 và 4 kPa.
3. Người ấy nói: "Các chỗ cản trở nhau." Hãy tìm một cách giải thích khác, trong đó mỗi chỗ hoạt động riêng rẽ, và thử nó bằng con số ở ba áp suất.
4. Có thể đo gì để phân xử giữa hai cách giải thích?
:::

::: exercise exr:hbn-ice-fish {level=3 kind=context}
**Một con vật không có haemoglobin.** Ở vùng biển quanh châu Nam Cực có những loài cá mà máu trong như nước. Chúng không có haemoglobin. Nước ở đó có nhiệt độ từ −1,8 đến 2 °C. Một lít máu của chúng chở chưa đến 20 phần trăm lượng oxygen so với những loài cá họ hàng có máu đỏ. Chúng có nhiều máu gấp khoảng bốn lần các loài ấy, và tim chúng bơm gấp khoảng năm lần [@wikipediaicefish2026].

1. Tính xem trong một phút máu của chúng mang đến được bao nhiêu oxygen, so với một loài họ hàng máu đỏ. Có bằng nhau không?
2. Nêu hai lí do hoá học vì sao điều này làm được trong nước lạnh mà không làm được ở một vùng biển ấm.
3. Nếu trong máu của loài cá này có một chất chở một chỗ, với áp suất nửa đầy của myoglobin, thì nó có khá hơn không? Hãy dùng @fig:hbn-ice-fish.
4. Con vật này nói gì về câu "Sự sống cần haemoglobin"?
:::

::: figure fig:hbn-ice-fish {fig=b1-06-problem-ice-fish width=1}
Cho @exr:hbn-ice-fish. Ba chất chở giữa một cái mang ở 13 kPa và một cơ bắp ở 3 kPa: chỉ có khí hoà tan, một chỗ với áp suất nửa đầy 0,31 kPa, và máu đỏ. Các áp suất là số tự đặt ra cho trang này. Với khí hoà tan, thanh cho biết phần giao được trong lượng chất lỏng đã nhận.
:::
