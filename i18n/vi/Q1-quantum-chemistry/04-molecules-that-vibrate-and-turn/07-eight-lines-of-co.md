---
title: Tám vạch của CO
source: content/Q1-quantum-chemistry/04-molecules-that-vibrate-and-turn/07-eight-lines-of-co.md
source_hash: 4b36b3ed
translator: agent:vi-2026-12
reviewed_by: ""
---

**Một bài thực hành trên giấy.** Bạn cần tám con số, một máy tính bỏ túi và giấy kẻ ô vuông. Một chương trình đã lấy các con số từ danh mục và so chúng với tệp số liệu. Chưa có người nào so chúng.

## Câu hỏi

Liên kết trong carbon monoxide dài bao nhiêu, và cứng đến đâu? Bạn chỉ được dùng các vạch vô tuyến. Và ở phần thứ hai: hydrogen chloride nặng có tuân theo quy tắc của lò xo hoàn hảo không?

::: lab lab:vib-co-and-its-lines (Độ dài và độ cứng từ một danh sách in sẵn) {kind=data data=co-lines}

Ở đây bạn chỉ làm việc với các con số. Carbon monoxide là một chất độc mà không ai ngửi thấy được, và không có việc nào trong bài thực hành này cần đến chất khí ấy.

Tám vạch đầu tiên của $\ce{^{12}C^{16}O}$ trong danh mục của Jet Propulsion Laboratory [@jplco2026]:

| Từ $J$ lên $J + 1$ | Tần số, MHz | Chia cho $J + 1$, MHz | $(J + 1)^2$ |
| --- | ---: | --- | --- |
| 0 lên 1 | 115 271,2018 | | |
| 1 lên 2 | 230 538,0000 | | |
| 2 lên 3 | 345 795,9899 | | |
| 3 lên 4 | 461 040,7682 | | |
| 4 lên 5 | 576 267,9305 | | |
| 5 lên 6 | 691 473,0763 | | |
| 6 lên 7 | 806 651,8060 | | |
| 7 lên 8 | 921 799,7000 | | |

**Phần thứ nhất.**

1. Điền cột thứ ba và cột thứ tư. Hãy giữ lại mọi chữ số, vì phần thú vị nằm ở những chữ số cuối cùng.
2. Vẽ cột thứ ba theo cột thứ tư. Cho thang bắt đầu ở 115 220 MHz.
3. Đặt một đường thẳng qua các điểm. Đọc giá trị của nó tại số không và độ dốc của nó. Theo @eq:vib-stretch-line, đó là $2B$ và $-4D$.
4. Tính $I = \hbar/(4\pi B)$, rồi tính độ dài của liên kết. Khối lượng rút gọn là $\qty{1.13850e-26}{kg}$.
5. Tính hằng số lực từ $D$ bằng @eq:vib-stretch.

**Phần thứ hai.** Các hằng số của hai chất khí, tính bằng cm⁻¹ [@huberherzberg2026]:

| Phân tử | $\tilde\omega_\mathrm{e}$ | $\tilde\omega_\mathrm{e}x_\mathrm{e}$ | $m_\mathrm{r}$, u |
| --- | ---: | ---: | ---: |
| $\ce{H^{35}Cl}$ | 2990,95 | 52,82 | 0,97959 |
| $\ce{D^{35}Cl}$ | 2145,16 | 27,18 | 1,90441 |

6. Tính bước đầu tiên của cả hai bằng @eq:vib-step. Tỉ số của chúng là bao nhiêu?
7. Tính tỉ số của hai $\tilde\omega_\mathrm{e}$, và căn bậc hai của tỉ số hai khối lượng.
8. Tính tỉ số của hai $\tilde\omega_\mathrm{e}x_\mathrm{e}$. Nó là luỹ thừa bậc mấy của tỉ số khối lượng?

:::

## So sánh

Hãy tự làm trước đã. Đây là các con số của chúng tôi.

- **Cột thứ ba.** 115 271,2018; 115 269,0000; 115 265,3300; 115 260,1921; 115 253,5861; 115 245,5127; 115 235,9723 và 115 224,9625 MHz.
- **Đường thẳng.** Nó bắt đầu ở 115 271,936 MHz và giảm 0,73395 MHz mỗi đơn vị. Vậy $B$ = 57 635,97 MHz và $D$ = 0,1835 MHz.
- **Độ dài.** $I = \qty{1.45604e-46}{kg.m^2}$ và $R$ = 113,09 pm.
- **Độ cứng.** $k_\mathrm{f}$ = 1880 N/m. Với số này, một lò xo hoàn hảo có vạch ở 2155 cm⁻¹. Hằng số $\tilde\omega_\mathrm{e}$ trong bảng là 2170 cm⁻¹, và bước đầu tiên là 2143.
- **Hai chất chloride.** Các bước đầu tiên là 2885,3 và 2090,8 cm⁻¹, có tỉ số 1,380. Vạch của $\ce{HCl}$ ở Mục 1 đứng ở 2886, vì một hằng số nhỏ thứ ba thêm vào 0,7. Tỉ số của các $\tilde\omega_\mathrm{e}$ là 1,3943, và căn bậc hai của tỉ số khối lượng cũng là 1,3943.
- **Các số hiệu chỉnh.** Tỉ số của chúng là 1,943, còn chính tỉ số khối lượng là 1,944.

**Số liệu nói gì.** Liên kết là một lò xo duy nhất. Nó lộ ra cả trong sự quay lẫn trong sự rung, và thay H bằng D không làm nó đổi. Vạch đầu tiên của một phân tử không phải là lò xo thuần tuý, và đó là toàn bộ lí do để tỉ số là 1,380 thay vì 1,394.

**Số liệu không nói gì.** Độ dài 113,09 pm thuộc về trạng thái thấp nhất của sự rung, không thuộc về điểm thấp nhất của thung lũng. Muốn đến được 112,83 pm, người ta phải đo cả các phân tử ở trạng thái $v = 1$, rồi từ đó đi xuống nửa bước.

**Câu hỏi cuối.** Danh mục in 11 chữ số cho vạch đầu tiên. Độ dài thì chỉ có được chừng ấy chữ số như con số yếu nhất trong phép tính. Đó là số nào: tần số, hằng số Planck, hay các khối lượng? Và thêm nhiều chữ số nữa thì mô hình một cái que có hai quả cầu có đúng hơn không?
