---
title: Cũng bậc ấy ở nơi khác
source: content/T2-transport-phenomena-and-unit-operations/08-equilibrium-stages/05-the-same-stage-elsewhere.md
source_hash: 0ee0a28c
translator: agent:vi-2026-12
reviewed_by: ""
---

Trong cái hộp ở @sec:eqs-what-a-stage-does, không có chỗ nào nói đến đun sôi. Vậy hãy đem nó trở lại với cái áo, và giải quyết cho xong câu hỏi về xô nước.

## Áo đi ngược với nước {#sec:eqs-shirts}

Một cái áo ướt đã vắt vẫn giữ lại một ít nước, lúc nào cũng chừng ấy. Hãy gọi lượng ấy là *một thể tích*. Xà phòng nằm trong nước này. Bạn có ba thể tích nước sạch cho mỗi cái áo.

*Tất cả một lần.* Một thể tích trong vải và ba trong chậu là bốn. Chúng đồng ý với nhau, bạn vắt, và một trong bốn ở lại. Vậy còn lại một phần tư xà phòng.

*Chia làm ba phần.* Một thể tích trong vải và một trong chậu: còn lại một nửa. Làm ba lần thì còn $\frac12\times\frac12\times\frac12 = 12{,}5$ phần trăm.

*Còn cách thứ ba?* Hãy nhìn phần nước cuối cùng. Nó vừa đi qua một cái áo gần như đã sạch, nên chính nó cũng gần như sạch. Vậy mà bạn đổ nó đi. Đó cũng là cái lỗi của những phần còn lại nằm trong nồi.

Vậy hãy đặt ba cái chậu thành hàng và cho nhiều cái áo đi qua, hết cái này đến cái khác. Mỗi cái áo đi từ chậu thứ nhất đến chậu thứ ba. Nước đi chiều ngược lại: nước sạch vào chậu thứ ba, rồi sang chậu thứ hai, rồi sang chậu thứ nhất (@fig:eqs-buckets-against-the-shirt). Nước sạch nhất gặp cái áo sạch nhất. Ta nói áo và nước đi *ngược chiều*.

::: figure fig:eqs-buckets-against-the-shirt {fig=t2-08-buckets-against-the-shirt width=1}
Ba cái chậu. Áo đi sang phải, nước đi sang trái. Các con số là xà phòng trong mỗi thể tích, tính bằng phần trăm của lượng mà cái áo bẩn mang đến. Trong mỗi chậu, áo và nước đồng ý với nhau. Do tính ra.
:::

