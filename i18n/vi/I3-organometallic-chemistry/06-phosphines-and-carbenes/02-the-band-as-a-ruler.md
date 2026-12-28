---
title: Dải làm cái thước
source: content/I3-organometallic-chemistry/06-phosphines-and-carbenes/02-the-band-as-a-ruler.md
source_hash: b676d09b
translator: agent:vi-2026-12
reviewed_by: ""
---

## Một con số cho mỗi láng giềng {#sec:tol-number}

$\ce{Ni(CO)3L}$ có ba carbon monoxide, và chúng dao động cùng nhau. Với ba láng giềng như nhau ở một phía của hình tứ diện, ánh sáng tìm thấy hai dải. Ở dải có kí hiệu $\mathrm{A_1}$, cả ba cùng dài ra và cùng ngắn lại theo một nhịp. Ở dải kia, có kí hiệu $\mathrm{E}$, chúng dao động ngược nhau. Dải thứ nhất đứng cao hơn, và là một vạch nhọn, đơn lẻ. Tolman lấy dải này.

::: definition def:tol-electronic-parameter (Thông số điện tử) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Thông số điện tử** của một láng giềng L là chỗ của dải $\mathrm{A_1}$ của carbon monoxide trong $\ce{Ni(CO)3L}$, tính bằng cm⁻¹. Thông số thấp có nghĩa là L để cho kim loại giàu electron.
:::

Nó thường được gọi là TEP, viết tắt của "Tolman electronic parameter". Đến năm 1970, ông đã có thông số ấy cho bảy mươi láng giềng [@wikipediatolmanelectronic2026]. Các phosphine của chương này nằm giữa 2056 và 2115. Chúng tôi chưa mở các bài báo của chính Tolman. Các dải ở đây lấy từ bộ trang chiếu của một khoá học [@eliasmetalcarbonyls], và bộ ấy không nêu tên bài báo gốc. Các góc của mục sau lấy từ một bài báo năm 2019 có in lại các giá trị của Tolman.

## Thế là bao nhiêu? {#sec:tol-how-much}

Dịch đi 55 trên 2000 thì có vẻ nhỏ. Lò xo mềm đi bao nhiêu? Giữa hai nguyên tử dao động, độ cứng $k$ đi theo *bình phương* của con số, như với mọi quả cầu trên lò xo. Với carbon monoxide, khi đã đưa khối lượng của carbon và oxygen vào,

