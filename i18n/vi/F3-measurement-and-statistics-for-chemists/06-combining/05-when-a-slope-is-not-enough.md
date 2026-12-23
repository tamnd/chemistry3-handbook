---
title: Khi một độ dốc không đủ
source: content/F3-measurement-and-statistics-for-chemists/06-combining/05-when-a-slope-is-not-enough.md
source_hash: 927a4cd8
translator: agent:vi-2026-12
reviewed_by: ""
---

Một loại thuốc rời khỏi máu, và có người đã đo xem nhanh đến đâu: hằng số tốc độ là $k = 0{,}10 \pm 0{,}04$ mỗi giờ. Sau bao lâu thì một nửa đã đi? Theo @eq:req-time, chu kì bán huỷ là $t = \ln 2/k$, tức 6,9 giờ. (Các con số do chúng tôi đặt ra.)

Còn độ không đảm bảo? Công thức là một thương, vậy ta đưa phần trăm qua. $k$ có 40 phần trăm, nên $t$ có 40 phần trăm: $6{,}9 \pm 2{,}8$ h, tức từ 4,2 đến 9,7 h.

Giờ hãy thử bằng các bước, như ở @sec:prp-one-step. Với $k = 0{,}14$ mỗi giờ, chu kì bán huỷ là 5,0 h. Với $k = 0{,}06$ mỗi giờ là 11,6 h. Vậy về một phía là 2,0 giờ, về phía kia là 4,6 giờ. Số nào trong hai số ấy là độ không đảm bảo?

## Một đường cong uốn đi {#sec:prp-bend}

Không số nào cả. Cách viết $6{,}9 \pm 2{,}8$ nói rằng hai phía như nhau, mà chúng không như nhau. @fig:prp-one-over cho thấy lí do. Trên một đoạn nhỏ quanh một điểm, đường cong trơn nào cũng là đường thẳng. Nhưng một bước 40 phần trăm không phải là một đoạn nhỏ, và trên đoạn ấy đường cong uốn đi.

::: figure fig:prp-one-over {fig=f3-06-one-over width=0.9}
Từ hằng số tốc độ đến chu kì bán huỷ. Bước trên trục nằm ngang bằng nhau ở hai phía. Khoảng ở bên cạnh thì không. Đường đứt nét là độ dốc ở điểm giữa, và nó nói trước một khoảng sai.
:::

Mọi điều bạn học ở mục từng bước đều đứng trên bước 1 của @der:prp-step: "ở gần một điểm". Bảng tính tự cho bạn biết khi nào điều này không còn đúng. Hãy dịch đại lượng đầu vào lên, rồi dịch xuống. Nếu hai bước cỡ bằng nhau thì mọi chuyện ổn. Với pH ta có 0,24 về một phía và 0,23 về phía kia. Với chu kì bán huỷ ta có 4,6 và 2,0.

Một quy tắc để dùng khi làm việc:

- Nếu hai bước khác nhau ít hơn một phần năm, hãy lấy nửa khoảng cách giữa hai đầu và dùng nó làm phần góp.
- Nếu chúng khác nhau nhiều hơn, đừng viết một dấu ±. Hãy viết cả hai đầu: *"chu kì bán huỷ là 6,9 h, nằm giữa 5,0 và 11,6 h."*

Khi chỉ có một đại lượng đầu vào đáng kể thì thế là đủ. Đường cong mang hai đầu sang, dù nó uốn nhiều đến đâu. @fig:prp-curve-bends vẽ hai trường hợp cạnh nhau.

::: figure fig:prp-curve-bends {fig=f3-06-curve-bends width=0.95}
Cùng một đường cong với một bước nhỏ và với một bước lớn. (a) Khó mà phân biệt được đường cong với độ dốc của nó, và một dấu ± là đủ. (b) Chúng tách nhau ra, và khoảng trở nên lệch về một phía.
:::

## Một cái chai có ghi ngày {#sec:prp-shelf-life}

Nếu nhiều đại lượng đầu vào cùng đáng kể mà công thức lại uốn thì sao? Đây là một trường hợp ở kho hoá chất, với những con số do chúng tôi đặt ra. Một dung dịch thử yếu dần theo thời gian. Ở 25 °C nó dùng được $30 \pm 2$ ngày. Giữ lạnh thì nó bền lâu hơn. Một phản ứng có năng lượng $E_\mathrm{a} = 80 \pm 10$ kJ/mol làm nó yếu đi, và tủ lạnh có $5 \pm 2$ °C. Bạn ghi ngày nào lên chai?

