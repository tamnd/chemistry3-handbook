---
title: Khép vòng
source: content/F4-the-language-of-chemistry-names-formulas-and-structures/12-lines-for-computers/03-close-the-ring.md
source_hash: 328a764e
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy đặt ngón tay lên một carbon bất kì của cyclohexane rồi bắt đầu đi. Sau sáu bước, bạn đứng lại đúng chỗ xuất phát. Carbon thứ nhất đã có trên giấy, mà lại không có kí tự nào để nói *vẫn là nguyên tử này*. Viết thêm một `C` mới thì bạn đã thêm một nguyên tử không có thật. Dừng lại trước đó thì `CCCCCC` là hexane, một mạch hở.

Người bạn ở đầu dây bên kia cũng gặp chỗ khó ấy, và một từ đã gỡ được nó: một con số.

## Một chỗ cắt và một con số {#sec:smi-ring}

Hãy tưởng tượng một chiếc kéo cắt vòng ở một liên kết, như trong @fig:smi-cut. Cái còn lại là một mạch, mà mạch thì bạn viết được. Chỗ cắt không được để mất, nên hai đầu của nó mang cùng một số.

::: figure fig:smi-cut {fig=f4-12-cut-the-ring width=1}
Cyclohexane. Một liên kết bị cắt, đường đi vòng quanh, và hai đầu của chỗ cắt mang cùng một số.
:::

::: definition def:smi-ring-number (Số khép vòng) {lean="none: một quy tắc viết"}
Một chữ số đứng sau một nguyên tử trong SMILES là một *số khép vòng*. Hai nguyên tử có cùng số khép vòng thì nối với nhau bằng một liên kết, như thể chúng đứng cạnh nhau.
:::

Vậy cyclohexane là `C1CCCCC1`. Chữ số thuộc về chữ cái đứng trước nó. Nó không đếm gì cả, và nó không nói nguyên tử nào đứng đầu. Nó là một cái nhãn, giống như hai nửa của một tấm vé xé đôi: tìm hai nửa khớp nhau rồi ghép lại.

Chỗ cắt không làm mất gì. Liên kết ở chỗ cắt cũng là một liên kết như các liên kết kia, nên carbon ở mỗi đầu vẫn có hai láng giềng carbon và hai hydrogen.

Cần bao nhiêu chỗ cắt? Hãy nhìn số nguyên tử và số liên kết. Một đường đi qua $n$ nguyên tử thì đi dọc $n - 1$ liên kết, vì cứ thêm một nguyên tử là thêm một bước. Mọi liên kết còn lại phải là chỗ cắt. Aspirin có 13 nguyên tử và 13 liên kết, nên cần $13 - 12 = 1$ chỗ cắt. Naphthalene có 10 nguyên tử và 11 liên kết, nên cần hai, và @fig:smi-two-rings cho thấy chúng có thể nằm ở đâu.

::: figure fig:smi-two-rings {fig=f4-12-two-rings-two-numbers width=1}
Naphthalene, `C1=CC=C2C=CC=CC2=C1`. Chỗ cắt thứ nhất khép đường viền ngoài, chỗ cắt thứ hai là liên kết chung của hai vòng.
:::

Hai thói quen giúp một dòng dễ đọc hơn. Nếu được thì cắt ở một liên kết đơn, vì khi đó ở chỗ cắt không cần dấu liên kết. Và khi một số đã làm xong việc, bạn được dùng lại nó. Dòng `C1CC1C1CC1` có hai vòng ba carbon, hết vòng này đến vòng kia, và cả hai đều dùng số 1.

::: pitfall
Hai chữ số đứng sau một chữ cái là hai số khác nhau. Trong `C12`, carbon giữ một đầu của chỗ cắt 1 và một đầu của chỗ cắt 2. Với số khép vòng lớn hơn 9, bạn viết `%` ở trước, như trong `C%12`, nhưng chỉ cần đến nó khi có nhiều chỗ cắt cùng mở một lúc đến mức hết chữ số.
:::

::: example ex:smi-caffeine (Dòng của cuộc điện thoại)
Caffeine có 14 nguyên tử và 15 liên kết. Đường đi dùng 13 liên kết, vậy có hai chỗ cắt. @fig:smi-caffeine có cả đường đi.

*Bắt đầu.* Một nhóm methyl, `C`, rồi đến nitơ mà nó gắn vào. Nitơ này sẽ là một đầu của chỗ cắt, nên nó là `N1`.