$$k = \left(\frac{\tilde\nu}{49.75\ \mathrm{cm^{-1}}}\right)^2\ \mathrm{N/m}$$ {#eq:tol-stiffness}

::: example ex:tol-stiffness-of-a-report (Năm phần trăm)
*Câu hỏi.* Lò xo giữa carbon và oxygen cứng bao nhiêu khi ở bên cạnh chất cho mạnh nhất trên thước, 2056, và bên cạnh chất cho yếu nhất, 2111?

*Cách làm.* $2056/49{,}75 = 41{,}33$, và bình phương của nó là 1708. $2111/49{,}75 = 42{,}43$, và bình phương của nó là 1800. Tính bằng niutơn trên mét, đó là 1708 và 1800.

*Câu trả lời.* Chất cho mạnh nhất làm ba lò xo mềm đi 92 trên 1800, tức là 5 phần trăm. Carbon monoxide tự do có 1856.

*Điều đó có nghĩa gì.* Bản tin thì yếu, nhưng cái thước thì tinh. Ta đọc được chỗ của một dải đến khoảng một cm⁻¹, mà từ chất cho mạnh nhất đến chất yếu nhất là 55. Con số 5 phần trăm cũng là một lời cảnh báo. Láng giềng thứ tư chỉ thay đổi kim loại một chút. Nó không biến nickel thành một nguyên tố khác.

*Một điều cần cẩn thận.* Ba lò xo dao động cùng nhau, nên một dải không phải là độ cứng của một lò xo. Ở đây ta so những thứ cùng loại với nhau, và để làm việc đó thì công thức ngắn là đủ tốt.
:::

## Ba nhóm cộng lại {#sec:tol-add}

Một phosphine có các nhóm khác nhau, với một nguyên tử hydrogen và hai vòng benzene, thì làm gì? Hãy thử điều đơn giản nhất: mỗi nhóm mang đến phần của riêng nó, dù nó đứng ở đâu.

::: figure fig:tol-groups-add {fig=i3-06-groups-add-up width=1}
Thông số khi không có, có hai và có ba vòng benzene ở chỗ các nguyên tử hydrogen của $\ce{PH3}$ [@eliasmetalcarbonyls]. Đường thẳng nối hai đầu. Vòng tròn rỗng là một dự đoán chứ không phải giá trị đo được.
:::

Nếu các phần cộng được với nhau thì một phosphine có một nhóm A và hai nhóm B nằm trên đường thẳng nối hai chất thuần:

$$\tilde\nu(\ce{PAB2}) = \frac{\tilde\nu(\ce{PA3}) + 2\,\tilde\nu(\ce{PB3})}{3}$$ {#eq:tol-groups-add}

Với $\ce{PH(C6H5)2}$, công thức cho $(2083{,}2 + 2 \times 2068{,}9)/3 = 2073{,}7$. Đo được là 2073,3. Có thể đó là may mắn, nên chúng tôi thử thêm với hai chất khác tìm thấy trong một bài báo khác [@hu2021].

| Phosphine | Theo đường thẳng | Trong nguồn |
| --- | ---: | ---: |
| $\ce{PH(C6H5)2}$ | 2073,7 | 2073,3 |
| $\ce{P(CH3)2C6H5}$ | 2065,7 | 2065,3 |
| $\ce{P(C2H5)2C6H5}$ | 2064,1 | 2063,7 |

Lần nào đường thẳng cũng cao quá 0,4. Chừng ấy còn nhỏ hơn mức mà ta đọc được một dải trong một phổ bình thường. Vậy với một danh sách ngắn các nhóm riêng lẻ, bạn đoán trước được cả một danh sách dài các phosphine có nhóm khác nhau. Điều này đáng giá hơn bất kì con số riêng lẻ nào trong chương, vì nhà hoá học muốn biết giá trị *trước khi* có chất.

## Một con số cho hai thứ {#sec:tol-two-things}

Bây giờ đến mặt yếu của cái thước. Cho đến đây chúng ta đã nói như thể một phosphine chỉ cho. Nhưng một nguyên tử phosphorus cũng có những đám mây trống. Chúng chống lại các liên kết của chính nó với ba nhóm, và một kim loại có thể nghiêng vào chúng như nghiêng vào carbon monoxide. Các nhóm kéo càng mạnh thì các đám mây này nằm càng thấp, và phosphine càng *nhận* nhiều.

::: figure fig:tol-two-effects {fig=i3-06-sum-of-two-effects width=1}
Hai con đường đến cùng một con số. Bên trái là một phosphine cho nhiều và nhận lại một chút. Bên phải là một phosphine cho ít hơn và không nhận gì. Các chiều cao được chọn để cho thấy ý tưởng.
:::

Carbon monoxide không thấy ai đã nhận cái gì. Nó báo kim loại giàu đến đâu vào lúc cuối, khi mọi bên đã cho và đã nhận. Vậy thông số là một *tổng*. $\ce{PF3}$ đứng ở 2111, gần chỗ của một láng giềng cho một chút và nhận rất nhiều, như chính carbon monoxide. Phần cho nhỏ hay phần nhận lớn thì một con số này không nói được.

::: pitfall pit:tol-poor-giver (Con số cao không có nghĩa là cho ít)
"2111, vậy $\ce{PF3}$ hầu như không cho gì." Con số nói rằng kim loại bên cạnh $\ce{PF3}$ nghèo electron. Điều này có thể do cho ít, do nhận nhiều, hoặc do cả hai. Hãy nói đúng điều cái thước nói: "kim loại nghèo hơn".
:::

## Ba cái một lúc {#sec:tol-seven}

Nếu ý này đúng thì ba phosphine phải làm được nhiều hơn một, và trên một kim loại khác cũng thế. Molybdenum với ba carbon monoxide và ba láng giềng L như nhau, cả ba ở cùng một phía, là một phép thử tốt. Ở đó ta có cả hai dải.

::: figure fig:tol-seven {fig=i3-06-seven-molybdenum width=1}
Bảy phức $\ce{Mo(CO)3L3}$ có ba L ở cùng một phía. Với mỗi phức: dải trên và dải dưới, giá trị trung bình của chúng, và khoảng cách giữa chúng [@eliasmetalcarbonyls]. "Dien" là một mạch có ba nguyên tử nitrogen, một mình nó giữ ba vị trí.
:::

::: example ex:tol-seven-complexes (Bản tin gấp chín lần)
*Câu hỏi.* Các dải thay đổi ra sao từ đầu trái đến đầu phải của @fig:tol-seven?

*Cách làm.* Trước hết hãy lấy trung bình. Dải dưới đại diện cho hai cách dao động, nên nó được tính hai lần. Với $\ce{PF3}$: $(2090 + 2 \times 2055)/3 = 2067$. Với pyridine: $(1888 + 2 \times 1746)/3 = 1793$. Rồi đến khoảng cách: $2090 - 2055 = 35$, và $1888 - 1746 = 142$.

*Câu trả lời.* Giá trị trung bình giảm 274, và khoảng cách tăng từ 35 lên 142.

*Điều đó có nghĩa gì.* Ba láng giềng cùng lúc làm bản tin dịch đi nhiều hơn hẳn một láng giềng. Và hãy nhìn đầu bên phải. Ở đó không còn phosphorus nào nữa, chỉ có nitrogen. Ở đây nitrogen không có, hoặc hầu như không có, đám mây trống nằm thấp, nên nó cho và nhận lại rất ít. Ba carbon monoxide phải nhận hết phần dư của kim loại. Khoảng cách kể cùng một câu chuyện: kim loại càng cho một carbon monoxide nhiều thì những cái khác càng cảm thấy rõ.
:::

Đừng đặt các con số của molybdenum lên cái thước của nickel. Một kim loại khác, ba láng giềng thay cho một, và có lẽ một dung môi khác nữa: mỗi cái thước có điểm không của riêng nó. Nhưng *thứ tự* thì như nhau. $\ce{PF3}$, $\ce{PCl3}$, $\ce{P(OCH3)3}$, $\ce{PPh3}$: trên nickel đi như thế, và ở đây cũng đi như thế.

::: figure fig:tol-check-cannot {fig=i3-06-check-what-it-cannot-say width=1}
Dùng cho phần tự kiểm tra: hãy chép năm ô và viết có hoặc không.
:::

::: check chk:tol-cannot-say
1. Hãy trả lời năm câu hỏi của @fig:tol-check-cannot. Với mỗi câu trả lời không, hãy nêu lí do trong một dòng.
2. Hãy đoán trước thông số của $\ce{P(CH3)(C6H5)2}$ từ 2064,1 cho ba nhóm methyl và 2068,9 cho ba vòng benzene.
3. Chất nào trong hai chất cho kim loại nhiều hơn, phosphine của câu 2 hay $\ce{PH(C6H5)2}$?
:::
