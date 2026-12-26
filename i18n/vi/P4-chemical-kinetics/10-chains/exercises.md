---
title: Bài tập
source: content/P4-chemical-kinetics/10-chains/exercises.md
source_hash: b20365e1
translator: agent:vi-2026-12
reviewed_by: ""
---

Một sao là bước đầu tiên. Hai sao cần hai ý, hoặc một đồ thị. Ba sao có thể mất cả một buổi tối, và bài nào trong số đó cũng có gợi ý trong phần lời giải. Hãy đoán đáp án trước khi tính, và viết điều bạn đoán ra. Các chất có tên A, B, X, Y và M là tự đặt ra, và các con số của chúng cũng vậy. Tất cả đều là việc làm trên giấy.

## Những bước đầu tiên

::: exercise exr:whl-name-the-steps {level=1 kind=context views=true}
Dầu bị hỏng trong không khí bằng một dây chuyền. RH là một phân tử dầu, và AH là một chất chống oxi hoá. Dấu chấm đánh dấu một hạt mang, nhưng trong các gốc tự do ở đây có một gốc quá lười để làm việc ấy.

- *(a)* $\ce{R^. + O2 -> ROO^.}$
- *(b)* $\ce{ROO^. + RH -> ROOH + R^.}$
- *(c)* $\ce{ROO^.}$ và $\ce{ROO^.}$ cho những phân tử không có dấu chấm
- *(d)* $\ce{ROO^. + AH -> ROOH + A^.}$
- *(e)* $\ce{ROOH -> RO^. + HO^.}$

Hãy gọi tên từng giai đoạn: khởi đầu, vòng quay, kết thúc, hay một hạt mang bị bắt. Sau đó vẽ bánh xe với (a) và (b), và đánh dấu cái gì đi vào, cái gì đi ra. Cuối cùng, vẽ một cái hộp có hai hạt mang, trước và sau giai đoạn (c). Vì sao dầu cũ, có nhiều ROOH trong nó, lại gặp nguy cơ lớn hơn dầu mới?
:::

::: exercise exr:whl-nine-times {level=1 kind=computation}
Một cái đèn khởi đầu một dây chuyền kết thúc theo cặp. Bạn lấy ánh sáng gấp chín. Tốc độ, số hạt mang và độ dài dây chuyền thay đổi thế nào? Cần bao nhiêu ánh sáng để đưa tốc độ ban đầu xuống còn một nửa?
:::

::: exercise exr:whl-account-of-iodine {level=1 kind=computation}
Iodine có quay được cùng cái bánh xe ấy không? Hãy lấy nhiệt tạo thành ở 25 °C, tính bằng kJ/mol: 106,76 cho một nguyên tử iodine, 218,00 cho một nguyên tử hydrogen, 62,42 cho khí iodine và 26,50 cho hydrogen iodide [@cox1989]. Hãy tính sự thay đổi của mỗi nửa vòng và tổng của chúng. Nửa đầu phải leo cao hơn so với bromine bao nhiêu (@fig:whl-account)? Nếu mọi thứ khác bằng nhau, điều đó làm vòng quay hiếm đi bao nhiêu lần ở 301 °C? Nó nói gì về định luật đơn giản của iodine?
:::

::: exercise exr:whl-length-from-rates {level=1 kind=computation}
Một chất khí tự đặt ra nuốt $\qty{2.0e-9}{mol}$ ánh sáng trong mỗi lít và mỗi giây, và mỗi gói ánh sáng mở một phân tử. Sản phẩm P đến với tốc độ $\qty{6.0e-7}{mol/(L.s)}$, và một vòng tạo ra hai P. Dây chuyền dài bao nhiêu? Mỗi hạt mang quay bao nhiêu vòng?
:::

## Hai ý cùng một lúc

::: exercise exr:whl-start-and-end {level=2 kind=derivation}
Hãy nhìn @eq:whl-1907 ở hai đầu của nó.

- *(a)* Định luật còn lại gì khi hầu như chưa có sản phẩm?
- *(b)* Còn lại gì khi bromide nhiều hơn hẳn mười lần bromine? Bây giờ bậc theo bromine là bao nhiêu?
- *(c)* Có nhiều hydrogen hơn bromine rất nhiều, nên gần cuối chỉ có bromine thay đổi. Hãy chứng tỏ rằng mỗi chu kì bán huỷ dài gấp $\sqrt{2}$ lần chu kì trước nó. Phản ứng có bao giờ quay đầu lại không?
:::

