---
title: Bốn alkane từ một tệp số liệu
source: content/A2-structure-determination-by-spectroscopy/04-broken-vase/08-four-alkanes-from-a-file.md
source_hash: 6f206328
translator: agent:vi-2026-12
reviewed_by: ""
---

## Câu hỏi {#sec:frg-file-question}

Bốn chất được đo trên cùng một thiết bị ở Empa, gần Zürich [@empaei2025]. *Bạn có thấy được mạch và nhánh trong các con số không, và bạn sẽ đưa ba pic nào cho quan toà xem?*

Bạn cần giấy kẻ ô, một cây bút chì và một cây thước. Bài này không dùng chất nào, và cũng không ai cần đến chất nào: các phổ là số liệu.

::: lab lab:frg-alkanes (Bốn alkane từ một tệp số liệu) {kind=data data=empa-ei}

Chiều cao tính theo phần trăm của pic cao nhất. Dấu gạch nghĩa là bản ghi không có pic ở đó, hoặc có pic dưới 1.

| Pic ở | Hexane | Heptane | Decane | 2-Methylbutane |
| --- | --- | --- | --- | --- |
| 29 | 34 | 32 | 16 | 29 |
| 42 | 31 | 23 | 15 | 89 |
| 43 | 59 | 100 | 100 | 100 |
| 56 | 74 | 34 | 23 | 24 |
| 57 | 100 | 54 | 90 | 67 |
| 70 | 1 | 36 | 19 | - |
| 71 | 6 | 69 | 50 | 3 |
| 84 | - | - | 17 | - |
| 85 | - | 3 | 27 | - |
| 98 | - | - | 9 | - |
| 99 | - | - | 11 | - |
| 113 | - | - | 6 | - |
| 127 | - | - | - | - |
| ion phân tử | 86: 23 | 100: 31 | 142: 11 | 72: 11 |

1. Vẽ từng phổ: khối lượng về bên phải, chiều cao lên trên. Dùng một màu cho các pic lẻ và một màu khác cho các pic chẵn.
2. Đánh dấu các bước 14 giữa những pic lẻ. Trong phổ nào chúng không theo hình của một mạch thẳng?
3. Với mỗi chất, tìm chiều cao của lần mất 15. Chất nào nổi bật lên?
4. Cắt 2-methylbutane giữa carbon 2 và 3. Hai ion nào có thể hình thành? So sánh chiều cao của chúng với các năng lượng ở @sec:frg-easier. Quy tắc Stevenson có đúng không?
5. Bây giờ thử quy tắc ở chỗ khó hơn. Cắt heptane giữa carbon 3 và 4. Gốc propyl tự do và gốc butyl tự do có giá gần như nhau. Bạn dự đoán 43 cao bao nhiêu so với 57, và bạn thấy gì? Hãy nêu một lí do.
6. Với mỗi chất, chọn ba pic gánh cả vụ án, và viết một câu cho mỗi pic.

:::

::: figure fig:frg-lab-sheet {fig=a2-04-lab-sheet width=1}
Tờ giấy để chép lại, trong đó heptane đã được vẽ làm ví dụ. Bản ghi: Empa trong MassBank, do Begley và những người khác làm, CC BY.
:::

## So sánh {#sec:frg-file-compare}

*Các bước.* Hexane, heptane và decane có các pic lẻ ở 29, 43, 57, 71 và cứ thế tiếp tục, với đỉnh của hàng rào lượn đều, và chiếc cọc cạnh ion phân tử thì thiếu hoặc rất nhỏ. 2-Methylbutane có cùng những số ấy, vì 43 và 57 ở đâu cũng như nhau. Khác nhau là ở *hình dáng*.

*Lần mất 15.* Đó là 71 ở hexane (6), 85 ở heptane (3), 127 ở decane (không có gì) và 57 ở 2-methylbutane (67). Một trong bốn chất nổi bật lên gấp mười lần, và đó là chất có nhánh.

*Quy tắc.* Vết cắt giữa carbon 2 và 3 của 2-methylbutane cho $\ce{(CH3)2CH+}$ ở 43 hoặc $\ce{C2H5+}$ ở 29. Ion thứ nhất tốn 7,37 eV, ion thứ hai tốn 8,12 eV. Chiều cao là 100 và 29. Quy tắc đúng.

*Chỗ khó hơn.* Ở heptane, 43 có 100 và 57 có 54. Nếu hai mảnh có giá gần như nhau thì đáng lẽ hai cột phải cao gần bằng nhau. Có hai lí do làm cho cột của mảnh nhỏ cao hơn, và cả hai đều có trong chương này. Ion 57 có thể vỡ thêm lần nữa. Và 43 cũng ra từ những mảnh lớn hơn, chẳng hạn khi 71 mất $\ce{C2H4}$. Một chiều cao là tổng của nhiều con đường. Vậy hãy dùng quy tắc cho một vết cắt, và đừng thử tính chiều cao bằng nó.

*Ba pic.* Với 2-methylbutane, chúng tôi sẽ lấy 72 (khối lượng), 43 (pic cơ sở, vết cắt ở chỗ phân nhánh) và 57 (M trừ 15 cao). Với hexane là 86, 57 và pic 71 nhỏ. Với heptane là 100, 43 và pic 85 bé tí. Với decane là 142, 43 và chỗ *trống* ở 127. Ở các mạch thẳng, nhân chứng thứ ba là một pic hầu như không có. Một đồng nghiệp có thể phản đối: pic vắng mặt là manh mối yếu. Người ấy nói đúng. Với ba chất này, chúng tôi sẽ hỏi thêm một phổ carbon (Chương 6).

## Thay đổi một điều {#sec:frg-file-change}

WebBook có octane, khối lượng 114, đo trên một thiết bị khác: 43 (100), 57 (33), 71 (20), 85 (26) và 114 (6) [@linstrom2026]. Trước khi đọc tiếp: chiếc cọc thiếu ở số nào, và sự vắng mặt của nó nói gì?

Nó ở 99, tức là mất 15. Sự vắng mặt ấy hợp với một mạch thẳng. Bây giờ giả sử một người lạ đưa cho bạn một phổ cũng có khối lượng 114 và có pic 99 (60). Nó làm bạn nhớ đến nghi phạm nào của @lab:frg-alkanes, và bạn sẽ viết gì vào báo cáo? Một câu là đủ, và trong câu ấy không nên có chữ "chứng minh".
