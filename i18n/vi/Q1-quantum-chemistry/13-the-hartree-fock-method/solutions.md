---
title: Lời giải
source: content/Q1-quantum-chemistry/13-the-hartree-fock-method/solutions.md
source_hash: 3208054e
translator: agent:vi-2026-12
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:scf-circle
1. Bước 2. Ở đó, lực đẩy của đám mây trung bình thế chỗ cho lực đẩy giữa các electron. Đoán, giải và so chỉ tốn thêm vòng hoặc tốn chữ số thập phân.
2. Sau vòng 5. Từ vòng 3 sang vòng 4, năng lượng còn thay đổi 0,0010 $E_\mathrm{h}$, và từ vòng 4 sang vòng 5 thì ít hơn 0,0001. Vậy vòng 4 đã đủ tốt, nhưng phải một vòng sau bạn mới biết. Số electron thay đổi 0,003 từ vòng 4 sang vòng 5, và 0,0002 từ vòng 5 sang vòng 6. Với đám mây, bạn cần đến vòng 6.
3. Không vòng nào. Không có electron nào khác, nên không có lực đẩy, và ma trận đầu tiên cũng là ma trận cuối cùng.
4. Có. Đám mây đi từ chỗ thừa 0,3 đến chỗ thiếu 0,1. Nó đung đưa, nhưng lần sau nhỏ hơn lần trước, nhỏ đi ba lần.
:::

::: answer chk:scf-terms
1. Bốn electron làm thành sáu cặp, vậy có sáu $J$. Ba electron có spin ↑ làm thành ba cặp cùng spin, vậy có ba $K$.
2. $\varepsilon_2 = h_2 + J_{22} + 2J_{12} - K_{12} = -1{,}5890 + 0{,}3432 + 0{,}9618 - 0{,}0254 = -0{,}3094$. Trong bảng, cái giá là 0,309.
3. $J$ và $K$ thành không, vì cả hai đều là lực đẩy. $h$ có phần chuyển động và lực hút của hạt nhân, nên giữ nguyên.
4. Tổng các mức chứa lực đẩy giữa hai electron hai lần. Năng lượng là −2,86, và nó khớp với cái giá đo được: 0,92 cho electron đầu tiên và 1,94 cho electron thứ hai, lúc không còn ai đẩy nó nữa, nếu các orbital giữ nguyên như cũ.
:::

::: answer chk:scf-bells
1. $P = (1{,}5 \cdot 0 + 0{,}5 \cdot 2)/2 = 0{,}5$ bohr, gần hình chuông hẹp. Số mũ của nó là 2. Trong hình, đó là chỗ A.
2. Độ xen phủ được nhân với $\mathrm{e}^{-3} = 0{,}050$, tức giảm chừng 20 lần. Nó đi từ $\mathrm{e}^{-1}$ xuống $\mathrm{e}^{-4}$.
3. Lực hút thì luôn âm. Chuyển động giữa hai tâm thì có thể âm: theo @eq:scf-kinetic, nó âm ngay khi $2\mu R^2$ lớn hơn 3. Độ xen phủ và lực đẩy của hai hình chuông thì dương.
4. $p = 4$ và $q = 2$, nên $2\sqrt{2/\pi} = 1{,}596$. Với $g$ = 0,5 thì nó là 0,798. Số mũ gấp bốn làm hình chuông hẹp đi một nửa và lực đẩy lớn gấp đôi, như với hai điện tích ở nửa khoảng cách.
:::

::: answer chk:scf-card
1. $(21|22) = (22|12) = 0{,}3118$. $(22|11) = (11|22) = 0{,}6057$. $(21|12) = (12|12) = 0{,}1773$.
2. Bốn: $(11|12)$, $(11|21)$, $(12|11)$ và $(21|11)$.
3. $S$ giữ nguyên, vì nó chỉ biết bề rộng *so với* khoảng cách. Lực đẩy $(11|11)$ lớn gấp đôi, vì mọi khoảng cách ngắn đi một nửa.
4. Sáu tích, và $6 \cdot 7/2 = 21$ lực đẩy.
:::

