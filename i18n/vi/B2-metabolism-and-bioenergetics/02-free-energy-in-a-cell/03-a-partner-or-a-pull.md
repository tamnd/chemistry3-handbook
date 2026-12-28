---
title: Bạn ghép hay lực kéo
source: content/B2-metabolism-and-bioenergetics/02-free-energy-in-a-cell/03-a-partner-or-a-pull.md
source_hash: e1963f84
translator: agent:vi-2026-12
reviewed_by: ""
---

Có hai cách đàng hoàng để cho chạy một bước lên dốc trong bảng. Cách thứ nhất đổi *phản ứng*. Cách thứ hai chỉ đổi *hỗn hợp*. Người ta hay lẫn hai cách này với nhau, và gặp hôm không may thì cả hai đều bị gọi là "ghép". Sau mục này, bạn sẽ phân biệt chúng bằng một câu hỏi.

## Cách thứ nhất: có chung một phân tử {#sec:fre-shared-molecule}

Trong tế bào, ammonia (amoniac) là thứ phải cất vào một chỗ an toàn. Tế bào treo nó lên glutamate, một amino acid, và làm ra glutamine. Trang nào nói về amino acid cũng có hai chất này. Trong bảng, việc ấy lên dốc rất cao. Hai phòng thí nghiệm đã đo cả phản ứng có ATP ở pH 7 và 37 °C, và sau khi trừ đi phần của ATP thì còn lại chừng +12 kJ/mol ở nơi này và +16 ở nơi kia [@noor2013]. Ta lấy số ở giữa:

