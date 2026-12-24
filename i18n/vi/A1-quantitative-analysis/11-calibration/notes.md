---
title: Ghi chú
source: content/A1-quantitative-analysis/11-calibration/notes.md
source_hash: bbd56049
translator: agent:vi-2026-12
reviewed_by: ""
---

::: note {for=history}
**Hai mẹo cũ.** Phương pháp thêm chuẩn được kể lần đầu trong một cuốn sách năm 1937. Tác giả của nó, Hans Hohn, là một nhà hoá học làm việc với quặng, và ông dùng phương pháp này với điện cực giọt thuỷ ngân. Trong tiếng Đức nó được gọi là *Eichzusatz*, "lượng thêm để hiệu chuẩn" [@wikipediastandardaddition2026]. Người bạn chạy cùng thì cũ hơn. Louis Georges Gouy nghiên cứu ánh sáng của các ngọn lửa, và việc ông làm năm 1877 thường được gọi là chất nội chuẩn đầu tiên [@wikipediainternalstandard2026]. Một ngọn lửa thì chập chờn, nên không lạ gì khi ý tưởng đến từ đó. Chúng tôi đọc điều này trong một bách khoa thư và không mở các bài báo cũ ra.
:::

## Ngày nay người ta dùng ở đâu

Mỗi loại thuốc được làm ra theo những quy tắc về các phương pháp của nó. Bản hướng dẫn của cơ quan quản lí ở Hoa Kỳ đòi ít nhất năm nồng độ, đòi nhìn vào phần còn lại sau khi bỏ đường thẳng ra, và đòi một giới hạn phát hiện có kèm lí do [@fdaq2r22024]. Khi bạn đọc "không tìm thấy" trên một giấy chứng nhận, thì đã có ai đó quyết định một vạch nằm trên một mẫu trắng.

Các phòng thí nghiệm tìm kim loại trong máu, rượu vang và sông dùng cả ba công cụ của chương này cùng một lúc. Mỗi mẫu nhận một chất nội chuẩn, một cốc từ dung dịch gốc thứ hai đứng ở giữa hàng, và một lần thêm đã biết thử mỗi loại mẫu mới. Các máy ấy có trong Tập A3.

## Các con số từ đâu mà có

Chất màu vàng, các món súp, rượu vang và những mẫu khác của chương này do chúng tôi đặt ra. Chúng tôi chọn độ dốc 0,050 L/mg và độ phân tán 0,0012, vì chúng dễ tính và có cỡ của một cái máy đơn giản. Bốn bộ có cùng một $r^2$ và hai đường thẳng ở đầu chương được làm ra cho cuốn sách này. Cảm biến lực thì có thật, và bốn mươi điểm cùng hai đường khớp của nó lấy từ sổ tay của viện ở Hoa Kỳ [@nistloadcell2012]. Trang của viện không nói tải được cho theo đơn vị nào, nên chúng tôi viết "đơn vị".

Chúng tôi tính mọi đường thẳng, mọi thanh và mọi xác suất bằng một chương trình nhỏ, và tính lại bằng tay kết quả của các ví dụ có lời giải. Chưa có người nào làm hai bài thực hành ở nhà.

Hệ số ba là một thói quen chứ không phải một định luật của tự nhiên. Chúng tôi đã nói rằng một cốc trống gây ra báo động giả một lần trong 740 lần. Điều này đúng nếu các số chỉ theo đường cong hình chuông và nếu bạn biết rõ bề rộng $s_0$. Với một bề rộng chỉ lấy từ mười mẫu trắng thì báo động giả đến thường xuyên hơn.

## Chương này dẫn đến đâu

- Chương 12 hiệu chuẩn một điện cực. Đường thẳng của nó đi theo logarit của nồng độ, và phương pháp thêm chuẩn của chương này dùng được ở đó với một bước nữa.
- Chương 13 đặt thanh của một giá trị đọc ngược vào một danh sách cùng với mọi nguồn sai số khác.
- Chương 14 theo dõi một cái máy qua nhiều tuần và hỏi khi nào một sự trôi là thật.
- Tập A3 có những cái máy cân các phân tử. Ở đó ảnh hưởng của nền mẫu là nỗi lo lớn nhất, và người bạn có những nguyên tử nặng hơn là thuốc chữa.
- Tập F8 hiệu chuẩn với hàng trăm màu cùng một lúc.

## Những cuốn sách khác

Sách giáo khoa miễn phí của David Harvey có một mục về mẫu chuẩn, phương pháp thêm chuẩn và chất nội chuẩn, và một mục về giới hạn phát hiện [@harveystd2026; @harveylimit2026]. Với những lần thêm có thể tích khác nhau, sách ấy đi xa hơn chúng tôi. Sổ tay của viện ở Hoa Kỳ cho thấy toàn bộ công việc trên cảm biến lực của Pontius cùng các hình vẽ, và bạn có thể tải số liệu về rồi tự làm [@nistloadcell2012].

## Cùng trao đổi

1. Một phòng thí nghiệm báo "dưới 0,08" cho một người đang sợ nước nhà mình. Bạn giải thích điều đó cho người ấy thế nào trong hai câu?
2. Hai giáo viên chấm cùng những bài kiểm tra, và một người lúc nào cũng nghiêm hơn 5 phần trăm. Đó là dời, nghiêng hay phân tán? Bạn tìm ra bằng cách nào?
3. Có người nói: "Tôi đã bỏ điểm xấu đi, và bây giờ đường thẳng hoàn hảo." Bạn hỏi gì?

Và một điều để đem khoe ở bàn, chỉ cần giấy. Hãy đặt @fig:cal-opening trước mặt một người, và che những chữ dưới hình lại. Hỏi xem người ấy sẽ mua đường nào. Rồi mở @fig:cal-look-here ra.
