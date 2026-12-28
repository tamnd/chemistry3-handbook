---
title: Bên trong cái máy
source: content/P5-molecular-spectroscopy/12-inside-the-instrument/index.md
source_hash: 36a89074
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:ftr-opening {fig=p5-12-opening-raw-signal width=1}
Đây là cái mà một máy đo hồng ngoại ghi lại khi hydrogen chloride đứng trong chùm sáng của nó. Đường trên là toàn bộ tín hiệu, và ở đường dưới, chính tín hiệu ấy được phóng to một nghìn lần. Tính ra từ vị trí đo được của các vạch [@plyler1960, Table 9] và từ một thanh nóng đỏ. Không cái máy nào ghi ra nó.
:::

Ở Chương 5 bạn đã đọc dải của hydrogen chloride: hai dãy vạch mảnh, một chỗ khuyết ở giữa, và bên cạnh mỗi vạch là một vạch sinh đôi nhỏ. Bạn đã đo một liên kết bằng dải ấy. (Chất khí này làm cay mắt và rát phổi. Trong chương này nó chỉ là những con số.)

Bây giờ hãy nhìn hình. Đó vẫn là chất khí ấy trong ánh sáng ấy. Nhưng lần này bạn thấy cái mà đầu dò thấy, trước khi có máy tính nào đụng đến. Có một cú vọt cao. Bên cạnh nó đường gần như nằm phẳng, và chỉ khi phóng to một nghìn lần, bạn mới thấy những gợn sóng nhỏ, lộn xộn. Các vạch đâu? Các vạch sinh đôi đâu? Chẳng có gì trong đó trông giống một phổ.

Vậy mà *mọi thứ* đều ở trong ấy. Từng vạch của dải, từng vạch sinh đôi, vị trí của chúng đến một phần trăm của một số sóng: tất cả nằm trong những gợn sóng nhỏ này. Cái máy hoàn toàn không đo phổ. Nó đo cái này, và một phép cộng làm nốt phần còn lại.

Bản thân cái máy thì đơn giản đến gần như quá mức. Nó có một thanh nóng đỏ, một tấm chia ánh sáng làm hai, hai tấm gương và một đầu dò. Đầu dò không phân biệt được màu này với màu kia. Nó chỉ nói có bao nhiêu ánh sáng, của mọi màu gộp lại. Một trong hai tấm gương dời đi khoảng hai xentimét. Chỉ có thế. Làm sao từ đó lại ra một phổ có sáu mươi nghìn điểm?

Bạn đã có một phần câu trả lời. Ở F1 Chương 10, bạn tách một tiếng ù thành các nốt của nó, chỉ bằng một phép nhân và một phép cộng (@def:wav-fourier). F5 Chương 7 dạy máy tính làm việc ấy. Còn thiếu mảnh ở giữa: ánh sáng dao động nhanh quá sức mọi đầu dò, vậy ai biến nó thành một tiếng ù mà người ta ghi lại được? Một tấm gương. Chương này nói về tấm gương ấy. Nó đi xa bao nhiêu quyết định phổ của bạn mịn đến đâu, và nó đi bao nhiêu lần quyết định bạn tin được phổ đến đâu.

## Mục tiêu

Sau chương này bạn có thể:

- nói một màu duy nhất trở thành cái gì khi gương di chuyển;
- tách bằng tay một tín hiệu gồm ba màu;
- nói gương phải đi xa bao nhiêu để tách hai vạch đứng sát nhau;
- nói cần bao nhiêu lượt quét để có một mức nhiễu cho trước;
- đánh giá một phổ qua các cài đặt của nó, và tìm ra nó đã hỏng ở chỗ nào.

## Bạn đã sẵn sàng chưa?

1. Một nốt 5 Hz và một nốt 6 Hz bắt đầu cùng nhịp. Sau bao lâu chúng lại cùng nhịp? (@sec:wav-beats)
2. Bạn nhân một bản ghi có 100 vòng trọn với một cosin quay 101 vòng trong cùng thời gian ấy, rồi cộng các tích lại. Kết quả là khoảng bao nhiêu? (@sec:wav-mean)
3. Một sóng trong một xentimét là 1 cm⁻¹. Một sóng của ánh sáng 2000 cm⁻¹ dài bao nhiêu?
4. Hai lí do nào có thể làm một vạch của chất khí rộng hơn 0,01 cm⁻¹ ở áp suất thường? (Chương 10)

Câu trả lời là: sau 1 s, một chia cho hiệu số; gần bằng 0, vì các tích triệt tiêu nhau; 5 µm; các cuộc gặp của phân tử, và một cái máy không đủ sắc. Nếu câu trả lời thứ hai làm bạn ngạc nhiên, hãy đọc lại @sec:wav-mean một lần nữa. Cả mục thứ ba của chương này chỉ là một ý ấy.

## Dự đoán

Các vạch của một chất khí đứng như răng của một chiếc lược. Ở chất khí này các răng cách nhau 4 cm⁻¹, ở chất khí kia chỉ 2 cm⁻¹. Với chất khí thứ hai, gương phải đi *xa gấp đôi*, đi *nửa quãng đường*, hay đi xa như trước nhưng *chậm hơn*?

Hãy viết ra câu trả lời của bạn và một câu bảo vệ nó. @sec:ftr-out-of-step có câu trả lời của chúng tôi.
