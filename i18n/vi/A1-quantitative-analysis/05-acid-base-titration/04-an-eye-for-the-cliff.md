---
title: Một con mắt cho vách đứng
source: content/A1-quantitative-analysis/05-acid-base-titration/04-an-eye-for-the-cliff.md
source_hash: a59cd19c
translator: agent:vi-2026-12
reviewed_by: ""
---

Phương trình của đường cong là chính xác, và không ai trong phòng thí nghiệm nhìn thấy nó. Cái mà người ta thấy là một màu. Vậy làm sao bạn biết màu ấy hiện ra ở đúng giọt?

## Chất màu cũng là một acid {#sec:abt-dye}

Chất chỉ thị là một acid có hai dạng mang hai màu khác nhau (@eq:buf-indicator). @fig:abt-indicator cho thấy chất nổi tiếng nhất. Trong dạng acid của phenolphthalein, ba vòng treo trên một nguyên tử carbon và không làm việc chung với nhau, và chất ấy không có màu. Khi một base đã lấy đi hai proton, một vòng năm nguyên tử mở ra, các electron đi được trên một phần lớn hơn của phân tử, và dung dịch có màu hồng [@wikipediaphenolphthalein2026].

::: figure fig:abt-indicator {fig=a1-05-indicator-is-an-acid width=1}
Hai dạng của phenolphthalein. Bên trái là dạng không màu, bên phải là ion màu hồng đã mất hai proton.
:::

Một chất màu không đổi ở một điểm. Nó đổi trong một cửa sổ, gọi là khoảng đổi màu. Quanh $\mathrm{p}K_\mathrm{a}$ của chính nó, cả hai dạng đều có mặt, và con mắt thấy một hỗn hợp. Ta lấy đúng ba cửa sổ như trong P2: methyl đỏ từ 4,2 đến 6,2, bromothymol xanh từ 6,0 đến 7,6, và phenolphthalein từ 8,2 đến 9,8. Các bảng khác nhau vài phần mười, vì người ta lập các bảng ấy bằng mắt. @fig:abt-window đặt ba cửa sổ lên hai đường cong.

::: figure fig:abt-window {fig=a1-05-window-on-the-cliff width=1}
Ba cửa sổ trên hai đường cong. Hãy đi theo mỗi dải từ trái sang phải, cho đến khi nó gặp đường cong. Ở chỗ đường cong dốc đứng, dải được đi qua trong vòng một giọt.
:::

Trong P2 bạn chọn chất màu có cửa sổ nằm trên vách đứng. Bây giờ ta muốn nhiều hơn. *Nếu cửa sổ nằm sai chỗ thì mất bao nhiêu mililít?*

## Từ một cửa sổ đến số mililít {#sec:abt-window-ml}

Ở đây câu hỏi ngược có lợi. Một cửa sổ có hai bờ, mỗi bờ là một pH, và @eq:abt-volume biến mỗi pH thành một thể tích. Không cần ý tưởng mới nào.

| Chất màu | Cửa sổ, theo pH | Acetic acid, tính bằng mL | Hydrochloric acid, tính bằng mL |
| --- | --- | --- | --- |
| methyl da cam | 3,4 đến 4,4 | 0,95 đến 7,62 | 24,80 đến 24,98 |
| methyl đỏ | 4,2 đến 6,2 | 5,41 đến 24,13 | 24,97 đến 25,00 |
| bromothymol xanh | 6,0 đến 7,6 | 23,65 đến 24,96 | 25,00 đến 25,00 |
| phenolphthalein | 8,2 đến 9,8 | 24,99 đến 25,03 | 25,00 đến 25,03 |

@fig:abt-window-ml biến cột thứ ba thành các thanh.

::: figure fig:abt-window-ml {fig=a1-05-window-to-millilitre width=1}
Cũng các cửa sổ ấy dưới dạng bề rộng tính bằng mililít, cho acetic acid. Thanh của phenolphthalein hẹp đến mức nó được vẽ thành một vạch.
:::

Với acid mạnh thì hầu như không sao. Với acid yếu, methyl đỏ bắt đầu đổi khi chưa cho được một phần tư lượng base, và nó còn đổi suốt 19 mL. Trong cái bình này không có lúc nào mà người ta có thể nói "bây giờ".

::: example ex:abt-wrong-eye (Bốn người dừng ở bốn màu)
Cái bình của @ex:abt-ethanoic được bốn người chuẩn độ. Mỗi người dừng ở một pH khác. Mỗi người báo cáo nồng độ nào, nếu giá trị thật là 0,1000 mol/L?

