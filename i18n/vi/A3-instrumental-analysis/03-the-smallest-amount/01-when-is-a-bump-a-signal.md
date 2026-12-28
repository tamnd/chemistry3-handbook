---
title: Khi nào một chỗ nhô là tín hiệu?
source: content/A3-instrumental-analysis/03-the-smallest-amount/01-when-is-a-bump-a-signal.md
source_hash: 347d4fbc
translator: agent:vi-2026-12
reviewed_by: ""
---

## Hai mươi lần không có gì {#sec:det-twenty-nothing}

Ta dựng một cái máy mô hình và giữ nó suốt cả chương. Nó đếm ánh sáng, và nó được làm ra để tìm manganese (mangan) trong nước. Ta đưa cho nó hai mươi cốc nước tinh khiết. Nó nói thế này:

| Cốc | Số đơn vị |
| --- | --- |
| 1 đến 10 | 37,8; 40,4; 42,5; 36,9; 38,7; 38,5; 40,2; 40,3; 37,5; 40,5 |
| 11 đến 20 | 41,4; 43,7; 39,8; 42,3; 39,5; 37,4; 41,1; 37,2; 41,1; 41,0 |

Trong các cốc này không có chút manganese nào, vậy mà nhìn danh sách thì chẳng ai đoán ra. Số đọc không bao giờ bằng 0. Nó vào khoảng 40, vì đầu dò có dòng tối và thành cốc tán xạ một ít ánh sáng (@sec:noi-dark). Và hai lần đọc không cho cùng một số.

::: figure fig:det-twenty {fig=a3-03-twenty-blank-readings width=1}
Hai mươi mẫu trắng theo thứ tự lúc đọc. Chấm đặc là số cao nhất. Số liệu mô phỏng, với trung bình 40 đơn vị và độ lệch chuẩn 2.
:::

Hãy nhìn số cao nhất trong @fig:det-twenty. Nó là 43,7 đơn vị. Giả sử đó không phải là mẫu trắng, mà là nước từ vòi trong bếp. Bạn có nói "trong này có cái gì đó" không?

Câu trả lời thật thà là bạn không thể biết. Số đọc 43,7 có thể đến từ một vết manganese. Nó cũng có thể đến từ chỗ chẳng có gì cả, và bằng chứng đang ở ngay trước mắt bạn. Vì thế ta hỏi một câu khác, một câu có lời đáp: *cái không có gì hay trông giống thế này đến mức nào?*

## Ngọn đồi của cái không có gì {#sec:det-hill}

Muốn trả lời, bạn cần các mẫu trắng. Hãy đọc thật nhiều mẫu trắng rồi xếp chúng theo độ lớn. Chúng làm thành một ngọn đồi (@fig:det-hill). Chỗ giữa của nó là trung bình của các mẫu trắng, $\bar y_\mathrm{B}$. Bề rộng của nó là độ lệch chuẩn của chúng, $s_\mathrm{B}$. Trong mô hình của ta, hai số ấy là 40 và 2.

::: figure fig:det-hill {fig=a3-03-blank-as-a-hill width=1}
Hai nghìn mẫu trắng của mô hình, xếp theo độ lớn, và đường cong hình chuông khớp với chúng. Các vạch đứng ở một, hai và ba độ lệch chuẩn phía trên trung bình.
:::

Ngọn đồi là lời đáp trọn vẹn cho câu hỏi cái không có gì trông ra sao. Nó nói rằng cái không có gì thường trông như 39 hay 41. Đôi khi nó trông như 44. Khoảng 740 lần đọc thì có một lần nó trông như 46 hoặc hơn.

Bạn cũng thấy điều ngọn đồi *không* nói. Nó không có mép. Không có con số nào mà cái không có gì chẳng bao giờ leo qua nổi. Ai chờ một bằng chứng rằng số đọc này không phải của mẫu trắng thì sẽ chờ mãi mãi.

## Bạn vạch một đường {#sec:det-draw-a-line}

Vậy là phải có người quyết định. Bạn chọn một độ cao và đặt ra một quy tắc: *số đọc nào ở phía trên vạch này thì gọi là tín hiệu.* Quy tắc là của bạn. Còn ngọn đồi cho bạn biết quy tắc ấy phải trả giá bao nhiêu.

Hãy lấy cái vạch cắt đi 5 phần trăm phía trên của ngọn đồi. Với đường cong hình chuông, nó đứng cao hơn trung bình 1,645 độ lệch chuẩn:

