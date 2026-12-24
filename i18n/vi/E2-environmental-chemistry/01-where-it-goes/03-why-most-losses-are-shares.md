---
title: Vì sao mất bao nhiêu thường tuỳ vào có bao nhiêu
source: content/E2-environmental-chemistry/01-where-it-goes/03-why-most-losses-are-shares.md
source_hash: 25afe64e
translator: agent:vi-2026-12
reviewed_by: ""
---

## Một cánh cửa như nhau cho tất cả {#sec:wdg-same-door}

Không phải kiểu mất đi nào cũng tự dẫn đến trạng thái dừng. Hãy tưởng tượng một người thủ kho mỗi ngày lấy ra 10 g, bất kể trong kho có bao nhiêu. Nếu mỗi ngày vào 11 g thì kho lớn lên mãi. Nếu vào 9 g thì kho cạn. Chỉ khi vào đúng 10 g thì kho mới giữ nguyên, mà ở đó cũng chẳng có gì giữ nó lại.

Thiên nhiên phần lớn không làm việc như người thủ kho ấy. Hãy nhìn @fig:wdg-same-door. Một chiếc hộp có 100 phân tử, và trong một phút có 10 phân tử tìm thấy cửa. Một chiếc hộp khác, cùng cỡ, có 50 phân tử. Lần này có bao nhiêu phân tử tìm thấy cửa? Mỗi phân tử vẫn chuyển động như trước. Phân tử không biết có bao nhiêu phân tử khác. Vậy mỗi phân tử có cùng cơ may như trước, một phần mười, và 5 phân tử đi ra.

::: figure fig:wdg-same-door {fig=e2-01-the-same-door width=1}
Hai chiếc hộp có cửa như nhau. Trong một phút, ở bên trái một phần mười của 100 phân tử đi ra, ở bên phải một phần mười của 50. Số phân tử thì khác, còn tỉ lệ thì như nhau. Hình vẽ.
:::

Cái đi ra là một *tỉ lệ cố định* của lượng chứa. Bạn đã gặp điều này dưới tên phản ứng bậc nhất ở Tập P2 (@sec:fas-first-order), và có thể bạn đã gặp ở Tập E1, khi thuốc rời khỏi máu (@sec:pil-share). Tỉ lệ đi ra trong một đơn vị thời gian là [[rate-constant>|hằng số tốc độ]] $k$, và