| Dừng ở pH | Thể tích, mL | Báo cáo, mol/L | Sai số |
| --- | --- | --- | --- |
| 5,0 | 15,90 | 0,0636 | −36 % |
| 6,0 | 23,65 | 0,0946 | −5,4 % |
| 8,2 | 24,99 | 0,1000 | −0,03 % |
| 10,0 | 25,05 | 0,1002 | +0,2 % |

Quá sớm thì tệ hơn quá muộn. Giữa pH 5 và pH 6 có gần 8 mL, còn giữa pH 9 và pH 10 có một giọt.
:::

Còn nếu mỗi người trong bốn người làm phép chuẩn độ mười lần? Mười kết quả của họ sẽ khớp với nhau. Người dừng ở pH 6 lần nào cũng dừng ở đó, và trung bình của mười lần cũng sai như lần đầu. Đó là *độ chệch*, không phải độ phân tán (@def:tru-trueness).

@fig:abt-choose có một cửa sổ mà bạn dời được trên đường cong.

::: figure fig:abt-choose {fig=a1-05-choose-the-window interactive=choose-the-window width=1}
Một cửa sổ rộng hai đơn vị trên đường cong của acetic acid, và cái giá của nó. Trên giấy bạn thấy ba chỗ đặt cửa sổ. Trong bản web bạn dời nó, và sai số được ghi bằng mL.
:::

## Phần còn lại, và phần thừa {#sec:abt-error-line}

Bạn tìm được sai số này mà không cần bảng, và con đường đến đó cho bạn biết sai số gồm những gì.

::: derivation der:abt-error (Sai số của một điểm cuối) {lean="none: một ước lượng bậc nhất, được kiểm tra trong bài bằng đường cong chính xác"}
Gần điểm tương đương có hai lỗi, và mỗi lỗi là một phần nhỏ của tất cả.

*Còn lại một ít acid.* Tỉ số của acid với ion là $h/K_\mathrm{a}$, nên phần acid này chưa được đếm.

*Thừa một ít base.* Hydroxide tự do có nồng độ $K_\mathrm{w}/h$. So với nồng độ $c'$ của chất phân tích trong cái bình đã đầy, đó là phần $K_\mathrm{w}/(hc')$.

