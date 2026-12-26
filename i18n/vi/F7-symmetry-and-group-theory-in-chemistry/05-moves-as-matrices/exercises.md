---
title: Bài tập
source: content/F7-symmetry-and-group-theory-in-chemistry/05-moves-as-matrices/exercises.md
source_hash: 139668c8
translator: agent:vi-2026-12
reviewed_by: ""
---

Trong mọi bài tập, đồ vật chuyển động còn các trục ở yên trong phòng. Một phép quay đi ngược chiều kim đồng hồ khi trục của nó chỉ vào bạn. Trong một tích, thừa số bên phải làm trước.

## Những bước đầu tiên

::: exercise exr:mtx-ask-the-arrows {level=1 kind=computation}
Hãy viết ma trận cho các mũi tên $x$, $y$ và $z$. Hãy hỏi mỗi mũi tên nó đi đâu, và đừng nhìn công thức trước.

(a) Phép quay một phần tư vòng $C_4$ quanh $z$.

(b) Phép quay một phần tư vòng $C_4$ quanh $x$. Hãy nhìn từ đầu mũi tên $x$ về phía tâm: phép quay từ $y$ đến $z$ đi ngược chiều kim đồng hồ.

(c) Phép quay phản xạ $S_3$ quanh $z$.

(d) Hãy thử (a) và (b) với điểm (1; 2; 3). Trong mỗi trường hợp, số nào trong ba số phải giữ nguyên, và vì sao?
:::

::: exercise exr:mtx-ten-sums {level=1 kind=computation}
Ở đây các ma trận tác động lên ba mũi tên $x$, $y$ và $z$.

(a) Hãy tìm tổng đường chéo của $C_5$, của $C_5$ làm hai lần, của $C_8$, $S_5$, $S_8$ và $S_{12}$. Cho ba chữ số sau dấu phẩy.

(b) Có người chỉ đo hai thứ của một ma trận, là tổng của nó và dấu của thể tích. Hãy gọi tên loại phép: tổng 0 và dấu cộng; tổng 1 và dấu trừ; tổng −1 và dấu trừ; tổng 2,414 và dấu cộng.

(c) Một chương trình cho tổng 2,5 và dấu cộng với một phép của một phân tử. Vì sao có gì đó không ổn?
:::

::: exercise exr:mtx-ethene-stays {level=1 kind=data views=true}
Ethene, $\ce{C2H4}$, là phân tử phẳng. Nó nằm trong mặt phẳng của $y$ và $z$, có cả hai nguyên tử carbon trên trục $z$, và điểm giữa hai nguyên tử ấy là gốc toạ độ. Nó có tám phép: $E$, ba phép quay nửa vòng quanh $x$, $y$ và $z$, phép nghịch đảo, và ba phép gương.

(a) Hãy vẽ phân tử hai lần: một lần như bạn thấy nó từ đầu mũi tên $x$, và một lần như bạn thấy nó từ đầu mũi tên $z$. Trong hình thứ hai, những nguyên tử nào che khuất nguyên tử khác?

(b) Với mỗi phép trong tám phép, có bao nhiêu nguyên tử ở lại chỗ của mình? Hãy đánh dấu trong hình vẽ yếu tố đối xứng mà chúng nằm trên đó.

(c) Hãy viết các tổng đường chéo cho những mũi tên trên mọi nguyên tử.
:::

::: exercise exr:mtx-three-fingers {level=1 kind=context views=true}
*Hãy nói trước khi xoay.* Giơ bàn tay phải lên. Ngón cái chỉ sang phải ($x$), ngón trỏ chỉ lên trên ($y$), và ngón giữa chỉ vào chính mặt bạn ($z$).

Phép $R$ là phép quay một phần tư vòng quanh đường thẳng chỉ vào mặt bạn, ngược chiều kim đồng hồ theo cách bạn nhìn. Phép $Q$ là phép quay một phần tư vòng quanh đường thẳng đi từ trái sang phải trong phòng. Nó đưa "lên trên" đến "về phía mặt bạn".

