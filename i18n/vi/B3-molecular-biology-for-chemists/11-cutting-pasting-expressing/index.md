---
title: Cắt, dán, biểu hiện
source: content/B3-molecular-biology-for-chemists/11-cutting-pasting-expressing/index.md
source_hash: 1888cbbd
translator: agent:vi-2026-12
reviewed_by: ""
---

Có những vi khuẩn mang một protein cắt DNA làm đôi. Nó không cắt ở đâu cũng được. Nó tìm sáu chữ, GAATTC, và nó cắt ở đó chứ không ở chỗ nào khác. Đây là một vũ khí tốt để chống virus, vì một virus chui vào chẳng là gì khác ngoài một sợi DNA dài.

Nhưng chính con vi khuẩn cũng đầy DNA. Văn bản của nó có 4,6 triệu chữ. Sáu chữ liền nhau thì không nhiều, và do ngẫu nhiên, GAATTC phải có mặt trong đó khoảng một nghìn lần. Mỗi chỗ như thế là một chỗ để cắt. *Vì sao vi khuẩn không tự cắt mình ra từng mảnh?*

::: figure fig:gtl-opening {fig=b3-11-opening-a-thousand-places width=1}
Vòng DNA của một con vi khuẩn, với các dấu ở những nơi có sáu chữ ấy. Cái kéo nằm ngay trong cùng tế bào, suốt ngày đêm.
:::

Con người đã mượn cái kéo này. Cùng với một protein thứ hai khép lại vết cắt, nó đã thay đổi những gì nhà hoá học có thể làm với một gen. Cho đến năm 1982, mọi insulin mà người ta dùng đều lấy từ tuyến của lợn và bò [@wikipediainsulinmedication2026]. Insulin của lợn khác của chúng ta ở một amino acid trong số 51. Rồi một con vi khuẩn làm ra insulin của chúng ta, với cả 51 amino acid đúng thứ tự. Nó chưa bao giờ nhìn thấy một con người. *Người ta đã đưa cho nó một văn bản.*

::: figure fig:gtl-three-views {fig=b3-11-three-views-scissors width=1}
Một nhát cắt trong ba cách nhìn. Mắt thấy các vạch trong một tấm gel, mỗi vạch là một đám đông gồm những mảnh dài bằng nhau. Phân tử là một protein giữ mạch kép từ cả hai phía. Trên giấy là một con số: một chỗ trong 4096.
:::

Chương này nói về hoá học và lịch sử của ý tưởng ấy. Nó không phải sách hướng dẫn cho phòng thí nghiệm. Chúng tôi không nêu tên dụng cụ nào bán trên thị trường, và ở đây không có lượng, không có thời gian và không có các bước làm.

## Mục tiêu

Học xong chương này, bạn có thể:

- tính xem một từ sáu chữ có mặt bao nhiêu lần trong một bộ gen, và nói có thể tin con số ấy đến đâu;
- ghép các đầu mà một nhát cắt để lại, và nói ligase làm được gì mà các cặp chữ không làm được;
- kể câu chuyện từ năm 1970 đến năm 1982 cùng những nỗi băn khoăn của nó;
- nói vì sao hai chuỗi của insulin được làm riêng;
- nói vì sao một con vi khuẩn đọc được gen của người, và nó thất bại ở đâu.

## Bạn đã sẵn sàng chưa?

1. Một mạch bị đứt ở một chỗ, bên trong một mạch kép. Không thiếu chữ nào. Hai nhóm nào đứng ở hai bên chỗ đứt, và enzyme nào nối chúng lại?
2. Hai trạng thái khác nhau $\Delta G^\circ = \qty{-5.9}{kJ/mol}$ ở 37 °C. Hằng số cân bằng lớn bao nhiêu?
3. Intron là gì, và tế bào người bỏ nó ra khi nào?

Câu trả lời như sau. Ở câu 1, một bên là nhóm OH 3′ và bên kia là một phosphate ở carbon 5′, và DNA ligase nối chúng lại (@sec:rpl-seams). Ở câu 2, đó là $\mathrm{e}^{5{,}9/2{,}58} = 10$ (@sec:dhm-share-of-errors). Ở câu 3, intron là một đoạn của gen được chép sang RNA rồi bị cắt bỏ, trước khi lời nhắn rời khỏi nhân (@sec:rnp-five-pieces).

## Dự đoán

Một enzyme cắt ở một từ sáu chữ. Gen insulin có 1431 chữ. Bạn dự đoán có bao nhiêu nhát cắt: không nhát nào, một, bốn hay hai mươi?

Hãy viết ra điều bạn đoán và một lí do. Bạn sẽ tìm thấy câu trả lời ở @ex:gtl-one-in-4096, và một điều bất ngờ ở @ex:gtl-count-in-our-gene.
