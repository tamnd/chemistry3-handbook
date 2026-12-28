---
title: Những ý nghĩ sai về nhiễu
source: content/A3-instrumental-analysis/02-noise/07-wrong-ideas-about-noise.md
source_hash: e7465349
translator: agent:vi-2026-12
reviewed_by: ""
---

## Ba ý nghĩ sai {#sec:noi-wrong-ideas}

Sinh viên nghĩ gì về một trung bình? Người ta đã nghiên cứu điều này. Trong một nghiên cứu về sinh viên vật lí năm thứ nhất, sau một khoá thực hành, phần lớn đã thu thập và xử lí số liệu tốt hơn, nhưng chỉ khoảng 20 phần trăm tỏ ra hiểu rằng cần so sánh hai bộ số liệu với nhau [@volkwyn2008]. Một nghiên cứu khác mô tả hai cách nghĩ. Với một số sinh viên, mỗi số đọc là một điểm riêng, và một trong các điểm ấy là điểm đúng. Với những sinh viên khác, các số đọc là một tập hợp, và chỉ cả tập hợp mới nói lên điều gì [@buffler2001]. Chúng tôi đã đọc phần tóm tắt của hai bài báo, không đọc toàn bài. Với ý nghĩ sai thứ hai và thứ ba dưới đây, chúng tôi không có nghiên cứu nào. Việc có người nghĩ như thế là phỏng đoán của người viết.

::: misconception mis:noi-more-is-truer (Càng đo lặp nhiều, kết quả càng đúng)

Một nghìn số đọc chắc phải tốt hơn mười. Với *độ phân tán* thì đúng thế. Nhưng trung bình của một nghìn số đọc đi đến chỗ mà cái máy trỏ vào, và chưa ai nói rằng chỗ ấy là chỗ đúng. Nếu mẫu trắng bị bẩn thì cả nghìn số đọc đều mang vết bẩn ấy (@fig:noi-steady-and-wrong). Trung bình trở nên vững, và trông rất đáng tin. Nó là một con số sai có nhiều chữ số đẹp.

*Một câu tốt hơn:* đo lặp loại đi thứ thay đổi từ số đọc này sang số đọc khác, và giữ lại thứ không thay đổi (@sec:noi-neighbours). Khi máy bị trôi, đo lặp còn làm kết quả tệ hơn (@sec:noi-when-to-stop).

:::

::: figure fig:noi-steady-and-wrong {fig=a3-02-misconception-always-repeat width=1}

Trung bình của mọi số đọc cho đến lúc ấy, tới số đọc thứ một nghìn. Nó ổn định dần, và nó ổn định ở sai chỗ. Số liệu mô phỏng, với giá trị thật là 50 và một mẫu trắng thấp hơn mức đúng 2 đơn vị.

:::

::: misconception mis:noi-bad-instrument (Có nhiễu nghĩa là máy tồi)

Người ta tưởng một cái máy tốt phải cho một đường không có lông tơ. Nhưng mưa cũng rơi trên mái của một đầu dò hoàn hảo. Một màn hình *không bao giờ* run mới là điều bạn phải hỏi. Có thể một chương trình đã làm trơn nó, hoặc các chữ số cuối đã bị cắt đi, hoặc máy chỉ có ít bậc cho các con số của nó.

*Một câu hỏi tốt hơn:* nhiễu lớn đến đâu khi đặt cạnh căn bậc hai của số đếm? Nếu nó gần bằng căn bậc hai thì đó là nhiễu của chính việc đếm. Khi đó chỉ có đếm nhiều hơn mới có ích: thêm ánh sáng, thêm thời gian, hoặc một đầu dò bỏ sót ít photon hơn (@sec:noi-root).

:::

::: misconception mis:noi-smooth-is-sure (Đường trơn là đường chắc chắn)

Con mắt tin vào một đường cong êm ả. Nhưng một bộ lọc không thêm photon nào. Nó lấy nhiễu đi, và lấy theo một phần của mỗi pic hẹp. Rồi sau khi lọc, bạn không còn thấy được là đã có bao nhiêu nhiễu.

*Một thói quen tốt hơn:* nhìn bản ghi gốc trước, và với mỗi đường trơn hãy hỏi cửa sổ của nó rộng bao nhiêu (@sec:noi-smooth, @sec:noi-no-new-light).

:::