*Quanh vòng nhỏ.* `C=N` và `C2=C1`. Ở đây có hai chữ số. Carbon thứ nhất mở chỗ cắt 2. Carbon tiếp theo đóng chỗ cắt 1: nó nối với nitơ đầu tiên, và vòng năm đã trọn.

*Quanh vòng lớn.* `C(=O)N` là một carbon có một oxygen ở bên cạnh, rồi một nitơ. Nitơ ấy có một lối rẽ dài, `(C(=O)N2C)`: một carbon với oxygen của nó, một nitơ đóng chỗ cắt 2, và nhóm methyl trên nitơ này. Vòng sáu đã trọn.

*Trở về nitơ thứ hai* thì còn một nguyên tử, là nhóm methyl của nó, `C`. Tất cả ghép lại: `CN1C=NC2=C1C(=O)N(C(=O)N2C)C`.
:::

::: figure fig:smi-caffeine {fig=f4-12-caffeine-walk width=1 interactive=line-to-drawing}
Đường đi qua caffeine với hai chỗ cắt. Các số ở dưới dòng đếm các nguyên tử.
:::

## Những chữ cái nhỏ {#sec:smi-small}

Cuối Mục 12.1 còn để lại một chỗ khó. Các liên kết đôi của vòng benzene vẽ được theo hai cách, và không nên bắt ai phải chọn. Hình vẽ cũng gặp chỗ khó ấy, và @sec:ske-circle có một lời giải lâu đời cho nó, là vòng tròn. Trong một dòng, lời giải là chữ cái viết nhỏ.

Một chữ `c` nhỏ là một carbon trong một vòng kiểu benzene. Benzene là `c1ccccc1`. Giữa hai chữ nhỏ bạn không viết dấu nào cho liên kết, vì không dấu nào đúng cả: liên kết ấy không phải đơn cũng không phải đôi, và cả sáu liên kết đều như nhau.

Hãy cẩn thận với hydrogen. Mỗi carbon của một vòng như thế có ba láng giềng. Hai láng giềng ở trong vòng, còn láng giềng thứ ba là hydrogen, trừ khi bạn viết một nguyên tử khác. @fig:smi-small đặt hai vòng sáu cạnh nhau.

::: figure fig:smi-small {fig=f4-12-small-letters width=1}
Vẫn những kí tự ấy, viết chữ lớn và viết chữ nhỏ. Chỗ khác nhau này làm chênh sáu hydrogen.
:::

::: example ex:smi-small-letter (Chữ lớn hay chữ nhỏ)
`C1CCCCC1` có sáu carbon, mỗi carbon có hai liên kết trong vòng. Mỗi carbon cần thêm hai hydrogen, nên công thức là $\ce{C6H12}$. Đó là cyclohexane.

`c1ccccc1` có sáu carbon của một vòng benzene, mỗi carbon có một hydrogen. Công thức là $\ce{C6H6}$, benzene.

Khác nhau chỉ ở chỗ bạn có giữ phím Shift hay không.
:::

::: example ex:smi-toluene (Hai dòng cho toluene)
Toluene là benzene có thêm một nhóm methyl. Bắt đầu từ ngoài vòng thì dòng là `Cc1ccccc1`. Chữ nhỏ thứ nhất có ba láng giềng là carbon, nên nó không mang hydrogen. Bắt đầu trong vòng, ngay cạnh nguyên tử mang nhóm methyl, thì bạn viết `c1ccccc1C`.

Bạn có thấy vì sao chữ `C` cuối gắn vào nguyên tử cuối của vòng mà không gắn vào nguyên tử đầu không? Sau chữ số, bạn vẫn đứng ở nguyên tử thứ sáu của vòng. Chữ số thêm một liên kết, nó không đưa bạn đi đâu cả.
:::

Những vòng nào được viết chữ nhỏ? Các vòng benzene, và những vòng như vòng của pyridine, `n1ccccc1`, trong đó một nitơ thay chỗ một carbon. Với các vòng khác, các chương trình theo một quy tắc về electron mà bạn sẽ gặp ở Tập O2, và không phải chương trình nào cũng vạch ranh giới ở cùng một chỗ. Bạn không cần lo về chuyện này. Chữ lớn cùng với `=` thì đúng cho mọi vòng, bản mô tả OpenSMILES cũng nói như vậy [@opensmiles2016], nên aspirin có thể là `CC(=O)Oc1ccccc1C(=O)O` hoặc `CC(=O)OC1=CC=CC=C1C(=O)O`.

