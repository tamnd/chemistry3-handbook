---
title: Cân bằng là một bài toán tuyến tính
source: content/P2-general-chemistry-reactions-and-energy/01-what-does-an-equation-promise/03-balancing-is-linear.md
source_hash: 8906f51c
translator: agent:vi-2026-12
reviewed_by: ""
---

Một bếp cồn dã ngoại đốt ethanol. Ngọn lửa lấy oxygen từ không khí, cho ra carbon dioxide và nước. Mỗi chất bao nhiêu phân tử? Bạn có thể thử các con số cho đến khi mọi nguyên tử đều khớp. Lần này ta làm cách khác: đặt tên cho bốn số chưa biết.

$$ a\,\ce{C2H5OH} + b\,\ce{O2} \longrightarrow c\,\ce{CO2} + d\,\ce{H2O} $$

Bây giờ đếm từng nguyên tố một. Mỗi phân tử ethanol mang vào 2 nguyên tử carbon, và mỗi $\ce{CO2}$ mang đi một. Vậy $2a = c$. Mỗi phân tử ethanol mang vào 6 nguyên tử hydrogen, và mỗi phân tử nước mang đi hai. Vậy $6a = 2d$. Oxygen vào cùng cả hai chất và ra cùng cả hai chất: $a + 2b = 2c + d$.

Đó là ba phương trình nhỏ, giải nhẩm cũng được. Phương trình thứ nhất cho $c = 2a$. Phương trình thứ hai cho $d = 3a$. Thay cả hai vào phương trình thứ ba: $a + 2b = 4a + 3a$, vậy $2b = 6a$ và $b = 3a$. Hãy nhìn xem điều gì vừa xảy ra. Tất cả đều phụ thuộc vào $a$. Chọn $a = 1$ là mọi số khác được xác định:

::: reaction rxn:eqp-ethanol (Ngọn lửa ethanol)
$$
\ce{C2H5OH(l) + 3O2(g) -> 2CO2(g) + 3H2O(l)}
$$
:::

Nếu bạn chọn $a = 2$, cả bốn số tăng gấp đôi, và đó là cùng một phản ứng xảy ra hai lần. Không cách chọn $a$ nào cho một tỉ lệ khác. Câu hỏi ở cuối mục trước đã có lời giải. Khi thử các con số và tìm được một đáp án, bạn không biết còn đáp án thứ hai hay không. Khi giải các phương trình, bạn biết.

::: example ex:eqp-ethanol (Mười gam ethanol)
Một chiếc bếp đốt \qty{10.0}{g} ethanol, có $M = \qty{46.069}{g/mol}$. Bao nhiêu $\ce{CO2}$ tạo thành, và ngọn lửa lấy bao nhiêu oxygen?

Lượng ethanol là
$$ \frac{\qty{10.0}{g}}{\qty{46.069}{g/mol}} = \qty{0.2171}{mol}. $$
Mỗi phân tử cho hai $\ce{CO2}$, với 44,009 g/mol:
$$ 2 \times \qty{0.2171}{mol} \times \qty{44.009}{g/mol} = \qty{19.1}{g}. $$
Mỗi phân tử lấy ba $\ce{O2}$, với 31,998 g/mol:
$$ 3 \times \qty{0.2171}{mol} \times \qty{31.998}{g/mol} = \qty{20.8}{g}. $$
Ngọn lửa lấy từ không khí số gam gấp đôi số gam lấy từ bình cồn (@fig:eqp-ten-grams).
:::

::: figure fig:eqp-ten-grams {fig=p2-01-ten-grams width=1}
Mười gam ethanol và những gì đi cùng. Hai thanh dài bằng nhau, 30,8 g. Bạn chỉ trả tiền cho đoạn đầu tiên.
:::

## Một bảng cho cả phản ứng {#sec:eqp-composition-matrix}

