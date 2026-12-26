---
title: Xếp chồng và nóng chảy
source: content/B1-biochemistry/12-nucleic-acids/03-stack-and-melt.md
source_hash: ba47e9bf
translator: agent:vi-2026-12
reviewed_by: ""
---

Giữa hai mạch không có liên kết cộng hoá trị nào. Nước ấm có thể tách chúng ra, và nước lạnh để chúng tìm lại nhau. Điều này có ích, vì tế bào phải mở chuỗi kép ra thì mới đọc được. Nó cũng là một câu hỏi hay. Trong các lực yếu, lực nào làm công việc ấy?

## Cái gì giữ chuỗi xoắn? {#sec:dna-who-holds}

Có hai câu trả lời nằm sẵn trước mắt. Liên kết hydrogen giữ hai base của một cặp *cạnh nhau*. Còn mặt phẳng của những cặp kề nhau thì nằm *chồng lên nhau*, như những đồng xu trong một cuộn. Kiểu tiếp xúc thứ hai này gọi là *xếp chồng*. Trong đó có lực hút giữa các vòng phẳng lớn, và có phần của nước, thứ chẳng mất gì khi hai mặt như dầu khép lại với nhau.

Phần lớn mọi người chọn liên kết hydrogen. Hình nào cũng vẽ chúng bằng những đường chấm, hai đường cho A với T và ba đường cho G với C. Nhưng hãy hỏi xem điều gì xảy ra khi một cặp mở ra. Các nhóm ở mép không bị bỏ trống. Có nước ở đó, và nước tạo liên kết hydrogen với từng nhóm. Vậy số liên kết hydrogen được thêm gần bằng số bị mất, và chỉ phần chênh lệch là đáng kể. Còn khi hai mặt phẳng rời nhau, nước chen vào giữa và được rất ít.

Đã có người đo riêng từng phần. Trong một chuỗi kép, một mạch có thể bị cắt ở một chỗ. Ở chỗ cắt ấy, hai cặp kề nhau có thể nằm chồng lên nhau hoặc không, và từ đó biết được phần của xếp chồng, tách khỏi phần của ghép đôi [@wikipediadnahelix2026].

::: figure fig:dna-stack {fig=b1-12-stack-does-most width=1}
Phần góp của xếp chồng và của ghép đôi cho mỗi loại trong mười loại bậc ở 37 °C. Một bậc là hai cặp nằm chồng lên nhau. Thanh quay sang trái giữ chuỗi xoắn, thanh quay sang phải kéo nó rời ra. Dấu :: đứng giữa hai chữ kề nhau trên cùng một mạch. Số liệu từ hai trang của một bách khoa toàn thư, đổi ra kJ/mol.
:::

Hãy đọc @fig:dna-stack từ trên xuống dưới. Thanh của xếp chồng dài ở gần như mọi bậc, từ 0,8 đến 9,1 kJ/mol. Thanh của ghép đôi thì ngắn. Một cặp A với T *chẳng góp gì*. Trong nước nó còn lấy mất 0,3 kJ/mol. Một cặp G với C góp 2,2 kJ/mol. Nếu mười sáu bậc có phần bằng nhau, thì trung bình mỗi bậc xếp chồng góp 5,1 kJ/mol và ghép đôi góp 1,0 kJ/mol. Vậy xếp chồng làm hơn bốn phần năm công việc.

Thế thì liên kết hydrogen để làm gì? Chúng *lựa chọn*. Trong một cặp sai có những nhóm chỉ vào nhau mà không có bạn để nối, cả trong cặp lẫn trong nước. Cái giá ấy lớn hơn nhiều so với phần góp của một cặp đúng. Vậy xếp chồng trả giá cho chuỗi xoắn, còn liên kết hydrogen lo cho đúng hai mạch gặp nhau.

## Cộng các cặp kề nhau {#sec:dna-sum}

Vì đơn vị của công việc là một bậc, nên ta có thể tính một chuỗi xoắn từ các bậc của nó. Có bốn chữ, nên có mười sáu bậc. Nhưng bậc 5′-CA-3′ trên một mạch là 5′-TG-3′ trên mạch kia, và hai bậc ấy là cùng một thứ nhìn từ hai phía. Còn lại mười loại.

