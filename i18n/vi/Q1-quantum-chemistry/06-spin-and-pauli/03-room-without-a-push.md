---
title: Giữ khoảng cách mà không cần đẩy
source: content/Q1-quantum-chemistry/06-spin-and-pauli/03-room-without-a-push.md
source_hash: 45218775
translator: agent:vi-2026-12
reviewed_by: ""
---

Đây là câu trả lời cho điều bạn đã đoán lúc đầu. Hai electron không có điện tích ở chung một cái hộp phẳng, một ở trạng thái 1 và một ở trạng thái 2. Nếu spin của chúng giống nhau, tính trung bình chúng cách nhau 0,38 chiều dài cái hộp. Nếu hai spin triệt tiêu nhau, con số ấy là 0,16. Không gì đẩy chúng. Trong phép tính này chúng không có chút điện tích nào. Vậy sự khác nhau từ đâu mà ra?

## Giữ một electron lại {#sec:spi-hold-one}

Hãy lấy hàm kiểu trừ của @eq:spi-two-kinds và giữ electron 1 ở một chỗ, tại một phần tư cái hộp. Còn lại là một hàm của riêng $x_2$. Nó cho biết ta tìm thấy electron *kia* ở đâu, khi electron đầu đã được tìm thấy ở đây (@fig:spi-sign-makes-a-hole).

::: figure fig:spi-sign-makes-a-hole {fig=q1-06-sign-makes-a-hole width=1}
Electron thứ hai ở đâu, khi electron thứ nhất được tìm thấy ở $0{,}25L$? Nét liền: kiểu trừ. Nét đứt: kiểu cộng. Nét chấm: tích có tên. Phép tính này không có điện tích nào.
:::

Với dấu trừ, quanh electron thứ nhất có một lỗ trống. Xác suất bằng không ở đúng chỗ của nó và nhỏ ở gần đó, còn electron thứ hai phần lớn ở nửa bên kia. Với dấu cộng thì ngược lại, ta tìm thấy electron thứ hai ở gần electron thứ nhất nhiều hơn mức ngẫu nhiên. Tích có tên không có cả hai điều ấy. Ở đó electron thứ hai không để ý xem electron thứ nhất được tìm thấy ở đâu.

Hãy dời electron thứ nhất trong @fig:spi-hold-one-electron, và lỗ trống dời theo. Nó không phải là một chỗ trong cái hộp. Nó thuộc về cả cặp.

::: figure fig:spi-hold-one-electron {fig=q1-06-hold-one-electron width=1 interactive=hold-one-electron}
Bạn dời electron thứ nhất, và đường cong của electron thứ hai đi theo. Kiểu trừ luôn bằng không ở chỗ của electron thứ nhất. Trang in cho thấy ba vị trí.
:::

::: example ex:spi-two-in-a-box (Gần hơn một phần mười cái hộp)
Hai electron ở gần nhau hơn $L/10$ có thường xuyên không? Trên mặt phẳng, đó là một dải hẹp dọc theo đường chéo, và xác suất là tổng của $\Psi^2$ trên dải ấy. Một chương trình với 2000 bước theo mỗi hướng cho ra (@fig:spi-near-pairs)

- 0,200 cho tích có tên,
- 0,384 cho kiểu cộng,
- 0,016 cho kiểu trừ.

Bạn kiểm tra được điều này mà không cần máy tính. Trong $\Psi_\pm^2$, mỗi tích trong hai tích có mặt với một nửa trọng số, rồi đến một số hạng trộn mang dấu $\pm$. Lấy trung bình của hai kiểu thì số hạng trộn mất đi. Vậy trung bình ấy phải là con số của tích có tên: $(0{,}384 + 0{,}016)/2 = 0{,}200$.
:::

::: figure fig:spi-near-pairs {fig=q1-06-near-pairs width=0.9}
Xác suất để hai electron không có điện tích ở gần nhau hơn một phần mười cái hộp, với trạng thái 1 và 2. Tính ra.
:::

::: example ex:spi-average-distance (Trung bình cách nhau bao xa)
Cũng chương trình ấy cho khoảng cách trung bình: $0{,}270L$ với tích có tên, $0{,}157L$ với kiểu cộng và $0{,}383L$ với kiểu trừ. Con số đầu lại là trung bình của hai con số kia. Trong một cái hộp dài 1 nm, chỉ riêng cái dấu đã tạo ra chênh lệch 0,23 nm, dài hơn một liên kết giữa hai nguyên tử carbon.
:::

