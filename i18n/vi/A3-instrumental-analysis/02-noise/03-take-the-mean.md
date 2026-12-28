---
title: Lấy trung bình
source: content/A3-instrumental-analysis/02-noise/03-take-the-mean.md
source_hash: 1ade29e3
translator: agent:vi-2026-12
reviewed_by: ""
---

## Mười sáu số đọc {#sec:noi-sixteen}

Một cái máy run 4 đơn vị. Bạn muốn biết số đọc chính xác đến 1 đơn vị. Một cái máy tốt hơn đắt bằng cả năm lương của bạn. Chiều nay bạn làm được gì?

Đọc lại, rồi lại đọc lại, mười sáu lần, và lấy trung bình. @fig:noi-sixteen cho thấy 16 lần 16 số đọc và 16 trung bình của chúng. Các trung bình nằm sát nhau hơn bốn lần.

::: figure fig:noi-sixteen {fig=a3-02-mean-of-sixteen width=1}

Bên trái: 256 số đọc đơn lẻ có độ lệch chuẩn 4. Bên phải: trung bình của từng mười sáu số liên tiếp, trên cùng một thang. Độ lệch chuẩn của chúng là 1. Số liệu mô phỏng.

:::

Bạn đã biết định luật này từ tập F3 (@law:sca-mean-of-many). Ở đây ta nói lại một lần nữa, vì cả chương treo trên điều kiện duy nhất của nó.

::: derivation der:noi-mean (Hai số đọc, rồi n số đọc) {lean="none: mệnh đề này đã được kiểm tra trong Tập F3 với tên der:sca-mean-of-many"}

Một số đọc phân tán $s$. Không số đọc nào biết gì về số đọc khác.

1. Cộng hai số đọc. Bình phương của các độ phân tán cộng lại với nhau (@eq:sca-squares-add), nên tổng phân tán $\sqrt{s^2 + s^2} = \sqrt{2}\,s$.
2. Trung bình của hai số là một nửa của tổng. Nó phân tán $\sqrt{2}\,s/2 = s/\sqrt{2}$.
3. Cộng $n$ số đọc. Mỗi số mang thêm một $s^2$. Tổng phân tán $\sqrt{n}\,s$, và trung bình phân tán $\sqrt{n}\,s/n = s/\sqrt{n}$.

:::

::: law law:noi-mean (Đo lặp được lợi gì) {evidence=lab:noi-twenty-pictures lean="none: một định luật thực nghiệm cho các số đọc có thật; phần toán của nó là der:noi-mean"}

Nếu các số đọc không biết gì về nhau, thì trung bình của $n$ số đọc phân tán

