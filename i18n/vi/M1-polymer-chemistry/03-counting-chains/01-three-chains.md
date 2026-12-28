---
title: Ba mạch
source: content/M1-polymer-chemistry/03-counting-chains/01-three-chains.md
source_hash: c58ffda7
translator: agent:vi-2026-12
reviewed_by: ""
---

## Hai câu trả lời thật thà {#sec:avg-two-honest-answers}

Hãy lấy đám đông nhỏ nhất có thể dạy ta điều gì đó: ba mạch trên bàn (@fig:avg-three-chains). Hai mạch có khối lượng mol 10 kg/mol. Mạch thứ ba có 40 kg/mol, gấp bốn lần.

::: figure fig:avg-three-chains {fig=m1-03-three-chains-on-a-table width=1}
Đám đông nhỏ nhất: hai mạch ngắn và một mạch dài. Mỗi hạt cườm thay cho cùng một khối lượng 5 kg/mol. Hình vẽ, không đúng tỉ lệ.
:::

Trung bình là bao nhiêu? Không ai cho đây là câu hỏi khó. Cộng lại rồi chia cho ba: $(10 + 10 + 40)/3 = 20$. Trung bình là 20 kg/mol. (Không mạch nào trên bàn dài như thế, nhưng trung bình vẫn hay như vậy.)

Bây giờ hãy hỏi cách khác. Hãy nhìn các hạt cườm chứ đừng nhìn các mạch. Có mười hai hạt cườm. Hãy đặt ngón tay lên một hạt mà không nhìn. Hạt ấy nằm trong loại mạch nào? Tám trong mười hai hạt ở trong mạch dài. Vậy một hạt được chọn ngẫu nhiên có hai phần ba cơ hội nằm trong mạch 40, và một phần ba cơ hội nằm trong mạch 10. Trung bình thì nó nằm trong một mạch $\tfrac{8}{12}\cdot 40 + \tfrac{4}{12}\cdot 10 = 30$.

Hai mươi hay ba mươi? Các mạch nói 20, các hạt cườm nói 30, và không ai nói dối (@fig:avg-ask). Ta đã hỏi hai đám đông khác nhau. Ở đám thứ nhất mỗi *mạch* có một tiếng nói. Ở đám thứ hai mỗi *gam* có một tiếng nói, và mạch dài có nhiều gam hơn.

::: figure fig:avg-ask {fig=m1-03-ask-the-chains-ask-the-grams width=1}
Ai được nói? Bên trái mỗi mạch nói một lần. Bên phải mỗi hạt cườm nói một lần, và nó nói độ dài của mạch mà nó đang ở.
:::

Bạn đã gặp chuyện này trong đời thường. Hãy hỏi hãng xe buýt xem xe của họ đông đến đâu, và hãng nói: trung bình ba mươi người. Hỏi hành khách thì họ nói: chật ních. Trong một xe đông có nhiều người để than, còn trong một xe trống thì chẳng có ai. Hãng đếm xe, còn hành khách đếm hành khách.

## Hai trung bình có tên {#sec:avg-two-names}

Gọi $N_i$ là số mạch có khối lượng mol $M_i$. Các mạch này gộp lại có một khối lượng tỉ lệ với $N_i M_i$.

::: definition def:avg-number-average (Trung bình số) {lean="none: định nghĩa của một trung bình; phát biểu Lean về cả hai trung bình thuộc về một lượt sau"}
**Khối lượng mol trung bình số** là tổng khối lượng chia cho tổng số mạch, hay đúng hơn là chia cho lượng chất của chúng:

