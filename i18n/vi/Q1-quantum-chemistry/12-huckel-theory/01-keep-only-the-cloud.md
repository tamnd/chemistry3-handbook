---
title: Chỉ giữ lại đám mây
source: content/Q1-quantum-chemistry/12-huckel-theory/01-keep-only-the-cloud.md
source_hash: 152ae1e7
translator: agent:vi-2026-12
reviewed_by: ""
---

Benzene có 42 electron. Hai chương ngay trước chương này đã phải dùng hết số trang của mình cho một electron và cho hai electron. Bước đầu tiên của Hückel thật táo bạo: ông nhìn vào sáu trong số 42 electron, và không nhìn gì khác.

## Cái khung và đám mây {#sec:huc-frame-and-cloud}

Trong một phân tử phẳng có hai loại electron, và mặt phẳng của phân tử phân biệt chúng.

Loại thứ nhất nằm *trong* mặt phẳng, dọc theo các đường nối giữa các nguyên tử. Các cặp này giữ cho nguyên tử carbon và nguyên tử hydrogen ở đúng chỗ. Hãy gọi chúng là *cái khung*. Với benzene, cái khung lấy 36 electron, kể cả các electron bên trong của các nguyên tử carbon.

Loại kia đứng trên mặt phẳng. Mỗi nguyên tử carbon còn lại một hàm 2p, có một nửa ở trên mặt phẳng và một nửa ở dưới, và hai nửa có dấu ngược nhau. Nó góp một electron. Các hàm này chạm sườn vào các hàm bên cạnh và trộn với chúng. Sách vở gọi đây là hệ π, và bạn đã biết trường hợp nhỏ nhất của nó: liên kết thứ hai của ethene (@fig:huc-frame-and-cloud).

::: figure fig:huc-frame-and-cloud {fig=q1-12-frame-and-cloud width=1}
Benzene được tháo rời. Bên trái là cái khung, nằm trong mặt phẳng. Ở giữa là sáu hàm đứng trên khung, mỗi nguyên tử carbon một hàm. Bên phải là đám mây thấp nhất mà chúng tạo thành. Màu xanh và màu cam là dấu của hàm, không phải điện tích.
:::

Vì sao bạn được phép nhìn loại này mà không nhìn loại kia? Nhờ cái gương. Mặt phẳng của phân tử là một mặt gương. Một hàm của khung thì giống nhau ở hai bên gương, còn một hàm của đám mây thì đổi dấu. Bây giờ hãy lấy tích phân năng lượng $H_{ab}$ giữa một hàm loại thứ nhất và một hàm loại thứ hai. Ở phía trên mặt phẳng nó gom được bao nhiêu thì ở phía dưới nó mất đi bấy nhiêu. Tích phân bằng không, nên hai loại không bao giờ trộn vào nhau. Phần này là chính xác đối với một phân tử phẳng.

Phần tiếp theo thì không. Các electron của đám mây và các electron của khung vẫn đẩy nhau. Hückel cất lực đẩy này vào trong hai con số sắp xuất hiện, rồi không hỏi thêm gì nữa.

## Hai chữ cái {#sec:huc-two-letters}