::: law law:det-critical-level (Mức tới hạn) {evidence=lab:det-twenty-blanks lean="none: đây là quy tắc do con người chọn; hệ số là một con số lấy từ đường cong hình chuông"}
Cho số đọc của các mẫu trắng có trung bình $\bar y_\mathrm{B}$ và độ lệch chuẩn $s_\mathrm{B}$ đã biết rõ, và cho chúng phân bố theo đường cong hình chuông. Một cái vạch ở
$$ y_\mathrm{C} = \bar y_\mathrm{B} + \qty{1.645}{}\,s_\mathrm{B} $$ {#eq:det-critical-level}
báo động giả với 5 phần trăm của mọi mẫu trắng.
:::

Độ cao này gọi là *mức tới hạn* (critical level). Trong mô hình của ta, nó là $40 + 1{,}645 \times 2 = 43{,}3$ đơn vị. Trong phần lớn chương này ta gọi nó là *cái vạch*.

Vì sao là 5 phần trăm mà không phải 1 hay 10? Trong tự nhiên không có lí do nào cả. Đó là một thói quen, và nhiều phòng thí nghiệm đã chọn nó. Muốn ít báo động giả hơn, bạn đặt vạch cao hơn (@fig:det-false-alarms). Ở ba độ lệch chuẩn, chỉ còn 0,135 phần trăm mẫu trắng vượt qua.

::: figure fig:det-false-alarms {fig=a3-03-line-and-false-alarms width=1}
Cùng một ngọn đồi với hai cái vạch. Phần gạch chéo của ngọn đồi nằm bên kia vạch và gây báo động giả: 5 phần trăm ở hình bên trái, 0,135 phần trăm ở hình bên phải, nơi nó nhỏ đến mức không nhìn thấy. Một mô hình.
:::

| Vạch cao hơn trung bình, tính bằng $s_\mathrm{B}$ | 1 | 1,645 | 2 | 2,326 | 3 |
| --- | --: | --: | --: | --: | --: |
| Báo động giả, phần trăm số mẫu trắng | 16 | 5 | 2,3 | 1 | 0,135 |

::: check chk:det-two-rules
Máy của ta có mẫu trắng trung bình 40 và độ phân tán 2. Bạn đọc một cốc nước và được 42,9.

1. Đây có phải là tín hiệu không?
2. Đồng nghiệp của bạn dùng hệ số 1 thay cho 1,645. Chị ấy nói gì về chính con số này?
:::

## Hỏi đủ nhiều lần {#sec:det-many-tests}

Năm phần trăm nghe chẳng nhiều. Giờ hãy quay lại câu hỏi ở đầu chương. Bạn đo hai mươi mẫu trắng theo quy tắc này. Khả năng có ít nhất một báo động giả là bao nhiêu?

::: example ex:det-one-false-alarm (Hai mươi cơ hội để sai)
Cái vạch để cho một mẫu trắng đi qua yên lặng với xác suất 0,95. Xác suất để *cả* hai mươi mẫu trắng đều đi qua yên lặng là bao nhiêu?

Các mẫu trắng không biết gì về nhau, nên các xác suất nhân với nhau:

$$ \qty{0.95}{} \times \qty{0.95}{} \times \dots \times \qty{0.95}{} = \qty{0.95}{}^{20} = \qty{0.36}{} . $$

Trong 100 ngày có 36 ngày không xảy ra chuyện gì. Trong những ngày còn lại, 64 trên 100, có ít nhất một báo động.

*Có hợp lí không?* Tính trung bình, $20 \times 0{,}05 = 1$ mẫu trắng trong hai mươi mẫu vượt vạch. Vậy có một báo động là điều nên nghĩ tới. Nếu hầu như chẳng bao giờ có thì mới lạ.
:::

Lời đáp là 64 phần trăm. Nếu bạn đã chọn 5 phần trăm thì nhiều người cũng chọn như bạn: đó là xác suất cho *một* mẫu trắng. Trong @fig:det-many-tests bạn thấy nó lớn lên ra sao. Sau 14 mẫu trắng, khả năng máy đã kêu oan ít nhất một lần cao hơn khả năng nó chưa kêu lần nào.

::: figure fig:det-many-tests {fig=a3-03-many-tests-many-alarms width=1}
Xác suất có ít nhất một báo động giả theo số mẫu sạch. Các điểm phía trên thuộc về cái vạch ở 1,645 độ lệch chuẩn, các điểm phía dưới thuộc về cái vạch ở 3.
:::

Hãy nhìn lại danh sách của ta. Một trong hai mươi mẫu trắng, mẫu có 43,7 đơn vị, nằm cao hơn 43,3. Nó chẳng có gì sai cả. Đúng là chúng tôi đã tìm một danh sách có chuyện này. Nhưng cứ ba danh sách như thế thì gần hai danh sách có chuyện này.

Đây không phải chuyện nhỏ. Một cái máy hiện đại không tìm một nguyên tố. Nó tìm bốn mươi nguyên tố trong cùng một giọt, và với mỗi nguyên tố lại có người vạch một đường ở 5 phần trăm. Khi ấy, ngay cả thứ nước tinh khiết nhất thế giới cũng cho một bản báo cáo có khoảng hai "phát hiện". Chuyện cũng vậy khi có người đọc một bản ghi dài và nhặt ra từng chỗ nhô. *Ai hỏi nhiều câu thì cần một cái vạch cao hơn.*

Với một báo động lẻ loi, bạn làm gì? Bạn không gọi cho nhà báo. Bạn đo lại. Nếu báo động ấy là ngẫu nhiên, thì lần đọc thứ hai của chính cốc ấy chỉ vượt vạch một lần trong hai mươi. Hai báo động liên tiếp từ một mẫu trắng xảy ra với xác suất $0{,}05 \times 0{,}05 = 0{,}0025$, tức là một lần trong 400.

::: check chk:det-four-records
Bốn bản ghi của cùng một máy nằm trong @fig:det-check-line. Cái vạch ở 1,645 độ lệch chuẩn phía trên mẫu trắng.

1. Với những bản ghi nào bạn sẽ nói trong nước có cái gì đó?
2. Với bản ghi nào bạn sẽ đo lại?
:::

::: figure fig:det-check-line {fig=a3-03-check-over-the-line width=1}
Dùng cho @chk:det-four-records. Tám số đọc cho mỗi mẫu trong bốn mẫu. Đường nét đứt là trung bình của các mẫu trắng, đường liền là mức tới hạn. Một mô hình.
:::

Bản ghi D có một bài học cho mục sau. Trong nước *có* cái gì đó. Vậy mà năm trong tám số đọc của nó, nếu xét từng số một, sẽ bị gọi là "không có gì".