$$ \text{glutamate} + \ce{NH3} \to \text{glutamine} + \ce{H2O} \qquad \Delta G^{\circ\prime} = \qty{+14.1}{kJ/mol}. $$ {#eq:fre-glutamine}

Tế bào dùng ATP cho việc này. Và đây là câu nghe rất hay mà không giải thích gì cả: "ATP tách ra, và năng lượng ấy làm phản ứng chạy." Bằng cách nào? Hãy nghĩ đến hai phản ứng trong cùng một cái cốc (@fig:fre-side-by-side). Ở phản ứng này, nước lấy một nhóm phosphate của ATP. Ở phản ứng kia, glutamate và ammonia cần nối với nhau. Phản ứng thứ nhất toả nhiệt, và cái cốc ấm lên một chút. Phản ứng thứ hai chẳng hay biết gì. Chưa một phân tử nào của bên này từng gặp một phân tử nào của bên kia. Mỗi phản ứng đi đến chỗ nghỉ riêng của mình, như thể cái cốc là hai cái cốc.

::: figure fig:fre-side-by-side {fig=b2-02-two-side-by-side width=1}
Hai phản ứng trong một cái cốc mà không có gì chung. Phản ứng thứ nhất chạy xuống và làm nước ấm lên. Phản ứng thứ hai đứng nguyên chỗ cũ.
:::

Muốn ghép thật thì hai bên phải *có chung một phân tử*. Bên này làm ra nó, bên kia dùng hết nó. Bạn đã biết điều kiện ấy từ @def:cou-coupled. Enzyme glutamine synthetase làm việc này qua hai bước [@wikipediaglutaminesynthetase2026]:

1. ATP trao nhóm phosphate cuối cùng cho *glutamate*, không phải cho nước. ADP và glutamyl phosphate được làm ra.
2. Ammonia đẩy nhóm phosphate ra và chiếm chỗ của nó. Glutamine và phosphate tự do được làm ra.

Hãy tìm phân tử chung trong @fig:fre-shared-molecule. Đó là glutamyl phosphate. Nó là sản phẩm của bước thứ nhất và là chất đầu của bước thứ hai, và ở giữa hai bước, nó không hề rời enzyme. Cả "ATP và nước" lẫn "glutamate và ammonia" đều không bao giờ xảy ra ở đây. Đó là hai dòng trong một cuốn sách, còn enzyme thì làm việc khác.

::: figure fig:fre-shared-molecule {fig=b2-02-shared-molecule width=1}
Glutamate nhận ammonia như thế nào. Nhóm phosphate đi từ ATP sang glutamate, rồi ammonia chiếm chỗ của nó. Phân tử trong khung là phần chung của cả hai bước.
:::

*Vậy sao ta được phép cộng hai dòng trong sách?* Vì năng lượng Gibbs không nhớ đường đi. Điểm đầu giống nhau và điểm cuối giống nhau, dù bạn có đi qua glutamyl phosphate hay không. Đây lại là quy tắc của @sec:nut-same-ends, lần này với $G$.

::: example ex:fre-partner (Glutamine khi có ATP và khi không có)
Việc nối ammonia vào glutamate có +14,1 kJ/mol, còn ATP với nước có −30,5 kJ/mol, cả hai ở pH 7. Ở 37 °C, hai hằng số bằng bao nhiêu, khi có ATP và khi không có?

*Không có ATP:* $K' = e^{-14{,}1/2{,}579} = 0{,}0042$. Khi nghỉ, gần như không có glutamine.

*Có ATP:* tổng là $14{,}1 - 30{,}5 = -16{,}4$ kJ/mol, và nước triệt tiêu:
$$ \text{glutamate} + \ce{NH3} + \text{ATP} \to \text{glutamine} + \text{ADP} + \text{phosphate}, \qquad K' = e^{\qty{16.4}{}/\qty{2.579}{}} = 580. $$

Chỗ nghỉ đã dời đi một hệ số $580/0{,}0042$, khoảng 140 000.

*Chắc đến đâu?* Hai phòng thí nghiệm tìm được 270 và 1233 cho hằng số khi có ATP, và 580 nằm giữa hai số ấy. Đó là độ không đảm bảo 2 kJ/mol, tức là một hệ số 2 trong mỗi hằng số. Dấu thì chắc, còn các chữ số 5 và 8 thì không.
:::

Cái đã thay đổi là *phương trình*. Bên phải bây giờ có thêm ADP và phosphate. Đó là một phản ứng khác, với một hằng số khác. Đấy là dấu hiệu của cách thứ nhất.

## Cách thứ hai: lấy sản phẩm đi {#sec:fre-pull}

Bây giờ là một bước không có bạn ghép nào. A biến thành B, và bảng ghi +10 kJ/mol. Chẳng thấy ATP ở đâu. Nhưng B có một hàng xóm, một enzyme biến B thành C, và nó làm rất nhanh. Phân tử B nào hiện ra cũng biến mất ngay (@fig:fre-neighbour).

::: figure fig:fre-neighbour {fig=b2-02-neighbour-pulls width=1}
Một enzyme kế bên lấy B đi. Phía trên, không có enzyme ấy, B dồn lại cho đến khi số phân tử quay về bằng số phân tử đi tới. Phía dưới, B luôn hiếm, và gần như không có gì để quay về. Số hạt vi mô là tự đặt ra.
:::

Không ai cho bước thứ nhất năng lượng. Không ai đẩy. B hiếm, chỉ thế thôi, và khi sản phẩm hiếm thì $Q$ nhỏ. Nếu thương số ấy nhỏ hơn $K'$ thì bước ấy chạy theo chiều thuận (@law:fre-distance-from-rest).

::: example ex:fre-pull (Sản phẩm phải loãng đến đâu?)
Một bước có +10 kJ/mol. Sản phẩm phải loãng đến đâu để bước ấy chạy ở 37 °C? Và $\Delta G$ lớn bao nhiêu, nếu sản phẩm loãng hơn chất đầu một nghìn lần?

*Ranh giới.* $K' = e^{-10/2{,}579} = 0{,}021$. Vậy B phải ở dưới 0,021 lần A, tức là loãng hơn 48 lần.

*Loãng hơn một nghìn lần.* $\Delta G = 10 + 2{,}579 \times \ln 0{,}001 = 10 - 17{,}8 = -7{,}8$ kJ/mol.

Vậy trong câu hỏi ở đầu chương, đoán "50 lần" là đúng. Một con dốc 10 kJ/mol không phải là dốc cao.
:::

Từ phía bên kia cũng vậy. Nếu bước đứng trước làm A dồn lại thì tỉ số cũng giảm. Khi ấy các nhà hoá sinh nói đến một lực *đẩy*. Về con số thì đẩy hay kéo không khác gì nhau. Chỉ có tỉ số là đáng kể.

::: figure fig:fre-pull-and-push {fig=b2-02-pull-and-push width=1}
Ba bước nối nhau, từ A sang B, sang C, sang D. Phía trên: các giá trị chuẩn, với một con dốc ở giữa. Phía dưới: các nồng độ làm cho bước nào cũng xuống dốc, trên thang logarit. Mọi con số đều do chúng tôi đặt ra.
:::

::: figure fig:fre-pull-moves {fig=b2-02-neighbour-pulls interactive=pull-and-push width=1}
Hãy đổi tốc độ của enzyme kế bên và con dốc của bước thứ nhất. Xem B loãng đến đâu, $\Delta G$ thay đổi theo thế nào, và dòng chảy lớn bao nhiêu. A được giữ ở 1 mmol/L. Đây là một mô hình tính toán.
:::

*Kéo thì được đến đâu?* Hãy lấy +30 kJ/mol. $K'$ là $8{,}9 \times 10^{-6}$, nên với 1 mmol/L A, sản phẩm phải ở dưới 9 nmol/L. Một hồng cầu có thể tích 90 femtôlít, và trong đó chừng ấy là khoảng 500 phân tử. Một enzyme phải đi tìm số phân tử ít ỏi như thế thì chậm. Vậy kéo thì hợp với những con dốc đến 15 hay 20 kJ/mol. Cao hơn nữa, tế bào tìm một bạn ghép.

## Một câu hỏi phân biệt hai cách {#sec:fre-one-question}

@fig:fre-partner-or-pull đặt hai cách cạnh nhau. Câu hỏi là: *có tên của một phân tử khác hiện ra trong phương trình của bước này không?* Nếu có, đó là bạn ghép. Nếu không, đó là lực kéo.

::: figure fig:fre-partner-or-pull {fig=b2-02-partner-or-pull width=1}
Hai cách để chạy lên dốc. Bạn ghép đổi phản ứng và đổi hằng số của nó. Lực kéo để nguyên cả hai và đổi hỗn hợp.
:::

| | Bạn ghép | Lực kéo |
| ------------ | ---------------------------- | ---------------------------- |
| Cái chung | một phân tử trên enzyme, chẳng hạn glutamyl phosphate | sản phẩm, bơi trong nước của tế bào |
| Phương trình của bước | có thêm tên mới ở cả hai vế | giữ nguyên |
| $K'$ của bước | thành một hằng số khác | giữ nguyên |
| $Q$ của bước | có thêm thừa số | trở nên nhỏ |
| Cái giá | ATP thành ADP | enzyme kế bên phải xuống xa hơn |
| Hỏng khi | ATP cạn | enzyme kế bên ngừng |

Dòng áp chót đáng nhìn lại lần nữa. Kéo không phải là miễn phí. Enzyme kế bên phải làm việc với một B loãng, và chất đầu loãng làm cho $\Delta G$ của *chính nó* bớt âm. Bước thứ nhất được bao nhiêu thì bước thứ hai trả bấy nhiêu. Trên cả dãy, tổng vẫn là tổng ấy.

Phần lớn các con đường trong tập này dùng cả hai cách. Trong đường phân, ATP là bạn ghép ở hai bước, và giữa hai bước ấy có một bước chỉ nhờ kéo. Đó chính là bước ở đầu chương này.

Một nghiên cứu đã hỏi giảng viên các trường đại học xem họ giải thích ATP làm gì ở đây ra sao, và nhiều người nói đến sự giải phóng hay truyền năng lượng [@franovic2023]. (Chúng tôi chỉ đọc phần tóm tắt.) Nếu bạn giải thích điều này cho ai, hãy gọi tên phân tử chung. Khi ấy không còn chỗ nào tối nữa.

::: check chk:fre-partner-or-pull
@fig:fre-check-partner có bốn câu chuyện ngắn từ một tế bào tự đặt ra.

1. Những chuyện nào có bạn ghép, những chuyện nào có lực kéo, và chuyện nào không có cả hai?
2. Hãy gọi tên phân tử chung trong mỗi chuyện có bạn ghép.
3. Trong chuyện nào bước ấy sẽ dừng, nếu thiếu enzyme kế tiếp?
:::

::: figure fig:fre-check-partner {fig=b2-02-check-partner-or-pull width=1}
Cho @chk:fre-partner-or-pull. Bốn câu chuyện, với các phân tử X, Y, Z và W tự đặt ra.
:::
