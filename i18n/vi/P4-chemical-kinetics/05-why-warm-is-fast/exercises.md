---
title: Bài tập
source: content/P4-chemical-kinetics/05-why-warm-is-fast/exercises.md
source_hash: da86e226
translator: agent:vi-2026-12
reviewed_by: ""
---

Một sao là bước đầu tiên. Hai sao cần hai ý, hoặc một đồ thị. Ba sao có thể mất cả một buổi tối, và bài nào trong số đó cũng có gợi ý trong phần lời giải. Hãy đoán đáp án trước khi tính, và viết điều bạn đoán ra. Những con số không ghi nguồn là tự đặt ra.

## Những bước đầu tiên

::: exercise exr:war-two-constants {level=1 kind=computation}
Một phản ứng có $k = \qty{2.0e-4}{s^{-1}}$ ở 20 °C và $\qty{1.1e-3}{s^{-1}}$ ở 40 °C. Hãy tính năng lượng hoạt hoá. Rồi đoán hằng số ở 30 °C, trước khi tính nó. Nó bằng trung bình của hai số kia, lớn hơn, hay nhỏ hơn?
:::

::: exercise exr:war-fever {level=1 kind=estimation}
Một cơ thể ấm lên từ 37 đến 40 °C. Các phản ứng của nó nhanh lên theo thừa số nào, nếu độ dốc của chúng nằm giữa 30 và 100 kJ/mol? Hãy dùng hình dạng của @fig:war-milk-fever-oven để nói trước xem câu trả lời gần với 1,1; 1,3 hay 2 hơn. Vì sao nói "nhanh hơn một chút" là chưa đủ, khi bạn nghĩ đến hai phản ứng phải đi đều bước với nhau?
:::

::: exercise exr:war-units {level=1 kind=computation views=true}
Với $\ce{N2O5}$, thừa số là $\qty{4.8e13}{s^{-1}}$. Nó là bao nhiêu mỗi phút? Điều gì xảy ra với $\ln A$, và với $E_\mathrm{a}$? Rồi đổi cách nhìn và nói đơn vị mới làm gì với *đồ thị* của $\ln k$ theo $1/T$. Cuối cùng, hãy nói trong một câu vì sao các phân tử chẳng bận tâm. Với phản ứng bậc hai thì $A$ có đơn vị nào?
:::

::: exercise exr:war-oven {level=1 kind=context}
Một cái bánh cần 30 phút ở 200 °C. Vỏ bánh nâu đi nhờ những phản ứng có độ dốc khoảng 100 kJ/mol, như chúng ta giả định ở đây. Vỏ bánh cần bao lâu ở 210 °C, và bao lâu ở 190? Một người bạn dùng các con số này cho cả *bên trong* cái bánh. Bên trong thì ướt. Vì sao phép tính hỏng ở đó?
:::

## Hai ý cùng một lúc

::: exercise exr:war-shelf-life {level=2 kind=context}
Một nhà sản xuất viên vitamin cất nó ở 40 °C, và sau 90 ngày nó mất 5 phần trăm lượng vitamin (@fig:war-problem-shelf-life, tự đặt ra). Ở 20 °C, cũng mất chừng ấy thì cần bao lâu, nếu độ dốc là 75, 85 hoặc 95 kJ/mol? Phép đo nào sẽ làm câu trả lời của bạn sắc nét hơn, và vì sao chạy lần thứ hai ở 40 °C là chọn sai? (Với một thứ thuốc bạn cầm trong tay, hạn dùng trên hộp mới có giá trị, chứ không phải phép tính nào của bạn.)
:::

::: figure fig:war-problem-shelf-life {fig=p4-05-problem-shelf-life width=0.85}
Cho @exr:war-shelf-life. Một thời gian đo được ở 40 °C, và ba độ dốc mang nó đến một cái kệ ở 20 °C.
:::

::: exercise exr:war-warder {level=2 kind=data}
Warder đo xem một ester phản ứng với kiềm như thế nào. Đây là sáu trong mười lăm hằng số của ông mà Arrhenius đã in [@arrhenius1889, trang 228], theo đơn vị của Warder.

