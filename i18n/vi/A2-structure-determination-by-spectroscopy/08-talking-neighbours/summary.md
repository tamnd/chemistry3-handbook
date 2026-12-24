---
title: Tóm tắt
source: content/A2-structure-determination-by-spectroscopy/08-talking-neighbours/summary.md
source_hash: 72e16b07
translator: agent:vi-2026-12
reviewed_by: ""
---

Một loại nhóm $\ce{CH3}$, và ba vạch. Ai đang trò chuyện? Hai hydrogen ở nhà bên cạnh. Một cái lược cho bạn bốn manh mối, và @fig:cpl-summary hỏi chúng theo thứ tự mà bạn đọc.

::: figure fig:cpl-summary {fig=a2-08-summary-comb-reading width=1}
Bốn câu hỏi cho một cái lược: bao nhiêu vạch, bước rộng bao nhiêu, ai khác cũng có bước ấy, và ở góc nào. Trước cả bốn câu là câu hỏi: ở đây bạn có được đếm không?
:::

- *Lên hay xuống.* Mỗi láng giềng là một nam châm nhỏ có hai trạng thái. Nó dời vạch của ta nửa bước lên hoặc xuống. Trong ống có mọi trường hợp cùng một lúc (@sec:cpl-next-door).
- *Cái lược đếm những người khác.* Diện tích nói nhóm ấy có bao nhiêu hydrogen. Cái lược nói có bao nhiêu hydrogen sống ở nhà bên cạnh (@sec:cpl-own-group).
- *Các láng giềng giống nhau* cho $n + 1$ vạch với các chiều cao của một hàng Pascal. Các vạch ngoài cùng của một cái lược lớn rất dễ bị mất (@sec:cpl-septet).
- *Bước* $J$ được đo bằng héc. Nhìn từ hai phía và trên mọi nam châm, nó đều như nhau. Bạn cặp có bước bằng nhau, và các con số khớp theo cả hai chiều (@law:cpl-two-way).
- *Các láng giềng khác nhau* cần một cái cây. Trong một dd, khoảng cách từ vạch 1 đến vạch 2 và từ vạch 1 đến vạch 3 là hai bước (@sec:cpl-open-a-tree).
- *Góc.* Bước lớn ở 0° và 180°, bước nhỏ ở gần 90°. Trên dạng ghế, hai láng giềng cùng ở vị trí trục có bước lớn. Ở liên kết đôi, trans lớn hơn cis (@sec:cpl-sixteen).
- *Một vòng benzene* có 8 Hz khi sát bên, 2 Hz khi cách một chỗ, và gần 0 khi đối nhau. Kiểu lược nói những chỗ nào đã có nhóm, chứ không nói nhóm nào (@sec:cpl-ring-distances).
- *Những mái nhà nghiêng* là lời cảnh báo. Khi $\Delta\nu/J$ dưới 10, hãy đếm cẩn thận, và khi nó dưới 3 thì đừng đếm (@sec:cpl-may-i-count).

## Các công thức và giới hạn của chúng

| Công thức | Số | Nó đúng khi |
| ------------------------------ | ------------ | ------------------------------ |
| $n + 1$ vạch, chiều cao $\binom nk$ | @eq:cpl-lines, @eq:cpl-heights | mọi láng giềng có cùng một bước, và độ chuyển dịch của họ ở xa |
| $J$ tính bằng Hz = khoảng cách tính bằng ppm × MHz | @def:cpl-coupling-constant | hai vạch thuộc về cùng một cái lược |
| $J = A\cos^2\varphi + B\cos\varphi + C$ | @eq:cpl-karplus | có ba liên kết, liên kết ở giữa là liên kết đơn, các con số đã được chỉnh cho khớp với những phân tử tương tự |
| $D = \sqrt{\Delta\nu^2 + J^2}$, chiều cao $1 \pm J/D$ | @eq:cpl-two-spins | có hai hạt nhân và không có hạt nhân thứ ba |

## Những bước nên thuộc lòng

| Hai hydrogen | Bước trong chương này |
| --- | ---: |
| láng giềng trong một mạch quay được | 6,6 đến 7,75 Hz |
| liên kết đôi, trans | 15,4 đến 17,4 Hz |
| liên kết đôi, cis | 10,8 đến 12,9 Hz |
| hai hydrogen trên một carbon ở đầu liên kết đôi | 1,2 Hz |
| vòng benzene, sát bên | 7,65 đến 8,5 Hz |
| vòng benzene, cách một chỗ | 2 đến 2,3 Hz |
| CHO và $\ce{CH2}$ bên cạnh nó | 2,3 Hz |

## Cái gì hỏng, và cái gì giúp được

| Bạn thấy | Có thể là | Cái gì giúp được |
| --- | --- | --- |
| năm vạch, mà bạn cặp có sáu hydrogen | một vạch bảy thiếu các vạch ngoài cùng | nhìn đường cong, đừng nhìn danh sách |
| bốn vạch với các khoảng cách không đều | một dd, hoặc một cặp nghiêng | nhìn các chiều cao, rồi tìm bạn cặp |
| hai bước, 7,5 và 8,0 Hz | một bước trong một danh sách đã làm tròn | lấy cả cái lược chia cho số khoảng cách |
| một cái lược không có bạn cặp | fluorine, phosphorus, một tín hiệu bị che khuất, hoặc một cặp nghiêng | đọc lại công thức |
| một vạch ở chỗ đáng lẽ có một bước nhỏ | một vạch rộng hơn bước | nói "không thấy bước nào", và không gạch bỏ gì |

## Kí hiệu

| Kí hiệu | Ý nghĩa và đơn vị | Ở đâu |
| ------------ | -------------------------------------------- | ------------ |
| $J$ | hằng số tương tác, bước của một cái lược, Hz | @def:cpl-coupling-constant |
| $n$ | số láng giềng giống nhau | @thm:cpl-n-plus-one |
| $k$ | số láng giềng đang lên | @der:cpl-n-plus-one |
| $\varphi$ | góc nhị diện giữa hai liên kết C-H, độ | @sec:cpl-angle |
| $A$, $B$, $C$ | ba con số đã chỉnh cho khớp của một đường cong Karplus, Hz | @eq:cpl-karplus |
| $\Delta\nu$ | khoảng cách của hai tín hiệu, Hz | @sec:cpl-roof |
| $D$ | khoảng cách có tính cả tương tác, Hz | @eq:cpl-two-spins |

## Sáu câu hỏi cho ngày mai

Hãy gấp sách lại và trả lời vào ngày mai. Câu nào không nhớ ra thì xem lại mục ghi trong ngoặc.

1. Vì sao vạch giữa của một vạch ba cao gấp đôi? (@sec:cpl-two-neighbours)
2. Vì sao trên mọi nam châm, bước có cùng số héc mà không có cùng số ppm? (@sec:cpl-step)
3. Làm thế nào để tìm hai bước của một dd? (@sec:cpl-open-a-tree)
4. 16 Hz ở một liên kết đôi loại trừ điều gì? (@sec:cpl-sixteen)
5. Hai nhóm giống nhau ngồi ở 1 và 2 của một vòng. Vòng này không thể có cái lược nào? (@sec:cpl-one-proton)
6. Bốn vạch: nhỏ, lớn, lớn, nhỏ. Làm thế nào để biết đó có phải là vạch bốn không? (@sec:cpl-no-quartet)
