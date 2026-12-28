---
title: Bài tập
source: content/B3-molecular-biology-for-chemists/10-switches/exercises.md
source_hash: f59a28a7
translator: agent:vi-2026-12
reviewed_by: ""
---

Nếu không nói gì khác, một tế bào có 1 fL, một phân tử trong đó là 1,66 nmol/L, có 4,6 triệu chỗ sai, và polymerase gắn yếu. Mọi tế bào và gen không có nguồn đều được tự đặt ra cho trang này.

## Những bước đầu tiên

::: exercise exr:swi-broken-parts {level=1 kind=context views=true}
::: figure fig:swi-problem-curves {fig=b3-10-problem-a-curve-with-no-end width=1}
Gen mở đến mức nào theo lượng đường, ở bốn tế bào. Tế bào 1 lành lặn, và mỗi tế bào còn lại có một bộ phận bị thay đổi. Các đường này được tự đặt ra cho trang này.
:::

1. Ở tế bào nào thiếu protein ức chế, hoặc chỗ của nó bị hỏng?
2. Ở tế bào nào protein ức chế đã mất cái túi?
3. Đường cong của tế bào 4 chưa kết thúc trên trang này. Bộ phận nào bị thay đổi, và thay đổi ra sao?
4. Vẽ điều bạn sẽ thấy ở tế bào 1 nếu nó có số protein ức chế nhiều gấp mười lần.
:::

::: exercise exr:swi-five-copies {level=1 kind=computation}
Một protein ức chế giữ chỗ của nó với $K_\mathrm{R} = \qty{1}{nmol/L}$. Hãy bỏ qua các chỗ sai.

1. Một tế bào có 5 phân tử. Chỗ ấy trống trong bao nhiêu phần thời gian?
2. Một tế bào cần bao nhiêu phân tử để đưa tỉ lệ này xuống 1 phần trăm?
3. Một tế bào lớn hơn, 3 fL, có 5 phân tử. Ở đó tỉ lệ trống là bao nhiêu?
:::

::: exercise exr:swi-half-the-cell {level=1 kind=computation}
Vẫn protein ức chế ấy trong một tế bào nhỏ 0,5 fL với 2 phân tử.

1. Nồng độ là bao nhiêu, và chỗ ấy trống trong bao nhiêu phần thời gian?
2. Một tế bào 1 fL cần bao nhiêu phân tử để có cùng tỉ lệ?
3. Một tế bào 1 fL với 4 phân tử chia thành hai nửa 0,5 fL. Tình cờ một nửa nhận 3 phân tử và nửa kia nhận 1. Tìm tỉ lệ trống ở cả hai.
:::

::: exercise exr:swi-which-way {level=1 kind=context views=true}
Một sinh viên vẽ operon của đường sữa bằng sáu mũi tên. Dấu cộng nói "cái này nhiều hơn thì cái kia nhiều hơn", và dấu trừ nói "cái này nhiều hơn thì cái kia ít đi".

| Mũi tên | Từ | Đến | Dấu |
| :---: | --- | --- | :---: |
| a | sự chép | cửa và enzyme tách đường | + |
| b | cửa | đường sữa trong tế bào | + |
| c | đường sữa trong tế bào | allolactose | + |
| d | enzyme tách đường | allolactose | + |
| e | allolactose | protein ức chế đang giữ | + |
| f | protein ức chế đang giữ | sự chép | − |

1. Dấu nào sai? Vẽ sáu mũi tên thành một vòng với các dấu đúng.
2. Đi một lần quanh vòng và nhân các dấu. Kết quả nói gì về một tế bào đã bắt đầu mở?
3. Tế bào của bạn sinh viên này sẽ làm gì khi đường sữa đến?
:::

## Hai ý cùng một lúc

::: exercise exr:swi-how-often {level=2 kind=estimation}
Một tế bào có 10 phân tử protein ức chế, với $K_\mathrm{R} = \qty{1}{nmol/L}$. Một protein ức chế ở lại trung bình 5 phút, và tế bào phân chia sau 40 phút.

