---
title: Sự phiên mã
source: content/B3-molecular-biology-for-chemists/06-transcription/index.md
source_hash: 4ba600a5
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy hình dung một thư viện có bốn nghìn quyển sách. Chúng đứng gáy sát gáy trên một cái kệ dài, và giữa chúng không có khe hở nào. Không ai viết tên lên quyển nào. Mở cả hàng sách ra, bạn được một dòng dài 4,64 triệu chữ, không có dấu cách và không có dấu chấm.

Bây giờ hãy cho một cỗ máy vào. Nó phải chép một quyển sách, từ chữ đầu đến chữ cuối. Nó mù, vì vậy nó không nhìn dọc theo cái kệ được. Tất cả những gì nó làm được là va vào dòng chữ ở một chỗ nào đó và sờ các chữ nằm dưới mình. *Nó tìm ra chữ đầu tiên của một quyển sách bằng cách nào?*

::: figure fig:trx-opening {fig=b3-06-opening-books-without-gaps width=1}
Các gen của một vi khuẩn như một thư viện. Dòng phía dưới là một đoạn của văn bản, và trong đó không có gì nói "bắt đầu ở đây". Hay là có?
:::

Vi khuẩn *E. coli* có 4288 quyển sách như thế dành cho protein [@wikipediaecoli2026], và cỗ máy là một enzyme. Năm 1975, hai nhóm đã đọc các chữ ở những chỗ mà cỗ máy đã ngồi xuống [@wikipediapribnow2026]. Hãy xếp nhiều chỗ như thế dưới nhau và nhìn các cột. Mười chữ trước chỗ bắt đầu có một thứ không ngẫu nhiên. Cùng sáu chữ ấy trở đi trở lại, đây đó có một lỗi. Một nhóm sáu chữ thứ hai đứng trước chỗ bắt đầu khoảng 35 chữ. Vậy là *có* một cái tên trên gáy sách. Nó ngắn, nó viết sai chính tả, và nó đứng ở phía trước quyển sách.

::: figure fig:trx-three-views {fig=b3-06-three-views-transcription width=1}
Sự phiên mã theo ba cách nhìn. Cho mắt, vẽ phác: các lời nhắn mang một cái nhãn phát sáng là những chấm sáng trong một tế bào. Các phân tử: một cỗ máy mở hai mạch ra và làm một sợi mới trên một trong hai mạch. Trên giấy: số chữ chia cho số chữ mỗi giây thì được một thời gian.
:::

Chương này nói về con đường từ DNA đến RNA. Có một điều mà người ta hiểu sai nhiều hơn mọi điều khác, vì vậy nó có mặt ngay ở trang đầu: *DNA không biến thành RNA, và nó không bị dùng hết.* Nó có đó trước khi việc xảy ra, và sau đó nó vẫn có đó, đủ từng chữ. Trong mọi bức hình chúng tôi sẽ vẽ cả hai mạch của nó, để bạn kiểm tra được.

## Mục tiêu

Học xong chương này, bạn có thể:

- vẽ các mũi tên của bước gắn thêm một chữ RNA, và nêu hai điểm khác với Chương 4;
- nói mạch nào được đọc, và viết ra lời nhắn từ mạch nào cũng được;
- đếm xem một tín hiệu dài vài chữ đứng trong một văn bản bao nhiêu lần do ngẫu nhiên;
- giải thích chỗ bắt đầu được chọn nhờ việc gắn như thế nào, và vì sao đoạn cuối của lời nhắn buông ra;
- nói một trợ thủ thêm vào điều gì khi các hộp quá yếu.

## Bạn đã sẵn sàng chưa?

1. Một mạch DNA dài thêm một chữ. Nguyên tử nào tấn công nguyên tử nào, và cái gì rời đi?
2. Đường của RNA có nhiều hơn đường của DNA một oxygen. Oxygen ấy nằm trên carbon nào?
3. Mạch trên đọc là 5′-GATC-3′. Bạn viết mạch dưới như thế nào, bắt đầu từ đầu 5′ của chính nó?
4. Ở một lượng khách nào đó, một cái túi có khách trong một nửa thời gian. Ở một phần chín lượng ấy, nó có khách trong phần nào của thời gian?

Câu trả lời như sau. Ở câu 1, oxygen trên carbon 3′ của chữ cuối cùng tấn công phosphorus thứ nhất của chữ mới, và diphosphate rời đi (@sec:rpl-arrows và @fig:rpl-two-magnesiums). Ở câu 2, đó là carbon 2′ (@sec:dna-three-parts), và nhóm OH này cũng làm cho RNA dễ đứt hơn (@sec:dna-rna-breaks). Ở câu 3, đó lại là 5′-GATC-3′. Bạn có sa bẫy không? Hai mạch chạy ngược chiều nhau (@sec:dna-opposite). Ở câu 4, đó là một phần mười, vì tỉ lệ là $1/(1+9)$ (@eq:hbn-one-seat).

Bạn cũng cần các chữ mang ba phosphate trong @sec:rpl-three-phosphates.

## Dự đoán

Một trong hai tín hiệu đọc là TATAAT. Đó là một từ ngắn. Có người bỏ các chữ của *E. coli* vào một cái túi, xóc lên, rồi rút chúng ra theo một thứ tự bất kì, 4,64 triệu cặp. Bạn sẽ gặp TATAAT bao nhiêu lần trong văn bản ngẫu nhiên này, trên mạch này hoặc mạch kia?

Khoảng 2 lần, 200 lần, 2000 lần hay 200 000 lần? Hãy chọn một con số và viết nó ra. Câu trả lời đến ở @sec:trx-by-chance, và đó là tin xấu cho cỗ máy mù.