::: exercise exr:whl-count-the-starts {level=2 kind=estimation}
Một dây chuyền tự đặt ra chờ 100 phút khi trong nó có $\qty{2.0e-5}{mol/L}$ một chất ức chế. Sau thời gian chờ, nó chạy với tốc độ $\qty{5.0e-7}{mol/(L.s)}$. Hãy nhìn @fig:whl-waiting: độ dốc của một đường như thế nói gì? Hãy tìm tốc độ của các lần khởi đầu và độ dài dây chuyền. Với chất ức chế gấp ba thì thời gian chờ là bao lâu? Sau đó hãy đoán rồi tính xem có bao nhiêu hạt mang ra đời trong một giây ở một giọt 0,05 mL.
:::

::: exercise exr:whl-brake-from-two-pieces {level=2 kind=data}
Hãy lấy hằng số của phanh từ hai đoạn của dãy thứ nhất [@bodenstein1907]. Dãy này bắt đầu với $a$ = 0,5637 hydrogen và $b$ = 0,2947 bromine.

| Đoạn | từ $t$, min | đến $t$, min | từ $x$ | đến $x$ |
| --- | --- | --- | --- | --- |
| A | 0 | 14,5 | 0 | 0,0669 |
| B | 79,5 | 99,5 | 0,2093 | 0,2306 |

Hãy dùng đoạn A để tìm $k$, như thể chưa có phanh. Rồi từ đoạn B, hãy tìm con số đứng ở chỗ của số 10. (Mỗi $x$ cho hai bromide.) Con số của bạn thay đổi bao nhiêu nếu độ dốc của đoạn B sai 3 phần trăm? Điều này nói gì về hai chữ số 0 trong con số 5,00 của bài báo?
:::

::: exercise exr:whl-plastic {level=2 kind=derivation}
Một chất dẻo lớn lên bằng một dây chuyền (@fig:whl-problem-plastic-chain). Một chất mồi S rời thành hai gốc tự do với hằng số $k_\mathrm{d}$. Một gốc nhận hết phân tử nhỏ M này đến phân tử nhỏ M khác, lần nào cũng với $k_\mathrm{p}$, và nó vẫn là một gốc. Hai gốc ghép lại và đứng yên, với hằng số $k_\mathrm{e}$ như trong @eq:whl-light-balance. Hãy tìm tốc độ mà M bị dùng hết. Nó thay đổi thế nào theo chất mồi? Có bao nhiêu M trong một phân tử đã hoàn thành? Bạn muốn có những phân tử dài gấp đôi, từ cùng chất M. Bạn phải làm gì với chất mồi, và cái giá phải trả là gì?
:::

::: figure fig:whl-problem-plastic-chain {fig=p4-10-problem-plastic-chain width=1}
Dành cho @exr:whl-plastic. Một chất mồi mở ra, hai mạch lớn lên, và hai gốc ghép lại.
:::

::: exercise exr:whl-one-at-the-wall {level=2 kind=derivation views=true}
Có người đề nghị một kết thúc khác cho bánh xe năm 1907. Từng nguyên tử bromine một dính vào thuỷ tinh, với tốc độ $k_\mathrm{w}[\mathrm{Br}]$, và đợi ở đó cho đến khi tìm được một bạn. Mọi giai đoạn khác giữ nguyên. Hãy suy ra định luật. Sau đó cho thấy sự khác nhau theo hai cách: vẽ tốc độ lúc đầu theo bromine cho cả hai định luật, và vẽ các lần kết thúc trong một cái hộp có 4 và có 8 hạt mang. Những quan sát nào của năm 1907 chống lại đề nghị này?
:::

::: exercise exr:whl-which-is-dead {level=2 kind=context}
Hai bình kín chứa cùng một hỗn hợp tự đặt ra, và trong cả hai không có gì xảy ra. Ở một bình không có các lần khởi đầu. Ở bình kia có các lần khởi đầu, và một chất ức chế bắt mọi hạt mang. Bình nào chết, và bình nào chỉ đang chờ? Hãy mô tả hai phép thử phân biệt được chúng, và nói bạn sẽ thấy gì trong mỗi phép thử. Người chủ một nhà kho nên lo về bình nào?
:::

::: exercise exr:whl-fresh-and-old {level=2 kind=context}
Một người bạn rót dầu mới vào một chai dầu cũ còn một nửa, "để cứu nó". Hãy dùng một mô hình. Dầu mới có 1 đơn vị chất chống oxi hoá và dùng hết 0,02 đơn vị trong một tuần. Dầu cũ không còn chút nào, và số lần khởi đầu của nó gấp chín lần dầu mới. Dầu mới để riêng thì giữ được bao lâu? Một hỗn hợp nửa mới nửa cũ giữ được bao lâu? Lời khuyên của bạn là gì?
:::

