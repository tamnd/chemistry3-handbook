---
title: Tóm tắt
source: content/A3-instrumental-analysis/13-validation/summary.md
source_hash: 4669ea3e
translator: agent:vi-2026-12
reviewed_by: ""
---

Phương pháp có tốt không? Câu hỏi ấy chưa có câu trả lời cho đến khi có người nói con số dùng để làm gì. Khi đó nó có cả một danh sách câu trả lời, và mỗi câu cần một phép thử riêng. @fig:vad-summary cho thấy phép thử nào tìm ra lỗi nào.

::: figure fig:vad-summary {fig=a3-13-summary-tests width=1}
Bốn lỗi và năm phép thử. Chấm đặc: phép thử có thể tìm ra lỗi ấy. Vòng rỗng: phép thử không dành cho lỗi này.
:::

- *Yêu cầu đi trước.* Một yêu cầu có một con số, một mẫu và một điều kiện, và có thể không đạt được nó (@sec:vad-words).
- *Một phần ba:* độ không đảm bảo nhiều nhất chỉ nên bằng một phần ba khoảng cách đến giới hạn. Đây là quy tắc của tập này (@eq:vad-third).
- *Một cái máy mới đi qua ba cánh cửa:* nó đã ở đây, nó chạy, nó làm được việc của ta (@fig:vad-first-day). Sau đó mới thử phương pháp.
- *Một phép thử nhỏ mỗi buổi sáng* nhìn thời gian, số đĩa, cái đuôi và độ phân tán của các diện tích (@sec:vad-morning-test).
- *Ít báo động:* bốn con số với giới hạn ở hai độ lệch chuẩn làm chuông reo ở 17 trong 100 buổi sáng tốt (@ex:vad-false-alarm).
- *Hai mẫu và nhiều nhóm* cho thấy cả độ phân tán và độ chệch trong một biểu đồ. May rủi tạo ra một đám mây tròn, còn những dung dịch chuẩn riêng tạo ra một đám mây dài (@fig:vad-clouds).
- *Năm nhóm* phân tán 2,2 mg/L trong mỗi nhóm và 2,3 mg/L từ nhóm này sang nhóm khác, và năm nhóm là quá ít để chắc chắn về con số thứ hai (@sec:vad-is-there-bias).
- *Khoảng cách giữa các phòng thí nghiệm* tăng khi lượng chất nhỏ đi, gần đúng như trong quy tắc của Horwitz (@eq:vad-horwitz).
- *Bảy thay đổi nhỏ trong tám lượt* cho bảy tác động, và mỗi tác động dùng cả tám kết quả (@law:vad-eight-runs).
- *Sau mỗi tác động có ba cặp nấp.* Kế hoạch cho biết phải nhìn lần thứ hai ở đâu (@sec:vad-hidden-pairs).
- *Một đường chuẩn thẳng là phép thử cho các dung dịch chuẩn.* Một lượng thêm đã biết là phép thử cho mẫu (@eq:vad-recovery).
- *Một chỗ trống trong bài báo* không làm cho con số của nó sai. Nó để ngỏ con số ấy (@sec:vad-detective).

## Các công thức và giới hạn của chúng

| Công thức | Số | Đúng khi |
| ------------------------------ | ------------ | ------------------------------ |
| $u \le \tfrac13 \times$ khoảng cách | @eq:vad-third | quy tắc của chúng tôi; độ phân tán theo đường cong chuẩn và độ chệch nhỏ |
| $T = (a+b)/(2a)$ | @eq:vad-tail | bề rộng đo ở một phần hai mươi chiều cao, một pic không có gì nấp bên dưới |
| $s_\text{in} = s_D/\sqrt2$ | @eq:vad-two-samples | hai mẫu gần giống nhau, độ phân tán của hai mẫu như nhau |
| $s_\text{between}^2 = (s_T^2 - s_D^2)/4$ | @eq:vad-two-samples | một nhóm làm cả hai mẫu lệch đi cùng một lượng |
| $2^{1-0{,}5\log_{10} C}$ phần trăm | @eq:vad-horwitz | quy tắc kinh nghiệm cho nhiều phòng thí nghiệm |
| $E = (\text{tổng ở dấu cộng} - \text{tổng ở dấu trừ})/4$ | @eq:vad-effect | tám lượt, và các tác động cộng được với nhau |
| $R = (\text{có thêm} - \text{không thêm})/\text{lượng thêm}$ | @eq:vad-recovery | lượng thêm được cho vào từ đầu và cư xử như phần còn lại |

