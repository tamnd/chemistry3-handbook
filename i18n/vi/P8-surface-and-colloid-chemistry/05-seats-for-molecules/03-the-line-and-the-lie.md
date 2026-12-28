---
title: Đường thẳng và lời nói dối
source: content/P8-surface-and-colloid-chemistry/05-seats-for-molecules/03-the-line-and-the-lie.md
source_hash: 3cabdc1b
translator: agent:vi-2026-12
reviewed_by: ""
---

Chúng ta có một định luật với hai con số, và có một đường cong đo được. Máy tính kẻ đường thẳng tốt nhất trong một mili giây rồi báo $R^2 = 0{,}97$. *Định luật có đúng cho chất rắn này không?*

## Butane trên than {#sec:sts-butane}

Đây là một bộ số liệu có thật. Người ta đã đo xem một gam chất rắn nhận bao nhiêu butane, ở nhiều áp suất và ở ba nhiệt độ. Các tệp đi kèm một chương trình mã nguồn mở dành cho loại đường cong này [@pygaps2026]. Chúng không nói ai đã đo, và chúng tôi chỉ đọc được từ một tên thương mại rằng chất rắn là một loại than hoạt tính.

::: figure fig:sts-butane-points {fig=p8-05-butane-points width=1}
Butane trên một loại than có nhiều lỗ nhỏ, ở 298, 323 và 348 K. Mỗi điểm là một lần đo. Than càng nóng thì giữ được càng ít.
:::

Hãy nhìn các đường cong trước khi tính. Chúng bắt đầu dốc rồi thoải dần, như định luật nói. Chúng hạ xuống khi nhiệt độ tăng, như thời gian ngồi lại cho biết. Nhưng chúng không phẳng ra. Ở 2 bar, đường cong của 298 K vẫn đang đi lên.

Chất khí không cho chúng ta biết $\theta$. Nó cho biết một *lượng*, tức lượng giữ được $n$, tính bằng mmol cho một gam. Nếu $n_\mathrm{m}$ là lượng làm đầy mọi chỗ ngồi thì $n = n_\mathrm{m}\,\theta$.

## Một đường cong thành đường thẳng {#sec:sts-line}

Người ta thích đường thẳng, vì mắt đánh giá được chúng. Lấy định luật, lật ngược nó rồi nhân với $p$:

