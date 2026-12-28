---
title: Tám nhiệt độ và một độ dốc
source: content/T4-industrial-chemistry/03-hydrogen-and-synthesis-gas/08-reading-k.md
source_hash: 3acd83d8
translator: agent:vi-2026-12
reviewed_by: ""
---

**Chưa có người nào làm thử.** Một chương trình đã tính các con số của bài thực hành này, và chưa bạn đọc nào vẽ các đường.

## Câu hỏi

Bạn có hai con số của một phản ứng ở 25 °C. Với chúng, bạn đi được bao xa? Đến 1000 °C được không? Và đến đó thì sai bao nhiêu?

Trước khi tính, hãy đoán: với reforming, phép tính đơn giản cho hằng số ở 850 °C (gần đúng, nhỏ hơn ba lần, nhỏ hơn ba mươi lần).

::: lab lab:rfm-reading-k (Độ dốc là một lượng nhiệt) {kind=activity materials=none}

Bạn cần một máy tính bỏ túi có $\ln$ và $\mathrm{e}^x$, giấy kẻ ô hoặc một bảng tính, và một giờ. Không cần chất nào.

**Bảng số.** Mọi con số là cho 25 °C và 1 bar, và mọi chất đều ở thể khí [@wagman1968].

| Chất khí | $\Delta_\mathrm{f}H^\circ$, kJ/mol | $S^\circ$, J/(K mol) | $C_p^\circ$, J/(K mol) |
| --- | ---: | ---: | ---: |
| $\ce{H2}$ | 0 | 130,68 | 28,82 |
| $\ce{H2O}$ | −241,82 | 188,82 | 33,58 |
| $\ce{CO}$ | −110,52 | 197,67 | 29,12 |
| $\ce{CO2}$ | −393,51 | 213,74 | 37,11 |
| $\ce{CH4}$ | −74,81 | 186,26 | 35,31 |

**Phần 1. Vạch thẳng.**

