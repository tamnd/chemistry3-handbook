---
title: Một liên kết không cần cây thước
source: content/P5-molecular-spectroscopy/05-shake-and-spin-together/08-a-bond-without-a-ruler.md
source_hash: c2cbfddd
translator: agent:vi-2026-12
reviewed_by: ""
---

**Chưa có người nào làm thử.** Vị trí của các vạch là số đo. Các con số của chúng tôi ở cuối là tính ra. Chưa có bạn đọc nào làm bài thực hành này giúp chúng tôi.

## Câu hỏi

Bạn nhận 38 con số và hai khối lượng. Không có chữ cái, không có hằng số, không có gợi ý nào về điểm giữa. Liên kết của hydrogen chloride dài bao nhiêu, và bạn chắc chắn đến đâu?

Đây là cột mốc của tập này. Bài mất khoảng hai giờ, và bạn có thể chia làm hai buổi sau bước 4. Trước hết hãy viết ra điều bạn tin mình đạt được: độ dài của tôi sẽ đúng trong khoảng ______ pm.

::: lab lab:hcl-one-hundred-twenty-seven (Ba mươi tám con số và một liên kết) {kind=data data=hcl-band-1960}

Bạn cần bút chì, giấy kẻ ô, thước và máy tính bỏ túi, hoặc một bảng tính trên máy tính. Các con số là vị trí của các vạch tính bằng cm⁻¹, từ photon yếu nhất đến photon mạnh nhất [@plyler1960]. Mọi việc đều làm với chúng, và không ai cần đến chất khí.

| | | | | | | | |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2650,23 | 2651,98 | 2675,96 | 2677,74 | 2701,20 | 2703,02 | 2725,93 | 2727,79 |
| 2750,14 | 2752,05 | 2773,84 | 2775,77 | 2796,98 | 2798,95 | 2819,57 | 2821,58 |
| 2841,59 | 2843,63 | 2863,02 | 2865,10 | 2904,12 | 2906,25 | 2923,74 | 2925,91 |
| 2942,74 | 2944,92 | 2961,08 | 2963,30 | 2978,77 | 2981,02 | 2995,79 | 2998,07 |
| 3012,15 | 3014,44 | 3027,80 | 3030,10 | 3042,74 | 3045,07 | | |

Khối lượng rút gọn là 0,979593 u với H³⁵Cl và 0,981077 u với H³⁷Cl.

1. **Các cặp.** Hãy tìm các cặp sinh đôi. Trong mỗi cặp, vạch nào thuộc về ³⁵Cl? Lập danh sách 19 vạch của loại nhẹ.
2. **Cái hố.** Tính khoảng cách từ mỗi vạch nhẹ đến vạch nhẹ kế tiếp. Có một khoảng cách lớn gấp đôi các khoảng khác. Điểm giữa ở đó.
3. **Chữ cái.** Cho mỗi vạch chữ cái và con số của nó. Vạch đầu tiên bên phải cái hố là R(0), vạch đầu tiên bên trái là P(1).
4. **Hiệu số.** Tính $\tilde\nu_\mathrm{R}(J-1) - \tilde\nu_\mathrm{P}(J+1)$ với $J$ = 1 đến 9 và $\tilde\nu_\mathrm{R}(J) - \tilde\nu_\mathrm{P}(J)$ với $J$ = 1 đến 8.
5. **Chia.** Lấy từng hiệu số chia cho $4(J + \tfrac12)$. Kết quả nào cũng gần bằng hằng số, và giảm chậm theo $J$.
6. **Hai đường thẳng.** Vẽ các kết quả theo $(J+\tfrac12)^2$, cả hai nhóm trên một tờ giấy. Trục đứng lấy từ 10,05 đến 10,45. Kẻ đường thẳng khớp nhất qua mỗi nhóm, và đọc xem nó bắt đầu ở đâu tại 0. Đó là $\tilde B_0$ và $\tilde B_1$. Nếu dùng máy tính, hãy để bảng tính làm khớp.
7. **Xuống đáy.** Tính $\tilde\alpha_\mathrm{e}$ và $\tilde B_\mathrm{e}$ bằng @eq:hcl-back-to-floor, rồi tính $R_\mathrm{e}^2 = 168\,576/(m_\mathrm{r}\tilde B_\mathrm{e})$.
8. **Điểm giữa và độ cứng.** R(0) đứng cao hơn điểm giữa $2\tilde B_1$, và P(1) đứng thấp hơn điểm giữa $2\tilde B_0$. Hãy tính điểm giữa theo cả hai cách. Sau đó tính $k$ như trong @ex:hcl-stiffness.
9. **Vạch sinh đôi làm trọng tài.** Làm các bước 4 đến 7 cho hai hay ba cặp của các vạch nặng. Nếu bạn đã gọi đúng tên mọi vạch, độ dài sẽ như nhau.
10. **Sự nghi ngờ của bạn.** Đặt thước dốc hơn một chút rồi thoải hơn một chút, sao cho nó vẫn khớp với các điểm. Chỗ bắt đầu dịch đi bao nhiêu, và độ dài dịch đi bao nhiêu? Hãy viết *một câu*: "Liên kết dài ______ pm, và tôi sẽ ngạc nhiên nếu nó lệch quá ______ pm."

