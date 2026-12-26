---
title: Mỗi phản ứng một con số
source: content/T1-chemical-engineering-principles/04-balances-with-reactions/02-the-extent-in-a-flow.md
source_hash: 668a8553
translator: agent:vi-2026-12
reviewed_by: ""
---

Cái hộp làm ra ammonia có sáu con số: ba lưu lượng vào, ba lưu lượng ra. Bạn có đồng hồ đo cho một trong ba dòng đi ra. Như thế đã đủ chưa?

## Một tay quay làm mọi dòng đổi theo {#sec:rxb-one-number}

Hydrogen không thể muốn mất bao nhiêu thì mất. Cứ một phân tử nitơ phản ứng thì ba phân tử hydrogen đi cùng, và hai phân tử ammonia xuất hiện. Biết một trong ba thay đổi này là biết cả hai thay đổi kia. Giống như tay quay của một cái máy có ba bánh răng: bạn không thể quay một bánh mà để hai bánh kia đứng yên.

Ở Tập P2, con số duy nhất ấy có tên là *độ tiến triển của phản ứng*, và được đo bằng mol (@def:eqp-extent). Ở đó phản ứng chạy trong một cái bình, một lần. Ở đây nó chạy suốt ngày trong một dòng. Vì vậy ta đếm xem *mỗi giây* nó xảy ra bao nhiêu lần. Kí hiệu là $\dot\xi$, có dấu chấm như các lưu lượng, và đơn vị là mol/s.

