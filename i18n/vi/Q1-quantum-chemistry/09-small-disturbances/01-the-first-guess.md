---
title: Phỏng đoán thứ nhất
source: content/Q1-quantum-chemistry/09-small-disturbances/01-the-first-guess.md
source_hash: da09a633
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy bắt đầu với một cái hộp, vì ở đó ta kiểm tra được từng bước. Nó dài 1 nm, có tường cứng, và có một electron ở trong. Khi sàn phẳng, mức thấp nhất của nó là $E_1 = 0{,}3760$ eV, và mức tiếp theo cao gấp bốn (Chương 2).

## Cái sàn nghiêng {#sec:nud-tilt}

Bây giờ hãy nghiêng cái sàn. Ở tường trái nó vẫn ở 0, còn ở tường phải nó cao 0,2 eV (@fig:nud-floor). Một điện trường dọc theo hộp làm đúng điều đó với một electron. Bây giờ mức thấp nhất là bao nhiêu?

::: figure fig:nud-floor {fig=q1-09-floor-with-a-tilt width=0.95}
Cái hộp có sàn phẳng và cái hộp có sàn nghiêng. Các vạch xám là các mức của hộp phẳng. Độ nghiêng từ tường này sang tường kia lớn chừng một nửa mức thấp nhất.
:::

Phương trình của hộp nghiêng có nghiệm là những đường cong không có trong sách giáo khoa nào. Ta chưa cần đến chúng. Hãy viết toán tử năng lượng thành một tổng,
$$ \hat H = \hat H_0 + \hat H'. $$ {#eq:nud-split}
Phần thứ nhất là bài toán ta đã giải. Phần thứ hai là cái mới: ở đây nó là $\hat H' = (\qty{0.2}{eV})\,x/L$. Ta gọi nó là *nhiễu loạn*. Tên thường dùng của cả phương pháp là **lí thuyết nhiễu loạn**, và nhiễu loạn chỉ có nghĩa là một sự xáo trộn. Các trạng thái và các mức của $\hat H_0$ gọi là *chưa bị nhiễu loạn*.

Nếu chỉ có một phút, bạn đoán năng lượng mới là bao nhiêu? Electron trải ra khắp hộp. Ở nửa trái, sàn thấp, ở nửa phải, sàn cao, mà đám mây thì hai bên như nhau. Vậy tính trung bình, electron đứng trên một cái sàn cao 0,1 eV. Mức mới phải ở khoảng $0{,}376 + 0{,}100 = 0{,}476$ eV.

Phỏng đoán này là công cụ thứ nhất của chương. Nó nói: *hãy để hàm y như cũ, và lấy trung bình của cái mới.*

::: figure fig:nud-average {fig=q1-09-first-order-is-an-average width=1}
Phỏng đoán dưới dạng một diện tích. Trái: đám mây $\psi_1^2$ của hộp phẳng. Giữa: độ nghiêng của sàn. Phải: tích của hai cái. Diện tích dưới nó là 0,100 eV.
:::

::: law law:nud-first-order (Bậc một) {evidence=xp:nud-stark lean="none: một phát biểu về độ dốc của một mức; dự định làm trong giai đoạn Lean của tập"}
Một nhiễu loạn nhỏ $\hat H'$ làm năng lượng của một trạng thái $\psi_0$ có mức của riêng mình thay đổi một lượng
$$ E^{(1)} = \int \psi_0\,\hat H'\,\psi_0\,\mathrm{d}\tau, $$ {#eq:nud-first-order}
chính xác đến các số hạng có bình phương của nhiễu loạn. Đó là trung bình của nhiễu loạn trong trạng thái chưa bị nhiễu loạn.
:::

Con số trong ngoặc, như trong $E^{(1)}$, đếm xem nhiễu loạn đi vào mấy lần. "Bậc một" nghĩa là một lần. "Bậc hai" nghĩa là nhiễu loạn được nhân với chính nó, nên nhiễu loạn bằng một nửa thì cho thay đổi bằng một phần tư. Ta viết $E^{(0)}$ cho năng lượng chưa bị nhiễu loạn.

