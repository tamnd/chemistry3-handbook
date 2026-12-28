---
title: Một định luật cho số đông
source: content/P10-nuclear-and-radiochemistry/03-a-clock-with-no-winding/02-a-law-for-many.md
source_hash: bc5e51be
translator: agent:vi-2026-12
reviewed_by: ""
---

Một nguyên tử không có kế hoạch. Bây giờ hãy đặt nhiều nguyên tử cạnh nhau, và một kế hoạch hiện ra mà không ai lập nên. Làm sao nó đi ra được từ một xác suất duy nhất?

## Một đống xúc xắc {#sec:clk-heap-of-dice}

Gieo một trăm con xúc xắc và lấy ra mọi con ra mặt 1. Trung bình một phần sáu đi mất, và còn lại 83. Gieo lại những con này. Một phần sáu của 83 là 14, nên còn lại 69. Mỗi lần gieo lấy đi một phần sáu của *những gì đang có*, và không bao giờ lấy một phần sáu của một trăm con ban đầu. Phần ở lại mỗi lần là 5/6, và sau $n$ lần gieo là $(5/6)^n$.

::: example ex:clk-dice (Một nửa số xúc xắc)
Sau bao nhiêu lần gieo thì một nửa số xúc xắc đã đi? Ta cần số $n$ sao cho
<!-- chb:allow U003 n is a number of throws here -->
$$ \left(\tfrac{5}{6}\right)^n = \tfrac{1}{2}, \qquad n = \frac{\ln \qty{0.5}{}}{\ln (5/6)} = \frac{-\qty{0.6931}{}}{-\qty{0.1823}{}} = \qty{3.80}{}. $$
Sau bốn lần gieo, trong một trăm con còn lại 48, ít hơn một nửa một chút. Sau mười lần là 16.

*Kiểm tra.* Hãy đi từng bước: 100, 83, 69, 58, 48. Câu trả lời cho phần dự đoán là 4. Ai nói 3 thì có lẽ đã lấy mỗi lần một phần sáu của một trăm con ban đầu. Theo cách đó, một nửa đã đi sau ba lần gieo, và sau sáu lần thì trên bàn chẳng còn gì. Thật ra sau sáu lần vẫn còn 33 con.
:::

Không một con xúc xắc nào biết về con số 48. Trong một ván đơn lẻ có thể là 43 hoặc 54. @fig:clk-thousand-dice cho thấy mười ván, mỗi ván một nghìn con xúc xắc, và đường trơn đi qua giữa chúng.

::: figure fig:clk-thousand-dice {fig=p10-03-thousand-dice width=1 interactive=thousand-dice}
Mười ván, và đường của giá trị trung bình, $1000\times(5/6)^n$. Các ván được mô phỏng với những số khởi đầu cố định. Các đường chạy sát nhau đến mức phải nhìn hai lần. Trên trang web, bạn có thể đổi số xúc xắc từ 10 đến 10 000.
:::

Giảm số xúc xắc xuống mười, và mười đường tách rời nhau. Không còn chiếc đồng hồ nào nữa. Tăng số ấy lên, và chúng thành một đường. Vậy chiếc đồng hồ không nằm trong con xúc xắc. Nó nằm ở *số lượng* xúc xắc.

## Một xác suất cho mỗi giây {#sec:clk-chance-per-second}

Xúc xắc thì được gieo, và giữa hai lần gieo không thể có gì xảy ra. Nguyên tử không có những lần gieo. Nó có thể đi vào bất cứ lúc nào. Vì vậy ta không hỏi xác suất trong một lần gieo, mà hỏi xác suất trong một khoảng thời gian ngắn, rồi chia cho khoảng thời gian ấy.