1. Trong một đời 40 phút, chỗ ấy trống tổng cộng bao nhiêu phút?
2. Một quãng trống dài trung bình bao nhiêu, và có bao nhiêu quãng?
3. Khi chỗ ấy trống, một polymerase bắt đầu khoảng một lần trong một phút. Có bao nhiêu lần bắt đầu trong một đời?
4. Với các sự kiện ngẫu nhiên có trung bình $m$, xác suất để không có sự kiện nào là $\mathrm{e}^{-m}$. Bao nhiêu phần tế bào không bắt đầu lần nào trong 40 phút?
:::

::: exercise exr:swi-weights-from-picture {level=2 kind=computation views=true}
Một gen có ba trạng thái: trống với trọng số 1, polymerase với 0,05, và protein ức chế với 4.

1. Vẽ một dải dài 10 cm và chia nó cho ba trạng thái.
2. Tính mức thay đổi bằng dạng chính xác và bằng dạng ngắn của @eq:swi-fold-change.
3. Tế bào làm ra gấp đôi số protein ức chế. Vẽ dải mới, và tìm mức thay đổi mới.
4. Trạng thái nào đã nhường nhiều nhất phần dải của mình?
:::

::: exercise exr:swi-why-its-own {level=2 kind=context}
Loại đường trong túi của protein ức chế là allolactose, và enzyme tách đường làm ra nó.

1. Một tế bào có gen của enzyme tách đường bị hỏng, còn mọi bộ phận khác lành lặn. Nó nhận được đường sữa. Operon có mở không?
2. Cũng tế bào ấy nhận được một ít allolactose từ bên ngoài, và chất này vào được. Bây giờ điều gì xảy ra?
3. Một tế bào có cánh cửa bị hỏng. Điều gì xảy ra với đường sữa?
4. Vì sao một công tắc không rò rỉ chút nào lại vô dụng ở đây?
:::

::: exercise exr:swi-one-ten-hundred {level=2 kind=computation}
Một chỗ tốt hơn một chỗ sai $14\,RT$.

1. Tìm trọng số và mức thay đổi cho 1, 10 và 100 protein ức chế.
2. Vẽ ba điểm trên hai thang đi theo từng bậc mười lần, và thêm đường nối.
3. Bao nhiêu phân tử làm gen giảm một nửa?
4. Từ đâu trở đi thì số phân tử tăng mười lần làm gen giảm thêm mười lần?
:::

::: exercise exr:swi-never-lets-go {level=2 kind=context views=true}
Một protein ức chế giữ chỗ của nó tốt như trước, nhưng cái túi của nó đã đóng hẳn.

1. Vẽ bốn trường hợp của @fig:swi-helper-and-brake cho tế bào này.
2. Tế bào sống trong nước nuôi có đường sữa và không có gì khác để ăn. Điều gì xảy ra?
3. Một tế bào khác có vùng khởi động bị hỏng. Cả hai gần như không làm ra enzyme. Làm sao phân biệt chúng, nếu bạn có thể thay đổi số protein ức chế?
:::

::: exercise exr:swi-second-place {level=2 kind=computation}
Với chỗ chính và không gì khác, mười protein ức chế làm gen giảm 20 lần. Với mọi chỗ, đó là 1000 lần.

1. Vòng lặp làm trạng thái giữ tốt hơn bao nhiêu $RT$? Đó là bao nhiêu kJ/mol ở 37 °C?
2. Khi mất một chỗ phụ, gen giảm 400 lần. Chỗ bị mất ấy tốn bao nhiêu $RT$?
3. Đôi tay tự do tác động như 526 phân tử. Nồng độ của chúng là bao nhiêu?
4. Trong thể tích nào thì *một* đôi tay đậm đặc đến thế? Tính bán kính của một quả cầu có thể tích này, và so sánh nó với một trăm cặp base của DNA, 34 nm.
:::

::: exercise exr:swi-flat-end {level=2 kind=data}
Chỗ A giữ protein ức chế tốt hơn B và C. Hai nhóm đã đo nó bằng hai phương pháp [@razomejia2018; @garcia2011].

