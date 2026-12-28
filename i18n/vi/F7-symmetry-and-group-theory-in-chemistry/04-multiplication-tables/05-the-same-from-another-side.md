---
title: Vẫn thế, nhìn từ phía khác
source: content/F7-symmetry-and-group-theory-in-chemistry/04-multiplication-tables/05-the-same-from-another-side.md
source_hash: 66923450
translator: agent:vi-2026-12
reviewed_by: ""
---

Trên một cái bàn tròn có một mô hình ammonia. Bạn ngồi trước chỗ 1, và nói: "Cái gương đi qua nguyên tử ở trước mặt tôi." Bạn của bạn ngồi ở chỗ 2 và nói đúng câu ấy. Bạn muốn nói $\sigma_1$, người kia muốn nói $\sigma_2$. Hai người dùng cùng những chữ ấy cho hai phép, và không ai nói được chúng khác nhau ở điểm nào. Từ hai cái ghế, mô hình trông như nhau.

Ta muốn gọi những phép như thế là *cùng một loại*. Để làm vậy, ta cần một phép thử chỉ dùng đến cái bảng.

## Đi vòng quanh mô hình {#sec:mtb-walk-round}

::: figure fig:mtb-walk {fig=f7-04-walk-round-the-model width=1 interactive=walk-round-the-model}
Bạn đi vòng quanh bàn một phần ba vòng. Mô hình trông vẫn như trước, còn cái gương ở trước mặt bạn thì bây giờ là một cái khác.
:::

Bước sang cái ghế kế bên, hay xoay mô hình trên bàn: mô hình không phân biệt được. Vậy ta hãy xoay mô hình. Người bạn ở chỗ 2 muốn làm "phép gương ở trước mặt tôi", nhưng chỉ có bạn, ở chỗ 1, là biết soi gương. Hai người cùng nhau làm được gì?

1. Xoay mô hình lùi một phần ba vòng. Cái ở trước mặt người kia bây giờ ở trước mặt bạn.
2. Làm phép gương của bạn, $\sigma_1$.
3. Xoay mô hình tới một phần ba vòng.

Viết bằng kí hiệu, phép làm trước tiên ở bên phải, đó là $C_3\,\sigma_1\,C_3^{-1}$. Hãy tra trong bảng, hoặc làm với tấm bìa: $C_3^{-1}$ là $C_3^2$, rồi $\sigma_1C_3^2 = \sigma_3$, rồi $C_3\sigma_3 = \sigma_2$. Đó là phép gương của người kia, đúng như phải thế.

::: figure fig:mtb-qrq {fig=f7-04-q-r-q-back width=1}
Xoay lùi, soi gương qua chỗ 1, xoay tới. Ba phép gộp lại là phép gương qua chỗ 2.
:::

Hãy làm như thế với hai phép $Q$ và $R$ bất kì. Phép $QRQ^{-1}$ là phép $R$ sau khi có người dùng $Q$ mang trục hoặc mặt phẳng của nó đi theo. Nếu $Q$ đưa đường thẳng qua chỗ 1 lên đường thẳng qua chỗ 2, thì $Q\sigma_1Q^{-1}$ là phép gương trên đường mới. Góc của phép quay vẫn thế, phép gương vẫn là phép gương, và một phép $S_4$ vẫn là một phép $S_4$. Chỉ có chỗ là thay đổi.

::: definition def:mtb-class (Lớp) {lean="none: một định nghĩa, không có gì để chứng minh"}
Hai phép $R$ và $S$ của một nhóm thuộc về nhau nếu trong nhóm có một phép $Q$ sao cho $S = QRQ^{-1}$. **Lớp** của một phép là tập hợp mọi phép thuộc về nhau với phép ấy.
:::

Hãy để ý mấy chữ *trong nhóm có một phép* $Q$. Bạn dùng tay mang được cái gương này đến chỗ cái gương kia thì chưa đủ. Chuyển động mang nó đi phải là một phép của chính phân tử. Hai gương của nước làm với nhau góc 90°, và phép quay một phần tư vòng sẽ mang cái này đến chỗ cái kia. Nước không có phép quay một phần tư vòng. Một gương của nó chứa cả ba nguyên tử, còn gương kia đổi chỗ hai nguyên tử hydrogen. Nhìn từ cái ghế nào, chúng cũng không giống nhau.

## Ba lớp ở ammonia {#sec:mtb-classes}

::: example ex:mtb-classes-of-ammonia (Các lớp của ammonia)
*Bắt đầu với $E$.* Với mọi $Q$, ta có $QEQ^{-1} = QQ^{-1} = E$. Vậy một mình $E$ là một lớp.

*Lấy $C_3$.* Nếu $Q$ là phép quay, bạn lại được $C_3$, vì các phép quay quanh cùng một trục đổi chỗ được cho nhau. Nếu là phép gương: $\sigma_1C_3\sigma_1 = \sigma_2\sigma_1 = C_3^2$. Vậy $C_3$ và $C_3^2$ ở cùng nhau. Trong gương, phép quay ngược chiều kim đồng hồ là phép quay theo chiều kim đồng hồ.

