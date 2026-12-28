---
title: Ghi chú
source: content/O3-physical-organic-chemistry/13-dynamics-beyond-the-hill/notes.md
source_hash: b8473ab6
translator: agent:vi-2026-12
reviewed_by: ""
---

## Các con số của chúng tôi

Trong chương này có hai loại số, và chúng tôi đã cố giữ chúng tách nhau.

*Đo được.* Năng lượng của hai lần gặp, các ảnh chụp và phần khoảng mười phần trăm đến từ một bài báo của nhóm đã dựng cái máy [@mikosch2010]. Báo cáo đầu tiên là của năm 2008, và chúng tôi mới đọc bản tóm tắt của nó [@mikosch2008]. Năng lượng mà phản ứng giải phóng, 0,55 eV, đến từ một bài báo về sau của chính các nhóm ấy [@stei2016]. Các vòng tròn 640 và 1040 m/s và mép 450 m/s là do chúng tôi tự đọc trên các ảnh in.

*Các mô hình.* Hai tấm bản đồ là của chúng tôi, và mọi con số đếm viên bi cũng vậy. Bản đồ thứ nhất có dạng mà London, Eyring, Polanyi và Sato đã đưa ra cho ba nguyên tử xếp thành hàng, với các con số do chúng tôi chọn. Bản đồ thứ hai là một công thức của riêng chúng tôi: một ngọn đèo, một sườn dốc, và sau đó là một sống đồi cao dần. Chương trình giải phương trình Newton theo từng bước nhỏ, và các chỗ xuất phát của nó lấp đều phân bố ấm, nên lần chạy nào cũng đếm được như nhau. Nó nằm trong thư mục các hình, với tên `_o3_13_model.py`.

*Chưa đọc toàn văn.* Trường hợp diene và ketene [@ussing2006], alkene với oxygen singlet [@singleton2003], ion của acetone [@zhou2008; @nummela2002] và bài tổng quan về các ngã ba [@ess2008], chúng tôi chỉ biết qua các bản tóm tắt. Bài tổng quan có các hiệu ứng trí nhớ thì chúng tôi đã đọc những phần lớn hơn [@hare2016].

*Thêm về cái vòng và ketene của nó.* Trong một họ các phản ứng như thế, hai sản phẩm đi ra theo những tỉ số khác nhau. Theo bản tóm tắt của một nghiên cứu, dạng hình học của đèo giúp dự đoán sản phẩm nào thắng. Hình dạng của vùng đất và cách các quỹ đạo vượt qua sống đồi cũng có vai trò [@thomas2008].

## Đôi lời về các từ

::: note {for=teachers}
Chỗ mà mặt đất theo chiều ngang của con đường trở nên phẳng gọi là *điểm uốn thung lũng - sống núi* (valley-ridge inflection point). Phản ứng có ngã ba phía sau đèo được gọi là *ambimodal*. Mô hình B của @sec:dyn-two-models là *phức chất sống lâu* (long-lived complex), và con đường đi thẳng qua là *sự bật thẳng* (direct rebound). Các từ *phi thống kê* (nonstatistical) và *hiệu ứng động lực học* (dynamic effect) được dùng cho mọi trường hợp của @sec:dyn-twins. Chúng tôi không đưa các từ này vào bài, vì từ nào cũng đòi một định nghĩa dài và không từ nào giúp người mới học nhìn thấy viên bi.

Người học thích cái ngã ba, và một số ra về với ý nghĩ rằng các ngọn đèo không quan trọng. Hãy dạy @sec:dyn-why-it-works cùng ngày với @sec:dyn-slant. Hãy bảo các em nêu một phản ứng của Tập O1 mà với nó các em sẽ nghi ngờ ngọn đồi, và nói các em thấy dấu hiệu nào trong ba dấu hiệu. Phần lớn trường hợp thì không có dấu hiệu nào.

Trong @lab:dyn-marble-on-a-fork, tờ bìa hiếm khi đối xứng gương. Hãy để một nhóm báo cáo 20 lần chạy đầu tiên của mình khi kết quả là 17 trên 3. Đó là cách tốt nhất để nói về thí nghiệm đối chứng.
:::

## Chương này dẫn đến đâu

Chương 14 đưa một cation ra trước toà án của cả tập sách, và một trong các câu hỏi ở đó là nó ngồi trong một thung lũng hay đứng trên một ngọn đèo. Lí thuyết về từng lần gặp nằm trong Tập P14. Máy tính tìm ra độ cao ở mỗi điểm của bản đồ thế nào thì nằm trong các Tập Q9 và Q12.

## Hãy trò chuyện

1. Vòng quay của phân tử là tính ra, còn các ion chậm là đo được. Trong một buổi nói chuyện, có người bảo "chúng tôi đã nhìn thấy chiếc đu quay". Bạn hỏi gì?
2. Một máy tính theo dõi 200 quỹ đạo, và không quỹ đạo nào làm một điều nọ. Bạn nói được gì về việc điều ấy xảy ra thường xuyên đến đâu?
3. Với một nhà hoá học muốn thay đổi một tỉ số, tỉ số không có ngọn đồi có phải là chuyện rắc rối không? Người ấy có thể thay đổi cái gì thay vào?

Và một điều để cho xem, với một đồng xu và một cái bàn, khi không có em nhỏ nào ở gần. Xong thì cất đồng xu đi. Hãy cho đồng xu lăn trên cạnh của nó về phía góc một cuốn sách nằm chắn đường. Nó đi qua bên trái hoặc bên phải. Không ngọn đồi nào quyết định điều này.
