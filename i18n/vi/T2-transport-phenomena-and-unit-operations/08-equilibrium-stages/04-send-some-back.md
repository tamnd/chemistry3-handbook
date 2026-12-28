---
title: Gửi về một phần
source: content/T2-transport-phenomena-and-unit-operations/08-equilibrium-stages/04-send-some-back.md
source_hash: 184df8db
translator: agent:vi-2026-12
reviewed_by: ""
---

Nồi thứ ba để lại một chất lỏng có 63 phần trăm A. Nồi thứ hai đã nhận nguyên liệu có 61 phần trăm. Hai số này gần như bằng nhau. Vậy phần còn lại của nồi thứ ba thuộc về đâu? Về nồi thứ hai.

## Phần còn lại nào cũng có nhà {#sec:eqs-home}

Hãy xếp các nồi chồng lên nhau. Hơi tự nó đi lên, và chất lỏng tự nó chảy xuống. Hơi của mỗi nồi lên nồi ngay trên. Chất lỏng của mỗi nồi chảy xuống nồi ngay dưới (@fig:eqs-leftover-goes-home).

::: figure fig:eqs-leftover-goes-home {fig=t2-08-leftover-goes-home width=1}
Bên trái, mỗi nồi giữ phần còn lại của nó. Bên phải, phần ấy chảy xuống một tầng, và ở đó nó gặp hơi đang đi lên. Các màu gần khớp nhau, nên không có thứ tốt nào bị trộn với thứ xấu.
:::

Bây giờ mỗi tầng là một bậc có hai dòng vào và hai dòng ra. Hơi đến từ dưới, chất lỏng đến từ trên. Chúng chạm nhau, đồng ý với nhau, rồi chia tay. Hơi ra đi giàu A hơn một chút, chất lỏng nghèo A hơn một chút. Toà tháp này là một *tháp chưng cất*.

Có một tầng không có ai ở trên: tầng trên cùng. Hơi của nó đi ra, và không có chất lỏng nào xuống với nó. Nhưng không có chất lỏng thì nó không phải là một bậc. Hơi chẳng có ai để mà đồng ý. Chất lỏng duy nhất đủ tốt cho tầng trên cùng là gì?

::: figure fig:eqs-reflux-first-look {fig=t2-08-reflux-first-look width=1}
Đỉnh của một cái tháp. Trong bình ngưng, toàn bộ hơi thành chất lỏng. Một phần đi ra làm sản phẩm, phần kia quay xuống. Ở đây cứ một phần đi ra thì hai phần quay về.
:::

Chính là sản phẩm (@fig:eqs-reflux-first-look). Bạn ngưng tụ hơi, rồi gửi một phần chất lỏng ấy về tầng trên cùng. Trông như lãng phí: bạn đã có nó trong tay, rồi lại cho đi. Nhưng chính dòng này gột chất B ra khỏi hơi đang đi lên. Không có nó, cả toà tháp chỉ là một cái ống dài.