*Lấy $\sigma_1$.* $E$ và $\sigma_1$ để nó yên. $C_3$ biến nó thành $\sigma_2$, còn $C_3^2$ biến nó thành $\sigma_3$. Cả ba phép gương ở cùng nhau.

Không còn lại phép nào. Các lớp có 1, 2 và 3 phép, và $1 + 2 + 3 = 6$.
:::

::: figure fig:mtb-classes {fig=f7-04-classes-of-ammonia width=0.85}
Vẫn cái bảng ấy, có thêm vạch ngăn giữa ba lớp. Các lớp chia cái bảng thành chín khối.
:::

Sách vở dùng điều này để rút ngắn các danh sách. Thay cho sáu phép, người ta viết $E$, $2C_3$, $3\sigma_\mathrm{v}$: một phép thuộc loại thứ nhất, hai phép thuộc loại thứ hai, ba phép thuộc loại thứ ba. Con số đứng trước đếm các phép trong lớp. Chữ v nhỏ nói rằng gương chứa trục chính. Khi ấy gương đứng thẳng, và chữ v là chữ đầu của từ tiếng Anh "vertical", nghĩa là thẳng đứng. Ở Chương 6, cả một cái bảng treo trên ba đầu cột này.

*Phép thử ấy cấm điều gì.* Hai phép trong cùng một lớp thì có cùng bậc, thuộc cùng một loại, với cùng một góc, theo chiều này hoặc chiều kia. Bạn có thể dùng điều đó làm cái sàng đầu tiên. Chiều ngược lại thì không đúng, như nước đã cho thấy. Đây là trường hợp thứ hai, ở đó con mắt giúp được bạn.

::: figure fig:mtb-mirror-kinds {fig=f7-04-mirrors-of-two-kinds width=1 interactive=mirrors-of-two-kinds}
Xenon tetrafluoride, một hình vuông phẳng. Hai gương thẳng đứng đi qua các nguyên tử fluorine, hai gương đi giữa chúng. Phép quay một phần tư vòng mang một gương đến gương kia trong cặp của nó, và không bao giờ đến một gương của cặp khác.
:::

Phép nào của hình vuông cũng mang một gương đi qua nguyên tử đến một gương đi qua nguyên tử, vì nó mang nguyên tử đến nguyên tử. Vậy bốn gương thẳng đứng là hai lớp. Sách vở gọi cặp thứ nhất là $2\sigma_\mathrm{v}$ và cặp thứ hai là $2\sigma_\mathrm{d}$, chữ d chỉ đường chéo (tiếng Anh là "diagonal") nằm giữa các trục.

## Một lớp lớn đến đâu? {#sec:mtb-class-size}

Ở ammonia, các lớp có 1, 2 và 3 phép. Cả ba số đều là ước của 6. Với nhóm con thì phải như thế. Một lớp không phải là nhóm con, vậy mà đây vẫn không phải chuyện tình cờ.

::: derivation der:mtb-class-size (Số phép của một lớp là ước của bậc của nhóm)
Lấy một phép $R$ trong một nhóm có $h$ phép, và cho $Q$ chạy qua tất cả các phép.

*Gom những phép không làm gì $R$.* $QRQ^{-1} = R$ cũng có nghĩa là $QR = RQ$: đó là những phép đổi chỗ được với $R$. $E$ là một trong số đó. Nếu hai phép đổi chỗ được với $R$ thì tích của chúng cũng vậy. Do đó chúng làm thành một nhóm con. Gọi số phép của nó là $n$.

*Bày cả nhóm thành các hàng theo nhóm con này,* như trong @der:mtb-lagrange. Có $h/n$ hàng. Mọi phép trong một hàng có dạng $PS$, trong đó $P$ mở đầu hàng và $S$ đổi chỗ được với $R$.

*Mọi phép trong một hàng biến $R$ thành cùng một phép.* $(PS)R(PS)^{-1} = P\,(SRS^{-1})\,P^{-1} = PRP^{-1}$.

*Hai hàng biến nó thành hai phép khác nhau.* Nếu $QRQ^{-1} = PRP^{-1}$ thì $P^{-1}Q$ đổi chỗ được với $R$. Vậy $P^{-1}Q$ nằm trong nhóm con, và $Q$ đứng trong hàng của $P$.

*Đếm.* Lớp của $R$ có bao nhiêu phép thì có bấy nhiêu hàng:
$$ \text{số phép của lớp} = \frac{h}{n} . $$
Số ấy là ước của $h$, vì $n$ nhân với nó thì bằng $h$.
:::