$$ \text{lượng mất đi} = k\,m. $$ {#eq:wdg-loss}

Ở đây $k$ là một phần mười mỗi phút. Nó gắn với thời gian lưu thế nào? Thời gian lưu là lượng chứa chia cho lượng mất đi, $\tau = m/(km)$, và lượng chứa giản ước mất:

$$ \tau = \frac{1}{k}. $$ {#eq:wdg-tau-k}

Mỗi phút một phần mười đi ra, nên một phân tử ở lại mười phút. Hãy để ý cái gì đã biến mất: $m$. Nếu lượng mất đi là một tỉ lệ cố định thì thời gian lưu không phụ thuộc vào việc trong hộp có bao nhiêu. Thời gian lưu thuộc về chất và về hộp, chứ không thuộc về lượng.

Vì thế mà ta có thể ghi nó vào một cái bảng.

## Chỗ hai đường cắt nhau {#sec:wdg-crossing}

Hãy vẽ lượng mất đi theo lượng chứa. Nếu mất theo tỉ lệ cố định, bạn được một đường thẳng đi qua gốc, và $k$ càng lớn thì đường càng dốc. Bây giờ hãy vẽ nguồn vào cùng hình ấy. Nguồn không quan tâm hộp đầy đến đâu, nên là một đường nằm ngang. Hai đường cắt nhau một lần (@fig:wdg-loss-share).

::: figure fig:wdg-loss-share {fig=e2-01-loss-is-a-share width=1}
Lượng mất đi, một đường thẳng qua gốc, và nguồn, một đường nằm ngang. Chỗ chúng cắt nhau là chỗ ra bằng vào. Các tỉ lệ là của một chất khí có thời gian lưu mười năm và nguồn 50 đơn vị mỗi năm. Các con số là tự nghĩ ra, và cả hai đường đều được tính.
:::

Ở xa điểm này thì hộp làm gì?

- *Bên trái chỗ cắt*, hộp vơi quá. Nguồn nằm trên lượng mất đi, nên lượng chứa tăng và đi sang phải.
- *Bên phải chỗ cắt*, hộp đầy quá. Lượng mất đi nằm trên nguồn, nên lượng chứa giảm và đi sang trái.

Từ cả hai phía đều về cùng một chỗ, và chẳng ai lái cả (@fig:wdg-too-full). Vì thế mà mực nước trong bồn tự tìm được độ cao của mình, và không khí chưa bao giờ cạn nước. Lượng chứa ở chỗ cắt là $m_\infty = S\tau$. Dấu nhỏ $\infty$ nghĩa là "sau một thời gian dài".

::: figure fig:wdg-too-full {fig=e2-01-too-full-too-empty width=1}
Ba chiếc hộp có cùng một nguồn. Trái: vơi quá, vào nhiều hơn ra. Giữa: vào bằng ra. Phải: đầy quá, ra nhiều hơn vào. Bề rộng của mũi tên là dòng của nó. Hình vẽ.
:::

::: check chk:wdg-crossing
Dùng @fig:wdg-check-crossing.

1. Nguồn tăng từ đường 1 lên đường 2. Chỗ cắt dời đi bao xa, tính theo đơn vị của lượng chứa?
2. Nguồn vẫn ở đường 1, nhưng bây giờ chất ấy rời hộp nhanh gấp đôi. Hãy vẽ đường mới của lượng mất đi. Đường ấy cắt ở đâu?
3. Thay đổi nào trong hai thay đổi ấy làm thời gian lưu khác đi?
:::

::: figure fig:wdg-check-crossing {fig=e2-01-check-crossing width=1}
Dùng cho @chk:wdg-crossing. Đường thẳng qua gốc là lượng mất đi. Hai đường nằm ngang là hai nguồn. Các con số là tự nghĩ ra.
:::

## Khi không mất theo tỉ lệ cố định {#sec:wdg-not-a-share}

Quy tắc này có giới hạn, và những giới hạn ấy quan trọng.

*Cửa bị chật.* Một lối thoát chỉ có chừng ấy chỗ. Hãy nghĩ đến các enzyme của Tập P2, hay đến một lỗ thoát đã chảy hết mức. Khi đó thêm chất vào không làm lượng mất đi lớn hơn, và rốt cuộc lại giống việc của người thủ kho. Một con sông nhận quá nhiều chất thải cho thấy điều đó. Những sinh vật nhỏ trong sông cần oxygen, và khi oxygen bị dùng hết thì lượng mất đi chậm lại chứ không nhanh lên. Chương 8 nói về chuyện này.

*Chất ấy dùng hết chính lối thoát của mình.* Methane rời không khí vì gặp [[radical>|gốc tự do]] OH, một phân tử nước đã mất một nguyên tử hydrogen và phản ứng với gần như mọi thứ. (Chương 3 kể câu chuyện của gốc này.) Mỗi phân tử methane phản ứng thì mang theo một OH. Nhiều methane hơn thì còn ít OH hơn cho phần còn lại, và khi đó mỗi phân tử methane sống lâu hơn một chút. Vì vậy với methane, $k$ không phải là hằng số. Một tấn methane thêm vào phai đi với khoảng 12 năm chứ không phải 9 năm [@saunois2025]. Trong chương này ta bỏ qua điều ấy, và ta nói rõ là đã bỏ qua. Lí do nằm ở Tập E5.

*Có gì đó làm cánh cửa thay đổi.* Năm nhiều mưa thì không khí được rửa nhanh hơn. Năm lạnh thì ít nước bốc lên từ biển hơn. Mô hình hộp lấy trung bình của tất cả những điều ấy.

Trong phần lớn các trường hợp của tập này, "một tỉ lệ cố định đi ra" là câu trả lời đầu tiên khá tốt. Hãy biến nó thành câu hỏi đầu tiên của bạn nữa: nếu trong hộp có gấp đôi số phân tử, thì một phân tử có còn cùng cơ may đi ra như trước không?