## Điều gì hỏng, và cái gì giúp được

| Bạn thấy | Lí do | Cách gỡ |
| --- | --- | --- |
| phương pháp đã đạt mọi phép thử, mà khách hàng không hài lòng | không ai viết câu hỏi ra | trước hết là một danh sách yêu cầu |
| một pic có cái đuôi dài, mỗi tuần dài thêm một chút | cột cũ dần | một biểu đồ của các buổi sáng |
| các diện tích nhảy lên nhảy xuống, thời gian thì ổn định | cái kim hoặc cái van | tráng, tìm chỗ rò, làm lại một lần |
| tuần nào cũng có báo động, mà không có gì hỏng | quá nhiều con số với giới hạn hẹp | ít con số hơn, giới hạn rộng hơn |
| một đám mây dài và mảnh | mỗi phòng thí nghiệm có dung dịch chuẩn riêng | một dung dịch chuẩn cho tất cả |
| một đám mây tròn và rộng | bàn tay, các giọt | tập thêm và đo lặp lại |
| công thức hỏng ở một thành phố khác | một công tắc mà không ai viết ra | bảy thay đổi trong tám lượt |
| $R^2 = 0{,}9999$ và một câu trả lời sai cho trà | mất mát trước khi vào máy | một lượng thêm đã biết ngay từ đầu |

## Kí hiệu

| Kí hiệu | Ý nghĩa và đơn vị | Ở đâu |
| ------------ | -------------------------------------------- | ------------ |
| $u$ | độ không đảm bảo của kết quả, theo đơn vị của kết quả | @eq:vad-third |
| $T$ của một pic | cái đuôi, không có đơn vị; $a$ và $b$ là hai phần của bề rộng | @eq:vad-tail |
| $A$, $B$ | các kết quả của một nhóm cho hai mẫu | @law:vad-two-samples |
| $T$, $D$ | tổng và hiệu của chúng | @law:vad-two-samples |
| $s_\text{in}$, $s_\text{between}$ | độ phân tán trong một nhóm và giữa các nhóm | @eq:vad-two-samples |
| $s_R$ | độ phân tán của các phòng thí nghiệm khác nhau | @eq:vad-horwitz |
| $C$ | phần khối lượng, không có đơn vị | @eq:vad-horwitz |
| $E$ | tác động của một công tắc | @eq:vad-effect |
| $R$ | độ thu hồi, không có đơn vị | @eq:vad-recovery |

## Sáu câu hỏi cho ngày mai

Gập sách lại và trả lời các câu này sau một ngày. Mục trong ngoặc có câu trả lời.

1. Vì sao cùng một phương pháp có thể tốt cho vị thanh tra và vô dụng cho nhà sản xuất? (@sec:vad-three-people)
2. Cánh cửa nào vẫn còn đóng khi giấy chứng nhận nói rằng mọi phép thử đều đạt? (@sec:vad-three-doors)
3. Một dung dịch chuẩn quá loãng dời chấm của một nhóm về phía nào? (@sec:vad-one-chart)
4. Vì sao mỗi tác động trong tám lượt dùng cả tám kết quả? (@sec:vad-eight-runs)
5. Một thay đổi bước sóng đã dời thời gian của một pic. Vì sao bạn không tin điều đó? (@sec:vad-coffee)
6. Phải cho một lượng thêm đã biết vào mẫu lúc nào? (@sec:vad-known-addition)