Ba phương trình nhỏ có vế trái và vế phải. Ta có thể bỏ sự phân biệt này. Hãy đếm những gì đi vào với dấu trừ và những gì đi ra với dấu cộng. Với ngọn lửa ethanol, bạn viết $-1$, $-3$, $+2$ và $+3$. Một số kèm dấu như thế gọi là [số tỉ lượng]{.idx}, kí hiệu $\nu$, chữ Hi Lạp nuy. Bây giờ câu "vào bao nhiêu ra bấy nhiêu" trở thành "tổng bằng không", và tất cả những gì bạn biết nằm gọn trong bảng của @fig:eqp-composition-matrix.

::: figure fig:eqp-composition-matrix {fig=p2-01-composition-matrix width=1}
Các nguyên tử của ngọn lửa ethanol. Mỗi cột là một phân tử: đi dọc cột màu xám, bạn có một ethanol. Mỗi hàng là một nguyên tố: đi ngang hàng có khung, bạn có mọi chỗ mà hydrogen có thể ở. Mỗi hàng cho một phương trình.
:::

Hãy đọc bảng theo cả hai chiều. Đọc dọc một cột, bạn thấy hoá học, vì các số là chỉ số của một công thức. Đọc ngang một hàng, bạn thấy sổ sách. Các số chưa biết, từ $\nu_1$ đến $\nu_4$, đứng dưới các cột.

