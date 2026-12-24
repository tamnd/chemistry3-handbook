---
title: Vòng và hình vuông
source: content/Q1-quantum-chemistry/02-waves-in-boxes/06-rings-and-squares.md
source_hash: 3f863d8e
translator: agent:vi-2026-12
reviewed_by: ""
---

Một cái mạch có hai đầu. Nối hai đầu ấy lại thì sao? Benzene làm như thế, và chất đỏ của máu với chất xanh của lá cũng vậy. Các bức tường biến mất. Liệu còn lí do nào để có các mức không?

## Vòng phải khép kín {#sec:box-ring}

Hãy đi dọc một cái vòng dài $L$, với $x$ là quãng đường bạn đã đi. Sàn phẳng, nên $\psi$ là một sóng. Đi hết một vòng, bạn về đúng chỗ xuất phát, và ở đó hàm sóng phải có độ cao như lúc trước. Nó cũng phải có độ dốc như lúc trước. Nếu sóng trở về với một độ cao khác, nó sẽ có hai giá trị ở cùng một chỗ (@fig:box-ring-must-close).

::: figure fig:box-ring-must-close {fig=q1-02-ring-must-close width=0.95}
Sóng chạy quanh một cái vòng, vẽ thành độ cao ở phía trên vòng. Bên trái có ba sóng trọn vẹn, và nó khép kín. Bên phải có ba sóng và một phần ba, và nó không khép kín. Cái bên phải không phải là một hàm số trên vòng.
:::

Vậy số sóng *trọn vẹn* trên vòng phải là số nguyên, $L = \lambda, 2\lambda, 3\lambda, \ldots$ Trong hộp thì một nửa sóng đã đủ.

