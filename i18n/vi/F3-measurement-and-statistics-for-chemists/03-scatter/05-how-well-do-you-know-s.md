---
title: Bạn biết s rõ đến đâu?
source: content/F3-measurement-and-statistics-for-chemists/03-scatter/05-how-well-do-you-know-s.md
source_hash: 5ed77f8b
translator: agent:vi-2026-12
reviewed_by: ""
---

Phần lớn các nhà hoá học không đo một trăm lần. Họ đo ba lần. Vậy hãy đưa thanh kim loại cho một người ít thời gian, phân tích ba lần rồi thôi. Trong bảng có 33 nhóm ba kết quả như thế. Đây là độ lệch chuẩn của mười nhóm đầu, tính bằng phần nghìn của một phần trăm:

| Nhóm | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| $s$ | 4,5 | 2,6 | 2,6 | 1,2 | 2,3 | 2,1 | 0,6 | 4,5 | 2,5 | 0,6 |

Một thanh kim loại, một phương pháp, một phòng thí nghiệm. Cả 100 kết quả cùng nhau cho 3,0. Với các nhóm ba kết quả, $s$ lớn nhất gấp gần tám lần $s$ nhỏ nhất. @fig:sca-ten-groups-of-three có các kết quả đứng sau bảng này.

::: figure fig:sca-ten-groups-of-three {fig=f3-03-ten-groups-of-three width=0.85}
Mười nhóm ba kết quả đầu tiên. Các chấm là kết quả, và thanh bên cạnh vươn một $s$ về mỗi phía của trung bình. Số liệu: [@youden1984, Table 6].
:::

Nếu mười sinh viên nộp mười con số này, có lẽ bạn sẽ khen số 7 làm cẩn thận và bảo số 1 trở lại bàn làm lại. Cả hai đều không công bằng. Số 7 có ba kết quả tình cờ rơi gần nhau, còn số 1 thì không.

## Độ phân tán của một độ phân tán {#sec:sca-scatter-of-s}

Một độ lệch chuẩn tính từ vài số đọc là một kết quả có độ không đảm bảo của riêng nó. Lớn bao nhiêu? Với thanh kim loại, ta không biết câu trả lời thật, nên hãy lấy một hình chuông đã biết độ lệch chuẩn thật. Gọi nó là $\sigma$. @fig:sca-s-from-three rút mẫu từ hình chuông ấy, 30 mẫu ba số đọc và 30 mẫu ba mươi số đọc, rồi đánh dấu $s$ của từng mẫu.

::: figure fig:sca-s-from-three {fig=f3-03-s-from-three width=1 interactive=spread-of-s}
Ba mươi giá trị của $s$, mỗi giá trị từ ba số đọc (trái) và mỗi giá trị từ ba mươi số đọc (phải). Mọi số đọc đến từ một đường cong hình chuông, có độ lệch chuẩn thật $\sigma$ là đường kẻ. Các số đọc là số mô phỏng, với điểm khởi đầu cố định của dãy số ngẫu nhiên.
:::

Ở bên trái, các giá trị nằm khắp nơi, từ gần không đến hơn hai lần $\sigma$. Và chúng không trải đều quanh đường kẻ: 20 trong 30 giá trị nằm bên dưới. Đó không phải là tình cờ. Với hình chuông, có thể tính ra các tỉ phần. Khi có ba số đọc, 63 trong 100 mẫu cho $s$ nhỏ hơn $\sigma$, và 22 trong 100 mẫu cho chưa đến một nửa của nó. Vậy một mẫu nhỏ thường nịnh ta nhiều hơn là không.

Khi có nhiều số đọc hơn thì khá lên thế nào? Ta đã có sẵn công cụ. Bình phương $s^2$ là một trung bình, trung bình của các khoảng cách bình phương, và ta biết một trung bình phân tán ra sao.

::: derivation der:sca-s-of-s (Độ không đảm bảo của $s$) {lean="none: một phép gần đúng, cho độ phân tán có hình dáng gần như hình chuông"}
Gọi $e$ là khoảng cách từ một số đọc đến trung bình thật. Trung bình của $e^2$ là $\sigma^2$.