::: definition def:eqs-reflux-ratio (Tỉ số hồi lưu) {lean="none: một định nghĩa"}
Chất lỏng từ đỉnh quay về gọi là *hồi lưu*. **Tỉ số hồi lưu** $R$ là dòng hồi lưu chia cho dòng sản phẩm đi ra ở đỉnh, cả hai tính bằng mol trong một đơn vị thời gian:
$$ R = \frac{\dot n_\mathrm{L}}{\dot n_\mathrm{D}} . $$ {#eq:eqs-reflux}
:::

Với $R = 2$, bạn đun sôi ba mol để được một. Cả ba phải được đun sôi ở dưới và ngưng tụ ở trên, nên hoá đơn tiền nhiệt cao gấp ba. *Bạn trả tiền cho độ tinh khiết bằng nhiệt.*

## Phép cân bằng là một đường thẳng {#sec:eqs-line}

Bây giờ ta phải biết chất lỏng nào gặp hơi nào ở *giữa* hai tầng. Hai dòng này không ra khỏi cùng một bậc, nên chúng không cần đồng ý với nhau. Nhưng chúng phải tuân theo một phép cân bằng vật chất.

Hãy vẽ một cái hộp quanh đỉnh tháp, xuống đến một nhát cắt giữa hai tầng (@fig:eqs-balance-round-the-top). Ba dòng đi qua biên của hộp. Hơi $\dot n_\mathrm{V}$ với phần mol $y$ đi vào. Chất lỏng $\dot n_\mathrm{L}$ với $x$ đi ra, và sản phẩm $\dot n_\mathrm{D}$ với $x_\mathrm{D}$ cũng đi ra.

::: figure fig:eqs-balance-round-the-top {fig=t2-08-balance-round-the-top width=1}
Một cái hộp quanh đỉnh tháp. Một dòng vào và hai dòng ra. Bạn có thể đặt nhát cắt giữa hai tầng nào cũng được, và lần nào phép cân bằng cũng có cùng một dạng.
:::

::: theorem thm:eqs-operating-line (Đường làm việc) {lean="none: cân bằng trên mô hình của một cái tháp, không phải một mệnh đề thuần tuý toán học"}
Trong phần trên của tháp, giả sử dòng hơi và dòng chất lỏng ở mọi tầng đều như nhau. Khi ấy, tại mỗi nhát cắt giữa hai tầng,
$$ y = \frac{R}{R + 1}\,x + \frac{x_\mathrm{D}}{R + 1} . $$ {#eq:eqs-line}
Đường thẳng này là **đường làm việc**. Nó đi qua điểm $(x_\mathrm{D}, x_\mathrm{D})$ trên đường chéo.
:::

::: derivation der:eqs-operating-line (Từ cái hộp đến đường thẳng) {for=thm:eqs-operating-line lean="none: các bước là những cân bằng của một mô hình"}
1. Cân bằng của tổng số mol: $\dot n_\mathrm{V} = \dot n_\mathrm{L} + \dot n_\mathrm{D}$. Với $\dot n_\mathrm{L} = R\,\dot n_\mathrm{D}$, ta có $\dot n_\mathrm{V} = (R + 1)\,\dot n_\mathrm{D}$.
2. Cân bằng của A: $\dot n_\mathrm{V}\,y = \dot n_\mathrm{L}\,x + \dot n_\mathrm{D}\,x_\mathrm{D}$.
3. Thay bước một vào bước hai rồi chia cho $\dot n_\mathrm{D}$: $(R + 1)\,y = R\,x + x_\mathrm{D}$. Chia cho $R + 1$, và bạn có đường thẳng.
4. Đặt $x = x_\mathrm{D}$. Khi ấy $y = x_\mathrm{D}(R + 1)/(R + 1) = x_\mathrm{D}$. Vậy đường thẳng cắt đường chéo ở đó.
:::

*Khi nào thì các dòng ở mọi tầng có thể như nhau?* Ở mỗi tầng, một ít hơi thành chất lỏng, và nhiệt của nó biến một ít chất lỏng thành hơi. Nếu một mol B cho đúng số nhiệt mà một mol A cần thì các số mol không thay đổi. Với cặp của chúng ta, nhiệt hoá hơi ở 25 °C là 33,9 kJ/mol cho benzene và 37 kJ/mol cho toluene [@nistbenzene2026; @nisttoluene2026]. Chênh lệch là khoảng 9 phần trăm, và bảng số chỉ cho con số 37 chính xác đến 3 đơn vị. Vậy đường thẳng là một mô hình tốt chứ không phải một mô hình chính xác.

::: figure fig:eqs-line-from-a-balance {fig=t2-08-line-from-a-balance width=1}
Đường thẳng cho $R = 2$ và $x_\mathrm{D} = 0{,}95$, với hai điểm mà bạn cần để vẽ nó: một điểm trên đường chéo ở $x_\mathrm{D}$, một điểm trên cạnh trái ở $x_\mathrm{D}/(R + 1)$.
:::

## Hai đường, và bạn đi ở giữa {#sec:eqs-steps}

Bây giờ bạn có cả hai quy tắc trên một tờ giấy (@fig:eqs-line-from-a-balance). Đường cong nối hai dòng *ra khỏi cùng một tầng*. Đường thẳng nối hai dòng *đi qua nhau giữa hai tầng*. Vậy bạn có thể đi xuống dọc tháp bằng một cây thước.

::: example ex:eqs-reflux-line (Ba tầng đầu tiên)
Một cái tháp cho sản phẩm có $x_\mathrm{D} = 0{,}95$ ở $R = 2$, và $\alpha = 2{,}5$. Trên ba tầng đầu có gì?

Đường thẳng là $y = 0{,}667\,x + 0{,}317$. Hơi của tầng trên cùng thành sản phẩm, nên $y_1 = 0{,}950$.

- *Đường cong:* chất lỏng đồng ý với $y_1$ có $x_1 = y_1/(2{,}5 - 1{,}5\,y_1) = 0{,}884$.
- *Đường thẳng:* hơi đi lên gặp nó có $y_2 = 0{,}667\times0{,}884 + 0{,}317 = 0{,}906$.
- *Đường cong:* $x_2 = 0{,}794$. *Đường thẳng:* $y_3 = 0{,}846$. *Đường cong:* $x_3 = 0{,}687$.

*Nhìn lại.* Ba tầng dẫn từ 0,95 xuống 0,69. Hãy đọc ngược lại: hơi có $0{,}667\times0{,}687 + 0{,}317 = 0{,}775$ đi vào ở dưới, và ba tầng biến nó thành 0,95. Và không có gì nằm lại trong một cái nồi nào.
:::

::: figure fig:eqs-first-three-steps {fig=t2-08-first-three-steps width=1}
@ex:eqs-reflux-line vẽ trên hình vuông. Đi ngang đến đường cong là một tầng, đi xuống đến đường thẳng là một nhát cắt giữa hai tầng. Số của các tầng đứng ở những góc nằm trên đường cong.
:::

Hãy so với cái cầu thang trong @fig:eqs-staircase-of-boiling. Ở đó các bước đi đến đường chéo. Ở đây chúng đi đến đường thẳng, và đường thẳng nằm gần đường cong hơn. Vì thế các bước *nhỏ hơn*. Đó là cái giá: muốn lấy sản phẩm ra thì bạn cần nhiều tầng hơn.

::: figure fig:eqs-line-moves-with-r {fig=t2-08-line-moves-with-r width=1}
Bốn tỉ số hồi lưu với cùng một sản phẩm. Càng nhiều chất lỏng quay về thì đường thẳng càng dốc, và các bước càng lớn. Khi tất cả quay về, đường thẳng nằm trùng với đường chéo. Do tính ra.
:::

*Nếu tất cả quay về thì sao?* Khi ấy $R$ lớn vô hạn, và @eq:eqs-line thành $y = x$. Các bước lớn hết mức có thể: 0,95; 0,884; 0,752; 0,549. Đó là chuỗi ở @sec:eqs-chain-of-boilings, đọc từ trên xuống. Nhưng không có sản phẩm nào đi ra.

*Nếu không có gì quay về thì sao?* Khi ấy $R = 0$, và đường thẳng nằm ngang: $y = x_\mathrm{D}$. Tầng nào cũng nhận đúng thứ hơi mà nó đã có. Các bước không có chiều cao, và cái tháp chẳng làm gì cả (@fig:eqs-line-moves-with-r).

Một cái tháp thật nằm ở giữa hai trường hợp ấy. Nhiều tầng hơn hay nhiều nhiệt hơn: đó là chỗ phải chọn. Chương 9 vẽ cả cái tháp và để cho bạn chọn.

## Một toà tháp của những năm 1830 {#sec:eqs-history}

Ý về đường quay về có trước giản đồ. Năm 1813, Jean-Baptiste Cellier-Blumenthal nhận bằng sáng chế cho cái tháp đầu tiên chạy không ngừng. Trong đó là một chồng đĩa có lỗ. Năm 1830, Aeneas Coffey, người từng thu thuế cho nhà nước ở Ireland, nhận bằng sáng chế cho một máy chưng cất có hai tháp [@wikipediacolumnstill2026].

::: figure fig:eqs-history-coffey {fig=t2-08-history-coffey width=1}
Một máy chưng cất có hai tháp, được cắt ra, theo kiểu của những năm 1830. Trong tháp này, hơi nước đi lên ngược với chất lỏng. Trong tháp kia, hơi leo lên bên những ống lạnh, một phần thành chất lỏng và chảy ngược xuống. Hình vẽ cho thấy ý tưởng, không phải bản thiết kế của một cỗ máy.
:::

Một toà tháp như thế chạy được không ngừng. Còn cái nồi thì lần nào cũng phải đổ ra rồi đổ đầy lại (@fig:eqs-history-coffey). Muốn xây tháp, không ai cần biết đường cong nào. Những người thợ đã có thứ tự: tốt hơn thì đi lên, kém hơn thì đi xuống.

::: figure fig:eqs-check-line {fig=t2-08-check-line width=1}
Cho các câu hỏi. Ba đường làm việc cho cùng một sản phẩm.
:::

::: check chk:send-some-back
1. Trong ba đường của @fig:eqs-check-line, đường nào ứng với tỉ số hồi lưu lớn nhất? Đường nào cần nhiều tầng nhất?
2. Viết đường thẳng cho $R = 3$ và $x_\mathrm{D} = 0{,}90$. Nó gặp cạnh trái ở đâu?
3. Trong mô hình của một cái tháp, không còn gì quay về nữa, và toàn bộ chất lỏng đi ra làm sản phẩm. Độ tinh khiết ở đỉnh thay đổi thế nào, và vì sao?
4. Cặp nào theo đường cong, cặp nào theo đường thẳng: (a) hơi ra khỏi tầng 4 và chất lỏng ra khỏi tầng 4; (b) hơi ra khỏi tầng 5 và chất lỏng ra khỏi tầng 4?
:::
