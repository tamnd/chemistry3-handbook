---
title: Vừa đi vừa viết
source: content/F4-the-language-of-chemistry-names-formulas-and-structures/12-lines-for-computers/02-walk-and-write.md
source_hash: 10741968
translator: agent:vi-2026-12
reviewed_by: ""
---

Hai danh sách cho 13 nguyên tử của aspirin chiếm hết nửa trang, mà phần lớn chỗ là để ghi số. Riêng câu *nguyên tử 1 liên kết với nguyên tử 2* đã dài chín tiếng. Có cách nào ngắn hơn để nói rằng hai nguyên tử là láng giềng không?

Có: viết chúng cạnh nhau.

Hãy đặt ngón tay lên carbon ở đầu ethanol rồi đi theo các liên kết đến oxygen, như trong @fig:smi-walk. Gặp nguyên tử nào thì viết nguyên tử ấy: C, C, O. Các chữ cái đứng theo thứ tự đường đi của bạn, nên láng giềng trên giấy cũng là láng giềng trong phân tử. Các số đã biến mất, vì chỗ đứng trong dòng làm thay việc của chúng.

::: figure fig:smi-walk {fig=f4-12-a-walk-through-ethanol width=0.85}
Một đường đi qua ethanol. Các số đếm bước chân của bạn, và không ai phải viết chúng ra.
:::

::: definition def:smi-smiles (SMILES) {lean="none: một quy tắc viết"}
**Cách viết một dòng** ghi một phân tử thành một dòng gồm những kí tự thông thường. Trong cách viết một dòng có tên *SMILES*, dòng ấy là một đường đi qua đồ thị phân tử:

- Gặp nguyên tử nào lần đầu thì viết kí hiệu của nguyên tử ấy. Bỏ qua các hydrogen.
- Hai nguyên tử đứng cạnh nhau trong dòng thì nối với nhau bằng liên kết đơn. Với liên kết đôi, viết `=` ở giữa, và với liên kết ba, viết `#`.
- Khi đường đi chia nhánh, đặt lối rẽ vào ngoặc tròn. Sau ngoặc đóng, bạn trở về nguyên tử đứng ngay trước ngoặc mở.
:::

SMILES viết tắt từ Simplified Molecular Input Line Entry System, nghĩa là "hệ thống dòng đơn giản để nhập phân tử". David Weininger bắt đầu làm ra nó trong những năm 1980, tại một phòng thí nghiệm của Cơ quan Bảo vệ Môi trường Mỹ ở Duluth, bang Minnesota [@wikipediasmiles2026], và mô tả nó trong một bài báo năm 1988 [@weininger1988]. Từ năm 2007 còn có một bản mô tả mở mà ai cũng đọc được, tên là OpenSMILES, và chương này theo bản ấy [@opensmiles2016].

## Bắt đầu ở đâu cũng được {#sec:smi-start}

Quy tắc không nói đường đi bắt đầu từ đâu. @fig:smi-four có mọi đường đi qua ethanol. Bạn có thể bắt đầu ở đầu carbon hoặc ở oxygen. Bạn cũng có thể bắt đầu ở giữa. Khi đó đường chia nhánh ngay lập tức, và một trong hai hướng thành lối rẽ.

::: figure fig:smi-four {fig=f4-12-four-lines-one-molecule width=1}
Bốn đường đi qua một phân tử, và bốn dòng. Các số đếm bước của từng đường.
:::

::: example ex:smi-ethanol (Bốn dòng cho ethanol)
Bắt đầu từ carbon ở đầu thì bạn viết `CCO`. Bắt đầu từ oxygen thì bạn viết `OCC`. Bắt đầu từ carbon ở giữa thì bạn phải chọn. Nếu ghé oxygen trước, quay về rồi đi tiếp đến carbon kia, dòng là `C(O)C`. Nếu ghé carbon trước, dòng là `C(C)O`.

