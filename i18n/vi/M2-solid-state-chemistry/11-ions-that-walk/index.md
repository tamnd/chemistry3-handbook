---
title: Những ion biết đi
source: content/M2-solid-state-chemistry/11-ions-that-walk/index.md
source_hash: c78fa92a
translator: agent:vi-2026-12
reviewed_by: ""
---

Vào những năm 1830, Michael Faraday đặt một mẩu chì fluoride (florua) rắn vào giữa hai dây của một bộ pin. Nó "chặn dòng điện lại". Rồi ông làm nóng mẩu ấy, và nó bắt đầu dẫn điện "trước khi trông thấy nó nóng đỏ dưới ánh sáng ban ngày" [@faraday1849]. Nó chưa nóng chảy. Trong nó không có kim loại, và ông biết rằng muối dẫn điện khi lỏng chứ không phải khi rắn. *Cái gì đi xuyên qua một chất rắn?*

::: figure fig:hop-opening {fig=m2-11-opening-note-of-faraday width=1}
Lời của Faraday năm 1838, và điều ông thấy. Đồng hồ đo cho thấy có dòng điện chạy qua mẩu chất nóng, dù nó vẫn còn rắn.
:::

Chì fluoride là chất độc, bụi và hơi của nó cũng vậy [@atsdrlead2020]. Ở đây nó là một câu chuyện, không phải thứ để làm thử.

Phải mất gần một trăm năm mới có câu trả lời. Các ion biết đi. Chúng rời chỗ của mình, hết cú nhảy này đến cú nhảy khác, xuyên qua một tinh thể vẫn nguyên vẹn. Trong phần lớn chất rắn, việc ấy chậm chạp. Nhưng hãy nhìn silver iodide (bạc iođua). Ở 140 °C nó dẫn điện kém. Ở 150 °C nó dẫn tốt hơn nước biển, mà nó vẫn là chất rắn. Các ion iodide của nó đứng yên ở chỗ mình, còn các ion bạc chạy giữa chúng như trong một chất lỏng.

::: figure fig:hop-three-views {fig=m2-11-three-views-silver-iodide width=1}
Silver iodide nhìn từ ba phía. Con số bên phải cho biết cú nhảy vọt ở 147 °C lớn bao nhiêu [@wikipediafastion2026].
:::

Chương này đi từ một cú nhảy đến cả một dòng điện. Bạn bắt đầu với một ion duy nhất và một ngọn đồi năng lượng. Bạn đếm các cú nhảy của nó, rồi hỏi tất cả những cú nhảy ấy dẫn đến đâu. Cuối cùng, bạn giải thích được vì sao có những chất rắn dẫn điện bằng ion, và một miếng gốm nóng trong xe hơi đo oxygen như thế nào.

Chương này kể các ion chuyển động ra sao và người ta đã tìm ra điều đó thế nào. Nó không kể cách làm ra một chất rắn như thế, và ở đây không có gì để đem đun nóng.

## Mục tiêu

Sau chương này bạn có thể:

- tính một ion nhảy bao nhiêu lần trong một giây, khi biết ngọn đồi của nó và nhiệt độ;
- đi từ các cú nhảy đến hệ số khuếch tán, và nói một chỗ trống đi được bao xa trong một giờ;
- đi từ hệ số khuếch tán đến độ dẫn điện, và ngược lại;
- nói một chất dẫn ion nhanh khác một hạt muối ở ba điều nào;
- tính điện áp của một cảm biến oxygen từ hai áp suất;
- nhìn hình vẽ của một bộ khung và xét xem ion có chạy qua được không.

## Bạn đã sẵn sàng chưa?

1. Trong một tinh thể muối ở 1000 K, cứ 10 000 chỗ của sodium thì có một chỗ trống. Còn chỗ nào khác phải trống, để tinh thể không có điện tích?
2. Một phản ứng có năng lượng hoạt hoá. Khi năng lượng ấy tăng gấp đôi, hằng số tốc độ thay đổi ít hay nhiều?
3. Một người tung đồng xu, rồi bước một bước sang phải hoặc sang trái. Sau 100 lần tung, người ấy cách điểm xuất phát bao xa, tính theo khoảng cách điển hình?
4. Một electronvolt cho mỗi hạt là 96,5 kJ cho một mol. Vậy 0,80 eV là bao nhiêu kJ/mol?

Đây là các câu trả lời. Câu 1: có đúng từng ấy chỗ của chloride bị trống (@def:vac-schottky). Câu 2: hằng số giảm rất nhiều, vì năng lượng nằm trong số mũ (@law:fas-arrhenius). Câu 3: khoảng 10 bước, tức căn bậc hai của 100 (@thm:stw-square-root). Câu 4: 77,2 kJ/mol.

Nếu câu 3 làm bạn ngạc nhiên, hãy đọc trước về chuyến đi không có kế hoạch trong Tập T2 (@def:stw-random-walk). Mục 11.2 dựa vào nó.

## Dự đoán

Trong một tinh thể muối ở 1000 K, một chỗ trống nhảy khoảng một tỉ lần trong một giây. Sau một giờ, nó cách điểm xuất phát bao xa?

1. Khoảng một mét.
2. Khoảng một milimét.
3. Nó vẫn ở trong cùng một ô mạng của tinh thể.

Hãy viết dự đoán của bạn ra, kèm một lí do. Câu trả lời ở @sec:hop-hour.