(a) Trước $R$, sau $Q$. Hãy nói lúc cuối mỗi ngón tay chỉ đi đâu. Sau đó mới làm bằng tay, thật chậm, và dừng lại trước khi thấy đau. Cánh tay không quay được xa như một phân tử. Nếu tay không tới, hãy xoay cả người, hoặc vẽ ba mũi tên.

(b) Bây giờ trước $Q$, sau $R$.

(c) Hãy viết ma trận cho (a) và cho (b), từng cột một.

(d) Hãy vẽ ba mũi tên lúc cuối của (a) hai lần: như bạn thấy chúng, và như một người bạn đứng bên phải bạn thấy chúng.

(e) Câu (b) là một phép duy nhất nào? Hãy dùng tổng đường chéo, rồi tìm một đường thẳng đứng yên.
:::

## Cần nghĩ thêm

::: exercise exr:mtx-two-mirrors {level=2 kind=derivation}
Hai đường gương đi qua tâm. Đường thứ nhất ở góc $\alpha$, đường thứ hai ở góc $\beta$.

(a) Hãy nhân hai ma trận của chúng bằng @eq:mtx-mirror. Phép gương ở $\alpha$ làm trước.

(b) Hãy chứng tỏ rằng kết quả là một phép quay. Quay góc bao nhiêu, và theo chiều nào?

(c) Điều gì thay đổi nếu bạn đổi chỗ hai gương?

(d) Hãy dùng (b) để tìm $\sigma_1\sigma_2$ của ammonia mà không cần tấm bìa.
:::

::: exercise exr:mtx-methane-atoms {level=2 kind=data}
Các nguyên tử hydrogen của methane nằm ở các đỉnh 1 (1; 1; 1), 2 (1; −1; −1), 3 (−1; 1; −1) và 4 (−1; −1; 1) của một hình lập phương, có nguyên tử carbon ở giữa. Dưới đây là một phép của mỗi lớp, cho bằng nơi mà một điểm $(x; y; z)$ đi đến:

| Phép | $(x; y; z)$ đi đến |
| ------ | ---------- |
| $C_3$ | $(z; x; y)$ |
| $C_2$ | $(-x; -y; z)$ |
| $S_4$ | $(-y; x; -z)$ |
| $\sigma_\mathrm{d}$ | $(y; x; z)$ |

(a) Với mỗi phép, mỗi nguyên tử trong bốn nguyên tử hydrogen đi đâu?

(b) Hãy viết bốn ma trận cho các nguyên tử, bằng số 0 và số 1.

(c) Hãy tính các tổng đường chéo của chúng. Thêm cả $E$.

(d) Hãy tính cả các tổng cho những mũi tên $x$, $y$, $z$, rồi so sánh. Điều này cho bạn biết gì về bộ của bốn nguyên tử?
:::

::: exercise exr:mtx-sf6-arrows {level=2 kind=computation}
Sulfur hexafluoride (lưu huỳnh hexafluoride) có bảy nguyên tử: lưu huỳnh ở giữa, và sáu nguyên tử fluorine trên các trục $x$, $y$ và $z$, mỗi trục hai nguyên tử. 48 phép của nó nằm trong mười lớp:

$E$, $8C_3$, $6C_2'$, $6C_4$, $3C_2$, $i$, $8S_6$, $6\sigma_\mathrm{d}$, $6S_4$, $3\sigma_\mathrm{h}$.

Các trục $C_4$, $C_2$ và $S_4$ đi qua hai nguyên tử fluorine. Các trục $C_2'$ đi giữa hai nguyên tử fluorine. Mỗi gương $\sigma_\mathrm{h}$ chứa hai trong ba trục $x$, $y$, $z$, và mỗi gương $\sigma_\mathrm{d}$ chứa một trục.

(a) Ma trận cho ba mũi tên trên mỗi nguyên tử có bao nhiêu hàng?

(b) Hãy tìm mười tổng.

(c) Hãy cộng các tổng của cả 48 phép, rồi chia cho 48. Đừng quên mỗi lớp có bao nhiêu phép. Kết quả có phải là số nguyên không? Chương 6 sẽ cho bạn biết vì sao đây không phải là tình cờ.
:::