Không có đường đi thứ năm. Vậy ethanol có bốn dòng, và dòng nào cũng đúng. (Ở đây chúng tôi chỉ đếm những dòng không có kí tự thừa. Bạn cũng có thể viết mỗi liên kết đơn là `-`, nhưng hầu như không ai làm thế.) Nếu bạn đã đoán là một, có lẽ bạn nghĩ đến công thức phân tử, và công thức phân tử thì đúng là mỗi phân tử chỉ có một.

Làm sao biết `OCC` và `C(C)O` là cùng một phân tử? Hãy vẽ cả hai. Ở hình nào bạn cũng thấy một oxygen nối với một carbon, và carbon ấy nối với carbon kia.
:::

Cách viết ngắn cũng có mặt trái. Một dòng thì dễ đọc, dễ viết, nhưng hai người có thể viết hai dòng cho một phân tử. Khi so hai dòng, hãy so phân tử, đừng so chữ.

## Đi rồi về {#sec:smi-branch}

Ở nhiều nước, loại cồn dùng để sát khuẩn ngoài da là propan-2-ol. Carbon ở giữa của nó có ba láng giềng, nên đường đi nào cũng phải có một lối rẽ ở đâu đó. @fig:smi-side lấy oxygen làm lối rẽ: `CC(O)C`. Nếu không có ngoặc, `CCOC` nói rằng carbon cuối nối với oxygen, và đó là một phân tử khác.

::: figure fig:smi-side {fig=f4-12-side-trip width=0.85}
Propan-2-ol. Ngoặc mở nói *hãy nhớ chỗ này*, ngoặc đóng nói *hãy trở về chỗ ấy*.
:::

Hướng cuối cùng rời một nguyên tử không bao giờ cần ngoặc, vì bạn không quay về nữa. Còn để nhánh nào làm hướng cuối thì tuỳ bạn. `CC(C)O` cũng tốt như `CC(O)C`.

Một nguyên tử có thể có nhiều lối rẽ, và trong một lối rẽ lại có thể có lối rẽ khác. @fig:smi-trips đọc từng bước một dòng có ba ngoặc. Hai ngoặc trong số đó đứng cạnh nhau, `C(C)(C)C`, và cả hai đều thuộc về cùng một carbon.

::: figure fig:smi-trips {fig=f4-12-two-side-trips width=1}
Đọc `CC(C)CC(C)(C)C`. Sau mỗi ngoặc đóng, bạn lại đứng ở nguyên tử ngay trước ngoặc mở. Phân tử này là 2,2,4-trimethylpentane.
:::

## Liên kết đôi và liên kết ba {#sec:smi-bonds}

Dấu của liên kết đứng giữa hai nguyên tử, sát nguyên tử thứ hai. Trong @fig:smi-bonds bạn thấy nó cả ở trong ngoặc: ở acetic acid, `CC(=O)O`, lối đến oxygen thứ nhất là liên kết đôi, lối đến oxygen thứ hai là liên kết đơn. Dấu nằm trong ngoặc, vì nó thuộc về lối rẽ.

::: figure fig:smi-bonds {fig=f4-12-bond-signs width=1}
Không có dấu, `=` và `#`. Khi giữa hai chữ cái không có gì, hãy đọc thầm là *đơn*.
:::

::: example ex:smi-glycerol (Từ hình vẽ đến dòng, rồi trở lại)
Glycerol có một mạch ba carbon, mỗi carbon mang một nhóm OH.

*Lượt đi.* Bắt đầu ở một oxygen ngoài cùng và đi dọc mạch: `OCC`. Bây giờ bạn đứng ở carbon giữa. Oxygen của nó là một lối rẽ, `(O)`. Rồi đi tiếp đến carbon cuối và oxygen của nó, `CO`. Dòng là `OCC(O)CO`.

