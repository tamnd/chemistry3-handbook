---
title: Tóm tắt
source: content/Q1-quantum-chemistry/03-states-and-operators/summary.md
source_hash: 8964df35
translator: agent:vi-2026-12
reviewed_by: ""
---

@fig:ope-summary-states đi quanh một trạng thái với bốn câu hỏi. Bạn có đặt được vào mỗi câu hỏi một cái hộp của chương này không?

::: figure fig:ope-summary-states {fig=q1-03-summary-states width=1}
Ở giữa là một trạng thái, và quanh nó là những việc bạn làm được: cho nó đi qua một toán tử, lấy trung bình, tách nó thành các phần góp, để thời gian chạy.
:::

- *Một chấm, nhiều chấm.* Một hàm cho xác suất của mỗi kết quả và không nói gì về kết quả kế tiếp (@sec:ope-one-dot).
- *Trung bình và độ trải.* Lấy mỗi giá trị nhân với xác suất của nó, rồi cộng. Trung bình có thể nằm ở chỗ không bao giờ gặp ai (@ex:ope-average-of-two). Độ trải thuộc về trạng thái, không thuộc về dụng cụ (@def:ope-spread).
- *Toán tử.* Một cái máy làm ra một hàm từ một hàm. Các hàm riêng của nó chỉ bị kéo giãn, và hệ số kéo giãn là một kết quả có thể gặp (@def:ope-eigenfunction). Toán tử là một ma trận có vô số hàng (@sec:ope-many-rows).
- *Vuông góc.* Hai trạng thái có năng lượng khác nhau thì tích của chúng có diện tích bằng không (@der:ope-orthogonal).
- *Sóng chạy.* Muốn có bình phương phẳng thì ở mỗi vị trí cần hai con số, tức là một số phức. Kim quay dọc theo đường thẳng cho động lượng (@law:ope-momentum), và quay theo thời gian cho năng lượng (@law:ope-time).
- *Đứng yên.* Ở trạng thái chỉ có một năng lượng, mọi kim quay cùng nhau, và không đám mây nào chuyển động (@sec:ope-stands-still).
- *Các tổng.* Có hai năng lượng thì đám mây đung đưa, mỗi lượt mất $h/(E_2 - E_1)$ (@der:ope-swing). Một phép đo cho một trong các mức, với xác suất $\lvert c_j\rvert^2$ (@law:ope-shares).
- *Không cùng xác định.* Thứ tự của $\hat x$ và $\hat p$ có ý nghĩa, nên không trạng thái nào có cả hai xác định (@def:ope-commutator). Tích của hai độ trải không bao giờ dưới $\hbar/2$ (@thm:ope-uncertainty).
- *Một trang.* Sáu quy tắc, và quy tắc thứ sáu đến ở Chương 6 (@sec:ope-page).

## Các công thức và giới hạn của chúng

| Công thức | Số | Khi nào thì đúng |
| -------------------------------- | ------------ | ------------------------------ |
| $\langle A\rangle = \int\psi^*\hat A\psi\,\mathrm{d}x$ | @eq:ope-average | $\psi$ đã chuẩn hoá |
| $\Delta x = L\sqrt{\frac{1}{12} - \frac{1}{2\pi^2j^2}}$ | @eq:ope-spread-of-box | mức $j$ của hộp phẳng |
| $\hat A\psi = a\psi$ | @eq:ope-eigen | chỉ với các hàm riêng của $\hat A$ |
| $\hat p = -\mathrm{i}\hbar\,\frac{\mathrm{d}}{\mathrm{d}x}$ | @eq:ope-momentum | một hướng |
| $\mathrm{i}\hbar\,\frac{\partial\Psi}{\partial t} = \hat H\Psi$ | @eq:ope-time | giữa hai phép đo, chậm so với ánh sáng |
| $t_\mathrm{s} = \frac{h}{E_2 - E_1}$ | @eq:ope-swing-time | tổng của hai mức |
| $c_j = \int\psi_j\psi\,\mathrm{d}x$ | @eq:ope-share | hàm thực; nếu không thì $\psi_j$ có dấu sao |
| $P_j = \lvert c_j\rvert^2$ | @eq:ope-chance-of-result | mỗi kết quả ứng với một trạng thái |
| $\Delta x\,\Delta p \ge \frac{\hbar}{2}$ | @eq:ope-uncertainty | mọi trạng thái, cùng một hướng |

Có ba con số đáng thuộc lòng: $\hbar^2/2m_\mathrm{e} = 0{,}0381$ eV nm², cái kim của 1 eV quay một vòng hết 4,14 fs, và mức 1 của hộp nào cũng có tích 0,568 $\hbar$.

## Kí hiệu

| Kí hiệu | Ý nghĩa và đơn vị | Ở đâu |
| ------------ | -------------------------------------------- | ------------ |
| $\psi$, $\Psi$ | hàm của vị trí; hàm của vị trí và thời gian | @eq:ope-running-in-time |
| $\langle A\rangle$ | trung bình của một đại lượng trong một trạng thái | @def:ope-average |
| $\Delta x$, $\Delta p$ | độ trải của vị trí, nm; của động lượng, kg m/s | @def:ope-spread |
| $\hat H$, $\hat T$, $\hat V$, $\hat x$, $\hat p$ | toán tử của năng lượng, năng lượng chuyển động, thế năng, vị trí và động lượng | @fig:ope-table-of-operators |
| $k$ | số sóng, $2\pi/\lambda$, 1/nm | @eq:ope-running |
| $\omega$ | tốc độ quay của kim, $E/\hbar$, 1/s | @eq:ope-running-in-time |
| $\psi^*$ | hàm có −i thay cho i | @eq:ope-square-with-star |
| $c_j$ | phần góp của trạng thái $j$ trong một tổng | @eq:ope-share |
| $t_\mathrm{s}$ | thời gian của một lượt đung đưa, fs | @eq:ope-swing-time |
| $[\hat A, \hat B]$ | hiệu của hai thứ tự | @def:ope-commutator |

## Sáu câu hỏi cho ngày mai

Hãy gấp sách lại và trả lời sau một ngày. Câu nào không nhớ ra thì xem lại mục ghi trong ngoặc.

1. Ở mức nào của cái hộp thì vị trí trung bình là chỗ không bao giờ gặp electron? (@sec:ope-average-of-nowhere)
2. Làm sao thử xem một hàm có phải là hàm riêng của một toán tử không? (@sec:ope-four-functions)
3. Vì sao một sóng chỉ có những số thường thì không chạy được? (@sec:ope-sine-will-not-do)
4. Trong một trạng thái phải có gì thì đám mây của nó mới chuyển động? (@sec:ope-two-hands)
5. Một trạng thái là mức 1 đến 99 %. Đo năng lượng của nó một lần thì được gì? (@sec:ope-one-energy)
6. Vì sao một dụng cụ tốt hơn không giúp được gì trước hệ thức bất định? (@sec:ope-not-the-instrument)
