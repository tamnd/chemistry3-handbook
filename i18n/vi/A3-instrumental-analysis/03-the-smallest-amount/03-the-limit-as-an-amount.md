---
title: Giới hạn viết thành lượng chất
source: content/A3-instrumental-analysis/03-the-smallest-amount/03-the-limit-as-an-amount.md
source_hash: 2296ec1b
translator: agent:vi-2026-12
reviewed_by: ""
---

## Từ số đơn vị sang micrôgam {#sec:det-counts-to-amounts}

Không ai uống các đơn vị của máy. Gia đình cầm bản báo cáo muốn biết trong một lít có thể có bao nhiêu manganese. Vì vậy tín hiệu của @law:det-limit phải trở thành một lượng chất.

Bạn có sẵn công cụ. Đó là đường chuẩn, và độ dốc $b_1$ của nó cho biết một µg/L đáng giá bao nhiêu đơn vị. Hãy đi từ mẫu trắng lên một đoạn $3{,}29\,s_\mathrm{B}$, đi ngang sang đường chuẩn, rồi đi xuống trục (@fig:det-from-signal):

$$ x_\mathrm{LOD} = \frac{\qty{3.29}{}\,s_\mathrm{B}}{b_1} . $$ {#eq:det-lod}

Chỉ số viết tắt *limit of detection*, tức là giới hạn phát hiện trong tiếng Anh. Với mô hình của ta, nó là $3{,}29 \times 2/4 = 1{,}6$ µg/L.

::: figure fig:det-from-signal {fig=a3-03-from-signal-to-amount width=1 interactive=limit-machine}
Từ một độ cao đến một lượng chất. Dải xám là độ phân tán của mẫu trắng, mỗi bên một độ lệch chuẩn. Mũi tên phía dưới bắt đầu ở mức tới hạn, mũi tên phía trên bắt đầu ở tín hiệu hiếm khi bị bỏ sót. Trên bản web, bạn chọn độ phân tán và độ dốc. Một mô hình.
:::

Hãy đọc công thức thành một câu: *giới hạn là nhiễu, đếm bằng micrôgam.* Cái cho bạn thấy chất cần đo nằm ở mẫu số, cái che nó đi nằm ở tử số, và chỉ tỉ số của chúng là quan trọng.

Vậy một đường chuẩn dốc cũng có ích như một mẫu trắng yên (@fig:det-steep). Một cái máy có độ dốc gấp đôi và cùng độ phân tán thì có giới hạn bằng một nửa. Nhưng nếu ai đó chỉ chỉnh cho màn hình hiện 400 thay vì 40, thì độ dốc và độ phân tán cùng tăng mười lần, và chẳng được lợi gì.

::: figure fig:det-steep {fig=a3-03-steep-or-flat width=1}
Một độ phân tán, hai độ dốc. Đường dốc đi xuống trục ở 1,6 µg/L, đường thoải ở 3,3 µg/L. Một mô hình.
:::

::: check chk:det-read-the-limit
Hãy nhìn mẫu trắng và đường thẳng trong @fig:det-check-limit.

1. Độ phân tán của mẫu trắng là bao nhiêu?
2. Giới hạn phát hiện là bao nhiêu?
:::

::: figure fig:det-check-limit {fig=a3-03-check-find-the-limit width=0.9}
Dùng cho @chk:det-read-the-limit. Một đường chuẩn, và dải một độ lệch chuẩn quanh mẫu trắng. Một mô hình.
:::

## Bạn không biết độ phân tán {#sec:det-few-blanks}

Cho đến giờ ta đã ăn gian một chút. Ta *biết* độ phân tán là 2, vì ta đã dựng ra cái máy. Trong một phòng thí nghiệm thật thì không ai nói cho bạn. Bạn đọc vài mẫu trắng rồi tính $s_\mathrm{B}$ từ chúng, và chính con số này cũng phân tán (@der:sca-s-of-s).

Như thế có tệ không? Có, và tệ một cách khó chịu. Khi các mẫu trắng tình cờ nằm sát nhau thì $s_\mathrm{B}$ ra quá nhỏ. Khi ấy cái vạch quá thấp, và bạn nhận nhiều báo động hơn số bạn đã đặt.

Một người nấu bia đã từng giúp ta chuyện này. Đường cong của Student rộng hơn đường cong hình chuông, và càng ít số đọc thì nó càng rộng (@law:two-student). Hệ số 1,645 dành cho độ phân tán đã biết rõ. Khi có ít mẫu trắng, một hệ số lớn hơn vào thay chỗ nó. Hãy xem bảng của Student ở cột $P = 0{,}10$. Số $P$ này tính cả hai đầu của đường cong, còn ta chỉ dùng đầu trên với 5 phần trăm của nó. Với bảy mẫu trắng thì có sáu bậc tự do, và hệ số là 1,94.

Quy định của Hoa Kỳ cho việc xét nghiệm nước còn đòi hỏi nhiều hơn. Ở đó chỉ cho phép 1 phần trăm báo động giả, và bảng cho 3,143 với bảy lần đo lặp [@epamdl2026]. Trong bảng của F3, đó là cột $P = 0{,}02$.

::: figure fig:det-factor {fig=a3-03-factor-for-few-blanks width=1 interactive=add-more-blanks}
Hệ số của Student theo số mẫu trắng, với 5 phần trăm và với 1 phần trăm báo động giả. Các chấm đặc là những giá trị in trong quy định của Hoa Kỳ [@epamdl2026]. Trên bản web, bạn thấy một trăm giới hạn từ một trăm bộ mẫu trắng.
:::

::: example ex:det-seven-blanks (Bảy lần đo lặp)
Một phòng thí nghiệm đo bảy lần một thứ nước có một lượng manganese nhỏ đã biết. Bảy kết quả phân tán với độ lệch chuẩn 0,8 µg/L. Một kết quả phải cao đến đâu để mẫu trắng chỉ cho kết quả như thế trong 1 trên 100 trường hợp?

Với bảy lần đo lặp và 99 phần trăm, hệ số là 3,143:

$$ \qty{3.143}{} \times \qty{0.8}{}\ \text{µg/L} = \qty{2.5}{}\ \text{µg/L} . $$

*Có hợp lí không?* Nếu độ phân tán đã biết rõ, hệ số cho 1 phần trăm là 2,33, và kết quả là 1,9 µg/L. Phòng thí nghiệm trả thêm 0,6 µg/L vì số lần đo lặp ít.
:::

Hãy dừng lại ở ví dụ này một lát, vì trong nó có một cái bẫy. Quy định gọi con số 2,5 µg/L này là *giới hạn phát hiện của phương pháp* (method detection limit). Nó định nghĩa đó là lượng đo được nhỏ nhất mà ta phân biệt được với mẫu trắng với độ tin cậy 99 phần trăm [@epamdl2026]. Đây là một câu nói về một *số đọc*. Theo lời của mục trước, nó là quan toà chứ không phải lời hứa. **Hai bản báo cáo có thể cùng viết "giới hạn phát hiện" mà nói về hai điều khác nhau.** Vì thế, bên cạnh mỗi giới hạn hãy viết rõ bạn đã có nó bằng cách nào.

## Giới hạn cũng có sai số {#sec:det-limit-error}

Còn một câu hỏi nữa. Phòng thí nghiệm có bảy lần đo lặp và viết 2,5 µg/L. Con số ấy tốt đến đâu? Không ai in một khối lượng mà thiếu độ không đảm bảo của nó. Giới hạn cũng là một con số đo được như mọi con số khác.

Ta hãy làm điều chẳng ai làm trong một phòng thí nghiệm thật: lặp lại tất cả một trăm lần. Một chương trình tạo ra một trăm bộ, mỗi bộ bảy mẫu trắng. Độ phân tán của máy lần nào cũng như nhau. Từ mỗi bộ, ta tính ra một giới hạn. Một trăm giới hạn ấy trải từ chưa đến một nửa cho đến hơn một lần rưỡi giới hạn thật.

Đường cong hình chuông cho ta các con số về chuyện này. Với bảy mẫu trắng, $s_\mathrm{B}$ mà bạn tìm được nằm, trong 95 trên 100 trường hợp, giữa 0,45 và 1,55 lần độ phân tán thật. Với hai mươi mẫu trắng, nó nằm giữa 0,68 và 1,31 lần, và với năm mươi mẫu thì giữa 0,80 và 1,20 lần.

Điều này dẫn đến hai việc.

- *Một giới hạn chỉ có một chữ số đáng tin, nhiều nhất là hai.* Ai viết "giới hạn phát hiện là 2,514 µg/L" thì chưa hiểu mình đã đo cái gì.
- *Hai giới hạn phải khác nhau nhiều thì chỗ khác nhau mới có ý nghĩa.* Quy định của Hoa Kỳ nói điều này bằng con số: nếu giới hạn mới nằm giữa 0,5 và 2,0 lần giới hạn cũ, và ít mẫu trắng cao hơn nó, thì phòng thí nghiệm được giữ nguyên giới hạn cũ [@epamdl2026].

Vậy đây là tin vui cho những buổi tối mùa đông của một phòng thí nghiệm. Mẫu trắng thì rẻ, và thêm mỗi mẫu trắng thì giới hạn lại chắc chắn hơn. Cũng quy định ấy yêu cầu dùng *mọi* mẫu trắng của hai năm gần nhất, nếu có thể. Phòng thí nghiệm nào cất mẫu trắng của mình vào ngăn kéo thì đang vứt đi điều tốt nhất mà nó biết về chính nó.

::: check chk:det-seller
Máy A có giới hạn phát hiện 2,1 µg/L, từ bảy mẫu trắng. Máy B có 1,6 µg/L, cũng từ bảy mẫu trắng. Người bán máy B nói máy của mình tốt hơn. Anh ấy có đúng không?
:::

Còn một món nợ nhỏ phải trả. Ta đã coi trung bình của các mẫu trắng là một con số không phân tán. Thật ra nó có phân tán: $s_\mathrm{B}/\sqrt{n}$ với $n$ mẫu trắng. Hiệu giữa một số đọc và trung bình này có độ phân tán $s_\mathrm{B}\sqrt{1 + 1/n}$ (@eq:sca-squares-add). Với bảy mẫu trắng, điều ấy nâng cái vạch lên 7 phần trăm, với hai mươi mẫu thì 2,5 phần trăm. Với một giới hạn chỉ biết đến một chữ số, bạn có thể bỏ qua. Nếu bạn chỉ có hai hay ba mẫu trắng thì không được bỏ qua.
