---
title: Ghi chú
source: content/A3-instrumental-analysis/03-the-smallest-amount/notes.md
source_hash: 44f8740f
translator: agent:vi-2026-12
reviewed_by: ""
---

## Những từ mỗi sách dùng một khác

::: note {for=teachers}
Các từ của chương này không được dùng như nhau ở mọi nơi, và chuyện ấy gây ra nhiều rắc rối.

- *Giới hạn phát hiện* trong chương này là một lời hứa: 3,29 lần độ phân tán. Trong A1 (@def:cal-detection-limit), nó là ba lần độ phân tán, và một mẫu có đúng lượng ấy bị bỏ sót trong một nửa số lần khi cái vạch đứng ở cùng độ cao.
- *Giới hạn phát hiện của phương pháp* trong quy định của Hoa Kỳ là một cái vạch cho số đọc, với 1 phần trăm báo động giả [@epamdl2026]. Chúng tôi nói vậy dựa trên lời văn của chính quy định.
- Bản hướng dẫn về thuốc cho $3{,}3\,\sigma/S$ làm giới hạn phát hiện và $10\,\sigma/S$ làm giới hạn định lượng, trong đó $\sigma$ là một độ phân tán và $S$ là độ dốc [@fdaq2r22024]. Một cuốn giáo trình đọc miễn phí dùng hệ số 3 và cũng giải thích hai loại sai [@harveylimit2026].

Nếu bạn dạy chương này, hãy cho lớp đi săn các giới hạn trong tờ thông số của máy và hỏi từng cái: vạch hay lời hứa?
:::

::: note {for=teachers}
Có thể chơi trò hai ngọn đồi và một cái vạch ngay trên bàn. Một người rút các con số từ một túi mẫu trắng, một người khác rút từ một túi "có một ít". Cả lớp chỉ thấy con số và phải hô "tín hiệu" hoặc "không có gì". Sau ba mươi lần hô, hai túi được mở ra, và bốn ô của @fig:det-four-fields có số đếm của chúng. Chưa ai thử trò chơi này.
:::

## Các con số của chúng tôi

- **Cái máy mô hình** có mẫu trắng 40 đơn vị, độ phân tán 2 và độ dốc 4 đơn vị cho mỗi µg/L. Nó do chúng tôi đặt ra. Các số đọc của nó tròn đến một phần mười và đến từ một chương trình có hạt giống cố định. Chúng tôi đã tìm một danh sách hai mươi mẫu trắng trong đó có một mẫu cao hơn vạch, vì một danh sách như thế là trường hợp hay gặp, và bài có nói ra điều này.
- **Các phần của đường cong hình chuông** và các hệ số của Student do chúng tôi tính bằng một chương trình cộng diện tích dưới các đường cong. Các giá trị cho 99 phần trăm đã được so với bảng trong quy định của Hoa Kỳ [@epamdl2026], và chúng khớp ở mọi chữ số được in với 7, 10, 50 và 100 lần đo lặp.
- **Độ phân tán của một độ phân tán** (0,45 đến 1,55 với bảy mẫu trắng) lấy từ đường cong khi bình phương với sáu bậc tự do. Mỗi đầu cắt đi 2,5 phần trăm.
- **Đường cong của giới hạn theo ánh sáng** trong @fig:det-light là một mô hình có một công thức: nhiễu là $\sqrt{r^2 + N + (fN)^2}$ với ánh sáng gồm $N$ electron, trong đó $r = 100$ và $f = 0{,}001$. Một µg/L lấy đi một phần nghìn ánh sáng.
- **Các giới hạn của máy plasma** lấy từ Phương pháp 200.7 của Cơ quan Bảo vệ Môi trường Hoa Kỳ, bản năm 2001 [@epamethod2001]. Chính cơ quan ấy gọi các giới hạn của máy là ước tính và chỉ để tham khảo. Chúng bằng ba lần một độ phân tán. Với cái vạch ở 1,645, một mẫu ở đúng giới hạn như thế bị bỏ sót trong 9 trên 100 trường hợp, chứ không phải 5. Các tệp nằm trong `data/A3/method-200-7`.
- **Các giá trị hướng dẫn** cho sắt, manganese và đồng là về màu, vị và vết bẩn [@epasecondary2026]. Các quốc gia khác có những giá trị khác, và về sức khoẻ thì có những trang khác. Chương này không phán xét thứ nước nào.
- **Bài thực hành** là một phép tính với hai con số do chúng tôi đặt ra, và chúng được ghi ở phía trên bảng của bài. Chưa có người nào làm bài thực hành này.

## Điều chúng tôi không đọc được

Ý tưởng về hai độ cao, một cho số đọc và một cho lời hứa, thường được cho là bắt đầu từ một bài báo của Lloyd Currie năm 1968. Chúng tôi không mở được bài báo ấy, nên chúng tôi không trích dẫn nó, và chúng tôi không nói ai là người đầu tiên.

## Một câu hỏi còn mở

Bạn làm gì với một mẫu không có mẫu trắng? Vỏ một quả cam, không khí phía trên cánh đồng, lá của một cái cây: chẳng có quả cam nào mà trong đó không có gì. Các phòng thí nghiệm lấy nước tinh khiết thay vào, hoặc lấy một quả cam có càng ít chất ấy càng tốt, hoặc nhìn vào nhiễu ở cạnh pic. Mỗi lời đáp ấy trả lời một câu hỏi hơi khác nhau. Chương 12 sẽ quay lại chuyện này.

## Chương này dẫn đến đâu

Máy quang phổ của Chương 4 có giới hạn nhờ bài thực hành của chương này. Trong Chương 12 bạn tìm ra mẫu trắng lấy sắt của nó từ đâu, và trong Chương 13 một bảng so sánh các máy, trong đó giới hạn là một trong nhiều cột. Cách lấy giới hạn từ độ phân tán của một đường chuẩn thuộc về A1 (@eq:cal-limit). Những lượng vết quan trọng cho sức khoẻ là chủ đề của E2 và E3, còn chứng cứ trước toà là chuyện của A10.

## Hãy trò chuyện

1. Một xét nghiệm tìm bệnh hiếm báo động giả với 1 người khoẻ mạnh trong 100. Nó được dùng cho một triệu người, và mười người trong đó có bệnh. Bao nhiêu báo động là thật? Bạn có làm việc ấy không?
2. "Không có lượng nào là an toàn, vậy giới hạn phải bằng 0." Một phòng thí nghiệm có kiểm tra được một đạo luật có câu này không?
3. Bản báo cáo của bạn viết "không phát hiện". Điều đầu tiên bạn hỏi qua điện thoại là gì?