1. Một $e^2$ đơn lẻ thường nằm cách $\sigma^2$ bao xa? Bình phương của khoảng cách này có trung bình là trung bình của $(e^2 - \sigma^2)^2$. Hãy nhân ra rồi lấy trung bình. Kết quả là trung bình của $e^4$, trừ đi $\sigma^4$.
2. Những đồng xu của @sec:where-the-bell-comes-from cho ta biết trung bình của $e^4$. Cho mỗi mặt ngửa đẩy $+1$ và mỗi mặt sấp đẩy $-1$. Với mười đồng xu thì $\sigma^2$ là 10, và 1024 cách cho 280 làm trung bình của $e^4$. Đó là $2{,}8\,\sigma^4$. Càng nhiều đồng xu, hệ số càng tiến đến 3, và đó là giá trị của nó cho hình chuông.
3. Vậy bình phương trung bình là $3\sigma^4 - \sigma^4 = 2\sigma^4$. Một $e^2$ phân tán $\sqrt{2}\,\sigma^2$.
4. Trong $s^2$ có $N - 1$ khoảng cách tự do. Theo @eq:sca-mean-of-many, trung bình của chúng phân tán $\sqrt{2}\,\sigma^2/\sqrt{N-1}$, tức $\sqrt{2/(N-1)}$ của $\sigma^2$.
5. Ta muốn $s$ chứ không phải $s^2$. Nếu $s$ dư 1 phần trăm thì $s^2$ dư 2 phần trăm. Vậy độ không đảm bảo tương đối của $s$ bằng một nửa của $s^2$:
$$ \frac{u(s)}{s} \approx \frac{1}{\sqrt{2(N-1)}}. $$ {#eq:sca-s-of-s}
:::

Bước 5 chỉ tốt cho những thay đổi nhỏ, nên với hai hoặc ba số đọc, kết quả là một quy tắc áng chừng. Bản hướng dẫn về độ không đảm bảo đo có một bảng các giá trị chính xác cho hình chuông [@jcgm2008, Table E.1]. Các chấm trong @fig:sca-s-gets-better là những giá trị ấy, còn đường cong là công thức của ta. Ngay cả với ba số đọc, hai cái cũng gần nhau.

::: figure fig:sca-s-gets-better {fig=f3-03-s-gets-better width=0.8}
$s$ không chắc đến đâu, tính theo phần của chính $s$. Đường cong là @eq:sca-s-of-s. Các chấm là giá trị chính xác cho hình chuông, lấy từ bản hướng dẫn về độ không đảm bảo đo [@jcgm2008, Table E.1]. Trục $N$ là trục logarit.
:::

::: example ex:sca-s-of-s ($s$ này có đáng giá gì không?)
Một $s$ tính từ 3, 5, 10 và 50 số đọc có độ không đảm bảo bao nhiêu?

Thay vào @eq:sca-s-of-s:
$$ \frac{1}{\sqrt{2 \times 2}} = \qty{0.50}{}, \qquad \frac{1}{\sqrt{2 \times 4}} = \qty{0.35}{}, \qquad \frac{1}{\sqrt{2 \times 9}} = \qty{0.24}{}, \qquad \frac{1}{\sqrt{2 \times 49}} = \qty{0.10}{}. $$
Từ ba số đọc, độ không đảm bảo của $s$ bằng một nửa của nó. Ngay cả năm mươi số đọc vẫn còn để lại một phần mười.
:::

::: simulation sim:sca-spread-of-s (Một nghìn nhà hoá học vội vã) {sim=spread-of-s}
Chương trình rút mẫu cho bạn, bao nhiêu cũng được, và đặt tỉ phần nó tìm thấy cạnh tỉ phần chính xác. Nếu bạn không thay đổi gì, một nghìn nhà hoá học đọc ba lần mỗi người.

- Cho mỗi nhà hoá học đọc năm lần với `-n 5`, rồi mười lần với `-n 10`. Trong 100 người, còn bao nhiêu người tìm thấy chưa đến một nửa $\sigma$? Hãy đoán trước khi chạy.
- Tỉ phần nằm dưới $\sigma$ là 63 trên 100. Hãy thử `-n 100`. Lời nịnh có bao giờ dứt không?
- Dòng cuối so @eq:sca-s-of-s với giá trị chính xác cho hình chuông. Với $N$ nào thì quy tắc áng chừng tốt đến một phần trăm?
:::

Từ đây rút ra ngay hai điều. Điều thứ nhất là về các chữ số. Với 100 kết quả, bảng tính cho $s = 0{,}003036$ phần trăm. Với $N = 100$, công thức nói rằng con số này có độ không đảm bảo 7 phần trăm, tức 0,0002. Vậy hãy viết 0,0030 rồi dừng. Một hoặc hai chữ số là đủ cho một độ lệch chuẩn, và phần lớn các lần, chữ số thứ hai đã không còn chắc.

Điều thứ hai giải quyết một phép so sánh ở mục trước. Các trung bình của nhóm bốn trong @fig:sca-means-of-four phân tán 0,0013 phần trăm, còn định luật nói trước 0,0015. Ta có 25 trung bình, nên con số 0,0013 có độ không đảm bảo $1/\sqrt{48}$, khoảng 14 phần trăm. Chỗ chênh không lớn hơn thế.

## Hai số đọc trùng nhau {#sec:sca-two-that-agree}

Mẫu nhỏ nhất mà vẫn có $s$ thì có mấy số đọc? Hai. Nhiều phòng thí nghiệm đo theo cặp, và một cặp trùng nhau cho cảm giác yên tâm. "Cả hai đều cho 0,066 phần trăm, vậy độ phân tán bằng không."

Thanh kim loại có thể thử cảm giác này. Mỗi điểm trong 50 điểm của nó đã phân tích hai lần, và @fig:sca-pairs-that-agree đếm xem hai kết quả cách nhau bao xa. Ở bốn trong 50 điểm, hai kết quả giống nhau đến chữ số cuối, và $s$ là 0,000. Không ai lại nói rằng phương pháp hoàn hảo ở bốn điểm này và kém ở 46 điểm kia. Các kết quả đi từng bước 0,001 phần trăm và phân tán ba bước. Khi đó cứ khoảng mười một lần thì tình cờ có một lần hai kết quả rơi vào cùng một bước (@fig:sca-same-step).

::: figure fig:sca-pairs-that-agree {fig=f3-03-pairs-that-agree width=0.85}
Khoảng cách giữa hai kết quả của một điểm, cho 50 điểm của thanh kim loại. Bốn cặp trùng nhau là đầu bên trái của một đống rộng. Số liệu: [@youden1984, Table 6].
:::

::: figure fig:sca-same-step {fig=f3-03-same-step width=0.8}
Mọi cặp mà hai kết quả của thanh kim loại có thể tạo ra. Ô càng sẫm thì cặp ấy càng hay xuất hiện. Các ô có khung là những cặp trùng nhau. Tính từ hình chuông có trung bình và $s$ của 100 kết quả.
:::

Vậy hai số đọc bằng nhau không nói rằng phương pháp không phân tán. Chúng nói rằng bạn có hai số đọc.

## Mượn của quá khứ {#sec:sca-borrow}

Nếu bạn chỉ có thời gian cho ba số đọc thì làm được gì? Bạn có thể dùng số đọc của những ngày khác.

Hãy nhìn lại 50 cặp. Một cặp nói rất ít về độ phân tán, nhưng có đến 50 cặp, và mỗi cặp mang lại một khoảng cách tự do. Lấy trung bình các bình phương $s^2$ của chúng, rồi rút căn. Kết quả là 0,0030 phần trăm, như trước. Nó dựa trên 50 khoảng cách tự do, nên ta biết nó đến một phần mười.

Hãy lấy trung bình của các bình phương, không phải của các độ lệch chuẩn. Trung bình thường của 50 giá trị $s$ là 0,0025 phần trăm, tức là quá nhỏ, vì mẫu nhỏ hay cho giá trị thiếu. Với $s^2$ thì không như vậy. Đó là lời hứa của $N - 1$ ở @sec:sca-one-less.

::: remark rem:sca-old-readings (Vài số đọc mới và nhiều số đọc cũ)
Hãy giữ những lần đo lặp lại của mỗi ngày trong một danh sách. Lấy $s$ từ cả danh sách, rồi chia cho căn bậc hai của số lần đọc hôm nay. Làm thế là đúng chừng nào phương pháp, dụng cụ và loại mẫu vẫn như cũ.
:::

Một cái cân trong phòng tắm, một buret hay một phương pháp đo magnesium dùng đến hàng trăm lần, và không cần ngày nào cũng tìm lại độ phân tán của nó từ đầu. Nếu không có danh sách nào thì ba số đọc là tất cả những gì bạn có, và cách trung thực là một khoảng rộng hơn. Rộng hơn bao nhiêu là câu hỏi của Chương 7.

::: check chk:how-well-do-you-know-s
1. Cần bao nhiêu số đọc để $s$ có độ không đảm bảo bằng một phần năm của nó?
2. Một học sinh báo cáo $s = 0{,}04387$ mL từ năm lần chuẩn độ. Nên viết con số ấy thế nào?
3. Hai phương pháp được thử, mỗi phương pháp ba số đọc. Phương pháp thứ nhất có $s = 0{,}02$ g, phương pháp thứ hai có $s = 0{,}04$ g. Phương pháp thứ nhất có phân tán ít hơn không?
4. Ba nhóm đo bằng cùng một cái cân, mỗi nhóm ba số đọc, và tìm thấy $s = 1$, 2 và 3 mg. Hãy tìm một $s$ cho cái cân.
:::

Cho đến giờ, bước nào trong chương này cũng có kèm một điều kiện nhỏ: không số đọc nào biết gì về số đọc khác. Lần nào ta cũng ghi nó ra rồi đi tiếp. Bây giờ ta lấy 2000 đồng xu và xem điều gì xảy ra khi không ai kiểm tra nó.
