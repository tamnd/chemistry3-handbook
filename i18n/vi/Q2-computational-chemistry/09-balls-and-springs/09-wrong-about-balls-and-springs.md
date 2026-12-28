---
title: Hiểu sai về quả cầu và lò xo
source: content/Q2-computational-chemistry/09-balls-and-springs/09-wrong-about-balls-and-springs.md
source_hash: "d6551257"
translator: agent:vi-2026-12
reviewed_by: ""
---

Ba câu nghe có vẻ đúng. Hãy trả lời từng câu hỏi trước khi đọc tiếp.

::: misconception mis:spr-atoms-are-balls (Các quả cầu là các nguyên tử)
Trên màn hình, một nguyên tử là một quả cầu có màu, và một liên kết là một lò xo hay một cái que. Chương trình chạy được, vậy phân tử trông đúng như thế. Có phải không?

A. G. Harrison và D. F. Treagust đã trò chuyện với 48 học sinh từ lớp 8 đến lớp 10 [@harrison1996]. Nhiều em thích những mô hình trông giống đồ vật rắn. Phần lớn các em nhỏ hơn thấy khó tách một mô hình ra khỏi chính sự vật. (Chúng tôi đọc bản tóm tắt bài báo của họ.)

Hãy nhìn @fig:spr-not-balls. Phân tử hydrogen là hai proton trong một đám mây electron. Trong nó không có gì cuộn như một lò xo. Lò xo đứng thay cho hai con số, một độ dài và một độ cứng, và cả hai được khớp với phân tử. Bạn thấy được rằng nó chỉ là vật đứng thay khi bạn kéo: liên kết chịu thua ở một độ dài nào đó, còn lò xo thì không bao giờ (@sec:spr-no-break).
:::

::: figure fig:spr-not-balls {fig=q2-09-error-atoms-are-balls width=1}
Bên trái: mô hình của một trường lực. Bên phải: phân tử hydrogen, vẽ thành hai proton trong một đám mây. Mũi tên đi từ sự vật đến mô hình, chứ không đi ngược lại.
:::

::: misconception mis:spr-shows-reactions (Chờ đủ lâu thì nó phản ứng)
Methane cháy trong oxygen. Vậy một chương trình nhận các quả cầu và lò xo của cả hai trong một cái hộp, một nhiệt độ cao, và nó chạy cho đến khi có chuyện gì xảy ra. Nó có cho thấy carbon dioxide không?

Không, dù có chờ bao lâu. Danh sách các liên kết đã được viết trước khi chạy. Liên kết CH là một lò xo, và một lò xo không có chỗ hết. Một nguyên tử oxygen đập vào nó là một cặp ở xa, và nó nảy ra (@sec:spr-no-break). Nếu bạn làm hộp quá nóng hoặc bước quá dài, các nguyên tử có bay ra khỏi nhau thật. Đó là một lần chạy hỏng, không phải một phản ứng. Chúng tôi không tìm thấy nghiên cứu nào về ý nghĩ này.
:::

::: misconception mis:spr-longer-is-better (Chạy lâu hơn là chạy tốt hơn)
Một nhóm đã cho cái hộp của mình chạy một nanô giây, một nhóm khác chạy một micrô giây. Vậy kết quả thứ hai đúng hơn. Có phải không?

Chạy lâu hơn chỉ lấy đi *một* sai số, là phần ngẫu nhiên. Hai hạt giống của ta khác nhau 1,4 K trong 20 ps, và khi chạy lâu hơn chúng sẽ lại gần nhau. Nhưng cả hai sẽ lại gần nhau ở các con số của *mô hình*. Đỉnh thứ nhất của cái hộp nằm ở 0,375 nm còn đỉnh đo được nằm ở 0,364. Thêm thời gian không dời được nó, vì nó đến từ đường cong của cặp (@sec:spr-beside). Vậy hãy hỏi hai câu: độ phân tán giữa các lần chạy lớn đến đâu, và mô hình cách một giá trị đo được bao xa? Chúng tôi không tìm thấy nghiên cứu nào về ý nghĩ này.
:::
