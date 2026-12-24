---
title: Điều mà một định luật không nói được
source: content/P4-chemical-kinetics/04-one-step-or-many/05-what-a-law-cannot-say.md
source_hash: e2ccff10
translator: agent:vi-2026-12
reviewed_by: ""
---

Trong nhiều năm, hydrogen và iodine là ví dụ mẫu mực về một phản ứng có một giai đoạn. Phương trình $\ce{H2 + I2 -> 2HI}$ có hai phân tử ở vế trái. Định luật đo được có bậc một cho mỗi chất. Chiều thuận và chiều nghịch khớp với nhau. Bạn còn đòi hỏi gì hơn nữa?

Bạn có thể hỏi xem có danh sách nào khác cho cùng một định luật không.

## Một định luật, hai câu chuyện {#sec:ste-two-stories}

Các phân tử iodine mở ra. Ở 700 K, tại mỗi lúc chỉ có một ít phân tử đang mở, nhưng chúng mở ra rồi đóng lại suốt. Giả sử $\ce{H2}$ không làm gì với $\ce{I2}$, mà phản ứng với hai *nguyên tử* iodine:
$$ \ce{I2 <=> 2I}, \qquad \ce{H2 + 2I -> 2HI}. $$

::: derivation der:ste-atoms-same-law (Các nguyên tử cho cùng một định luật) {lean="none: lại là lập luận của der:fas-fast-equilibrium"}
Giả sử iodine mở ra và đóng lại nhanh hơn giai đoạn thứ hai rất nhiều. Khi đó nó luôn ở trạng thái cân bằng của nó, với $K_\mathrm{d} = [\ce{I}]^2/[\ce{I2}]$. Giai đoạn thứ hai có tốc độ
$$ r = k_3\,[\ce{H2}]\,[\ce{I}]^2 = k_3 K_\mathrm{d}\,[\ce{H2}]\,[\ce{I2}]. $$ {#eq:ste-atoms-same-law}
Các nguyên tử đã biến mất khỏi công thức. Cái còn lại là định luật của một giai đoạn duy nhất, với $k_3 K_\mathrm{d}$ ở chỗ của $k_1$.
:::

::: figure fig:ste-two-stories {fig=p4-04-one-law-two-stories width=1}
Hai danh sách cho một phương trình. Bên trái, các phân tử gặp nhau. Bên phải, iodine mở ra trước, rồi hydrogen gặp hai nguyên tử. Dưới cả hai là cùng một định luật tốc độ.
:::

Giai đoạn thứ hai cần ba hạt. Nếu bạn không thích thế, hãy để $\ce{H2}$ và một I làm thành một cặp lỏng lẻo trước, rồi I thứ hai đến sau. Định luật vẫn như cũ. Vậy có ít nhất ba danh sách, và mọi bình của Bodenstein đều khớp với cả ba. Ông có nạp thêm một nghìn bình nữa cũng thế. Áp suất và các lượng không giúp được gì, vì trong bóng tối $[\ce{I}]^2$ bị buộc vào $[\ce{I2}]$.

Các năng lượng có giúp được không? Hãy thử xem.

::: example ex:ste-hot-atoms (Các nguyên tử có khớp với các hằng số của năm 1899 không?)
Từ những thí nghiệm khác, người ta biết hằng số của giai đoạn $\ce{H2 + 2I -> 2HI}$: $k_3 = 6{,}66 \times 10^7\,\mathrm{e}^{-5310/RT}$ tính bằng L²/(mol² s), với 5310 cal/mol trong số mũ [@sullivan1967]. Đó là 22,2 kJ/mol. Theo các bảng, tách $\ce{I2}$ cần 151 kJ/mol ở 25 °C và 153 ở gần 700 K [@wagman1968]. Danh sách có các nguyên tử nói gì về độ lớn của hằng số, và về độ dốc của nó?

*Độ lớn.* Ở 700 K, $k_3 = 1{,}46 \times 10^6$ L²/(mol² s). Các bảng cho $K_\mathrm{d} = 1{,}94 \times 10^{-8}$ mol/L. Tích là 0,0284 L/(mol s). Hằng số của Bodenstein cho phương trình đã viết là 0,0321 (@ex:ste-iodide-forward-back). Các nguyên tử cho kết quả thấp hơn 12 phần trăm.

*Độ dốc.* Khi tính theo nồng độ, việc tách được tính là $153{,}0 - 5{,}5 = 147{,}5$ kJ/mol, vì trong đó không có nhiệt của chất khí nở ra, $RT$. Cộng thêm 22,2 thì độ dốc của $k_3K_\mathrm{d}$ phải là 169,7 kJ/mol. Các hằng số của năm 1899 cho $165{,}5 \pm 2{,}2$. Hiệu số bằng khoảng hai lần độ không đảm bảo đo.

Vậy danh sách có các nguyên tử đi qua được, gần như thế. Nói nhiều hơn sẽ là sai lầm. Chúng tôi chỉ đọc phần tóm tắt của bài báo năm 1967, và nó không nói tốc độ đếm số lượt của phương trình hay đếm HI. Đó là một thừa số hai. Danh sách có một giai đoạn cũng đi qua được, vì chưa ai cho ta biết độ dốc của nó phải là bao nhiêu.
:::

Một phép thử mà cả hai câu chuyện đều vượt qua thì không phải là phép thử để chọn giữa hai câu chuyện.

## Một ngọn đèn hỏi đúng câu hỏi {#sec:ste-lamp}

Hai danh sách khác nhau ở một chỗ. Trong danh sách thứ nhất, các nguyên tử không làm gì. Trong danh sách thứ hai, chúng làm tất cả. Vậy hãy thay đổi số nguyên tử và để nguyên $\ce{I2}$.

Trong bóng tối, bạn không làm được. Với ánh sáng thì được. John Sullivan chiếu ánh sáng vào một hỗn hợp ấm của hydrogen và iodine ở 418, 481 và 520 K, những nhiệt độ mà trong bóng tối phản ứng rất chậm. Ánh sáng mở các phân tử iodine, và số nguyên tử nhiều hơn hẳn mức mà cân bằng cho phép. Hỗn hợp tạo ra HI. Hằng số cho hydrogen và hai nguyên tử iodine nằm trên cùng một đường thẳng với các hằng số từ những hỗn hợp nóng và tối, giữa 633 và 738 K. Phần tóm tắt của ông nói dứt khoát rằng phản ứng lưỡng phân tử $\ce{H2 + I2 -> 2HI}$ "không xảy ra" [@sullivan1967].

::: figure fig:ste-light-tells {fig=p4-04-light-tells width=1}
Ý tưởng của phép thử. Khi có đèn, số nguyên tử iodine tăng lên, còn $\ce{I2}$ gần như giữ nguyên. Nếu các phân tử gặp nhau thì tốc độ giữ nguyên. Nếu các nguyên tử làm việc ấy thì tốc độ tăng theo bình phương số lượng của chúng. Hình vẽ để nói ý tưởng, không từ số liệu.
:::

Vụ này đã xong chưa? Vài năm liền, có vẻ như đã xong. Năm 1974, James Anderson tính xem các nguyên tử chuyển động thế nào. Ông đặt một dấu chấm hỏi trong tựa bài, sau từ "lưỡng phân tử", và viết rằng có thể các sách giáo khoa cũ đã đúng: những cặp iodine phản ứng được có thể ở hơi dưới mức năng lượng mà chúng tách nhau, hoặc hơi trên mức ấy [@anderson1974]. Năm 1994, với một phép tính tốt hơn, ông tìm thấy một con đường mở cho cả hai, cho iodine còn liên kết và cho iodine đã tự do [@anderson1994]. Chúng tôi đọc phần tóm tắt của các bài báo này, không đọc toàn văn.

Hãy nghĩ xem điều đó có nghĩa gì. Một $\ce{I2}$ có gần đủ năng lượng để mở ra, và hai nguyên tử iodine ở gần nhau, thì gần như là một. Câu hỏi "phân tử hay nguyên tử?" ở đây có thể không có câu trả lời rành mạch. Định luật của năm 1899 thậm chí không hỏi được câu ấy.

## Điều mà một định luật làm được {#sec:ste-what-a-law-can-do}

Một định luật tốc độ là một cái rây. Nó giữ lại mọi danh sách cho một định luật khác. Tất cả những danh sách còn lại lọt qua, danh sách đúng và nhiều danh sách sai.

::: figure fig:ste-laws-kill {fig=p4-04-laws-kill width=1}
Ba cái rây, cái nọ dưới cái kia. Tổng giữ lại những danh sách cộng không đúng. Định luật đo được giữ lại những danh sách có định luật khác. Một chất nấp bên trong mà bạn tìm nhưng không thấy thì giữ lại thêm một danh sách nữa. Cái còn lại thì còn sống, chứ chưa chắc chắn.
:::

Bạn dùng cái rây ấy thế nào? Với mỗi danh sách, hãy tìm ra định luật rồi so sánh. Danh sách có giai đoạn đầu chậm thì dễ: tốc độ là tốc độ của giai đoạn ấy, dù sau đó có gì. Danh sách có một cân bằng nhanh ở phía trước thì cho một tích như trong @eq:ste-atoms-same-law. Chương 6 có cách chung. Sau đó, hãy hỏi mỗi danh sách còn lại nói gì về một điều khác: một nhiệt độ khác, nhiều sản phẩm hơn lúc đầu, một ngọn đèn, một chất nấp bên trong. Hãy làm thí nghiệm mà ở đó các danh sách cãi nhau.

::: pitfall pit:ste-agrees (Phù hợp với, chứ không phải chứng minh)
Thỉnh thoảng các bài báo và sách viết "động hoá học chứng minh cơ chế này". Hãy đọc nó thành "định luật tốc độ phù hợp với cơ chế này". Rồi hỏi ngay nó còn phù hợp với những cơ chế nào khác, và người ta đã làm gì để phân biệt chúng.
:::

::: check chk:what-a-law-cannot-say
1. Định luật đo được của $\ce{A + B -> P}$ là $r = k\,[\mathrm{A}]^2$. Trong ba danh sách ở @fig:ste-check-dead, những danh sách nào bị loại?
2. Trong bóng tối, ở 700 K, người ta làm cho $\ce{I2}$ đậm đặc gấp bốn lần. Số nguyên tử iodine thay đổi theo thừa số nào? Tốc độ của $\ce{H2 + 2I -> 2HI}$ thay đổi theo thừa số nào?
3. Vì sao thêm nhiều bình trong bóng tối cũng không giúp được gì?
4. Dưới ngọn đèn, bạn sẽ thấy gì nếu phản ứng chỉ đi qua $\ce{H2 + I2}$ trong một giai đoạn?
:::

::: figure fig:ste-check-dead {fig=p4-04-check-which-one-is-dead width=1}
Cho câu hỏi 1 của phần kiểm tra. Ba danh sách, và một định luật đo được.
:::

Giờ bạn đã thấy trọn bộ dụng cụ: khung, tổng, bảng, cân bằng, và một cái rây có lỗ to. Hai mục tới dành cho đôi tay của bạn. Trước hết bạn chơi một cơ chế với những mẩu giấy, rồi bạn mở cuốn sổ của năm 1899.
