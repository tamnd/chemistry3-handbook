---
title: Cả hai trong một orbital
source: content/Q1-quantum-chemistry/11-two-pictures-of-h2/01-both-in-one-orbital.md
source_hash: 95ecb930
translator: agent:vi-2026-12
reviewed_by: ""
---

Chúng ta bắt đầu với bức tranh trẻ hơn, vì bạn đã biết một nửa của nó. Chương 10 đặt một electron vào tổng của hai nguyên tử. Bây giờ đến electron thứ hai.

## Electron thứ hai ở mức thấp {#sec:pic-two-in-the-low-level}

Mức thấp có chỗ cho hai electron khi spin của chúng ngược nhau (Chương 6). Vậy electron thứ hai vào đúng chỗ của electron thứ nhất.

::: definition def:pic-mo-function (Bức tranh thứ nhất: một orbital cho hai electron) {lean="none: một định nghĩa, không có gì để chứng minh"}
Cả hai electron có cùng một *orbital phân tử* $\psi_+$, là tổng các hàm của hai nguyên tử:
$$ \Psi_\mathrm{MO} = \psi_+(1)\,\psi_+(2)\times\tfrac{1}{\sqrt2}(\uparrow\downarrow - \downarrow\uparrow), \qquad \psi_+ = \frac{\mathrm{A} + \mathrm{B}}{\sqrt{2 + 2S}} . $$ {#eq:pic-mo-function}
:::

Trong chương này có hai cách viết tắt cho đỡ tốn mực. A(1) thay cho $\phi_\mathrm{A}(1)$, tức hàm của nguyên tử A ở vị trí của electron 1. Và từ đây đến @sec:pic-triplet, spin luôn là singlet, nên chúng ta bỏ phần spin đi.

::: example ex:pic-the-second-electron (Cái giá của electron thứ hai)
*Câu hỏi.* Ở 1,6 bohr, đặt electron thứ hai vào mức này có đáng không?

*Điều đã biết.* Các hàm là của nguyên tử hydrogen giữ nguyên. Ở khoảng cách ấy, một electron trong $\psi_+$ có −1,1385 hartree, gồm chuyển động của nó và lực hút của cả hai proton. Lực đẩy giữa hai proton là $1/1{,}6 = 0{,}6250$. Lực đẩy giữa hai đám mây cũng là một diện tích, lấy trên các vị trí của cả hai electron. Một chương trình tính ra 0,5530 cho nó.

*Phép tính.*
$$ E = 2 \times (\qty{-1.1385}{}) + \qty{0.6250}{} + \qty{0.5530}{} = -\qty{1.0990}{} . $$

*Đáp án.* Hai nguyên tử tự do có −1. Vậy phân tử nằm thấp hơn chúng 0,099 hartree, tức 2,70 eV.

*Có hợp lí không?* Với cùng loại hàm ấy, ion có độ sâu 1,76 eV và khoảng cách tốt nhất là 131,9 pm. Phân tử thì sâu hơn, và khoảng cách tốt nhất của nó là 84,8 pm. Electron thứ hai mang theo một năng lượng đẩy 15 eV và trả nổi giá ấy. Lực đẩy giữa hai proton đã có từ trước. Cái giá ấy chỉ phải trả một lần.
:::

Đến đây chưa có gì khó. Chỗ khó bắt đầu khi ta hỏi hai electron ở đâu *trong cùng một lúc*.

## Nhân nó ra {#sec:pic-multiply-out}

::: example ex:pic-multiply-out (Bốn số hạng)
*Câu hỏi.* Tích $\psi_+(1)\,\psi_+(2)$ nói gì về cả hai electron?

*Phép tính.* Bỏ mẫu số đi và nhân ra, như khi bạn nhân $(a + b)(c + d)$:
$$ [\mathrm{A}(1) + \mathrm{B}(1)]\,[\mathrm{A}(2) + \mathrm{B}(2)] = \underbrace{\mathrm{A}(1)\mathrm{B}(2) + \mathrm{B}(1)\mathrm{A}(2)}_{\text{mỗi nguyên tử một electron}} + \underbrace{\mathrm{A}(1)\mathrm{A}(2) + \mathrm{B}(1)\mathrm{B}(2)}_{\text{cả hai ở một nguyên tử}} . $$ {#eq:pic-four-terms}

*Đọc kết quả.* Trong hai số hạng đầu, mỗi nguyên tử có một electron. Đó là các số hạng *cộng hoá trị*. Trong hai số hạng cuối, một nguyên tử có cả hai electron, còn nguyên tử kia không có electron nào: $\ce{H-}$ bên cạnh $\ce{H+}$. Đó là các số hạng *ion*.

*Điều bất ngờ.* Cả bốn số hạng có cùng một hệ số. Bức tranh này thấy hai electron ở cùng một nguyên tử cũng dễ như thấy chúng ở hai nguyên tử.
:::

::: figure fig:pic-four-terms {fig=q1-11-four-terms width=1}
Tích của hai tổng có bốn số hạng. Hai chấm 1 và 2 là hai electron. Hai số hạng phía trên là cộng hoá trị, hai số hạng phía dưới là ion. Hệ số của mỗi số hạng là 1.
:::

@fig:pic-four-terms vẽ bốn số hạng thành hình. Đừng đọc chúng như bốn việc xảy ra lần lượt. Đó là bốn phần của một hàm, và chúng có mặt cùng một lúc.

## Mặt phẳng của hai electron {#sec:pic-on-the-plane}

Chương 6 đã cho chúng ta một tờ giấy trên đó một điểm thay cho hai electron: vị trí của electron 1 tính sang phải, vị trí của electron 2 tính lên trên. Ta đặt cả hai proton lên mỗi trục. @fig:pic-both-on-the-plane cho thấy kết quả, với các electron ở trên đường thẳng đi qua hai proton.

::: figure fig:pic-both-on-the-plane {fig=q1-11-both-on-the-plane width=0.95}
Hàm của bức tranh thứ nhất trên mặt phẳng của hai electron, ở 4 bohr. Mỗi góc là một số hạng. Cả hai electron ở A: góc dưới bên trái. Cả hai ở B: góc trên bên phải. Mỗi nguyên tử một electron: hai góc còn lại. Cả bốn ngọn đồi cao bằng nhau.
:::

Bốn ngọn đồi đứng ở bốn góc. Hai ngọn nằm trên đường chéo, nơi cả hai electron ở cùng một chỗ. Hai electron đẩy nhau. Bạn có đặt chúng ở đó thường xuyên như ở mọi chỗ khác không?

Bạn có thể làm một mô hình nhỏ của tờ giấy này. Vẽ một hình vuông rồi chia nó thành bốn ô: AA, BB, AB và BA. Lấy bốn miếng giấy nhỏ. Mỗi miếng thay cho một phần tư xác suất. Với bức tranh thứ nhất, bạn đặt mỗi ô một miếng. Cứ để tờ giấy trên bàn. Trong các mục sau, những miếng giấy sẽ dời chỗ, và bạn nhìn một cái là thấy mỗi bước làm gì.

## Một nửa và một nửa {#sec:pic-half-and-half}

::: derivation der:pic-half-ionic (Một nửa cộng hoá trị, một nửa ion, ở mọi khoảng cách)
*Bước 1. Hai nhóm.* Gọi cặp cộng hoá trị là $C = \mathrm{A}(1)\mathrm{B}(2) + \mathrm{B}(1)\mathrm{A}(2)$ và cặp ion là $I = \mathrm{A}(1)\mathrm{A}(2) + \mathrm{B}(1)\mathrm{B}(2)$. Khi ấy @eq:pic-four-terms nói rằng
$$ \Psi_\mathrm{MO} = \frac{C + I}{2 + 2S} . $$

*Bước 2. Các hệ số.* Cả hai nhóm có cùng một hệ số. Khoảng cách chỉ có mặt trong mẫu số, và mẫu số thuộc về cả hai nhóm.

*Bước 3. Các diện tích.* Diện tích dưới $C^2$ có hai bình phương, mỗi bình phương là 1, và hai lần số hạng hỗn hợp, tức $S \cdot S$. Vậy nó là $2 + 2S^2$. Với $I^2$ cũng thế, $2 + 2S^2$. Hệ số bằng nhau và diện tích bằng nhau: hai phần có bình phương bằng nhau ở *mọi* khoảng cách.

*Bước 4. Phần còn dư.* Toàn bộ diện tích phải là $(2 + 2S)^2 = 4 + 8S + 4S^2$. Hai bình phương cho $4 + 4S^2$. Phần $8S$ còn thiếu là diện tích hỗn hợp của $C$ và $I$. Nó không thuộc về riêng phần nào.
:::

Đôi lời về từ ngữ. Trong chương này, *trọng số* của một số hạng là hệ số đứng trước nó. *Xác suất* thì đi với bình phương của trọng số. Và vì bước 4, xác suất của "cộng hoá trị" chỉ có nghĩa rõ ràng khi độ xen phủ nhỏ.

Có một cách đếm thứ hai không gặp rắc rối ấy. Hãy cắt không gian thành hai nửa bằng một mặt phẳng ở chính giữa hai proton. Cả hai electron ở *cùng một nửa* thường xuyên đến đâu? Trong bức tranh thứ nhất, mỗi electron có xác suất một phần hai để ở bên trái, và nó không hỏi electron kia ở đâu. Hai electron giống như hai đồng xu. Hai đồng xu cho cùng một mặt trong một nửa số lần tung. Vậy đáp án là 50 phần trăm, ở 1 bohr và ở 1000 bohr (@fig:pic-half-ionic).

::: figure fig:pic-half-ionic {fig=q1-11-half-ionic-at-any-distance width=0.95}
Tỉ lệ số lần cả hai electron ở cùng một nửa không gian. Với một orbital thì đó là 50 phần trăm ở mọi khoảng cách. Các điểm xám là những hàm tốt nhất mà chúng tôi tính được: ít hơn một chút ở gần độ dài liên kết, và gần như không có gì khi xa hơn 6 bohr.
:::

Ở độ dài của liên kết, điều này không tệ chút nào. Các hàm tốt nhất cho 42 phần trăm ở đó. Nhưng hãy nhìn đầu bên phải của hình. Ở 6 bohr, hai nguyên tử hầu như không còn liên quan đến nhau, vậy mà bức tranh thứ nhất vẫn đặt cả hai electron ở một nguyên tử trong một nửa số lần nhìn.

::: figure fig:pic-check-terms {fig=q1-11-check-terms width=0.95}
Cho câu 1 của phần tự kiểm tra. Bốn hình vẽ hai electron ở hai nguyên tử, hoặc ở ba nguyên tử.
:::

::: check chk:both-in-one-orbital
1. Trong @fig:pic-check-terms, hình nào thuộc về một số hạng ion, hình nào thuộc về một số hạng cộng hoá trị?
2. Hãy nhân ra $[\mathrm{A}(1) - \mathrm{B}(1)]\,[\mathrm{A}(2) - \mathrm{B}(2)]$. Số hạng nào mang dấu trừ?
3. Ba đồng xu, mỗi đồng thay cho một electron, và ba electron ở nửa này hoặc nửa kia. Nếu chúng không cảm thấy nhau thì cả ba ở cùng một nửa thường xuyên đến đâu?
4. Có người nói: "Ở 1,6 bohr, electron thứ hai mang theo một lực đẩy 15 eV, vậy nó phải làm liên kết yếu đi." Câu này thiếu điều gì?
:::

Một bức tranh đã nằm trên tờ giấy. Bây giờ chúng ta lùi lại một năm, về Zurich.
