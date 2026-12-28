---
title: Một bước cứ lặp lại
source: content/F7-symmetry-and-group-theory-in-chemistry/13-crystals/01-a-step-that-repeats.md
source_hash: 05272c32
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy nhìn một bức tường gạch, một tờ giấy gói quà, sàn gạch trong phòng tắm. Có cái gì đó trở lại, hết lần này đến lần khác. Cái gì trở lại, và trở lại theo quy tắc nào? Đó là hai câu hỏi khác nhau, và phần lớn chỗ rắc rối trong chương này sinh ra khi ta lẫn chúng với nhau.

## Hãy nhìn một bức tường {#sec:wlp-look}

::: figure fig:wlp-walls {fig=f7-13-walls-and-floors width=1}
Tám hình mẫu mà bạn có thể gặp trong một lần dạo phố. Hình nào cũng còn kéo dài ra ngoài khung.
:::

Hãy chọn một viên gạch trong hình thứ nhất của @fig:wlp-walls. Bây giờ tìm một viên thứ hai nằm trong tường *theo đúng cách ấy*: cùng những láng giềng, ở cùng những hướng, cùng những khoảng cách. Vẽ một mũi tên từ viên thứ nhất đến viên thứ hai. Mũi tên này là một [bước]{.idx} của hình mẫu. Đẩy cả bức tường đi theo nó, và viên gạch nào cũng rơi đúng vào chỗ một viên gạch. Đứng trước một bức tường dài vô tận, không ai nhận ra bạn vừa làm gì.

Vậy một bước là một phép, theo nghĩa của Chương 1 (@def:kal-move). Nhưng đây là một loại phép mới. Phép quay giữ yên một điểm, phép gương giữ yên một đường. Bước thì không giữ yên gì cả. Điểm nào cũng đi sang chỗ khác. Không phân tử nào có phép như thế, vì phân tử có chỗ kết thúc. Đẩy nó đi là nó ra khỏi đường viền của chính nó.

Bức tường thật cũng có chỗ kết thúc, và tinh thể cũng vậy. Khi nói "bức tường trùng lên chính nó", chúng tôi nói về hình mẫu kéo dài mãi mãi. Với tinh thể, đó là một lời nói dối nhỏ. Trong một hạt muối cỡ nửa milimét, hình mẫu lặp lại khoảng một triệu lần dọc theo mỗi cạnh, và các nguyên tử gần bề mặt thì rất ít so với những nguyên tử bên trong.

Có phải mũi tên nào nối hai vật giống nhau cũng là một bước không? Không, và chính ở đây mắt ta nhầm. Sau khi đẩy, cả hình mẫu phải khớp, và khi đẩy thì không được quay nó. Trong một tổ ong, góc nào trông cũng như góc bên cạnh, vậy mà mũi tên từ một góc đến góc kế tiếp không phải là một bước. Hãy thử với một bản sao trên giấy mỏng, hoặc trong @fig:wlp-find-step.

::: figure fig:wlp-find-step {fig=f7-13-find-the-step width=1 interactive=find-the-step}
Một lưới hình sáu cạnh, như trong tổ ong, và một bản sao màu xanh dương của nó. Hãy trượt bản sao cho đến khi tất cả đều khớp. Mũi tên từ một góc đến góc láng giềng không làm được điều đó.
:::

## Hai bước làm ra mọi bước khác {#sec:wlp-two-steps}