::: derivation der:box-ring (Các mức của cái vòng) {lean="none: một số nguyên lần bước sóng đặt vào năng lượng chuyển động"}
Với $m_\mathrm{e}v = h/\lambda = jh/L$, electron trên một cái vòng phẳng dài $L$ có các mức
$$ E_j = \frac{j^2h^2}{2m_\mathrm{e}L^2}, \qquad j = 0, \pm 1, \pm 2, \ldots $$ {#eq:box-ring}
:::

Có ba điều khác với cái hộp.

*Mức thấp nhất bằng không.* Trên vòng, $j = 0$ được phép. Hàm sóng nằm ngang: ở đâu cũng cao như nhau, không cong, không có năng lượng chuyển động. Trong hộp thì không được thế, vì hai bức tường đòi nó bằng không ở hai đầu. Ở đây chẳng ai đòi gì. Electron cũng không ngồi yên một chỗ. Nó ở khắp nơi trên vòng, với xác suất như nhau.

*Các số tăng nhanh hơn.* Với cùng chiều dài, đơn vị năng lượng lớn gấp bốn đơn vị của cái hộp.

*Mọi mức khác đi thành cặp.* Hai số $+2$ và $-2$ cho cùng một năng lượng, mà chúng là hai trạng thái khác nhau. Bạn có thể coi cặp ấy là một hàm sin và một hàm cosin trên vòng. Hàm này có đồi ở chỗ hàm kia có nút (@fig:box-ring-levels-in-pairs). Hoặc bạn coi đó là một sóng chạy sang trái và một sóng chạy sang phải, còn sóng chạy như thế nào thì Chương 3 sẽ nói.

::: figure fig:box-ring-levels-in-pairs {fig=q1-02-ring-levels-in-pairs width=0.97}
Các mức của một cái mạch và một cái vòng dài bằng nhau, 0,834 nm. Trên vòng có một mức bằng không, rồi từ đó trở lên chúng đi từng đôi. Sáu electron lấp đầy vòng đến $j = \pm1$.
:::

::: figure fig:box-close-the-ring {fig=q1-02-close-the-ring width=0.8 interactive=close-the-ring}
Một sóng trên vòng. Trên trang web, bạn đổi độ dài của sóng cho đến khi điểm cuối gặp điểm đầu.
:::

::: example ex:box-ring-of-six (Sáu electron trên một cái vòng)
Benzene có sáu nguyên tử carbon xếp thành vòng, với các liên kết 139 pm, và mỗi nguyên tử góp một electron vào vòng. Một vòng dài $6 \times 0{,}139 = 0{,}834$ nm. Đơn vị năng lượng là
$$ \frac{4 \times \qty{0.376}{eV.nm^2}}{(\qty{0.834}{nm})^2} = \qty{2.162}{eV}. $$
Hai electron vào mức $j = 0$, và bốn electron vào $j = \pm 1$. Bước nhảy nhỏ nhất đi từ 1 lên 2:
$$ (2^2 - 1^2) \times \qty{2.162}{eV} = \qty{6.49}{eV}. $$
Đó là ánh sáng 191 nm, ở sâu trong vùng tử ngoại. Vậy mô hình nói rằng benzene không có màu, và điều đó đúng. Trên một cái *mạch* dài đúng như thế, sáu electron hấp thụ ánh sáng tử ngoại 328 nm. Khép mạch thành vòng làm bước nhảy lớn gần gấp đôi.
:::

Nếu bạn đo quãng đường theo đường tròn đi qua sáu nguyên tử, chứ không theo các liên kết, thì nó dài hơn một chút, và bước nhảy thành 5,9 eV. Vậy từ một con số như thế, đừng đọc ra nhiều hơn cỡ độ lớn. Kuhn dùng chính ý tưởng này cho chất màu của máu. Ông coi nó là một cái vòng khép kín cho electron [@kuhn1949].

## Hai trạng thái, một năng lượng {#sec:box-degenerate}

Khi những trạng thái khác nhau có cùng năng lượng, ta gọi đó là **sự suy biến**. Có hai trạng thái thì mức ấy *suy biến bậc hai*. Từ này nghe như một căn bệnh. Nó chỉ có nghĩa là nhiều trạng thái ở chung một mức.

Nó từ đâu ra? Hãy nhìn một hình vuông, một cái hộp phẳng có cạnh $L$ theo cả hai hướng. Electron có một sóng theo $x$ và một sóng theo $y$, mỗi sóng có số riêng của nó, và các năng lượng cộng lại:
$$ E = \frac{h^2}{8m_\mathrm{e}L^2}\left(j_1^2 + j_2^2\right), \qquad \psi = \frac{2}{L}\sin\frac{j_1\pi x}{L}\sin\frac{j_2\pi y}{L}. $$ {#eq:box-square}

Trạng thái thấp nhất là $(1,1)$ với 2 đơn vị. Rồi đến $(1,2)$ và $(2,1)$, cả hai đều có 5 đơn vị. Trong @fig:box-square-drum, bạn thấy vì sao chúng *phải* bằng nhau. Hãy quay hình vuông một phần tư vòng, và hàm này biến thành hàm kia. Nhưng hình vuông quay đi một phần tư vòng thì vẫn là hình vuông ấy. Năng lượng làm sao biết được hai bên có gì khác nhau?

::: figure fig:box-square-drum {fig=q1-02-square-drum width=0.95}
Hai hàm $(1,2)$ và $(2,1)$ trong cái hộp vuông, nhìn từ trên xuống. Nét liền và nét đứt là hai dấu. Quay một phần tư vòng thì hàm này thành hàm kia.
:::

Đó là quy tắc đứng sau gần như mọi cặp mức bằng nhau trong hoá học: *nếu một phép quay hoặc một tấm gương để cái hộp nguyên như cũ mà biến trạng thái này thành trạng thái khác, thì hai trạng thái ấy có cùng năng lượng.* Với cái vòng, quay góc nào cũng được. Với hình lập phương, có ba hướng, nên $(1,1,2)$, $(1,2,1)$ và $(2,1,1)$ là ba trạng thái có một năng lượng. Ba orbital p của nguyên tử (@sec:orb-three-numbers trong P1) cũng thuộc loại này.

Bây giờ hãy phá tính đối xứng. Kéo hình vuông một chút, cho nó dài hơn theo $x$. Khi đó trạng thái có hai nửa sóng theo $x$ rẻ hơn trạng thái có hai nửa sóng theo $y$, và mức tách ra. Mỗi khi một thí nghiệm cho thấy một vạch biến thành hai, hãy hỏi cái gì đã mất tính đối xứng.

::: remark
**Một cặp không nhờ phép quay.** Trong hình vuông, $(1,7)$ và $(5,5)$ có cùng năng lượng, vì $1 + 49 = 25 + 25$. Không phép quay nào biến cái này thành cái kia. Một cặp như thế là do tình cờ của các con số. Trong phân tử thật, sự tình cờ không đứng vững, vì không cái hộp thật nào phẳng tuyệt đối. Cặp nào do đối xứng mà có thì còn mãi, chừng nào tính đối xứng còn.
:::

Hãy đếm lại xem bao nhiêu electron thì lấp vòng mà không để mức nào đầy một nửa: 2, rồi 6, rồi 10. Các chương sau của tập này cần những số ấy, và Chương 12 sẽ làm ra hoá học từ chúng.

::: check chk:box-ring
1. Một cái vòng và một cái hộp dài bằng nhau, mỗi cái chứa sáu electron. Ở cái nào bước nhảy nhỏ nhất lớn hơn, và lớn hơn bao nhiêu lần?
2. Vì sao trên vòng hàm sóng được phép nằm ngang, còn trong hộp thì không?
3. Hãy xếp thứ tự các mức của hình vuông cho đến 10 đơn vị, và ghi mỗi mức có bao nhiêu trạng thái.
4. Kéo hình vuông theo $x$ cho nó dài thêm 10 % ở hướng ấy. Mức $(1,1)$ ra sao, và mức $(2,2)$ ra sao?
:::
