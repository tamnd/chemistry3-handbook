---
title: Một trăm mùi và vài mùi đáng kể
source: content/E3-food-chemistry/09-flavour/04-a-hundred-smells-and-the-few-that-count.md
source_hash: 1d43e904
translator: agent:vi-2026-12
reviewed_by: ""
---

Một phòng thí nghiệm ở Bắc Kinh tách cà phê xay ra từng chất. Máy tìm thấy 132 chất dễ bay hơi trong bốn loại cà phê, và nó cho biết mỗi chất có bao nhiêu [@chen2025coffee]. Trong loại cà phê thứ nhất, chất có lượng lớn nhất là furfuryl alcohol, 59 µg trong mỗi gam. Rồi nhóm người thử nhận một loại cà phê bỏ bớt chất này, và không ai phân biệt được nó với loại đầy đủ. Sao chất nhiều nhất lại có thể không đáng kể?

## Lượng nhỏ nhất mà người ta nhận ra {#sec:nos-threshold}

Mỗi chất mùi có một lượng mà ở dưới đó người ta không nhận ra nó. Lượng này được đo với con người. Họ nhận một dãy mẫu, từ loãng đến đặc, và bên cạnh mỗi mẫu có những mẫu khác không chứa gì. Lượng mà ở đó một nửa số người tìm ra đúng mẫu chính là cái ngưỡng.

::: definition def:nos-odour-threshold (Ngưỡng mùi) {lean="none: định nghĩa của một đại lượng đo được"}
**Ngưỡng mùi** $c_\mathrm{T}$ của một chất là nồng độ thấp nhất, trong một môi trường có nêu tên, mà ở đó một nửa nhóm người thử phân biệt được mẫu có chất ấy với mẫu không có.
:::

*Môi trường có nêu tên* là điều quan trọng. Ngưỡng trong nước không phải là ngưỡng trong không khí hay trong dầu. @fig:nos-scale có sáu ngưỡng trong nước, và một dòng cho đường trên lưỡi. Từ trên xuống dưới là hơn tám luỹ thừa của mười.

::: figure fig:nos-scale {fig=e3-09-scale-of-thresholds width=1}
Ít đến đâu là đủ: các ngưỡng đã công bố trong nước, trên một thang luỹ thừa của mười. Ngưỡng của sucrose là ngưỡng của vị. Các ngưỡng kia là của mùi. Lấy từ các nguồn [@chen2025coffee; @wikipediageosmin2026; @wikipediataste2026].
:::

::: example ex:nos-threshold (Vẫn là mười tỉ phân tử)
*Một chất có khối lượng mol 150 g/mol có ngưỡng 3 ng/kg trong nước. Ở ngưỡng ấy, trong một mililít có bao nhiêu phân tử?*

Một mililít nặng khoảng 1 g, nên nó chứa $\qty{3e-12}{g}$. Đó là $3\times10^{-12}/150 = \qty{2.0e-14}{mol}$. Nhân với $6{,}022\times10^{23}$ thì được

$$ \qty{1.2}{} \times 10^{10} \text{ phân tử.} $$

*Kiểm tra.* Mười hai tỉ là nhiều, mặc dù 3 ng trong một kilôgam là ba phần trong một triệu triệu phần. Một khối lượng tí xíu vẫn là rất nhiều phân tử. Và chỉ một phần nhỏ trong số đó rời được khỏi nước và đến được cái mảng trong mũi.
:::

Bây giờ là một lời cảnh báo. Hai ngưỡng của cùng một chất có thể khác nhau nhiều hơn hẳn mức mà bạn chấp nhận với một nhiệt độ sôi. Một danh sách nằm trong một bài báo về cà phê, và một danh sách khác nằm trong một bài báo về dầu lạc. Cả hai đều cho nước, và cả hai bài báo đều nêu cùng một cuốn sổ tay. Với 2,3,5-trimethylpyrazine, có mùi hạt rang, một bài ghi 0,022 mg/kg và bài kia ghi 1,5 mg/L [@chen2025coffee; @sun2024peanut]. Đó là chênh nhau 68 lần. Một bài tổng quan về trà đã xem các ngưỡng đã công bố của 560 chất. Với 203 chất trong số đó, ngưỡng cao nhất lớn hơn ngưỡng thấp nhất trên mười lần, và với linalool thì hai ngưỡng cách nhau 260 000 lần [@xie2026tea].

Vì sao? Vì con số này không chỉ là một tính chất của phân tử. Nó tuỳ vào những người thử, tuổi của họ, việc họ đã tập luyện ra sao và gene của họ. Nó tuỳ vào câu hỏi: "Bạn có nhận ra gì không?" cho một con số thấp hơn "Đó là gì?". Nó tuỳ vào môi trường và vào cách đưa mẫu. Vì thế một nhóm ở Munich đã đo lại ngưỡng của 84 chất mùi trong thức ăn bằng cùng một phương pháp [@czerny2008]. Khi so các ngưỡng, bạn hãy lấy chúng từ một danh sách, và ngay cả khi ấy cũng chỉ tin một chỗ khác nhau lớn.

