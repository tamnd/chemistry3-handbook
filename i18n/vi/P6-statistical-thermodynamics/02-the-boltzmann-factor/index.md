---
title: Thừa số Boltzmann
source: content/P6-statistical-thermodynamics/02-the-boltzmann-factor/index.md
source_hash: 897500e2
translator: agent:vi-2026-12
reviewed_by: ""
---

Mười người ngồi thành vòng tròn, mỗi người có ba mảnh giấy vuông. Cứ mỗi phút, có hai cái tên được rút ra từ một cái túi. Người thứ nhất đưa một mảnh cho người thứ hai. Không ai khôn khéo và không ai gian lận. Tên nào cũng có cùng một xác suất được rút, dù là để cho hay để nhận.

Trò chơi kéo dài cả buổi tối. Đến cuối buổi, ai có bao nhiêu mảnh?

Phần lớn mọi người nói: mỗi người chừng ba mảnh, có thể chỗ này hai, chỗ kia bốn. Trò chơi công bằng thì kết quả cũng phải công bằng. @fig:bol-opening cho biết một chương trình đã thấy gì.

::: figure fig:bol-opening {fig=p6-02-opening-circle-of-ten width=1}
Vẫn mười người chơi ấy, lúc bắt đầu và sau 200 lượt rút. Các tên được rút bằng số ngẫu nhiên của một chương trình, không phải do người rút.
:::

Ba người chơi có 26 trong số 30 mảnh. Bốn người chẳng còn gì. Thế mà luật chơi giống nhau cho mọi người, đến tận lượt rút cuối cùng. Nếu cứ để trò chơi tiếp tục, người giàu sẽ nghèo đi và người khác sẽ giàu lên. Nhưng cả bức tranh thì vẫn thế: vài người trắng tay, vài người có một hai mảnh, và một hai người có cả chồng. Cảnh chia đều lúc đầu không bao giờ trở lại.

Đây không phải là chuyện về con người. Người chơi là các phân tử, còn mảnh giấy là những gói năng lượng. Trong chất lỏng hay chất khí, mỗi lần va chạm các phân tử lại chuyền năng lượng cho nhau, và không cú va chạm nào hỏi xem ai đã có đủ. Vì vậy, ở mọi lúc, trong mọi mẫu mà bạn từng chạm vào, một phần nhỏ các phân tử giữ một phần lớn năng lượng. Chính chúng là những phân tử tham gia phản ứng, thoát khỏi chất lỏng, và dẫn điện trong con chip của điện thoại bạn.

::: figure fig:bol-three-views {fig=p6-02-three-views-warming width=1}
Nước ấm nhìn theo ba cách. Trái: nhiệt kế chỉ một con số. Giữa: các phân tử nằm trên một cái thang năng lượng, nhiều ở dưới thấp và ít ở trên cao. Phải: đường cong mà ở mỗi bậc lại giảm đi cùng một tỉ lệ.
:::

Trong @fig:bol-three-views, nhiệt kế ở bên trái và cái thang ở giữa. Đường cong bên phải thuộc về cả hai. Ở F1, bạn đã thấy đường cong này là một hàm mũ (@sec:cha-exponential), và từ đó bạn đã dùng nó cho các hạt của Perrin, cho những phân tử nhanh và cho tốc độ phản ứng. Bây giờ ta tháo nó ra xem. Vì sao nó giảm? Nếu các bậc của thang không bằng nhau thì sao? Chữ $T$ trong đó chính xác là gì? Và khi nào thì nó sai?

## Mục tiêu

Sau chương này, bạn có thể:

- đếm mọi cách để vài phân tử chia nhau một ít năng lượng, kể cả khi các bậc của chúng không bằng nhau;
- nói vì sao khi một phân tử lấy năng lượng thì số cách ở sau lưng nó ít đi, và từ đó tìm ra thừa số $\mathrm{e}^{-\varepsilon/(kT)}$;
- nói nhiệt độ là gì, bằng ngôn ngữ của phép đếm;
- tìm lại thừa số ấy lần thứ hai, từ phân bố có nhiều cách nhất;
- đọc một nhiệt độ từ hai con số đếm phân tử;
- nói khi nào không được dùng thừa số này, và làm sao bạn nhận ra điều đó.

## Bạn đã sẵn sàng chưa?

1. Năm phân tử có đánh dấu: ba ở trạng thái 1 và hai ở trạng thái 2. Có bao nhiêu cách?
2. Một phân tử chuyển từ một trạng thái có 40 phân tử sang một trạng thái có 10. Số cách thay đổi theo thừa số nào?
3. Đạo hàm của $\ln x$ là gì?
4. Một liên kết có các mức 0, 1, 2 và cứ thế, cách đều nhau. Làm sao tìm được khoảng cách ấy trong một phổ?
5. Một vật nhận một chút nhiệt ở nhiệt độ $T$. Entropy của nó tăng bao nhiêu?

Các câu trả lời là: 10 cách (@eq:thr-ways). Thừa số ở câu 2 là $40/11 = 3{,}6$ (@eq:thr-one-move). Đạo hàm là $1/x$. Ở câu 4, ánh sáng bị hấp thụ có năng lượng đúng bằng một bậc (@law:vib-ladder). Ở câu 5, đó là lượng nhiệt chia cho $T$ (@eq:why-heat-over-t). Nếu thấy câu 2 khó, hãy đọc lại @sec:thr-move-one. Cả chương này đứng trên câu ấy.

## Dự đoán

Mỗi người chơi bắt đầu với hai mảnh giấy thay cho ba. Sau một thời gian dài, *phần lớn* người chơi giữ mấy mảnh: không mảnh nào, một, hai hay ba? Hãy viết ra, và viết lí do ở bên cạnh. Mục đầu tiên có câu trả lời.
