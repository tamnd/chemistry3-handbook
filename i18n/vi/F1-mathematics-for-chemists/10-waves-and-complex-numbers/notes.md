---
title: Ghi chú
source: content/F1-mathematics-for-chemists/10-waves-and-complex-numbers/notes.md
source_hash: 26a57c6f
translator: agent:vi-2026-12
reviewed_by: ""
---

## Lịch sử

Vào đầu những năm 1960, một máy đo phổ NMR đi chậm rãi qua phổ, hết tần số này đến tần số khác, và phần lớn thời gian nó chẳng nghe thấy gì. Ở công ty Varian tại Palo Alto, Weston Anderson đã dựng một cái máy phát nhiều tần số cùng một lúc. Người ta gọi nó là "vòng quay may mắn". Một cách tốt hơn là dùng một xung ngắn, và năm 1964 Anderson đề nghị Richard Ernst thử cách ấy [@ernst1992]. Trong bài giảng Nobel của mình, Ernst cho xem hai phổ của cùng một chất. Mỗi phổ mất 500 giây. Với một phổ, máy đi chậm từ đầu này đến đầu kia, và các vạch hầu như không nhô lên khỏi nhiễu. Với phổ kia, nó ghi 500 tiếng ngân, cộng lại, rồi làm phép tính của chương này. Ở đó các vạch rất rõ.

Cái gợn ở góc trong @fig:wav-corner-overshoot có một câu chuyện dài hơn. Nó mang tên Gibbs, nhưng Henry Wilbraham đã mô tả nó từ năm 1848. Vào cuối thế kỉ ấy, Albert Michelson có một cái máy dùng để cộng nhiều nốt và vẽ ra đường cong. Người ta kể rằng ông đã thấy cái gợn và đổ lỗi cho máy của mình. Thật ra các đường cong của máy quá thô nên không cho thấy nó được, và trong bài báo của mình ông không nhắc đến nó [@wikipediagibbs2026]. Chính chúng tôi chưa đọc các bài báo cũ ấy.

## Một câu hỏi còn để ngỏ

Tiếng ngân của ethanol thật tắt nhanh đến mức nào? Con số 0,5 s trong các hình là do chúng tôi chọn, và chúng tôi không có con số đo được nào cho nó. Cơ sở dữ liệu cho tải về bản ghi đo được, gồm 16 384 cặp số [@bmse000297]. Bề rộng các vạch của nó sẽ cho ta biết, với $\tau = 1/(\pi\,\Delta\nu_{1/2})$, nếu nam châm đều hoàn toàn. Hai nhóm có tắt nhanh như nhau không? Tổng độ cao các vạch của hai nhóm có tỉ số 1,45 thay vì 1,50, và đó có thể là một dấu hiệu hoặc chỉ là ngẫu nhiên. Chúng tôi chưa tính ra điều này.

## Đi tiếp về đâu

Chương 11 đếm những cách hướng lên và hướng xuống đã tạo ra 1, 3, 3 và 1. Trong Chương 12, các bước nhỏ trở lại, khi một máy tính đi theo một đường cong theo thời gian. Về sau, cũng những mũi tên ấy hiện ra ở những nơi không ai nghe thấy tiếng ngân nào. Ánh sáng mà một tinh thể tán xạ là một tổng của các mũi tên, mỗi nguyên tử một mũi tên. Trong cơ học lượng tử, trạng thái của một electron tự nó là một con số biết quay, và những gì một chớp sáng 100 fs kể được về một phân tử cũng có các giới hạn của @sec:points-in-time.

## Những cuốn sách khác

Bài giảng của Ernst được đọc miễn phí trên các trang của Giải Nobel [@ernst1992]. Những trang đầu mô tả xung và tiếng ngân, sau đó thì khó. Các chứng minh thuộc về Math 3.0. Tập math3:S23 dự kiến có con số mà bình phương bằng $-1$ trong Chương 6, và phép quay bằng một tích trong Chương 8. Nếu @sec:a-number-that-turns đi quá nhanh thì đó là chỗ nên đến. Tập math3:N8, Fourier Analysis, dự kiến nói rõ với những hàm nào thì tổng các nốt cho lại chính hàm ấy, và cái gợn nằm trong Chương 2 của tập này.

## Cùng nhau bàn luận

1. Tai bạn nghe hai nốt đàn piano cùng một lúc và biết rằng có hai nốt. Với ánh sáng đỏ và ánh sáng lục trên một màn hình, mắt bạn thấy một màu vàng duy nhất. Tai hay mắt làm một việc giống phép tính của chương này?
2. Có người bán một chương trình "làm cho các vạch trong phổ cũ của bạn sắc nét hơn". Bạn sẽ hỏi gì trước khi trả tiền?
3. Một cuốn phim cho thấy bánh xe đứng yên trong khi cỗ xe vẫn chạy. Với một cuốn phim thứ hai, làm sao bạn tìm ra bánh xe quay nhanh đến đâu?

Và một thứ để cho người khác xem, trên giấy. Hãy vẽ một sóng và đánh dấu vài điểm trên đó, ít quá mức cần thiết. Chép riêng các điểm sang một tờ giấy thứ hai, và nhờ một người bạn vẽ đường cong. Rồi đặt hai tờ giấy chồng lên nhau. Người bạn không phạm lỗi nào, thế mà đường cong vẫn sai.
