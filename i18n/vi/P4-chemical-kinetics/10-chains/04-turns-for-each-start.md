---
title: Một dây chuyền dài bao nhiêu?
source: content/P4-chemical-kinetics/10-chains/04-turns-for-each-start.md
source_hash: be24fbec
translator: agent:vi-2026-12
reviewed_by: ""
---

Hai nguyên tử bromine ra đời khi một phân tử vỡ. Đến một lúc nào đó, hai nguyên tử gặp nhau và biến mất. Giữa hai lúc ấy bánh xe đã quay được bao nhiêu vòng?

::: definition def:whl-chain-length (Độ dài dây chuyền) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Độ dài dây chuyền** $N_\mathrm{c}$ là số vòng cho mỗi lần khởi đầu. Ở trạng thái dừng, nó là tỉ số của hai tốc độ:
$$ N_\mathrm{c} = \frac{\text{tốc độ của các vòng}}{\text{tốc độ của các lần khởi đầu}} = \frac{r}{r_\mathrm{i}}. $$ {#eq:whl-chain-length}
:::

Một lần khởi đầu cho hai hạt mang, nên mỗi hạt làm một nửa số vòng. Và ở trạng thái dừng, có bao nhiêu lần khởi đầu thì có bấy nhiêu lần kết thúc. Vậy bạn cũng có thể chia cho tốc độ của các lần kết thúc. @fig:whl-turns cho thấy ba độ dài.

::: figure fig:whl-turns {fig=p4-10-turns-for-each-start width=1}
Ba dây chuyền, mỗi dây chuyền có một lần khởi đầu. Dây chuyền thứ nhất quay 3 vòng và dây chuyền thứ hai 12 vòng. Phản ứng năm 1907 quay khoảng hai trăm vòng, và trang giấy không đủ chỗ cho chúng.
:::

## Hai trăm vòng trong bóng tối {#sec:whl-two-hundred}

Dây chuyền ở Leipzig dài bao nhiêu? Phần các vòng thì dễ. Lúc đầu của dãy thứ nhất, định luật cho $r$ = $\qty{3.9e-6}{mol/(L.s)}$. Với các lần kết thúc, bạn phải biết hai nguyên tử bromine gặp nhau rồi *ở lại* với nhau thường xuyên đến mức nào. Những phép đo về sau với ánh sáng đã cho một gợi ý: khoảng một phần nghìn số va chạm giữa các nguyên tử bromine kết thúc bằng một phân tử [@hinshelwood1929, trang 87]. Những cặp khác lại bay xa nhau, vì không có hạt thứ ba ở đó để lấy năng lượng.

::: estimate est:whl-two-hundred (Từ các va chạm đến một độ dài)
Các nguyên tử bromine ở 301 °C, có đường kính 0,37 nm, va chạm với nhau với hằng số $\qty{1.4e11}{L/(mol.s)}$. (Chương 7 chỉ cách tìm ra nó. Chúng tôi chọn đường kính theo cỡ của nguyên tử.) Cứ một nghìn va chạm thì một va chạm được tính, nên các lần kết thúc có tốc độ khoảng
$$ \qty{1.4e8}{} \times (\qty{1.5e-8}{})^2 / 2 \approx \qty{2e-8}{mol/(L.s)}. $$
Các vòng có tốc độ $3{,}9 \times 10^{-6}$. Vậy $N_\mathrm{c} \approx (3{,}9 \times 10^{-6})/(2 \times 10^{-8}) \approx 200$. Hãy đọc con số này là *vài trăm*. Một phần nghìn là một con số tròn, và đường kính của chúng tôi cũng thế.
:::

Hai trăm vòng, mỗi vòng bốn mili giây, cho hai nguyên tử: một nguyên tử bromine mang dây chuyền đi trong khoảng nửa giây. Rồi nó tìm được bạn của mình.

Nếu có lúc nào bạn tự hỏi vì sao rất ít nguyên tử lại làm được nhiều đến thế thì đây là câu trả lời. Trong rất nhiều phân tử bromine, chỉ một phân tử phải vỡ. *Phần việc còn lại do bánh xe làm, và bánh xe không tốn gì.*

## Ánh sáng khởi đầu nó {#sec:whl-light}

Bây giờ hãy đổi khởi đầu. Cho một cái đèn chiếu vào khí. Một phân tử bromine nuốt một gói ánh sáng, tức là một *photon*, thì rời thành hai nguyên tử, như trong @fig:whl-light. Nhiệt không phải làm việc này nữa. Vậy khí có thể nguội hơn, và các lần khởi đầu nghe theo tay bạn.

::: figure fig:whl-light {fig=p4-10-light-starts-it width=0.8}
Một gói ánh sáng mở một phân tử bromine. Hai nguyên tử bay xa nhau, và mỗi nguyên tử bắt đầu quay bánh xe.
:::

Phần còn lại của cơ chế thì sao? Không có gì xảy ra với nó. Một nguyên tử không nhớ mình đã ra đời thế nào. Vòng quay, phanh và kết thúc vẫn là những cái cũ. Chỉ có bản cân đối của các nguyên tử bromine là mới:
$$ 2I = 2k_\mathrm{e}[\mathrm{Br}]^2, \qquad\text{nên}\qquad [\mathrm{Br}] = \sqrt{\frac{I}{k_\mathrm{e}}}. $$ {#eq:whl-light-balance}
Ở đây $I$ là số mol ánh sáng mà một lít nuốt trong một giây, và $k_\mathrm{e}$ là hằng số của kết thúc.

::: law law:whl-square-root-of-light (Căn bậc hai của ánh sáng) {lean="none: một kết quả của trạng thái dừng, với các lần kết thúc theo cặp"}
Trong một dây chuyền do ánh sáng khởi đầu và kết thúc khi hai hạt mang gặp nhau, tốc độ tỉ lệ với căn bậc hai của ánh sáng, và độ dài dây chuyền tỉ lệ với một chia cho căn ấy:
$$ r \propto \sqrt{I}, \qquad N_\mathrm{c} = \frac{r}{I} \propto \frac{1}{\sqrt{I}}. $$ {#eq:whl-root-light}
:::

Đây là câu trả lời cho câu hỏi ở @sec:chains. Với ánh sáng gấp bốn, phản ứng nhanh **gấp đôi**. Nếu bạn đã viết "gấp bốn" thì nhiều người cũng viết như bạn, và lí do của bạn cũng tốt: ánh sáng gấp bốn quả thật cho số lần *khởi đầu* gấp bốn. Nhưng nó không cho số hạt mang gấp bốn. Vì sao không? Hãy đếm các đoạn thẳng trong @fig:whl-pairs.

::: figure fig:whl-pairs {fig=p4-10-ends-in-pairs width=1}
Cùng một cái hộp với 4 và với 8 hạt mang. Các đoạn thẳng là những cặp có thể gặp nhau. Bên trái có 6 và bên phải có 28, hơn bốn lần.
:::

Vì các lần kết thúc đến từ những cặp. Khi số hạt mang gấp đôi thì mỗi hạt gặp một hạt khác thường xuyên gấp đôi, và số hạt cũng gấp đôi. Vậy số lần kết thúc gấp bốn (với một đám đông; trong cái hộp nhỏ của @fig:whl-pairs thì còn hơn một chút). Khi số hạt mang gấp đôi, các lần kết thúc đã đuổi kịp số lần khởi đầu gấp bốn, và mức dừng ở đó. @fig:whl-root-light cho thấy tốc độ.

::: figure fig:whl-root-light {fig=p4-10-root-of-the-light width=0.8}
Tốc độ theo ánh sáng, cả hai tính theo số lần của giá trị ban đầu. Đường gạch: nó sẽ thế nào nếu mỗi lần khởi đầu cho cùng một số vòng.
:::

Vậy một cái đèn sáng lãng phí ánh sáng. Các dây chuyền của nó ngắn. Hãy vặn cái đèn trong @fig:whl-lamp và nhìn ba thanh: các lần khởi đầu chạy lên trước, các hạt mang đi theo với căn bậc hai, và độ dài dây chuyền co lại.

::: figure fig:whl-lamp {fig=p4-10-brighter-lamp width=1 interactive=brighter-lamp}
Ánh sáng, hạt mang và độ dài dây chuyền cho một cái đèn sáng gấp 1, 4 và 16 lần. Trên trang web, bạn tự vặn đèn. Kết thúc theo cặp.
:::

## Phép thử {#sec:whl-the-test}

Trong @sec:whl-proved ta đã đòi một phép thử, và đây là phép thử ấy. Nếu bánh xe đúng thì ánh sáng phải làm thay đổi nửa trên của định luật và để yên cái phanh. Bodenstein trở lại với phản ứng của mình cùng H. Lütkemeyer và một cái đèn, ở 160 đến 218 °C. Nhiệt độ ấy đủ nguội để phản ứng trong bóng tối gần như không đáng kể. Bài báo của họ ra năm 1924. Chúng tôi đọc về nó trong cuốn sách của Hinshelwood [@hinshelwood1929, trang 85 đến 88].

Tốc độ tỉ lệ với căn bậc hai của ánh sáng. Nó gấp khoảng ba trăm lần tốc độ của phản ứng trong bóng tối ở cùng nhiệt độ. Và ở dưới vạch phân số vẫn là cái tổng ấy, vẫn với bromide chia cho bromine.

*Một ý tưởng làm ra cho một bộ số đã cho biết hình dạng của một bộ số khác, trước khi có ai đo nó.* Như thế là hơn một sự khớp. Nó vẫn chưa phải là chứng minh, nhưng bây giờ nếu bánh xe sai thì mới là lạ.

::: example ex:whl-which-end-counts (Căn bậc hai nói gì về kết thúc)
Giả sử một dây chuyền kết thúc theo cách khác: một hạt mang bay đến thuỷ tinh và dính ở đó. Khi ấy một hạt mang làm nên một lần kết thúc, và bản cân đối là $2I = k_\mathrm{w}n$. Bây giờ $n = 2I/k_\mathrm{w}$, và ánh sáng gấp bốn cho tốc độ gấp bốn. *Bậc theo ánh sáng cho bạn biết dây chuyền kết thúc thế nào*: một phần hai cho những lần kết thúc theo cặp, một cho những lần kết thúc mà hạt mang tự tìm thấy một mình. Bạn vặn một cái đèn, và bạn biết được ai gặp ai.
:::

::: check chk:turns-for-each-start
1. Một dây chuyền có $\qty{8e-6}{mol/(L.s)}$ vòng và $\qty{2e-9}{mol/(L.s)}$ lần khởi đầu. Nó dài bao nhiêu? Mỗi hạt mang quay bao nhiêu vòng, nếu một lần khởi đầu cho hai hạt?
2. Bạn tắt đèn. Vì sao phản ứng không dừng ngay lúc ấy?
3. Ánh sáng bị chia cho 100. Tốc độ và độ dài dây chuyền thay đổi thế nào?
4. Hãy nhìn @fig:whl-check-light. Bạn cần bao nhiêu ánh sáng để có tốc độ gấp đôi, và đường nào có các lần kết thúc theo cặp?
:::

::: figure fig:whl-check-light {fig=p4-10-check-light width=0.8}
Dành cho câu hỏi 4 của phần tự kiểm tra. Hai dây chuyền tự đặt ra và tốc độ của chúng theo ánh sáng.
:::