| Nhiệt độ, °C | 11,0 | 19,3 | 23,6 | 30,4 | 34,0 | 37,7 |
| --- | --- | --- | --- | --- | --- | --- |
| Hằng số | 2,56 | 4,57 | 6,01 | 8,88 | 10,92 | 13,41 |

Hãy khớp đường thẳng. Cho biết độ dốc với độ không đảm bảo đo của nó, và hằng số ở điểm giữa với độ không đảm bảo đo của nó. Rồi dự báo các hằng số ở 12,7 và ở 35,0 °C, kèm độ không đảm bảo đo. Warder có 2,87 và 11,69. Bạn có hài lòng với dải của mình không?
:::

::: exercise exr:war-slopes-add {level=2 kind=derivation}
Hãy chứng minh @eq:war-composite cho $k = K^{n}k_2$. Rồi tìm độ dốc của ba hằng số sau, theo nhiệt $\Delta H$ của các cân bằng và độ dốc của các giai đoạn:

- *(a)* $k = K_1K_2k_3$;
- *(b)* $k = \sqrt{K}\,k_2$;
- *(c)* $k = \dfrac{k_1k_2}{k_3}$.

Trong ba trường hợp, trường hợp nào có thể có độ dốc nhỏ hơn 0, dù mỗi *giai đoạn* đều có độ dốc lớn hơn 0?
:::

::: exercise exr:war-forty-and-ninety {level=2 kind=computation views=true}
Một chất phân huỷ theo hai con đường, với 40 và với 90 kJ/mol. Chúng nhanh như nhau ở 320 K. Con đường thứ hai tạo ra một sản phẩm phụ màu nâu. Hãy tính phần của con đường nâu và độ dốc đo được ở 300, 320 và 340 K. Phác hoạ cả hai con đường và tổng của chúng trên đồ thị $\ln k$ theo $1/T$. Rồi nói bằng lời xem một nhà máy cần sản phẩm trắng nên làm gì, và phải trả giá gì cho việc đó.
:::

::: exercise exr:war-falls-when-warm {level=2 kind=data}
Hãy đọc hằng số của $\ce{2NO + O2}$ ở 270 và ở 600 K từ @fig:war-below-zero, và tính độ dốc từ hai con số ấy. Giả sử hai phân tử $\ce{NO}$ trước hết tạo thành một cặp, và giai đoạn cặp ấy phản ứng với $\ce{O2}$ có độ dốc $+5$ kJ/mol. Cặp phải toả ra bao nhiêu nhiệt khi nó hình thành? Điều gì xảy ra với số cặp khi đi từ 270 đến 600 K?
:::

::: exercise exr:war-one-digit {level=2 kind=estimation}
Một phản ứng bậc một có $k = \qty{1.0e-3}{s^{-1}}$ ở 300 K và độ dốc $85 \pm 2$ kJ/mol. Hãy ước lượng $A$. Bạn được phép đưa ra bao nhiêu chữ số? Một đồng nghiệp sẽ tính $k$ ở gần 300 K từ $E_\mathrm{a}$ và $A$ của bạn, đúng đến 5 phần trăm. Bạn phải *in* bao nhiêu chữ số thì việc ấy mới được? Vì sao ở đây không có mâu thuẫn?
:::

::: exercise exr:war-cook-book {level=2 kind=context}
Một cuốn sách dạy nấu ăn trên núi viết: khoai tây trong nước sôi cần 24 phút ở bờ biển, nơi nước sôi ở 100 °C. Ở độ cao 2000 mét, nước sôi ở 93 °C, và chúng cần 40 phút. Trong nồi áp suất ở 120 °C, chúng cần 6. Hãy tìm độ dốc từ mỗi cặp trong ba số. Các con số có hợp với một đường thẳng không? Rồi nói xem trong nước 80 °C chúng cần bao lâu, và người nấu bếp sẽ nói gì về điều đó. Bạn đã đo cái gì, một phản ứng hay một củ khoai tây?
:::

::: exercise exr:war-which-one-is-dead {level=2 kind=context}
Hai cốc đựng enzyme của @fig:war-enzyme làm việc nhanh đúng như nhau. Một cốc ở 35 °C và cốc kia ở 44,5. Từ tốc độ, bạn không biết được cốc nào đang gặp nguy. Hãy lên kế hoạch cho thêm một phép đo để biết cốc nào đang chết dần. Bạn chờ thấy điều gì nếu enzyme đã duỗi ra cuộn trở lại, và điều gì nếu nó không cuộn lại?
:::

