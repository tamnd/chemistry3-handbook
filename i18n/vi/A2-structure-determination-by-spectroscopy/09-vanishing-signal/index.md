---
title: Vụ án tín hiệu biến mất
source: content/A2-structure-determination-by-spectroscopy/09-vanishing-signal/index.md
source_hash: 9dd9464a
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:exh-opening {fig=a2-09-opening-empty-chair width=1}
Hai dải phổ của vanillin ở Chương 7, bây giờ có cả đầu bên trái của tờ phổ. Phía trên, trong DMSO có deuterium, có người ngồi ở 10,26. Phía dưới, trong nước nặng, chiếc ghế để trống. Số đo: các bản ghi 597 (do Francisca Jofre, Mark Anderson và John Markley làm) và 343 (do Qiu Cui, Ian Lewis, Francisca Jofre, Mark Anderson và John Markley làm) của BMRB, 500 MHz [@bmrb2026]; chúng tôi lấy trung bình trên từng 0,002 ppm, cắt ngọn các tín hiệu cao và bỏ phần của dung môi.
:::

Phòng thí nghiệm nào đo phổ proton cũng biết một mẹo cũ. Ống đã sẵn sàng, tờ phổ đã in, và có một tín hiệu không ai hiểu. Nhà hoá học bèn cho một giọt nước nặng rơi vào ống, đậy ống lại, lắc rồi đo lần nữa. Tờ phổ mới giống hệt tờ cũ, chỉ trừ một điều: một tín hiệu đã mất.

Không ai mở một liên kết nào của bộ khung. Không ai lấy chất ấy ra. Phổ khối lượng của một mẫu mới vẫn cho thấy cùng một phân tử. Vậy ai đã rời khỏi phòng? Và vì sao mọi người khác vẫn ngồi yên trên ghế?

Bạn đã gặp chuyện này một lần rồi. Ở Chương 7, vanillin đi từ ống này sang ống khác, và ở mép trái của dải phía trên có một từ in màu xám: OH. Chúng tôi chưa nói nó đi đâu. @fig:exh-opening bây giờ cho thấy điều đó. Trong DMSO, một hydrogen trả lời ở 10,26 ppm. Trong nước nặng, ở đó không ai trả lời, và trên cả tờ phổ cũng không có ai trả lời thay nó ở chỗ khác.

::: figure fig:exh-field {fig=a2-09-field-who-left width=1}
Câu hỏi của chương này là một trong mười bốn câu: ai đã rời đi? Một tín hiệu vắng mặt là một manh mối tốt không kém một tín hiệu có mặt.
:::

Chương này nói về những tín hiệu mà bạn không thấy. Bạn sẽ tìm ra một hydrogen nhờ sự vắng mặt của nó. Bạn sẽ gặp những hydrogen đổi phân tử nhiều lần trong một giây, và hai tín hiệu nhập thành một khi ống ấm lên. Từ nhiệt độ mà chúng nhập lại, bạn sẽ đọc ra chiều cao của một ngọn đồi, không cần đồng hồ. Cuối cùng bạn sẽ có một danh sách phép thử cho câu nguy hiểm nhất của cả tập sách: "Ở đó không có."

## Mục tiêu

Sau chương này bạn có thể:

- tìm các hydrogen trên oxygen và nitơ nhờ việc chúng làm, chứ không nhờ chỗ của chúng;
- báo trước một giọt nước nặng lấy đi những tín hiệu nào, và sau đó phổ khối lượng cho thấy gì;
- nói vì sao tín hiệu của một OH không có chỗ cố định, và vì sao nó có khi là một ngọn đồi, có khi là một cái lược sắc nét;
- giải thích vì sao một sự thay đổi nhanh cho một vạch ở chỗ trung bình, và tính một tốc độ từ hai vạch nhập vào nhau;
- đổi tốc độ ấy ra chiều cao của một ngọn đồi;
- nêu năm lí do khác khiến một tín hiệu vắng mặt, và một phép thử cho mỗi lí do.

## Bạn đã sẵn sàng chưa?

Từ Tập P2, bạn cần ý này: proton không bao giờ đứng tự do mà đi từ bạn cặp này sang bạn cặp khác (@sec:pro-never-alone). Cũng từ tập ấy, bạn cần ngọn đồi mà một phản ứng phải vượt qua (@sec:fas-energy-profile), và từ Tập O1, dạng ghế tự lật (@sec:trn-way-of-the-flip). Chương 7 của tập này đã cho bạn diện tích của một tín hiệu, và Chương 8 cho bạn các cái lược.

1. Một acid cho nước proton của mình. Nước trở thành một ion. Ion ấy tên là gì?
2. Một hằng số tốc độ là 20 mỗi giây. Tính trung bình, một phân tử chờ bao lâu?
3. Một nhóm methyl trên một vòng sáu đứng thẳng lên. Sau khi vòng lật, nó đứng ở đâu?
4. Ba tín hiệu có các diện tích 6,1; 4,0 và 2,1. Công thức có mười hai hydrogen. Mỗi tín hiệu có bao nhiêu?

Câu trả lời là: ion oxonium, $\ce{H3O+}$; 1/20 giây, tức 50 ms; chỉ ra phía ngoài; 6, 4 và 2.

## Dự đoán

*N*,*N*-dimethylmethanamide, $\ce{H-CO-N(CH3)2}$, có tên cũ là *N*,*N*-dimethylformamide, và nhiều chai ghi là DMF. Nó có hai nhóm $\ce{CH3}$ trên một nguyên tử nitơ. Ở nhiệt độ phòng, hai nhóm ấy cho mấy tín hiệu: một hay hai? Và trong một ống nóng thì mấy? Hãy viết ra cả hai con số và một lí do. @sec:exh-one-molecule-two-lines có câu trả lời.

::: figure fig:exh-look-first {fig=a2-09-look-here-first width=1}
Hãy nhìn chỗ này trước. Một phân tử ethanol giữa các phân tử nước nặng, bây giờ và một lát sau. Hãy so hai khung, từng nguyên tử một. Hydrogen nào không còn ở chỗ cũ? Và năm hydrogen nào vẫn còn?
:::

@fig:exh-look-first chứa cả chương này. Hãy đặt một ngón tay lên hydrogen ở nguyên tử oxygen rồi đọc tiếp.
