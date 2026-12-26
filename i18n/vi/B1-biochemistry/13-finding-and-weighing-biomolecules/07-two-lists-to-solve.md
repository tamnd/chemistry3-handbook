---
title: Hai danh sách để giải
source: content/B1-biochemistry/13-finding-and-weighing-biomolecules/07-two-lists-to-solve.md
source_hash: 8613793e
translator: agent:vi-2026-12
reviewed_by: ""
---

Hai bài thực hành này cần một cây bút chì và một máy tính bỏ túi. Các con số trong những cột đầu trông như số đo. Chúng không phải là số đo: một chương trình đã tính chúng từ các trình tự thật và thêm vào mỗi số một sai số nhỏ, cỡ sai số của một máy tốt. Chúng tôi nói ra vì bạn nên biết điều đó về mọi con số mà bạn nhận được. Chưa có người nào làm các bài thực hành này.

::: lab lab:wgh-lysozyme-peaks (Bốn cầu nối đã đóng chưa?) {kind=data data=B1/lysozyme-peaks}

**Câu hỏi.** Chuỗi lysozyme của trứng gà có tám cysteine [@uniprotlysozyme2026]. Nếu cysteine nào cũng giữ nguyên tử hydrogen của mình thì khối lượng trung bình của protein là 14 313,18. Mỗi cầu nối đóng lại lấy đi hai nguyên tử hydrogen, cả hai nặng 2,016. Protein trong ống có bao nhiêu cầu nối?

Đây là sáu pic của một họ. Chiều cao không có đơn vị. Nó chỉ cho biết pic nào mạnh.

| Pic | $m/z$ | Chiều cao |
| --- | --- | --- |
| a | 1789,12 | 8 |
| b | 1590,45 | 42 |
| c | 1431,44 | 93 |
| d | 1301,51 | 85 |
| e | 1193,09 | 32 |
| f | 1101,35 | 5 |

1. *Đoán trước đã.* Bốn cầu nối làm khối lượng đổi khoảng 8 trên 14 000. Theo bạn, có thấy được điều đó với những con số này không? Hãy viết ra có hoặc không.
2. *Tìm một điện tích.* Lấy pic b và pic c rồi dùng @eq:wgh-charge.
3. *Cho mỗi pic điện tích của nó.* Hai pic cạnh nhau hơn kém nhau một.
4. *Tính khối lượng từ mỗi pic* bằng @eq:wgh-mz, với hai chữ số sau dấu phẩy.
5. *Lấy trung bình,* và xem sáu giá trị cách nó bao xa.
6. *Quyết định.* Tính khối lượng khi có không, một, hai, ba và bốn cầu nối. Con số nào khớp?

| Pic | Điện tích | Khối lượng |
| --- | --- | --- |
| a | | |
| b | | |
| c | | |
| d | | |
| e | | |
| f | | |

:::

## Hãy so sánh: các cầu nối {#sec:wgh-compare-bridges}

*Điện tích.* $z_b = (1431{,}44 - 1{,}0073)/(1590{,}45 - 1431{,}44) = 1430{,}43/159{,}01 = 9{,}00$. Vậy b có 9 proton, c có 10, a có 8, và f có 13.

*Các khối lượng* là 14 304,90; 14 304,98; 14 304,33; 14 305,53; 14 304,99 và 14 304,46. Trung bình là 14 304,87, và các giá trị nằm quanh nó, cách chừng 0,4.

*Các ứng viên* là 14 313,18 khi không có cầu nối nào, 14 311,16 khi có một, 14 309,15 khi có hai, 14 307,13 khi có ba và 14 305,12 khi có bốn. Trung bình cách ứng viên cuối 0,25 và cách ứng viên ngay trước đó 2,3. Cả bốn cầu nối đều đã đóng.

*Bạn đã làm được gì.* Bạn đã thấy tám nguyên tử hydrogen bị thiếu trong một phân tử có gần hai nghìn nguyên tử. Không pic đơn lẻ nào phải tốt hơn một phần mười nghìn. Và bạn *không* thấy cysteine nào giữ cysteine nào. Khối lượng đếm các cầu nối, và không nói gì về chỗ của chúng.

## Thay đổi một thứ: các cầu nối {#sec:wgh-change-bridges}