::: law law:dna-neighbours (Tổng theo các cặp kề nhau) {lean="none: một quy tắc rút ra từ các đường nóng chảy đo được"}
Năng lượng Gibbs của một chuỗi xoắn kép ngắn trong nước là một tổng. Mỗi bậc từ một cặp sang cặp tiếp theo góp phần riêng của nó, và mỗi đầu thì tốn thêm một ít:

$$ \Delta G^\circ = \sum_{\text{các bậc}} \Delta G^\circ_{\text{bậc}} + \Delta G^\circ_{\text{đầu thứ nhất}} + \Delta G^\circ_{\text{đầu cuối}} . $$ {#eq:dna-neighbours}

Tổng này cũng đúng cho $\Delta H^\circ$ và cho $\Delta S^\circ$.
:::

| Bậc, từ 5′ đến 3′ | Trên mạch kia | $\Delta H^\circ$, kJ/mol | $\Delta S^\circ$, J/(mol K) | $\Delta G^\circ$ ở 37 °C, kJ/mol |
| ------- | ------- | -------: | -------: | -------: |
| AA | TT | −33,1 | −92,9 | −4,26 |
| AT | AT | −30,1 | −85,4 | −3,67 |
| TA | TA | −30,1 | −89,1 | −2,50 |
| CA | TG | −35,6 | −95,0 | −6,12 |
| GT | AC | −35,1 | −93,7 | −6,09 |
| CT | AG | −32,6 | −87,9 | −5,40 |
| GA | TC | −34,3 | −92,9 | −5,51 |
| CG | CG | −44,4 | −113,8 | −9,07 |
| GC | GC | −41,0 | −102,1 | −9,36 |
| GG | CC | −33,5 | −83,3 | −7,66 |
| đầu có A hoặc T | | 9,6 | 17,2 | 4,31 |
| đầu có G hoặc C | | 0,4 | −11,7 | 4,05 |

Bảng này đúng cho muối ăn 1 mol/L [@wikipedianucthermo2026]. Các số ở đây lớn hơn các thanh trong hình vừa rồi, vì lượng muối và cách đo đều khác. Chỉ nên so sánh các số trong cùng một bộ.

::: example ex:dna-sum (Một chuỗi xoắn ngắn)
**Ở 37 °C, chuỗi xoắn của CGTTGA với mạch ghép đôi của nó bền đến đâu?** *Lấy các bậc từ bảng.*

*Đọc các bậc dọc theo mạch:* CG, GT, TT, TG, GA. TT là hàng AA nhìn từ mạch kia, và TG là hàng CA.

*Cộng lại.* $-9{,}07 - 6{,}09 - 4{,}26 - 6{,}12 - 5{,}51 = -31{,}05$ kJ/mol. Một đầu là C và tốn 4,05, đầu kia là A và tốn 4,31. Tổng của tất cả là $-31{,}05 + 8{,}36 = -22{,}69$ kJ/mol, và đó là $\Delta G^\circ$.

*So sánh.* Trang có bảng này ghi −22,4 kJ/mol cho cùng chuỗi xoắn ấy, vì nó cộng các giá trị đã được làm tròn trong một đơn vị khác. Một phép đo cho −21,8 kJ/mol [@wikipedianucthermo2026]. Tổng đúng trong vòng một kilôjun trên mol.

*Kiểm tra độ lớn.* Hằng số cân bằng là e mũ $22{,}69/2{,}579 = 8{,}80$, khoảng 6600. Con số ấy lớn, vậy mà một chuỗi xoắn sáu cặp vẫn yếu. Khi có một micrômol mạch trong mỗi lít, chưa đến một phần trăm số mạch nằm trong chuỗi xoắn.
:::

::: figure fig:dna-add-up {fig=b1-12-add-up-a-helix width=1}
Tổng cho CGTTGA, vẽ thành cầu thang. Mỗi bậc đi xuống một đoạn bằng phần góp của nó, và hai đầu lại đi lên.
:::

## Khi nào nó nóng chảy? {#sec:dna-melt}

Hai mạch trong một chuỗi xoắn có ít tự do hơn nhiều so với hai mạch rời, nên $\Delta S^\circ$ âm. Khi chuỗi xoắn hình thành, nhiệt toả ra, nên $\Delta H^\circ$ cũng âm. Lúc lạnh thì nhiệt thắng, lúc ấm thì sự tự do thắng. Việc mở ra này là **sự nóng chảy DNA**. Nhiệt độ mà ở đó một nửa số mạch nằm trong chuỗi xoắn gọi là *nhiệt độ nóng chảy*, $T_\mathrm{m}$. Từ này là từ đi mượn. Ở đây không có tinh thể nào nóng chảy cả, chỉ có chuỗi xoắn mở ra trong nước.

::: figure fig:dna-melting {fig=b1-12-melting-by-light width=1}
Sự nóng chảy nhìn bằng ánh sáng. Đường cong được tính cho CGCGCGCG ở một micrômol mỗi lít. Độ hấp thụ ở 260 nm tăng 37 phần trăm khi mọi chuỗi xoắn đã mở. Nhiệt độ nóng chảy là chỗ đường cong đã tăng được một nửa.
:::

Ta có thể theo dõi việc này. Các base hấp thụ ánh sáng tử ngoại có bước sóng 260 nm. Khi xếp chồng, chúng hấp thụ ít hơn khi để rời. Lúc nóng chảy, độ hấp thụ tăng khoảng 37 phần trăm [@wikipediahyperchromicity2026]. Vậy chỉ cần một cái đèn, một cốc đo có dung dịch và một bộ làm ấm chậm là có đường cong của @fig:dna-melting.

$T_\mathrm{m}$ phụ thuộc vào tổng ấy thế nào? Hãy lấy một mạch ghép đôi được với một bản sao của chính nó, như CGCGCGCG, có nồng độ tổng cộng là $C$. Ở nhiệt độ nóng chảy, một nửa số mạch để rời, $C/2$, và nửa kia nằm trong các chuỗi xoắn, mỗi chuỗi hai mạch, nên có $C/4$. Khi ấy $K = (C/4)/(C/2)^2 = 1/C$. Với hai mạch khác nhau, mỗi mạch $C/2$, thì mỗi mạch có một nửa để rời, $C/4$, và chuỗi xoắn cũng là $C/4$. Khi ấy $K = 4/C$. Đặt kết quả này vào $\Delta H^\circ - T\Delta S^\circ = -RT\ln K$ rồi giải tìm $T$:

$$ T_\mathrm{m} = \frac{\Delta H^\circ}{\Delta S^\circ + R\ln C} \quad\text{(một mạch với bản sao của nó)}, \qquad T_\mathrm{m} = \frac{\Delta H^\circ}{\Delta S^\circ + R\ln (C/4)} \quad\text{(hai mạch khác nhau)}. $$ {#eq:dna-melt}

$C$ là con số đứng trước mol/L. *Càng nhiều mạch thì nóng chảy càng muộn.* Với một nhiệt độ nóng chảy thì điều này lạ, nhưng với một cân bằng trong đó hai thứ thành một thì nó tự nhiên.

Một mạch ghép với bản sao của mình cần thêm một thứ nữa. Chuỗi xoắn như thế trông y như cũ khi bạn lật ngược nó từ đầu này sang đầu kia. Vì thế nó chỉ có một nửa số cách tồn tại, và entropy của nó nhỏ hơn một lượng $R\ln 2 = 5{,}8$ J/(mol K).

::: example ex:dna-two-helices (Tám cặp CG và tám cặp AT)
**CGCGCGCG và ATATATAT nóng chảy ở những nhiệt độ nào, khi mỗi loại có 1 µmol/L mạch?** *Mỗi mạch ghép đôi với một bản sao của chính nó.*

*CGCGCGCG* có bốn bậc CG và ba bậc GC, cùng hai đầu có C hoặc G.
$$ \begin{aligned} \Delta H^\circ &= 4(-\qty{44.4}{}) + 3(-\qty{41.0}{}) + 2(\qty{0.4}{}) = -\qty{299.8}{}\ \mathrm{kJ/mol}, \\ \Delta S^\circ &= 4(-\qty{113.8}{}) + 3(-\qty{102.1}{}) + 2(-\qty{11.7}{}) - \qty{5.8}{} = -\qty{790.7}{}\ \mathrm{J/(mol\,K)}. \end{aligned} $$

$R\ln(10^{-6}) = -114{,}9$ J/(mol K). Vậy $T_\mathrm{m} = 299\,800/905{,}6 = 331{,}1$ K, tức 57,9 °C.

*ATATATAT* có bốn bậc AT và ba bậc TA. Làm như trên, ta được nhiệt −191,5 kJ/mol và entropy −580,3 J/(mol K), nên $T_\mathrm{m} = 191\,500/695{,}2 = 275{,}5$ K, tức 2,3 °C.

*So với điều bạn đoán.* Chênh lệch là 56 độ, chỉ vì loại chữ này thay cho loại chữ kia. *Kiểm tra.* Có phải do liên kết hydrogen không? CG có ba và AT có hai. Nhưng GGGGCCCC có số liên kết hydrogen đúng bằng CGCGCGCG, mà nó nóng chảy ở 50,2 °C. Thứ tự các chữ cũng quan trọng, và chỉ các bậc mới biết thứ tự ấy.
:::

::: figure fig:dna-slide {fig=b1-12-slide-the-sequence interactive=slide-the-sequence width=1}
Sự nóng chảy của sáu chuỗi xoắn ngắn. Các mạch do chúng tôi tự đặt ra cho trang này. Trên màn hình, bạn chọn một mạch, thay đổi lượng của nó, và đọc nhiệt độ nóng chảy.
:::

Chuỗi xoắn dài nóng chảy ở nhiệt độ cao hơn, vì phần tốn ở hai đầu được chia cho nhiều cặp hơn. Chúng cũng nóng chảy trong một khoảng hẹp. Với một nghìn cặp, một thay đổi nhỏ của nhiệt độ được nhân lên một nghìn lần trong tổng.

## Muối giữ các điện tích {#sec:dna-salt}

Hãy đặt một chuỗi kép vào nước tinh khiết, và nó rời ra ở một nhiệt độ thấp hơn nhiều. Vì sao? Mỗi mạch mang một điện tích âm ở mỗi chữ. Cứ 0,332 nm chuỗi kép lại có hai điện tích, tức sáu điện tích trên mỗi nanômét. Chúng đẩy nhau, cả dọc theo mạch lẫn ngang qua các rãnh.

::: figure fig:dna-salt {fig=b1-12-salt-holds-charges width=1}
Một đoạn chuỗi kép nhìn từ đầu, trong ít muối và trong nhiều muối. Quanh các phosphate mang điện âm có nhiều ion dương hơn ion âm. Khi có nhiều muối hơn, đám mây này dày hơn và gần hơn, và mỗi mạch bớt thấy điện tích của mạch kia.
:::

Muối giúp được. Các ion dương như $\ce{Na+}$ tụ quanh chuỗi, và đám mây của chúng che bớt điện tích. Trang nói về ánh sáng ở trên có cho một quy tắc: muối gồm các ion mang một điện tích, khi nhiều lên mười lần, làm $T_\mathrm{m}$ tăng khoảng 16,6 độ [@wikipediahyperchromicity2026]. Quy tắc này đúng cho chuỗi dài, và không đúng cho mọi lượng muối. Bảng ở trên dành cho nhiều muối, nên trong nước muối loãng mọi chuỗi xoắn của nó đều nóng chảy sớm hơn.

Trong tế bào, điện tích được các ion che, và cũng được che bởi những protein đầy mạch bên mang điện dương. Đó là câu hỏi của @sec:dna-packing.

::: check chk:dna-first-to-melt
@fig:dna-first-to-melt có ba đường nóng chảy P, Q và R. Các chuỗi xoắn là ACGTACGT, AAAATTTT và CGCGAATTCGCG, tất cả ở 1 µmol/L và trong cùng một lượng muối.

1. Đường nào thuộc về chuỗi xoắn nào? Bạn không cần tính tổng, chỉ cần hai lí do.
2. Hãy đọc ba nhiệt độ nóng chảy.
3. Đường nào dời sang trái khi bạn lấy lượng mạch ít đi mười lần?
4. Có người đo lại đường Q trong nước ít muối hơn. Nó dời về phía nào, và vì sao?
:::

::: figure fig:dna-first-to-melt {fig=b1-12-check-first-to-melt width=1}
Cho @chk:dna-first-to-melt. Ba đường cong tính ra. Các mạch do chúng tôi tự đặt ra, trừ mạch cuối, là mạch của 1BNA.
:::
