---
title: Những gì máy đếm bỏ lỡ
source: content/P10-nuclear-and-radiochemistry/04-how-sure-is-a-count/05-what-the-counter-misses.md
source_hash: f2707ea8
translator: agent:vi-2026-12
reviewed_by: ""
---

Cho đến giờ, mọi con số đều thuộc về máy đếm. Nhưng không ai hỏi một máy đếm kêu bao nhiêu tiếng. Người ta hỏi trong nấm có bao nhiêu caesium (xesi), hay trong một mẩu xương còn lại bao nhiêu carbon-14. Muốn biết điều ấy, ta cần số phân rã, mà máy đếm chỉ thấy một phần.

## Phần lớn các tia đi nơi khác {#sec:sur-most-miss}

Một nguồn không có mặt trước. Nó phóng các tia ra mọi phía, còn máy đếm chỉ đứng ở một phía. Ngay cả khi mẫu nằm sát trên cửa sổ của máy, một nửa số tia vẫn đi xuống mặt bàn.

::: figure fig:sur-rays-miss {fig=p10-04-rays-that-miss width=1}
Một nguồn nhỏ phóng 24 tia ra mọi phía. Cửa sổ bắt được những tia tình cờ đi về phía nó. Ở xa gấp đôi, nó bắt được ít hơn nhiều.
:::

Với một nguồn nhỏ đặt trước một cửa sổ tròn bán kính $a$, phần các hướng trúng cửa sổ là $\frac{1}{2}\bigl(1 - d/\sqrt{d^2 + a^2}\bigr)$, trong đó $d$ là khoảng cách. Với một cửa sổ bán kính $\qty{1}{cm}$, bạn được:

| Khoảng cách | sát cửa sổ | 1 cm | 2 cm | 5 cm | 10 cm | 20 cm |
| :-- | --: | --: | --: | --: | --: | --: |
| Phần các tia, phần trăm | 50 | 14,6 | 5,3 | 0,97 | 0,25 | 0,062 |

Từ 10 đến 20 cm, phần ấy giảm còn một phần tư. Ở xa nguồn, đó là quy tắc bình phương quen thuộc: khoảng cách gấp đôi, số tia còn một phần tư. Ở gần cửa sổ thì quy tắc ấy hỏng, và ở đó thêm một milimét có thể làm kết quả thay đổi vài phần trăm. *Vì vậy một mẫu luôn nằm trong cùng một giá đỡ.*

Và không phải tia nào đến nơi cũng gây ra một tiếng lách tách. Một hạt alpha có thể dừng lại trong cửa sổ, hay ngay trong chính mẫu. Một tia gamma có thể bay xuyên qua máy đếm như thể không có máy ở đó. Chương 5 kể ba loại tia lạc mất đường đi như thế nào.