::: answer chk:scf-rounds
1. Phép đếm electron. $P_{11} + 2P_{12}S + P_{22} = 1{,}334 + 2 \cdot 0{,}200 \cdot 0{,}4508 + 0{,}517 = 2{,}03$ chứ không phải 2. $P_{12}$ và $P_{22}$ đã bị đổi chỗ cho nhau.
2. $\tfrac12P_{11}(11|11)$, bằng 1,13. Đó là lực đẩy của electron kia ở helium.
3. Hai hàm cho hai orbital. Orbital cao hơn thuộc về một electron từ ngoài đến, và bạn cần nó ở Chương 14, nơi trạng thái thấp nhất nhận thêm một chút orbital ấy.
4. Lực đẩy giữa hai hạt nhân, 1,3669. Phân tử có −2,8607.
:::

::: answer chk:scf-limit
1. Cả hai. Trước hết là các hàm: từ bộ nhỏ nhất đến một bộ tốt, năng lượng giảm 0,09. Sau đó một định thức vẫn nằm cao hơn cách kia 0,045, và không bộ hàm lớn hơn nào thay đổi được điều này. Vậy để đạt 0,01 $E_\mathrm{h}$, bạn cần một bộ hàm tốt *và* một phương pháp tốt hơn.
2. Dài hơn. Các liên kết tính ra trong bảng của @sec:scf-molecules đều quá ngắn.
3. 0,4 phần trăm còn thiếu là 13,8 eV, nhiều hơn năng lượng của bất cứ liên kết nào. Điều quan trọng là bao nhiêu trong số đó *giống nhau* ở các nguyên tử và ở phân tử, và tỉ lệ phần trăm không nói điều này.
4. Dòng áp chót. Thay cho `2*c1*c1`, hãy viết `(P11 + 2*c1*c1)/2`, và làm tương tự cho hai số kia.
:::

## Những bước đầu tiên

::: solution exr:scf-next-density
*(a)* $P_{11} = 2 \cdot 0{,}8168^2 = 1{,}3343$; $P_{12} = 2 \cdot 0{,}8168 \cdot 0{,}3163 = 0{,}5167$; $P_{22} = 0{,}2001$.

*(b)* $1{,}3343 + 2 \cdot 0{,}5167 \cdot 0{,}4508 + 0{,}2001 = 2{,}000$.

*(c)* $1{,}3343 + 0{,}5167 \cdot 0{,}4508 = 1{,}567$. Đó là đám mây thứ hai của @ex:scf-heh-round-by-round.
:::

::: solution exr:scf-energy-from-a-matrix
*(a)* $E_\mathrm{el} = \tfrac12 \cdot 0{,}6027 \cdot \left[2(-1{,}1204 - 0{,}3655) + 2(-0{,}9584 - 0{,}5939)\right] = 0{,}6027 \cdot (-3{,}0382) = -1{,}8311$. Kể cả các proton thì là −1,1168. Chữ số cuối là do làm tròn.

*(b)* Khi hai phần bằng nhau, mức là $(F_{11} + F_{12})/(1 + S) = -0{,}9594/1{,}6593 = -0{,}5782$.

*(c)* Nó không nói khoảng cách (1,4 bohr), không nói các hàm (mỗi nguyên tử một hàm, ba hình chuông), và không nói phương pháp (một định thức). Nó cũng không nói rằng số không ứng với bốn hạt tách rời, nên liên kết chỉ là 0,117 trong số ấy.
:::

::: solution exr:scf-terms-of-carbon
*(a)* Sáu $h$. Sáu electron làm thành 15 cặp, vậy có 15 $J$. Ba electron có spin ↑ và làm thành 3 cặp, và ba electron có spin ↓ làm thành 3 cặp nữa. Vậy có 6 $K$.

*(b)* Ba orbital cho $2 \cdot 3 = 6$ số hạng $h$. Trong tổng kép, ba số hạng có $a = b$ cho mỗi cái một $J_{aa}$. Với mỗi cặp trong ba cặp orbital, $ab$ và $ba$ cộng lại cho $4J_{ab} - 2K_{ab}$. Tổng là $3 + 12 = 15$ và $6$.

