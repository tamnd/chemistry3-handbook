---
title: Tóm tắt
source: content/Q1-quantum-chemistry/04-molecules-that-vibrate-and-turn/summary.md
source_hash: 1a30abc4
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy nhìn @fig:vib-summary-two-ladders. Cái thang nào của sự rung và cái nào của sự quay? Ánh sáng thấy gì ở mỗi cái?

::: figure fig:vib-summary-two-ladders {fig=q1-04-summary-two-ladders width=1}
Hai cái thang. Lò xo có các bước bằng nhau và một bậc thấp nhất nằm trên đáy. Phân tử quay có các bước lớn dần, bắt đầu từ không, và càng lên cao thì mỗi mức càng có nhiều trạng thái.
:::

- *Thung lũng.* Ở gần điểm thấp nhất, liên kết nào cũng là một lò xo. Hai nguyên tử gắn vào nó chuyển động như một khối lượng $m_\mathrm{r}$ (@der:vib-reduced-mass).
- *Cái thang.* Hình chuông là nghiệm của phương trình sóng cho lò xo, và một cái máy nhỏ làm ra từng mức kế tiếp từ đó. Mọi bước đều là $\hbar\omega$ (@law:vib-ladder).
- *Không bao giờ đứng yên.* Vị trí xác định trả bằng chuyển động, đám mây rộng trả bằng lò xo. Tổng rẻ nhất là $\tfrac12\hbar\omega$, và không ai lấy nó đi được (@der:vib-two-costs).
- *Đồng vị.* Khối lượng khác trong cùng một thung lũng: hằng số lực giữ nguyên, còn vạch, mức thấp nhất và năng lượng phá liên kết thì thay đổi (@sec:vib-isotopes).
- *Liên kết thật.* Càng lên gần đỉnh, các bước càng nhỏ, và cái thang có kết thúc. Thêm một con số thì sửa được nửa dưới, không sửa được đoạn cuối (@law:vib-anharmonic).
- *Sự quay.* Sóng trên một quả cầu phải khép lại với chính nó. Các mức là $J(J+1)$, mỗi mức có $2J+1$ trạng thái (@law:vib-rotor). Mũi tên của moment động lượng không bao giờ nằm đúng trên trục (@law:vib-angular-momentum).
- *Các tỉ lệ.* Trong một căn phòng ấm, gần như mọi liên kết đều ở bậc thấp nhất, còn các phân tử thì cùng lúc quay ở nhiều mức. Với $\ce{CO}$, mức đông nhất là $J = 7$ (@ex:vib-most-frequent-turn).
- *Một phổ.* Các bước lớn dần cho những vạch cách đều nhau. Khoảng cách giữa các vạch cho độ dài của liên kết, và sự giảm rất nhỏ của chúng cho độ cứng của nó (@sec:vib-stretch).

## Các công thức và giới hạn của chúng

| Công thức | Số | Khi nào thì đúng |
| ------------------------------ | ------------ | ------------------------------ |
| $m_\mathrm{r} = \frac{m_1m_2}{m_1+m_2}$ | @eq:vib-reduced-mass | hai vật, chỉ có lực giữa chúng |
| $E_v = \hbar\omega(v+\tfrac12)$, $\omega = \sqrt{k_\mathrm{f}/m_\mathrm{r}}$ | @eq:vib-ladder | thung lũng là một parabol |
| $(\Delta x)^2 = \hbar/(2m_\mathrm{r}\omega)$ | @eq:vib-spread | trạng thái thấp nhất của một lò xo |
| $E_v/(hc) = \tilde\omega_\mathrm{e}(v+\tfrac12) - \tilde\omega_\mathrm{e}x_\mathrm{e}(v+\tfrac12)^2$ | @eq:vib-anharmonic | nửa dưới của cái thang, công thức làm cho khớp |
| $E_J = \frac{\hbar^2}{2I}J(J+1)$, $I = m_\mathrm{r}R^2$ | @eq:vib-rotor-levels | phân tử có độ dài cố định, tự do trong chất khí |
| $L = \hbar\sqrt{J(J+1)}$, $L_z = M\hbar$ | @eq:vib-length-of-l | mọi trạng thái có $J$ và $M$ xác định |
| $h\nu = \frac{\hbar^2}{2I}\,2(J+1)$ | @eq:vib-lines | ánh sáng làm quay một phân tử có hai đầu khác nhau |

Có ba con số đáng thuộc lòng. Liên kết đôi hay ba thì cứng, từ 1000 đến 2300 N/m, còn liên kết đơn thì từ dưới 200 đến gần 600. Một căn phòng ấm có 207 cm⁻¹, tức là 2,5 kJ/mol. Và 1 cm⁻¹ là 0,012 kJ/mol.

## Kí hiệu

| Kí hiệu | Ý nghĩa và đơn vị | Ở đâu |
| ------------ | -------------------------------------------- | ------------ |
| $R$, $R_\mathrm{e}$ | khoảng cách giữa hai hạt nhân, và khoảng cách ở điểm thấp nhất, pm | @sec:vib-parabola |
| $x$ | $R - R_\mathrm{e}$, pm | @eq:vib-spring |
| $k_\mathrm{f}$ | hằng số lực, N/m | @eq:vib-spring |
| $m_\mathrm{r}$ | khối lượng rút gọn, kg hoặc u | @eq:vib-reduced-mass |
| $\omega$ | tần số góc, 1/s | @eq:vib-omega |
| $b$ | độ dài của hình chuông, pm | @eq:vib-length |
| $v$ | số thứ tự của mức rung, 0, 1, 2 và tiếp nữa | @law:vib-ladder |
| $\Delta x$ | độ trải của khoảng cách, pm | @eq:vib-spread |
| $\tilde\omega_\mathrm{e}$, $\tilde\omega_\mathrm{e}x_\mathrm{e}$ | hai hằng số của một liên kết thật, cm⁻¹ | @eq:vib-anharmonic |
| $I$ | moment quán tính, kg m² | @eq:vib-inertia |
| $J$, $M$ | các số của sự quay | @law:vib-rotor |
| $L$, $L_z$ | moment động lượng, và hình chiếu của nó lên một trục, J s | @eq:vib-length-of-l |
| $B$, $D$ | các hằng số trong dãy vạch của một phân tử quay, Hz | @eq:vib-stretch-line |

## Sáu câu hỏi cho ngày mai

1. Vì sao một liên kết không thể đứng yên ở đáy thung lũng của nó? Hãy nói lí do mà không dùng phương trình.
2. Vạch của một liên kết lên cao gấp đôi. Lò xo đã cứng lên bao nhiêu, hoặc khối lượng đã nhỏ đi bao nhiêu?
3. Ở $\ce{H2}$ và $\ce{D2}$, cái gì giống nhau và cái gì không?
4. Vì sao sự quay không có năng lượng điểm không?
5. Mức $J = 5$ có bao nhiêu trạng thái, và vì sao?
6. Một phổ có các vạch cách đều nhau. Bạn làm gì để lấy ra một độ dài từ đó?