::: exercise exr:mtx-benzene-numbers {level=2 kind=estimation}
Benzene có mười hai nguyên tử và 24 phép trong mười hai lớp. Hãy lấy ba mũi tên trên mỗi nguyên tử.

(a) Một ma trận có bao nhiêu số, và cả bộ có bao nhiêu số?

(b) Bạn viết mỗi số trong một giây. Bạn cần bao lâu?

(c) Phần lớn các số này là số không. Nhiều nhất có bao nhiêu số có thể khác không? Hãy dùng hình các ô vuông nhỏ.

(d) Bạn cần bao nhiêu số nếu chỉ các tổng đường chéo là quan trọng, và mỗi lớp một tổng? Hãy so với (a).
:::

::: exercise exr:mtx-phone {level=2 kind=context}
Bạn đã cầm nghiêng điện thoại. Đường chân trời trên bức ảnh cao quá ở phía bên phải: mọi thứ đã quay 8° ngược chiều kim đồng hồ. Bức ảnh rộng 4000 điểm và cao 3000 điểm. Gốc toạ độ ở giữa.

(a) Bốn số nào đưa đường chân trời trở lại? Cho bốn chữ số sau dấu phẩy.

(b) Góc phía trên bên phải (2000; 1500) đi đâu? Nó nhô ra ngoài khung cũ bao nhiêu, hoặc còn thiếu bao nhiêu, về bên phải và ở phía trên?

(c) Một người lập trình muốn tiết kiệm chỗ và chỉ viết hai chữ số sau dấu phẩy. Độ dài của một mũi tên trở thành bao nhiêu? Góc ảnh lệch khỏi chỗ của nó bao nhiêu điểm?

(d) Bây giờ điện thoại cắt ra bức ảnh thẳng đứng lớn nhất có cùng hình dạng. Vì sao nó trông gần hơn trước một chút? Nếu bạn thích một phép tính dài hơn, hãy tìm xem còn lại bao nhiêu phần của số điểm.
:::

::: figure fig:mtx-pixels {fig=f7-05-problem-game-of-pixels width=1}
Cho bài tập: một bức hình nhỏ 5 nhân 5 điểm, trước và sau phép quay một phần tư vòng. Chương trình đếm các cột từ bên trái và các hàng từ trên xuống, cả hai đều bắt đầu từ 0.
:::

::: exercise exr:mtx-pixels {level=2 kind=context}
Trong một trò chơi, mỗi mảnh là một bức hình 5 nhân 5 điểm (@fig:mtx-pixels). Chương trình đếm các cột $c$ từ bên trái và các hàng $r$ từ *trên* xuống. Với phép quay một phần tư vòng ngược chiều kim đồng hồ, nó viết: điểm $(c; r)$ đi đến $(r;\ 4 - c)$.

(a) Hãy thử quy tắc này với các điểm (4; 0) và (1; 3). Điểm nào đứng yên?

(b) Hãy viết quy tắc này thành một ma trận tác động lên $c$ và $r$, và hai số được cộng vào sau đó. Ma trận của bạn trông như một phép quay *thuận* chiều kim đồng hồ. Vì sao?

(c) Hãy làm quy tắc này hai lần. Bạn được quy tắc nào cho phép quay nửa vòng?

(d) Quy tắc viết thế nào cho một bức hình $N$ nhân $N$ điểm? Làm sao quay một điểm *trở lại*?
:::

::: exercise exr:mtx-whole-numbers {level=2 kind=data}
Trong một tệp về một tinh thể, bạn thấy phép quay $C_3$ viết bằng các số nguyên, với các hàng (0; −1) và (1; −1). Không có căn bậc hai của ba nào ở đó. Tệp này không dùng hai mũi tên vuông góc. Hai mũi tên $a$ và $b$ của nó dài bằng nhau, và góc từ $a$ đến $b$ là 120°. Chúng là những bước đi từ một nguyên tử đến nguyên tử giống nó ở kế bên.

(a) Hãy vẽ $a$, $b$ và $-a-b$. Hãy chứng tỏ rằng $C_3$ đưa $a$ đến $b$ và đưa $b$ đến $-a-b$, và từ đó có ma trận trong tệp.

