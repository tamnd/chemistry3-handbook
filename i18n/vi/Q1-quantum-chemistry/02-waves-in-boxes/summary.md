---
title: Tóm tắt
source: content/Q1-quantum-chemistry/02-waves-in-boxes/summary.md
source_hash: 3d14d44a
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy nhìn @fig:box-summary-box. Bạn có kể lại được cả chương bằng bốn hình này mà không cần công thức nào không?

::: figure fig:box-summary-box {fig=q1-02-summary-box width=1}
Phương trình như một độ cong, các mức của cái hộp, cái đuôi trong tường, và cái vòng với các cặp mức của nó.
:::

- *Phương trình.* Độ cong của sóng chia cho độ cao cho biết năng lượng chuyển động ở một chỗ (@law:box-wave-equation). Nơi nào $E$ cao hơn $V$ thì hàm sóng quay về phía trục. Nơi nào thấp hơn thì nó rời xa trục (@sec:box-bend-away).
- *Các mức.* Với năng lượng nào phương trình cũng có một đường cong. Gần như tất cả đều chạy vọt đi. Số ít đường vừa ở cả hai đầu là các mức (@sec:box-too-low-too-high).
- *Cái hộp phẳng.* Các năng lượng tăng theo $j^2$ và giảm theo $1/L^2$ (@law:box-levels). Hàm thứ $j$ có $j - 1$ nút (@der:box-nodes).
- *Xác suất.* Diện tích dưới $\psi^2$ bằng một, và diện tích trên một đoạn là xác suất của đoạn ấy (@def:box-normalized). Mức không phải là một chỗ (@sec:box-level-is-not-a-place).
- *Thuốc nhuộm.* Đếm electron và đếm liên kết, rồi cái hộp cho màu, sai chừng một phần năm. Mạch dài hơn thì hấp thụ ánh sáng đỏ hơn (@ex:box-four-dyes). Thêm một đoạn ở hai đầu chữa được phần lớn sai số, nhưng không hết (@lab:box-the-dyes-of-kuhn).
- *Tường mềm.* Sóng ngấm vào tường, và mức nào cũng thấp xuống. Trên đỉnh tường, năng lượng nào cũng được phép (@sec:box-soft-levels).
- *Xuyên hầm.* Trong tường, hàm sóng giảm theo hàm mũ, trên chừng cỡ một nguyên tử. Ở sau một bức tường mỏng, electron có năng lượng như trước, và chỉ xác suất nhỏ đi (@law:box-decay).
- *Hai cái giếng.* Electron dùng chung có một mức thấp hơn và một mức cao hơn mức của một cái giếng riêng lẻ (@sec:box-two-wells).
- *Vòng và hình vuông.* Cái gì quay đi mà vẫn như cũ thì có các mức đi thành cặp (@sec:box-degenerate).

## Các công thức và giới hạn của chúng

| Công thức | Số | Khi nào thì đúng |
| ------------------------------ | ------------ | ------------------------------ |
| $-\frac{\hbar^2}{2m_\mathrm{e}}\frac{\mathrm{d}^2\psi}{\mathrm{d}x^2} + V\psi = E\psi$ | @eq:box-wave-equation | một electron, một hướng, năng lượng cố định |
| $E_j = \frac{j^2h^2}{8m_\mathrm{e}L^2}$ | @eq:box-levels | sàn phẳng, tường cứng |
| $\psi_j = \sqrt{\frac 2L}\,\sin\frac{j\pi x}{L}$ | @eq:box-height | như trên, đã chuẩn hoá |
| $\Delta E = \frac{h^2}{8m_\mathrm{e}L^2}(N + 1)$ | @eq:box-gap | $N$ electron, mỗi mức hai electron, không đẩy nhau |
| $\kappa = \sqrt{2m_\mathrm{e}(V - E)}/\hbar$ | @eq:box-decay | tường phẳng, $V$ cao hơn $E$ |
| $E_j = \frac{j^2h^2}{2m_\mathrm{e}L^2}$ | @eq:box-ring | vòng phẳng, $j = 0, \pm1, \pm2, \ldots$ |

Có ba con số đáng thuộc lòng: $h^2/8m_\mathrm{e} = 0{,}376$ eV nm², $hc = 1240$ eV nm, và cái đuôi dài chừng 0,1 nm trong bức tường 4 eV.

## Kí hiệu

| Kí hiệu | Ý nghĩa và đơn vị | Ở đâu |
| ------------ | -------------------------------------------- | ------------ |
| $\psi$ | hàm sóng, trên một đường thẳng tính bằng 1/√nm | @law:box-wave-equation |
| $E$, $V$ | năng lượng toàn phần và thế năng của electron, eV | @law:box-wave-equation |
| $\hbar$ | $h/2\pi$, J s | @eq:box-motion |
| $\lambda$ | bước sóng, của electron hoặc của ánh sáng, nm | @eq:box-bend-of-sine |
| $L$ | chiều dài của hộp hoặc của vòng, nm | @law:box-levels |
| $j$ | số của mức | @law:box-levels |
| $P$ | xác suất tìm thấy electron trong một đoạn | @eq:box-chance |
| $N$ | số electron trong hộp | @eq:box-dye-length |
| $s$ | bề rộng một bước của bút chì, nm | @sec:box-one-step |
| $\kappa$ | hàm sóng giảm nhanh đến đâu trong tường, 1/nm | @eq:box-decay |
| $d$ | bề dày của tường, hoặc đoạn thêm của hộp, nm | @sec:box-far-side |

## Sáu câu hỏi cho ngày mai

Hãy gấp sách lại và trả lời sau một ngày. Câu nào không nhớ ra thì xem lại mục ghi trong ngoặc.

1. Độ cong của sóng cho bạn biết điều gì, và vì sao chỉ có bước sóng thì chưa đủ? (@sec:box-bend)
2. Vì sao chỉ một vài năng lượng được phép? (@sec:box-too-low-too-high)
3. Một cái hộp dài gấp đôi. Các mức của nó ra sao, và hình $\psi^2$ ra sao? (@sec:box-length)
4. Vì sao cái hộp cho cả bốn thuốc nhuộm một bước sóng quá ngắn? (@sec:box-fails)
5. Electron mất gì khi đi xuyên qua tường? (@sec:box-far-side)
6. Khi nào hai trạng thái bắt buộc phải có cùng năng lượng? (@sec:box-degenerate)
