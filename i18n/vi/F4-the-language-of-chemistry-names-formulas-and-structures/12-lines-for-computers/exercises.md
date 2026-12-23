---
title: Bài tập
source: content/F4-the-language-of-chemistry-names-formulas-and-structures/12-lines-for-computers/exercises.md
source_hash: d3523fbe
translator: agent:vi-2026-12
reviewed_by: ""
---

Một sao là bước đầu tiên. Hai sao cần hai ý. Ba sao có thể mất cả một buổi tối. Trước hết hãy làm bằng bút chì. Nếu bạn có một chương trình hay một trang web vẽ được phân tử từ một dòng, hãy dùng nó để kiểm tra sau khi làm, đừng dùng trước.

## Những bước đầu tiên

::: exercise exr:smi-draw {level=1 kind=data views=true}
Vẽ khung phân tử cho mỗi dòng trong mười dòng ở @fig:smi-problem-lines. Chất nào có trong sữa đã chua, và chất nào là một vòng mà không có chữ nhỏ?
:::

::: figure fig:smi-problem-lines {fig=f4-12-problem-ten-lines width=1}
Dùng cho @exr:smi-draw. Mười dòng và mười chỗ trống.
:::

::: exercise exr:smi-write {level=1 kind=data views=true}
Viết một dòng cho mỗi phân tử trong sáu phân tử ở @fig:smi-problem-drawings. Trước khi xem lời giải, hãy lật trang này lại và vẽ từng phân tử từ chính dòng của bạn.
:::

::: figure fig:smi-problem-drawings {fig=f4-12-problem-six-drawings width=1}
Dùng cho @exr:smi-write. Hãy để ý liên kết đôi có hai phía ở (e), và cây cầu bắc qua vòng ở (f).
:::

::: exercise exr:smi-formula {level=1 kind=computation}
Cho biết công thức phân tử, kể cả mọi hydrogen: (a) `OO`, (b) `O=C=O`, (c) `C=CC=C`, (d) `CSC`, (e) `N`, (f) `[Ca+2].[O-]C(=O)[O-]`.
:::

::: exercise exr:smi-cuts {level=1 kind=computation}
Một dòng cần mấy số khép vòng cho (a) ibuprofen, 15 nguyên tử và 15 liên kết, (b) đường ăn, 23 nguyên tử và 24 liên kết, (c) một hình lập phương có một carbon ở mỗi đỉnh? Các hydrogen không được đếm. Vì sao câu trả lời không tuỳ vào chỗ bạn bắt đầu?
:::

::: exercise exr:smi-digit {level=1 kind=computation}
Ba cái nhãn bị rách mất chữ số cuối: urea 57-13-?, vitamin C 50-81-?, vanillin 121-33-?. Hãy tính chữ số ấy.
:::

::: exercise exr:smi-keys {level=1 kind=data}
@fig:smi-problem-keys có sáu cặp khoá. Với mỗi cặp, hãy nói các chữ cái cho bạn biết điều gì: cùng một hình vẽ, khác tay hoặc khác phía, khác số $\ce{H+}$, hay là phân tử khác. Ở cặp nào có một nguồn đã để ngỏ một điều?
:::

::: figure fig:smi-problem-keys {fig=f4-12-problem-keys width=1}
Dùng cho @exr:smi-keys. Các phần của hai khoá đứng thẳng hàng với nhau.
:::

## Hai ý cùng một lúc

::: exercise exr:smi-same {level=2 kind=computation}
Mười hai dòng ở @fig:smi-problem-same đều có công thức $\ce{C4H10O}$. Chúng là bao nhiêu phân tử khác nhau? Hãy xếp các dòng thành nhóm.
:::

::: figure fig:smi-problem-same {fig=f4-12-problem-same-molecule-lines width=1}
Dùng cho @exr:smi-same. Mười hai dòng, nhưng ít phân tử hơn.
:::

::: exercise exr:smi-mend {level=2 kind=data}
Mỗi dòng ở @fig:smi-problem-broken có một lỗi. Ở trên dòng là chất mà người viết muốn nói đến. Hãy sửa các dòng. Có hai dòng mà chương trình đọc không hề báo lỗi. Đó là hai dòng nào, và khi chưa sửa thì chúng là những phân tử nào?
:::

::: figure fig:smi-problem-broken {fig=f4-12-problem-broken-lines width=1}
Dùng cho @exr:smi-mend. Năm dòng, mỗi dòng một lỗi.
:::

