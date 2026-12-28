---
title: Đi và dừng
source: content/A3-instrumental-analysis/08-paper-and-thin-layers/01-go-and-stop.md
source_hash: 4663028a
translator: agent:vi-2026-12
reviewed_by: ""
---

Làm sao hai thứ có thể xuất phát cùng lúc, đi trong cùng một dòng nước, mà lại dừng ở hai nơi? Bạn biết câu trả lời rồi, từ bất cứ lần đi bộ đường dài nào với một người bạn.

## Hai người đi bộ và nhiều chiếc ghế {#sec:ppr-benches}

Hai người đi dọc một con sông. Họ đi cạnh nhau, bước nào cũng đều nhau, và nhanh như nhau. Nhưng dọc đường có những chiếc ghế. Một người gần như gặp ghế nào cũng ngồi xuống. Người kia ngắm cảnh một lát rồi đi tiếp.

::: figure fig:ppr-benches {fig=a3-08-walk-and-bench width=1}
Hai người đi bộ với cùng một tốc độ. Một người ngồi nghỉ nhiều lần hơn, và sau một giờ thì cô ấy ở phía sau.
:::

Sau một giờ, giữa họ có một khoảng cách dài. Người phía trước đã đi nhanh hơn sao? Không, và bạn có thể kiểm tra bằng một đoạn phim: hễ cả hai cùng đang bước thì mỗi giây họ đi được quãng đường như nhau. Khoảng cách trong @fig:ppr-benches sinh ra ở những chiếc ghế. Đó là khoảng cách về *thời gian*, còn tốc độ không dính dáng gì.

Bây giờ hãy thay hai người đi bộ bằng các phân tử. Nước đang leo lên là chuyến đi bộ, và tờ giấy là một dãy ghế. Phân tử nào trôi trong nước thì đi cùng với nước, nhanh đúng bằng nước. Phân tử nào bám vào một sợi giấy thì đứng yên. Rồi nó buông ra và lại trôi đi.

::: figure fig:ppr-three-views {fig=a3-08-three-views-paper width=1}
Một dải giấy nhìn theo ba cách. Mắt thấy một vị trí. Các hạt bám vào rồi buông ra. Các kí hiệu đếm thời gian.
:::

Hai phía của trò chơi này có tên, và bạn đã biết. Tờ giấy cùng mọi thứ gắn vào nó là pha tĩnh (@def:tlc-stationary-phase), còn nước leo lên là pha động (@def:tlc-mobile-phase). Trong phòng thí nghiệm bạn sẽ nghe thêm một từ nữa.

::: definition def:ppr-eluent (Dung môi rửa giải) {lean="none: tên gọi của một chất lỏng trong một phương pháp"}
**Dung môi rửa giải** là chất lỏng người ta chọn để mang các chất đi dọc theo tờ giấy, bản mỏng hoặc cột. Trên giấy, đó chính là pha động.
:::

Vậy nước máy là dung môi rửa giải cho dải giấy của chúng ta, và nước muối là một dung môi rửa giải khác. Từ này cho biết ai làm việc chuyên chở. Nó không cho biết việc ấy làm tốt đến đâu.

## Nhật kí của một phân tử {#sec:ppr-diary}

Giả sử bạn theo được một phân tử duy nhất và cứ vài giây lại ghi vị trí của nó. Cuốn nhật kí ấy trông ra sao?

::: figure fig:ppr-diary {fig=a3-08-one-molecule-diary width=1}
Nhật kí của một phân tử, một mô hình có may rủi do máy tính tạo ra. Các đoạn nằm ngang là lúc dừng trên một sợi giấy. Các đoạn đi lên thì theo nước.
:::

Trước hết hãy nhìn các đoạn đi lên trong @fig:ppr-diary. Chúng song song với đường của nước, vì khi đang đi thì phân tử nhanh bằng nước quanh nó. Không có đoạn nào nhanh, cũng không có đoạn nào chậm. Rồi hãy nhìn các đoạn nằm ngang. Chúng dài ngắn đủ cả, vì không ai bảo phân tử khi nào phải buông ra.

Mô hình này có chừng một chục lần dừng, để bạn nhìn thấy được chúng. Phân tử thật dừng nhiều lần hơn thế rất nhiều. Bạn sẽ ước lượng con số ấy trong @exr:ppr-how-often, mà chỉ cần biết bề rộng của một vết.

Còn một phân tử khác của cùng màu ấy thì sao? Nhật kí của nó có những lần dừng khác, vào những lúc khác. Nhưng cả hai ngồi nghỉ trong một *phần* thời gian gần như nhau, vì cùng những sợi giấy ấy giữ cả hai theo cùng một cách. Và ta chỉ cần biết phần thời gian này.

## Một phần thời gian {#sec:ppr-share}

::: figure fig:ppr-share {fig=a3-08-share-of-time width=1 interactive=go-and-stop}
Mỗi màu mười phân tử, ở một thời điểm. Của màu ở dưới có bốn phân tử nằm trong nước đang chảy, của màu ở trên có tám. Trong bản trên mạng, bạn chọn mỗi màu nghỉ bao lâu, và các vết chuyển động.
:::

