---
title: Chiếc đồng hồ là một cơ chế
source: content/P4-chemical-kinetics/15-the-clock-again/01-the-clock-as-a-mechanism.md
source_hash: 18cd08c4
translator: agent:vi-2026-12
reviewed_by: ""
---

P2 để lại gì trên bàn? Hãy xem lại đã, trước khi thêm bất cứ điều gì.

::: figure fig:clo-where-we-left-it {fig=p4-15-where-we-left-it width=1}
Những điều ta biết về chiếc đồng hồ từ P2, Chương 6, và những điều còn bỏ ngỏ.
:::

Trong cốc có hai phản ứng. Phản ứng chậm tạo ra iodine từ iodide và hydrogen peroxide (@rxn:fas-slow-step). Phản ứng nhanh lấy đi từng phân tử iodine và trả lại iodide (@rxn:fas-fast-step). Vì thế trong lúc chờ, lượng iodide không đổi. Hydrogen peroxide chỉ hao đi một ít, vì nó nhiều hơn vitamin C rất nhiều. Cả hai nồng độ gần như đứng yên, nên tốc độ cũng vậy. Thời gian chờ là
$$ t_\mathrm{s} = \frac{c_0 - b_0}{r}, $$ {#eq:clo-wait}
với $c_0$ là vitamin C và $b_0$ là phân tử iodine lúc đầu.

Đây là một món quà. Trong phần lớn tập này, tốc độ là một độ dốc mà bạn phải lấy ra từ một đường cong. Ở đây chiếc cốc làm hộ bạn. *Một thời gian là một tốc độ.* Nếu một thay đổi làm thời gian dài gấp đôi, nó đã làm tốc độ giảm một nửa.

## Phân tử ẩn {#sec:clo-hidden}

Phản ứng chậm là $\ce{H2O2 + 2I- + 2H+ -> I2 + 2H2O}$. Đọc từ trái sang phải, nó nói rằng năm hạt gặp nhau. Từ Chương 4 bạn đã biết nên nghĩ gì về điều đó. Đây là một phép cộng, không phải một giai đoạn.

Giai đoạn đầu trông thế nào? Từ lâu các nhà hoá học đã cho rằng một ion iodide gặp một phân tử hydrogen peroxide và lấy của nó một nguyên tử oxygen. Như vậy có $\ce{HOI}$, hypoiodous acid (axit hipoiođơ). Đó là iodine mang một nhóm OH, và nó chỉ sống một thời gian ngắn.

::: figure fig:clo-steps {fig=p4-15-hidden-hoi width=1}
Các giai đoạn của chiếc đồng hồ, vẽ thành từng khung. Hàng trên: iodide lấy một nguyên tử oxygen của hydrogen peroxide, và $\ce{HOI}$ cùng $\ce{OH-}$ xuất hiện; rồi một ion iodide thứ hai biến $\ce{HOI}$ thành iodine, và còn lại một $\ce{OH-}$ thứ hai. Hàng dưới: một phân tử hydrogen peroxide khác gặp $\ce{HOI}$ trước và biến nó trở lại thành iodide. Oxygen bay đi, và $\ce{H+}$ của giai đoạn này cùng $\ce{OH-}$ của giai đoạn đầu tạo thành nước. Hình vẽ cho số hạt, không cho hình dạng.
:::

::: mechanism mech:clo-fork (Chiếc đồng hồ có ngã rẽ) {reaction=rxn:fas-slow-step intermediates="HOI"}
Giai đoạn tạo thành, với hằng số $k_2$. Iodide lấy một nguyên tử oxygen của hydrogen peroxide.
$$ \ce{I- + H2O2 -> HOI + OH-} $$
Lối đi tới, với $k_3$. Một ion iodide thứ hai tạo ra một phân tử iodine.
$$ \ce{HOI + I- -> I2 + OH-} $$
Lối quay về, với $k_4$. Một phân tử hydrogen peroxide thứ hai biến $\ce{HOI}$ trở lại thành iodide.
$$ \ce{HOI + H2O2 -> I- + O2 + H2O + H+} $$
Các ion $\ce{H+}$ và $\ce{OH-}$ tìm thấy nhau ngay. Chúng không có hằng số riêng. Bằng chứng cho danh sách này là phương trình tốc độ năm 2025, khớp với hai giai đoạn đầu [@alsaleh2025]. Không nhóm nào nhìn thấy chính $\ce{HOI}$.
:::

Các số 2, 3 và 4 là số của bài báo năm 2025 [@alsaleh2025]. Số 1 của họ là giai đoạn nhanh với vitamin C, và ta chỉ gọi giai đoạn ấy bằng lời.

## Một ngã rẽ trên đường {#sec:clo-fork}

Hãy nhìn $\ce{HOI}$. Nó được tạo ra theo một cách và mất đi theo hai cách. Nếu hạt nó gặp tiếp theo là ion iodide, nó đi *tới*: một phân tử iodine ra đời và lấy theo một phân tử vitamin C. Nếu hạt ấy là phân tử hydrogen peroxide, nó quay *về*: iodide trở lại, vitamin C không hề hấn gì, và một ít oxygen rời khỏi cốc.

::: figure fig:clo-two-partners {fig=p4-15-two-partners-for-one width=1}
Ngã rẽ. Bề rộng của mỗi con đường là số phân tử đi qua đó, ở đây cứ ba phân tử đi tới thì một phân tử quay về.
:::

Bao nhiêu phân tử đi mỗi đường? Mỗi chất được tính bằng nồng độ nhân với hằng số của nó. Cứ một $\ce{HOI}$ đi tới thì số $\ce{HOI}$ quay về là
$$ x = \frac{k_4\,[\ce{H2O2}]}{k_3\,[\ce{I-}]}. $$ {#eq:clo-x}

Bạn đọc kĩ sẽ thấy trong cốc còn một chất thứ ba. Chẳng lẽ vitamin C không tự lấy $\ce{HOI}$ được sao? Được chứ. Lần gặp ấy tốn một phân tử vitamin C và trả lại iodide, nên với vitamin C, nó cũng như đi tới. Nếu đằng nào thì gần như mọi $\ce{HOI}$ cũng đi tới, không thời gian chờ nào thay đổi vì nó. Ta bỏ nó ra ngoài.

Hãy giữ lấy con số $x$. Cả chương treo vào nó. Nếu $x$ là 0,01 thì trong một trăm phân tử có một quay về, và bạn sẽ không bao giờ nhận ra. Nếu nó là 100 thì gần như tất cả quay về. Phần đi tới là $1/(1 + x)$.

## Lại năm dòng {#sec:clo-derive}

Trước khi đọc phép suy ra, hãy lấy một tờ giấy và tự làm. Bạn đã có các giai đoạn. Viết cân bằng thu chi của $\ce{HOI}$, cho nó bằng không, giải ra, rồi thế vào. Chỉ năm dòng.

::: derivation der:clo-whole-law (Định luật đầy đủ của chiếc đồng hồ) {lean="none: cân bằng thu chi của một chất ẩn và bốn bước đại số"}
*Một.* Tốc độ của ba giai đoạn là $k_2[\ce{I-}][\ce{H2O2}]$, $k_3[\ce{HOI}][\ce{I-}]$ và $k_4[\ce{HOI}][\ce{H2O2}]$.

*Hai.* Cân bằng thu chi của chất ẩn có một khoản thu và hai khoản chi. Ở trạng thái dừng, thu bằng chi:
$$ k_2[\ce{I-}][\ce{H2O2}] = k_3[\ce{HOI}][\ce{I-}] + k_4[\ce{HOI}][\ce{H2O2}]. $$

*Ba.* Giải ra chất ẩn:
$$ [\ce{HOI}] = \frac{k_2[\ce{I-}][\ce{H2O2}]}{k_3[\ce{I-}] + k_4[\ce{H2O2}]}. $$

*Bốn.* Iodine chỉ được tạo ra ở giai đoạn thứ hai, nên $r = k_3[\ce{HOI}][\ce{I-}]$.

*Năm.* Thế dòng ba vào dòng bốn:
$$ r = \frac{k_2k_3\,[\ce{I-}]^2\,[\ce{H2O2}]}{k_3[\ce{I-}] + k_4[\ce{H2O2}]}. $$ {#eq:clo-whole-law}
:::

::: figure fig:clo-derive {fig=p4-15-derive-the-whole-law width=1}
Năm bước của @der:clo-whole-law, mỗi dòng một bước.
:::

::: law law:clo-whole-law (Định luật đầy đủ của chiếc đồng hồ) {lean="none: suy ra từ ba giai đoạn và một giả thiết, xem phép suy ra"}
Nếu chiếc đồng hồ có các giai đoạn của @mech:clo-fork, và $\ce{HOI}$ ở trạng thái dừng, thì
$$ r = k_2\,[\ce{I-}]\,[\ce{H2O2}] \times \frac{1}{1 + x}, \qquad x = \frac{k_4[\ce{H2O2}]}{k_3[\ce{I-}]}. $$ {#eq:clo-share-law}
Bằng lời: số lần gặp tạo ra $\ce{HOI}$, nhân với phần không quay về.
:::

Hãy so câu cuối với @sec:nev-five-lines. Đó là cùng một câu. $\ce{N2O5}$ ở Chương 6 mở ra rồi đóng lại, còn ở đây $\ce{HOI}$ được tạo ra rồi bị gửi trả. Dây chuyền ở Chương 10 cũng có một ngã rẽ, nơi nguyên tử hydrogen chọn giữa bromine và hydrogen bromide. Ba phản ứng chẳng liên quan gì đến nhau, mà chung một dạng: *một phép cộng dưới gạch phân số nghĩa là có một chất ẩn đang được chọn lối đi*.

Dùng trạng thái dừng ở đây có hợp lí không? Có, khi $\ce{HOI}$ mất đi nhanh hơn nhiều so với những thay đổi trong cốc. Các số mà ta sẽ gặp ở @sec:clo-outside nói rằng nó chỉ sống một phần nhỏ của giây. Còn cốc thì chờ nhiều phút. Vậy là hợp lí.

Thêm một lời về lối quay về, vì chỗ này dễ bỏ sót. Phương trình của giai đoạn thứ ba tạo ra oxygen từ hydrogen peroxide, còn iodide đi ra y như lúc đi vào. Đó là một chất xúc tác đang làm việc. P2 đã thấy điều này ở Chương 7: iodide phân huỷ hydrogen peroxide, và cốc sủi bọt. Trong chiếc đồng hồ, cũng con đường ấy là một chỗ rò. Hãy nhớ lấy oxygen. Lát nữa nó sẽ làm nhân chứng.

::: check chk:the-clock-as-a-mechanism
1. @fig:clo-check-fork vẽ ngã rẽ của một cốc. Bạn cho iodide nhiều gấp đôi và giữ nguyên những thứ khác. Bây giờ hình nào vẽ đúng ngã rẽ, A, B hay C?
2. Trong một cốc, $x$ = 3. Phần nào của $\ce{HOI}$ thành iodine? Phải tạo ra bao nhiêu phân tử $\ce{HOI}$ để có một phân tử $\ce{I2}$?
3. Có người làm $k_2$ lớn gấp đôi và không đổi gì khác. $x$ thay đổi thế nào, và thời gian chờ thì sao?
:::

::: figure fig:clo-check-fork {fig=p4-15-check-the-fork width=1}
Cho câu hỏi 1. Bên trái là ngã rẽ trước khi thay đổi, với hai con đường bằng nhau. Các bề rộng là phần của cùng một số $\ce{HOI}$, trước và sau.
:::