:::

Hãy viết câu ấy trước khi sang trang.

## Kết quả của chúng tôi

::: figure fig:hcl-data-numbered {fig=p5-05-data-lines-numbered width=1}
38 vạch cùng tên của chúng. Các vị trí là số đo. Độ cao được tính cho 298 K và cho phần của mỗi đồng vị.
:::

*Các cặp và cái hố.* Hai vạch sinh đôi cách nhau 1,75 đến 2,33, và vạch nhẹ luôn ở bên phải. Khoảng trống lớn nhất là 41,15 cm⁻¹, giữa 2865,10 và 2906,25. Mọi khoảng khác nằm từ 15 đến 26.

| $J$ | Cái thang dưới | đã chia | Cái thang trên | đã chia |
| ---: | ---: | ---: | ---: | ---: |
| 1 | 62,62 | 10,437 | 60,81 | 10,135 |
| 2 | 104,33 | 10,433 | 101,29 | 10,129 |
| 3 | 145,97 | 10,426 | 141,72 | 10,123 |
| 4 | 187,53 | 10,418 | 182,07 | 10,115 |
| 5 | 228,97 | 10,408 | 222,30 | 10,105 |
| 6 | 270,28 | 10,395 | 262,39 | 10,092 |
| 7 | 311,42 | 10,381 | 302,31 | 10,077 |
| 8 | 352,36 | 10,364 | 342,05 | 10,060 |
| 9 | 393,09 | 10,344 | | |

Bảng của Huber và Herzberg cho các hằng số của thung lũng, và các con số của từng trạng thái suy ra từ đó [@huberherzberg2026].

| Bạn tìm được | Từ hai đường thẳng của bạn | Từ bảng |
| ------------------------------ | ---------------: | ---------------: |
| $\tilde B_0$, cm⁻¹ | 10,439 | 10,440 |
| $\tilde B_1$, cm⁻¹ | 10,136 | 10,133 |
| $\tilde B_\mathrm{e}$, cm⁻¹ | 10,591 | 10,593 |
| $R_\mathrm{e}$, pm | 127,47 | 127,46 |
| $\tilde\nu_0$, cm⁻¹ | 2885,98 | 2885,3 |
| $k$ của bậc đầu tiên, N/m | 481 | 480 |

Chỗ khác nhau lớn nhất là ở điểm giữa của dải. Bảng chỉ ghi hai số hạng của dao động, và số hạng thứ ba bù vào phần còn lại (Chương 4). Với độ dài, nếu dùng máy tính, bạn nên lệch không quá 0,1 pm. Nếu dùng thước đo trên dải in ở @fig:hcl-opening, lệch 1 pm đã là kết quả tốt.

::: figure fig:hcl-data-rest {fig=p5-05-data-fit-and-rest width=1}
Phần còn lại của mỗi vạch nhẹ khi trừ đi vị trí lấy từ phép làm khớp với bốn hằng số. Mọi phần còn lại đều nhỏ hơn 0,007 cm⁻¹. Cả dải rộng 393 cm⁻¹, nên với thang này sẽ cần một tờ giấy cao gần một kilômét.
:::

**Dữ liệu nói gì.** Ở đáy thung lũng, liên kết dài 127,47 pm. Các vạch sinh đôi nặng cũng cho 127,47.

**Điều mà dữ liệu không nói.** Không phân tử nào từng ở đáy. Độ dài ấy là mắt xích cuối của một chuỗi suy nghĩ (@sec:hcl-doubt), và "đó là một cây gậy dao động một chút" là một trong các mắt xích.

**Cái bẫy của một con số.** Máy tính có thể làm khớp công thức chung ở @sec:hcl-places, thêm cả độ dãn, với bất cứ dãy số $n$ nào bạn đưa cho nó. Trước hết hãy coi khoảng trống giữa 2843,63 và 2865,10 là cái hố. Lần này phép làm khớp kêu to: một vạch đứng cách chỗ của nó 18 cm⁻¹. Lỗi thứ hai thì lặng lẽ. Hãy coi vạch ở 2865,10 chính là điểm giữa, $n$ = 0, vạch kế tiếp bên trái là −1, và vạch đầu tiên bên phải khoảng trống rộng là +2. Vạch nào cũng mang con số sai một đơn vị. Phép làm khớp vẫn trơn tru y như phép đúng, và không phần còn lại nào lớn hơn trước. Nhưng độ dài là 125,7 pm. *Khớp đẹp không chứng minh rằng tên gọi đúng.* Khoảng trống nói rằng thiếu một con số. Nó không nói thiếu số nào. Rằng số đó là $n$ = 0 thì phải nhờ quy tắc ở @sec:hcl-hole: phân tử phải thay đổi chuyển động quay của nó, nên ở giữa trống không.

**Thay đổi một điều.** Hãy bỏ đi năm vạch xa nhất về bên phải rồi làm lại. Độ dài dịch đi bao xa? Điều đó cho bạn biết gì về những đòn bẩy dài?
