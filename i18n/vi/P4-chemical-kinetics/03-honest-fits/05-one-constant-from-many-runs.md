---
title: Một hằng số từ nhiều lần chạy
source: content/P4-chemical-kinetics/03-honest-fits/05-one-constant-from-many-runs.md
source_hash: 1840659d
translator: agent:vi-2026-12
reviewed_by: ""
---

Daniels và Johnston không dừng lại sau một bình. Ở 45 °C họ có ba lần chạy: 0,0309; 0,0293 và 0,0294 mỗi phút (trang 70). Mỗi số là hằng số của bài báo: trung bình của các hằng số tính từ một số đọc đến số đọc kế tiếp, với lượng lúc đầu của bài báo. Một lần chạy tốt đến khoảng 0,3 phần trăm, nếu bạn tin độ phân tán quanh đường cong của nó. Lần thứ nhất và lần thứ hai khác nhau 5 phần trăm.

Như thế không phải là làm tồi. Người ta lặp lại chính là để thấy điều đó. Bình thứ hai có một lần nạp khác, một ngày khác, một bàn tay khác bấm đồng hồ, và mọi thứ vốn không đổi *trong* lần chạy thứ nhất mà lại sai thì giờ được tự do khác đi.

::: figure fig:hon-within-and-between {fig=p4-03-within-and-between width=1}
Mười ba lần chạy ở năm nhiệt độ, mỗi lần được vẽ bằng khoảng cách của nó đến trung bình của nhóm [@daniels1921]. Các thanh nhỏ là 0,3 phần trăm, độ phân tán bên trong lần chạy 26 mà một chương trình in ra. Chúng tôi đặt chúng lên mọi lần chạy để so sánh. Các lần chạy khác nhau nhiều hơn hẳn các thanh của chúng.
:::

Có hai điều phải nói về bảng này. Bài báo có một lần chạy thứ mười bốn, số 25 ở 65 °C, chỉ có 32,6 mmHg lúc đầu. Hằng số của nó là 0,345 mỗi phút, cao hơn trung bình của hai lần kia 18 phần trăm. Các tác giả không đưa nó vào trung bình, và chúng tôi cũng không, nên độ phân tán của chúng tôi là của mười ba lần chạy có trong các trung bình của họ. Và một lần chạy ở 25 °C được ghi là 0,00801 trong bảng ở trang 70 nhưng là 0,00201 trong bảng đầy đủ trước đó. Chỉ số thứ hai cho ra trung bình được in, nên chúng tôi dùng số ấy.

## Hai loại phân tán {#sec:hon-two-kinds}