Nếu một bước khớp thì bước dài gấp đôi cũng khớp, và bước lùi cũng thế. Nếu hai bước theo hai hướng khác nhau đều khớp thì đi bước này rồi đi bước kia cũng khớp. Vậy từ hai bước, bạn có vô số bước:
$$ m\,\mathbf a + n\,\mathbf b, \qquad m, n \text{ là số nguyên, kể cả số âm.} $$ {#eq:wlp-steps}

::: definition def:wlp-lattice (Mạng của một hình mẫu) {lean="none: một định nghĩa"}
Hãy lấy mọi bước đưa một hình mẫu phẳng vô tận về trùng với chính nó, và cho tất cả bắt đầu từ một điểm. Những điểm nơi chúng kết thúc là **mạng phẳng** của hình mẫu. Ta đòi hỏi hai điều: có bước theo ít nhất hai hướng, và không bước nào ngắn hơn một độ dài nhỏ nhất nào đó.
:::

::: figure fig:wlp-two-steps {fig=f7-13-two-steps-make-all width=1 interactive=two-steps-make-all}
Mọi điểm mà bạn đến được với hai bước đã chọn. Hai cặp đầu đến được từng điểm của mạng. Cặp thứ ba bỏ sót một nửa.
:::

Hãy chơi với ba cặp trong @fig:wlp-two-steps. Cặp một và cặp hai đến được mọi điểm. Cặp ba thì không. Vậy phải chọn hai bước thế nào để chắc chắn chúng làm ra mọi bước khác? Đây là một cách làm không bao giờ hỏng.

1. Lấy một bước ngắn nhất. Gọi nó là $\mathbf a$.
2. Trong mọi bước không nằm dọc theo $\mathbf a$, lấy một bước ngắn nhất. Gọi nó là $\mathbf b$.

Vì sao không điểm nào của mạng bị bỏ sót? Giả sử có một điểm như thế. Nó nằm trong một ô nào đó của cái lưới do $\mathbf a$ và $\mathbf b$ làm ra. Từ nó, hãy đi lùi bằng những bước nguyên đến chỗ gần nhất: phần còn lại là một bước $x\,\mathbf a + y\,\mathbf b$, với $x$ và $y$ nằm giữa $-\tfrac12$ và $\tfrac12$. Bước ấy ngắn. Nếu $y = 0$, nó dài nhất cũng chỉ bằng nửa $\mathbf a$, mà $\mathbf a$ đã là bước ngắn nhất trong tất cả. Nếu $y$ khác 0, nó ngắn hơn $\tfrac12 a + \tfrac12 b$ hoặc dài nhất là $\tfrac12 b$, và cả hai trường hợp đều ngắn hơn $\mathbf b$, dù nó không nằm dọc theo $\mathbf a$. Theo cách chọn ở dòng 2 thì không thể như vậy. Thế là không còn lại gì. Điểm nào cũng đến được.

Cách nghĩ này, "lấy cái ngắn nhất, rồi tìm ra một cái còn ngắn hơn", sẽ trở lại trong mục sau và làm một việc lớn hơn nhiều.

::: figure fig:wlp-many-pairs {fig=f7-13-many-pairs-one-lattice width=1}
Một mạng và ba cặp bước. Các ô trông khác nhau, nhưng ô nào cũng có cùng diện tích và chứa một điểm của mạng.
:::

Cái hộp nằm giữa hai bước như thế là một ô của hình mẫu. Tập S14 đã nói điều này về tinh thể: một cái hộp nhỏ mà từ đó bạn dựng được tất cả, bằng cách đặt các bản sao cạnh nhau (@def:brg-unit-cell). @fig:wlp-many-pairs cho thấy cái hộp là do *bạn chọn*. Mạng thì không. Nếu cặp thứ hai là $p\,\mathbf a + q\,\mathbf b$ và $r\,\mathbf a + s\,\mathbf b$ thì ô của nó có diện tích gấp $|ps - qr|$ lần ô thứ nhất. Vì thế hai cặp làm ra cùng một mạng khi con số này là 1. Khi nó là 2, cặp ấy cứ hai điểm lại bỏ sót một.

## Mạng không phải là tinh thể {#sec:wlp-not-atoms}

::: figure fig:wlp-motif {fig=f7-13-motif-or-lattice width=1}
Trên: một hoạ tiết trên ba mạng. Dưới: ba hoạ tiết trên một mạng.
:::

Hãy nhìn hàng dưới của @fig:wlp-motif. Một lá cờ, một chiếc lá và một đôi đĩa tròn chẳng có gì chung. Nhưng các *bước* thì cả ba hình đều như nhau. Bây giờ nhìn hàng trên. Ở đây lá cờ lúc nào cũng là lá cờ ấy, còn các bước thì khác nhau. Thứ được lặp lại gọi là [hoạ tiết]{.idx}. Quy tắc lặp lại nó là mạng.

::: proposition prop:wlp-lattice-is-not-the-crystal (Các điểm, và thứ ngồi trên các điểm) {lean="none: chỉ nói lại định nghĩa"}
**Mạng là bộ các điểm, tinh thể là thứ ngồi trên mạng.** Bạn có thể đặt điểm đầu tiên của mạng ở bất kì chỗ nào trong hình mẫu: trên một nguyên tử, bên cạnh nó, hay vào một chỗ trống. Các bước không thay đổi.
:::

::: misconception mis:wlp-lattice-is-atoms (Mạng làm bằng nguyên tử)
**Ý nghĩ ấy:** "Các điểm của mạng là các nguyên tử." Trong hình vẽ của đồng thì trông đúng như vậy, vì ở đó mỗi điểm có một nguyên tử ngồi lên. **Sự thật:** Tổ ong cho thấy chỗ nhầm (@fig:wlp-error-atoms). Hãy nối mỗi góc của nó với ba láng giềng gần nhất. Một nửa số góc có láng giềng ở phía trên, nửa kia có láng giềng ở phía dưới. Không bước nào đi từ loại này sang loại kia, nên các góc của tổ ong *không phải là một mạng*. Chúng là hai nguyên tử trên mỗi điểm của một mạng. Muốn chắc thì cứ đếm: một tấm carbon có 1000 điểm mạng thì có 2000 nguyên tử. (Chúng tôi không biết nghiên cứu nào đếm xem người ta hay nhầm như thế đến đâu.)

Lời nói của chúng ta cũng có một phần lỗi. Trong hoá học hằng ngày, "mạng tinh thể của muối" nghĩa là chính các ion, và bộ sách này cũng đã dùng chữ ấy như vậy (@sec:brg-a-box-that-repeats). Ở đó thì không hại gì mấy. Trong chương này, chữ "mạng" được dùng chặt chẽ: chỉ các điểm, không có gì ở trên.
:::

::: figure fig:wlp-error-atoms {fig=f7-13-error-lattice-is-atoms width=1}
Một tổ ong gồm các nguyên tử carbon. Bước từ một nguyên tử đến láng giềng của nó không khớp. Các bước giữa những nguyên tử cùng loại thì khớp.
:::

## Năm loại {#sec:wlp-five-kinds}

Hãy lấy bước ngắn nhất $\mathbf a$ và bước tiếp theo $\mathbf b$ theo cách làm ở trên, và nếu góc $\gamma$ giữa chúng lớn hơn 90° thì quay ngược mũi tên $\mathbf b$ lại. Hai bước có thể nằm với nhau như thế nào? Độ dài của chúng có thể bằng nhau hoặc không. Góc có thể là 90°, 60° hoặc một góc ở giữa. Góc không thể nhỏ hơn 60°, vì khi ấy $\mathbf b - \mathbf a$ sẽ ngắn hơn $\mathbf b$.

| Mạng | Hai bước có gì đặc biệt | Phép quay lớn nhất của các điểm |
| ---------------- | ------------------------------------------------ | ------------ |
| xiên | không có gì | 2 |
| chữ nhật | góc 90°, độ dài khác nhau | 2 |
| có điểm giữa | dài bằng nhau, hoặc $\mathbf b$ kết thúc ở ngay trên điểm giữa của $\mathbf a$ | 2 |
| vuông | góc 90°, dài bằng nhau | 4 |
| lục giác | góc 60°, dài bằng nhau | 6 |

: Năm loại mạng phẳng.

::: figure fig:wlp-five {fig=f7-13-five-plane-lattices width=1}
Năm mạng phẳng với hai bước ngắn nhất của chúng. Mạng có điểm giữa là một hình chữ nhật có thêm một điểm ở giữa.
:::

Mạng nào cũng có phép quay nửa vòng, kể cả mạng xiên, vì có bước nào thì cũng có bước lùi của nó. Chỉ hai mạng cuối có nhiều hơn. Và đây là một lời dặn trước khi bạn ra ngoài ngắm sàn gạch. Mạng có thể có nhiều phép hơn hình mẫu nằm trên nó. Hãy đặt những lá cờ lên một mạng vuông (@fig:wlp-motif, hàng trên, ở giữa). Các điểm quay được 90°, còn các lá cờ thì không. Chiều ngược lại không bao giờ xảy ra: phép quay nào khớp với hình mẫu cũng khớp với mạng của nó. Mục sau cần đến điều này, và chúng tôi sẽ chỉ ra nó ở đấy.

::: figure fig:wlp-check-lattice {fig=f7-13-check-which-lattice width=1}
Cho phần tự kiểm tra: bốn hình mẫu. Mỗi hình có loại mạng nào?
:::

::: check chk:wlp-lattice
1. Gọi tên mạng của từng hình mẫu trong @fig:wlp-check-lattice.
2. Một bàn cờ có các ô rộng 5 cm, đen và trắng. Bước ngắn nhất của nó dài bao nhiêu?
3. Hai bước $\mathbf a$ và $\mathbf b$ làm ra một mạng. Cặp nào sau đây làm ra chính mạng ấy: $\mathbf a + \mathbf b$ và $\mathbf b$; $\mathbf a + \mathbf b$ và $\mathbf a - \mathbf b$; $2\mathbf a + \mathbf b$ và $\mathbf a + \mathbf b$?
4. Bạn của bạn đặt điểm mạng đầu tiên vào giữa một bông hoa. Bạn thì đặt nó ở đầu một chiếc lá. Ai có mạng đúng?
:::