::: remark
Đôi khi hai vòng benzene nối với nhau bằng một liên kết đơn, như trong biphenyl. Khi đó hai chữ nhỏ đứng cạnh nhau mà không ở chung một vòng. Ở đây bạn phải viết dấu của liên kết đơn, và đây là chỗ duy nhất bắt buộc như thế: `c1ccccc1-c1ccccc1`.
:::

## Ba trăm dòng cho một viên thuốc {#sec:smi-many}

Ethanol có bốn dòng. Aspirin có bao nhiêu? Hãy đoán trước khi nhìn @fig:smi-many.

::: figure fig:smi-many {fig=f4-12-aspirin-many-lines width=1}
Mỗi ô vuông là một dòng đúng, không có kí tự thừa. Một chương trình đã tạo ra mọi đường đi qua mỗi phân tử rồi đếm, với chữ nhỏ cho các vòng.
:::

Phân tử dài hơn thì có nhiều chỗ để bắt đầu hơn và nhiều ngã rẽ hơn, mà ở mỗi ngã rẽ số lựa chọn lại nhân lên. Aspirin có 304 dòng, còn với caffeine thì số đếm vượt quá một nghìn. (Nếu cho phép cả chữ lớn lẫn chữ nhỏ thì còn nhiều hơn.)

Điều này gây khó cho một bộ sưu tập 119 triệu hợp chất. Nếu hai người gửi aspirin đến bằng hai dòng khác nhau, chương trình phải nhận ra đó là một hợp chất. Vậy nó cần một quy trình: đánh số các nguyên tử theo một quy tắc cố định, bắt đầu ở nguyên tử số một, và ở mỗi ngã rẽ lần nào cũng đi cùng một hướng. Dòng thu được gọi là *SMILES chính tắc*. Dù bạn đưa dòng nào của aspirin cho chương trình RDKit 2026.09.3, nó luôn viết `CC(=O)Oc1ccccc1C(=O)O`.

Chỗ vướng nằm ở chữ *một* trong "một quy trình". Có nhiều chương trình, và mỗi chương trình có quy trình riêng. Trên trang aspirin của PubChem có dòng `CC(=O)OC1=CC=CC=C1C(=O)O` [@pubchem2026]. Cả hai dòng đều đúng và cả hai đều chính tắc, mỗi dòng đối với chương trình của nó. Vậy bạn được so các dòng chính tắc của cùng một chương trình, và không bao giờ so dòng của hai chương trình. Mục 12.5 kể các nhà hoá học đã thoát ra khỏi chuyện này thế nào.

## Khi một dòng bị hỏng {#sec:smi-breaks}

Sớm muộn gì bạn cũng viết sai một dòng. Có những lỗi làm cho dòng không còn nghĩa gì, và chương trình sẽ báo cho bạn. @fig:smi-breaks có sáu lỗi như thế.

::: figure fig:smi-breaks {fig=f4-12-line-breaks width=1}
Sáu dòng mà RDKit không chịu đọc. Dấu trong hình cho biết phải nhìn vào đâu.
:::

Lỗi nguy hiểm là những lỗi còn lại: dòng thì đúng mà lại là một phân tử khác. Bỏ quên chữ `C` cuối trong dòng của caffeine, bạn có `CN1C=NC2=C1C(=O)N(C(=O)N2C)`. Chương trình đọc nó mà không báo gì. Đó là theobromine, một chất đắng của ca cao [@pubchem2026]. Vì vậy, viết xong một dòng thì lúc nào cũng nên tự đọc nó ngược lại thành hình vẽ.

::: check chk:cuts
1. Một dòng cho menthol cần mấy số khép vòng? Menthol có 11 nguyên tử khác hydrogen và 11 liên kết giữa chúng.
2. Vẽ `C1CCC=CC1`. Công thức của nó là gì?
3. Bạn của bạn viết `Cc1ccccc1` mà dùng chữ lớn ở mọi chỗ, thành `CC1CCCCC1`. Bây giờ đó là phân tử nào, và nó thêm mấy hydrogen?
4. `C1CC1CC` có cùng phân tử với `CCC1CC1` không?
:::