*(c)* Bây giờ bốn electron có spin ↑ và hai electron có spin ↓. $h$ và $J$ vẫn là 6 và 15. Số $K$ là $6 + 1 = 7$. Số hạng mới nằm giữa hai orbital 2p. Và ngay cả khi không có nó, lực đẩy giữa hai electron cuối đã nhỏ hơn rồi, vì chúng ở trong hai đám mây khác nhau. Đó là quy tắc Hund, dưới dạng một phép đếm.
:::

::: solution exr:scf-which-card-is-wrong
A đúng. Trong B, độ xen phủ lớn hơn 1, mà hai hàm đã chuẩn hoá thì không thể chung nhau nhiều hơn tất cả. Trong C, $(12|12)$ lớn hơn $(11|22)$. Đám mây ở giữa hai nguyên tử chỉ chứa $S$ = 0,66 electron, nên lực đẩy của nó lên chính nó phải là số nhỏ hơn. Trong D, $(11|12)$ âm, nhưng cả hai đám mây đều dương ở mọi nơi, và hai đám mây như thế thì đẩy nhau.

Bạn có tìm ra được một lỗi kiểu 0,5697 bị chép thành 0,5679 không? Không quy tắc nào tìm ra lỗi này. Muốn tìm nó, bạn cần một người thứ hai đọc to các con số.
:::

## Hai ý, hoặc một đồ thị

::: solution exr:scf-middle-of-a-product
*(a)* Vế trái là $(g + g')x^2 - 2(gA + g'B)x + gA^2 + g'B^2$. Vế phải là $px^2 - 2pPx + pP^2 + \mu(A - B)^2$. Các số hạng có $x^2$ và có $x$ khớp nhau nhờ cách chọn $p$ và $P$. Với phần còn lại, hãy nhân với $p$: vế trái là $(g + g')(gA^2 + g'B^2)$, và vế phải là $(gA + g'B)^2 + gg'(A - B)^2$. Cả hai đều bằng $g^2A^2 + g'^2B^2 + gg'(A^2 + B^2)$.

*(b)* $P = (9 \cdot 0 + 1 \cdot 1{,}8)/10 = 0{,}18$ bohr tính từ oxygen.

*(c)* Tâm đi về phía hình chuông hẹp, và $\mu$ tiến đến $g'$: hình chuông càng hẹp thì càng đọc đúng giá trị của hình chuông rộng ở ngay chỗ mình đứng.
:::

::: solution exr:scf-equal-start
*(a)* $P(2 + 2S) = 2$, nên $P = 1/1{,}4508 = 0{,}6893$.

*(b)* $F_{11} = -1{,}5444$; $F_{12} = -1{,}1145$; $F_{22} = -0{,}8935$. Năng lượng của đám mây đầu tiên là −4,0480. Mức là −1,6966 và $k = 2{,}297$.

*(c)* Đám mây mới có $P$ = 1,2642; 0,5504 và 0,2396, và có năng lượng −4,2271. Với tấm thẻ này, chỗ kết thúc là −4,2274, vậy chỉ sau một vòng bạn còn cách nó 0,0002. Khởi đầu này tốt hơn "không có lực đẩy" nhiều, vì ít ra nó đã là một đám mây. Và không đám mây nào của một orbital làm từ hai hàm này nằm thấp hơn chỗ kết thúc được: đó là nguyên lí của Chương 7.
:::

::: solution exr:scf-hydrogen-at-two-bohr
*(a)* $(11|11)$. Nó chỉ thuộc về một nguyên tử và không biết đến khoảng cách.

*(b)* $h = (-0{,}9544 - 0{,}6294)/1{,}4628 = -1{,}0827$. $J = (0{,}7746 + 0{,}4595 + 4 \cdot 0{,}2832 + 2 \cdot 0{,}1352)/(2 \cdot 1{,}4628^2) = 2{,}6373/4{,}2796 = 0{,}6163$. Hai proton thêm 0,5. Tổng là $-2{,}1654 + 0{,}6163 + 0{,}5 = -1{,}0491$. Khi giữ mọi chữ số thì là −1,0492.

