---
title: Bánh xe
source: content/P4-chemical-kinetics/10-chains/02-the-wheel.md
source_hash: 1bd797ff
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy nghĩ đến một nguyên tử bromine trong khí nóng. Nó là một gốc tự do: một electron của nó không có bạn. Nó gặp một phân tử hydrogen và kéo ra một trong hai nguyên tử:
$$ \ce{Br + H2 -> HBr + H}. $$
Bây giờ có một phân tử sản phẩm. Nhưng một số lẻ electron thì không xếp được thành từng cặp, nên phải có ai đó thừa ra, và ở đây đó là một nguyên tử hydrogen. Nó sẽ làm gì? Nó gặp một phân tử bromine:
$$ \ce{H + Br2 -> HBr + Br}. $$
Phân tử sản phẩm thứ hai. Và cái gì thừa ra? *Một nguyên tử bromine.* Ta lại đứng ở chỗ đã bắt đầu, và @fig:whl-turn có cả vòng ấy.

::: figure fig:whl-turn {fig=p4-10-turn-of-the-wheel width=1}
Một vòng của bánh xe. Một phân tử hydrogen và một phân tử bromine đi vào. Hai phân tử hydrogen bromide đi ra. Nguyên tử bromine ở trên cùng có mặt ở đó cả trước và sau vòng ấy.
:::

Toàn bộ ý tưởng là thế. Jens Anton Christiansen ở Copenhagen đã in nó vào tháng Chín năm 1919 [@christiansen1919]. Karl Herzfeld và Michael Polanyi cũng tìm ra nó, gần như cùng lúc [@hinshelwood1929, trang 84]. O1 có cũng cái bánh xe ấy cho ánh sáng và methane (@fig:rad-wheel). Ở đó bạn hỏi cái gì đi ra. Ở đây bạn hỏi *nhanh chừng nào*, và để trả lời thì bạn phải tính đến mọi giai đoạn, kể cả những giai đoạn không tạo nên một vòng.

## Khởi đầu, vòng quay, kết thúc và phanh {#sec:whl-names}

@fig:whl-steps có danh sách đầy đủ. Có năm giai đoạn trong bốn nhóm.

::: figure fig:whl-steps {fig=p4-10-start-turn-end width=1}
Năm giai đoạn. M là một phân tử bất kì bay ngang qua: nó cho năng lượng để mở một phân tử bromine, và nó lấy năng lượng đi khi hai nguyên tử ghép lại. Hãy đếm các nguyên tử có electron đơn lẻ ở hai bên mỗi mũi tên.
:::

- *Khởi đầu.* Một phân tử bromine bị va mạnh và rời thành hai nguyên tử. Hằng số của nó là $k_1$.
- *Vòng quay*, gồm hai giai đoạn, với $k_2$ và $k_3$.
- *Phanh.* Một nguyên tử hydrogen gặp một phân tử *sản phẩm* và lại lấy bromine ra khỏi nó: $\ce{H + HBr -> H2 + Br}$. Đây là giai đoạn 2 đi theo chiều nghịch, nên ta gọi hằng số của nó là $k_{-2}$.
- *Kết thúc.* Hai nguyên tử bromine gặp nhau và ở lại với nhau, trong khi một hạt thứ ba lấy năng lượng đi. Đây là khởi đầu đi theo chiều nghịch, với $k_{-1}$.

Hạt đưa dây chuyền từ giai đoạn này sang giai đoạn sau được gọi là *hạt mang*. Ở đây có hai loại, nguyên tử bromine và nguyên tử hydrogen. Quy tắc đặt tên rất dễ, và bạn không cần học thuộc. **Hãy đếm hạt mang.** Ở khởi đầu, số hạt mang tăng. Ở vòng quay, nó giữ nguyên. Ở kết thúc, nó giảm.

Còn ở phanh thì sao? Một hạt mang đi vào, một nguyên tử hydrogen, và một hạt mang đi ra, một nguyên tử bromine. *Số hạt mang giữ nguyên.* Phanh không làm dây chuyền dừng hẳn. Nó quay bánh xe ngược lại nửa vòng, như trong @fig:whl-back. Một hydrogen bromide lại mất, và một phân tử hydrogen trở về. Công của giai đoạn trước thành vô ích.

::: figure fig:whl-back {fig=p4-10-way-back-of-the-wheel width=1}
Nguyên tử hydrogen có một ngã rẽ. Nếu nó gặp bromine thì bánh xe đi tiếp. Nếu nó gặp hydrogen bromide thì bánh xe quay về chỗ cũ. Ngã rẽ này là cái phanh của năm 1907.
:::

Đây là câu trả lời cho trang đầu. Sản phẩm có tham gia, nhưng không tham gia trong phương trình. Nó đứng trên đường đi của nguyên tử hydrogen và bắt lấy nguyên tử ấy.

## Nhiều vòng {#sec:whl-many}

Người nào lần đầu thấy năm giai đoạn này thì đọc chúng như một danh sách: trước hết giai đoạn 1, rồi 2, rồi 3, và đến cuối thì phản ứng xong. Nhưng một danh sách chỉ chạy một lần. Khi ấy mỗi lần khởi đầu sẽ cho hai phân tử hydrogen bromide, và chỉ có thế. Hãy quay bánh xe trong @fig:whl-run và đếm.

