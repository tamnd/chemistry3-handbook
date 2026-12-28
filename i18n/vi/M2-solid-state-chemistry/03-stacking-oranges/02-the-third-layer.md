---
title: Lớp thứ ba
source: content/M2-solid-state-chemistry/03-stacking-oranges/02-the-third-layer.md
source_hash: 6d8f46b5
translator: agent:vi-2026-12
reviewed_by: ""
---

Một lớp bóng là lớp khít khi mỗi quả bóng có sáu hàng xóm. Đặt lớp thứ hai lên nó thế nào, rồi đến lớp thứ ba?

## Hai loại chỗ trũng {#sec:ccp-hollows}

Hãy nhìn một lớp khít từ trên xuống. Gọi chỗ của các quả bóng là A. Giữa ba quả bóng nào cũng có một chỗ trũng. Hãy đếm: số chỗ trũng gấp đôi số quả bóng. Bây giờ thử đặt một lớp thứ hai. Quả bóng tự lăn vào một chỗ trũng. Nhưng hai chỗ trũng cạnh nhau thì quá gần, không đủ chỗ cho hai quả bóng nằm cạnh nhau (@fig:ccp-places-b-and-c). Vậy lớp thứ hai chỉ dùng được *cứ cách một* chỗ trũng.

::: figure fig:ccp-places-b-and-c {fig=m2-03-places-b-and-c width=1}
Một lớp khít A nhìn từ trên xuống, với hai loại chỗ trũng. Một lớp có thể lấp mọi chỗ trũng B hoặc mọi chỗ trũng C. Một quả bóng ở B và một quả khác ở C ngay bên cạnh thì sẽ lấn vào nhau.
:::

Như thế có hai họ. Hãy gọi chúng là B và C. Lớp thứ hai nằm trên B hoặc trên C. Trên họ nào thì có quan trọng không? Chưa. Hãy đi quanh bàn một phần sáu vòng: những chỗ trũng bạn gọi là B bây giờ là những chỗ mà người bên cạnh gọi là C. Hai lớp thì vẫn là hai lớp.

Ba chỗ trong mặt phẳng, A, B và C: mỗi chỗ là một lớp khít, và lớp này là lớp kia bị đẩy đi một bước ngắn. Phần còn lại của chương chỉ cần có thế.

## Chỗ phải chọn {#sec:ccp-third-layer}

Bây giờ đến lớp thứ ba. Lớp thứ hai nằm trên B. Nó cũng có chỗ trũng, cũng hai loại. Nhìn từ trên xuống thì chúng ở đâu? Một loại nằm trên các quả bóng của lớp thứ nhất, trên A. Loại kia nằm trên những chỗ trũng còn bỏ trống của lớp thứ nhất, trên C.

Phần lớn người ta chỉ thấy một chỗ ở đây, vì họ nhìn lớp trên cùng, mà lớp ấy ở đâu cũng như nhau. Với quả bóng bạn đang đặt thì đúng là như nhau. Với lớp *thứ nhất* thì không (@fig:ccp-third-layer-has-a-choice).

::: figure fig:ccp-third-layer-has-a-choice {fig=m2-03-third-layer-has-a-choice width=1 interactive=third-layer-has-a-choice}
Lớp thứ ba phải chọn. Nó nằm ngay trên lớp thứ nhất, và chồng đọc là A B A. Hoặc nó nằm trên những chỗ trũng còn trống, và chồng đọc là A B C.
:::

Hãy tiếp tục theo cả hai cách:

- **Hai chữ cái.** Lớp thứ ba lặp lại lớp thứ nhất, A B A B, và cứ thế. Sau hai lớp thì mọi thứ lại như cũ. Chồng này gọi là *xếp chặt lục phương*, viết tắt là hcp.
- **Ba chữ cái.** Lớp thứ tư lặp lại lớp thứ nhất, A B C A B C, và cứ thế. Chồng này gọi là *xếp chặt lập phương*, viết tắt là ccp. Vì sao lại "lập phương"? Chưa thấy khối lập phương nào cả. @sec:ccp-cube-in-stack sẽ tìm ra nó.

Và không có gì buộc bạn phải đều đặn. A B A C, A B C B, hay một hàng do tung đồng xu mà có: cách nào cũng được. Chỉ có một quy tắc, *không lớp nào nằm trên một lớp cùng chữ cái*. Hai chữ giống nhau đứng liền nhau sẽ đặt bóng chồng lên bóng, như trong khối lập phương đơn giản.

::: definition def:ccp-close-packing (Sự xếp chặt) {lean="none: định nghĩa của một từ"}
**Sự xếp chặt** là một chồng gồm các lớp khít của những quả bóng bằng nhau, trong đó mỗi lớp nằm vào các chỗ trũng của lớp bên dưới. [[close-packing|Sự xếp chặt]]
:::

::: definition def:ccp-stacking (Thứ tự xếp lớp) {lean="none: định nghĩa của một từ"}
**Thứ tự xếp lớp** của một sự xếp chặt là hàng chữ cái A, B, C gọi tên chỗ của từng lớp, từ dưới lên trên. Hai chữ đứng cạnh nhau trong hàng không bao giờ giống nhau. [[stacking-sequence|Thứ tự xếp lớp]]
:::