## Cho một buổi tối dài

::: exercise exr:whl-two-partners {level=3 kind=derivation}
Trong một dây chuyền tự đặt ra, hạt mang R có thể phản ứng với hai chất. Với $\ce{X2}$ nó tạo ra RX và một nguyên tử X, với hằng số $k_x$. Với $\ce{Y2}$ nó tạo ra RY và một nguyên tử Y, với $k_y$. Cả hai nguyên tử đều kéo một R mới ra khỏi phân tử RH, nên bánh xe đi tiếp.

- *(a)* Hãy tìm tỉ số của hai sản phẩm khi vẫn còn nhiều cả hai chất.
- *(b)* Hãy viết tốc độ của RX dưới dạng một phần của tốc độ của mọi vòng. So dạng của nó với @eq:whl-1907. Cái gì đóng vai cái phanh?
- *(c)* Bây giờ nguyên tử Y thì lười và không kéo được gì từ RH. $\ce{Y2}$ bây giờ là gì, và cả dây chuyền thì sao?
:::

::: exercise exr:whl-between-half-and-one {level=3 kind=data}
Ánh sáng khởi đầu một dây chuyền tự đặt ra. Tốc độ được đo với năm cái đèn, ánh sáng tính theo đơn vị của cái đèn yếu nhất.

| Ánh sáng $I$ | 1 | 4 | 16 | 64 | 256 |
| --- | --- | --- | --- | --- | --- |
| Tốc độ $r$ | 4,72 | 16,57 | 49,4 | 124,9 | 282 |

Hãy tính bậc theo ánh sáng giữa mỗi hai điểm cạnh nhau. Sau đó giả sử một hạt mang có thể kết thúc theo cả hai cách, một mình và theo cặp, $2I = k_\mathrm{w}n + 2k_\mathrm{e}n^2$, và $r = 10n$. Hãy tìm $k_\mathrm{w}$ và $k_\mathrm{e}$ từ đồ thị của $I/r$ theo $r$. Ở ánh sáng nào thì hai cách lấy đi cùng một số hạt mang? Bạn sẽ thấy gì với một cái đèn yếu hơn cái đèn đầu tiên một nghìn lần?
:::

::: exercise exr:whl-just-wins {level=3 kind=derivation}
Điều gì xảy ra đúng ở ranh giới? Từ @eq:whl-growth, hãy chứng tỏ rằng $n = \sigma t$ khi $\varphi \to 0$. Hãy chứng tỏ rằng với một $\varphi$ nhỏ, lúc đầu số hạt mang rời khỏi đường thẳng này một phần bằng $\varphi t/2$. Sau bao nhiêu thời gian thì bạn phân biệt được $\varphi$ = +0,01 với $\varphi$ = −0,01, nếu bạn đếm được các hạt mang chính xác đến 5 phần trăm? Mất bao lâu để có một triệu hạt mang với $\varphi$ = 0,1; 0,2 và 1, nếu mỗi đơn vị thời gian có một hạt mang ra đời? Cái nào là lời báo trước tốt hơn, số hạt mang lúc này hay cách nó thay đổi?
:::

::: exercise exr:whl-critical-line {level=3 kind=derivation}
Hãy lấy các khí A và B tự đặt ra của @eq:whl-two-walls. Hãy tìm ranh giới $\beta(p)$ mà trên đó $\varphi$ = 0, và điểm thấp nhất của nó. Với $\omega$ = 4 và $\tau$ = 1, dưới $\beta$ nào thì khí yên ở mọi áp suất? Hãy tìm hai ranh giới cho $\beta$ = 5. (Một trong hai là số nguyên.) Sau đó làm cái bình rộng gấp đôi, và lấy $\omega$ = 1 cho nó. Bản đồ thay đổi thế nào, và vì sao một cái bình nhỏ không chứng minh được rằng một cái bình lớn sẽ yên?
:::

::: exercise exr:whl-next-in-1907 {level=3 kind=context}
Đang là mùa xuân năm 1907, và bảng số đã xong. Bạn biết định luật mà không biết lí do. Bạn được phép xin thêm một bảng nữa. Chỉ làm trên giấy: các cột của nó sẽ có những con số nào, bạn sẽ giữ nguyên cái gì, và nó có thể cho hai câu trả lời nào? Với mỗi câu trả lời, hãy nói ý nghĩ nào chết. Hãy so ba bảng: thêm nhiều loại khí lạ, thật nhiều bromide, hoặc ánh sáng thay cho nhiệt.
:::