1. Tính $\Delta H^\circ$ và $\Delta S^\circ$ của reforming và của phản ứng chuyển hoá: phần đi ra trừ phần đi vào, mỗi số nhân với hệ số của nó trong phương trình.
2. Từ $\Delta G^\circ = -RT\ln K$ ta có
$$ \ln K = -\frac{\Delta H^\circ}{R}\cdot\frac{1}{T} + \frac{\Delta S^\circ}{R} . $$ {#eq:rfm-straight-line}
Tính $\ln K$ của cả hai phản ứng ở 300, 400, 500, 600, 700, 800, 900 và 1000 °C. Lấy $T$ theo kelvin và $R = 8{,}314$ J/(K mol).
3. Vẽ $\ln K$ theo chiều lên và $1000/T$ về bên phải. Đặt thước dọc theo các điểm.
4. Đọc độ dốc giữa điểm đầu và điểm cuối. Nhân nó với $-R$. Bạn được gì?
5. Mỗi vạch cắt số không ở đâu? Hãy đổi chỗ này trở lại thành một nhiệt độ.

**Phần 2. Chỗ uốn cong.**

6. Tính $\Delta C_p^\circ$ của cả hai phản ứng từ cột cuối.
7. Nhiệt và entropy tăng theo nhiệt độ khi $\Delta C_p^\circ$ khác không. Nếu bản thân $\Delta C_p^\circ$ giữ nguyên thì $\ln K$ được cộng thêm lượng
$$ \frac{\Delta C_p^\circ}{R}\left(\ln\frac{T}{T_0} - 1 + \frac{T_0}{T}\right) , \qquad T_0 = \qty{298.15}{K} . $$ {#eq:rfm-bend}
Hãy cộng nó vào mười sáu con số của bạn, và vẽ các điểm mới bằng màu khác.
8. Làm lại bước 4 và bước 5 với các điểm mới.

:::

## So sánh {#sec:rfm-k-compare}

Hãy tự vẽ trước.

| °C | $1000/T$ | reforming, đường thẳng | có uốn cong | chuyển hoá, đường thẳng | có uốn cong |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 300 | 1,745 | −17,44 | −16,46 | 3,58 | 3,65 |
| 400 | 1,486 | −11,01 | −9,57 | 2,30 | 2,40 |
| 500 | 1,293 | −6,25 | −4,35 | 1,34 | 1,48 |
| 600 | 1,145 | −2,58 | −0,24 | 0,61 | 0,77 |
| 700 | 1,028 | 0,34 | 3,09 | 0,03 | 0,22 |
| 800 | 0,932 | 2,71 | 5,85 | −0,45 | −0,23 |
| 900 | 0,852 | 4,68 | 8,19 | −0,84 | −0,60 |
| 1000 | 0,785 | 6,34 | 10,19 | −1,17 | −0,90 |

**Độ dốc là nhiệt.** Với reforming, nó là $(-17{,}44 - 6{,}34)/(1{,}745 - 0{,}785) = -24{,}8$, tính bằng nghìn kelvin. Nhân với $-8{,}314$ thì được $+206$ kJ/mol. Bạn đã đưa một lượng nhiệt vào và lấy lại đúng nó. Điều đó không chứng minh gì về methane, nhưng cho thấy hình vẽ của bạn đúng. Đi theo chiều ngược lại thì đó là một công cụ: *ai đã đo $K$ ở vài nhiệt độ thì được luôn nhiệt của phản ứng, chỉ bằng một cái thước.* Ở Chương 4, bạn sẽ làm điều này với những con số do người ta đo.

**Một đường đi xuống và một đường đi lên.** Trên tờ giấy này, phía nóng ở bên trái. Reforming nhận nhiệt, và đường của nó đi xuống về bên phải. Phản ứng chuyển hoá toả nhiệt, và đường của nó đi lên về bên phải.

**Chỗ uốn cong.** $\Delta C_p^\circ$ là $+46{,}7$ J/(K mol) với reforming và $+3{,}2$ với phản ứng chuyển hoá. Khi tính cả nó, độ dốc của reforming giữa điểm đầu và điểm cuối cho 231 kJ/mol, một kiểu trung bình trên cả quãng đường. Ở 25 °C nó là 206,1, còn ở 650 °C là 235. Với phản ứng chuyển hoá thì hầu như không có gì xảy ra, −39 thay cho −41.

**Phép tính đơn giản sai bao nhiêu?** Ở 850 °C, đường thẳng cho $\ln K = 3{,}74$, nên $K = 42$. Có uốn cong thì là 7,07, nên $K = 1171$, gần *ba mươi lần* nhiều hơn. Và chỗ uốn cong đi quá đà. Nó coi $\Delta C_p^\circ$ là cố định, mà điều này không đúng. Methane nóng và hơi nước nóng bắt đầu rung, chúng nhận ngày càng nhiều nhiệt, và phần hơn của các sản phẩm tan dần. Với reforming, $\Delta C_p^\circ$ là 46 J/(K mol) ở 25 °C, 26 ở 400 °C và chỉ còn 7 ở 850 °C. Khi một chương trình đi theo điều này với các nhiệt dung đã đo [@nistheats2026; @nistmethane2026; @nistcarbonmonoxide2026], nó tìm ra $K = 524$. Mọi đường cong của chương này đều được làm như thế.

| Ở 850 °C và 25 bar, S/C = 3 | $K$ của reforming | methane còn lại | $K = 1$ ở |
| --- | ---: | ---: | ---: |
| đường thẳng, nhiệt và entropy cố định | 42 | 47 phần trăm | 687 °C |
| có uốn cong, $\Delta C_p^\circ$ cố định | 1171 | 13 phần trăm | 607 °C |
| nhiệt dung thay đổi theo nhiệt độ | 524 | 20 phần trăm | 619 °C |

Như thế là nhiều hay ít? Còn tuỳ câu hỏi. "Phản ứng này có cần lửa không?" Cả ba câu trả lời đều nói có. "Còn lại bao nhiêu methane?" Với con số thứ nhất, bạn sẽ xây nhầm nhà máy, còn với con số thứ hai, bạn sẽ hứa quá nhiều. *Một con số thô thì tốt cho phương hướng và tệ cho kích cỡ.* Và một phép sửa chưa phải là sự thật chỉ vì nó là phép sửa. Hãy hỏi xem nó còn bỏ qua điều gì.

**Điều còn thiếu.** Ở 25 bar, các chất khí không còn lí tưởng nữa, và một cái ống thật dừng lại trước cân bằng một chút. Chúng tôi đã bỏ qua cả hai điều. Vì thế các đường cong của chúng tôi là những mô hình.

**Nếu các con số của bạn lệch xa.** $\ln K$ nhỏ hơn một nghìn lần: nhiệt tính bằng kJ còn $R$ tính bằng J. Mọi điểm nằm trên một đường cong dốc: bạn đã lấy độ C cho $T$. Phản ứng chuyển hoá có dấu sai: bạn đã lấy "phần đi vào trừ phần đi ra".
