---
title: Một đường thẳng bị cong
source: content/P6-statistical-thermodynamics/07-equilibrium-from-spectra/08-a-line-that-bends.md
source_hash: 2f8b0959
translator: agent:vi-2026-12
reviewed_by: ""
---

Bây giờ hãy đi theo chiều ngược lại. Đến đây, ánh sáng cho ta hằng số. Trong bài thực hành này, các hằng số là số đo, và bạn hỏi chúng về cái sàn. Tất cả công việc là làm với các con số.

::: lab lab:keq-line-through-the-hd-points (Một đường thẳng qua các điểm của HD) {kind=data data=P6/hydrogen-1948}

Bạn cần giấy kẻ ô, một cái thước và một máy tính bỏ túi. 17 điểm dưới đây do hai nhóm *đo* vào những năm 1930. Chúng tôi đọc chúng từ Hình 5 của bài báo [@woolley1948].

| $T$ (K) | $K$ | $T$ (K) | $K$ | $T$ (K) | $K$ |
| ---: | ----: | ---: | ----: | ---: | ----: |
| 82,5 | 2,36 | 272,4 | 3,17 | 542,4 | 3,80 |
| 82,7 | 2,18 | 272,4 | 3,16 | 669,5 | 3,35 |
| 194,2 | 3,01 | 296,8 | 3,28 | 670,0 | 4,20 |
| 194,2 | 2,90 | 382,5 | 3,47 | 741,4 | 3,67 |
| 194,2 | 2,80 | 382,5 | 3,45 | 741,6 | 3,82 |
| 272,4 | 3,24 | 542,4 | 3,85 | | |

1. *Đoán.* Nếu @eq:keq-vant-hoff đúng với một nhiệt cố định, thì $\ln K$ theo $1/T$ sẽ trông thế nào?
2. Tính $1000/T$ và $\ln K$ cho mỗi điểm. Vẽ chúng ra. Cho trục $1000/T$ chạy từ 0 đến 13 và trục $\ln K$ từ 0,4 đến 1,6.
3. Bỏ ra ngoài hai điểm gần 83 K. Dùng thước vẽ đường thẳng tốt nhất qua 15 điểm còn lại.
4. Đọc độ dốc. Nhân nó với $-1000R$. Đó là một lượng nhiệt, tính bằng J/mol.
5. Đọc chỗ đường của bạn gặp $1/T = 0$, rồi tính $\mathrm{e}$ luỹ thừa số ấy. Đó là hằng số của khí nóng, nếu đường ấy cứ thẳng mãi.
6. Đi theo đường của bạn đến 83 K. Ở đó nó muốn $K$ bằng bao nhiêu? So với hai điểm đo.

:::

Hãy làm xong phần của mình rồi mới đọc tiếp. @fig:keq-bends là tờ giấy của bài này.

::: figure fig:keq-bends {fig=p6-07-lab-line-that-bends width=1}
Tờ giấy của bài thực hành. Chấm: số đo. Đường thẳng: đường tốt nhất qua 15 điểm trên 150 K. Đường cong: từ các tổng của chúng tôi. Dưới 150 K, đường thẳng và các điểm tách xa nhau.
:::

Một chương trình dùng phương pháp bình phương tối thiểu đã tìm được: độ dốc chừng 610 J/mol, và 4,21 cho đầu nóng. Chưa có người nào làm thử bài này.

**Độ dốc gần với cái sàn.** Chúng tôi đã tính $\Delta E_0 = 655$ J/mol từ ánh sáng. Các bình nói 610, và với độ phân tán của chúng thì không ai phân biệt nổi hai số này. Vậy năng lượng điểm không, thứ mà không ai lấy ra khỏi một liên kết được, lại đọc được bằng một cái thước.

**Đầu nóng gần với công thức ngắn.** Nó là 4,21, còn các công thức ngắn cho 4,24 (@ex:keq-short-formula-too-far). Nó không phải là 4, dù 4 là giới hạn nóng thật sự. Đường của bạn chỉ biết những nhiệt độ mà ở đó các liên kết còn ngủ. *Một đường thẳng không biết những gì nó chưa thấy.*

**Khi lạnh, đường thẳng thất bại.** Ở 83 K nó muốn 1,74. Các điểm có 2,36 và 2,18, và khoảng cách ấy lớn hơn độ phân tán của chúng rất nhiều. Ở đó, nhiệt của phản ứng không còn như cũ. Theo các tổng, nó là 368 J/mol ở 83 K và 637 J/mol ở 298 K. Khi lạnh, năng lượng quay của ba chất khí không còn bằng nhau. $\ce{H2}$ trong các bình năm 1934 đã trao đổi nguyên tử trên một chất xúc tác, nên chuyển động quay của nó theo kịp được, và ở đây dùng một cái tổng cho cả hai loại là đúng (@sec:oph-follow).

**Điều nên nhớ.** Đặt cả 17 điểm vào một đường thẳng thì bạn sẽ tìm được chừng 400 J/mol, thiếu mất một phần ba. Hai điểm lạnh kéo đường ấy lệch đi. Đường ấy trông vẫn tạm được, mà độ dốc của nó sẽ là nhiệt ở không nhiệt độ nào cả. Khi một đường thẳng bị cong, chính chỗ cong là tin mới. Đừng giấu nó vào một độ dốc.