::: law law:ppr-share-of-time (Phần thời gian) {evidence=lab:ppr-three-waters lean="none: một phát biểu về trung bình của nhiều phân tử, được dẫn ra ở dưới"}
Một chất ở trong chất lỏng đang chảy trong phần $p$ của thời gian thì, tính trung bình, đã đi được cũng chừng ấy phần quãng đường của mép trước:
$$ R_\mathrm{f} = p. $$ {#eq:ppr-share}
Điều này đúng khi chất lỏng thấm đầy giấy đều như nhau từ vạch xuất phát đến mép trước, và khi các phân tử đổi chỗ thường xuyên đến mức giá trị trung bình có ý nghĩa.
:::

Có một điều hẳn làm bạn băn khoăn. Nước không leo lên với tốc độ không đổi. Nó chạy vụt lên xentimét đầu tiên và bò qua xentimét thứ sáu. Khi ấy một phần *thời gian* có còn là một phần *quãng đường* nữa không?

::: derivation der:ppr-share (Vì sao mép trước chậm dần không làm hỏng gì) {lean="none: một tích phân với tốc độ bất kì của mép trước"}
Gọi tốc độ của nước là $v(t)$. Nó có thể thay đổi theo thời gian thế nào cũng được. Từ lúc bắt đầu đến lúc kết thúc, mép trước đi được quãng đường
$$ L = \int_0^{T} v\,\mathrm{d}t . $$
Trong một khoảng thời gian nhỏ $\mathrm{d}t$, một phân tử đi được $v\,\mathrm{d}t$ nếu nó ở trong nước, và không đi được chút nào nếu nó bị giữ. Rất nhiều phân tử cùng loại thì ở trong nước trong phần $p$ của khoảng thời gian nhỏ ấy. Vậy quãng đường trung bình của chúng là $p\,v\,\mathrm{d}t$, và trong cả lượt chạy là
$$ \bar{y} = \int_0^{T} p\,v\,\mathrm{d}t = p \int_0^{T} v\,\mathrm{d}t = p\,L . $$
Chia cho $L$, ta được $\bar{y}/L = p$.
:::

Tốc độ đã biến mất khỏi kết quả. Nó có thể nhanh hay chậm, vào ngày nóng hay ngày lạnh, còn phần quãng đường vẫn giữ nguyên chừng nào $p$ còn giữ nguyên. Vì thế $R_\mathrm{f}$ là một con số dùng được, còn "24 mm" thì không.

::: example ex:ppr-minutes (Bao nhiêu phút trên ghế)
*Lượt chạy trong câu hỏi mở đầu mất 15 phút, và mép trước đi được 60 mm. Một phân tử của mỗi màu trôi trong bao lâu và bị giữ trong bao lâu? Khi đang đi thì nó nhanh đến mức nào?*

*Lời giải.* Hai phần thời gian là $24/60 = 0{,}40$ và $48/60 = 0{,}80$. Màu thứ nhất trôi trong $0{,}40 \times 15 = 6$ phút và bị giữ trong 9 phút. Màu thứ hai trôi 12 phút và bị giữ 3 phút. Trong lúc trôi, cả hai đều có tốc độ của nước, trung bình 4 mm mỗi phút.

*Kiểm tra.* $6 \times 4 = 24$ mm và $12 \times 4 = 48$ mm. (Với một mép trước chậm dần, phép kiểm tra ngắn này chỉ đúng nếu các lần dừng rải đều trên cả lượt chạy, và quả thật chúng rải đều.)
:::

Vậy câu C đúng. Không ai bị vượt vì kém tốc độ. Còn 24 mm kia mất đi như thế nào? Màu thứ nhất đã ngồi lâu hơn sáu phút.

Nhiều khi so hai khoảng thời gian với nhau thì tiện hơn. Cứ mỗi phút trôi, một chất bị giữ trong
$$ \frac{1 - p}{p} $$ {#eq:ppr-held}
phút. Với màu thứ nhất đó là 1,5 phút, với màu thứ hai là 0,25 phút. Màu thứ nhất bị giữ mạnh gấp *sáu* lần, dù quãng đường của nó chỉ ngắn bằng một nửa. Hãy nhớ tỉ số này, vì ở Chương 9 nó sẽ có tên.

::: remark rem:ppr-front
Mép trước chỉ nói thật khi phần giấy phía sau nó đã thấm đầy. Trong giấy thật, nước chạy trước ở những khe mảnh nhất, còn các khe rộng thì đầy sau. Khi ấy ở gần mép trước có ít nước hơn một chút so với phía dưới, và $R_\mathrm{f}$ ra nhỏ hơn phần thời gian một chút. Đây là suy luận của chính chúng tôi, và chúng tôi không có con số nào cho giấy lọc cà phê. Trong phần còn lại của chương, ta coi hai đại lượng này bằng nhau.
:::

::: figure fig:ppr-check-faster {fig=a3-08-check-who-is-faster width=1}
Hai cuốn nhật kí từ một mô hình, dùng cho @chk:ppr-faster.
:::

::: check chk:ppr-faster
1. Trong @fig:ppr-check-faster, phân tử nào nhanh hơn khi đang chuyển động?
2. Đọc cả hai phần thời gian từ hình vẽ.
3. Một chất có $R_\mathrm{f} = 1$. Nó đã làm gì suốt thời gian ấy? Còn một chất có $R_\mathrm{f} = 0$ thì sao?
4. Bạn cho cùng một dải giấy chạy vào một ngày mát, và nó mất 25 phút thay vì 15. Mép trước vẫn đi xa như lần trước. Bạn đoán hai giá trị $R_\mathrm{f}$ sẽ ra sao, và muốn vậy thì điều gì phải giữ nguyên?
:::