*Lượt về.* Đọc dòng ấy như thể bạn chưa từng thấy hình vẽ. Có sáu chữ cái: ba carbon và ba oxygen. Ngoặc treo một oxygen vào carbon thứ hai. Hydrogen thì suy ra từ các liên kết: carbon thứ nhất có hai liên kết nên nhận hai, carbon thứ hai có ba liên kết nên nhận một, carbon thứ ba nhận hai, và mỗi oxygen nhận một. Đó là $\ce{C3H8O3}$, và đúng là glycerol.

*Thử lại bằng công thức.* Cách này phát hiện được một ngoặc bị quên hay một chữ cái thừa. Nó không phát hiện được một nguyên tử đặt sai chỗ, nên hãy nhìn cả các láng giềng nữa.
:::

## Những chữ cái tự mang hydrogen {#sec:smi-hydrogen}

Bạn đã dùng quy tắc cho hydrogen mà chưa ai nói ra. Quy tắc là: người đọc thêm hydrogen vào một nguyên tử cho đến khi nó đủ số liên kết thường gặp. @fig:smi-fill ghi số ấy cho mười nguyên tố được phép đứng trong dòng bằng chữ cái trần. Nguyên tố nào có nhiều số thì người đọc lấy số nhỏ nhất mà vẫn đủ.

::: figure fig:smi-fill {fig=f4-12-hidden-hydrogen-rule width=1}
Số liên kết thường gặp của mười nguyên tố [@opensmiles2016]. Chữ cái trần thì được thêm hydrogen cho đủ.
:::

Vậy một dòng có thể chỉ gồm một chữ cái. `O` không phải là nguyên tử oxygen mà là nước. `C` là methane, và `N` là ammonia.

::: pitfall
`CO` không phải là carbon monoxide. Carbon có một liên kết đơn nên nhận ba hydrogen, oxygen nhận một: đó là $\ce{CH3OH}$, methanol. Trong dòng bạn không bao giờ thấy các hydrogen ấy, nhưng người đọc luôn thêm chúng vào.
:::

Nếu bạn không muốn được giúp như vậy thì sao? Khi đó nguyên tử vào trong ngoặc vuông, như ở @fig:smi-square. Bên trong ngoặc vuông không có gì được thêm vào. Bạn phải tự nói hết: hydrogen bằng chữ `H`, điện tích bằng dấu, và số khối đặt ở trước khi cần đến. Mọi nguyên tố ngoài mười nguyên tố kia cũng cần ngoặc vuông, nên một nguyên tử cobalt là `[Co]`.

::: figure fig:smi-square {fig=f4-12-when-square-brackets width=1}
Năm nguyên tử cần ngoặc vuông. Ba ion trong số đó có thể gặp ở các muối của Chương 3.
:::

Bạn đã gặp ngoặc vuông với hai nghĩa khác. Đặt quanh một công thức, nó có thể biểu diễn nồng độ, còn ở Chương 4 nó ôm một phức chất. Trong SMILES, nó ôm một nguyên tử.

Giữa các ion của một muối không có liên kết, nên không đường đi nào dẫn từ ion này sang ion kia. Lúc ấy một dấu chấm giúp bạn: nó nói *ở đây không có liên kết*, và một đường đi mới bắt đầu. Muối ăn là `[Na+].[Cl-]`, còn muối nở là `[Na+].OC(=O)[O-]`. Hãy đọc dòng thứ hai thật chậm. Ion hydrogencarbonate có một carbon ở giữa, với một nhóm OH, một liên kết đôi đến một oxygen, và một liên kết đơn đến oxygen mang điện tích.

::: check chk:walks
1. Vẽ `CCCCO`, `CC(C)CO` và `CCOCC`. Hai chất nào có cùng công thức, hay cả ba?
2. Viết hai dòng khác nhau cho acetic acid.
3. Phân tử `CC(C)(C)O` có mấy hydrogen?
4. Có người viết ammonium là `N+`. Sai ở đâu, và dòng đúng là gì?
5. `[Na]Cl` có phải là một dòng tốt cho muối ăn không? Nó nói điều gì?
:::
