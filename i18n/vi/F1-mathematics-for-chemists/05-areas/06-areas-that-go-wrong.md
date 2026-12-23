---
title: Những diện tích bị hiểu sai
source: content/F1-mathematics-for-chemists/05-areas/06-areas-that-go-wrong.md
source_hash: 290b7af4
translator: agent:vi-2026-12
reviewed_by: ""
---

Trong bài kiểm tra của Robert Beichner, sinh viên vật lí nhìn các đồ thị chuyển động, và với nhiều người trong số họ, diện tích dưới một đường cong không nói lên điều gì [@beichner1994]. Bài kiểm tra ấy nói về chuyển động chứ không phải về hoá học. Năm khung sau đây là những lỗi mà chương này dễ gây ra, chứ không phải một danh sách lấy từ một nghiên cứu. Ở mỗi khung, hãy trả lời câu hỏi trước rồi mới đọc tiếp. @fig:are-two-of-each vẽ hai khung thành hình.

::: misconception mis:are-highest-most (Đỉnh cao nhất không phải là lượng lớn nhất)
Hai đỉnh đi ra khỏi một cột. Đỉnh thứ nhất cao 90 mV, đỉnh thứ hai cao 45 mV. Có phải chất thứ nhất nhiều gấp đôi không?

Bạn không thể biết. Người ta cho bạn hai độ cao, mà lượng chất là một diện tích. Nếu đỉnh thứ hai rộng gấp ba thì chất thứ hai nhiều hơn. Các đỉnh đến muộn thường là các đỉnh rộng (@sec:are-peak). Và ngay cả diện tích cũng chỉ so được hai lượng chất khi máy dò trả lời cả hai chất như nhau.
:::

::: misconception mis:are-look-up (Không có công thức không có nghĩa là không có diện tích)
Có người hỏi diện tích dưới $\mathrm{e}^{-x^2}$ từ 0 đến 1, và không tìm thấy hàng nào cho nó trong bất kì bảng nào. Bài toán có vô nghiệm không?

Không. Bốn dải nóc nghiêng cho 0,743, và tám dải cho 0,746. Với @eq:are-better thì được 0,747. Tích phân là một tổng đã đứng yên. Công thức là một con đường tắt đến đó, và với đa số đường cong của phòng thí nghiệm thì không có đường tắt như thế (@rem:are-no-formula và @sec:area-from-data).
:::

::: misconception mis:are-square-centimetres (Diện tích không phải lúc nào cũng tính bằng xentimét vuông)
Có người in một sắc kí đồ, lấy kéo cắt một đỉnh ra rồi đo mảnh giấy. Nó có 12 xentimét vuông. Đó có phải là diện tích đỉnh không?

Đó là diện tích của tờ giấy. In cùng tín hiệu ấy rộng gấp đôi thì mảnh giấy có 24 xentimét vuông, mà mẫu thì vẫn thế. Điều đáng kể là đơn vị của độ cao nhân với đơn vị của bề rộng, ở đây là milivôn nhân với giây. Muốn đi từ giấy đến chất, bạn cần biết một xentimét ứng với bao nhiêu milivôn và bao nhiêu giây (@sec:are-units).
:::

::: misconception mis:are-end-times-width (Giá trị cuối nhân với thời gian không phải là toàn bộ)
Ampe kế của @ex:are-charge chỉ 0,18 A sau mười phút. Một người bạn nhân với 600 s và được 110 C. Sai ở đâu?

Dòng điện chỉ là 0,18 A vào lúc cuối. Trước đó nó lớn hơn, nên đã có nhiều điện tích hơn đi qua, 190 C. Độ cao nhân bề rộng đúng cho hình chữ nhật, và chỉ cho hình chữ nhật thôi. "Nhiệt bằng nhiệt dung nhân độ biến thiên nhiệt độ" và "công bằng áp suất nhân độ biến thiên thể tích" cũng là câu ấy. Chúng đúng chừng nào độ cao không đổi trên cả chặng đường, hoặc khi bạn dùng độ cao trung bình (@sec:are-mean).
:::

::: misconception mis:are-mean-is-half (Thời gian sống trung bình không phải là chu kì bán rã)
Một nửa số hạt nhân đã mất sau 6 giờ. Có phải trung bình chúng sống 6 giờ không?

Lâu hơn. Một hạt nhân thuộc nửa đầu thiếu nhiều nhất là 6 giờ so với mốc 6 giờ, vì không thời gian sống nào ngắn hơn không. Nửa sau thì không có giới hạn như thế. Vài hạt nhân của nửa sau tồn tại 20 hay 30 giờ, và chúng kéo số trung bình lên 8,7 giờ. Sau một thời gian sống trung bình, còn lại 37 phần trăm chứ không phải một nửa (@sec:are-mean-life).
:::

::: figure fig:are-two-of-each {fig=f1-05-two-of-each width=1}
Hai trong số các khung, vẽ thành hình. (a) Giá trị cuối nhân với thời gian, 110 C, là hình chữ nhật màu nâu, còn diện tích là 190 C. (b) Bốn nóc nghiêng dưới $\mathrm{e}^{-x^2}$ từ 0 đến 1. Không có công thức, mà diện tích vẫn ra 0,743.
:::

Cả năm khung có cùng một cách chữa. Hãy vẽ một dải, ghi độ cao và bề rộng của nó kèm đơn vị, rồi nói to lên xem tích của chúng là gì.