| Số đôi tay | Tỉ lệ, phương pháp thứ nhất | Số đôi tay | Tỉ lệ, phương pháp thứ hai |
| ---: | ---: | ---: | ---: |
| 22 | 0,0400 | 22 | 0,0389 |
| 60 | 0,0135 | 59 | 0,0089 |
| 124 | 0,0080 | 124 | 0,0047 |
| 260 | 0,0068 | 225 | 0,0028 |
| 1220 | 0,0049 | 1213 | 0,0015 |
| 1740 | 0,0072 | 1735 | 0,0011 |

1. Chỉ ra rằng số đôi tay nhân với tỉ lệ phải là một hằng số khi trọng số lớn.
2. Tính tích này cho mọi dòng. Mỗi bộ số liệu theo quy tắc đến đâu?
3. Giả sử một phần dư không đổi 0,005 được cộng vào mỗi tỉ lệ thật. Hãy trừ nó khỏi cột thứ nhất. Quy tắc có đúng hơn không?
4. Bạn sẽ tin bộ nào ở 1740 đôi tay, và bạn sẽ đo gì để chắc chắn?
:::

## Cho một buổi tối dài

::: exercise exr:swi-three-states {level=3 kind=derivation}
1. Suy ra mức thay đổi chính xác cho ba trạng thái có trọng số 1, $w_\mathrm{P}$ và $w_\mathrm{R}$.
2. Đưa nó về dạng
$$ \frac{1}{1 + w_\mathrm{R}/(1 + w_\mathrm{P})} . $$
3. Nói bằng lời xem một vùng khởi động mạnh làm gì với một protein ức chế.
4. Lấy $w_\mathrm{R} = 7{,}1$. Mức thay đổi lớn bao nhiêu với $w_\mathrm{P} = 0{,}05$ và với $w_\mathrm{P} = 1$?
:::

::: exercise exr:swi-noise-of-few {level=3 kind=estimation}
Số protein ức chế khác nhau từ tế bào này sang tế bào khác. Giả sử nó phân bố ngẫu nhiên quanh một trung bình $m$, sao cho một tế bào không có phân tử nào với xác suất $\mathrm{e}^{-m}$.

1. Trong một tỉ tế bào, bao nhiêu tế bào không có protein ức chế khi trung bình là 10? Và khi nó là 3?
2. Một tế bào có đúng 10 phân tử phân chia, và mỗi phân tử sang trái hay sang phải như một đồng xu. Bao lâu thì một trong hai nửa không nhận được gì?
3. Cũng câu hỏi ấy với 4 phân tử.
4. Từ số phân tử nào trở đi thì bạn gọi một công tắc là chắc chắn trước sự ngẫu nhiên? Hãy nêu lí do.
:::

::: exercise exr:swi-steepest {level=3 kind=derivation}
Một gen trống với tỉ lệ
$$ f = \frac{1}{1 + w/(1 + x)^m} , $$
với $m$ ổ khoá trên protein ức chế và một trọng số lớn $w$.

1. Lấy $x$ lớn hơn 1 rất nhiều. Chỉ ra rằng độ dốc của $f$ theo $\log_{10} x$ là $m \ln(10)\, f\,(1 - f)$.
2. Nó dốc nhất ở đâu, và dốc bao nhiêu với một ổ khoá và với hai?
3. Lượng đường phải tăng theo thừa số nào để đưa $f$ từ 10 lên 90 phần trăm?
4. Trong @fig:swi-one-lock-two-locks, các thừa số là 95 và 14. Vì sao chúng lớn hơn?
:::

::: exercise exr:swi-does-it-learn {level=3 kind=context}
Có người nói: "Tế bào đã học được rằng enzyme giúp nó sống bằng đường sữa. Vì thế nó làm ra enzyme."

Có một loại đường khớp với túi của protein ức chế mà không enzyme nào của tế bào cắt được.

1. Tế bào sẽ làm gì với loại đường này, nếu công tắc chỉ là chuyện gắn vào nhau?
2. Nó sẽ làm gì, nếu nó làm ra enzyme vì enzyme có ích?
3. Hãy lập kế hoạch cho phép thử trên giấy: bạn so sánh những trường hợp nào, và bạn đo gì?
4. Enzyme được làm ra, và nó chẳng có ích gì. Tế bào mất gì vì điều đó, và điều gì xảy ra khi chuyện này kéo dài qua nhiều thế hệ?
:::
