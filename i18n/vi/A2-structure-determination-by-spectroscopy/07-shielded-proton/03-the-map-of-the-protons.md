---
title: Tấm bản đồ của các proton
source: content/A2-structure-determination-by-spectroscopy/07-shielded-proton/03-the-map-of-the-protons.md
source_hash: 265faa59
translator: agent:vi-2026-12
reviewed_by: ""
---

## Một tấm bản đồ có ranh giới mờ {#sec:shi-map}

Bạn đã biết vì sao các tín hiệu dời chỗ. Muốn dùng điều đó, bạn cần biết các chỗ. @tbl:shi-ruler được lập từ nhiều phân tử đã đo [@wikipediahnmr2026]. Hãy đọc nó như sau: một $\ce{CH2}$ có mạch ở một bên và OH ở bên kia thì đứng gần 3,5 ppm.

| Nhóm ở bên cạnh | $\ce{CH3}$ | $\ce{CH2}$ | $\ce{CH}$ |
| --- | --- | --- | --- |
| một mạch | 0,8 | 1,3 | 1,6 |
| một C=C | 1,6 | 2,0 | 2,6 |
| C=O của một ketone | 2,1 | 2,2 | 2,6 |
| một vòng benzene | 2,3 | 2,6 | 2,9 |
| một nguyên tử bromine | 2,7 | 3,4 | 4,1 |
| một nguyên tử chlorine | 3,0 | 3,4 | 4,0 |
| O của một alcohol | 3,3 | 3,5 | 3,8 |
| O của một ester | 3,6 | 4,1 | 5,0 |