F3 có tên cho chuyện này (Chương 8). Có một độ phân tán $s_\mathrm{r}$ trong một lần chạy và một độ phân tán $s_\mathrm{L}$ giữa các lần chạy, và một lần chạy riêng lẻ chịu cả hai (@eq:man-both). Khi bạn có $N$ lần chạy, độ không đảm bảo đo của trung bình của chúng là
$$ u = \sqrt{\frac{s_\mathrm{L}^2 + s_\mathrm{r}^2}{N}} = \frac{s}{\sqrt{N}}, $$ {#eq:hon-mean-of-runs}
và $s$ là độ lệch chuẩn của các kết quả, mỗi lần chạy một kết quả. Trong nó đã có sẵn cả hai loại. Bạn không cần tách chúng ra.

::: example ex:hon-three-runs (Ba lần chạy ở 45 °C)
Trung bình của cả ba là
$$ k = \frac{k_1 + k_2 + k_3}{3} = \qty{0.0299}{1/min}, $$
với $k_1 = \qty{0.0309}{1/min}$, $k_2 = \qty{0.0293}{1/min}$ và $k_3 = \qty{0.0294}{1/min}$. Độ lệch chuẩn của chúng là $s = \qty{0.00090}{1/min}$, và với $N = 3$
$$ u = \frac{s}{\sqrt{N}} = \qty{0.00052}{1/min}, $$
tức là 1,7 phần trăm. Nếu bạn gộp ba lần chạy với các thanh 0,3 phần trăm, bạn đã viết 0,00005. Con số ấy đẹp hơn sự thật mười lần.
:::

Đây là câu trả lời cho cái bẫy lâu đời nhất của việc khớp. Đổ mọi điểm của mọi lần chạy vào một tệp rồi khớp chung, và chương trình đếm được 48 điểm. Nó chia cho $\sqrt{48}$. Nhưng số lần thử *độc lập* là ba. Hãy khớp riêng từng lần chạy, rồi lấy trung bình của các hằng số.

::: figure fig:hon-one-value {fig=p4-03-one-value width=1}
Ba lần chạy và một giá trị. Bên trái, gộp theo các thanh của chương trình: dải thì mảnh, và không lần chạy nào nằm trong đó. Bên phải, gộp theo độ phân tán giữa các lần chạy: dải này trung thực. Các lần chạy ở 45 °C, các thanh như trong hình trước.
:::

Còn trọng số thì sao? Những lần chạy có thanh sai số nhỏ được trọng số lớn hơn khi các thanh nói thật (@eq:man-weighted-mean). Khi độ phân tán giữa các lần chạy lớn hơn nhiều so với từng thanh, độ không đảm bảo đo thật của chúng gần như bằng nhau, và trung bình thường mới đúng. Phép thử là tỉ số Birge (@eq:man-birge). Nếu nó lớn hơn 1 rất nhiều thì các thanh của bạn quá nhỏ.

## Khi chỉ có hai lần {#sec:hon-only-two}

Ở 55 °C có hai lần chạy, 0,0909 và 0,0892. Chúng khác nhau 1,9 phần trăm. Vậy $u$ là 0,9 phần trăm, tức là 0,0008 mỗi phút. Bạn có tin không?

Hai lần chạy có thể khớp nhau nhờ may. Hãy nhìn cả hình: ở 65 °C hai lần chạy cách nhau 1 phần trăm, còn ở 35 °C có ba lần với độ phân tán 8 phần trăm. Nếu cùng những con người ấy với cùng những cái bình ấy có một loại phân tán tính theo phần trăm, thì cả năm nhóm cùng đo nó. Gộp lại, chúng cho 5,1 phần trăm cho một lần chạy, từ 8 hiệu độc lập. Với trung bình của hai lần chạy thì đó là 3,6 phần trăm, gấp bốn lần điều mà hai lần chạy tự nói về mình.

Chúng tôi lấy số lớn hơn. Đó là một lựa chọn, và chúng tôi nói rõ đó là lựa chọn. Có người có thể phản đối rằng những lần chạy chậm ở nhiệt độ thấp thì khó hơn những lần chạy nhanh, nên 5 phần trăm là quá nhiều ở 55 °C. Điều đó có thể đúng. Hai lần chạy không cho thấy được điều đó.

Vậy đây là dòng cuối của câu chuyện. Từ lần chạy 26 ta có 0,0916 ± 0,0006 mỗi phút. Cho *hằng số ở 55 °C*, thứ mà một người ở một thành phố khác sẽ đo, chúng tôi viết 0,090 ± 0,003 mỗi phút, từ hai lần chạy, với độ phân tán của cả năm nhiệt độ. Nó là trung bình của hai hằng số của bài báo, 0,0909 và 0,0892, vì chúng tôi chỉ tự khớp một trong hai lần chạy này. Vì thế dòng 4 của báo cáo trong @fig:hon-report-of-a-constant phải nêu phương pháp của bài báo, không phải đường cong của chúng tôi. Bốn mẩu giấy đã nói 0,0003 và 0,0002. Sự thật về thế giới rộng gấp mười lần, và nó chưa bao giờ có mặt trên tờ giấy ấy.

5 phần trăm ấy từ đâu mà ra? Chúng tôi không biết. Bể nước không thể là nguyên nhân, nếu nó tốt như các tác giả nói: 0,03 °C (trang 65) làm hằng số này thay đổi 0,35 phần trăm. Có thể đó là lần nạp, hoặc áp suất cuối, hoặc bàn tay đã vẽ đường cong.

## Một báo cáo mà người khác dùng được {#sec:hon-report}

Một hằng số không có câu chuyện của nó thì ít ích lợi. Sẽ có người muốn làm lại nó, hoặc gộp nó với một hằng số khác, hoặc tìm ra lỗi của bạn. Đây là những gì họ cần.

::: algorithm alg:hon-report (Một báo cáo về hằng số có gì trong đó)
1. *Con số, độ không đảm bảo đo và đơn vị*, với nhiều nhất hai chữ số trong độ không đảm bảo đo.
2. *Đã đo cái gì*: phản ứng viết thành phương trình, nhiệt độ và độ không đảm bảo đo của nó, định luật cùng với bậc.
3. *Số liệu*: bao nhiêu lần chạy, mỗi lần bao nhiêu điểm, từ phần nào của phản ứng đến phần nào.
4. *Phép khớp*: đường cong hay đường thẳng, các trọng số, và bạn lấy giá trị cuối bằng cách nào.
5. *Độ không đảm bảo đo chứa những gì.* Độ phân tán trong một lần chạy, hay giữa các lần chạy? Giá trị cuối? Hãy nêu cả những gì còn thiếu.
6. *Một nơi có thể tìm thấy các số đọc.*
:::

::: figure fig:hon-report-of-a-constant {fig=p4-03-report-of-a-constant width=1}
Hai báo cáo về một hằng số. Báo cáo bên trái có nhiều chữ số hơn. Báo cáo bên phải thì dùng được, kiểm tra được và sửa được.
:::

Sáu dòng ấy tốn của bạn năm phút. Bài báo năm 1921 có gần đủ cả sáu, và nhờ vậy mà một trăm năm sau chúng tôi còn tháo rời nó ra được.

::: check chk:one-constant-from-many-runs
1. Một lần chạy 500 điểm cho $k$ với ±0,1 phần trăm. Lần chạy thứ hai cho một giá trị cách đó 4 phần trăm. Hằng số của bạn có độ không đảm bảo đo khoảng bao nhiêu?
2. Bạn có sáu lần chạy với độ lệch chuẩn 5 phần trăm. Độ không đảm bảo đo của trung bình là bao nhiêu? Bạn cần bao nhiêu lần chạy để được 1 phần trăm?
3. Vì sao đưa các điểm của mọi lần chạy vào một phép khớp là sai?
4. @fig:hon-check-report là một câu từ một bài báo tự đặt ra. Trong đó thiếu gì?
:::

::: figure fig:hon-check-report {fig=p4-03-check-report width=0.8}
Cho câu hỏi 4 của phần kiểm tra. Một báo cáo tự đặt ra.
:::

Bây giờ hãy tự cầm tờ số liệu năm 1921, và viết mẩu giấy thứ năm.
