---
title: Tóm tắt
source: content/P5-molecular-spectroscopy/07-the-light-that-comes-back-changed/summary.md
source_hash: 59f40455
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy nhìn @fig:ram-summary-map và che nửa bên phải. Bạn của mỗi từ ở bên trái là gì?

::: figure fig:ram-summary-map {fig=p5-07-summary-map width=1}
Ánh sáng hồng ngoại và ánh sáng Raman như một đôi bạn: mỗi bên cần gì, cho gì, và cái gì chắn đường nó.
:::

- *Độ dời.* Một photon đi ngang một phân tử và để lại đó một bậc năng lượng. Độ dời thuộc về phân tử, màu thuộc về cái đèn (@def:ram-shift).
- *Một phần nhỏ.* Khoảng một photon trong một triệu đi ra đã đổi khác (@sec:ram-three-fates).
- *Đám mây phải thở.* Một điệu múa hiện ra trong ánh sáng Raman khi độ mềm của đám mây có một độ dốc ở chỗ nghỉ (@law:ram-cloud-must-change).
- *Không dừng ở giữa.* Mức vẽ bằng nét đứt không phải là một trạng thái. Cái đèn nào cũng cho vạch ấy, và lúc nào cũng ở cùng một khoảng cách (@sec:ram-no-level).
- *Hai phía.* Ánh sáng có thể mất một bậc cho bất kì phân tử nào, nhưng chỉ được thêm một bậc từ một phân tử đang có bậc ấy. Tỉ số là một nhiệt kế (@prop:ram-two-sides).
- *Mỗi lần hai bậc.* Trong mỗi vòng, một cây gậy cho xem đám mây của mình hai lần. Điều này cho một chiếc lược cho những phân tử không có lưỡng cực (@law:ram-turning-lines).
- *Khoảng cách đầu tiên.* Nó biết những răng nào vắng mặt: 1,5 bước khi có đủ, 0,75 khi chỉ có răng chẵn, 1,25 khi chỉ có răng lẻ (@ex:ram-first-line).
- *Đôi bạn.* Trong một phân tử có tâm, không điệu múa nào hiện ra trong cả hai loại ánh sáng (@law:ram-partners).

## Các công thức và giới hạn của chúng

| Công thức | Số | Đúng khi |
| ------------------------------------ | ------------ | ------------------------------ |
| $\Delta\tilde\nu = \tilde\nu_0 - \tilde\nu_\mathrm{out}$ | @eq:ram-shift | luôn luôn; đó là một định nghĩa |
| $(\mathrm{d}\alpha_\mathrm{p}/\mathrm{d}q)_0 \neq 0$ | @eq:ram-slope | độ đung đưa nhỏ, ánh sáng của đèn không bị hấp thụ |
| $\frac{I_\mathrm{gain}}{I_\mathrm{loss}} = \left(\frac{\tilde\nu_0+\tilde\nu}{\tilde\nu_0-\tilde\nu}\right)^4\mathrm{e}^{-hc\tilde\nu/kT}$ | @eq:ram-two-sides | một nhiệt độ; số mũ 3 khi đếm photon |
| $\Delta J = 0, \pm2$ | @eq:ram-steps-of-two | một phân tử thẳng quay tự do |
| $\Delta\tilde\nu = 4\tilde B(J+\frac32)$ | @eq:ram-turning-lines | một cây gậy cứng |

Có ba con số đáng thuộc lòng. Nitơ có vạch ở 2330 cm⁻¹ và oxygen ở 1556. Liên kết của nitơ dài 110 pm.

## Những chỗ hay sai

| Người ta nói | Điều đúng |
| ------------------------------ | ------------------------------------------ |
| "Phân tử nuốt photon." | Photon đi qua, và không có mức nào ở đó để dừng lại (@sec:ram-swallowed). |
| "Đèn mới cho độ dời mới." | Vạch dời chỗ, còn khoảng cách ở lại (@sec:ram-new-lamp). |
| "Không có vạch hồng ngoại thì không có chuyển động." | Không có lưỡng cực. Các nguyên tử vẫn múa (@sec:ram-stands-still). |
| "Mọi răng đều có mặt." | Hãy nhìn khoảng cách đầu tiên (@sec:ram-teeth-oxygen). |
| "Các điểm nằm trên một đường thẳng, vậy các số đúng." | Đường thẳng còn phải đi qua số 0 (@lab:ram-rasetti-1929). |

## Kí hiệu

| Kí hiệu | Ý nghĩa và đơn vị | Ở đâu |
| ------------ | -------------------------------------------- | ------------ |
| $\tilde\nu_0$, $\tilde\nu_\mathrm{out}$ | ánh sáng của đèn, ánh sáng đi ra, cm⁻¹ | @eq:ram-shift |
| $\Delta\tilde\nu$ | độ dời Raman, cm⁻¹ | @eq:ram-shift |
| $\alpha_\mathrm{p}$ | độ phân cực hoá, tức độ mềm của đám mây, trong các bảng ghi bằng Å³ | @eq:ram-dipole |
| $\alpha_0$, $\alpha_1$ | trung bình của nó, và nó lên xuống bao xa trong một điệu múa | @eq:ram-three-notes |
| $\mathcal E$, $\mu$ | điện trường của ánh sáng, và lưỡng cực do nó tạo ra | @eq:ram-dipole |
| $q$ | độ dịch chuyển trong một điệu múa | @eq:ram-slope |
| $I_\mathrm{gain}$, $I_\mathrm{loss}$ | độ mạnh của phía được và phía mất | @eq:ram-two-sides |
| $\tilde B$, $J$ | hằng số quay, cm⁻¹, và số lượng tử quay | @eq:ram-turning-lines |

## Sáu câu hỏi cho ngày mai

1. Vì sao trục của một phổ Raman không có màu nào trên đó?
2. Một điệu múa làm đổi độ mềm của đám mây như nhau về cả hai phía. Ánh sáng Raman có thấy nó không?
3. Bạn chỉ có phía mất của một phổ. Bạn còn đọc được nhiệt độ không?
4. Năm chiếc răng đầu tiên của một chiếc lược bị che. Làm sao bạn tìm ra số của những răng còn lại?
5. Vì sao một lưỡng cực nhận ra đầu nào của phân tử ở trên, còn một đám mây thì không?
6. Mẫu của bạn ở trong nước và trong thuỷ tinh. Bạn lấy loại ánh sáng nào?
