---
title: Tóm tắt
source: content/P4-chemical-kinetics/13-faster-than-mixing/summary.md
source_hash: ce34646a
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn không cần một bàn tay nhanh. Bạn cần một thứ khởi động mọi phân tử cùng một lúc, và một thứ cho biết thời gian. @fig:jum-summary đặt bốn cách cạnh nhau.

::: figure fig:jum-summary {fig=p4-13-summary-fast width=1}
Bốn cách để nhanh. Với mỗi cách: cái gì khởi động phản ứng, cái gì là đồng hồ, và nó với tới những thời gian nào. Các khoảng đã làm tròn.
:::

- *Việc trộn vạch ra một ranh giới.* Với thời gian trộn $t_\mathrm{mix}$, bạn với tới những hằng số bậc 2 đến khoảng $1/([\mathrm{A}]_0t_\mathrm{mix})$. Hỗn hợp loãng hơn thì giúp được, cho đến khi tín hiệu mất đi (@ex:jum-mixing-forbids).
- *Dòng chảy là đồng hồ.* Mỗi chỗ trong ống có tuổi riêng của nó, $t = d/v$. Trong máy dòng dừng, hỗn hợp bị giữ lại trong một cuvet, và một đầu dò theo dõi nó (@def:jum-stopped-flow).
- *Thời gian chết* giấu đi đoạn đầu. Với một phản ứng bậc 1 duy nhất, nó không giấu hằng số. Một phản ứng thứ hai nhanh hơn có thể nấp trong đó (@def:jum-dead-time).
- *Một cú đẩy nhỏ* vào một hỗn hợp ở trạng thái nghỉ thì không cần trộn. Ở gần trạng thái nghỉ, phản ứng nào cũng trở về theo hàm mũ, bất kể nó có bậc nào (@law:jum-small-push).
- *Một thời gian, hai hằng số.* Với A + B ⇌ C, đường thẳng của $1/\tau$ theo $[\mathrm{A}] + [\mathrm{B}]$ có độ dốc $k_1$ và bắt đầu ở $k_{-1}$ (@law:jum-relaxation).
- *Nước.* Các ion cần 36 µs. Từ đó có $1{,}4 \times 10^{11}$ L/(mol s), và một phân tử nước tách ra khoảng một lần trong 11 giờ (@ex:jum-water).
- *Hai chớp sáng.* Chớp thứ nhất tạo ra nhiều chất ẩn cùng một lúc, chớp thứ hai nhìn (@def:jum-flash-photolysis). Dải vắng mặt cả ở đầu lẫn ở cuối là dải của chất ẩn.
- *Một quãng đường của ánh sáng.* 0,3 mm là 1 ps, và gương dời một nửa quãng ấy (@ex:jum-light-way). Một liên kết mở ra trong vài trăm femtôgiây.
- *Các bài thực hành.* Năm đường cong trên giấy cho cả hai hằng số và một phép thử với hằng số cân bằng (@lab:jum-water). Nước có ga cho cả lớp thấy một phản ứng có proton mà chậm (@sec:late-colour).

## Các công thức và giới hạn của chúng

| Công thức | Số | Đúng khi |
| ------------------------ | ------------ | ------------------------------ |
| $t = d/v$ | @ex:jum-flow | dòng chảy đã trộn đều, và ở giữa ống cũng nhanh như ở sát thành |
| $[\mathrm{A}]_\mathrm{first}/[\mathrm{A}]_0 = e^{-kt_\mathrm{d}}$ | @eq:jum-left-after-dead | bậc 1, một phản ứng duy nhất |
| $x = x_0e^{-t/\tau}$ | @eq:jum-small-push | một phản ứng duy nhất, và cú đẩy nhỏ so với các lượng lúc nghỉ |
| $1/\tau = k_1([\mathrm{A}] + [\mathrm{B}]) + k_{-1}$ | @eq:jum-relaxation | $\ce{A + B <=> C}$, cú đẩy nhỏ, nồng độ ở trạng thái nghỉ mới |
| $1/\tau = k_1 + k_{-1}$ | @der:req-return | $\ce{A <=> B}$, cú đẩy lớn bao nhiêu cũng được |
| $d_\mathrm{mirror} = ct/2$ | @ex:jum-light-way | ánh sáng đến gương rồi trở lại gần như trên cùng một đường |

## Kí hiệu

| Kí hiệu | Ý nghĩa và đơn vị | Ở đâu |
| ------------ | -------------------------------------------- | ------------ |
| $t_\mathrm{mix}$, $t_\mathrm{d}$ | thời gian trộn và thời gian chết, s | @sec:a-length-is-a-time |
| $d$, $v$ | chiều dài tính từ bộ trộn, m, và tốc độ dòng chảy, m/s | @sec:a-length-is-a-time |
| $x$, $x_0$ | khoảng cách đến trạng thái nghỉ mới, và giá trị của nó ngay sau cú đẩy, mol/L | @sec:a-small-push |
| $\tau$ | thời gian hồi phục, s | @sec:a-small-push |
| $K_\mathrm{d}$ | hằng số phân li, $k_{-1}/k_1$, mol/L | @sec:jum-how-small |
| $c$ | tốc độ ánh sáng, $3{,}0 \times 10^{8}$ m/s | @sec:a-way-of-light |

## Sáu câu hỏi cho ngày mai

Ngày mai, hãy gấp sách lại rồi trả lời. Nếu câu nào không ra, hãy đến mục ghi trong ngoặc.

1. Một dòng chảy với 10 m/s. Sau 3 cm, hỗn hợp bao nhiêu tuổi? (@sec:a-length-is-a-time)
2. Thời gian chết giấu đi cái gì, và không giấu cái gì? (@sec:a-length-is-a-time)
3. Vì sao ở gần trạng thái nghỉ, bậc của phản ứng không quan trọng? (@sec:a-small-push)
4. Bạn tìm thấy chiều nghịch ở chỗ nào trên đường thẳng của $1/\tau$? (@sec:a-small-push)
5. Một hỗn hợp phải có ba điều nào thì mới làm được cú nhảy nhiệt độ? (@sec:the-jump)
6. Một độ trễ 3 ps: gương dời bao xa? (@sec:a-way-of-light)
