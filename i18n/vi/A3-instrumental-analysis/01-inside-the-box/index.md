---
title: Bên trong cái hộp
source: content/A3-instrumental-analysis/01-inside-the-box/index.md
source_hash: ebb14414
translator: agent:vi-2026-12
reviewed_by: ""
---

Hai phòng thí nghiệm đo cùng một chai nước. Họ muốn biết trong nước có bao nhiêu chất màu xanh lam. Mỗi bên có một cái máy chiếu ánh sáng qua chai và in ra xem chai tối đến mức nào. Màn hình thứ nhất ghi 0,2134. Màn hình thứ hai ghi 0,2. Cái máy thứ nhất đắt gấp bốn mươi lần cái thứ hai (@fig:ins-opening).

::: figure fig:ins-opening {fig=a3-01-opening-two-screens width=1}

Một cái chai và hai cái máy. Cái chai, hai cái máy và các con số của chúng là một mô hình, do chúng tôi đặt ra cho chương này.

:::

*Con số nào biết nhiều hơn về chất màu?* Phần lớn mọi người trỏ vào con số thứ nhất, vì nó có bốn chữ số. Trước khi làm như họ, hãy hỏi mỗi cái máy thêm một câu. Nếu trong chai chỉ có nước thì nó sẽ nói gì?

Cả hai phòng thí nghiệm đều chưa hỏi câu ấy. Đến giờ ta có hai con số và chưa có câu trả lời nào. Câu trả lời đến ở cuối @sec:ins-into-a-blank. Trên đường đi, bạn mở cái hộp ra. Một con số trên màn hình trông như một tính chất của nước, như thể có người đã đọc nó ngay trên cái chai. Thật ra nó được làm ra, từng bước một, bước này nối bước kia. Ánh sáng thành dòng điện, dòng điện thành điện áp, và điện áp thành một hàng chữ số. Bước nào cũng có thể làm mất một phần của thông điệp, có thể thêm vào thứ gì đó của riêng mình, và có thể bẻ cong nó. Khi biết các bước ấy, bạn biết các chữ số đáng giá bao nhiêu.

Bạn có sẵn một ví dụ hay trong túi. Giả sử một nửa tờ giấy nhận được lượng ánh sáng gấp đôi nửa kia. Một cái điện thoại chụp tờ giấy, và một chương trình đọc bức ảnh. Nửa sáng có con số 255, nửa tối có con số 188. Ánh sáng gấp đôi, mà con số thì không gấp đôi! Có thứ gì đó trong hộp đã bẻ cong nó, và làm thế một cách có chủ ý.

::: figure fig:ins-three-views {fig=a3-01-three-views-reading width=1}

Một số đọc, nhìn theo ba cách. Điều bạn thấy: một cốc nước màu xanh lam trước một cái đèn. Điều xảy ra bên trong: các phân tử chất màu lấy đi một phần photon, số còn lại đi tiếp. Điều người ta viết ra: một con số, không để lại dấu vết nào của con đường nó đã đi.

:::

## Mục tiêu

Sau chương này bạn có thể:

- cắt bất cứ cái máy đo nào thành năm cái hộp, và nói được một lỗi nằm ở hộp nào;
- tính dòng điện mà một dòng ánh sáng gây ra trong đầu dò;
- nói được khi nào bộ số hoá quá thô đối với một tín hiệu, và phải làm gì;
- đổi một giá trị trong bức ảnh thành phần ánh sáng;
- tìm ra phần thẳng và chỗ chạm trần của thang đo trong một bản ghi;
- nói được máy sẽ chỉ gì khi không có chất cần đo, và một mẫu trắng tốt phải chứa những gì.

## Bạn đã sẵn sàng chưa?

1. Một photon của ánh sáng xanh lục có bước sóng \qty{500}{nm}. Photon này và một photon \qty{700}{nm}, photon nào có nhiều năng lượng hơn?
2. Một cái cốc cho một phần mười ánh sáng đi qua. Độ hấp thụ của nó là bao nhiêu?
3. Mẫu trắng có những gì, và không có gì?
4. Một dòng điện một ampe chạy trong một giây. Bao nhiêu điện tích đã đi qua?
5. Một đường chuẩn có độ dốc 0,040 cho mỗi mg/L. Độ dốc ấy cho bạn biết điều gì?

Ở câu 1 là photon \qty{500}{nm}: năng lượng của một photon là $hc/\lambda$ (@law:lin-photon). Ở câu 2 là 1,00, vì $A = -\log_{10} 0{,}1$ (@def:bee-transmittance). Ở câu 3, mẫu trắng có mọi thứ mà mẫu có, trừ chất bạn đang tìm (@def:tru-blank). Ở câu 4 là một culông, theo định nghĩa của ampe. Ở câu 5, độ dốc cho biết số đọc tăng bao nhiêu khi nồng độ tăng \qty{1}{mg/L} (@sec:cal-five-and-blank). Nếu câu 2 khó, hãy đọc lại @sec:bee-blank trước khi đến @sec:ins-the-question.

## Dự đoán

Trong tệp của một bức ảnh, một mảng có giá trị 200 và một mảng khác có giá trị 100. Hai mảng nhận ánh sáng từ cùng một cửa sổ. Ánh sáng đến từ mảng thứ nhất nhiều hơn đến mức nào? Đúng gấp đôi, chưa đến gấp đôi, hay hơn bốn lần? Hãy viết ra dự đoán của bạn. Câu trả lời nằm ở @sec:ins-phone-bends.