$$ s_\mathrm{mean} = \frac{s}{\sqrt{n}}, $$ {#eq:noi-mean}

và tỉ số tín hiệu trên nhiễu tăng $\sqrt{n}$ lần.

:::

Vì sao là căn bậc hai, mà không phải chính $n$? Hãy tung một đồng xu. Ngửa thì bước một bước sang phải, sấp thì bước một bước sang trái. Sau 100 lần tung, bạn không ở cách chỗ cũ 100 bước, vì phần lớn các bước đã xoá lẫn nhau. Bạn cũng không ở đúng chỗ cũ. Thường thì bạn ở cách đó khoảng mười bước (@fig:noi-coin). Sai số của 100 số đọc cũng đi như vậy. Tổng của chúng lớn khoảng bằng mười sai số, và phép lấy trung bình chia nó cho một trăm.

::: figure fig:noi-coin {fig=a3-02-why-the-root width=1}

Bốn mươi lần đi 100 bước theo một đồng xu. Hai đường cong là căn bậc hai của số bước, về phía trên và về phía dưới. Khoảng hai phần ba số lần đi kết thúc ở giữa hai đường ấy. Số liệu mô phỏng.

:::

## Quét rồi lại quét {#sec:noi-scans}

Nhiều máy không cho một con số mà cho cả một đường cong, một phổ. Máy chạy qua phổ một lần, gọi là một lượt quét, rồi chạy lại nhiều lần nữa. Một chương trình cộng các lượt quét và chia cho số lượt. Đó là **phép lấy trung bình**, và nó làm việc ở từng điểm của đường cong. Tín hiệu nằm ở cùng một chỗ trong mọi lượt quét, nên nó ở lại. Nhiễu thì mỗi lần nằm một nơi, nên nó co lại (@fig:noi-scans).

::: figure fig:noi-scans {fig=a3-02-scans-add-up width=1 interactive=add-the-scans}

Một pic yếu sau 1, 4, 16 và 64 lượt quét. Ở hàng đầu tiên, chiều cao của pic bằng nhiễu của một điểm. Trên web, bạn chọn số lượt quét. Số liệu mô phỏng.

:::

::: example ex:noi-sixteen (Từ ba lên mười hai)

Sau một lượt quét, một pic có $S/N = 3$. Sau 16 lượt thì là bao nhiêu? Và cần bao nhiêu lượt quét để lên đến 30?

Theo @eq:noi-mean, tỉ số tăng $\sqrt{16} = 4$ lần, vậy nó là 12.

Muốn có 30, tỉ số phải tăng $30/3 = 10$ lần. Việc này cần $10^2 = 100$ lượt quét.

*Điều này có nghĩa là:* 16 lượt quét đầu đưa tỉ số từ 3 lên 12. 16 lượt tiếp theo chỉ đưa nó lên 17. Nếu một lượt quét mất một phút thì đoạn đường từ 3 lên 12 tốn thêm 15 phút, còn đoạn từ 12 lên 30 tốn 84 phút.

:::

Với mọi trường hợp: nếu bạn đang có tỉ số $r$ và muốn có tỉ số $r_\mathrm{goal}$, số lượt quét phải gấp

$$ n = \left(\frac{r_\mathrm{goal}}{r}\right)^{2} $$ {#eq:noi-scans}

lần số lượt bạn đã có.

## Giá của một chữ số {#sec:noi-price}

Bây giờ bạn kiểm tra được dự đoán của mình ở những trang đầu. Nhiễu phải giảm từ 5 xuống 0,5. Đó là hệ số 10, và giá của nó là $10^2 = 100$ số đọc. Mười số đọc cho 1,6, và năm mươi số đọc cho 0,7.

Thêm một chữ số thì bao giờ cũng phải trả gấp 100 (@fig:noi-price). Nếu một chữ số mất một phút, chữ số tiếp theo mất hơn một giờ rưỡi, và chữ số sau nữa mất một tuần.

::: figure fig:noi-price {fig=a3-02-price-of-a-digit width=1}

Mức nhiễu bằng 5 còn lại bao nhiêu khi có thêm số đọc. Mỗi lần xuống một bậc mười lần thì phải trả gấp một trăm lần số đọc. Thời gian ghi ở mép trên là khi mỗi giây đọc một lần. Số liệu do tính toán.

:::

Dừng lại một chút và nhìn câu vừa rồi bằng con mắt nghi ngờ. Đọc số suốt *một tuần* ư? Trong một tuần, cái đèn làm gì? Định luật có một điều kiện, và ở đây điều kiện ấy vỡ.

## Khi các số đọc biết nhau {#sec:noi-neighbours}

Định luật nói "nếu các số đọc không biết gì về nhau". Khi nào thì chúng biết nhau?

- Khi chúng đứng gần nhau trong nhiễu chậm. Một số đọc cao có những số đọc cao bên cạnh. Mười số như thế liền nhau hầu như chẳng nói cho bạn nhiều hơn một số.
- Khi một chương trình đã làm trơn bản ghi trước khi bạn nhận được nó. Khi đó mỗi điểm mang trong mình một phần của các điểm bên cạnh.
- Khi tất cả cùng mắc một lỗi: cùng một cái cốc rửa chưa sạch, cùng một bước sóng sai, cùng một ngày.

Trong trường hợp cuối, các số đọc có thể nằm sát nhau đến đâu cũng được. Chúng đều sai cùng một lượng, và trung bình của chúng cũng sai đúng lượng ấy (@eq:sca-shared-push). Tập F3 có công thức cho các số đọc chia thành nhóm (@eq:sca-shared-part). Nó bảo rằng nên lặp lại *đúng* bước nào phân tán mạnh nhất. Nếu ngày này khác ngày kia, hãy đo thêm nhiều ngày, chứ không phải đọc thêm nhiều lần trong cùng một ngày.

::: check chk:noi-days

Bạn có tiền cho 100 số đọc của cùng một mẫu nước. Kế hoạch 1: bốn ngày, mỗi ngày 25 số đọc. Kế hoạch 2: 25 ngày, mỗi ngày 4 số đọc (@fig:noi-check-days). Các số đọc đơn lẻ trong một ngày phân tán 5. Trung bình của các ngày phân tán 2, vì mỗi ngày người ta lại chỉnh máy từ đầu.

1. Kế hoạch nào cho trung bình vững hơn? Hãy trả lời trước mà không tính.
2. Tính cả hai bằng $\sqrt{2^2/(\text{số ngày}) + 5^2/100}$.
3. Vì sao Kế hoạch 1 không khá hơn nếu trong mỗi ngày của bốn ngày bạn đọc 1000 lần?

:::

::: figure fig:noi-check-days {fig=a3-02-check-mean-of-means width=1}

Dùng cho @chk:noi-days. Mỗi chấm là một số đọc, và mỗi khung là một ngày.

:::
