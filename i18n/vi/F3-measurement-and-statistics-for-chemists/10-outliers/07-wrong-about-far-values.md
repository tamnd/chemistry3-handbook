---
title: Ba ý sai về những giá trị nằm xa
source: content/F3-measurement-and-statistics-for-chemists/10-outliers/07-wrong-about-far-values.md
source_hash: d87e1e9d
translator: agent:vi-2026-12
reviewed_by: ""
---

Ý nào trong số này nghe cũng hợp lí, và ý nào cũng có thể làm bạn mất một kết quả tốt. Ở mỗi khung, hãy tự trả lời câu hỏi trước khi đọc tiếp.

::: misconception mis:odd-far-is-wrong (Một giá trị không khớp chưa phải là một lỗi)
Tháng Mười năm 1983, một vệ tinh của NASA đo ozone trong không khí phía trên Nam Cực và thấy ít hơn mọi con số từng được báo cáo. Chương trình của nó có một quy tắc cho những số như thế: ít ozone đến vậy thì có lẽ là lỗi. Một chương trình nên làm gì với chúng?

Chương trình này đặt một cái dấu vào mỗi giá trị dưới 180 đơn vị Dobson, đơn vị cho lượng ozone phía trên một nơi. Nó không vứt đi thứ gì. Tháng Bảy năm 1984, những người ngồi ở máy tính thấy các dấu đã trở nên nhiều. Họ hỏi trạm duy nhất trên mặt đất mà họ có số liệu, ở Cực Nam, và trạm ấy báo 300 (@fig:odd-ozone). Bây giờ vệ tinh trông có vẻ sai. Nó đúng. Chính *cái trạm* mới sai, vì máy của trạm đã được đặt vào những màu ánh sáng không đúng. Vệ tinh đã nhìn thấy lỗ thủng ozone. Một nhóm người Anh công bố nó trước tiên, vào tháng Năm năm 1985, và chẳng bao lâu có tin đồn rằng chương trình của NASA đã vứt bỏ các giá trị thấp. Năm năm sau, người đứng đầu nhóm ở NASA viết rằng đó là chuyện hoang đường [@pukelsheim1990].

Vì các giá trị vẫn còn đó nên có người nhìn lại được. Một cái dấu giữ cho câu hỏi còn mở, còn cục tẩy thì đóng nó lại (@sec:odd-stays).
:::

::: figure fig:odd-ozone {fig=f3-10-wrong-ozone width=1}
Hai báo cáo về ozone trên Nam Cực vào tháng Mười năm 1983. Vệ tinh rơi xuống dưới giới hạn của nó, còn trạm trên mặt đất nói rằng mọi thứ đều ổn. Thanh của vệ tinh có nghĩa là "đâu đó dưới 180", vì nguồn không cho một giá trị riêng nào. Dữ liệu: [@pukelsheim1990, page 541].
:::

::: misconception mis:odd-two-that-agree (Hai số hợp nhau chưa chắc đã đúng)
Hai kết quả của bạn giống nhau đến chữ số cuối. Chúng có đúng không?

Hãy tìm những kết quả bằng nhau trong bảng bột mì. Bạn thấy 2,2 hai lần, 2,4 hai lần, 3,03 hai lần, 3,4 ba lần và 3,7 bốn lần. Mỗi nhóm ấy hợp nhau tuyệt đối, và chúng trải từ 2,2 đến 3,7 (@fig:odd-five-groups). Nhiều nhất chỉ một nhóm có thể đúng. Chúng gặp nhau thì không có gì lạ. Mười tám kết quả có một chữ số sau dấu phẩy, và từ 2,2 đến 3,7 chỉ có 16 con số như thế. Vậy ít nhất hai kết quả phải bằng nhau, dù trong bột có gì đi nữa.

Hợp nhau cho bạn biết rằng các số đọc phân tán ít. Nó không nói gì về một sai số mà cả hai cùng mắc. Còn nếu bạn *chọn* hai số ấy vì chúng hợp nhau thì nó cũng không cho bạn biết là chúng phân tán ít (@sec:the-price-of-throwing-away). Vậy mà thói quen này được học từ sớm. Trong một cuộc khảo sát sinh viên hoá học ở Đan Mạch, nhiều người nói rằng họ xoá hoặc bỏ đi những số đọc không khớp, và một phần không nhỏ đã được giáo viên khuyến khích làm thế [@johansen2020].
:::

::: figure fig:odd-five-groups {fig=f3-10-wrong-five-groups width=1}
Đám kết quả của bột mì, không có hai giá trị nằm xa. Mỗi vòng bao quanh những kết quả bằng nhau đến chữ số cuối. Bạn tin nhóm nào trong năm nhóm? Dữ liệu: [@possolo2015, example E22].
:::

::: misconception mis:odd-test-decides (Phép thử không quyết định)
Phép thử Grubbs đánh dấu một giá trị, ngay cả với giới hạn 1 phần trăm. Chuyện đã xong chưa?

Lord Rayleigh nạp nitơ lấy từ không khí vào một quả cầu thuỷ tinh 14 lần rồi cân. Lần nạp ngày 1 tháng Giêng năm 1894 cho 2,31163 g, cao hơn mọi lần khác hơn một miligam. Với 14 khối lượng, $G = 3{,}10$, và các giới hạn là 2,51 ở mức 5 phần trăm và 2,76 ở mức 1 phần trăm. Vậy phép thử đánh dấu nó. Trong bài báo của ông có hai điều mà không phép thử nào biết được. Khí này đã qua một sự phóng điện êm, và trong 14 lần chỉ có một lần nữa như thế (@fig:odd-rayleigh). Và lần cân quả cầu rỗng đáng lẽ theo sau lần nạp thì không có. Ông viết rằng "somewhat anomalous result" (kết quả có phần bất thường) ấy được giải thích một phần bằng điều này [@rayleigh1894]. Dù vậy ông vẫn in nó ra, đúng chỗ của nó trong bảng.

Phép thử hỏi một câu: một hình chuông duy nhất có cho một giá trị nằm xa đến thế không? Nó có thể nói không khi giá trị ấy tốt, và với ba số đọc thì gần như cái gì nó cũng nói có (@sec:odd-three). Nó không bao giờ nói *vì sao*. Muốn biết điều đó bạn cần quyển sổ, rồi bạn quyết định.
:::

::: figure fig:odd-rayleigh {fig=f3-10-rayleigh-january width=1}
Mười bốn lần nạp nitơ từ không khí vào cùng một quả cầu. Ba nhóm đầu khác nhau ở chất đã lấy oxygen đi. Khí của nhóm cuối còn qua một sự phóng điện. Mũi tên chỉ ngày 1 tháng Giêng. Dữ liệu: [@rayleigh1894].
:::

Ba ý ấy có chung một gốc. Ý nào cũng bắt một con số làm việc của quyển sổ. Một giá trị nằm xa đến đâu, hai giá trị hợp nhau đến mức nào, một phép thử nói gì: bạn tính được tất cả những điều này mà không cần biết hôm ấy đã xảy ra chuyện gì. Chúng cho bạn biết phải nhìn vào đâu. Còn ở đó có gì thì bạn phải biết từ một nơi khác.