(b) Hãy tính tổng đường chéo và so với $C_3$ trong @fig:mtx-ammonia-six. Điều này có đoán trước được không?

(c) Hãy tìm ma trận của $C_6$ với cùng hai mũi tên ấy. Nhân nó với chính nó.

(d) Trong một tinh thể, mỗi phép đưa một bước đi từ nguyên tử đến nguyên tử thành một bước đi khác cũng như thế. Vậy mọi số trong một ma trận như thế đều nguyên. Một tinh thể có thể có những phép quay nào? Hãy dùng tổng đường chéo, và xem $C_5$ thì sao.
:::

## Khó hơn

::: exercise exr:mtx-trace-product {level=3 kind=derivation}
@der:mtx-trace-stays đã dùng những ô vuông có hai hàng. Bây giờ cho $\mathsf{A}$ và $\mathsf{B}$ mỗi ma trận có $n$ hàng. Viết $a_{ij}$ cho số ở hàng $i$ và cột $j$ của $\mathsf{A}$, và $b_{ij}$ cũng theo cách ấy.

(a) Hãy viết số thứ $i$ trên đường chéo của $\mathsf{A}\mathsf{B}$ thành một tổng. Sau đó cộng theo $i$.

(b) Hãy chứng tỏ rằng $\operatorname{tr}(\mathsf{A}\mathsf{B}) = \operatorname{tr}(\mathsf{B}\mathsf{A})$.

(c) Ba ma trận: hãy chứng tỏ rằng $\operatorname{tr}(\mathsf{A}\mathsf{B}\mathsf{C}) = \operatorname{tr}(\mathsf{B}\mathsf{C}\mathsf{A})$. Sau đó dùng các phép của ammonia để cho thấy rằng không được đổi chỗ hai ma trận bất kì trong ba: $\operatorname{tr}(\mathsf{A}\mathsf{B}\mathsf{C})$ và $\operatorname{tr}(\mathsf{B}\mathsf{A}\mathsf{C})$ có thể khác nhau.

(d) Với phép quay và phép gương, ma trận của đường về là ma trận cũ có hàng và cột đổi cho nhau. Từ đó suy ra gì về tổng của một phép và tổng của đường về của nó?
:::

::: exercise exr:mtx-square-set {level=3 kind=derivation}
Một hình vuông nằm trên bàn. Hình vẽ phẳng của nó có tám phép: $E$, $C_4$, $C_2$, $C_4^3$, và các phép gương $m_1$, $m_2$, $m_3$, $m_4$ có đường gương đứng ở 0°, 45°, 90° và 135°.

(a) Hãy viết tám ma trận cho $x$ và $y$.

(b) Hãy dùng chúng để tính $m_2m_1$ và $m_1C_4$. Đó là những phép nào?

(c) Hãy tính tám tổng. Những lớp nào bạn không phân biệt được bằng các tổng này?

(d) Bộ này có cắt được thành hai khối không? Hãy bỏ đi càng ít phép càng tốt, sao cho phần còn lại là một nhóm và bộ của nó cắt được.
:::

::: exercise exr:mtx-one-by-one {level=3 kind=derivation}
Một bộ ma trận có thể chỉ có một hàng và một cột. Khi đó mỗi phép $R$ có một con số duy nhất $n(R)$, và $n(Q)\,n(R) = n(QR)$ với mọi cặp. Chỉ lấy các số thực.

(a) Hãy chứng tỏ rằng $n(R)$ không bao giờ bằng không, và $n = 1$ hoặc $n = -1$ với mỗi phép gương.

(b) Với ammonia, hãy chứng tỏ rằng cả ba phép gương có cùng một số, và cả hai phép quay có số 1. Có bao nhiêu bộ loại này?

(c) Với nước thì có bao nhiêu bộ?

(d) Một bộ nghèo nàn như thế có ích gì không? Hãy lấy bộ 2 × 2 của ammonia và nhân mỗi ma trận với dấu của phép ấy, để ba phép gương có thêm dấu trừ. Hãy chứng tỏ rằng đây lại là một bộ cho nhóm ấy. Các tổng của nó là gì? Bạn có được cái gì mới không?
:::