Table: Cây thước của các proton: độ chuyển dịch tính bằng ppm của một hydrogen trên nguyên tử carbon ở cạnh nhóm. Giá trị thật có thể lệch 0,2 ppm, đôi khi lệch nhiều hơn. {#tbl:shi-ruler}

Đừng học thuộc lòng. Hãy tìm trật tự trong bảng.

- *Đi xuống theo bảng*, láng giềng kéo mạnh hơn. Mạch làm được ít, oxygen làm được nhiều.
- *Đi ngang bảng*, từ $\ce{CH3}$ đến $\ce{CH}$, cứ mỗi hydrogen thay bằng carbon thì thêm 0,1 đến 0,9 ppm. Carbon kéo mạnh hơn hydrogen một chút.
- *Oxygen của ester* kéo mạnh hơn oxygen của alcohol. C=O ở cạnh cũng kéo chính nguyên tử oxygen ấy, nên oxygen này lấy nhiều hơn từ phía bên kia.

Có những hydrogen không ngồi cạnh một nhóm. Chúng là một phần của nhóm. Trong các bản ghi dùng ở tập này, hydrogen trên C=C đứng từ khoảng 4,8 đến 7,7 ppm, và hydrogen trên vòng benzene từ khoảng 6,4 đến 8,1. Hydrogen của aldehyde ở gần 9,5 nếu aldehyde ngồi trên mạch, và gần 10 nếu ngồi trên vòng. Còn hydrogen trên oxygen và nitơ thì chẳng có chỗ cố định nào. Chúng có thể đứng gần như ở bất cứ đâu, và Chương 9 dành cho chúng cả một vụ án.

::: figure fig:shi-map-of-protons {fig=a2-07-map-of-protons width=1}
Tờ phổ dưới dạng bản đồ. Mỗi thanh là vùng của một nhóm, và ranh giới không sắc nét. Mũi tên cho biết tín hiệu đi về phía nào khi một láng giềng kéo electron đi. Vùng của các vòng nằm xa về bên trái, và độ âm điện không giải thích được điều đó. @sec:shi-round-the-ring thì giải thích được.
:::

Tấm bản đồ cũng gạch bỏ được. Không có tín hiệu nào từ 9 đến 10,5 ppm? Vậy một aldehyde khó mà ở lại trong danh sách. Không có gì từ 6 đến 9? Vậy một vòng benzene có hydrogen bị loại. Một vùng *trống* là manh mối mạnh, thường mạnh hơn một vùng có tín hiệu, vì một tín hiệu ở 3,5 có nhiều cách giải thích.

## Hai láng giềng {#sec:shi-two-neighbours}

Nếu một $\ce{CH2}$ có nhóm kéo ở *cả hai* bên thì sao? Cách đơn giản nhất là để cả hai cùng kéo rồi cộng lại. Lấy bước mà mỗi nhóm tạo ra kể từ giá trị trên mạch, 1,3 ppm, rồi cộng cả hai bước:
$$ \delta(\ce{X-CH2-Y}) \approx \qty{1.3}{} + (\delta_\mathrm{X} - \qty{1.3}{}) + (\delta_\mathrm{Y} - \qty{1.3}{}) . $$ {#eq:shi-two-steps}
Ở đây $\delta_\mathrm{X}$ và $\delta_\mathrm{Y}$ là các số trong cột $\ce{CH2}$ của @tbl:shi-ruler. Quy tắc này không phải là một định luật của tự nhiên. Nó là một phỏng đoán còn phải qua thử thách.

::: example ex:shi-place-it (Bốn phỏng đoán và bốn phép đo)
Trong mỗi phân tử sau đây, có một $\ce{CH2}$ đứng giữa hai nhóm. Hãy đoán trước, rồi mới nhìn vào bản ghi của BMRB [@bmrb2026].

*Acid linoleic.* $\ce{CH2}$ giữa hai C=C: $1{,}3 + 0{,}7 + 0{,}7 = 2{,}7$. Đo được: 2,77.

*3-Phenylprop-2-en-1-ol* (alcohol cinnamyl), $\ce{C6H5-CH=CH-CH2-OH}$. Giữa một C=C và một OH: $1{,}3 + 0{,}7 + 2{,}2 = 4{,}2$. Đo được: 4,25.

*4-(Hydroxymethyl)phenol* (alcohol 4-hydroxybenzyl), $\ce{HO-C6H4-CH2-OH}$. Giữa một vòng và một OH: $1{,}3 + 1{,}3 + 2{,}2 = 4{,}8$. Đo được: 4,62.

*Ethyl 3-oxobutanoate*, $\ce{CH3-CO-CH2-CO-O-C2H5}$. Giữa hai C=O, một của ketone và một của ester: $1{,}3 + 0{,}9 + 0{,}9 = 3{,}1$. Bảng không có dòng nào cho C=O của ester, nên chúng tôi lấy 2,2 cho cả hai. Đo được: 3,46.

Ba phỏng đoán lệch không quá 0,2 ppm, và phỏng đoán cuối cùng nhỏ hơn 0,4. Bạn chỉ nên trông đợi chừng ấy: *trong vòng nửa ppm*. Như vậy đủ để phân biệt một $\ce{CH2}$ ở 2,8 với một $\ce{CH2}$ ở 4,2. Nó không đủ để chọn giữa 3,4 và 3,6.
:::

Có thể đẩy quy tắc này đi xa đến đâu? Lấy một nguyên tử carbon và gắn chlorine lên nó, từng nguyên tử một. Các độ chuyển dịch là 0,22 cho $\ce{CH4}$, 3,0 cho $\ce{CH3Cl}$, 5,30 cho $\ce{CH2Cl2}$ và 7,26 cho $\ce{CHCl3}$ [@fulmer2010; @wikipediahnmr2026]. Các bước là 2,8; 2,3 và 2,0.

::: figure fig:shi-two-neighbours-add {fig=a2-07-two-neighbours-add width=1}
Một, hai, ba nguyên tử chlorine. Đường đứt nét cộng đi cộng lại bước thứ nhất. Các điểm đo nằm dưới nó, và mỗi nguyên tử mới dời tín hiệu ít hơn nguyên tử trước một chút.
:::

Mỗi nguyên tử chlorine mới đều dời tín hiệu, nhưng nguyên tử thứ ba dời ít hơn nguyên tử thứ nhất. Carbon đã cho đi phần lớn những gì nó có, và bây giờ các nguyên tử chlorine kéo lẫn nhau. Vậy @eq:shi-two-steps dành cho hai láng giềng, còn với ba láng giềng thì nó đoán quá lớn.

::: check chk:shi-place
@fig:shi-check-place có một ester với các chữ cái ở hydrogen. Phân tử này không có bản ghi nào ở đây, nên bạn chỉ có cái bảng.

1. Cho mỗi chữ cái một chỗ tính bằng ppm.
2. Nếu chỉ có các độ chuyển dịch, bạn có thể nhầm hai chữ cái nào với nhau?
3. Các tín hiệu còn có diện tích. Điều gì sẽ giúp bạn ở câu 2?
:::

::: figure fig:shi-check-place {fig=a2-07-check-place width=1}
Một ester có năm loại hydrogen. Mỗi loại đứng ở đâu trên tờ phổ?
:::