::: lean der:mtb-class-size
**Máy tính đã kiểm tra điều này.** Lean kiểm tra điều này cho mọi nhóm hữu hạn. Lấy số phép trong lớp của $R$ nhân với số phép đổi chỗ được với $R$. Kết quả là bậc của nhóm, nên số phép của lớp là ước của nó.
:::

Hãy thử xem. $\sigma_1$ đổi chỗ được với $E$ và với chính nó, nên $n = 2$ và lớp có $6/2 = 3$ phép. $C_3$ đổi chỗ được với ba phép quay, nên lớp có $6/3 = 2$ phép.

Bây giờ một điều bất ngờ từ @sec:mtb-order-counts quay lại. Ta đã đếm được 18 ô mà ở đó thứ tự không quan trọng. Hãy đi qua chúng từng hàng một: hàng của $R$ có $n$ ô như thế. Hãy cộng các số $n$ trên cả một lớp. Trong lớp có $h/n$ phép, mỗi phép góp $n$, nên *lớp nào cũng góp đúng $h$ ô*, dù lớp lớn hay nhỏ. Ammonia có ba lớp và sáu phép, và $3 \times 6 = 18$. Bạn có thể dùng điều này theo chiều ngược lại. Có người cho bạn xem một cái bảng không có tên, và bạn đếm những ô khớp nhau khi gấp bảng. Chia cho bậc của nhóm, và bạn có số lớp. Với bốn phép của nước, cả 16 ô đều khớp, và $16/4 = 4$: mỗi phép một mình là một lớp.

::: figure fig:mtb-classes-methane {fig=f7-04-classes-of-methane width=1}
24 phép của methane chia thành năm lớp, mỗi lớp một hình. Các số 1, 8, 3, 6 và 6 đều là ước của 24.
:::

Với methane, chẳng ai muốn tính $QRQ^{-1}$ cho mọi cặp. Bạn đi vòng quanh mô hình. Nó có bốn đỉnh, mỗi đỉnh có một trục bậc ba. Nhìn từ đỉnh nào, nó cũng trông như nhau, và một phép gương đổi hai chiều quay cho nhau. Vậy $4 \times 2 = 8$ phép quay ấy là một lớp. Ba phép quay nửa vòng đi quanh những đường thẳng qua điểm giữa của hai cạnh đối diện, và nhìn theo đường nào trong ba đường ấy, mô hình cũng lại trông như nhau. Cách này nhanh, và các nhà hoá học làm đúng như thế. Nếu bạn còn ngờ, hãy để cái bảng quyết định.

## Lớp không phải là gì {#sec:mtb-class-not}

::: misconception mis:mtb-class (Một lớp là một nhóm nhỏ)
**Ý nghĩ ấy:** "Ba phép gương của ammonia thuộc về nhau. Vậy chúng là một nhóm ba phép nằm trong nhóm sáu phép. Mà 3 là ước của 6, thế là đâu vào đấy."

**Sự thật:** trong một lớp không có $E$, trừ khi đó là lớp của $E$. Và nó không khép kín. Hai phép gương cho một phép quay, nên trong chín tích của hai phép gương, không tích nào là phép gương. Số phép của một lớp là ước của bậc của nhóm vì một lí do khác với bậc của nhóm con (@sec:mtb-class-size).

Chúng tôi không biết nghiên cứu nào đã đếm lỗi này. Nó rất dễ mắc, vì cả hai chữ đều là tên của một phần trong nhóm.

**Một phép thử cho chính bạn.** Hãy hỏi về một tập hợp phép: "Có $E$ trong đó không?" Nếu không, nó không phải là nhóm con. Rồi hỏi: "Tôi có đi vòng từ phép này đến được mọi phép kia không?" Nếu có, chúng nằm trong một lớp.
:::

::: figure fig:mtb-error-class {fig=f7-04-error-class-is-a-subgroup width=0.85}
Chín tích của hai phép gương. Tất cả đều là phép quay, nên tập hợp các phép gương không khép kín.
:::

Nhóm con trả lời câu hỏi "Còn lại gì khi phân tử mất đi cái gì đó?" Lớp trả lời câu hỏi "Những phép nào thì không cần phân biệt?" Sẽ có nhiều lần bạn cần cả hai chữ trong cùng một câu.

::: figure fig:mtb-class-check {fig=f7-04-check-same-class width=1}
Cho phần tự kiểm tra: bốn cặp phép của benzene.
:::

::: check chk:mtb-class
1. Hãy nhìn @fig:mtb-class-check. Những cặp nào nằm trong một lớp?
2. Một cái chong chóng ba cánh cong chỉ có $E$, $C_3$ và $C_3^2$. Nó có bao nhiêu lớp? Vì sao hai phép quay ở đây không cùng một lớp, như ở ammonia?
3. Một nhóm có mười phép. Nó có thể có một lớp bốn phép không?
4. Một nhóm có 8 phép và 5 lớp. Trong 64 ô, có bao nhiêu ô mà thứ tự không quan trọng?
:::