Theo định luật ở @sec:prp-arrhenius, phản ứng chậm đi bao nhiêu lần thì thời gian dài thêm bấy nhiêu lần:
$$ t = \qty{30}{d} \cdot \exp\left[\frac{E_\mathrm{a}}{R}\left(\frac{1}{T} - \frac{1}{\qty{298.15}{K}}\right)\right]. $$ {#eq:prp-shelf-life}
Ở 5 °C hệ số này là 10,2, vậy $t = 305$ ngày. Giờ hãy dịch từng đại lượng đầu vào về cả hai phía (@fig:prp-both-ends).

::: figure fig:prp-both-ends {fig=f3-06-both-ends width=0.95 interactive=both-ends}
Từng đại lượng đầu vào của cái chai, dịch xuống và dịch lên một đoạn bằng độ không đảm bảo của nó. Các thanh bắt đầu ở giá trị tốt nhất, 305 ngày. Năng lượng quyết định, và thanh của nó về bên phải dài hơn về bên trái nhiều.
:::

| Ta dịch | đầu thấp, ngày | đầu cao, ngày |
| ----------------------- | ------- | ------- |
| 30 ± 2 ngày ở 25 °C | 285 | 326 |
| $E_\mathrm{a} = 80 \pm 10$ kJ/mol | 229 | 408 |
| 5 ± 2 °C | 239 | 392 |
| **cộng bình phương, từng phía** | **202** | **442** |

Ở dòng cuối ta cộng bình phương của mọi bước về bên trái, được 104 ngày, và của mọi bước về bên phải, được 136 ngày. Đây là một cách làm thô, và ta muốn biết nó thô đến đâu.

## Hỏi mười nghìn cái chai {#sec:prp-crowd}

Bạn thử được điều ấy nếu có nhiều chai trong nhiều tủ lạnh. Ta thì có máy tính. Nó dựng lên 10 000 cái chai. Với mỗi chai, nó rút ba con số từ ba hình chuông: một thời gian quanh 30 ngày, một năng lượng quanh 80 kJ/mol và một nhiệt độ quanh 5 °C. Nó đặt chúng vào @eq:prp-shelf-life rồi ghi lại đáp số. Sau đó ta nhìn mọi đáp số cùng một lúc. Đây là một [phép tính Monte Carlo]{.idx}, và @fig:prp-crowd-through cho thấy nó.

::: figure fig:prp-crowd-through {fig=f3-06-crowd-through width=1}
Mười nghìn cái chai mô phỏng. (a) Những gì đi vào: ba hình chuông. (b) Những gì đi ra: một đống ngả về bên trái và có cái đuôi dài về bên phải. Hai phần ba số chai nằm giữa hai đường đứt nét.
:::

Hãy xếp các đáp số theo thứ tự rồi đếm. Một phần sáu số chai dùng được chưa đến 209 ngày, và một phần sáu dùng được hơn 443 ngày. Cái ở chính giữa có 300 ngày. Vậy hai phần ba số chai nằm giữa 209 và 443 ngày. Cách làm thô của ta đã cho 202 và 442.

Không cần độ dốc, không cần bình phương, không cần quy tắc nào. Mỗi cái chai đi qua công thức thật, dù công thức uốn nhiều đến đâu. Nếu hai đại lượng đầu vào chung một nguyên nhân thì một lần rút dùng cho cả hai, thế thôi. Cái giá phải trả là bạn nhận được con số mà không hiểu thêm điều gì. Đám đông không cho bạn biết đại lượng nào quyết định. Các thanh thì có.

Thế còn ngày ghi trên chai? Nếu cái chai phải dùng được thì con số ở giữa không giúp bạn, vì một nửa số chai đã hỏng trước ngày ấy. Ai ghi 200 ngày lên chai thì đúng trong năm trên sáu trường hợp. Nếu công việc đòi hơn thế, hãy tìm cách biết năng lượng rõ hơn, hoặc thử dung dịch trước khi dùng.

## Công thức nào đi đường nào? {#sec:prp-which-way}

@fig:prp-which-method gom cả chương vào một trang.

::: figure fig:prp-which-method {fig=f3-06-which-method width=1}
Bốn câu hỏi, và cách làm hợp với từng trường hợp.
:::

Đừng bắt đầu bằng đám đông chỉ vì nó luôn đúng. Hãy bắt đầu bằng các quy tắc nhẩm trong đầu. Trong nửa phút chúng cho bạn biết thể tích quyết định còn khối lượng thì không. Chúng cũng cho bạn biết con số máy tính đưa ra có thể đúng hay không.

::: check chk:when-a-slope-is-not-enough
1. Bạn biết $x = 10 \pm 5$. Hãy tìm cả hai đầu của $1/x$. Bạn viết kết quả thế nào?
2. Giấy thử cho pH 5 ± 0,5. Nồng độ ion hydrogen nằm giữa những giá trị nào?
3. Vì sao đống trong @fig:prp-crowd-through ngả về một bên, dù cả ba hình chuông đều có hai phía như nhau?
4. Một chương trình với 10 000 phần tử cho 300 ngày. Một người bạn chạy lại và được 302. Ai đúng?
:::
