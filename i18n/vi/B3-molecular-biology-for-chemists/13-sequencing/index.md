---
title: Giải trình tự
source: content/B3-molecular-biology-for-chemists/13-sequencing/index.md
source_hash: b39ba6c0
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn có một cuốn sách ba tỉ chữ, và chưa ai từng thấy nó trọn vẹn. Bạn chỉ được đọc nó qua những mẩu 150 chữ. Các mẩu bị cắt ra ở những chỗ ngẫu nhiên, chúng không có số trang, và đây đó có một chữ bị nhoè. *Có bao giờ bạn có được cả cuốn sách không?*

::: figure fig:sqc-opening {fig=b3-13-opening-snips-of-a-book width=1}
Một trang sách, và những gì người đọc nhận được từ nó.
:::

Năm 1977, việc này bắt đầu với một cây thước. Có người giơ một tấm phim có những vạch sẫm lên trước ánh sáng và đọc chúng từ dưới lên trên: T, G, T, G, C. Một tấm phim tốt cho vài trăm chữ. Ngày nay, một mạch DNA trượt qua một cái lỗ rộng một nanômét. Quanh nó có một dòng điện bằng một phần mười của một phần triệu miliampe, và dòng ấy rung lên khi các chữ đi qua. Một cái hộp to bằng bàn tay ghi lại 450 chữ mỗi giây cho mỗi lỗ.

Các tín hiệu khác nhau hết mức. Thế mà mọi phương pháp trong chương này đều có cùng hai điểm yếu. Chúng cho những đoạn ngắn, và một số chữ trong đó bị sai. Vì vậy nửa sau của chương nói về việc đếm: phải nhìn một chữ bao nhiêu lần thì mới tin nó?

::: figure fig:sqc-three-views {fig=b3-13-three-views-reading width=1}
Việc đọc trong ba cách nhìn. Mắt thấy các vạch trên một tấm phim. Ở mức phân tử có một chuỗi thiếu một nhóm OH, và nó không dài ra được nữa. Trên giấy, một đường cong nói có bao nhiêu chuỗi đạt đến một độ dài cho trước.
:::

Bạn sẽ không thấy ở đây lượng chất hay bước pha chế nào. Những gì chúng ta đọc là gen của insulin, văn bản của một virus chỉ nhiễm vào vi khuẩn, và những văn bản tự đặt ra cho các trang này.

## Mục tiêu

Học xong chương này, bạn có thể:

- đọc một cái thang, và nói vì sao thiếu một nhóm OH lại làm cho một văn bản hiện ra;
- so sánh ba cách đọc theo tín hiệu, độ dài và lỗi của chúng;
- tính xem sau một lượng đọc cho trước, bao nhiêu phần của văn bản chưa ai thấy;
- tính xem một cuộc bỏ phiếu của nhiều đoạn đọc giúp được bao nhiêu, và nói khi nào nó không giúp được;
- nói vì sao một đoạn xuất hiện hai lần thì khó hơn một văn bản dài.

## Bạn đã sẵn sàng chưa?

1. Một mạch đang dài ra, và chữ tiếp theo đến dưới dạng triphosphate. Nguyên tử nào của mạch tạo ra liên kết mới?
2. Hai mạch dài 100 và 101 chữ chạy qua tấm lưới của một khối gel. Mạch nào nhanh hơn?
3. Một chất màu nhận ánh sáng xanh lục và phát ra ánh sáng đỏ. Một tấm lọc trước máy ảnh giữ lại cái gì?
4. Bạn gieo một con xúc xắc sáu lần. Trung bình có bao nhiêu lần ra mặt "bốn"? Có thể nào bạn không thấy lần nào không?

Câu trả lời như sau. Ở câu 1, đó là nguyên tử oxygen của nhóm OH ở đầu 3′; nó tấn công nguyên tử phosphorus đầu tiên của chữ mới (@sec:rpl-three-phosphates). Ở câu 2, mạch ngắn hơn nhanh hơn, vì tấm lưới cản các chuỗi dài nhiều hơn (@sec:wgh-net). Ở câu 3, nó giữ lại ánh sáng xanh lục, và ánh sáng đỏ đi qua (@def:lau-fluorescence). Ở câu 4, trung bình có một lần, thế mà trong $(5/6)^6 = 0{,}33$, tức một phần ba số ván như thế, không có lần nào ra mặt "bốn".

Hãy nhớ câu trả lời cuối cùng. Cả chương này sống nhờ nó.

## Dự đoán

Văn bản của bạn có một triệu chữ. Bạn đọc những mẩu từ các chỗ ngẫu nhiên cho đến khi tổng số chữ đã đọc là một triệu, đúng một lần độ dài của văn bản. Bao nhiêu phần của văn bản bạn *chưa bao giờ* thấy: không có, 5, 14 hay 37 phần trăm?

Hãy viết ra điều bạn đoán và một lí do. Câu trả lời nằm ở @sec:sqc-once-over.