::: definition def:clk-decay-constant (Hằng số phân rã) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Hằng số phân rã** $\lambda$ của một nuclit là xác suất để một nguyên tử phân rã trong một khoảng thời gian ngắn, chia cho khoảng thời gian ấy:
$$ \lambda = \frac{\text{xác suất phân rã trong khoảng thời gian } \Delta t}{\Delta t}. $$ {#eq:clk-decay-constant}
Đơn vị của nó là 1/s. Nó có cùng một giá trị cho mọi nguyên tử của nuclit ấy và ở mọi tuổi.
:::

Khoảng thời gian này phải ngắn so với đời sống của nguyên tử. Một hằng số 0,1 mỗi phút nghĩa là một xác suất gần 10 phần trăm cho một phút, và không có nghĩa là 100 phần trăm cho mười phút, vì nguyên tử nào đã đi thì không thể đi thêm lần nữa. Với radon-222 (rađon), hằng số là $2{,}10\times 10^{-6}$ s⁻¹, hai xác suất trên một triệu cho mỗi giây.

Ở các tập khác, kí hiệu $\lambda$ là một bước sóng. Trong tập này không có bước sóng nào, và $\lambda$ lúc nào cũng là hằng số phân rã. Còn chu kì bán rã thì S13 viết là $T_{1/2}$. Ở đây nó là $t_{1/2}$, như trong P2 cho một phản ứng.

## Từ một xác suất đến một đường cong {#sec:clk-one-chance-to-curve}

::: derivation der:clk-exponential (Định luật từ một xác suất) {lean="none: lập luận này là giới hạn của một tích, và F1 chỉ ra giới hạn ấy"}
1. *Một bước ngắn.* Trong khoảng thời gian $\Delta t$, một nguyên tử đi với xác suất $\lambda\,\Delta t$, nên nó ở lại với xác suất $1 - \lambda\,\Delta t$.
2. *Nhiều bước.* Cắt một khoảng thời gian $t$ thành $m$ bước bằng nhau. Nguyên tử không có trí nhớ, nên xác suất của các bước nhân với nhau. Sau tất cả các bước, nó vẫn còn đó với xác suất
$$ \left(1 - \frac{\lambda t}{m}\right)^{m}. $$ {#eq:clk-many-steps}
3. *Bước mỗi lúc một ngắn.* Cho $m$ lớn lên. Cái ngoặc tiến tới 1 còn số mũ tiến ra vô cực, và cùng nhau chúng dừng ở $\mathrm{e}^{-\lambda t}$ (F1 có giới hạn này ở @der:lgs-e). Với $\lambda t = 1$, các con số là 0,349 với 10 bước, 0,366 với 100 bước và 0,3677 với 1000 bước. Điểm cuối là $\mathrm{e}^{-1} = 0{,}3679$.
4. *Nhiều nguyên tử.* Nếu một nguyên tử vẫn còn đó với xác suất này, thì trong $N_0$ nguyên tử, phần $\mathrm{e}^{-\lambda t}$ vẫn còn đó, tính trung bình trên nhiều mẫu.

*Đã dùng những gì:* xác suất như nhau ở mọi tuổi, và không nguyên tử nào làm thay đổi xác suất của nguyên tử khác. Không gì khác nữa.
:::

::: law law:clk-exponential (Định luật phân rã) {evidence=lab:dec-1900 lean="none: nó suy ra từ phần dẫn ở trên, và dãy số đo là bằng chứng"}
Trong $N_0$ nguyên tử của một nuclit, sau thời gian $t$ trung bình còn lại
$$ N = N_0\,\mathrm{e}^{-\lambda t}. $$ {#eq:clk-exponential}
:::

Đây là đường cong của một phản ứng bậc một, như ở @eq:fas-first-order, và lí do cũng thế: những gì đi trong mỗi giây là một phần cố định của những gì đang có. Trong một cái bình, hằng số phụ thuộc vào nhiệt độ. Ở đây thì không, và Mục 7 nói thêm về điều này.

Bằng chứng đã cũ. Năm 1900 Rutherford theo dõi một chất khí từ thorium (thori) trong sáu phút, và thấy rằng tác dụng của nó giảm còn một nửa trong khoảng một phút, lần này qua lần khác [@rutherford1900]. Bạn có thể làm việc với các số đọc của ông ở @lab:dec-1900.

## Một nửa, rồi lại một nửa {#sec:clk-half-again}

Khi nào thì còn lại một nửa số nguyên tử? Đặt $N = N_0/2$ vào định luật rồi lấy logarit:

$$ t_{1/2} = \frac{\ln 2}{\lambda} = \frac{\qty{0.693}{}}{\lambda}. $$ {#eq:clk-half-life}

Con số lúc đầu đã rụng mất. Vì vậy bạn bắt đầu nhìn vào lúc nào cũng được, như @fig:clk-half-again cho thấy.

::: figure fig:clk-half-again {fig=p10-03-half-and-half-again width=1}
Một đường cong phân rã, cắt thành những bước dài một chu kì bán rã. Trong mỗi bước, nó giảm còn một nửa độ cao lúc bước ấy bắt đầu. Sau hai bước còn lại một phần tư, chứ không phải không còn gì.
:::

Với $n$ chu kì bán rã, phần còn lại là $(1/2)^n$. Đó vẫn là định luật ấy với một cơ số khác, và khi cần trả lời nhanh thì dạng này tốt hơn. Mười chu kì bán rã để lại $1/1024$, khoảng một phần nghìn. Hai mươi chu kì để lại một phần triệu.

::: example ex:clk-radon-constant (Radon trong một cái chai kín)
Radon-222 có chu kì bán rã 3,822 ngày [@iaealivechart2026]. Hằng số phân rã của nó là bao nhiêu, và sau mười ngày còn lại bao nhiêu?
$$ \lambda = \frac{\qty{0.6931}{}}{\qty{3.822}{d}} = \qty{0.1813}{1/d}, \qquad \frac{N}{N_0} = \mathrm{e}^{-\qty{0.1813}{}\times 10} = \qty{0.163}{}. $$
Một ngày có 86 400 s, nên $\lambda$ cũng là $2{,}10\times 10^{-6}$ s⁻¹. Sau mười ngày còn lại 16 phần trăm.

*Kiểm tra.* Mười ngày dài hơn hai chu kì rưỡi một chút. Hai chu kì để lại 25 phần trăm, ba chu kì để lại 12,5. Con số 16 nằm ở giữa.
:::

## Một nguyên tử sống bao lâu? {#sec:clk-mean-life}

Với một nguyên tử thì không ai biết. Với trung bình của nhiều nguyên tử thì có câu trả lời, và F1 đã tìm ra nó dưới dạng diện tích dưới đường cong (@def:are-mean-life):

$$ \tau = \frac{1}{\lambda} = \frac{t_{1/2}}{\ln 2} = \qty{1.443}{}\,t_{1/2}. $$ {#eq:clk-mean-life}

Với radon là 5,51 ngày, dài hơn chu kì bán rã. Vì sao dài hơn? Một nửa số nguyên tử đi sớm, và không nguyên tử nào trong số này sống được ít hơn không ngày. Nửa kia thì không có đầu trên. Một số ít sống hàng tuần, và chúng kéo trung bình lên. @fig:clk-mean-and-half có cả hai mốc trên một đường cong. Sau thời gian sống trung bình, còn lại 37 phần trăm số nguyên tử, vẫn là con số $\mathrm{e}^{-1}$.

::: figure fig:clk-mean-and-half {fig=p10-03-mean-life-and-half-life width=1}
Hai mốc trên đường cong của radon-222. Sau 3,82 ngày còn lại một nửa, sau 5,51 ngày còn 37 phần trăm. Hình chữ nhật đến thời gian sống trung bình có cùng diện tích với toàn bộ vùng dưới đường cong.
:::

Cả hai con số đều được dùng, và rất dễ lẫn với nhau. Chu kì bán rã tốt cho con người. Thời gian sống trung bình tốt cho công thức: *số nguyên tử chia cho thời gian sống trung bình là số phân rã mỗi giây.* Trong tập này, "đời sống" đứng một mình không bao giờ thay cho một con số. Ta viết rõ mình muốn nói con số nào trong hai con số.

## Làm cho nó thẳng {#sec:clk-log-axis}

Mắt không nói được một đường cong có phải là hàm mũ hay không. Mắt nói được một đường có thẳng hay không. Hãy lấy logarit của định luật:

$$ \ln N = \ln N_0 - \lambda t. $$ {#eq:clk-log-line}

Trên một trục có bước bằng nhau cho những *hệ số* bằng nhau, mọi phân rã đều là một đường thẳng, và chu kì bán rã là đoạn đi sang phải cho một lần giảm nửa (@fig:clk-log). Bạn có thể đọc nó bằng một cây thước, ở bất cứ chỗ nào trên đường.

::: figure fig:clk-log {fig=p10-03-straight-on-a-log width=1}
Một phân rã trên hai loại trục. Bên trái, các bước bằng nhau của trục là những số nguyên tử bằng nhau. Bên phải, các bước bằng nhau là những hệ số bằng nhau, và đường cong thành đường thẳng.
:::

Một đường bị cong trên trục như vậy là một lời nhắn. Hoặc trong mẫu có hơn một nuclit, hoặc có thứ gì đó vẫn đang được tạo ra, hoặc máy đếm có nền. Mục 5 và @lab:clk-does-the-pile-cool dùng đến điều này.

::: figure fig:clk-which-half {fig=p10-03-check-which-half-life width=1}
Ba nuclit trên một trục có hệ số bằng nhau, dùng cho @chk:clk-which-half. Các con số là tự nghĩ ra.
:::

::: check chk:clk-which-half
1. Đọc chu kì bán rã của A, B và C trên @fig:clk-which-half.
2. Sau 24 giờ, trong ba loại thì loại nào còn nhiều nguyên tử nhất?
3. Loại nào có hằng số phân rã lớn nhất? Hãy cho nó theo 1/h.
4. Đến một lúc nào đó, đường C giảm xuống 100. Khi ấy bao nhiêu chu kì bán rã đã trôi qua?
:::