Có người mở tất cả các cầu nối trước khi đo, rồi sau đó một nguyên tử oxygen ngồi lên một methionine của mỗi phân tử. Như thế là thêm 15,995. Bây giờ pic c đứng ở đâu? Bạn có phân biệt được protein này với một protein có các cầu nối đóng và *không có* oxygen, chỉ bằng pic c mà không cần các pic khác, nếu máy của bạn chắc đến 0,1 không?

::: lab lab:wgh-ubiquitin-pieces (Ubiquitin của ai?) {kind=data data=B1/ubiquitin-pieces}

**Câu hỏi.** Ubiquitin là một trong những protein ít thay đổi nhất mà ta biết. Giữa bạn và một tế bào men, chỉ có ba trong 76 gốc của nó khác nhau. Một danh sách mười hai khối lượng có phân biệt được hai bên không? Ứng viên thứ ba là một cây nhỏ, cải Arabidopsis.

Người ta đã cắt protein bằng trypsin. Mỗi mảnh mang một proton, và các khối lượng là của những đồng vị nhẹ nhất.

| | | | |
| --- | --- | --- | --- |
| 133,055 | 234,153 | 288,205 | 503,280 |
| 519,314 | 648,412 | 717,351 | 781,425 |
| 1039,516 | 1067,617 | 1081,554 | 1763,889 |

Những mảnh này giống nhau ở cả ba sinh vật: GG 133,061; LR 288,203; IQDK 503,282; TLTGK 519,314; LIFAGK 648,408; QLEDGR 717,353; MQIFVK 765,433; EGIPPDQQR 1039,517 và ESTLHLVLR 1067,621. Ba mảnh thì khác nhau [@uniprotubiquitin2026]:

| Mảnh | Người | Men bánh mì | Cải Arabidopsis |
| --- | --- | --- | --- |
| ngắn | AK 218,150 | SK 234,145 | AK 218,150 |
| vừa | TLSDYNIQK 1081,552 | TLSDYNIQK 1081,552 | TLADYNIQK 1065,558 |
| dài | TITLEVEPSDTIENVK 1787,927 | TITLEVESSDTIDNVK 1763,891 | TITLEVESSDTIDNVK 1763,891 |

1. *Đánh dấu* mọi khối lượng trong danh sách thuộc về một mảnh mà cả ba đều có. Cho phép lệch 0,02 về mỗi phía.
2. *Còn lại gì?* Hãy so chúng với bảng thứ hai.
3. *Gọi tên sinh vật.* Bao nhiêu khối lượng của bạn quyết định được chuyện này? Bao nhiêu khối lượng không nói gì?
4. *Vẫn còn một khối lượng không có mảnh.* Đó là khối lượng nào? Hãy tìm một mảnh nhẹ hơn nó 15,995, tức là khối lượng của một nguyên tử oxygen.

:::

## Hãy so sánh: mười hai mảnh {#sec:wgh-compare-pieces}

*Chung cho cả ba* là tám khối lượng: 133,055; 288,205; 503,280; 519,314; 648,412; 717,351; 1039,516 và 1067,617. Chúng nói rằng đó là một ubiquitin, và không nói của ai.

*Cái gì quyết định.* 1763,889 là TITLEVESSDTIDNVK, vậy nó không phải của người. 1081,554 là TLSDYNIQK, vậy nó không phải của cây cải. Hai mảnh là đủ, và còn một mảnh nữa nói lên điều đó chỉ trong một nhát: 234,153 là SK, và trong ba sinh vật này chỉ men có nó. Trong ống là ubiquitin của men bánh mì.

*Khối lượng không có mảnh* là 781,425. Nó là $765{,}433 + 15{,}995 = 781{,}428$, tức là mảnh MQIFVK có thêm một nguyên tử oxygen. Lưu huỳnh của methionine dễ nhận oxygen trong không khí, và chuyện này hay xảy ra với gốc đầu tiên của một chuỗi.

*Bạn đã làm được gì.* Bạn đã gọi tên một sinh vật bằng ba khối lượng trong mười hai. Hãy nhìn cả chiều ngược lại: nếu ba mảnh ấy đã bị mất, bạn sẽ nói "ubiquitin" và không nói gì hơn, và bạn sẽ nói đúng.

## Thay đổi một thứ: mười hai mảnh {#sec:wgh-change-pieces}

Giả sử máy của bạn chỉ chắc đến 1 chứ không đến 0,02. Bạn có còn chọn được giữa ba ứng viên không? Và bạn sẽ mất gì, nếu không ai nói trước cho bạn rằng protein ấy là một ubiquitin?
