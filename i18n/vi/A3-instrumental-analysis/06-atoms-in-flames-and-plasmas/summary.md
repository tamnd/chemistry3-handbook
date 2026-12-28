---
title: "title: Tóm tắt"
source: content/A3-instrumental-analysis/06-atoms-in-flames-and-plasmas/summary.md
source_hash: f7b324e5
translator: agent:vi-2026-12
reviewed_by: ""
---

Phần mở đầu hỏi làm sao người ta tìm được sáu phần triệu gam sắt trong một lít nước, và chắc chắn được rằng đó là sắt. Nửa đầu của câu trả lời là các nguyên tử tự do và những vạch sắc nét của chúng. Nửa sau là một vạch thứ hai. @fig:flm-summary đặt ba loại máy cạnh nhau.

::: figure fig:flm-summary {fig=a3-06-summary-flame-furnace-plasma width=1}
Mỗi chỗ nóng dùng tốt vào việc gì, và phải hỏi gì trước khi chọn.
:::

1. *Trước hết là nguyên tử tự do.* Một giọt trở thành hạt khô, thành khí, thành nguyên tử, và cuối cùng thành ion. Ở mỗi bước, nguyên tử có thể mất đi, và con số trở nên quá nhỏ (@sec:flm-where-lost).
2. *Ít nguyên tử phát sáng, gần như tất cả có thể hấp thụ* (@law:flm-excited-share). Trong ngọn lửa 2500 K, một hoặc hai trong 10 000 nguyên tử natri (sodium) bị kích thích, còn với kẽm thì trong một trăm nghìn triệu nguyên tử chưa được một.
3. *Nóng thêm mười độ* làm ánh sáng phát ra thay đổi vài phần trăm, và số nguyên tử hấp thụ thì gần như không đổi (@ex:flm-ten-degrees).
4. *Một vạch hẹp hơn một cái khe* (@law:flm-line-in-a-band). Vì vậy ngọn đèn dùng cho phép hấp thụ được làm bằng chính nguyên tố ấy (@def:flm-hollow-cathode-lamp).
5. *Plasma nâng tất cả lên* (@def:flm-plasma). Nhìn một lần là đọc được nhiều kim loại, nhờ các vạch của nguyên tử và của ion.
6. *Cửa sổ rộng hơn một vạch* (@def:flm-spectral-interference). Phép thử là một vạch thứ hai của chính nguyên tố ấy.
7. *Các vạch tia X đến từ sâu bên trong nguyên tử* (@eq:flm-moseley). Chúng cho biết các nguyên tố của một đồng xu mà không làm nó hỏng, và chỉ cho biết về lớp vỏ.

Ở đây cái gì là đo thật, cái gì là mô hình? Các giới hạn, các giá trị hướng dẫn và vị trí các vạch lấy từ những nguồn công khai. Các phần nguyên tử bị kích thích và các bề rộng là do tính toán. Các số đọc của mẫu nước và độ cao của các pic là do chúng tôi đặt ra, và hình nào cũng ghi rõ điều đó.

Chương 7 rời các nguyên tử riêng lẻ và hỏi các phân tử, qua cách chúng dao động.

## Các công thức và giới hạn của chúng

| Công thức | Dùng vào việc gì | Khi nào sai |
| ---------------- | ------------------------ | ------------------------ |
| $N^*/N_0 = (g^*/g_0)\,\mathrm e^{-\Delta E/kT}$ | phần nguyên tử có thể phát sáng | nếu chất khí không có một nhiệt độ chung |
| $A_\mathrm{max} = -\log_{10}(1 - w/\Delta\lambda)$ | ngọn đèn phổ rộng thấy được gì ở một vạch hẹp | nếu ánh sáng trong dải không đều |
| $A = \log_{10}\dfrac{P_0 - P_\mathrm{off}}{P - P_\mathrm{off}}$ | độ hấp thụ bên cạnh ánh sáng của ngọn lửa | nếu ánh sáng ấy nhấp nháy cùng ngọn đèn |
| $E \approx \qty{10.2}{eV}\,(Z-1)^2$ | nguyên tố đứng sau một vạch tia X | lệch chừng 0,6 phần trăm với nickel (niken) và đồng |

## Kí hiệu

| Kí hiệu | Nghĩa | Ở đâu |
| ---------- | ------------------------------------------------ | ------------ |
| $N_0$, $N^*$ | số nguyên tử ở mức dưới và ở mức trên | @law:flm-excited-share |
| $g_0$, $g^*$ | số trạng thái của hai mức ấy | @law:flm-excited-share |
| $\Delta E$ | chiều cao của bậc, eV | @sec:flm-high-step |
| $w$ | bề rộng của một vạch, pm; trong Chương 9 là bề rộng của một pic | @law:flm-line-in-a-band |
| $\Delta\lambda$ | dải bước sóng mà cái khe cho qua, nm | @law:flm-line-in-a-band |
| $P_0$, $P$, $P_\mathrm{off}$ | ánh sáng với mẫu trắng, với mẫu, và khi đèn tắt | @ex:flm-flicker |
| $T$ | nhiệt độ, K, trên mọi trang của chương này | @law:flm-excited-share |

## Sáu câu hỏi cho ngày mai

Gập sách lại và trả lời các câu này, nói thành tiếng hoặc viết ra giấy. Mục trong ngoặc cho biết phải tìm ở đâu.

1. Kể năm bước của một giọt, và một cách làm mất nguyên tử ở một bước. (@sec:flm-drop)
2. Vì sao kẽm không phát sáng trong ngọn lửa, và ở đâu thì nó phát sáng? (@sec:flm-zinc)
3. Vì sao một ngọn đèn của chính nguyên tố ấy tốt hơn một ngọn đèn trắng? (@sec:flm-same-element)
4. Vì sao ngọn đèn nhấp nháy? (@sec:flm-five-boxes)
5. Một pic nằm ở chỗ của kẽm. Bạn làm gì trước khi viết "kẽm"? (@sec:flm-second-line)
6. Một vạch tia X của đồng xu cho biết gì, và không cho biết gì? (@sec:flm-coin)