*(c)* 0,163 $E_\mathrm{h}$, tức 4,4 eV. Bản thân liên kết còn chưa đến 5 eV. Vậy chính việc chọn hàm quyết định bạn có thấy liên kết hay không.
:::

::: solution exr:scf-equal-spins
*(a)* I: $J_{ab}$. II: $J_{ab} - K_{ab}$.

*(b)* Ở trạng thái I, hai electron không biết gì về nhau. Có lúc cả hai cùng ở chỗ bên trái: $a$ ở đó, và phần nhỏ của $b$ cũng ở đó. Ở trạng thái II, hàm là $a(1)b(2) - b(1)a(2)$. Khi hai electron ở cùng một chỗ, hai số hạng bằng nhau, và hiệu bằng không. Vậy dấu cho "cả hai ở cùng một chỗ" thì nhỏ ở I và không có ở II.

*(c)* Không bao giờ gặp hai electron cùng spin ở cùng một chỗ, và hiếm khi gặp chúng ở gần nhau. Những lực đẩy lớn nhất đến từ những lúc hai electron ở gần nhau. Ở đây thiếu những lúc ấy.

*(d)* Nếu hai orbital không có chỗ nào chung thì tích $ab$ bằng không ở mọi nơi, và $K_{ab}$ cũng vậy. Hai electron trong hai phân tử ở xa nhau thì không để ý đến spin của nhau.
:::

::: solution exr:scf-prices-of-water
*(a)* Các mức đòi quá nhiều: 36,61 so với 32,4 là 4,2 eV hay 13 phần trăm; 19,30 so với 18,72 là 0,6 eV hay 3 phần trăm; 15,72 so với 14,82 là 0,9 eV hay 6 phần trăm; 13,73 so với 12,62 là 1,1 eV hay 9 phần trăm.

*(b)* Sai số thứ nhất, do các orbital không được phép co lại. Ở đây phần tương quan bị mất nhỏ hơn.

*(c)* Không. Các mức đi xuống chừng 0,1 eV, nên các chỗ lệch còn lớn thêm một chút. Chúng là sai số của định lí chứ không phải của các hàm.

*(d)* Để nói đỉnh nào của phổ đo được thuộc về orbital nào. Còn để tính chính cái giá thì bạn nên dùng một phương pháp tốt hơn. Và hãy nhìn đỉnh ở 32,4 eV: bài báo mô tả những tín hiệu khác ở quanh nó, nên ở sâu như thế thì "một orbital, một đỉnh" không còn đúng nữa.
:::

::: solution exr:scf-three-starts
*(a)* Ba cuộc đi kết thúc ở −4,2275. Cả ba đến đó sau bốn vòng, tính đến bốn chữ số thập phân. Cuộc thứ tư kết thúc ở −1,8432 sau chừng sáu vòng.

*(b)* Nó tự hợp. Điều kiện này chỉ nói rằng orbital khớp với lực đẩy của chính nó. Nó không phải là trạng thái thấp nhất: năng lượng nằm cao hơn 2,4 $E_\mathrm{h}$.

*(c)* Hàm này bằng không ở một chỗ giữa hai hạt nhân. Phần lớn đám mây, 1,88 electron, ở hydrogen, với một ngọn đồi nhỏ ở helium và không có gì ở giữa. So với đám mây thường thì như vậy là ngược.

*(d)* Có phải các orbital thấp nhất đã được dùng không, một khởi đầu khác có cho năng lượng thấp hơn không, và nếu đẩy nhẹ khỏi chỗ đứng yên thì nó trở lại đó hay đi ra xa. Từ "converged" không nói gì về cả ba điều ấy.
:::

::: solution exr:scf-size-of-the-job
*(a)* 16 GB là $2 \cdot 10^9$ con số. $N^4 = 1{,}6 \cdot 10^{10}$, nên $N \approx 356$. Đó là một phân tử có mười đến hai mươi nguyên tử nặng.

*(b)* Tăng 16 lần.

