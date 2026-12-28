---
title: Tóm tắt
source: content/P7-electrochemistry/11-listening-to-an-electrode/summary.md
source_hash: 258c4758
translator: agent:vi-2026-12
reviewed_by: ""
---

Một sóng nhỏ của điện áp đi vào, và một sóng của dòng điện dội lại. Tỉ số và góc của chúng là một mũi tên, và khi đi từ sóng nhanh đến sóng chậm, ngọn mũi tên vẽ ra một đường cong. @fig:imp-summary-map vẽ con đường đi qua cả chương.

::: figure fig:imp-summary-map {fig=p7-11-summary-map width=1}
Từ một cái gõ lên điện cực đến câu hỏi phần nào chậm. Các ô bên phải nói những gì bạn phải biết từ bên ngoài đường cong.
:::

1. Tổng trở là tỉ số của hai mũi tên đang quay, điện áp chia cho dòng điện (@def:imp-impedance). Thời gian biến mất.
2. Phần cùng nhịp là $Z'$, phần lệch một phần tư vòng là $Z''$. Cả hai đều đo được. Ta vẽ $-Z''$ lên trên, với một thang cho cả hai trục.
3. Sóng phải nhỏ, 5 đến 10 mV. Phép thử: một sóng cao bằng một nửa cho cùng một điểm.
4. Điện trở là một điểm cố định, lớp là một vạch đứng, và các bộ phận nối tiếp thì cộng lại (@law:imp-three-parts).
5. Bước qua song song với lớp của nó làm ra một nửa vòng tròn. Đầu trái của nó là chất lỏng, bề rộng của nó là $R_\mathrm{ct}$, và tần số ở đỉnh cho $C_\mathrm{d}$ (@der:imp-half-circle).
6. Bề rộng cho mật độ dòng trao đổi trong lúc điện cực vẫn nghỉ (@der:imp-from-butler-volmer).
7. Diện tích gấp đôi làm cái cung nhỏ còn một nửa, tính bằng ôm. Đỉnh giữ nguyên tần số.
8. Chất phản ứng phải tự đi thì trả lời muộn một phần tám vòng và làm ra một vạch 45° (@law:imp-slow-walk).
9. Trong một chất lỏng đứng yên, đầu chậm của phổ cho biết cái gì sẽ cản một dòng điện một chiều. Cái cung kết thúc trên trục nghĩa là bước qua, và vạch 45° nghĩa là con đường.
10. Một cái cung thật thì dẹt, vì nhiều chỗ có nhiều thời gian.
11. Hai mạch có thể có cùng một phổ. Muốn đặt tên cho một cái cung thì cần một lí do thứ hai từ bên ngoài đường cong.
12. Các fara của một khối carbon xốp đến muộn, vì sóng nhanh chỉ nạp đầy miệng các lỗ.

## Các công thức và giới hạn của chúng

| Công thức | Số | Đúng khi |
| ------------------------------ | ------------ | ------------------------------ |
| $Z = \frac{E_1}{j_1}\mathrm{e}^{-\mathrm{i}\varphi}$ | @eq:imp-impedance | sóng nhỏ |
| $Z = R_\mathrm{s} + \frac{R_\mathrm{ct}}{1+\mathrm{i}\omega R_\mathrm{ct}C_\mathrm{d}}$ | @eq:imp-circle | một bước qua, một lớp nhẵn, chất phản ứng lúc nào cũng có sẵn |
| $\omega_\text{đỉnh}R_\mathrm{ct}C_\mathrm{d} = 1$ | @eq:imp-top | như trên |
| $R_\mathrm{ct} = \frac{RT}{Fj_0}$ | @eq:imp-exchange | một electron, gần trạng thái nghỉ |
| $Z_\mathrm{w} = \sigma_\mathrm{w}\frac{1-\mathrm{i}}{\sqrt\omega}$ | @eq:imp-warburg | kim loại phẳng, chất lỏng đứng yên, sâu hơn $\ell$ |
| $\ell = \sqrt{2D/\omega}$ | @eq:imp-depth | như trên |

## Kí hiệu

| Kí hiệu | Ý nghĩa và đơn vị | Ở đâu |
| ------------ | -------------------------------------------- | ------------ |
| $Z$, $Z'$, $Z''$ | tổng trở và hai phần của nó, ôm m² (trong bảng: ôm cm²), hoặc ôm cho cả một pin | @sec:imp-one-arrow |
| $\nu$, $\omega$ | tần số, Hz, và $2\pi\nu$, 1/s | @sec:imp-two-waves |
| $\varphi$ | góc mà dòng điện đi trước điện áp | @sec:imp-two-waves |
| $R_\mathrm{s}$ | điện trở của chất lỏng trước điện cực, ôm m² | @sec:imp-the-curve |
| $R_\mathrm{ct}$ | điện trở của bước qua, ôm m² | @sec:imp-the-curve |
| $C_\mathrm{d}$ | điện dung của lớp, F/m² | @sec:imp-three-parts |
| $\sigma_\mathrm{w}$ | thừa số của việc tự đi, ôm m² $\text{s}^{-1/2}$ | @sec:imp-why-forty-five |
| $\ell$ | độ sâu mà một sóng nồng độ vươn tới, m | @sec:imp-hollow |

## Những con số nên nhớ

| Cái gì | Con số |
| -------------------------------------------- | ------------ |
| độ cao của sóng | 5 đến 10 mV |
| dòng trao đổi 1 mA/cm² | 25,7 ôm cm² |
| đỉnh của cái cung khi ấy, với 20 µF/cm² | khoảng 300 Hz |
| một sóng 1 Hz vươn vào nước | 15 µm |
| một pin cỡ 21700, điện trở ở chỗ cắt | khoảng 14 miliôm |

## Gập sách lại

1. Vẽ hai sóng và biến chúng thành một điểm.
2. Vẽ một nửa vòng tròn và viết ba con số bên cạnh. Con số nào trong đó cần một tần số?
3. Vì sao việc tự đi trả lời muộn một phần tám vòng?
4. Phổ kết thúc bằng một vạch đi lên. Khi nào thì khuấy có ích, và khi nào thì không?
5. Một người bạn cho bạn xem một đường khớp hoàn hảo. Bạn hỏi câu nào trước tiên?