$$ M_\mathrm{n} = \frac{\sum_i N_i M_i}{\sum_i N_i} . $$ {#eq:avg-mn}

Mỗi mạch có một tiếng nói.
:::

::: definition def:avg-mass-average (Trung bình khối) {lean="none: định nghĩa của một trung bình; phát biểu Lean về cả hai trung bình thuộc về một lượt sau"}
**Khối lượng mol trung bình khối** cho mỗi mạch một tiếng nói tỉ lệ với khối lượng của nó:

$$ M_\mathrm{w} = \frac{\sum_i N_i M_i^2}{\sum_i N_i M_i} . $$ {#eq:avg-mw}

Mỗi gam có một tiếng nói.
:::

Bình phương trong @eq:avg-mw trông lạ, và nó lại là chuyện xe buýt. Một thừa số $M_i$ là câu trả lời mà một gam đưa ra. Thừa số kia nói có bao nhiêu gam đưa ra câu trả lời ấy.

Chữ w nhỏ đến từ *weight*, trọng lượng. Sách cũ, và cả nhiều bài báo mới, nói "trung bình trọng lượng". Điều họ muốn nói chính là trung bình khối này.

Nhiều khi bạn không biết số mạch. Bạn biết mỗi loại chiếm phần $w_i$ nào của *khối lượng*. Lượng mạch trong một gam loại $i$ là $1/M_i$, vậy hai công thức có thêm một bộ mặt thứ hai:

$$ M_\mathrm{w} = \sum_i w_i M_i , \qquad \frac{1}{M_\mathrm{n}} = \sum_i \frac{w_i}{M_i} . $$ {#eq:avg-from-shares}

Công thức đầu là một trung bình bình thường. Công thức thứ hai là trung bình của các nghịch đảo. Bạn sẽ cần cặp này luôn luôn, vì phần lớn các máy cho phần của khối lượng.

::: example ex:avg-three-chains (Ba mạch, tính tay)
Trên bàn có hai mạch 10 kg/mol và một mạch 40 kg/mol.

*Theo số.* $M_\mathrm{n} = (2 \times \qty{10}{kg/mol} + \qty{40}{kg/mol})/3 = \qty{20}{kg/mol}$.

*Theo khối lượng.* Các bình phương là 100; 100 và 1600, và tổng của chúng là 1800. Tổng các khối lượng là 60. Vậy $M_\mathrm{w} = 1800/60 = 30$, tính bằng kg/mol.

*Theo con đường ngược lại.* Mạch dài có 40 trong số 60, vậy phần khối lượng của nó là $w = 2/3$. Khi ấy $1/M_\mathrm{n} = \tfrac13/10 + \tfrac23/40 = 0{,}0333 + 0{,}0167 = 0{,}050$, và $M_\mathrm{n}$ lại là 20. Hai con đường đến cùng một con số là một phép thử rẻ. Hãy dùng nó.
:::

Có một hình ảnh cho hai trung bình. Hãy đặt các mạch như những quả cân nhỏ lên một cái thước, mỗi quả ở chỗ của khối lượng mol của nó, rồi tìm điểm mà ở đó thước thăng bằng (@fig:avg-seesaw). Khi mọi quả cân nặng như nhau, thước thăng bằng ở $M_\mathrm{n}$. Khi mỗi quả cân nặng như mạch của nó, điểm thăng bằng chạy sang phải, đến $M_\mathrm{w}$.

::: figure fig:avg-seesaw {fig=m1-03-seesaw-of-two-averages width=1}
Thước thăng bằng ở 20 khi mạch nào cũng được tính như nhau, và ở 30 khi mỗi mạch được tính theo khối lượng của nó.
:::

::: check chk:avg-two-averages
Trên bàn có bốn mạch: 10; 10; 10 và 50 kg/mol (@fig:avg-check-two-averages).

1. Hai trung bình là bao nhiêu?
2. Bạn cắt mạch 50 thành năm mẩu bằng nhau. Trung bình nào thay đổi nhiều hơn?
3. Một người bạn nói: "Mẫu của cậu có khối lượng mol 20." Bạn hỏi lại điều gì?
:::

::: figure fig:avg-check-two-averages {fig=m1-03-check-two-averages width=1}
Một bảng cho phần tự kiểm tra. Hãy điền các ô trống trước, rồi chia các tổng cho nhau.
:::

## Hỗn hợp lúc đầu {#sec:avg-mixing}

Bây giờ đến dự đoán của bạn. Mười gam mạch ngắn và mười gam mạch dài: trung bình có phải là 55 000 g/mol không?

::: example ex:avg-mix-of-two (Mười gam và mười gam)
Hai loại có $M_1 = \qty{10000}{g/mol}$ và $M_2 = \qty{100000}{g/mol}$, và mỗi loại chiếm một nửa khối lượng.

*Đếm các mạch.* Mạch ngắn có $10/10\,000 = 0{,}0010$ mol. Mạch dài có $10/100\,000 = 0{,}0001$ mol. Cứ một mạch dài thì có mười mạch ngắn!

*Theo số.* 20 g chia cho 0,0011 mol, vậy $M_\mathrm{n} = 20/0{,}0011 = 18\,180$ g/mol.

*Theo khối lượng.* $M_\mathrm{w} = 0{,}5\,M_1 + 0{,}5\,M_2 = \qty{55000}{g/mol}$.
:::

Vậy 55 000 không phải là một con số sai. Đó là câu trả lời của các gam, còn câu hỏi là về các mạch. Rút một mạch ra khỏi hỗn hợp này thì mười trong mười một lần bạn được mạch ngắn. Vì thế độ dài trung bình của một mạch nằm gần đầu ngắn.

Hai trung bình theo hai quy tắc khác nhau khi bạn đổ các mẫu vào nhau.

::: proposition prop:avg-mix (Trộn hai mẫu) {lean="none: suy ra trong một dòng từ định nghĩa của hai trung bình"}
Trộn hai mẫu của cùng một polymer, với phần khối lượng $w_\mathrm{A}$ và $w_\mathrm{B}$. Khi ấy các trung bình khối cộng lại theo khối lượng, và các *nghịch đảo* của trung bình số cộng lại theo khối lượng:

$$ M_\mathrm{w} = w_\mathrm{A} M_\mathrm{w,A} + w_\mathrm{B} M_\mathrm{w,B} , \qquad \frac{1}{M_\mathrm{n}} = \frac{w_\mathrm{A}}{M_\mathrm{n,A}} + \frac{w_\mathrm{B}}{M_\mathrm{n,B}} . $$ {#eq:avg-mix}
:::

Lí do thì ngắn. Khi được rót đi, một gam vẫn ở trong mạch của nó, vậy các câu trả lời của các gam cộng lại. Còn số mạch trong bình là tổng của hai số mạch, và công thức thứ hai nói đúng điều đó.

Hãy thử chơi với nó trong @fig:avg-mix-moves. Bắt đầu chỉ với mạch dài và thêm vài mạch ngắn. Trung bình nào tụt trước? Hãy viết dự đoán ra trước khi kéo bất cứ thứ gì.

::: figure fig:avg-mix-moves {fig=m1-03-mix-two-samples interactive=mix-two-samples width=1}
Cả hai trung bình của một hỗn hợp mạch 10 000 và mạch 100 000 g/mol, tính ra. Trung bình số tụt dốc ngay ở vài phần trăm mạch ngắn đầu tiên. Trung bình khối đi xuống theo một đường thẳng.
:::

Khi 10 phần trăm khối lượng nằm trong mạch ngắn, trung bình khối đã mất 9 phần trăm và còn 91 000. Trung bình số đã mất gần một nửa và còn 52 600. Hãy nhớ điều này cho @sec:avg-dirt.

## Đám đông rộng đến đâu? {#sec:avg-how-wide}

Nếu mọi mạch dài như nhau, các mạch và các gam sẽ trả lời giống nhau. Vậy khoảng cách giữa hai câu trả lời cho biết đám đông lẫn lộn đến đâu.

::: definition def:avg-dispersity (Độ đa phân tán) {lean="none: định nghĩa của một tỉ số, không có gì để chứng minh"}
**Độ đa phân tán** của một mẫu là tỉ số của hai trung bình:

$$ \text{Đ} = \frac{M_\mathrm{w}}{M_\mathrm{n}} . $$ {#eq:avg-dispersity}
:::

Kí hiệu ấy chính là chữ Đ của tiếng Việt. Trong tiếng Anh bạn sẽ gặp cả tên cũ "polydispersity index", viết tắt là PDI. Năm 2009 hiệp hội của các nhà hoá học đề nghị bỏ nó và chỉ nói "dispersity", vì một từ vừa nói "nhiều" vừa nói "phân tán" thì nói một điều hai lần [@wikipediadispersity2026]. Một mẫu có mọi mạch bằng nhau thì có $\text{Đ} = 1$ và được gọi là *đồng đều*. Các protein trong tế bào của bạn thuộc loại này: tế bào dựng mọi bản sao của một protein với cùng số mắt xích. Không chất dẻo nào như thế. Cái chai lúc đầu có $\text{Đ} = 53\,070/18\,310 = 2{,}90$.

2,90 nghĩa là gì? Một tỉ số thì khó cảm nhận. Một độ phân tán thì dễ hơn, và hai thứ là một, chỉ khác áo.

::: derivation der:avg-dispersity-is-scatter (Độ đa phân tán là một độ phân tán) {lean="none: có thể làm trong một lượt sau; phát biểu là trung bình của bình phương bằng bình phương của trung bình cộng với phương sai"}
Hãy cho mỗi mạch một tiếng nói. Trung bình của $M$ là $M_\mathrm{n}$. Gọi $\sigma$ là độ lệch chuẩn của $M$ trên các mạch.

Trung bình của các bình phương luôn bằng bình phương của trung bình cộng với bình phương của độ lệch chuẩn. Với các mạch của ta:

$$ \frac{\sum N_i M_i^2}{\sum N_i} = M_\mathrm{n}^2 + \sigma^2 . $$

Vế trái cũng là $M_\mathrm{w} M_\mathrm{n}$: hãy nhân @eq:avg-mw với @eq:avg-mn, và tổng $\sum N_i M_i$ triệt tiêu. Vậy $M_\mathrm{w} M_\mathrm{n} = M_\mathrm{n}^2 + \sigma^2$. Chia cho $M_\mathrm{n}^2$:

$$ \text{Đ} - 1 = \left(\frac{\sigma}{M_\mathrm{n}}\right)^{2} . $$ {#eq:avg-scatter}
:::

Hãy nhìn vế phải. Nó là một bình phương, vậy nó không bao giờ âm. *Độ đa phân tán không bao giờ dưới 1*, và nó chỉ bằng 1 khi không mạch nào khác các mạch kia. Điều này cũng giữ lời hứa lúc đầu: trung bình khối không bao giờ là con số nhỏ hơn.

::: example ex:avg-scatter-of-1475 (2,90 nghĩa là gì)
Với cái chai lúc đầu, $\sigma/M_\mathrm{n} = \sqrt{2{,}90 - 1} = 1{,}38$. Độ phân tán của các mạch bằng 1,38 lần trung bình của chúng. Với trung bình 18 310 g/mol, độ phân tán là khoảng 25 000 g/mol.

Có thể thế được không? Độ phân tán lớn hơn trung bình, mà không mạch nào ngắn hơn không. Có thể, vì đám đông không đều ở hai phía. Phần lớn các mạch thì ngắn, và một số ít thì khổng lồ.
:::

@fig:avg-width cho thấy bốn đám đông có cùng trung bình số. Ở 1,1 các mạch gần như giống nhau. Ở 2 đám đông rộng đến nỗi không độ dài nào nổi lên. Bạn sẽ gặp lại số 2: Chương 5 cho thấy sự ngẫu nhiên thuần tuý cho ra nó.

::: figure fig:avg-width {fig=m1-03-dispersity-as-width width=1}
Bốn đám đông có cùng trung bình số 20 000 g/mol và có độ đa phân tán 1,0; 1,1; 2 và 2,9. Các đường cong cho thấy mỗi độ dài có bao nhiêu mạch. Chúng được tính từ một công thức đơn giản và không thay cho mẫu thật nào.
:::

::: check chk:avg-can-it-be-0-9
Ba người báo cáo một độ đa phân tán (@fig:avg-check-can-it-be). Bạn tin báo cáo nào, và bạn hỏi những người kia điều gì?
:::

::: figure fig:avg-check-can-it-be {fig=m1-03-check-can-it-be-0-9 width=1}
Ba lời khẳng định. Các con số của lời thứ hai là thật: chúng lấy từ một bảng năm 1972.
:::