::: exercise exr:smi-inchi {level=2 kind=derivation}
Hãy tự tay dựng InChI của propan-2-ol. Chương trình đặt số 1 và 2 cho hai carbon ở hai đầu, 3 cho carbon ở giữa và 4 cho oxygen. Viết công thức, các liên kết và các hydrogen. Trong lớp hydrogen, những nguyên tử có một H đứng trước.
:::

::: exercise exr:smi-read-inchi {level=2 kind=computation}
Vẽ ba chất này: (a) `InChI=1S/C4H10/c1-4(2)3/h4H,1-3H3`, (b) `InChI=1S/CH4N2O/c2-1(3)4/h(H4,2,3,4)`, (c) `InChI=1S/C7H8O/c8-6-7-4-2-1-3-5-7/h1-5,8H,6H2`. Liên kết đôi của (b) ở đâu, và làm sao bạn biết?
:::

::: exercise exr:smi-hand {level=2 kind=data views=true}
Vẽ mỗi chất sau đây có nét nêm, và cho biết *R* hay *S* theo các quy tắc của Chương 11: (a) `OC(=O)[C@H](O)C`, (b) `N[C@@H](CO)C(=O)O`, (c) `N[C@@H](CS)C(=O)O`, (d) `OC[C@@H](O)C`.

Dòng (b) và dòng (c) có cùng những dấu ở cùng những chỗ. Chúng có cùng chữ cái không?
:::

::: exercise exr:smi-powder {level=2 kind=context}
Hai cửa hàng bán một thứ bột màu đỏ. Cả hai ghi số CAS 1309-37-1. Một bên ghi khoá JEIPFZHSYJVQDO-UHFFFAOYSA-N, bên kia ghi LIKBJVNGSGBSGK-UHFFFAOYSA-N. Một đồng nghiệp nói rằng có một cửa hàng bán nhầm bột. Bạn trả lời thế nào, và bạn hỏi hai cửa hàng điều gì?
:::

::: exercise exr:smi-sheet {level=2 kind=data}
@fig:smi-problem-sheet là một phần của bảng dữ liệu an toàn cho một loại nước lau kính, do chúng tôi đặt ra. Kiểm tra ba số CAS bằng chữ số cuối. Sau đó tra những số đạt trên các trang của PubChem. Tờ giấy này sai ở đâu? Với bài này bạn không cần cái chai nào, chỉ cần các con số.
:::

::: figure fig:smi-problem-sheet {fig=f4-12-problem-data-sheet width=1}
Dùng cho @exr:smi-sheet. Sản phẩm này và hãng làm ra nó không có thật.
:::

## Cho một buổi tối dài

::: exercise exr:smi-count {level=3 kind=derivation}
Đếm các dòng không có kí tự thừa của propane, của butane và của 2-methylpropane, như ở @ex:smi-ethanol. Sau đó chứng tỏ rằng một mạch $n$ carbon không nhánh, với $n$ ít nhất là 2, có $n - 1$ dòng.
:::

::: exercise exr:smi-jump {level=3 kind=derivation}
Đôi khi người ta gõ đảo hai chữ số không đứng liền nhau mà cách nhau một chữ số, chẳng hạn 58-08-2 thành 08-58-2. Hãy chỉ ra chữ số kiểm tra bỏ lọt những lần đổi chỗ nào thuộc loại này. Sau đó tìm một lần như thế trong số của aspirin, 50-78-2, hoặc chứng tỏ rằng không có. Để yên chữ số kiểm tra ở chỗ của nó.
:::

::: exercise exr:smi-short-key {level=3 kind=estimation}
Có người thấy InChIKey quá dài và chỉ giữ mười chữ cái đầu. Hãy ước lượng: khi ấy trong 119 triệu hợp chất của PubChem có bao nhiêu cặp tình cờ trùng nhau? Coi như ở chỗ nào cả 26 chữ cái cũng có khả năng như nhau. Mười chữ cái có đủ không?
:::

::: exercise exr:smi-time {level=3 kind=estimation}
Một chương trình đơn giản tìm cách đánh số tốt nhất cho một phân tử bằng cách thử tất cả, mỗi giây một triệu cách. Nó cần bao lâu cho ethanol, cho aspirin có 13 nguyên tử, cho caffeine có 14, và cho một phân tử có 20? Kết quả cho biết gì về cách chương trình InChI phải làm việc?
:::

::: exercise exr:smi-limits {level=3 kind=context}
Với aspirin, một danh sách nguyên tử và liên kết là đủ. Hãy thử lập *một* danh sách như thế cho mỗi thứ trong năm thứ dưới đây. Chỗ nào không ổn, và bạn sẽ viết gì lên nhãn để thay vào? Đó là (a) giấm, (b) chất dẻo polyethene, (c) muối ăn, (d) thép, (e) glucose trong nước.
:::
