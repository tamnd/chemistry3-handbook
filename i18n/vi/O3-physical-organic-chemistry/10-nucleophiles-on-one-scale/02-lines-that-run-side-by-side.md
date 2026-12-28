---
title: Những đường thẳng đi cạnh nhau
source: content/O3-physical-organic-chemistry/10-nucleophiles-on-one-scale/02-lines-that-run-side-by-side.md
source_hash: 3a2b7f94
translator: agent:vi-2026-12
reviewed_by: ""
---

Bây giờ hãy lần lượt lấy từng chất, mỗi chất với vài cation của họ ấy. Ta được một đống hằng số. Trong đống ấy có trật tự nào không?

## Hai mô hình, và mỗi mô hình dự đoán gì {#sec:may-two-models}

Hãy trở lại câu hỏi ở mục "Dự đoán". Một chất phản ứng với cation 1 nhanh gấp mười nghìn lần với cation 2. Trước khi nhìn số liệu, hãy để hai người lên tiếng.

*Người thứ nhất nói:* cation có cơn đói của nó, và đó là tính chất của cation. Vậy với chất nào cũng phải ra cùng một thừa số, mười nghìn lần, rồi lại mười nghìn lần. Khi ấy, trên đồ thị của $\lg k$, mọi chất cho những đường *song song tuyệt đối*. Calvin Ritchie đã đề nghị một quy tắc loại này năm 1972 [@wikipedianucleophile2026].

*Người thứ hai nói:* chất nhanh thì gì cũng lấy và hầu như không nhìn. Vậy chất càng nhanh, thừa số càng nhỏ. Trên đồ thị, các đường ở cao phải *thoải hơn* các đường ở thấp.

Bạn có thấy điều gì sẽ chứng tỏ từng người sai không? Hai đường có độ dốc khác nhau nhiều hơn sai số của chúng thì đánh đổ người thứ nhất. Một đường ở cao mà dốc bằng hoặc dốc hơn đường ở thấp thì bất lợi cho người thứ hai.

::: figure fig:may-lines {fig=o3-10-side-by-side-lines width=1}
Năm chất, với $\lg k$ theo cation. Các cation điềm tĩnh đứng bên trái, các cation nóng nảy đứng bên phải. Mỗi đường được vẽ từ hai con số của cơ sở dữ liệu, và các dấu chỉ vị trí sáu cation của @fig:may-family.
:::

@fig:may-lines cho mỗi người một chút lí. (Hai trong các chất ở đây được nhắc tên lần đầu. Styrene là một chất lỏng bắt lửa, gây kích ứng da và có thể gây chết người khi bị nuốt phải và lọt vào phổi. Propan-1-amine dễ cháy, ăn da và độc khi dính vào da [@pubchem2026]. Ở đây cũng vậy, chúng ta chỉ cần các con số.) Các đường cùng đi lên, vậy đúng là có một cơn đói thuộc về cation. Nhưng chúng không lên với cùng một nhịp. Các độ dốc đi từ 0,56 đến 0,95. Nếu từ cation này sang cation khác styrene được thêm mười nghìn lần thì propan-1-amine chỉ được thêm khoảng 230 lần.

Vậy người thứ hai đúng chăng? Amine nhanh nhất trong năm chất, và đường của nó thoải nhất. Nhưng hãy nhìn hai đường ở dưới cùng, rồi nhìn styrene với 0,95 và (*Z*)-but-2-ene với 1,09 trong bảng bên dưới. Độ dốc của mọi alkene này gần 1, còn độ dốc của các chất cho một *cặp electron riêng* thì gần 0,6. Có vẻ độ dốc liên quan đến loại cặp electron nhiều hơn đến tốc độ. Chúng ta sẽ quay lại điều này ở Mục 10.5.

## Ba con số {#sec:may-definitions}

Mỗi đường thẳng tả được bằng hai con số. Còn mỗi cation cần một con số để có chỗ của mình trên trục.

::: definition def:may-electrophilicity (Tính electrophile) {lean="none: một định nghĩa bằng phép đo"}
**Tính electrophile** $E$ của một cation là chỗ của nó trên một trục chung cho mọi chất cho, chọn sao cho với chất cho nào thì $\lg k$ cũng là một đường thẳng theo $E$. Cation có hai nhóm methoxyphenyl có $E = 0$. $E$ càng lớn, cation càng nóng nảy.
:::

::: definition def:may-nucleophilicity (Tính nucleophile) {lean="none: một định nghĩa bằng phép đo"}
Đường thẳng của một chất cho trong một dung môi đã chọn ở 20 °C có độ dốc $s_\mathrm{N}$, và nó cắt $\lg k = 0$ ở $E = -N$. Con số $N$ là **tính nucleophile** của chất ấy trong dung môi này.
:::

