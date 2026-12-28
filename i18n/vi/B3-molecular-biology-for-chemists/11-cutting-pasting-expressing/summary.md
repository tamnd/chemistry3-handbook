---
title: Tóm tắt
source: content/B3-molecular-biology-for-chemists/11-cutting-pasting-expressing/summary.md
source_hash: 5bcf3a01
translator: agent:vi-2026-12
reviewed_by: ""
---

Vì sao vi khuẩn không tự cắt mình ra từng mảnh? Có hai enzyme cùng đọc một từ. Một enzyme cắt ở đó, và enzyme kia đánh dấu từ ấy bằng một nhóm methyl. Cỗ máy sao chép đọc một từ đã đánh dấu như trước, còn cái kéo thì không nắm được nó nữa. Virus từ bên ngoài không có dấu.

Hãy lấy lời dự đoán của bạn ra. Với gen insulin có 1431 chữ, quy tắc cho 0,35 chỗ. Vậy "không nhát nào" là lời đoán tốt nhất, và với GAATTC thì nó đúng. Với CTGCAG thì nó sai, vì từ này có mặt ở đó bốn lần. *Ngẫu nhiên báo trước một trung bình, còn một gen là một văn bản cụ thể.*

::: figure fig:gtl-summary {fig=b3-11-summary-cut-and-paste width=1}
Bốn câu hỏi của chương: từ ấy có mặt không, các đầu có khớp không, ai khép mối nối, và kẻ đọc có đọc được không?
:::

- *Từ.* Một enzyme giới hạn là một đôi chuỗi giống hệt nhau, và từ của nó đọc giống nhau trên cả hai mạch. Nó sờ các nhóm ở mép của các cặp, và không cặp nào bị mở ra (@def:gtl-restriction-enzyme).
- *Bao nhiêu lần.* Một từ có $k$ chữ có khoảng $n/4^k$ chỗ trong $n$ chữ (@eq:gtl-expected-places). Với sáu chữ, đó là một chỗ trong 4096.
- *Các đầu.* Một nhát cắt để lại những chữ tự do ở phía 5′ hoặc ở phía 3′, hoặc không để lại chữ nào. Hai đầu khớp nhau khi các chữ của chúng ghép đôi được và cả hai cùng dài ở một phía.
- *Trong khoảnh khắc.* Bốn chữ giữ được khoảng 15 kJ/mol ở đầu các mảnh dài. Một vòng 5386 cặp khép kín trong hai phần triệu thời gian. Mỗi chữ thêm vào làm khoảng ấy dài gấp mười.
- *Mối nối.* Ligase làm ra liên kết khi một nhóm OH 3′ và một phosphate 5′ nằm cạnh nhau (@def:gtl-dna-ligase). Các chữ chọn, và liên kết giữ.
- *Hai mảnh bất kì.* DNA từ các nguồn khác nhau có cùng một liên kết và cùng các chữ (@def:gtl-recombinant-dna). Năm 1974 và 1975, những người có thể nối chúng đã dừng lại, và bàn về rủi ro trước.
- *Kẻ lạ.* Vi khuẩn đọc được các từ trong gen của chúng ta. Nó không biết các dấu hiệu của chúng ta, và nó không bỏ intron ra.

## Chỗ hay sai, và cái gì giúp được

| Chỗ hay sai | Cái gì giúp được |
| --- | --- |
| Bạn tìm một từ đọc ngược vẫn thế trên một mạch | Hãy đọc mạch *kia* từ đầu 5′ của chính nó |
| Bạn đếm các chỗ trên cả hai mạch rồi cộng lại | Một từ đọc hai lần vẫn thế có một chỗ cho cả hai |
| Bạn đếm số mảnh như đếm số nhát cắt | Một vòng có số mảnh bằng số nhát cắt, một sợi có thêm một mảnh |
| Bạn hiểu "dính" là có keo | Hãy tính độ giữ, và so nó với $RT$ |
| Bạn nối các đầu chỉ theo chữ của chúng | Hãy xem mạch nào dài hơn, và có phosphate hay không |
| Bạn hiểu 0,35 chỗ là "không có" | Đó là một trung bình. Xác suất không có lần nào là $\mathrm{e}^{-0{,}35}$ |
| Bạn đưa cho vi khuẩn một gen có intron | Hãy tìm các dấu hiệu quanh những từ |

## Năm câu hỏi cho ngày mai

1. Vì sao một từ đọc hai lần vẫn thế cần một enzyme gồm hai chuỗi giống hệt nhau?
2. Bạn dự đoán bao nhiêu chỗ cho một từ sáu chữ trong 48 502 chữ, và một số đếm có thể lệch khỏi đó bao xa?
3. Vì sao ligase cần các cặp, và vì sao các cặp cần ligase?
4. Một mảnh có hai đầu giống nhau. Nó có thể đi vào một cái vòng theo bao nhiêu cách?
5. Một gen người nằm trong một vi khuẩn, sau một vùng khởi động hoạt động được. Hãy kể hai điều vẫn có thể hỏng.