::: theorem thm:rxb-extent (Độ tiến triển trong một dòng) {lean="none: phép cân bằng của một chất, với các hệ số của phương trình được thay vào"}
Trong một cái hộp ở trạng thái dừng, mỗi chất J đi ra với lưu lượng
$$ \dot n_\mathrm{J,out} = \dot n_\mathrm{J,in} + \nu_\mathrm{J}\, \dot\xi , $$ {#eq:rxb-extent}
trong đó $\nu_\mathrm{J}$ là hệ số của chất ấy trong phương trình đã cân bằng, mang dấu âm nếu chất bị tiêu hao. Nếu có nhiều phản ứng, mỗi phản ứng có độ tiến triển riêng, và bạn cộng chúng lại:
$$ \dot n_\mathrm{J,out} = \dot n_\mathrm{J,in} + \sum_r \nu_{\mathrm{J}r}\, \dot\xi_r . $$ {#eq:rxb-extents}
:::

Công thức này từ đâu ra? Nó là phép cân bằng @eq:rxb-made cho một chất. *Tạo ra* trừ *tiêu hao* là phần mà phản ứng làm thay đổi. Phản ứng xảy ra $\dot\xi$ lần trong một giây, và mỗi lần nó làm chất J thay đổi $\nu_\mathrm{J}$. Chỉ có thế.

Với cái hộp của ta, $\dot n$ tính bằng mol/s:

| Chất | $\nu_\mathrm{J}$ | Vào | Ra |
| ------------ | ---: | ---: | ----------------: |
| $\ce{N2}$ | $-1$ | 100 | $100 - \dot\xi$ |
| $\ce{H2}$ | $-3$ | 240 | $240 - 3\dot\xi$ |
| $\ce{NH3}$ | $+2$ | 0 | $2\dot\xi$ |
| cộng lại | $-2$ | 340 | $340 - 2\dot\xi$ |

Chất không phản ứng có hệ số bằng không. Hàng của nó nói "ra = vào", đúng như phải thế.

## Những đường thẳng {#sec:rxb-straight-lines}

::: figure fig:rxb-extent-lines {fig=t1-04-extent-lines width=1 interactive=rxb-extent-as-a-handle}
Những gì đi ra khỏi hộp, vẽ theo độ tiến triển. Mỗi chất có một đường thẳng, và độ dốc của đường ấy là hệ số của chất trong phương trình. Trong bản chuyển động, bạn quay tay quay và nhìn các ô đầy lên hay vơi đi.
:::

Trong @fig:rxb-extent-lines, độ tiến triển tăng từ trái sang phải. Nitơ giảm chậm, hydrogen giảm nhanh gấp ba, còn ammonia thì tăng. Hình vẽ dừng lại ở đâu? Ở điểm mà đường đầu tiên chạm mức không. Một dòng không thể ít hơn không có gì. Hydrogen đến đó trước, tại
$$ \dot\xi_\mathrm{max} = \frac{\qty{240}{mol/s}}{3} = \qty{80}{mol/s} . $$
Vậy hydrogen là chất phản ứng hết trước, tuy lượng của nó nhiều hơn nitơ hẳn. Nhìn hình là thấy ngay, không cần tính gì: đường đi xuống nào chạm đáy trước tiên?

Nhà máy thật thường dừng lại sớm hơn nhiều. Phản ứng đi được bao xa là câu hỏi của Tập P2, còn đi nhanh đến đâu là câu hỏi của một tập nói về bình phản ứng. Phép cân bằng không bận tâm chuyện ấy. Nó nhận độ tiến triển mà nhà máy có, rồi nói điều gì suy ra từ đó.

## Từ một đồng hồ đo đến cả bảng {#sec:rxb-one-meter}

::: example ex:rxb-one-meter (Một đồng hồ đo)
*Câu hỏi.* Mỗi giây có 100 mol nitơ và 240 mol hydrogen đi vào hộp. Đồng hồ đo ở ống phía sau chỉ 40 mol/s ammonia. Trong ống ấy còn những gì?

*Đếm.* Hai lưu lượng đi ra là ẩn, và độ tiến triển cũng là ẩn. Thế là ba. Có ba phép cân bằng, mỗi chất một phép. Không còn số tự do nào.

*Giải.* Hãy bắt đầu từ chất có đồng hồ đo: $40 = 2\dot\xi$, vậy $\dot\xi = 20$ mol/s. Rồi đến các chất kia:
$$ \begin{aligned} \dot n_{\ce{N2}} &= 100 - 20 = \qty{80}{mol/s} \\ \dot n_{\ce{H2}} &= 240 - 3 \times 20 = \qty{180}{mol/s} . \end{aligned} $$

*Kiểm tra* bằng các nguyên tử, thứ ta chưa dùng đến. Nitơ: $2 \times 80 + 40 = 200$, như ở dòng vào. Hydrogen: $2 \times 180 + 3 \times 40 = 480$, như ở dòng vào.
:::

::: figure fig:rxb-one-measured-stream {fig=t1-04-one-measured-stream width=1}
Một con số được đo, và cả bảng suy ra theo. Những con số trong các ô nhạt là số tính được.
:::

Vì thế mà với một cái ống có ba chất khí, một đồng hồ đo có thể là đủ (@fig:rxb-one-measured-stream). Mỗi phản ứng cần một số đo, và @sec:rxb-how-many-new sẽ biến điều này thành một quy tắc.

Dấu của độ tiến triển cần một lời dặn. Độ tiến triển chỉ có nghĩa khi đi cùng *phương trình* của nó. Có người viết $\ce{1/2 N2 + 3/2 H2 -> NH3}$ cho cùng phản ứng ấy, và viết thế là được phép. Khi đó cùng một nhà máy có độ tiến triển 40 mol/s chứ không phải 20. Các dòng vẫn thế, chỉ cách đếm công thức nấu ăn là khác. Vậy hãy luôn viết phương trình bên cạnh mỗi độ tiến triển.

Độ tiến triển cũng có thể âm. Điều đó có nghĩa là phản ứng chạy ngược: ammonia đi vào, nitơ và hydrogen đi ra. Công thức không phải sửa gì.

::: figure fig:rxb-check-extent {fig=t1-04-check-extent width=1}
Câu hỏi tự kiểm tra. Hydrogen cháy trong một dòng oxygen: 2 phân tử hydrogen với 1 phân tử oxygen cho 2 phân tử nước. Đường nào là hydrogen?
:::

::: check chk:rxb-extent
1. Trả lời câu hỏi của @fig:rxb-check-extent. Chất nào hết trước?
2. Trong một cái hộp có phản ứng $\ce{2CO + O2 -> 2CO2}$. 10 mol/s $\ce{CO}$ và 10 mol/s $\ce{O2}$ đi vào, và 6 mol/s $\ce{CO2}$ đi ra. Độ tiến triển là bao nhiêu? Còn những gì đi ra nữa?
3. Trong câu 2, độ tiến triển lớn nhất có thể là bao nhiêu?
4. Với cái hộp này, một người bạn tìm được độ tiến triển 3 mol/s, còn bạn tìm được 6 mol/s. Cả hai đều tính không sai chỗ nào. Sao lại thế được?
:::