::: definition def:sur-efficiency (Hiệu suất đếm) {lean="none: tỉ số của hai số đo được"}
**Hiệu suất đếm** $\varepsilon$ là phần các phân rã trong mẫu gây ra một tiếng lách tách:
$$ \varepsilon = \frac{\text{số tiếng lách tách của mẫu trong một thời gian}}{\text{số phân rã của mẫu trong cùng thời gian ấy}} . $$ {#eq:sur-seen}
:::

## Từ tiếng lách tách đến becquerel {#sec:sur-to-becquerel}

Hiệu suất ấy không tra trong sách được. Người ta đo nó bằng một mẫu chuẩn: một mẫu có cùng hình dạng, trong cùng giá đỡ, mà số phân rã mỗi giây đã được biết nhờ công việc cẩn thận của một người khác. Hãy đếm mẫu ấy, chia ra, và bạn có $\varepsilon$ cho loại tia này, hình dạng này và chỗ này. Với một loại tia khác, nó là một số khác.

::: example ex:sur-to-becquerel (Ba trăm tiếng)
*Câu hỏi.* Một mẫu cho tốc độ đếm thực 300 mỗi phút. Một mẫu chuẩn cho thấy máy đếm nhìn thấy 5 phần trăm các phân rã. Độ phóng xạ là bao nhiêu?

*Trong mỗi giây.* $300/60 = 5$ tiếng mỗi giây.

*Tính ra phân rã.* $5/0{,}05 = 100$ phân rã mỗi giây. Vậy $\mathcal{A} = \qty{100}{Bq}$.

*Nhìn lại.* Ba trăm trông lớn hơn một trăm. Nhưng số thứ nhất đếm tiếng lách tách trong một phút, số thứ hai đếm phân rã trong một giây. Một con số thiếu đơn vị hẳn đã lừa bạn. Và nếu chính $\varepsilon$ chỉ được biết đến 4 phần trăm, thì không một đêm đếm nào làm độ phóng xạ chắc hơn 4 phần trăm được.
:::

Câu cuối cùng đáng đọc lại lần nữa. Thời gian làm phần do căn bậc hai nhỏ đi, nhưng nó không sửa được một mẫu chuẩn sai hay một mẫu nằm cao hơn hai milimét. Khi bạn đọc "$\pm$ 0,5 phần trăm" trong một báo cáo, hãy hỏi đó là độ không chắc chỉ của số tiếng, hay của tất cả.

## Hai tiếng thành một {#sec:sur-two-in-one}

Còn một kiểu mất mát khác, và nó tăng lên khi nguồn mạnh. Một tia trúng một ống đếm Geiger, và trong khoảnh khắc cả cái ống đầy điện tích. Chừng nào chỗ điện tích ấy chưa đi hết, máy đếm còn mù. Một tia thứ hai đến trong khoảnh khắc này không được đếm. Với một ống thông thường, thời gian mù là 50 đến 100 micrôgiây [@wikipediageigermullertube2026].

::: figure fig:sur-two-in-one {fig=p10-04-two-clicks-in-one width=1}
Chín tia đến nơi, và sau mỗi tiếng lách tách, cánh cửa đóng lại một lúc. Máy đếm hiện sáu tiếng.
:::

::: definition def:sur-dead-time (Thời gian chết của máy đếm) {lean="none: một tính chất của một dụng cụ"}
**Thời gian chết của máy đếm** $t_\mathrm{d}$ là khoảng thời gian sau một tiếng lách tách mà trong đó máy không đếm được tiếng nào khác.
:::

::: derivation der:sur-dead (Đáng lẽ nó phải hiện số nào) {lean="none: một phép đếm các giây bị mù"}
*Ta cần:* một máy đếm mù đúng $t_\mathrm{d}$ sau mỗi tiếng, và không để ý đến những tia đến trong lúc nó mù.

1. Giả sử máy đếm hiện $R_\text{đếm}$ tiếng trong mỗi giây. Vậy nó đã mù trong $R_\text{đếm}\,t_\mathrm{d}$ của giây ấy.
2. Tất cả những gì nó hiện ra đã đến trong phần còn lại của giây, $1 - R_\text{đếm}\,t_\mathrm{d}$.
3. Vậy các tia đến với tốc độ
$$ R_\text{thật} = \frac{R_\text{đếm}}{1 - R_\text{đếm}\,t_\mathrm{d}} . $$ {#eq:sur-dead}

*Nó nói gì.* Ở tốc độ thấp thì không có gì thay đổi. Ở tốc độ cao, máy đếm tụt lại ngày càng nhiều, và nó không bao giờ hiện được quá $1/t_\mathrm{d}$.
:::

Với $t_\mathrm{d} = \qty{100}{µs}$, màn hình hiện 100 mỗi giây thì thật ra là 101. Hiện 1000 thì thật ra là 1111, và hiện 5000 thì thật ra là 10 000. Một nửa số tia đã bị mất.

::: figure fig:sur-lags {fig=p10-04-rate-that-lags width=1}
Tốc độ hiện ra theo tốc độ thật khi thời gian chết là 100 micrôgiây. Đường thẳng mảnh là một máy đếm hoàn hảo. Đường xanh theo @eq:sur-dead. Đường nét đứt là một máy đếm mà mỗi tia mới, kể cả tia không được đếm, đều làm thời gian mù bắt đầu lại.
:::

Hãy nhìn đường nét đứt trong @fig:sur-lags. Có những máy đếm hoạt động như thế [@wikipediadeadtime2026]. Khi các tia đến quá nhanh, một máy như vậy hầu như không tỉnh lại được, và con số trên màn hình đi *xuống*. Khi ấy một số trên màn hình ứng với hai tốc độ thật, một thấp và một cực kì cao. Không công thức nào cho bạn biết là tốc độ nào.

Vậy đây là lúc bạn không được hiệu chỉnh. Nếu phần hiệu chỉnh nhiều hơn vài phần trăm, nó dựa vào việc bạn biết $t_\mathrm{d}$ rõ đến đâu và vào cách hoạt động của máy đếm. Tốt hơn là đặt mẫu xa ra hoặc dùng một máy đếm nhanh hơn. *Phép hiệu chỉnh là người giúp việc tốt cho những mất mát nhỏ và là người giúp việc tồi cho những mất mát lớn.*

::: pitfall pit:sur-clicks-and-dose (Tiếng lách tách không phải là liều)
Một máy đếm rẻ tiền thường có một con số thứ hai trên màn hình, một liều. Số ấy được tính từ số tiếng lách tách bằng một hệ số cố định, như thể mọi tia đều là tia của nguồn đã dùng ở nhà máy. Một tiếng lách tách không cho biết tia nào đã đến hay nó để lại bao nhiêu năng lượng. Vì vậy con số này có thể sai với một hệ số lớn, theo cả hai chiều. Liều là gì, và ai đo được liều, sẽ đến trong Chương 6.
:::

::: figure fig:sur-check-counters {fig=p10-04-check-same-stone-two-counters width=1}
Dùng cho các câu hỏi tự kiểm tra. Cùng một hòn đá trong hai máy đếm, các con số tự nghĩ ra.
:::

::: check chk:sur-what-the-counter-misses
1. Trong @fig:sur-check-counters, hai máy đếm cho hai tốc độ khác nhau với cùng một hòn đá. Có máy nào hỏng không? Hãy tính độ phóng xạ từ mỗi máy.
2. Trong ba thứ này, bạn so sánh được thứ nào giữa hai phòng thí nghiệm: số tiếng mỗi phút, tốc độ đếm thực, becquerel?
3. Một máy đếm có thời gian chết 200 micrôgiây và hiện 500 tiếng mỗi giây. Tốc độ thật là bao nhiêu?
4. Bạn dời một nguồn nhỏ từ 10 cm ra 30 cm. Tốc độ đếm thay đổi khoảng thế nào?
:::