## Cho một buổi tối dài

::: exercise exr:war-mean-of-reacting {level=3 kind=derivation}
Trong @sec:war-two-means, mọi phân tử ở trên $E_0$ đều phản ứng dễ như nhau. Bây giờ hãy cho những phân tử giàu hơn phản ứng dễ hơn: $\kappa(E) = a\,(E - E_0)$ với $E > E_0$, và bằng 0 ở dưới. Các năng lượng có mật độ $\frac{1}{RT}\mathrm{e}^{-E/(RT)}$.

1. Tính $k$.
2. Tính năng lượng trung bình của các phân tử có phản ứng.
3. Chứng tỏ rằng @law:war-tolman đúng, bằng cách tính $E_\mathrm{a}$ từ $k$ của bạn với @eq:war-measured-slope.
4. Bạn sẽ đo được độ dốc nào ở 300 K, với $E_0$ = 50 kJ/mol?
:::

::: exercise exr:war-sum-bends-up {level=3 kind=derivation}
Bao nhiêu con đường cũng được, chạy song song với nhau, $k = \sum_j k_j$, và mỗi con đường có độ dốc không đổi $E_j$. Hãy chứng tỏ rằng
$$ RT^2\,\frac{\mathrm{d}E_\mathrm{a}}{\mathrm{d}T} = \sum_j w_j\,(E_j - E_\mathrm{a})^2. $$
Vậy độ dốc đo được không bao giờ giảm khi ấm lên. Thế thì một đường thoải dần về phía đầu ấm nói gì với bạn? Và bạn cần thấy điều gì trước khi tin nó?
:::

::: exercise exr:war-bent-table {level=3 kind=data}
Đây là một bộ hằng số, tính cho hai con đường song song rồi làm tròn.

| Nhiệt độ, °C | 0 | 20 | 40 | 60 | 80 | 100 | 120 | 140 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $k$, mỗi giây | $4{,}49 \times 10^{-6}$ | $1{,}50 \times 10^{-5}$ | $4{,}39 \times 10^{-5}$ | $1{,}24 \times 10^{-4}$ | $4{,}04 \times 10^{-4}$ | $1{,}70 \times 10^{-3}$ | $8{,}26 \times 10^{-3}$ | $3{,}89 \times 10^{-2}$ |

Hãy tìm độ dốc của hai con đường, và nhiệt độ mà ở đó chúng nhanh như nhau. Trong tám con số, bạn muốn nhất là số nào có thêm một chữ số nữa?
:::

::: exercise exr:war-far-outside {level=3 kind=data}
Hãy dùng đường thẳng của năm 1921 (@ex:war-n2o5 và @ex:war-forecast-zero). Dự báo chu kì bán huỷ của $\ce{N2O5}$ ở $-20$ °C và ở 100 °C, mỗi số kèm dải của nó. Số thứ nhất là câu hỏi của người cất giữ một chất khí, và số thứ hai là câu hỏi của người chế tạo một thiết bị đo. Với mỗi số: điều gì có thể làm dự báo sai *nhiều hơn* dải của nó? Tiếp theo bạn sẽ đo gì? (Chỉ trên giấy. Đừng điều chế hay cất giữ chất này.)
:::

::: exercise exr:war-six-temperatures {level=3 kind=context}
Bạn được đo một hằng số sáu lần, giữa 20 và 60 °C. Mỗi giá trị có độ phân tán 5 phần trăm. Hãy tính độ không đảm bảo đo của độ dốc cho các kế hoạch sau: *(a)* 20, 28, 36, 44, 52, 60 °C; *(b)* ba lần 20 và ba lần 60 °C; *(c)* 20, 40 và 60 °C, mỗi nhiệt độ hai lần; *(d)* 35, 37, 39, 41, 43 và 45 °C, "vì ở đó cái bể rất ổn định". Kế hoạch nào tốt nhất cho độ dốc? Bạn sẽ chọn kế hoạch nào, và bạn trả giá gì cho lựa chọn ấy?
:::