*(c)* $1{,}25 \cdot 10^{11}/10^7 = 12\,500$ s, tức 3,5 giờ. Các tích phân không phụ thuộc vào các orbital, nên tính một lần là đủ, *nếu* có chỗ chứa chúng. 1000 GB là nhiều, nên các chương trình thường tính lại chúng ở mỗi vòng và bỏ đi những tích phân gần bằng không.
:::

## Cho một buổi tối dài

::: hint exr:scf-overlap-of-two-bells
Dùng @eq:scf-product và tích phân $(\pi/p)^{3/2}$. Cả hai hệ số $(2g/\pi)^{3/4}$ và $(2g'/\pi)^{3/4}$ vẫn đứng trước tích phân.
:::

::: solution exr:scf-overlap-of-two-bells
*(a)* $S = \left(\frac{2g}{\pi}\right)^{3/4}\left(\frac{2g'}{\pi}\right)^{3/4}\left(\frac{\pi}{p}\right)^{3/2}\mathrm{e}^{-\mu R^2}$. Các luỹ thừa của $\pi$ triệt tiêu nhau, và hai hệ số đầu nhân với nhau là $(2\sqrt{gg'})^{3/2}$.

*(b)* Khi $g = g'$, dấu ngoặc là $2g/(2g) = 1$.

*(c)* Dấu ngoặc là $2 \cdot 2/5 = 0{,}8$, và $0{,}8^{3/2} = 0{,}716$. Hai hàm có cùng tâm nhưng không cùng hình dạng. Muốn độ xen phủ bằng 1 thì phải có cả hai điều.
:::

::: hint exr:scf-how-many-pushes
Từ $m$ thứ, bạn ghép được bao nhiêu cặp, nếu một thứ cũng được ghép với chính nó? Hãy dùng câu trả lời ấy hai lần.
:::

::: solution exr:scf-how-many-pushes
*(a)* $m = N(N + 1)/2$: $N$ tích của một hàm với chính nó và $N(N - 1)/2$ tích của hai hàm khác nhau.

*(b)* Mỗi lực đẩy là một cặp gồm hai tích, và một tích cũng được đi với chính nó: $m(m + 1)/2$. Với $N$ = 1, số này là 1. Với $N$ = 2 thì $m$ = 3 và số lực đẩy là 6.

*(c)* Khi $N$ lớn, $m \approx N^2/2$ và số lực đẩy là $m^2/2 = N^4/8$. Với $N$ = 7 thì $m$ = 28 và số lực đẩy là 406. Dạng rút gọn cho 300, vậy nó nhỏ hơn 26 phần trăm.

*(d)* Hai nguyên tử đổi chỗ được cho nhau, và điều này làm cho $(11|11) = (22|22)$ và $(11|12) = (22|12)$.
:::

::: hint exr:scf-helium-two-plus
Hai hạt nhân giống nhau, nên các công thức của @ex:scf-h2-one-round vẫn đúng. Chỉ có lực đẩy giữa các hạt nhân là $4/R$.
:::

::: solution exr:scf-helium-two-plus
*(a)* $h = (-3{,}4889 - 1{,}8658)/1{,}4071 = -3{,}8055$. $J = (1{,}3072 + 0{,}7237 + 4 \cdot 0{,}4073 + 2 \cdot 0{,}1720)/(2 \cdot 1{,}4071^2) = 4{,}0041/3{,}9599 = 1{,}0112$. Hai hạt nhân có $4/1{,}3 = 3{,}0769$. Tổng là $-7{,}6110 + 1{,}0112 + 3{,}0769 = -3{,}5229$. Khi giữ mọi chữ số thì là −3,5231.

*(b)* Cả hai điểm bên cạnh đều nằm cao hơn. Ở gần 1,3 bohr có một chỗ trũng, và các hạt nhân có thể ở lại trong đó.

*(c)* Phân tử nằm *cao hơn* hai ion 0,43 $E_\mathrm{h}$, tức 12 eV. Nó không có liên kết bền. Chỉ có một ngọn đồi giữ được nó, trong một thời gian.

*(d)* Tin hai điểm. Ở 4 bohr, −3,701 thấp hơn −3,187, và năng lượng thật không thể nằm cao hơn giá trị mà một hàm hợp lệ đạt được. Với hai ion tách rời, hàm ấy có mỗi bên một electron, và định thức đơn không viết được điều này (Chương 11). Vì vậy định thức làm ngọn đồi cao quá mức. Kết quả rằng có một chỗ trũng thì đáng tin hơn chiều cao của bức tường quanh nó.
:::

::: hint exr:scf-sum-of-levels
Tổng kép trong @eq:scf-energy cũng có mặt trong $\sum_a\varepsilon_a$.
:::

::: solution exr:scf-sum-of-levels
*(a)* $\sum_a\varepsilon_a = \sum_a h_a + \sum_{ab}(2J_{ab} - K_{ab})$. Cộng thêm $\sum_a h_a$, và bạn có @eq:scf-energy.

*(b)* $-4{,}7326 - 0{,}3093 - 7{,}9421 - 1{,}5890 = -14{,}5730$, như trong @ex:scf-three-atoms.

*(c)* Đúng vậy. Tổng các mức là $2\sum_a\varepsilon_a = E + \sum_{ab}(2J_{ab} - K_{ab})$. Tổng cuối là toàn bộ lực đẩy giữa các electron, và lực đẩy giữa các điện tích cùng dấu thì dương.

*(d)* Electron ấy mang $h_a$ đi theo. Nó có một bạn trong orbital của chính nó, $J_{aa}$, và trong mỗi orbital khác có hai bạn, một trong hai cùng spin với nó, $2J_{ab} - K_{ab}$. Tổng $h_a + J_{aa} + \sum_{b\neq a}(2J_{ab} - K_{ab})$ là $\varepsilon_a$, vì $J_{aa} = 2J_{aa} - K_{aa}$. Sau đó năng lượng thiếu đi đúng phần này, nên nó thay đổi $-\varepsilon_a$.
:::

::: hint exr:scf-program-for-lithium
Trước hết hãy đếm các cặp của lithium: ba $J$ và một $K$. $K$ phải đến từ bảng của chỉ một chiều spin.
:::

::: solution exr:scf-program-for-lithium
*Cách làm.* Đây là một danh sách tốt, và danh sách của bạn có thể dùng lời khác.

*(a)* 1. Giữ hai bảng. $P^\uparrow_{\lambda\sigma}$ là tổng của $c_{\lambda a}c_{\sigma a}$ trên các orbital của những electron có spin ↑, *không có* hệ số 2, và $P^\downarrow$ cũng vậy cho spin ↓. 2. Bảng của cả đám mây là tổng của chúng, $P = P^\uparrow + P^\downarrow$.

*(b)* 3. Lực đẩy $J$ đến từ tất cả các electron, vậy lấy từ $P$. Phần trao đổi chỉ đến từ các electron cùng spin:
$$ F^\uparrow_{\mu\nu} = H_{\mu\nu} + \sum_{\lambda\sigma}\left[P_{\lambda\sigma}(\mu\nu|\sigma\lambda) - P^\uparrow_{\lambda\sigma}(\mu\lambda|\sigma\nu)\right]. $$
4. Dựng $\mathsf F_\downarrow$ theo cách ấy với $P^\downarrow$. 5. Giải hai phương trình, mỗi chiều spin một phương trình. Lấy *hai* orbital thấp nhất cho ↑ và orbital thấp nhất cho ↓.

*(c)* 6. Dừng khi *cả hai* bảng không thay đổi nữa. Chúng ràng buộc nhau qua $P$, nên bạn không thể làm xong bảng này trước bảng kia.

*(d)* −2,487 thuộc về ↑. Electron 1s có spin ↑ có một electron thứ hai cùng spin trong nguyên tử, là electron trong 2s, và phần trao đổi với nó hạ mức của electron 1s ấy xuống. Electron 1s có spin ↓ thì không có bạn cùng spin nào.

Nếu hai bảng bằng nhau thì $P^\uparrow = P/2$, và @eq:scf-fock trở lại.
:::