::: derivation der:sts-line (Đường thẳng của Langmuir) {lean="none: định luật được lật ngược"}
$$ n = n_\mathrm{m}\,\frac{Kp}{1+Kp} \quad\Rightarrow\quad \frac{p}{n} = \frac{1}{n_\mathrm{m}K} + \frac{p}{n_\mathrm{m}}. $$ {#eq:sts-line}
Vậy $p/n$ theo $p$ là một đường thẳng. Độ dốc của nó là $1/n_\mathrm{m}$, và độ dốc chia cho tung độ gốc là $K$.
:::

::: example ex:sts-butane (Hai con số từ một đường thẳng)
*Câu hỏi.* Các điểm của butane cho $n_\mathrm{m}$ và $K$ bằng bao nhiêu?

*Kế hoạch.* Lấy mọi điểm trên 0,05 bar, vì chính tệp số liệu có một ghi chú về sai số ở áp suất thấp. Kẻ một đường thẳng qua $p/n$ theo $p$.

*Lời giải.* Ở 298 K, độ dốc là 0,0585 g/mmol và tung độ gốc là 0,0216 bar g/mmol. Vậy
$$ n_\mathrm{m} = \frac{1}{\qty{0.0585}{}} = \qty{17.1}{}\ \mathrm{mmol/g}, \qquad K = \frac{\qty{0.0585}{}}{\qty{0.0216}{}} = \qty{2.71}{}\ \text{trên một bar}. $$

| Nhiệt độ, K | $n_\mathrm{m}$, mmol/g | $K$, trên một bar | $R^2$ |
| ---: | ---: | ---: | ---: |
| 298 | 17,1 | 2,71 | 0,972 |
| 323 | 12,7 | 2,68 | 0,977 |
| 348 | 9,8 | 2,19 | 0,980 |

*Kiểm tra.* Lượng lớn nhất đo được ở 298 K là 16,2 mmol/g. Theo phép khớp, đó là 95 phần trăm của mọi chỗ ngồi. Nhưng với $K$ của chính nó thì ở áp suất này, 2,2 bar, phần có khách là $5{,}97/6{,}97 = 86$ phần trăm. Hai con số không khớp nhau.

*Ý nghĩa.* Các đường thẳng trông đẹp, còn câu chuyện thì không ăn khớp. Hãy đọc tiếp.
:::

::: figure fig:sts-butane-line {fig=p8-05-butane-as-a-line width=1}
Vẫn những điểm ấy, vẽ $p/n$ theo $p$. Các đường thẳng đi qua giữa đám điểm, và $R^2$ nào cũng từ 0,97 trở lên. Hãy nhìn hai đầu của mỗi đường.
:::

## Ba nhân chứng chống lại đường thẳng {#sec:sts-three-witnesses}

*Nhân chứng thứ nhất là cái bảng.* Một chỗ ngồi là một nơi trên chất rắn. Nếu ở 298 K một gam than có 17,1 mmol chỗ ngồi thì ở 348 K nó cũng có chừng ấy. Nó không mất gần một nửa số chỗ khi nóng thêm 50 K. Nhưng $n_\mathrm{m}$ giảm từ 17,1 xuống 9,8. Vậy ở đây $n_\mathrm{m}$ không phải là số chỗ ngồi.

*Nhân chứng thứ hai là phần còn dư.* Lấy từng điểm trừ đi phép khớp rồi vẽ phần dư (@fig:sts-left-over).

::: figure fig:sts-left-over {fig=p8-05-butane-left-over width=1}
Giá trị đo trừ giá trị khớp, ở 298 K. Phần dư cao ở bên trái, thấp ở giữa và lại cao ở bên phải, như một nụ cười. Sai số của một cái cân không biết cười.
:::

Nếu định luật đúng thì chỉ còn lại những sai số nhỏ của phép đo. Chúng nằm phía trên và phía dưới 0 không theo thứ tự nào. Ở đây chúng có thứ tự. So với định luật, chất rắn giữ *nhiều hơn* ở áp suất thấp, *ít hơn* ở giữa và lại nhiều hơn ở cuối. Ở 0,055 bar, phần dư là 2 mmol/g, mà ở đó chất rắn chỉ giữ có 4. Định luật bỏ sót một nửa.

*Nhân chứng thứ ba là cửa sổ.* Chỉ lấy một phần các điểm rồi khớp lại:

| Các điểm được dùng, bar | $n_\mathrm{m}$ ở 298 K, mmol/g |
| :--- | ---: |
| 0,05 đến 0,5 | 10,3 |
| 0,05 đến 2,2 | 17,1 |
| 0,5 đến 2,2 | 20,9 |

Một hằng số của tự nhiên không quan tâm bạn lấy những điểm nào. Con số này thì tăng gấp đôi.

## Vì sao $R^2$ không báo cho chúng ta? {#sec:sts-r-squared}

$R^2$ chỉ hỏi một câu: đường thẳng theo được bao nhiêu phần của sự lên xuống của các điểm? Nếu các điểm lên cao nhiều thì một đường thẳng theo được phần lớn, cả khi nó sai trong chi tiết. Và trong đồ thị của chúng ta còn có một cái bẫy. Áp suất đứng trên *cả hai* trục. Khi $p$ đi từ 0,05 đến 2,2 bar thì $p/n$ phải tăng, dù $n$ có làm gì trong chi tiết. Đường cong nào thoải dần cũng cho một thứ giống như đường thẳng.

*Một $R^2$ cao cho bạn biết rằng một thứ tăng cùng một thứ khác. Nó không cho biết định luật của bạn là lí do.* Vì vậy, lần nào cũng hãy nhìn phần dư. Việc ấy mất một phút, và là phép thử rẻ nhất có được.

Định luật không vì thế mà vô ích. Nó cho biết ta sẽ phải thấy gì ở một chất rắn có những chỗ ngồi như nhau. Than khác với điều đó theo một cách rõ ràng: quá nhiều ở áp suất thấp, và không có điểm kết ở áp suất cao. Đó là dấu của giả thiết thứ hai. *Những chỗ ngồi này không giống nhau.* Chúng ta lần theo dấu vết ấy trong @sec:sts-strong-first.

Ở 298 K, có một nghi can thứ hai cho đoạn cuối của đường cong. Từ nhiệt độ sôi và nhiệt hoá hơi của butane (@sec:sts-same-amount), chúng tôi tính ra áp suất hơi khoảng 2,4 bar ở nhiệt độ này. Vậy những điểm cuối nằm ngay dưới áp suất mà butane hoá lỏng, và các phân tử có thể bắt đầu ngồi lên nhau. Ở 348 K, áp suất hơi lớn hơn 8 bar, rất xa các điểm đo. Vậy mà ở đó phần dư vẫn cười. Cho nên nghi can thứ nhất ở lại, và ở 298 K, nghi can thứ hai có thể tiếp tay.

## Nơi đường thẳng làm được việc {#sec:sts-methane}

Hãy lấy một chất rắn khác và một chất khí khác. MOF-5 là một tinh thể gồm những góc bằng oxide kim loại và những thanh hữu cơ, với các lỗ rộng. Cũng chương trình ấy có số liệu của methane trên MOF-5 ở khoảng nhiệt độ phòng, lên đến 150 bar [@pygaps2026].

::: example ex:sts-methane (Đoạn đầu thẳng)
*Câu hỏi.* MOF-5 giữ 0,438 mmol/g methane ở 1 bar và 4,39 mmol/g ở 10 bar. Chất rắn đầy đến đâu?

*Kế hoạch.* So sánh tỉ số của hai lượng giữ được với tỉ số của hai áp suất.

*Lời giải.* Áp suất tăng 10 lần, và lượng giữ được tăng $4{,}39/0{,}438 = 10{,}0$ lần. Vậy chúng ta đang ở đoạn đầu thẳng, nơi $\theta \approx Kp$ và $n \approx n_\mathrm{m}K\,p$. Độ dốc là $n_\mathrm{m}K = 0{,}44$ mmol/g cho mỗi bar.

*Kiểm tra.* Ở 100 bar, đường thẳng sẽ cho 44 mmol/g. Số liệu cho 20,0. Ở đó đường cong đã uốn mạnh.

*Ý nghĩa.* Từ mười bar đầu tiên, bạn biết *tích* $n_\mathrm{m}K$ mà không biết riêng số nào trong hai số. Từ một đoạn đầu thẳng, không ai nói được có bao nhiêu chỗ ngồi. Một đường cong phải uốn đi thì mới cho bạn biết nó kết thúc ở đâu.
:::

Bộ số liệu này đi kèm một điều đáng ngờ. Các áp suất của nó là những số tròn, còn các lượng giữ được có mười hai chữ số. Không máy đo nào cho một cái bảng như vậy. Chúng tôi nghĩ rằng một chương trình đã tính ra các điểm hoặc đọc chúng từ một đường cong, và tệp không nói ra điều đó. Chúng tốt cho việc luyện tập, và chúng không chứng minh một định luật nào.

::: check chk:sts-line
1. Đồ thị của $p/n$ theo $p$ có độ dốc 0,25 g/mmol và tung độ gốc 0,50 bar g/mmol. $n_\mathrm{m}$ và $K$ bằng bao nhiêu?
2. Hai phép khớp của cùng một bộ số liệu có $R^2 = 0{,}995$ và $R^2 = 0{,}98$. Ở phép thứ nhất, phần dư trông như một nụ cười. Ở phép thứ hai, nó nhảy lên xuống không theo thứ tự nào. Bạn tin định luật nào hơn?
3. Vì sao lượng methane mà MOF-5 giữ ở 1 bar và 2 bar không cho biết gì về $n_\mathrm{m}$?
:::