::: law law:may-equation (Phương trình Mayr) {evidence=lab:may-two-numbers lean="none: một quy tắc tìm ra bằng phép đo"}
Với một tác nhân nucleophile và một tác nhân electrophile, mà một hoặc cả hai phản ứng ở một nguyên tử carbon, ở 20 °C ta có
$$ \lg k = s_\mathrm{N}\,(N + E). $$ {#eq:may}
Ở đây $k$ tính bằng L/(mol s). Khi chất tham gia là chính dung môi, $k$ tính bằng s⁻¹.
:::

Đây là **phương trình Mayr**, còn gọi là phương trình Mayr và Patz theo bài báo năm 1994 đã đề nghị nó [@mayrpatz1994]. Ở đây $E$ không phải là năng lượng, tuy nó mang chữ cái ấy. Trong chương này nó luôn là con số không có đơn vị này.

::: figure fig:may-n-and-s {fig=o3-10-what-n-and-s-are width=1}
Hai con số của một chất cho là gì. $N$ nói đường thẳng cắt mức 0 ở đâu, tức là nói với những cation nào chất ấy vừa bắt đầu phản ứng ở một lít trên mol và giây. $s_\mathrm{N}$ nói từ đó đường thẳng lên dốc đến đâu.
:::

Vì sao là $N + E$, chứ không phải độ cao của đường thẳng ở $E = 0$ như trong phần lớn các phương trình loại này? Hãy nhìn @fig:may-n-and-s. Độ cao ở 0 có thể nằm rất xa mọi thứ đo được. Với amine, ta sẽ đọc ở $\lg k = 7{,}5$, còn với một chất chậm thì ở sâu dưới sàn. Chỗ cắt ở $\lg k = 0$ là nơi tốc độ dễ đo. Vậy $N$ ở lại gần số liệu [@mayr2012].

Ai quyết định rằng số 0 nằm đúng ở đó? Phải có người quyết định. Cation có hai nhóm methoxyphenyl được cho $E = 0$, và một alkene đơn giản được cho độ dốc 1 [@wikipedianucleophile2026]. Mọi con số khác suy ra từ các tốc độ.

| Chất | Trong | $N$ | $s_\mathrm{N}$ |
| ------------------------ | ------------------------ | ------------ | ------------ |
| (*Z*)-but-2-ene | dichloromethane | −2,44 | 1,09 |
| styrene | dichloromethane | 0,78 | 0,95 |
| methylenecyclopentane | dichloromethane | 2,82 | 0,90 |
| nước | nước | 5,20 | 0,89 |
| ethanol 80 % | chính nó | 6,68 | 0,85 |
| ion chloride | ethanol 80 % | 13,00 | 0,60 |
| propan-1-amine | nước | 13,33 | 0,56 |

Mọi con số lấy từ cơ sở dữ liệu của nhóm nghiên cứu ở Munich, ở 20 °C [@mayrdatabase2026]. "Ethanol 80 %" pha từ 80 phần thể tích ethanol và 20 phần nước, đo trước khi trộn. (*Z*)-But-2-ene là một chất khí cực kì dễ cháy, ethanol dễ cháy, và dichloromethane bị nghi gây ung thư [@pubchem2026]. Methylenecyclopentane cũng dễ cháy, và có thể gây chết người khi bị nuốt phải và lọt vào phổi [@nextsds2026].

## Một cái thước ngắn thành thước dài như thế nào {#sec:may-chain}

Có một điều nên làm bạn băn khoăn. Trong @fig:may-lines, styrene có hằng số $3 \times 10^{-5}$ với cation điềm tĩnh nhất. Một chất khác có hằng số trên $10^{9}$ với cation nóng nảy nhất. Không máy nào đo được cả hai. Và không chất nào đo được với *mọi* cation: các cation nóng nảy đã mất trước khi chất kia đến, còn các cation điềm tĩnh thì đợi hàng năm.

Bạn đã biết một lối ra từ Chương 4, nơi một chuỗi phẩm màu đưa một thang đi rất xa khỏi pH. Lối ra ấy lại có mặt ở đây.

::: figure fig:may-chain {fig=o3-10-chain-of-overlaps width=1}
Mô hình của chuỗi. Mỗi chất chỉ đo được với vài cation. Vì các chất kề nhau có chung cation, các mẩu ngắn ghép lại được thành một thang.
:::

Người ta đo chất yếu với các cation nóng nảy và chất mạnh với các cation điềm tĩnh. Ở giữa, chúng có chung vài cation. Các cation chung ấy cho biết hai mẩu nằm thế nào so với nhau. Rồi mọi con số, của tất cả các cation và tất cả các chất, được khớp cùng một lúc, sao cho tổng các độ lệch nhỏ nhất có thể. Với những cation *làm mốc* như thế, nhóm nghiên cứu phủ được 32 luỹ thừa của mười. Nói theo bài báo của họ, đó là từ phần tỉ giây đến $10^{15}$ năm [@mayr2012].

## Hai lần chạy cho một chất mới {#sec:may-new-partner}

Bây giờ các cation đã có con số của mình. Vì vậy một chất mới chẳng tốn bao nhiêu. Nó cần mấy lần chạy?

::: derivation der:may-two-runs (N và độ dốc từ hai hằng số) {lean="none: hai phương trình tuyến tính"}
Giả sử một chất có các hằng số $k_1$ và $k_2$ với các cation $E_1$ và $E_2$. Viết @eq:may hai lần:
$$ \lg k_1 = s_\mathrm{N}(N + E_1), \qquad \lg k_2 = s_\mathrm{N}(N + E_2). $$
Trừ đi, và $N$ biến mất:
$$ s_\mathrm{N} = \frac{\lg k_1 - \lg k_2}{E_1 - E_2}. $$ {#eq:may-s}
Đặt lại vào dòng đầu:
$$ N = \frac{\lg k_1}{s_\mathrm{N}} - E_1. $$ {#eq:may-n}
Hai lần chạy là đủ cho hai con số. Chúng không đủ để biết đường ấy có thẳng hay không.
:::

::: example ex:may-new-partner (Hai lần chạy với một pyridine)
*4-(Dimethylamino)pyridine, gọi tắt là DMAP, gây chết người khi tiếp xúc với da và độc khi nuốt phải [@pubchem2026]. Chúng ta chỉ cần hai tốc độ đã đo của nó. Trong acetonitrile, một chất lỏng dễ cháy và có hại khi hít hoặc nuốt phải, nó có $\lg k = 6{,}16$ với một cation có $E = -5{,}53$ và $\lg k = 3{,}77$ với một cation có $E = -9{,}45$ [@mayr2012]. Các con số của nó là gì?*

*Lời giải.* Từ @eq:may-s, $s_\mathrm{N} = (6{,}16 - 3{,}77)/(9{,}45 - 5{,}53) = 2{,}39/3{,}92 = 0{,}61$. Từ @eq:may-n, $N = 6{,}16/0{,}61 + 5{,}53 = 15{,}6$.

*Kiểm tra.* Cơ sở dữ liệu có 0,62 và 15,51, từ nhiều lần chạy hơn [@mayrdatabase2026]. Cách thứ hai là dự đoán một hằng số thứ ba. Với $E = -7{,}02$, các con số của chúng ta cho $\lg k = 0{,}61 \times 8{,}6 = 5{,}2$. Hình trong bài báo cho thấy 5,39. Đó là một thừa số 1,4 và không có gì phải xấu hổ.
:::

::: figure fig:may-two-runs {fig=o3-10-two-runs-one-partner width=1}
Hai lần chạy, một đường thẳng, và điều mà đường thẳng không biết. Nếu mỗi $\lg k$ có thể lệch 0,1 thì mọi đường trong chiếc quạt xám đều được phép. Giữa hai điểm, chiếc quạt hẹp, và ra ngoài thì nó xoè ra.
:::

Trong @fig:may-two-runs có sẵn lời khuyên cho phòng thí nghiệm. Hãy lấy hai cation nằm xa nhau. Và nếu được, hãy lấy thêm một cation thứ ba, cho câu hỏi duy nhất mà hai điểm không bao giờ trả lời: đó có phải là một đường thẳng không?

Trong bài thực hành trên giấy của chương này, bạn làm như thế với bảy hằng số đo được (@lab:may-two-numbers).

::: figure fig:may-check-place {fig=o3-10-check-place-a-partner width=1}
Một chất mô hình với hai lần chạy, cho @chk:may-place.
:::

::: check chk:may-place
1. Hãy đọc hai điểm trong @fig:may-check-place. $s_\mathrm{N}$ và $N$ của chất này là bao nhiêu?
2. Đường thẳng nói gì với cation có $E = -4{,}72$?
3. Có người chỉ đo một hằng số và lấy $s_\mathrm{N} = 0{,}6$ theo các chất tương tự. Với những cation mới nào thì thế là đủ tốt?
4. Hai chất có cùng $N$ nhưng khác độ dốc. Với cation nào chúng nhanh như nhau?
:::