## Xếp thứ tự các chất mùi {#sec:nos-order}

Một chất đáng kể đối với mùi khi có nhiều hơn hẳn lượng mà người ta cần để nhận ra nó. Đó là một tỉ số, và nó có tên.

::: definition def:nos-odour-activity-value (Giá trị hoạt độ mùi) {lean="none: một định nghĩa"}
**Giá trị hoạt độ mùi** của một chất trong một thức ăn là nồng độ của nó chia cho ngưỡng mùi của nó trong cùng một môi trường,

$$ \text{giá trị hoạt độ mùi} = \frac{c}{c_\mathrm{T}} . $$ {#eq:nos-oav}
:::

Một giá trị nhỏ hơn 1 nghĩa là người ta sẽ không nhận ra chất này nếu nó đứng một mình. Một giá trị lớn hơn 1 nghĩa là người ta sẽ nhận ra. Nhờ nó, ta xếp được thứ tự các chất dễ bay hơi của một thức ăn. Hãy nhớ nó là gì: một quy tắc để xếp thứ tự. Nó không đo độ mạnh.

::: example ex:nos-order (Bốn chất của một loại cà phê)
*Trong một gam cà phê xay có 59 µg furfuryl alcohol, 50 µg γ-butyrolactone, 4,3 µg furfural và 1,8 µg furaneol. Ngưỡng của chúng trong nước là 1,9; 16; 0,28 và 0,010 mg/kg [@chen2025coffee]. Hãy xếp bốn chất theo giá trị hoạt độ mùi.*

Một µg trong một gam cũng là 1 mg trong một kilôgam, nên ta chia được ngay.

| Chất | Lượng, mg/kg | Ngưỡng, mg/kg | Giá trị hoạt độ mùi |
| ------------ | ------------ | ------------ | ------------ |
| furaneol | 1,8 | 0,010 | 180 |
| furfuryl alcohol | 59 | 1,9 | 31 |
| furfural | 4,3 | 0,28 | 15 |
| γ-butyrolactone | 50 | 16 | 3,1 |

Chất ít nhất trong bốn chất lại đứng đầu danh sách. Furaneol có mùi caramel, và người ta nhận ra nó ở một phần hai trăm lượng furfuryl alcohol cần để nhận ra.

*Kiểm tra.* Hãy nhìn các đơn vị trước khi tin các con số. Các lượng là cho *bột* khô, còn các ngưỡng là cho *nước*. Hai thứ không thuộc cùng một môi trường, mà @eq:nos-oav thì đòi điều đó. Trong tách, bột gặp một lượng nước nặng gấp nhiều lần nó, và không phải mọi thứ đều đi sang nước. Trong các chất thích nước, 75 đến 100 % đi vào tách, còn trong các chất không thích nước thì chỉ 10 đến 25 % [@semmelroch1996]. Vậy cả bốn giá trị đều quá cao so với cà phê trong tách. Khoảng cách lớn giữa chất đầu và chất cuối thì vẫn còn. Khoảng cách nhỏ giữa 31 và 15 thì có thể không.
:::

::: figure fig:nos-amount {fig=e3-09-amount-is-not-smell width=1}
Sáu chất của cùng loại cà phê, vẽ hai lần. Bên trái là các lượng. Bên phải là các giá trị hoạt độ mùi. Thứ tự gần như đảo ngược. Các lượng và các ngưỡng lấy từ một bài báo [@chen2025coffee], các giá trị do chúng tôi tính từ những lượng chưa làm tròn, bột so với nước như trong bài báo. Vì thế ở đây furaneol có 176, còn trong ví dụ là 180.
:::

## Ba mươi chất mang mùi {#sec:nos-key-odorants}

Bây giờ là lời dự đoán ở đầu chương. Năm 1999, Czerny, Mayer và Grosch pha 27 chất mùi trong dầu và nước, theo những lượng mà họ đã đo được trong một loại cà phê rang. Hỗn hợp ấy gần với cà phê thật [@czerny1999]. Không phải 5, và không phải tất cả. Khoảng ba mươi.

::: figure fig:nos-key {fig=e3-09-key-odorants width=1}
Từ mọi chất dễ bay hơi của thức ăn đến những chất mang một mùi, qua ba bước. Các con số lấy từ một bài tổng quan năm 2014 và từ bài báo về cà phê năm 1999 [@dunkel2014; @czerny1999].
:::

Đây không phải là mẹo riêng của cà phê. Một bài tổng quan về nhiều thức ăn đếm được khoảng 10 000 chất dễ bay hơi, và khoảng 230 chất trong số đó là những chất đáng kể. Một thức ăn riêng lẻ cần từ 3 đến 40 chất [@dunkel2014]. Vậy các mùi của gian bếp được viết bằng một bảng chữ cái có 230 chữ, và mỗi thức ăn dùng vài chữ trong đó. Làm cho quả dâu tây ra dâu tây không phải là các chữ cái, mà là cách trộn chúng.

Làm sao biết một chất là đáng kể? Cách trung thực là bỏ nó ra. Người ta pha hỗn hợp hai lần, một lần có đủ mọi chất và một lần thiếu một chất. Một người nhận ba cái cốc, hai cốc giống nhau và một cốc khác, và phải tìm ra cốc khác ấy. Đó là *phép thử tam giác*, và bạn sẽ đếm các câu trả lời của một phép thử như thế trong bài thực hành của chương này.

Với cà phê ở Bắc Kinh, phép thử này cho hai điều bất ngờ. Furfuryl alcohol có giá trị hoạt độ mùi 31, và không ai thấy thiếu nó. Hydroxyacetone chỉ có 1,7, vậy mà người ta thấy thiếu [@chen2025coffee]. Vậy thứ tự theo @eq:nos-oav là một phỏng đoán đầu tiên tốt, rồi sau đó con người quyết định. Có hai lí do dễ nêu ra. Trong một hỗn hợp, các chất mùi che nhau hoặc giúp nhau, và tỉ số này không biết gì về những chất khác. Và độ mạnh của một mùi không tăng cùng nhịp với lượng.

Lí do thứ hai có một con số. Với mùi của heptane, độ mạnh tăng theo lượng luỹ thừa 0,6 [@wikipediastevens2026]. Nhiều gấp mười lần thì mùi mạnh gấp $10^{0{,}6} = 4$ lần, không phải mười lần. Mỗi chất có một số mũ riêng. Vậy một giá trị hoạt độ mùi 100 không phải là "mạnh gấp đôi" giá trị 50.

## Cùng những nguyên tử, khác mùi {#sec:nos-mirror}

Có một cặp phân tử giống nhau ở mọi thứ mà ta đã dùng cho đến đây. Hai phân tử có cùng công thức, cùng áp suất hơi và cùng $K_\mathrm{aw}$. Một phân tử có trong bạc hà lục và có mùi của cây ấy. Phân tử kia có trong hạt caraway và có mùi của hạt ấy. Chúng là hai tay của carvone (@fig:nos-twins), và chỗ khác nhau này đã được kiểm tra cẩn thận, kể cả bằng cách biến tay này thành tay kia [@friedman1971].

::: figure fig:nos-twins {fig=e3-09-mirror-twins-smell width=1 interactive=mirror-twins-smell}
Hai phân tử carvone với một tấm gương ở giữa. Bên trái là tay của bạc hà lục, bên phải là tay của caraway. Trên màn hình, bạn xoay được từng phân tử trước mô hình của một cái túi có bốn vị trí. Một tay khớp được cả bốn, tay kia thì không bao giờ.
:::

Làm sao mũi biết được? Vì các thụ thể của nó là protein, và một protein cũng là một bàn tay. Tay trái không vừa găng tay phải, và một trong hai phân tử carvone không vừa lắm với cái túi nhận phân tử kia. Người ta đã nghiên cứu một thụ thể của con người cho carvone bằng một mô hình tính toán của cái túi và bằng những thụ thể bị thay đổi ở từng chỗ một. Nó trả lời cho tay này rõ hơn hẳn cho tay kia [@geithe2017].

Điều này cho thấy một chuyện về mùi mà không đồ thị áp suất hơi nào cho thấy được. Mùi không phải là một tính chất của phân tử. Nó là cuộc gặp giữa phân tử và một thụ thể. Cũng không có định luật nào nói rằng hai tay bao giờ cũng có mùi khác nhau. Trong một phép thử, hai mươi người nhận mười cặp như thế. Tính cả nhóm, họ chỉ phân biệt được ba cặp, và carvone là một trong số đó [@laska1999]. Và đôi khi chỉ có ngưỡng là khác nhau. Geosmin, mùi của đất ẩm và của củ dền, có một tay mà người ta nhận ra từ 9,5 ng/L trở lên, còn với tay kia thì cần 78 ng/L [@wikipediageosmin2026].

::: figure fig:nos-check-four {fig=e3-09-check-order-four width=1}
Bốn chất tự nghĩ ra với lượng và ngưỡng của chúng, cho các câu hỏi tự kiểm tra.
:::

::: check chk:nos-order
1. Hãy tính giá trị hoạt độ mùi của bốn chất tự nghĩ ra trong @fig:nos-check-four và xếp thứ tự chúng.
2. Một trong bốn chất có giá trị 0,5. Có được bỏ nó ra khỏi hỗn hợp mà không cần thử không?
3. Một nhà sản xuất tăng gấp đôi lượng của chất đứng đầu. Mùi của nó có mạnh gấp đôi không?
4. Hai phân tử carvone có cùng áp suất hơi. Vậy ở trong mũi, tính chất nào khác của chúng phải khác nhau?
:::

**Nếu không có nó.** Nếu các ngưỡng không khác nhau nhiều đến thế thì chất có lượng lớn nhất bao giờ cũng thắng. Trimethylpyrazine có trong cà phê và có cả trong dầu lạc của mục này. Những thức ăn có chung các chất nhiều nhất sẽ có mùi giống nhau hơn hẳn.
