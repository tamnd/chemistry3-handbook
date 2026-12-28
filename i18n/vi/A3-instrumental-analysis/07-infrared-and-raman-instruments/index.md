---
title: "title: Máy đo hồng ngoại và máy đo Raman"
source: content/A3-instrumental-analysis/07-infrared-and-raman-instruments/index.md
source_hash: 91660b5d
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:ift-opening {fig=a3-07-opening-one-detector width=1}
Toàn bộ ánh sáng của ngọn đèn rơi vào một đầu dò, và một tấm gương chạy trên đường ray. Hình vẽ, không theo tỉ lệ.
:::

Hãy lên dây một cây đàn ghi-ta. Hai dây phải cho cùng một nốt, và chúng đã gần như thế. Gảy cả hai, và tiếng không đều. Nó dâng lên rồi lịm đi, dâng lên rồi lịm đi, khoảng hai lần trong một giây. Vặn khoá đàn một chút. Bây giờ tiếng dâng lên chậm hơn. Vặn thêm tí nữa, và từ lần dâng này đến lần dâng sau mất bốn giây. Rồi nó hết hẳn, và hai dây đã đúng.

Bạn vừa đo khoảng cách giữa hai nốt nhạc mà không biết nốt nào trong hai nốt. Tai bạn nhận một âm thanh, là tổng của cả hai. Bạn không phải tách chúng ra. Bạn chỉ phải *chờ*, và hai nốt càng gần nhau thì bạn phải chờ càng lâu.

Bây giờ hãy mở nắp một máy đo phổ hồng ngoại hiện đại, trong đầu thôi. (Máy thật thì cứ đóng.) Bạn đi tìm bộ phận tách riêng các màu. Trong Chương 1, ta chia mỗi máy thành năm cái hộp, và một trong năm là bộ chọn. Với ánh sáng, đó là một cái khe cùng một cách tử hay một lăng kính trải các màu ra cạnh nhau. Bạn thấy một ngọn đèn. Bạn thấy chỗ để mẫu và một đầu dò. Nhưng không có khe, và không có cách tử. Toàn bộ ánh sáng, đủ mọi màu, rơi vào một đầu dò cùng một lúc. Thứ duy nhất chuyển động là một tấm gương trên đường ray, tới rồi lui, chừng một xentimét.

Thế mà sau vài giây, một phổ có hàng nghìn điểm hiện ra.

*Làm sao tìm được một màu ở trong một tổng?*

Đó là mẹo của cây đàn ghi-ta, làm theo chiều ngược lại. Ta sẽ làm một lần bằng tay, với tám con số và một cây bút chì, để không còn gì bị che giấu. Rồi ta hỏi nó tốn cái gì và cho cái gì. Sau đó còn hai máy nữa, máy nào cũng bắt đầu bằng một điều nghe như nhầm lẫn. Một máy chiếu ánh sáng *sai* màu vào phân tử mà vẫn tìm ra dao động của nó. Máy kia không có chút ánh sáng nào. Nó có một nam châm, đẩy một cái, rồi nghe.

## Mục tiêu

Sau chương này bạn có thể:

- đọc hiệu đường đi từ vị trí của gương;
- nói một màu, hai màu và cả một ngọn đèn viết gì lên đầu dò;
- tìm lại một sóng trong một tổng, bằng tay;
- nói gương phải đi bao xa để tách hai vạch;
- tính được lợi bao nhiêu khi nhìn mọi màu cùng một lúc, và nói khi nào thì chẳng được lợi gì;
- nói ánh sáng Raman là gì, các vạch của nó đứng ở đâu, và khi nào nên chọn nó;
- nói một nam châm nghe ra sao, và vì sao chờ quá ngắn thì làm hỏng một con số.

## Bạn đã sẵn sàng chưa?

Bạn cần bốn thứ.

*Các sóng đúng nhịp.* Hai sóng đến đúng nhịp thì cho ánh sáng mạnh. Nếu một sóng chậm nửa bước sóng thì chúng triệt tiêu nhau (@sec:wav-beats có phần âm thanh).

*Đếm sóng.* Người làm hoá học đếm xem có bao nhiêu sóng xếp vừa trong một xentimét. Đó là số sóng $\tilde\nu$, tính bằng $\unit{cm^-1}$. Ánh sáng 10 µm có $\qty{1000}{cm^-1}$. Các liên kết dao động ở khoảng từ 400 đến $\qty{4000}{cm^-1}$ (@sec:ifr-wavenumber).

*Trung bình của nhiều lần.* Thứ nhiễu đến một cách tình cờ sẽ nhỏ đi khi đo lặp, theo căn bậc hai của số lần (@law:fou-many-scans).

*Phép biến đổi như một dụng cụ.* Chương 7 của tập F5 tìm các sóng trong một bản ghi bằng một chương trình. Nếu bạn đã biết nó thì một phần của chương này là người bạn cũ, và bạn có thể để ý xem *cái máy* làm gì với nó. Nếu chưa biết, bạn cũng không cần gì từ đó.

1. Có bao nhiêu sóng 10 µm xếp vừa trong 1 mm?
2. Ánh sáng 5 µm có số sóng bằng bao nhiêu?
3. Một sóng đến chậm 5 µm so với một sóng giống hệt nó. Cả hai có bước sóng 10 µm. Sáng hay tối?
4. Bạn lấy trung bình của 100 lượt quét thay cho một lượt. Nhiễu nhỏ đi bao nhiêu lần?

Các câu trả lời là: 100; $\qty{2000}{cm^-1}$; tối; mười lần.

## Dự đoán

Một chất khí có hai vạch, và chúng chỉ cách nhau $\qty{1}{cm^-1}$, chẳng hạn ở 2100 và ở $\qty{2101}{cm^-1}$. Máy cho ánh sáng đi theo hai đường và để một chùm chạy sau chùm kia. Chùm ấy phải chạy sau bao xa thì bạn mới biết được là có hai vạch?

- khoảng 0,01 cm
- khoảng 1 cm
- khoảng 1 m

Hãy viết lựa chọn của bạn ra, kèm một câu nêu lí do. Cây đàn ghi-ta có thể giúp bạn. Câu trả lời ở @sec:ift-path-and-detail.