Vì sao phỏng đoán này đúng, chứ không chỉ nghe có lí? Bạn đã có lí do từ Chương 7. Một phỏng đoán hơi sai cho hàm sẽ có một năng lượng chỉ sai bằng bình phương của sai số ấy.

::: derivation der:nud-first-order (Trung bình là độ dốc) {lean="none: các bước dùng law:gue-variational của Chương 7; dự định làm trong giai đoạn Lean của tập"}
*Bước 1. Gắn một cái núm vào nhiễu loạn.* Lấy $\hat H_0 + \lambda\hat H'$. Ở $\lambda = 0$ chưa có gì bị nhiễu loạn, còn ở $\lambda = 1$ ta có cả nhiễu loạn. Mức thấp nhất là một đường cong $E(\lambda)$.

*Bước 2. Giữ hàm cũ.* Với mỗi $\lambda$, hàm cũ $\psi_0$ là một phỏng đoán cho bài toán mới. Năng lượng của nó là
$$ \int\psi_0\,(\hat H_0 + \lambda\hat H')\,\psi_0\,\mathrm{d}\tau = E^{(0)} + \lambda\int\psi_0\,\hat H'\,\psi_0\,\mathrm{d}\tau. $$
Trên đồ thị theo $\lambda$, đó là một đường thẳng.

*Bước 3. Không phỏng đoán nào nằm quá thấp.* Theo Chương 7, đường cong $E(\lambda)$ nằm trên đường thẳng ấy hoặc ở dưới nó, cả về bên trái lẫn bên phải số 0. Ở $\lambda = 0$ hai đường gặp nhau, vì ở đó $\psi_0$ là hàm đúng.

*Bước 4. Một đường cong trơn chạm vào một đường thẳng từ phía dưới mà không cắt qua thì tại đó có cùng độ dốc với đường thẳng.* Vậy ở gần số 0, $E(\lambda)$ tăng với độ dốc $\int\psi_0\hat H'\psi_0\,\mathrm{d}\tau$. Đó là @eq:nud-first-order.
:::

Với một trạng thái cao hơn, bước 3 không còn đúng, vì giới hạn của Chương 7 thuộc về mức thấp nhất. Định luật thì vẫn đúng. Một sai số $\epsilon$ ở hàm làm năng lượng của mọi trạng thái sai chừng $\epsilon^2$, lên hoặc xuống. Sai số ấy nhỏ cỡ nhiễu loạn, nên cái ta mất thuộc bậc hai.

Phép dẫn ra cho ta nhiều hơn điều ta hỏi. Với mức thấp nhất, phỏng đoán thứ nhất luôn *quá cao*. Nó là năng lượng của một hàm thử, không hơn không kém.

::: example ex:nud-bump (Một cái bướu ở giữa)
*Ở giữa hộp phẳng, sàn được nâng lên 0,5 eV, trên một phần mười chiều dài. Mức thấp nhất lên bao nhiêu?*

*Trung bình.* Nhiễu loạn là 0,5 eV ở phần mười chính giữa và bằng 0 ở những chỗ khác. Vậy trung bình của nó là 0,5 eV nhân với xác suất tìm thấy electron ở phần mười chính giữa.

*Xác suất.* Đám mây của trạng thái 1 là $\frac{2}{L}\sin^2(\pi x/L)$. Ở giữa nó cao, và diện tích trên phần mười chính giữa là 0,198. Như thế là chừng gấp đôi phần chiều dài.

*Bậc một.* Nó cho $0{,}5 \times 0{,}198 = 0{,}099$ eV.

*Thử lại.* Có thể giải cái hộp có bướu bằng những đường sin được ghép khớp ở hai mép bướu. Thay đổi đúng là 0,0947 eV. Phỏng đoán thứ nhất lớn hơn 5 phần trăm, và nó nằm ở phía trên, đúng như phải thế.
:::

::: figure fig:nud-add-a-bump {fig=q1-09-add-a-bump interactive=add-a-bump width=1}
Một cái bướu cao dần ở phần mười chính giữa của hộp. Đường thẳng là bậc một, đường cong là đáp án đúng. Với cái bướu 0,1 eV, bạn không thấy khác nhau. Ở 2 eV, bậc một cho 0,40 eV còn đáp án đúng là 0,33 eV.
:::

Đường cong trong @fig:nud-add-a-bump uốn xuống ở cả hai phía. Một cái hố 1 eV thay cho cái bướu thì cho −0,198 eV ở bậc một, còn thay đổi đúng là −0,218 eV. Vì sao nó uốn xuống mà không bao giờ uốn lên? Hãy giữ câu hỏi này cho mục sau.

## Cái bướu nằm ở đâu thì đáng kể {#sec:nud-where}

Bậc một hỏi đúng một điều về electron: nó có hay ở chỗ nhiễu loạn không? Vậy cùng một cái bướu có thể rất đáng kể với trạng thái này mà gần như chẳng là gì với trạng thái khác. @fig:nud-where có cái bướu ở giữa và ba trạng thái.

::: figure fig:nud-where {fig=q1-09-where-a-bump-matters width=1}
Một cái bướu và đám mây của các trạng thái 1, 2 và 3. Trạng thái 2 có một nút ở chính giữa. Chỉ 0,6 phần trăm đám mây của nó nằm trên bướu, so với 19,8 phần trăm của trạng thái 1 và 18,6 phần trăm của trạng thái 3.
:::

Cái bướu 1 eV nâng mức 2 lên 6,5 meV, còn mức 1 và mức 3 thì chừng 190 meV. Nhà hoá học dùng được điều này. Chương 2 đã đặt các electron của một phẩm màu vào hộp. Nếu bạn thay một nguyên tử ở giữa mạch, bạn cho cái hộp một cái bướu hoặc một cái hố ở giữa. Các trạng thái có nút ở đó gần như không cảm thấy gì, còn các trạng thái khác thì có. Vậy màu thay đổi theo một chiều mà bạn đoán trước được (@exr:nud-dye).

Còn sàn nghiêng? Mỗi đám mây của hộp phẳng đều có bên trái và bên phải như nhau. Vậy trung bình của độ nghiêng là 0,100 eV cho *mọi* mức. Mọi mức cùng lên một lượng như nhau, không khoảng cách nào giữa hai mức thay đổi, và không vạch nào trong phổ dời chỗ. Ở bậc một, cả độ nghiêng chỉ là một cái sàn cao thêm 0,1 eV.

Không thể chỉ có thế. Nếu sàn thấp hơn ở bên trái thì electron phải hay ở bên trái hơn một chút. Nhưng bậc một chưa hề hỏi điều đó. Nó lấy đám mây cũ và để yên tại chỗ.

::: pitfall pit:nud-old-cloud (Bậc một không biết đám mây mới)
Năng lượng tính đến bậc một có được từ hàm *cũ*. Vậy bạn không thể dùng nó để nói đám mây đã thay đổi thế nào. Một năng lượng bậc một tốt cũng không có nghĩa là hàm không thay đổi. Sai số của năng lượng là bình phương của thay đổi ấy, mà một bình phương thì che giấu được nhiều (@fig:nud-error-moves).
:::

::: check chk:nud-first
1. Sàn của một cái hộp được nâng lên 0,03 eV ở mọi chỗ. Bậc một cho gì, và đáp án đúng là gì?
2. Một cái bướu 0,2 eV nằm giữa $0{,}2L$ và $0{,}3L$ (@fig:nud-check-bump). Trong ba trạng thái, mức nào dời nhiều nhất? Hãy đoán từ hình rồi dùng các tỉ lệ trong chú thích.
3. Một người bạn tính mức thấp nhất của một cái hộp bị nhiễu loạn ở bậc một và được 0,5012 eV. Một máy tính cho 0,5033 eV. Ai trong hai bên đã làm sai?
4. Một electron ở trạng thái thấp nhất. Nửa trái của sàn lên 0,1 eV và nửa phải xuống 0,1 eV. Bậc một là bao nhiêu?
:::

::: figure fig:nud-check-bump {fig=q1-09-check-bump width=1}
Cho câu 2 của phần tự kiểm tra. Một cái bướu ở giữa 0,2 và 0,3 của hộp, và đám mây của các trạng thái 1, 2 và 3. Tỉ lệ của các đám mây nằm trên bướu là 10,0; 19,4 và 10,0 phần trăm.
:::

Trong câu 4, bậc một bằng 0. Thay đổi của năng lượng có bằng 0 không?