Từ *lực* không hợp ở đây. Trong phương trình không có khoản nào đẩy, và một electron ở một mình trong cái hộp vẫn như mọi khi. Hàm của cả cặp bằng không trên đường chéo, chỉ có thế. Nhiều sách nói đến "lực đẩy Pauli". Cụm từ ấy có ích, và bạn sẽ còn gặp nó, nhưng hãy đọc nó như một cái tên của lỗ trống.

## Spin có hàm riêng của mình {#sec:spi-spin-functions}

Đến đây ta mới viết hàm của các vị trí. Định luật ở @sec:spi-which-sign nói về vị trí và spin cùng một lúc. Với hai electron, ta viết được hàm thành một phần cho vị trí nhân với một phần cho spin. Cả tích phải thuộc kiểu trừ. Vậy một phần mang dấu cộng và phần kia mang dấu trừ.

Hai spin tạo được những hàm nào? Hãy viết mũi tên của electron 1 trước, rồi đến mũi tên của electron 2. Có bốn cách ghép: ↑↑, ↓↓, ↑↓ và ↓↑. Hai cách đầu không đổi khi bạn đổi chỗ hai electron. Hai cách sau biến thành nhau, nghĩa là trong chúng có tên. Hãy lấy tổng và hiệu của chúng, như lúc nãy (@fig:spi-four-spin-functions).

