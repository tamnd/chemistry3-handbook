---
title: Bạn nhanh và bạn chậm
source: content/P4-chemical-kinetics/12-in-a-crowd/03-fast-and-slow-partners.md
source_hash: ba2d41f1
translator: agent:vi-2026-12
reviewed_by: ""
---

Phần lớn các bạn phản ứng không hoàn hảo. Chúng gặp nhau, va vào nhau một trăm lần, rồi rời nhau mà chẳng có gì xảy ra. Bây giờ một phản ứng cần hai điều, điều này sau điều kia. Trước hết là *đường đi*: hai bạn phải tìm thấy nhau. Rồi đến *hành động*: khi chúng ở bên nhau, một trong các cú va phải thành công. Điều nào trong hai điều định ra tốc độ?

## Hai sức cản nối tiếp nhau {#sec:cro-in-a-row}

Bạn cần thêm một hằng số. Gọi $k_\mathrm{act}$ là hằng số tốc độ mà cặp ấy sẽ có nếu đường đi không tốn gì. Nói cách khác, khi ấy bạn B luôn có mặt cạnh A nhiều như ở mọi nơi khác.

Thật ra ở đó nó ít hơn. Phản ứng lấy B đi, và dòng chảy phải đưa B mới đến. Hãy nói rằng nồng độ ở khoảng chạm là $c_d$, ở đâu đó giữa 0 và $c$. Khi không còn gì thay đổi nữa thì cái gì đến cũng là cái phản ứng:
$$ k_\mathrm{D}(c - c_d) = k_\mathrm{act}\,c_d. $$ {#eq:cro-arrives-reacts}
Bên trái là dòng chảy, như trong @der:cro-smoluchowski, chỉ khác là con dốc bây giờ kết thúc ở $c_d$ chứ không ở số không. Bên phải là hành động. Hằng số toàn phần $k$ là cái bạn đo được từ bên ngoài, và với nó thì $k\,c = k_\mathrm{act}\,c_d$. Hãy giải phương trình thứ nhất để tìm $c_d$ rồi đặt vào phương trình thứ hai.

::: law law:cro-way-and-act (Đường đi và hành động) {lean="none: rút ra từ một phép cân bằng, với lí tưởng là một dòng chảy ổn định"}
Nếu hai bạn trước hết phải gặp nhau bằng khuếch tán, rồi phản ứng với hằng số $k_\mathrm{act}$, thì hằng số toàn phần là
$$ \frac1k = \frac{1}{k_\mathrm{D}} + \frac{1}{k_\mathrm{act}}, \qquad\text{hay}\qquad k = \frac{k_\mathrm{D}\,k_\mathrm{act}}{k_\mathrm{D} + k_\mathrm{act}}. $$ {#eq:cro-way-and-act}
:::

Hãy đọc $1/k$ như một sức cản. Đường đi có một sức cản và hành động có một sức cản, chúng nối tiếp nhau, và khi nối tiếp thì các sức cản cộng lại (@fig:cro-way-and-act). Đó là định luật của hai cánh cửa hẹp, cửa này sau cửa kia. Cửa hẹp hơn quyết định, và nếu một cửa rộng gấp trăm lần cửa kia thì bạn có thể quên nó đi.

::: figure fig:cro-way-and-act {fig=p4-12-way-and-act width=1}
Hai sức cản nối tiếp nhau. Ở trên, hành động chậm, và gần như toàn bộ sức cản nằm ở đó. Ở dưới, hành động nhanh, và gần như toàn bộ sức cản nằm trên đường đi. Chiều dài của một thanh là sức cản $1/k$.
:::

::: example ex:cro-way-and-act (Bốn bạn phản ứng, hai chất lỏng)
Trong nước, giới hạn là $7{,}4 \times 10^{9}$ L/(mol s). Hằng số toàn phần là bao nhiêu khi $k_\mathrm{act}$ = $10^8$, $10^9$, $7{,}4 \times 10^9$ và $10^{11}$? Và nó là bao nhiêu trong một chất lỏng sánh gấp đôi?

*Lời giải.* Trong chất lỏng sánh, giới hạn là $3{,}7 \times 10^9$, còn hành động vẫn như cũ. @eq:cro-way-and-act cho bảng này, tính bằng L/(mol s).

| $k_\mathrm{act}$ | $k$ trong nước | $k$, sánh gấp đôi | còn lại |
| ----------- | ----------- | ----------- | ------ |
| $1{,}0 \times 10^{8}$ | $0{,}99 \times 10^{8}$ | $0{,}97 \times 10^{8}$ | 99 % |
| $1{,}0 \times 10^{9}$ | $8{,}8 \times 10^{8}$ | $7{,}9 \times 10^{8}$ | 89 % |
| $7{,}4 \times 10^{9}$ | $3{,}7 \times 10^{9}$ | $2{,}5 \times 10^{9}$ | 67 % |
| $1{,}0 \times 10^{11}$ | $6{,}9 \times 10^{9}$ | $3{,}6 \times 10^{9}$ | 52 % |

*Kiểm tra.* Bạn chậm ở dòng đầu không nhận ra chất lỏng đã sánh. Bạn nhanh ở dòng cuối mất gần một nửa. Ở dòng thứ ba, hai sức cản bằng nhau, và $k$ bằng một nửa giới hạn.
:::

Trong @fig:cro-which-one, bạn thấy hằng số toàn phần theo hành động. Ở bên trái, đường cong đi lên: bạn phản ứng tốt hơn, tốc độ cao hơn. Rồi nó cong lại, và ở bên phải thì nằm ngang. *Ở đó, bạn phản ứng có tốt hơn nữa cũng không giúp gì.* Một enzyme đã đi đến đây thì không còn gì để thắng thêm, trừ khi nó đưa được bạn phản ứng của mình đến gần hơn.

::: figure fig:cro-which-one {fig=p4-12-which-one-sets-it width=0.95}
Hằng số toàn phần $k$ theo $k_\mathrm{act}$ trong nước ở 25 °C. Nét đứt: riêng hành động, và giới hạn. Hai đường nét đứt cắt nhau ở chỗ hai sức cản bằng nhau. Tính từ @eq:cro-way-and-act.
:::

## Một phép thử với một thìa glycerol {#sec:cro-test}

Bạn đã đo được một hằng số tốc độ, $2 \times 10^{9}$ L/(mol s). Đường đi hay hành động định ra nó? Con số không cho bạn biết, vì nó nằm dưới giới hạn, và bạn không biết tại sao. Nhưng ví dụ vừa rồi chỉ ra một phép thử. *Hãy làm chất lỏng sánh hơn rồi đo lại.* Nếu tốc độ giảm khi độ nhớt tăng thì đường đi định ra nó. Nếu tốc độ vẫn thế thì hành động định ra nó (@fig:cro-thicker). Manfred Eigen đã nêu sự khác nhau này trong bài giảng Nobel của ông: khi giai đoạn hoá học chậm hơn việc cặp ấy rời nhau thì tốc độ không phụ thuộc vào độ nhớt [@eigen1967, trang 170].

::: figure fig:cro-thicker {fig=p4-12-thicker-liquid width=1}
Hai phản ứng trong nước được làm cho sánh hơn, mỗi phản ứng tính bằng phần của hằng số trong nước. Phản ứng phải chờ đường đi thì giảm theo $1/\eta$. Phản ứng phải chờ hành động thì không nhận ra gì. Tính cho $k_\mathrm{act}$ = $10^{11}$ và $10^{7}$ L/(mol s).
:::

Có một cách vẽ hay hơn. Hãy đặt @eq:cro-limit vào @eq:cro-way-and-act:
$$ \frac1k = \frac{1}{k_\mathrm{act}} + \frac{3}{8RT}\,\eta. $$ {#eq:cro-test-line}
Vậy $1/k$ theo $\eta$ là một *đường thẳng*. Ở chỗ nó bắt đầu, tại $\eta = 0$, bạn đọc được riêng hành động. Đó là một chất lỏng mà không ai có, thế mà bạn vẫn biết hằng số ở trong đó. Độ dốc là đường đi. Ở 25 °C, nó phải là $1{,}5 \times 10^{-10}$ L⁻¹ mol s cho mỗi mPa s, nếu hai bạn là những quả cầu cùng kích thước và không mang điện. Trong @fig:cro-test, bạn chọn hành động rồi làm chất lỏng sánh hơn.

::: figure fig:cro-test {fig=p4-12-viscosity-test width=1 interactive=viscosity-test}
Đường thẳng của phép thử cho ba bạn phản ứng: một hành động chậm, một hành động vừa và một hành động nhanh. Các điểm: những phép đo tự đặt ra. Độ dốc giống nhau ở cả ba, nhưng chỉ ở bên phải nó mới chiếm phần lớn độ cao. Trong bản đọc trên máy, bạn chọn hành động và độ nhớt.
:::

::: pitfall pit:cro-only-thicker (Chỉ sánh hơn thôi ư?)
Ai thêm glycerol hay đường vào nước thì làm nước sánh hơn, nhưng không *chỉ* sánh hơn. Các phân tử mới cũng giữ các ion và các cực theo một cách khác với nước, và điều này có thể làm thay đổi hành động (@sec:the-solvent-moves-the-hill). Vì vậy người cẩn thận làm chất lỏng sánh hơn bằng hai chất khác nhau. Nếu cả hai cho cùng một đường thẳng thì đó là do độ nhớt.
:::

## Nhanh không có nghĩa là không có ngọn đồi {#sec:cro-no-barrier}

Còn một bước sai nữa ở ngay gần đây. Một phản ứng chạy ở giới hạn, vậy nó không có rào: có đúng không? Hãy nhìn dòng cuối của bảng trong @ex:cro-way-and-act. Hành động có hằng số $10^{11}$. Theo @eq:pas-height, con số này ứng với độ cao 10,2 kJ/mol. Đó là một ngọn đồi bằng bốn lần $RT$, và ở một thời điểm, trong 60 cặp chỉ có một cặp đủ năng lượng. Nhưng cái lồng cho cặp ấy một trăm cú va, và chỉ cần một cú là đủ. *Một ngọn đồi có thể nấp sau đường đi.* Ở giới hạn, bạn không biết được gì về hành động, trừ một điều là nó không chậm.

::: check chk:fast-and-slow-partners
1. Trong @fig:cro-check-viscosity, ba phản ứng được chạy trong những chất lỏng có độ nhớt tăng dần. Phản ứng nào có tốc độ do đường đi định ra, phản ứng nào do hành động, và phản ứng thứ ba có chuyện gì?
2. Đường đi có hằng số $6 \times 10^9$ và hành động có $3 \times 10^9$ L/(mol s). Hằng số toàn phần là bao nhiêu?
3. Một nhà hoá học tìm được chất xúc tác làm hành động nhanh gấp một trăm lần. Tốc độ toàn phần tăng hai lần. Trước đó, phản ứng ở chỗ nào trên đường cong của @fig:cro-which-one?
4. Bạn đọc được gì ở chỗ đường thẳng của @eq:cro-test-line gặp trục tại $\eta = 0$?
:::

::: figure fig:cro-check-viscosity {fig=p4-12-check-viscosity width=1}
Dùng cho câu 1 của phần tự kiểm tra. Ba phản ứng và hằng số tốc độ của chúng trong những chất lỏng có độ nhớt tăng dần, mỗi giá trị tính bằng phần của giá trị đầu. Các con số là tự đặt ra.
:::
