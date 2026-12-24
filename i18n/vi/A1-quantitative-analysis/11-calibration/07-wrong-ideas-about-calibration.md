---
title: Ba ý nghĩ sai về hiệu chuẩn
source: content/A1-quantitative-analysis/11-calibration/07-wrong-ideas-about-calibration.md
source_hash: 6a47baf6
translator: agent:vi-2026-12
reviewed_by: ""
---

Tập F3 có bốn ý nghĩ sai về đường thẳng, và một trong số đó là: một $r^2$ đẹp thì làm nên một đường thẳng (F3, @mis:fit-good-r-means-line). Trong một phép phân tích, ý nghĩ này làm bạn mất những miligam, vì vậy bạn gặp lại nó ở đây, có kèm giá. Hai ý nghĩ kia nói về cái máy và về chuyện không có gì.

::: misconception mis:cal-r-is-a-mark (Con số ở cuối trang là điểm chấm cho đường thẳng)
Có người cho bạn xem một lần hiệu chuẩn có $r^2 = 0{,}996$ và nói: "Hơn 0,99, vậy là đường thẳng tốt." Bạn đòi xem gì?

Trong @fig:cal-error-r2 bạn thấy đường thẳng ấy. Ở giữa, các điểm nằm trên nó, và ở hai đầu chúng nằm dưới. Cốc có 5 mg/L được đọc ngược thành 5,16. Như thế là thừa 3 phần trăm, và có lẽ không ai phiền lòng. Cốc có 1 mg/L trở về thành 0,78, và như thế là thiếu 22 phần trăm. Ở cuối trang, cả hai cùng có một con số.

Điểm ở trường nói một điều gì đó tốt đến đâu. Con số này nói tín hiệu tăng lên nhiều hơn nó phân tán bao nhiêu, và một đường cong thì cũng tăng lên. Vậy hãy đòi xem các phần dư (@sec:cal-shape-and-cause), và hãy hỏi cốc thấp nhất trở về thành bao nhiêu.
:::

::: figure fig:cal-error-r2 {fig=a1-11-error-r2-is-a-mark width=1}
Một bộ điểm cong có $r^2 = 0{,}996$. Bên trái là đường thẳng. Bên phải, mỗi cốc được đọc ngược trên đường thẳng ở hình bên trái, và sai số được tính bằng phần trăm của lượng có trong cốc. Số liệu do chúng tôi dựng nên.
:::

::: misconception mis:cal-instrument-knows (Một cái máy tốt thì không cần hiệu chuẩn)
Một cái máy mới đắt bằng một chiếc ô tô, và màn hình của nó nói "4,60 mg/L". Nó tự cho ra miligam. Còn gì mà phải hiệu chuẩn nữa?

Bạn đã biết 77 sinh viên ở Valencia từ Chương 3 (@mis:std-no-standard). Họ học hoá học và kĩ thuật hoá học [@domenech2010]. Nhiều người coi cái máy như một cái hộp đen tự nó đã đúng. Hiệu chuẩn, lau rửa và những bộ phận cũ đi thì phần lớn không được nhắc đến. Các sinh viên còn chờ những đường thẳng giữa hai đại lượng, và những hình dạng khác thì thường bị bỏ quên.

Nhưng màn hình lấy những miligam ấy từ đâu ra? Có người đã cho các mẫu chuẩn vào cái máy này, và nó đã giữ lại độ dốc. Nó không giữ lại ngày tháng. Từ đó đến nay cái đèn đã già đi, và món súp của bạn không phải là thứ nước ở nhà máy. Một màn hình có chữ miligam thì giấu lần hiệu chuẩn đi, và vì vậy bạn phải đi tìm nó. Mỗi ngày, hãy cho máy một cái cốc mà bạn đã biết, trước khi nó được phép nói về một cái cốc mà bạn chưa biết (@sec:cal-order).
:::

::: misconception mis:cal-not-found-is-zero (Không tìm thấy nghĩa là không có gì ở đó)
Một bản báo cáo viết "chì: không tìm thấy". Người hàng xóm của bạn mừng rỡ: "Vậy là trong đó không có chút nào." Có đúng thế không?

Hãy hỏi xem họ đã tìm kĩ đến đâu. Một người tìm cây kim từ cửa sổ tàu hoả thì cũng chẳng tìm thấy cây nào. Mấy chữ "không tìm thấy" là nói về phương pháp, còn "không có chút nào" thì phải nói về nước. Giữa hai điều ấy là mọi thứ nằm dưới giới hạn phát hiện. Ở một nửa giới hạn, một phương pháp có hệ số ba tìm ra chất ấy trong 7 trên 100 lần đo, và trong 93 lần kia nó không nói gì.

Chúng tôi không tìm được nghiên cứu nào đếm xem có bao nhiêu người đọc một bản báo cáo theo kiểu này. Thuốc chữa là một con số. Không ai đọc "dưới 0,08 mg/L" thành số 0 được (@sec:cal-report).
:::

Cả ba có cùng một gốc rễ. Một con số trên màn hình trông như một tính chất của mẫu. Thật ra nó là câu trả lời của một phương pháp, và phương pháp thì có một đường thẳng, một ngày và một giới hạn.
