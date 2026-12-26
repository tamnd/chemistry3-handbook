---
title: Tóm tắt
source: content/Q1-quantum-chemistry/12-huckel-theory/summary.md
source_hash: 59c1b066
translator: agent:vi-2026-12
reviewed_by: ""
---

Lấy một phân tử phẳng, viết ra nguyên tử nào kề nguyên tử nào, và bạn có đám mây. @fig:huc-summary có con đường từ hình vẽ đến bản đồ.

::: figure fig:huc-summary {fig=q1-12-summary-hueckel width=1}
Từ hình vẽ đến cái bảng, từ cái bảng đến các mức, từ các mức đến bản đồ của điện tích và liên kết.
:::

- *Mô hình.* Cái khung đứng yên, đám mây được tính. $\alpha$ nằm trên đường chéo, $\beta$ cho mỗi đôi nguyên tử kề nhau, còn lại đâu cũng là số không (@law:huc-matrix).
- *Mạch và vòng.* Một mạch là một sợi dây được giữ ở chỗ cách mỗi đầu một bước. Một vòng là một đa giác trong đường tròn, với một đỉnh ở dưới cùng (@law:huc-chain, @law:huc-ring).
- *Bốn n cộng hai.* Phía trên mức thấp nhất của một vòng là các cặp mức. Với 2, 6, 10 electron thì cặp cuối cùng đầy. Benzene được lợi $2\beta$, còn hình vuông không được gì (@law:huc-four-n-plus-two).
- *Hình vuông chịu thua.* Nếu hai mức bằng nhau giữ hai electron, phân tử dời các nguyên tử của nó và tách hai mức ấy ra. Phần lợi tăng tỉ lệ với độ dời, còn cái giá tăng theo bình phương của độ dời.
- *Điện tích và liên kết.* Bình phương của các hệ số cho điện tích, tích của chúng cho bậc của một liên kết (@def:huc-bond-order). Azulene có một đầu âm và một đầu dương, và hai hàm ở đường biên của nó tránh nhau. Vì thế nó màu xanh lam.
- *Ba phép thử.* Độ dài đúng đến khoảng 3 pm. Nhiệt cho $\beta$ = 75 hoặc 36 kJ/mol, còn ánh sáng cho 350 hoặc 446. $\beta$ được làm cho khớp, và nó không phải là một hằng số của tự nhiên.
- *Điều gì đứng vững mà không cần con số.* Trong một phân tử mà bạn đánh dấu sao được, các mức nằm thành cặp đối nhau, mỗi nguyên tử có một electron, và nếu số nguyên tử có sao nhiều hơn số nguyên tử không có sao thì có electron không có bạn cặp (@law:huc-pairing).

## Các công thức và giới hạn của chúng

| Công thức | Số | Khi nào thì đúng |
| ------------------------------ | ------------ | ------------------------------ |
| $\mathsf H = \alpha\,\mathsf 1 + \beta\,\mathsf A$ | @eq:huc-matrix | phân tử phẳng, mọi nguyên tử của đám mây như nhau, không có độ xen phủ |
| $x_j = 2\cos\frac{j\pi}{N+1}$ | @eq:huc-chain | một mạch hở có các sự ghép bằng nhau |
| $x_j = 2\cos\frac{2\pi j}{N}$ | @eq:huc-ring | một vòng có các sự ghép bằng nhau |
| $q_r = \sum_j n_jc_{jr}^2$ | @eq:huc-charge | không có độ xen phủ; các điện tích ra quá lớn |
| $p_{rs} = \sum_j n_jc_{jr}c_{js}$ | @eq:huc-bond-order | hai nguyên tử kề nhau, không có độ xen phủ |
| $\ell = 154{,}9 - 22{,}7\,p$, tính bằng pm | @eq:huc-length | một đường thẳng làm cho khớp với chín liên kết giữa các nguyên tử carbon, đúng đến 3 hoặc 4 pm |
| $E = \alpha + \frac{x}{1 + sx}\beta'$ | @eq:huc-overlap | cùng một độ xen phủ $s$ cho mọi đôi nguyên tử kề nhau |

## Kí hiệu

| Kí hiệu | Ý nghĩa và đơn vị | Ở đâu |
| ------------ | -------------------------------------------- | ------------ |
| $\alpha$ | năng lượng của một electron trong một hàm 2p, eV hoặc kJ/mol; âm | @def:huc-resonance-integral |
| $\beta$ | tích phân năng lượng của hai nguyên tử kề nhau, eV hoặc kJ/mol; âm | @def:huc-resonance-integral |
| $\mathsf A$ | bảng các số không và số một, cho biết nguyên tử nào kề nguyên tử nào | @law:huc-matrix |
| $x$ | một mức, tính từ $\alpha$ theo đơn vị $\beta$, không có đơn vị | @law:huc-matrix |
| $c_{jr}$ | hệ số của hàm $j$ ở nguyên tử $r$ | @eq:huc-sum |
| $n_j$ | số electron ở mức $j$: 0, 1 hoặc 2 | @sec:huc-charge |
| $q_r$ | số electron ở nguyên tử $r$ | @eq:huc-charge |
| $p_{rs}$ | bậc của liên kết giữa $r$ và $s$ trong đám mây | @def:huc-bond-order |
| $s$, $\beta'$ | độ xen phủ của hai nguyên tử kề nhau, và sự ghép đi cùng với nó | @eq:huc-overlap |

## Sáu câu hỏi cho ngày mai

Hãy gấp sách lại và trả lời, sau hôm nay một ngày. Nếu có câu nào bạn không nhớ ra, hãy trở lại mục ghi trong ngoặc.

1. Trong ma trận Hückel của một mạch nhánh có bốn nguyên tử có những gì? (@sec:huc-drawing-to-table)
2. Bạn tìm các mức của một vòng bảy bằng cái compa như thế nào? (@sec:huc-ring)
3. Vì sao bốn electron không làm nên được một vòng bốn tốt? (@sec:huc-full-and-half-full)
4. Vì sao hình vuông chịu thua ngay, còn hình lục giác thì không? (@sec:huc-square-gives-way)
5. Naphthalene màu trắng và azulene màu xanh lam. *Hai* điều nào về các hàm giải thích chuyện ấy? (@sec:huc-azulene)
6. Một bảng ghi "$\beta$ = −75 kJ/mol". Bạn hỏi điều gì trước tiên? (@sec:huc-what-beta-hides)