Lỗi thứ nhất làm thể tích quá nhỏ, lỗi thứ hai làm nó quá lớn:
$$ \frac{V - V_\mathrm{e}}{V_\mathrm{e}} = \frac{K_\mathrm{w}}{h\,c'} - \frac{h}{K_\mathrm{a}} . $$ {#eq:abt-error}

Ở điểm tương đương chúng bằng nhau. Vậy ở đó $h^2 = K_\mathrm{a}K_\mathrm{w}/c'$, và đó là pH của muối tinh khiết.
:::

Hãy lấy pH 7 trong cái bình của ta. Phần acid còn lại là $10^{-7}/10^{-4{,}757} = 0{,}57$ phần trăm. Phần base thừa là $10^{-7}/0{,}05$, tức là 0,0002 phần trăm. Vậy sai số là −0,57 phần trăm, và đường cong chính xác cũng cho như thế.

Bây giờ bạn có thể xoay ngược thêm một lần nữa. Những giá trị pH nào được phép, nếu bạn muốn ở trong khoảng 0,1 phần trăm? Lỗi thứ nhất là 0,001 ở pH 7,76, lỗi thứ hai ở pH 9,70. Mọi pH ở giữa đều được. Điểm tương đương ở 8,73, ngay giữa. Vậy một chất màu không cần đổi *đúng ở* điểm tương đương. Nó cần đổi ở đâu đó trên vách đứng, và trên một vách cao thì có nhiều chỗ. Với một acid mạnh 0,1 mol/L, khoảng ấy đi từ 4,3 đến 9,7.

Chính chất màu cũng tốn một chút, vì phải có proton để đổi nó. Ba giọt dung dịch có 0,1 phần trăm chất màu cần khoảng 0,005 mL base của ta. Như thế là ít. Nhưng với cả một thìa chất màu thì không ít nữa, và đó là một lí do vì sao chất lỏng không bao giờ được nhuộm đậm. Nếu bạn muốn chắc chắn, hãy chuẩn độ cùng một thể tích nước với cùng chất màu ấy. Các nhà hoá học gọi lần chạy này là một *mẫu trắng*, và phần nó tốn được trừ đi.

## Cây thước bằng bắp cải tím {#sec:abt-cabbage}

Bắp cải tím có một nhóm chất màu với hơn một bậc, nên nước của nó có hơn một cửa sổ (@fig:abt-cabbage). Bạn đã gặp nó ở S10 và ở P2. Làm thước đo pH thì nó hơn một chất màu đơn lẻ. Còn để tìm điểm cuối thì nó kém hơn, vì màu cứ tiếp tục đổi. Giữa pH 5 và 7 nó đi từ hồng qua tím đến xanh lam, và chẳng có lúc đầu tiên của điều gì cả.

::: figure fig:abt-cabbage {fig=a1-05-cabbage-as-a-ruler width=1}
Các màu của nước bắp cải tím theo pH. Màu được vẽ theo màu thật, và chúng tuỳ vào cây bắp cải. Bên dưới là cửa sổ của ba chất màu.
:::

Có một lối ra, và bài thực hành ở cuối chương dùng nó. Đừng tìm một sự thay đổi. Hãy tìm *cùng một màu như trong một cái cốc khác*. Con mắt kém khi phải gọi tên một màu, nhưng giỏi khi phải nói hai màu có bằng nhau không.

## Không cần mắt {#sec:abt-slope}

Một điện cực pH đi theo chính đường cong, và khi ấy không cần cửa sổ nào. (Điện cực làm việc ra sao thì Chương 12 kể.) Nhưng bạn vẫn cần một quy tắc để biết chỗ kết thúc ở đâu. Chỗ dốc nhất có vẻ là một ứng viên tốt. Làm sao tìm nó từ những con số được ghi cứ mỗi 0,1 mL?

::: example ex:abt-second-slope (Chỗ dốc nhất từ sáu số chỉ)
Sáu số chỉ gần chỗ kết thúc, tính cho cái bình của @ex:abt-ethanoic:

| V, mL | pH | Độ dốc đến số kế tiếp, trên mỗi mL | Độ thay đổi của độ dốc, trên mỗi mL² |
| --- | --- | --- | --- |
| 24,75 | 6,75 | 2,3 | |
| 24,85 | 6,98 | 4,7 | 24 |
| 24,95 | 7,45 | 25,5 | 208 |
| 25,05 | 10,00 | 4,8 | −207 |
| 25,15 | 10,48 | 2,2 | −26 |
| 25,25 | 10,70 | | |

Độ dốc lớn nhất nằm giữa 24,95 và 25,05 mL. Khoảng ấy rộng hai giọt. Cột cuối làm tốt hơn. Nó dương ở 24,95 mL và âm ở 25,05 mL, nên ở giữa nó bằng không. Hãy kẻ một đoạn thẳng giữa hai số: nó cắt số không ở $24{,}95 + 0{,}10 \cdot 208/(208+207) = 25{,}00$ mL.
:::

@fig:abt-second-slope vẽ ba cột ấy.

::: figure fig:abt-second-slope {fig=a1-05-slope-and-second-slope width=1}
Đường cong, độ dốc của nó và độ dốc của độ dốc. Đường thứ ba cắt số không ở chỗ dốc nhất.
:::

Phương pháp này không cần chất màu và không cần hằng số, nhưng nó có cái giá. Mỗi cột là hiệu của cột trước. Một số chỉ sai 0,03 làm độ dốc sai 0,3 và cột cuối sai 3 hoặc hơn. Phép trừ làm độ phân tán lớn lên. Khi máy đo pH không yên, người chỉ đọc cột cuối sẽ thấy một điểm cuối ở mỗi chỗ rung. Vậy hãy nhìn cả đường cong trước, rồi mới nhìn độ dốc của nó.

Và chỗ dốc nhất không đúng hẳn là điểm tương đương. Với một acid yếu, nó nằm trước điểm ấy một chút xíu. Với cái bình của ta, chỗ khác nhau nhỏ hơn một giọt rất nhiều. Với một acid có $\mathrm{p}K_\mathrm{a} = 9$ thì đó là 0,02 mL, nếu có ai nhìn thấy được.

::: check chk:abt-which-indicator
@fig:abt-check-which cho thấy đường cong của ammonia với hydrochloric acid, cả hai 0,100 mol/L, và bốn cửa sổ.

1. Bạn sẽ lấy chất màu nào trong bốn chất?
2. Phenolphthalein là chất màu của giấm. Hãy đọc trên hình xem ở đây nó bắt đầu và kết thúc ở đâu. Người đứng bên burette sẽ thấy gì?
3. Trong cái bình của @ex:abt-ethanoic, có người dừng ở pH 7,5. Hãy tính sai số bằng @eq:abt-error, theo phần trăm và theo mL.
:::

::: figure fig:abt-check-which {fig=a1-05-check-which-indicator width=1}
Cho phần tự kiểm tra. Một đường cong đi xuống và bốn cửa sổ.
:::