::: figure fig:whl-run {fig=p4-10-run-the-chain width=1 interactive=run-the-chain}
Một cái hộp sau 0, 1 và 4 vòng. Mỗi vòng, số phân tử hydrogen và số phân tử bromine đều giảm một, còn hydrogen bromide tăng hai. Nguyên tử bromine duy nhất vẫn còn đó. Trên trang web, bạn tự quay bánh xe.
:::

Sau bốn vòng có tám phân tử sản phẩm từ một nguyên tử, và nguyên tử ấy sẵn sàng cho vòng tiếp theo. Nó quay được bao nhiêu vòng là một câu hỏi về các con số, và @sec:turns-for-each-start trả lời câu ấy cho năm 1907: khoảng hai trăm vòng cho mỗi lần khởi đầu.

## Sổ thu chi của một vòng {#sec:whl-account}

Mỗi giai đoạn có xảy ra được không? Một giai đoạn phải leo dốc thì tốn thời gian. Hãy lấy năng lượng cần để tạo ra mỗi hạt từ các đơn chất. Các bảng cho 111,87 kJ/mol với một nguyên tử bromine, 218,00 với một nguyên tử hydrogen, 30,91 với khí bromine và −36,29 với hydrogen bromide [@cox1989]. @fig:whl-account có các độ cao ấy.

::: figure fig:whl-account {fig=p4-10-account-of-one-turn width=0.8}
Các độ cao của một vòng, tính bằng kJ/mol. Giai đoạn đầu leo lên 70. Giai đoạn sau rơi xuống 173. Đỉnh của hai ngọn đồi nhỏ được vẽ tay; chỉ có các mức là lấy từ bảng.
:::

Giai đoạn đầu, $\ce{Br + H2 -> HBr + H}$, làm năng lượng thay đổi $-36{,}29 + 218{,}00 - 111{,}87 - 0 = +69{,}8$ kJ/mol. Nó leo lên. Rất ít cuộc gặp có chừng ấy năng lượng, nên một nguyên tử bromine phải đợi. Giai đoạn sau, $\ce{H + Br2 -> HBr + Br}$, làm nó thay đổi $-36{,}29 + 111{,}87 - 218{,}00 - 30{,}91 = -173{,}3$ kJ/mol. Nó rơi xuống một vách đá. Nguyên tử hydrogen chẳng có lí do gì để đợi.

Cả vòng cho $69{,}8 - 173{,}3 = -103{,}5$ kJ/mol, và đó cũng là con số của phương trình phản ứng, khi không có nguyên tử nào. Bánh xe không thể được nhiều hơn thế, vì nguyên tử đi vào cũng đi ra.

Sổ thu chi còn giải thích một điều khác. Phản ứng tạo ra nguyên tử hydrogen một cách chậm chạp và dùng chúng ngay tức khắc. Vậy lúc nào cũng có ít nguyên tử hydrogen hơn nguyên tử bromine rất nhiều. @fig:whl-which-end cho thấy ít đến mức nào.

::: figure fig:whl-which-end {fig=p4-10-why-not-the-other-end width=0.8}
Những gì có trong khí ở 301 °C vào lúc đầu của dãy thứ nhất. Một nấc trên trục là một triệu lần. Tính trong @sec:the-steady-state-solves-it từ định luật năm 1907 và nhiệt của các bảng.
:::

Ứng với mỗi nguyên tử hydrogen có hơn bốn triệu nguyên tử bromine. Bây giờ hãy hỏi ai có thể kết thúc dây chuyền. Hai nguyên tử phải gặp nhau. Nếu mọi cặp đều tốt như nhau thì một cặp bromine với hydrogen sẽ hiếm hơn bốn triệu lần so với một cặp hai nguyên tử bromine. Một cặp hai nguyên tử hydrogen thì gần như không bao giờ xảy ra. Vậy kết thúc trong danh sách của ta là kết thúc duy nhất đáng kể.

Còn giai đoạn kia của vòng quay, nếu đi theo chiều nghịch thì sao? Phản ứng $\ce{HBr + Br -> H + Br2}$ sẽ phải leo lên vách đá 173 kJ/mol, nên ta bỏ nó đi. Đó là nghệ thuật của một cơ chế. Bạn không viết ra mọi giai đoạn mà bạn nghĩ được. Bạn viết ra những giai đoạn đáng kể, và bạn nói vì sao bạn bỏ những giai đoạn khác.

::: check chk:the-wheel
1. Hãy gọi tên từng giai đoạn trong bốn giai đoạn ở @fig:whl-check-name: khởi đầu, vòng quay, kết thúc hay phanh.
2. Hãy cộng hai giai đoạn của vòng quay. Những hạt nào có ở cả hai vế và triệt tiêu? Còn lại gì?
3. Một người bạn nói: "Cái phanh giết chết dây chuyền." Câu này sai ở đâu?
4. Vì sao thêm bromine thì phanh lỏng ra?
:::

::: figure fig:whl-check-name {fig=p4-10-check-name-the-step width=1}
Dành cho câu hỏi 1 của phần tự kiểm tra. Bốn giai đoạn của một dây chuyền tự đặt ra, trong đó các nguyên tử X và các gốc R là hạt mang. Sản phẩm là RX.
:::