::: figure fig:ccp-letters-of-a-stack {fig=m2-03-letters-of-a-stack width=1}
Ba chồng nhìn từ bên cạnh, dọc theo một hàng bóng. Các chữ cái đi lên cùng các lớp. A B nghiêng sang một bên rồi nghiêng trở lại, A B C cứ nghiêng mãi, còn A B A C lần lượt làm cả hai.
:::

Hình nhìn từ bên cạnh là hình bạn nên tập vẽ (@fig:ccp-letters-of-a-stack). Hãy nhìn dọc theo một hàng bóng. Ba chỗ thành ba cột. Chồng loại A B là một đường ngoằn ngoèo. Trong A B C, các quả bóng cứ đi mãi về bên phải.

## Mọi chồng đều chặt như nhau {#sec:ccp-equally-dense}

Trong các chồng ấy, có chồng nào đầy hơn chồng khác không?

Hãy nghĩ đến mặt sàn. Trong một lớp khít, quả bóng nào cũng chiếm cùng một diện tích, là hình thoi của @fig:ccp-square-and-hexagon. Hãy nghĩ đến chiều cao. Một quả bóng ở chỗ trũng đứng trên ba quả bóng. Bốn quả ấy làm thành một hình tứ diện cạnh $d$, và chiều cao của nó là
$$ h = \sqrt{\tfrac23}\;d = \qty{0.816}{}\,d . $$ {#eq:ccp-layer-height}
Nó không hỏi chỗ trũng ấy là B hay C. Vậy lớp nào cũng thêm vào cùng một chiều cao với cùng một số quả bóng, và chồng được lấp như nhau dù các chữ cái của nó là gì.

Vì sao chiều cao là $\sqrt{2/3}\,d$? Đỉnh của hình tứ diện đứng trên điểm giữa của tam giác bên dưới, và điểm giữa ấy cách mỗi đỉnh tam giác $d/\sqrt3$. Vậy $h^2 = d^2 - d^2/3 = \frac23 d^2$.

Thế là có ngay phần được lấp mà không cần khối lập phương nào. Một quả bóng chiếm diện tích $\frac{\sqrt3}{2}d^2$ và chiều cao $h$, nên nó chiếm thể tích $d^3/\sqrt2$. Thể tích của chính nó là $\frac{\pi}{6}d^3$. Chia hai số cho nhau, bạn được $\pi\sqrt2/6 = 0{,}740$. Mục sau tìm ra vẫn con số ấy theo một đường khác.

::: remark rem:ccp-as-many-as-you-like (Không chỉ có hai đống tốt nhất)
Vậy không phải có một đống tốt nhất. Có bao nhiêu hàng chữ cái thì có bấy nhiêu đống tốt nhất, và số ấy không có giới hạn. Khi một cuốn sách nói "hai cách xếp chặt", nó nói đến hai chồng lặp lại sau hai lớp và sau ba lớp. Đó là hai chồng ngắn nhất và hay gặp nhất, chỉ thế thôi.
:::

## Mười hai hàng xóm, theo hai cách {#sec:ccp-twelve}

Nếu các chồng chặt như nhau thì một quả bóng có biết mình nằm trong chồng nào không?

Hãy đếm hàng xóm của nó. Sáu quả nằm trong lớp của nó, ba quả ở dưới và ba quả ở trên. Vậy chồng nào cũng có mười hai. Bây giờ hãy nhìn từ trên xuống ba quả ở dưới và ba quả ở trên. Trong A B A, hai lớp ở hai phía của B có cùng chữ cái. Tam giác trên nằm đúng trên tam giác dưới. Trong A B C, hai chữ khác nhau, và tam giác trên xoay đi 60° (@fig:ccp-twelve-neighbours-twice).

::: figure fig:ccp-twelve-neighbours-twice {fig=m2-03-twelve-neighbours-twice width=1}
Mười hai quả bóng quanh một quả, trong cả hai chồng. Dưới mỗi hình là hình nhìn từ trên xuống: tam giác ở trên quả bóng và tam giác ở dưới nó. Bên trái, chúng nằm chồng lên nhau, bên phải, chúng quay ngược nhau.
:::

Vậy quả bóng biết được. Số hàng xóm như nhau, khoảng cách của chúng như nhau. Chỉ có hướng của ba quả là khác. Nếu các quả bóng chỉ là bóng cứng thì không lực nào để ý đến chuyện ấy. Nguyên tử thật có để ý một chút, và @sec:ccp-almost-equal cho biết một chút là bao nhiêu.

::: figure fig:ccp-check-write-the-letters {fig=m2-03-check-write-the-letters width=1}
Ba chồng nhìn từ bên cạnh. Ở chồng nào lớp dưới cùng cũng là A.
:::

::: check chk:the-third-layer
1. Viết các chữ cái của ba chồng trong @fig:ccp-check-write-the-letters. Chồng nào là hcp, và chồng nào là ccp?
2. Một chồng bắt đầu bằng A B. Có bao nhiêu cách đặt *ba* lớp tiếp theo?
3. Bạn ngồi cạnh nói: "Trong A B A, lớp thứ ba nằm trên lớp thứ nhất, nên nó thấp hơn so với trong A B C." Sai ở đâu?
:::