::: definition def:spi-singlet-triplet (Singlet và triplet)
Hai spin tạo thành ba hàm kiểu cộng và một hàm kiểu trừ:
$$ \uparrow\uparrow, \qquad \downarrow\downarrow, \qquad \tfrac{1}{\sqrt2}(\uparrow\downarrow + \downarrow\uparrow) \qquad\text{và}\qquad \tfrac{1}{\sqrt2}(\uparrow\downarrow - \downarrow\uparrow) . $$ {#eq:spi-spin-functions}
Ba hàm ấy là **triplet**, nghĩa là bộ ba. Hàm còn lại là **singlet**, nghĩa là một mình. Trong triplet, hàm của vị trí thuộc kiểu trừ, còn trong singlet nó thuộc kiểu cộng.
:::

::: figure fig:spi-four-spin-functions {fig=q1-06-four-spin-functions width=1}
Bốn hàm spin của hai electron, và hàm vị trí đi với mỗi hàm. Trừ nhân cộng, hoặc cộng nhân trừ: cả tích luôn mang dấu trừ.
:::

Hàm thứ ba trông như có hai spin ngược nhau. Hỏi theo $z$, bạn quả thật thấy một lên và một xuống. Nhưng hỏi theo $x$, bạn thấy hai spin giống nhau, lần nào cũng vậy. Vậy cả ba là cùng một thứ nhìn từ ba phía: hai spin đi cùng nhau và làm thành một nam châm lớn hơn. Trong singlet, hai spin triệt tiêu nhau theo *mọi* hướng.

Một cặp trong cùng một orbital luôn là singlet. Khi đó hàm của vị trí là $\psi(x_1)\psi(x_2)$, mang dấu cộng, nên phần spin phải mang dấu trừ. Đó chính là điều mà hai mũi tên ngược nhau trong một ô vẫn nói từ trước đến nay.

## Bật điện tích lên {#sec:spi-charge-on}

Bây giờ đến helium. Trạng thái thấp nhất của nó có cả hai electron trong 1s, một singlet. Nâng một electron lên 2s, và hai electron ở hai orbital khác nhau. Khi đó cả hai kiểu đều có thể có, nên có hai mức. Cả hai đều đã được đo. Singlet nằm trên trạng thái thấp nhất 20,616 eV và triplet nằm trên nó 19,820 eV, thấp hơn 0,796 eV [@kramida2024]. Các spin là những nam châm tí hon, nhưng lực giữa chúng quá yếu: phải mạnh hơn thế trên mười nghìn lần mới gây ra được khoảng chênh ấy. Vậy cái gì gây ra nó?

Dấu ấy đưa các electron đến những chỗ khác nhau, và lực đẩy giữa các *điện tích* phụ thuộc vào các chỗ ấy. Hãy tính trung bình của lực đẩy cho cả hai kiểu.

::: derivation der:spi-exchange (Giá của lực đẩy cho cả hai dấu) {lean="none: tích phân của một bình phương được viết ra"}
**Điều ta muốn.** Hai electron ở trong các orbital $\psi_a$ và $\psi_b$. Lực đẩy cho chúng thế năng $V_{12} = e^2/4\pi\varepsilon_0 r_{12}$. Trung bình của nó là bao nhiêu với mỗi kiểu?

**Bước 1.** Viết bình phương của @eq:spi-two-kinds ra:
$$ \Psi_\pm^2 = \tfrac12\bigl[\psi_a(1)^2\psi_b(2)^2 + \psi_b(1)^2\psi_a(2)^2\bigr] \pm \psi_a(1)\psi_b(1)\,\psi_a(2)\psi_b(2) . $$

**Bước 2.** Nhân với $V_{12}$ và lấy tổng trên mọi vị trí của cả hai electron. Hai số hạng đầu cho cùng một con số, vì chỉ có tên bị đổi cho nhau. Gọi nó là
$$ J_{ab} = \iint \psi_a(1)^2\; V_{12}\; \psi_b(2)^2\;\mathrm{d}\tau_1\,\mathrm{d}\tau_2 . $$ {#eq:spi-coulomb}
Đó là lực đẩy giữa hai đám mây có hình dạng $\psi_a^2$ và $\psi_b^2$, tính như với hai đám mây điện tích bất kì.

**Bước 3.** Số hạng trộn cho
$$ K_{ab} = \iint \psi_a(1)\psi_b(1)\; V_{12}\; \psi_a(2)\psi_b(2)\;\mathrm{d}\tau_1\,\mathrm{d}\tau_2 . $$ {#eq:spi-exchange-integral}

**Kết quả.** Tính đến bậc một, với các orbital giữ nguyên,
$$ E_\pm = E_0 + J_{ab} \pm K_{ab} . $$ {#eq:spi-j-and-k}
Khoảng chênh giữa singlet và triplet là $2K_{ab}$.

**Kiểm tra.** $K_{ab}$ là năng lượng của một đám mây có mật độ $\psi_a\psi_b$ tự đẩy chính nó, nên nó dương, và triplet nằm thấp hơn. Nếu hai orbital không xen phủ nhau, $K_{ab}$ bằng không, và dấu ấy không còn quan trọng. Đó là chú ý về Mặt Trăng.
:::

Con số $J_{ab}$ gọi là tích phân Coulomb. Con số $K_{ab}$ là **năng lượng trao đổi** của hai electron. Đừng nghĩ rằng có một lực riêng đi kèm với nó. Tất cả chỉ là lực đẩy bình thường giữa các điện tích. Dấu ấy chỉ thay đổi việc các điện tích có hay ở gần nhau hay không.

::: example ex:spi-helium-pair (Helium có một electron được nâng lên)
Với các hàm đơn giản 1s và 2s của một hạt nhân có $Z = 2$, hai con số là $J$ = 11,42 eV và $K$ = 1,19 eV. Ở đây ta coi như đã biết chúng; Chương 8 tính chúng. Khi không có lực đẩy, hai electron có $-4 \times 13{,}61 - 13{,}61 = -68{,}03$ eV. Vậy

- triplet: $-68{,}03 + 11{,}42 - 1{,}19 = -57{,}80$ eV,
- singlet: $-68{,}03 + 11{,}42 + 1{,}19 = -55{,}42$ eV.

Đo được là $-59{,}19$ và $-58{,}39$ eV (@fig:spi-singlet-below-triplet). Các năng lượng đúng đến 5 %. Thứ tự cũng đúng. Khoảng chênh thì không: ta được 2,4 eV, còn đo được là 0,80 eV.
:::

::: figure fig:spi-singlet-below-triplet {fig=q1-06-singlet-below-triplet width=1}
Helium có một electron trong 1s và một trong 2s. Từ trái sang phải: không có lực đẩy, lực đẩy giữa hai đám mây, và sự tách do dấu. Bên phải là các mức đo được [@kramida2024]. Số không của năng lượng là hạt nhân với cả hai electron ở rất xa.
:::

## Bước dễ sai nhất {#sec:spi-who-lowers}

Vì sao khoảng chênh của ta lớn gấp ba lần? Ta đã giữ các orbital cố định. Electron thật thì thay đổi đám mây của mình cho đến khi năng lượng thấp hết mức, và hai kiểu làm việc ấy khác nhau.

Đến đây có lẽ bạn sẽ kể câu chuyện như sau: "Triplet nằm thấp hơn vì các electron của nó ở xa nhau hơn và đẩy nhau ít hơn." Nhiều sách viết như vậy, và với các orbital cố định thì đúng. Với helium thật thì sai. Chúng tôi đã tính cả hai trạng thái với 50 hàm có chứa khoảng cách giữa hai electron. Các năng lượng khớp với số đo đến 0,01 eV. @fig:spi-who-lowers-the-triplet cho thấy ba khoản.

| Trung bình, eV | Chuyển động | Lực hút của hạt nhân | Lực đẩy | Tổng |
| --- | ---: | ---: | ---: | ---: |
| Triplet | 59,19 | −125,68 | 7,30 | −59,19 |
| Singlet | 58,39 | −123,58 | 6,79 | −58,39 |
| Triplet trừ singlet | 0,80 | −2,10 | 0,50 | −0,80 |

Hàng cuối được tính trước khi làm tròn các hàng khác.

Bây giờ hãy đọc cột lực đẩy. Lực đẩy trong triplet *lớn hơn*. Cái kéo triplet xuống thấp là lực hút của hạt nhân.

::: figure fig:spi-who-lowers-the-triplet {fig=q1-06-who-lowers-the-triplet width=0.95}
Triplet trừ singlet cho helium 1s2s, từng khoản một. Thanh nào chỉ sang trái thì làm triplet thấp hơn. Đây là phép tính của chúng tôi, không chép từ bảng nào.
:::

Hãy đi qua từng bước.

1. Dấu ấy tạo một lỗ trống quanh mỗi electron, chỉ trong triplet.
2. Nhờ lỗ trống, các electron ít khi đến sát nhau hơn. Nếu các đám mây được giữ nguyên, điều này sẽ bớt được lực đẩy.
3. Lỗ trống cho phép electron ngoài của triplet vào gần hạt nhân hơn mà không gặp electron trong. Nó tận dụng cơ hội ấy và được hút nhiều hơn.
4. Ở gần hạt nhân hơn thì cả nguyên tử nhỏ hơn. Bây giờ hai electron cách nhau trung bình 235 pm, còn trong singlet là 279 pm. Vậy rốt cuộc lực đẩy lớn hơn một chút, và lực hút đã thắng.

Lỗ trống vẫn còn đó, và nó vẫn là lí do. Chỉ có bước cuối của câu chuyện đi qua hạt nhân. Với các nguyên tử và các phân tử nhỏ, người ta biết điều này từ những năm 1970, khi làm được các phép tính tốt [@wikipediahund2026]. Bạn cứ giữ bản ngắn để đoán nhanh thứ tự. Khi có người hỏi bạn *vì sao*, hãy dùng bản dài.

::: remark
**Chẳng phải ta đã nói các electron cùng spin ở xa nhau hơn sao?** Ta nói thế về hai electron không có điện tích và với các hàm cố định, và ở đó điều ấy đúng hoàn toàn. Trong helium, đám mây của triplet và của singlet không còn là cùng những đám mây. Lỗ trống của triplet ở khoảng cách ngắn thì vẫn còn, có điện tích hay không. Khoảng cách *trung bình* còn phụ thuộc vào kích thước của nguyên tử.
:::

::: check chk:spi-hole
1. Ta tìm thấy electron thứ nhất ở $0{,}7L$, và hai spin giống nhau. Đường cong nào trong @fig:spi-check-hole thuộc về electron thứ hai?
2. Hai electron ở trong cùng một orbital. Chúng có thể là triplet không?
3. Với hai orbital, $J$ = 8,0 eV và $K$ = 0,5 eV. Khoảng chênh là bao nhiêu, và trạng thái nào thấp hơn?
4. Hai electron ở trong hai orbital cách xa nhau. $K$ lớn bao nhiêu? Khi đó hai spin giống nhau hay không có quan trọng không?
:::

::: figure fig:spi-check-hole {fig=q1-06-check-hole width=0.95}
Cho câu 1. Ba đường cong cho electron thứ hai. Electron thứ nhất được tìm thấy ở chỗ đường thẳng đứng.
:::