Hãy cho mỗi nguyên tử carbon $r$ một hàm $\phi_r$. Một electron của đám mây có hàm
$$ \psi = c_1\phi_1 + c_2\phi_2 + \ldots + c_N\phi_N, $$ {#eq:huc-sum}
trong đó $N$ là số nguyên tử carbon. Trong Chương 7 bạn đã học phải làm gì tiếp theo. Bạn cần mọi tích phân năng lượng $H_{rs}$ và mọi độ xen phủ $S_{rs}$, rồi bạn giải một ma trận. Với benzene thì đó sẽ là 21 tích phân mỗi loại. **Phương pháp Hückel** thay công việc này bằng một danh sách có ba dòng.

1. Mọi $H_{rr}$ bằng nhau, vì mọi nguyên tử đều là carbon. Hãy gọi con số này là $\alpha$.
2. Nếu $r$ và $s$ kề nhau thì $H_{rs}$ là $\beta$. Nếu không, nó bằng không.
3. Độ xen phủ $S_{rs}$ của hai nguyên tử khác nhau bằng không, kể cả khi chúng kề nhau.

Dòng thứ ba là sai. Với các hàm đơn giản cho carbon và khoảng cách trong benzene, độ xen phủ của hai nguyên tử kề nhau là 0,25. Trong @sec:huc-what-is-left-out, chúng ta sẽ đưa nó trở lại và xem điều gì thay đổi.

::: definition def:huc-resonance-integral (Hai chữ cái) {concept=resonance-integral lean="none: tên gọi của hai con số"}
$\alpha$ là năng lượng của một electron trong hàm 2p của một nguyên tử carbon trong phân tử. $\beta$ là tích phân năng lượng giữa hai nguyên tử kề nhau, và nó được gọi là **tích phân cộng hưởng**. Cả hai đều âm. F1 viết $E_0$ thay cho $\alpha$.
:::

Đừng để cái tên đánh lừa: ở đây không có gì đung đưa. $\beta$ cho biết một electron được lợi bao nhiêu khi hàm của nó trải ra trên hai nguyên tử kề nhau. Hãy lấy ethene, có hai nguyên tử. Ma trận là
$$ \mathsf H = \begin{pmatrix} \alpha & \beta \\ \beta & \alpha \end{pmatrix}, $$
và các mức của nó là $\alpha + \beta$ và $\alpha - \beta$. Vì $\beta$ âm nên $\alpha + \beta$ là mức *thấp hơn*. Hai electron vào đó, và đám mây có năng lượng $2\alpha + 2\beta$. Nếu không có sự ghép thì nó sẽ có $2\alpha$. Vậy liên kết thứ hai của ethene đáng giá $2\beta$ (@fig:huc-alpha-and-beta).

::: figure fig:huc-alpha-and-beta {fig=q1-12-alpha-and-beta width=1}
Một nguyên tử kề bên làm được gì. Hai nguyên tử riêng rẽ có electron ở mức $\alpha$. Khi nằm cạnh nhau, chúng có hai mức: một mức thấp hơn đúng bằng độ lớn của $\beta$ và một mức cao hơn cũng chừng ấy.
:::

$\beta$ lớn bao nhiêu kJ/mol? Hãy cất câu hỏi này trong túi. Đáp án của nó ở @sec:three-tests, và đó không phải là đáp án mà bạn nghĩ đến.

## Từ hình vẽ đến cái bảng {#sec:huc-drawing-to-table}

Bây giờ mọi thứ đã sẵn sàng, và phần việc còn lại rất ngắn. Hãy đánh số các nguyên tử. Hãy viết một cái bảng, mỗi nguyên tử có một hàng và một cột. Viết số 1 vào ô nào mà hàng và cột là hai nguyên tử kề nhau, và số 0 vào mọi ô khác (@fig:huc-from-drawing-to-matrix).

::: figure fig:huc-from-drawing-to-matrix {fig=q1-12-from-drawing-to-matrix width=1}
Một hình vẽ, các số thứ tự và cái bảng của nó. Mỗi đường nối hai nguyên tử tạo ra hai số một, vì nếu 1 kề 2 thì 2 cũng kề 1. Các liên kết đôi trong hình vẽ không quan trọng.
:::

::: law law:huc-matrix (Ma trận Hückel) {concept=huckel-method evidence=lab:huc-what-is-beta lean="none: một mô hình của phân tử; các con số trong bảng là do ta chọn"}
Với đám mây của một phân tử phẳng gồm các nguyên tử như nhau, ma trận có $\alpha$ trên đường chéo, $\beta$ cho mỗi cặp nguyên tử kề nhau và số không ở mọi chỗ khác:
$$ \mathsf H = \alpha\,\mathsf 1 + \beta\,\mathsf A. $$ {#eq:huc-matrix}
$\mathsf A$ là bảng các số không và số một. Nếu $x$ là một giá trị riêng của $\mathsf A$ thì $\alpha + x\beta$ là một mức của phân tử. Mỗi mức nhận hai electron, bắt đầu từ mức thấp nhất rồi đi lên.
:::

Hãy nhìn xem hoá học đã thành ra thế nào ở đây. Trong $\mathsf A$ không có độ dài, không có góc và không có điện tích. Chỉ còn lại câu hỏi *ai ngồi cạnh ai*. Hai cách vẽ benzene với các liên kết đôi, cách bên trái và cách bên phải, cho cùng một cái bảng, vì liên kết đôi không phải là thứ mà bạn đưa vào. Nếu nó có thật, nó phải tự hiện ra.

Đừng viết $\alpha$ ở từng bước. Hãy đếm năng lượng từ $\alpha$, theo đơn vị $\beta$, và chỉ còn lại con số $x$. $x$ lớn là mức thấp.

::: example ex:huc-allyl (Ba nguyên tử thành hàng)
*Đám mây của cation allyl có ba nguyên tử carbon trong một mạch và hai electron. Năng lượng của nó là bao nhiêu?*

*Cái bảng.* Nguyên tử 2 kề với hai nguyên tử, còn mỗi đầu chỉ kề với một. Ba hàng của $\mathsf A c = xc$ là
$$ c_2 = x c_1, \qquad c_1 + c_3 = x c_2, \qquad c_2 = x c_3. $$
Bạn đã giải chúng trong F1: $x$ = 1,414; 0 và −1,414 (@ex:eig-allyl).

*Xếp electron.* Cả hai electron vào mức thấp nhất. Tổng là $2\alpha + 2{,}828\beta$.

*So sánh.* Một liên kết đôi đứng riêng có $2\alpha + 2\beta$. Vậy nguyên tử thứ ba, dù không góp electron nào, vẫn làm đám mây thấp thêm $0{,}828\beta$. Vì thế dấu cộng của ion này không nằm ở một đầu.
:::

Điều mà mỗi hàng nói đáng được nhìn lại một lần nữa. Hãy lấy nguyên tử $r$ và cộng hệ số của các nguyên tử kề nó. Tổng ấy bằng $x$ nhân với hệ số của chính nguyên tử $r$. *Quy tắc của các nguyên tử kề* này là cả ma trận gói trong một câu, và với nó bạn có thể thử lại mọi kết quả của chương này bằng một cây bút chì.

Hãy thử nó với một phân tử của riêng bạn trong @fig:huc-number-your-atoms.

::: figure fig:huc-number-your-atoms {fig=q1-12-number-your-atoms width=1 interactive=number-your-atoms}
Bốn phân tử có bốn nguyên tử carbon, các bảng và các mức của chúng: một mạch thẳng, một mạch nhánh, một hình vuông, và một vòng ba có đuôi. Trên màn hình, bạn chọn những nguyên tử nào kề nhau, rồi cái bảng và các mức thay đổi theo.
:::

::: remark rem:huc-not-only-carbon (Các nguyên tử khác)
Một nguyên tử nitơ (nitrogen) hay oxygen (oxi) trong vòng có một $\alpha$ khác và một $\beta$ khác. Người ta cộng một con số vào số không trên đường chéo, và thay đổi các số bên cạnh nó. Các con số ấy có trong những bảng số, và bảng nào cũng được làm ra cho khớp với một điều gì đó. Chúng ta ở lại với carbon, vì ở đó mô hình không có con số nào để người ta vặn cho đến khi khớp.
:::

::: check chk:huc-tables
1. Trong ba phân tử ở @fig:huc-check-matrix, cái bảng là của phân tử nào?
2. Bảng của naphthalene có bao nhiêu số một? Phân tử này có mười nguyên tử và mười một liên kết.
3. Có người đánh số lại các nguyên tử của cùng một phân tử. Điều gì trong bảng thay đổi, và điều gì trong kết quả không thay đổi?
4. Vì sao $x = 1{,}6$ thấp hơn $x = 0{,}6$?
:::

::: figure fig:huc-check-matrix {fig=q1-12-check-matrix width=0.95}
Cho @chk:huc-tables. Một cái bảng và ba phân tử có bốn nguyên tử carbon.
:::
