---
title: Nguyên tử hay phản ứng?
source: content/T1-chemical-engineering-principles/04-balances-with-reactions/05-atoms-or-reactions.md
source_hash: 499651e2
translator: agent:vi-2026-12
reviewed_by: ""
---

Bây giờ bạn có hai cách cân bằng một cái hộp. Một cách dùng độ tiến triển, cách kia dùng nguyên tử. Cách nào ít việc hơn? Và liệu chúng có thể cho hai câu trả lời khác nhau không?

## Một cái hộp, hai cách {#sec:rxb-two-ways}

::: example ex:rxb-two-reactions (Hai phản ứng, giải hai lần)
*Câu hỏi.* 100 mol methane và 300 mol hơi nước đi vào một cái hộp. Có hai phản ứng:
$$ \begin{aligned} &\ce{CH4 + H2O -> CO + 3H2} \\ &\ce{CO + H2O -> CO2 + H2} . \end{aligned} $$
Trong dòng đi ra (@fig:rxb-reformer-sheet) có 22 mol methane và 30 mol carbon dioxide. Hãy tìm hơi nước, carbon monoxide và hydrogen. Các con số do chúng tôi tự nghĩ ra, và cái hộp là một mô hình.

*Cách thứ nhất, bằng độ tiến triển.* Gọi chúng là $\xi_1$ và $\xi_2$, tính bằng mol cho cơ sở tính toán này.
$$ \begin{aligned} \text{methane:} \quad & 22 = 100 - \xi_1 , & \xi_1 &= \qty{78}{mol} \\ \text{carbon dioxide:} \quad & 30 = 0 + \xi_2 , & \xi_2 &= \qty{30}{mol} . \end{aligned} $$
Bây giờ ba chất kia suy ra theo. Hãy để ý carbon monoxide: phản ứng thứ nhất tạo ra nó, phản ứng thứ hai dùng đến nó.
$$ \begin{aligned} n_{\ce{CO}} &= 78 - 30 = \qty{48}{mol} \\ n_{\ce{H2O}} &= 300 - 78 - 30 = \qty{192}{mol} \\ n_{\ce{H2}} &= 3 \times 78 + 30 = \qty{264}{mol} . \end{aligned} $$

*Cách thứ hai, bằng nguyên tử.* Hãy quên cả hai phương trình đi. Chỉ nhìn những gì đi vào và những gì đi ra.
$$ \begin{aligned} \text{carbon:} \quad & 100 = 22 + 30 + n_{\ce{CO}} , & n_{\ce{CO}} &= \qty{48}{mol} \\ \text{oxygen:} \quad & 300 = 2 \times 30 + 48 + n_{\ce{H2O}} , & n_{\ce{H2O}} &= \qty{192}{mol} \\ \text{hydrogen:} \quad & 1000 = 4 \times 22 + 2 \times 192 + 2 n_{\ce{H2}} , & n_{\ce{H2}} &= \qty{264}{mol} . \end{aligned} $$

*Kiểm tra* bằng khối lượng, thứ mà cả hai cách chưa dùng đến: 7,009 kg đi vào, và 7,009 kg đi ra.
:::

::: figure fig:rxb-reformer-sheet {fig=t1-04-reformer-sheet width=1}
Cái hộp của ví dụ. Hai dòng đi vào, năm chất đi ra trong một ống, và hai chất trong đó đã được đo.
:::

::: figure fig:rxb-two-ways-one-answer {fig=t1-04-two-ways-one-answer width=1}
Vẫn năm con số ấy, tìm bằng hai cách. Bên trái, hai độ tiến triển điều khiển tất cả. Bên phải, ba hàng nguyên tử làm việc đó.
:::

Hai cách cho những con số giống nhau (@fig:rxb-two-ways-one-answer). Đây không phải là may mắn. Một phương trình đã cân bằng thì giữ nguyên các nguyên tử, vì vậy mỗi phép cân bằng theo độ tiến triển chính là một phép cân bằng nguyên tử mặc áo khác.

Cách nào tốt hơn? Điều đó tuỳ vào những gì bạn biết.

