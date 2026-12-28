---
title: Vùng cấm từ nhiệt
source: content/M2-solid-state-chemistry/08-metal-semiconductor-insulator/08-the-gap-from-heat.md
source_hash: 768f52b7
translator: agent:vi-2026-12
reviewed_by: ""
---

**Một bài thực hành trên giấy.** Bạn cần một cây bút chì, một tờ giấy kẻ ô và một máy tính bỏ túi có phím ln.

## Câu hỏi {#sec:mse-heat-question}

Ánh sáng nói rằng germanium có vùng cấm 0,665 eV ở nhiệt độ phòng [@strehlow1973]. Bạn có tìm được con số này bằng một nhiệt kế và một đồng hồ đo dòng điện, không cần ánh sáng nào, không? Bạn sẽ đến gần nó đến đâu: 1 phần trăm, 10 phần trăm, hay chỉ đúng cỡ lớn nhỏ? Tôi nghĩ sẽ là ______.

::: lab lab:mse-gap-from-heat (Vùng cấm từ nhiệt) {kind=data data=M2/carriers}

**Các con số lấy từ đâu.** Năm 2017, Aitor Invernón đo một tinh thể germanium cho luận văn tốt nghiệp của mình ở Đại học Barcelona. Một máy tính vặn dần bộ nung lên và đọc các dụng cụ [@invernon2017]. Hình của anh có 72 điểm. Chúng tôi đọc mười lăm điểm trong đó từ hình vẽ, cứ mười độ một điểm, chính xác đến khoảng 1 phần trăm.

| Nhiệt độ / °C | Độ dẫn điện $\kappa$ / (S/m) |
| ---: | ---: |
| 30 | 4,11 |
| 40 | 5,94 |
| 50 | 8,74 |
| 60 | 11,6 |
| 70 | 17,1 |
| 80 | 23,3 |
| 90 | 31,9 |
| 100 | 42,6 |
| 110 | 56,8 |
| 120 | 73,5 |
| 130 | 95,6 |
| 140 | 121,5 |
| 150 | 149 |
| 160 | 183 |
| 170 | 217 |

**Phần của bạn.**

1. **Nhìn.** Đây có phải là kim loại không? Từ 30 đến 170 °C, độ dẫn điện tăng mấy lần?
2. **Đổi trục.** Với mỗi hàng, tính $1000/T$, với $T$ tính bằng kelvin, và $\ln \kappa$. (Cộng 273,15 vào nhiệt độ Celsius.)
3. *Vẽ* $\ln \kappa$ theo $1000/T$. Đặt thước qua các điểm, sao cho số điểm nằm trên và số điểm nằm dưới bằng nhau.
4. **Độ dốc.** Lấy hai chỗ ở xa nhau trên *đường thẳng của bạn*, chứ không phải hai điểm của bảng. Tính độ dốc theo kelvin.
5. **Vùng cấm.** Theo @eq:mse-log, độ dốc là $-E_\mathrm{g}/2k_\mathrm{B}$. Tính $E_\mathrm{g}$, với $k_\mathrm{B} = 8{,}617 \times 10^{-5}$ eV/K.
6. **Nghi ngờ.** Làm lại chỉ với năm điểm lạnh nhất. Câu trả lời xê dịch bao xa?
7. **Quyết định.** Viết vùng cấm của bạn kèm một độ không đảm bảo mà bạn bảo vệ được, và so nó với con số từ ánh sáng.
:::

## So sánh {#sec:mse-heat-compare}

*Bước 1.* Không kim loại nào làm như thế. Độ dẫn điện tăng 53 lần.

*Bước 2.*

| °C | $1000/T$ | $\ln\kappa$ | | °C | $1000/T$ | $\ln\kappa$ |
| ---: | ---: | ---: | --- | ---: | ---: | ---: |
| 30 | 3,299 | 1,41 | | 110 | 2,610 | 4,04 |
| 40 | 3,193 | 1,78 | | 120 | 2,544 | 4,30 |
| 50 | 3,095 | 2,17 | | 130 | 2,480 | 4,56 |
| 60 | 3,002 | 2,45 | | 140 | 2,420 | 4,80 |
| 70 | 2,914 | 2,84 | | 150 | 2,363 | 5,00 |
| 80 | 2,832 | 3,15 | | 160 | 2,309 | 5,21 |
| 90 | 2,754 | 3,46 | | 170 | 2,257 | 5,38 |
| 100 | 2,680 | 3,75 | | | | |

*Bước 4 và 5.* Đường thẳng khớp nhất qua cả mười lăm điểm có độ dốc −3877 K. Từ đó có $2 \times 8{,}617 \times 10^{-5} \times 3877 = 0{,}668$ eV. Với một cây thước, mọi kết quả từ 0,64 đến 0,69 đều là làm tốt.

*Bước 6.* Năm điểm lạnh nhất cho −3662 K và 0,631 eV. Một điểm có thể nằm lệch khỏi đường thẳng 6 phần trăm, và trên một quãng ngắn thì chừng ấy đủ xoay cây thước đi.

*Bước 7.* Đại khái là $0{,}67 \pm 0{,}02$ eV. Ánh sáng nói 0,665. Tác giả được 0,671 từ mọi điểm của mình. Anh cũng đo chính tinh thể ấy theo hai cách khác, và được 0,672 và 0,662 eV [@invernon2017].

Vậy nhiệt và ánh sáng cho cùng một con số. Đây là lí lẽ mạnh nhất của chương. Một photon nâng một electron và một cái rung nâng một electron leo cùng một bậc thềm.

## Những con số này không làm được gì {#sec:mse-heat-limits}

Hai con số khớp nhau hơi quá đẹp. Chúng ta đã dồn mọi thay đổi vào hàm mũ, trong khi còn ba thứ khác cũng thay đổi. Một tinh thể ấm có nhiều chỗ trống hơn ở gần mép các vùng. Quãng đường tự do ngắn lại. Và chính vùng cấm cũng co lại một chút. Hai thứ đầu kéo về hai phía ngược nhau, và trong germanium chúng gần như triệt tiêu nhau. Vì vậy hãy tin chữ số thứ hai, và lịch sự với chữ số thứ ba.

Các con số cũng không cho bạn biết tinh thể có sạch không. Chúng chỉ cho thấy rằng từ 30 đến 170 °C, dòng điện do các cặp *của chính nó* chở. Nếu có nhiều nguyên tử lạ thì đầu lạnh của đường thẳng sẽ gãy và nằm ngang. Bạn gặp một đường như thế ở @exr:mse-line-with-a-bend.