::: theorem thm:eqs-counter-wash (Giặt ngược chiều) {lean="none: các cân bằng của một mô hình, cộng lại bằng tay"}
Trong một dãy $n$ bậc, giả sử mỗi cái áo mang một thể tích chất lỏng, và cứ mỗi cái áo thì có $r$ thể tích nước sạch đi đến từ đầu kia. Khi dãy đã chạy lâu, phần xà phòng đi ra theo cái áo là
$$ \frac{1}{1 + r + r^2 + \dots + r^n} . $$ {#eq:eqs-counter-wash}
:::

::: derivation der:eqs-counter-wash (Những độ giảm lớn dần theo một hệ số) {for=thm:eqs-counter-wash lean="none: các bước là những cân bằng của một mô hình"}
1. Đánh số các chậu từ đầu bẩn. Gọi $c_i$ là lượng xà phòng trong một thể tích đi ra khỏi chậu $i$, ở trong vải và ở trong nước đều như nhau. Cái áo bẩn mang đến $c_0$.
2. Cân bằng của chậu $i$: áo mang vào $c_{i-1}$ và nước mang vào $r\,c_{i+1}$. Đi ra là $c_i$ theo áo và $r\,c_i$ theo nước. Vậy $c_{i-1} - c_i = r\,(c_i - c_{i+1})$.
3. Nói bằng lời: *mỗi độ giảm lớn gấp $r$ lần độ giảm ở ngay sau nó.*
4. Nước cuối dãy là nước sạch, nên $c_{n+1} = 0$, và độ giảm cuối cùng chính là $c_n$. Các độ giảm trước nó là $r\,c_n$, $r^2c_n$, và cứ thế đến $r^nc_n$.
5. Mọi độ giảm cộng lại đưa từ $c_0$ về không: $c_0 = c_n\,(1 + r + \dots + r^n)$. Rồi chia.
:::

::: example ex:eqs-buckets (Một lượng nước, ba thứ tự)
Có ba thể tích nước cho một thể tích ở lại trong vải. Còn lại bao nhiêu xà phòng?

- *Một lần:* $1/(1 + 3) = 25$ phần trăm.
- *Chia làm ba phần:* $1/(1 + 1)^3 = 12{,}5$ phần trăm.
- *Ba chậu, ngược chiều:* $1/(1 + 3 + 9 + 27) = 1/40 = 2{,}5$ phần trăm.

*Nhìn lại.* Cách thứ ba tốt hơn cách thứ hai năm lần, với cùng lượng nước và cùng số chậu. Nó có hai điều kiện. Phải có nhiều cái áo nối nhau, và phải có người chuyển nước từ chậu này sang chậu kia. Với chỉ một cái áo thì cách thứ hai là cách tốt nhất mà bạn làm được.
:::

::: figure fig:eqs-wash-curves {fig=t2-08-wash-curves width=1}
Phần còn lại, cho một đến năm bậc và ba thể tích nước cho mỗi cái áo. Trên trục đứng, mỗi nấc là gấp mười lần. Khi chia phần, các điểm dừng ở gần 5 phần trăm. Khi ngược chiều, chúng cứ giảm mãi. Do tính ra.
:::

Các điểm của cách "chia phần" dừng lại ở một giới hạn (@fig:eqs-wash-curves). Bạn chia ba thể tích ra bao nhiêu phần đi nữa, xà phòng còn lại cũng không bao giờ dưới 5,0 phần trăm. Cách ngược chiều không có giới hạn như thế, miễn là $r$ lớn hơn 1.

Bây giờ bạn thấy xô nước và cái tháp là một. Hồi lưu ở đỉnh tháp chính là nước sạch, và nó gặp thứ hơi gần như đã sạch.

## Hai chất lỏng không trộn vào nhau {#sec:eqs-two-liquids}

Hãy lắc một chất lỏng kiểu nước với một chất lỏng kiểu dầu, và một chất tan đi từ bên này sang bên kia cho đến khi hai bên đồng ý. Rồi để chúng lắng. Đó cũng là một bậc (@fig:eqs-two-liquids-a-stage). Tập F2 đã làm việc này với một chất màu trong bếp (@def:dis-extraction), và thấy rằng nhiều phần nhỏ lấy ra được nhiều hơn một phần lớn (@law:dis-many-portions). Bạn vừa gặp lại chính định luật ấy với một cái áo. Chỉ có một điều mới là chất tan thích một trong hai chất lỏng hơn: ở đây hai bên không đồng ý ở cùng một nồng độ, mà ở một *tỉ số* cố định.

::: figure fig:eqs-two-liquids-a-stage {fig=t2-08-two-liquids-a-stage width=1}
Trước, trong và sau khi lắc. Các chấm là chất tan. Trong khi bạn lắc, các giọt nhỏ và quãng đường ngắn. Sau khi lắng thì có hai dòng đồng ý với nhau.
:::

Nhà máy cũng xếp những bậc như thế thành dãy, và cho hai chất lỏng đi ngược chiều. Chương 10 làm việc này với một chất khí và một chất lỏng, còn Chương 11 rửa một bánh tinh thể.

## Cái gì là một bậc, và cái gì chỉ giống một bậc? {#sec:eqs-plates}

*Đĩa là một chiều dài, bậc là một chỗ.* Tờ giấy có vết màu, hay cái ống có khí chạy qua, cũng tách được hỗn hợp. Các nhà hoá học nói một cái cột như thế có "một nghìn đĩa". Nhưng nếu bạn cắt ống ra thì chẳng thấy cái đĩa nào. Trong ống, không có chỗ nào chờ cho đến khi hai dòng đồng ý với nhau.

Ở đó, từ này có nghĩa như sau. Người ta hỏi: *bao nhiêu bậc thì làm được cùng công việc ấy?* Rồi người ta chia chiều dài của ống cho con số này, và được chiều dài của một đĩa (@fig:eqs-plate-of-a-chromatogram). Đó là một cách nói xem vết màu loang ra bao nhiêu. Còn trong toà tháp của chương này, bạn đặt tay lên được một cái mâm và đếm được các mâm.

::: figure fig:eqs-plate-of-a-chromatogram {fig=t2-08-plate-of-a-chromatogram width=1}
Bên trái là một cái tháp có mâm: mỗi mâm là một vật. Bên phải là một cái ống không có tầng nào: các vạch là do người tính vẽ ra.
:::

Tháp đệm, chứa đầy những vòng nhỏ hay những mảnh hình yên ngựa, đứng ở giữa hai thứ ấy. Nó không có tầng, và trong nó hơi với chất lỏng không bao giờ chia tay. Tuy vậy, Chương 9 vẫn nói được nó đáng giá bao nhiêu bậc, và Chương 10 có một cách đếm tốt hơn.

::: check chk:the-same-stage-elsewhere
1. Bạn có hai thể tích nước cho mỗi cái áo. Còn lại bao nhiêu sau một lần giặt, sau hai lần giặt với hai phần, và sau hai chậu ngược chiều?
2. Vì sao cách ngược chiều không giúp gì khi chỉ có một cái áo?
3. Trong @fig:eqs-buckets-against-the-shirt, dòng nào ra khỏi chậu thứ nhất, và nó đậm xà phòng đến mức nào?
4. Một cái ống dài 30 m có 100 000 đĩa. Một đĩa dài bao nhiêu? Bạn có nhìn thấy nó không?
:::