- Hãy chọn *nguyên tử* nếu bạn biết các dòng, mà không biết chuyện gì xảy ra bên trong. Trong ví dụ, cách thứ hai không hề dùng đến các phương trình. Bạn thậm chí không cần biết phản ứng nào đang chạy.
- Hãy chọn *độ tiến triển* nếu bạn biết các phản ứng, và muốn biết một thay đổi gây ra điều gì. "Hydrogen sẽ ra sao nếu phản ứng thứ hai đi xa gấp đôi?" là câu hỏi cho độ tiến triển. Các nguyên tử không trả lời được câu ấy.

## Bao nhiêu phản ứng là mới? {#sec:rxb-how-many-new}

Có người đưa cho bạn một danh sách dài hơn cho cùng cái hộp, và viết thêm phản ứng thứ ba dưới hai phản ứng kia:
$$ \ce{CH4 + 2H2O -> CO2 + 4H2} . $$ {#eq:rxb-third}
Bây giờ có độ tiến triển thứ ba không? Hãy cộng hai phương trình của ví dụ. Carbon monoxide bị triệt tiêu, và bạn được đúng phương trình này (@fig:rxb-third-reaction-is-a-sum). Nó không nói điều gì mới. Việc mà phản ứng thứ ba làm, hai phản ứng đầu cộng lại đã làm rồi.

::: figure fig:rxb-third-reaction-is-a-sum {fig=t1-04-third-reaction-is-a-sum width=1}
Hai phương trình viết cái nọ dưới cái kia rồi cộng lại. Tổng là phương trình thứ ba, vậy phương trình ấy không mới.
:::

Nếu cho mỗi phản ứng trong ba phản ứng một độ tiến triển, bạn sẽ có ba ẩn cho hai sự thật. Bạn có thể chuyển 5 mol từ hai phản ứng đầu sang phản ứng thứ ba mà không dòng nào thay đổi. Không đồng hồ đo nào tìm ra được sự khác nhau. Vậy trước khi đếm ẩn, hãy đếm xem bao nhiêu phản ứng là *mới*.

Tập F1 có một quy tắc cho con số lớn nhất, và quy tắc ấy chỉ cần bảng nguyên tử (@sec:bal-independent). Với các dòng của một nhà máy, nó đọc như sau.

::: theorem thm:rxb-count (Các nguyên tử cho phép bao nhiêu phản ứng mới)
Gọi $n$ là số chất cắt qua đường bao hoặc được tạo ra bên trong, và $r$ là số hàng độc lập trong bảng nguyên tử của chúng. Khi đó giữa các chất ấy có nhiều nhất
$$ n - r $$ {#eq:rxb-count}
phản ứng độc lập.
:::

::: lean thm:rxb-count
**Máy tính đã kiểm tra điều này.** Lean kiểm tra điều này cho mỗi bảng nguyên tử. Số phản ứng độc lập giữ nguyên mọi nguyên tử không bao giờ nhiều hơn $n - r$. Nó cũng kiểm tra rằng con số này đạt được: có $n - r$ danh sách số độc lập giữ nguyên mọi nguyên tử. Một danh sách như thế có chạy thành phản ứng trong cái hộp của bạn hay không là câu hỏi của hoá học, và không máy tính nào kiểm tra điều đó.
:::

*Độc lập* nghĩa là: không phải tổng của những phản ứng khác. Với cái hộp của ta, bảng là thế này.

| | $\ce{CH4}$ | $\ce{H2O}$ | $\ce{CO}$ | $\ce{CO2}$ | $\ce{H2}$ |
| - | --: | --: | --: | --: | --: |
| C | 1 | 0 | 1 | 1 | 0 |
| H | 4 | 2 | 0 | 0 | 2 |
| O | 0 | 1 | 1 | 2 | 0 |

Có năm chất và ba hàng. Không hàng nào làm ra được từ những hàng khác: chỉ hàng hydrogen có một số khác không ở cột $\ce{H2}$, và hàng carbon không phải là bội của hàng oxygen. Vậy $5 - 3 = 2$ phản ứng là mới, đúng như ta đã thấy (@fig:rxb-how-many-are-new).

::: figure fig:rxb-how-many-are-new {fig=t1-04-how-many-are-new width=1}
Bảng nguyên tử, và cách đếm từ bảng ấy: năm chất, ba hàng, hai phản ứng.
:::

::: example ex:rxb-how-many (Cái hộp này có giải được không?)
*Câu hỏi.* Bạn biết cả hai dòng đi vào cái hộp của @ex:rxb-two-reactions. Bạn phải đo bao nhiêu lưu lượng của khí đi ra? Hãy đếm theo cả hai cách.

*Theo độ tiến triển.* Năm lưu lượng là ẩn, và hai độ tiến triển nữa. Thế là bảy. Có năm phép cân bằng, mỗi chất một phép. Vậy còn $7 - 5 = 2$ số tự do.

*Theo nguyên tử.* Năm lưu lượng là ẩn. Có ba phép cân bằng. Vậy còn $5 - 3 = 2$ số tự do.

*Trả lời.* Bạn cần hai số đo. Hai cách phải cho cùng một con số, và nếu không thì trong danh sách của bạn có chỗ sai.

*Nhưng không phải cặp nào cũng được.* Giả sử bạn đo methane và carbon monoxide. Carbon cho bạn carbon dioxide, oxygen cho bạn hơi nước, và hydrogen cho chất cuối cùng. Tốt. Ở đây, hai chất nào trong năm chất cũng được. Với những cái hộp khác thì có thể không, và khi ấy hai phép cân bằng nói cùng một điều, như bạn đã thấy ở Chương 3 (@sec:mbl-one-too-many).
:::

Hãy cẩn thận với ba cái bẫy.

*Đếm hàng, không đếm nguyên tố.* Con số $r$ đếm những hàng nói được điều gì mới, và nó có thể nhỏ hơn số nguyên tố. Đá vôi tách thành vôi sống và carbon dioxide: ba chất và ba nguyên tố. Nếu đếm nguyên tố, bạn sẽ kết luận là không có phản ứng nào cả. Nhưng hàng oxygen là tổng của hai hàng kia, nên $r = 2$, và còn lại một phản ứng (@pit:bal-count-elements).

*Con số lớn nhất, không phải con số thật.* Định lí nói các nguyên tử *cho phép* bao nhiêu phản ứng. Nó không nói rằng những phản ứng ấy có chạy. Ở nhà máy làm propene trong @ex:rxb-propane có năm chất và hai hàng, vậy được phép có ba phản ứng mới. Ta đã dùng hai. Nếu có phản ứng thứ ba, các nguyên tử không cấm nó, và bạn cần thêm một số đo để nhìn thấy nó.

*Thứ bạn không ghi vào danh sách.* Nếu có chất thứ sáu đi ra mà bạn không biết, thì mọi phép đếm của bạn đều sai. Phép cân bằng khối lượng canh chừng giúp bạn: nó báo rằng còn thiếu một thứ gì đó.

::: figure fig:rxb-check-count-reactions {fig=t1-04-check-count-reactions width=1}
Câu hỏi tự kiểm tra. Ba phương trình giữa carbon, oxygen và hai oxide của carbon. Bao nhiêu trong số đó là mới?
:::

::: check chk:rxb-count
1. Trả lời câu hỏi của @fig:rxb-check-count-reactions.
2. Gỗ cháy trong lò sưởi, và $\ce{CO2}$, $\ce{CO}$, $\ce{H2O}$, $\ce{O2}$, $\ce{N2}$ đi ra. Bạn biết trong gỗ có bao nhiêu carbon, hydrogen và oxygen. Bạn không biết các phản ứng. Bạn chọn cách nào, nguyên tử hay độ tiến triển?
3. Hydrogen, oxygen và nước: có bao nhiêu phản ứng mới?
4. Một bạn cùng lớp có bốn chất và ba độ tiến triển, và thấy nhiều ẩn đến mức không đồng hồ đo nào cho đủ được. Bạn hỏi điều gì trước tiên?
:::