::: derivation der:eqp-kernel (Cân bằng là giải $A\nu = 0$)
Gọi $a_{\mathrm{EJ}}$ là số nguyên tử của nguyên tố E trong một hạt của chất J. Khi phản ứng xảy ra một lần, số hạt của J thay đổi $\nu_\mathrm{J}$. Vì thế số nguyên tử E thay đổi $a_{\mathrm{EJ}}\,\nu_\mathrm{J}$. Hãy cộng lại cho mọi chất. Không nguyên tử nào sinh ra hay mất đi, nên tổng bằng không:
$$ \sum_\mathrm{J} a_{\mathrm{EJ}}\,\nu_\mathrm{J} = 0 \quad \text{với mỗi nguyên tố E.} $$ {#eq:eqp-kernel}
Điện tích cũng không được thay đổi. Nó cho thêm một phương trình cùng dạng, trong đó điện tích của hạt thay cho số nguyên tử. Hãy viết các số $a_{\mathrm{EJ}}$ thành một bảng $A$, mỗi nguyên tố một hàng và thêm một hàng cho điện tích. Khi đó tất cả các phương trình này viết chung là $A\nu = 0$.

Với ngọn lửa ethanol, các hàng của C, H và O là
$$ 2\nu_1 + \nu_3 = 0, \qquad 6\nu_1 + 2\nu_4 = 0, \qquad \nu_1 + 2\nu_2 + 2\nu_3 + \nu_4 = 0. $$
Hai phương trình đầu cho $\nu_3 = -2\nu_1$ và $\nu_4 = -3\nu_1$. Khi đó phương trình thứ ba là $\nu_1 + 2\nu_2 - 4\nu_1 - 3\nu_1 = 0$, nên $\nu_2 = 3\nu_1$. Còn một số tự do. Gọi nó là $t$ và đặt $\nu_1 = -t$. Khi đó mọi nghiệm đều có dạng
$$ (\nu_1, \nu_2, \nu_3, \nu_4) = t\,(-1, -3, 2, 3). $$
:::

::: lean der:eqp-kernel
**Máy tính đã kiểm tra điều này.** Lean là một chương trình kiểm tra chứng minh, từng bước một. Ở đây nó đã kiểm tra ba điều. Bốn số nguyên cân bằng được ngọn lửa ethanol khi và chỉ khi chúng là một bội nguyên của $(-1, -3, 2, 3)$. Và với bất kì tập hợp chất nào, một phương trình giữ nguyên các nguyên tử và điện tích khi và chỉ khi các con số của nó là nghiệm của $A\nu = 0$. Điều thứ ba là @prop:eqp-smallest, ở ngay phần sau. Bảng $A$ được đưa vào nguyên như đã có. Lean không kiểm tra rằng ethanol cháy thành carbon dioxide và nước chứ không thành muội than.
:::

Những phương trình kiểu này, trong đó các ẩn chỉ được nhân với những con số rồi cộng lại, gọi là phương trình tuyến tính. Tất cả các nghiệm của chúng hợp lại thành [hạch]{.idx} (kernel) của bảng $A$.

## Một đường thẳng trong không gian {#sec:eqp-kernel-line}

Bạn có thể nhìn thấy hạch ấy. Hãy để nước luôn lấy hết hydrogen, tức là $d = 3a$. Còn lại ba số, và ba số là một điểm trong không gian: đi chừng này bước theo trục ethanol, chừng kia bước theo trục oxygen, rồi lên cao chừng nọ cho $\ce{CO2}$. Mỗi phương trình mà ai đó có thể viết ra bây giờ là một điểm. @fig:eqp-kernel-line vẽ vài điểm trong số đó. Điểm nào cân bằng?

::: figure fig:eqp-kernel-line {fig=p2-01-kernel-line width=1 interactive=kernel-line}
Mỗi điểm là một lần thử cân bằng ngọn lửa ethanol, viết theo thứ tự (ethanol, oxygen, carbon dioxide). Chỉ các điểm trên đường thẳng là cân bằng. Dấu chéo ở (2, 3, 1) có oxygen đúng, 8 nguyên tử vào và 8 nguyên tử ra. Nhưng có 4 nguyên tử carbon vào mà chỉ một nguyên tử ra.
:::

Các điểm cân bằng nằm trên một đường thẳng đi qua gốc. Điểm đầu tiên trên đó có toàn số nguyên là phương trình mà các nhà hoá học viết. Các điểm tiếp theo là cùng phản ứng ấy xảy ra hai lần, ba lần. Chỉ có thế thôi, hay còn một phương trình khác với toàn số nguyên nằm khuất giữa chúng?

::: proposition prop:eqp-smallest (Bộ số nguyên nhỏ nhất)
Giả sử chỉ có một số tự do, tức là các nghiệm của $A\nu = 0$ tạo thành một đường thẳng. Gọi $\nu$ là điểm đầu tiên sau gốc mà mọi số đều nguyên. Khi đó mỗi nghiệm nguyên là $\nu$ lấy một số nguyên lần.

Để thấy điều đó, hãy đi dọc đường thẳng tới một nghiệm nguyên bất kì khác. Bớt $\nu$ khỏi nó nhiều lần nhất có thể mà không đi quá gốc. Phần còn lại vẫn nằm trên đường thẳng, các số của nó vẫn nguyên, và nó ở gần gốc hơn $\nu$. Nhưng $\nu$ là điểm đầu tiên như thế. Vậy phần còn lại chính là gốc, và không còn dư gì. Ở phía bên kia của gốc là $-\nu$, cùng phương trình ấy đọc từ phải sang trái. Không điểm nào khác có tính chất này.
:::

Vậy không có gì nằm khuất ở đó. Những điểm nằm giữa các điểm nguyên cũng có nghĩa. Ở (½, 1½, 1), nửa mol ethanol cháy, và nửa mol thì chẳng có gì lạ. Nửa phân tử thì vô nghĩa, vì vậy ta chọn số nguyên.

## Chương trình máy tính làm thế nào {#sec:eqp-row-reduction}

Với bảy chất thì đầu óc ta chịu thua, còn chương trình thì không. Nó dùng cùng ý tưởng ấy, theo một trình tự cố định. Có ba phép biến đổi làm thay đổi bảng mà giữ nguyên các nghiệm. Bạn được đổi chỗ hai hàng. Bạn được nhân một hàng với một số khác không. Và bạn được cộng vào một hàng một bội của hàng khác, vì không cộng không vẫn bằng không. Nhờ đó bạn tạo ra các số không, hết cột này đến cột khác, cho đến khi mỗi hàng chỉ còn hai số (hoặc thêm vài số, nếu có nhiều hơn một số tự do). @fig:eqp-row-reduction-steps làm việc đó cho ngọn lửa.

::: figure fig:eqp-row-reduction-steps {fig=p2-01-row-reduction-steps width=1}
Bảng của ngọn lửa ethanol trên đường đi tới đáp án. $R_2$ là hàng thứ hai, và mũi tên cho biết một hàng trở thành gì. Các số không được tô nền. Ở mỗi bước, mọi số vẫn là số nguyên.
:::

Hãy đọc bảng (d) theo từng hàng. Nó nói $3\nu_1 + \nu_4 = 0$, rồi $\nu_2 + \nu_4 = 0$, rồi $3\nu_3 - 2\nu_4 = 0$. Cột cuối không có số không nào, nên $\nu_4$ là số tự do. Số nhỏ nhất làm cho mọi số khác đều nguyên là 3. Khi đó $\nu_1 = -1$, $\nu_2 = -3$ và $\nu_3 = 2$. Ta trở lại đúng ngọn lửa ban đầu.

::: simulation sim:eqp-balance (Cân bằng bằng số nguyên) {sim=balance}
Bạn đưa cho chương trình một danh sách công thức kèm điện tích, và nó trả lại mọi nghiệm của $A\nu = 0$. Nó không bao giờ dùng số thập phân, nên không có gì bị làm tròn. Chúng tôi đã thử nó với 20 phương trình có một số tự do, trong đó có cái cốc của chương này. Ở mỗi phương trình, mọi nguyên tử và mọi điện tích đều ra đúng bằng không. Có một dòng mà ít ai cân bằng được bằng cách thử:
$$ \ce{K4Fe(CN)6 + 6H2SO4 + 6H2O -> 2K2SO4 + FeSO4 + 3(NH4)2SO4 + 6CO} $$

Đây là một bài tập đếm, không phải một thí nghiệm để làm thử: carbon monoxide, CO, là một chất khí độc.
:::

## Không có đáp án, hoặc có quá nhiều {#sec:eqp-free-numbers}

Số tự do quyết định tất cả. Ngọn lửa ethanol có một số tự do. Có khi nào không có số nào không? Hãy bỏ quên nước, và chỉ hỏi chương trình về ethanol, oxygen và carbon dioxide. Hàng của hydrogen bây giờ nói $6\nu_1 = 0$, nên không có ethanol, và thế là cũng chẳng có chất nào khác. Nghiệm duy nhất là không có gì xảy ra. Hãy coi đó là một lời nhắn: danh sách của bạn thiếu một chất, hoặc có công thức sai.

Còn hai số tự do thì sao? Khi than củi cháy trong chỗ thiếu không khí, hai chất khí tạo thành: carbon dioxide và carbon monoxide (cacbon monoxit), khí độc của những bếp lò cháy kém. (Khí này không có mùi và làm chết người, nên không bao giờ đốt than trong nhà hay trong lều.) Có bốn chất mà chỉ có hai nguyên tố, tức là hai hàng cho bốn số chưa biết. Hai số được tự do, và trong @fig:eqp-two-free-numbers chúng là hai chiều của trang giấy.

Vậy đây là quy tắc. Đếm số chất, rồi trừ đi số hàng nói lên điều mới. Phần còn lại là số các số tự do. Vì sao phải là "điều mới"? Trong lò vôi, $\ce{CaCO3}$ cho $\ce{CaO}$ và $\ce{CO2}$. Có ba chất và ba hàng, thế mà vẫn còn một số tự do. Mỗi nguyên tử oxygen đi kèm một nguyên tử calcium, hoặc đi từng đôi kèm một nguyên tử carbon. Vậy hàng của oxygen bằng hàng của calcium cộng hai lần hàng của carbon, và nó không nói thêm điều gì mà hai hàng kia chưa nói.

::: figure fig:eqp-two-free-numbers {fig=p2-01-two-free-numbers width=1}
Carbon cháy cho cả hai khí. Bạn có thể tuỳ ý chọn số $\ce{CO}$ và số $\ce{CO2}$, rồi carbon và oxygen được tính theo. Mọi điểm tô đặc đều cân bằng với số nguyên. Các điểm rỗng cần nửa phân tử $\ce{O2}$. Đường thẳng chứa mọi điểm có hai $\ce{CO}$ cho mỗi $\ce{CO2}$.
:::

Các phương trình cân bằng lấp đầy một mặt phẳng, và không điểm nào hơn điểm nào. Đây không phải là thất bại của phương pháp. Trong bếp có hai phản ứng xảy ra cùng lúc, và lượng không khí quyết định mỗi phản ứng được bao nhiêu. Không có một phương trình duy nhất nào cho câu "than cháy thành $\ce{CO}$ và $\ce{CO2}$". Hãy viết hai phương trình.

Đôi khi số tự do thứ hai ẩn mình. Trong phòng thí nghiệm, người ta nhỏ hydrogen peroxide vào một dung dịch permanganate màu tím có thêm ít acid. Màu tím mất đi, và oxygen sủi lên. Có bốn hàng (Mn, O, H và điện tích) cho sáu chất, hàng nào cũng nói một điều mới, nên có hai số tự do. Đây là hai phương trình. Hãy đếm thử:
$$ \ce{2MnO4- + 5H2O2 + 6H+ -> 2Mn^2+ + 5O2 + 8H2O} $$
$$ \ce{2MnO4- + H2O2 + 6H+ -> 2Mn^2+ + 3O2 + 4H2O} $$

Cả hai đều cân bằng, và còn vô số phương trình khác nữa [@purdue2013]. Nhưng chỉ phương trình thứ nhất là đúng. Phép đếm nguyên tử không cho bạn biết điều này. Bạn cần thêm một sự thật về phản ứng, và ở đây đó là khí oxygen từ đâu ra. Mỗi $\ce{O2}$ là một phân tử peroxide đã mất hai hydrogen của mình. Vậy phải có bao nhiêu $\ce{H2O2}$ thì có bấy nhiêu $\ce{O2}$, và @fig:eqp-permanganate-peroxide cho thấy điều đó chọn ra đúng một điểm trong hàng. Ở phương trình thứ hai, hai trong ba $\ce{O2}$ phải đến từ một nơi nào khác.

::: figure fig:eqp-permanganate-peroxide {fig=p2-01-permanganate-peroxide width=1}
Số phân tử $\ce{O2}$ tạo thành theo số phân tử $\ce{H2O2}$ đã dùng, với hai ion permanganate. Mỗi chấm là một phương trình cân bằng. Đường nét đứt là sự thật thêm vào. Chúng gặp nhau ở năm và năm.
:::

Vậy đại số cho bạn tất cả những gì phép đếm nguyên tử và điện tích biết được, và nó cũng báo cho bạn khi nào chừng đó là chưa đủ. Phần còn lại phải hỏi chính cái bình phản ứng.

::: check chk:balancing-is-linear
1. Cân bằng phản ứng cháy của propane (propan), $\ce{C3H8}$, bằng bốn chữ cái.
2. Một nghiệm của $A\nu = 0$ cho hydrogen, oxygen và nước là $(-6, -3, 6)$. Bạn viết phương trình nào?
3. Bạn tìm một phương trình chỉ có $\ce{Fe2O3}$, $\ce{CO}$ và $\ce{Fe}$. Chương trình không tìm thấy gì. Vì sao, và còn thiếu chất nào?
4. Bảng cho $\ce{Cu}$, $\ce{Ag+}$, $\ce{Cu^2+}$ và $\ce{Ag}$ có bao nhiêu hàng? Hãy tìm số tự do.
5. Lấy phương trình permanganate thứ hai trừ đi phương trình thứ nhất. Còn lại gì, và đó có phải là một phản ứng bạn biết không?
:::

Số tự do $t$ trông như một thứ phiền phức, chỉ cần chọn bằng 1 cho xong. Ở mục sau, nó trở thành con số hữu ích nhất của chương. Khi trên bàn có một cái cốc thật, $t$ cho biết phản ứng đã đi được bao xa.
