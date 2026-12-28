---
title: Sáu chất khí và một hàng lạ
source: content/Q2-computational-chemistry/06-from-one-molecule-to-a-mole/08-the-odd-row.md
source_hash: "69b7b40e"
translator: agent:vi-2026-12
reviewed_by: ""
---

Phần mở đầu của chương cho thấy một bảng có một hàng tồi, và @sec:ens-the-row đã giải thích nó. Bây giờ bạn tự làm, từ các sóng trở lên. Mọi đầu vào đều đo được. Bạn sẽ thấy rằng phần tính toán là phần dễ.

**Chưa có người nào làm thử.** Chúng tôi đã kiểm tra các con số bằng một chương trình, còn chưa ai làm bài này với một máy tính bỏ túi. Hãy dành một giờ, và làm bài thực hành thứ nhất trước bài này. Bài này không dùng chất nào cả.

*Bạn đoán.* Bạn đã biết chất khí lạ rồi. Trong ba phần, phần nào sẽ có lỗi, và $TS$ của lỗi ấy lớn bao nhiêu kJ/mol? ______

::: lab lab:ens-the-odd-row (Tìm ra nó, sửa nó, và nghi ngờ cách sửa) {kind=activity kit=kitchen materials="paper 2 pieces"}

**Đầu vào.** Nitơ và carbon monoxide đã làm xong ở @lab:ens-with-a-calculator. Còn lại bốn chất khí này. Các con số là đo được [@cccbdb2022], và các sóng trên 1700 cm⁻¹ được bỏ ra, vì chúng cho chưa đến 0,02 J/(mol K).

| | $M$, u | hằng số quay, cm⁻¹ | $s$ | sóng, cm⁻¹ |
| --- | ---: | --- | ---: | --- |
| $\ce{H2O}$ | 18,015 | 27,877; 14,512; 9,285 | 2 | 1595 |
| methane | 16,043 | 5,2412, ba lần | 12 | 1306 ba lần, 1534 hai lần |
| $\ce{CO2}$ | 44,009 | 0,39021 | 2 | 667 hai lần, 1333 |
| ethane | 30,070 | 2,5197; 0,6834; 0,6834 | 6 | 289, và mọi sóng khác cộng lại 2,74 J/(mol K) |

**1. Bay.** Dùng @eq:ens-fly-handy cho từng chất khí.

**2. Quay.** Với $\ce{CO2}$, lấy dạng dành cho một hàng nguyên tử thẳng, như ở bài thứ nhất. Với ba chất khí kia, dạng thứ hai của @eq:ens-turn ở 298,15 K co lại thành
$$ S_\mathrm{turn} = \qty{8.3145}{J/(mol K)}\times\left[\ln\frac{\qty{5287.2}{}}{s\sqrt{B_1B_2B_3}} + \qty{1.5}{}\right]. $$

**3. Dao động.** Dùng @eq:ens-shake cho từng sóng của bảng. Với ethane, chỉ tính sóng ở 289 cm⁻¹ rồi cộng 2,74 cho các sóng khác.

**4. Vẽ.** Cộng ba phần lại. Đặt một điểm vào @fig:ens-lab-measured cho mỗi chất khí trong sáu chất. Điểm nào nằm lệch khỏi vạch số không?

**5. Sửa.** Lấy entropy của sóng lạ ra và đặt 6,92 J/(mol K) vào, giá trị tính từ các mức trong đồ thị thật (@sec:ens-twist). Vẽ điểm mới.

**6. Nghi ngờ.** Đặt 12,09 vào, giá trị của một chuyển động quay tự do. Rồi đặt 6,21 vào, giá trị của quy tắc trộn. Bây giờ bạn có bốn tổng cho một chất khí. Nếu không có bảng, làm sao bạn biết nên tin tổng nào?

**Một dòng cho quyển sổ của bạn.** Bạn đã phải biết gì về *phân tử* để chọn được cách sửa đúng?

::: figure fig:ens-lab-measured {fig=q2-06-lab-measured-entropies width=1}
Đồ thị của bạn cho bài thực hành. Dưới tên mỗi chất khí là entropy của nó trong các bảng [@cccbdb2022; @cox1989]. Hãy đặt vào một điểm cho giá trị của bạn trừ đi bảng. Vạch đậm là trúng đích hoàn toàn. Với chuyển động quay tự do, bạn cần một chỗ ở phía trên đồ thị.
:::
:::

## So sánh {#sec:ens-odd-compare}

Đừng đọc tiếp khi các điểm của bạn chưa nằm trong đồ thị.

| khí | bay | quay | dao động | tổng | trừ đi bảng |
| --- | ---: | ---: | ---: | ---: | ---: |
| nước | 144,91 | 43,77 | 0,03 | 188,72 | −0,12 |
| methane | 143,47 | 42,43 | 0,42 | 186,32 | −0,05 |
| $\ce{CO2}$ | 156,05 | 54,72 | 3,01 | 213,79 | 0,00 |
| ethane | 151,30 | 68,18 | 8,93 | 228,41 | −0,75 |

Chữ số cuối của bạn có thể lệch một hoặc hai. Với 6,92 cho dao động xoắn, ethane có 229,14, và độ lệch là $-0{,}02$. Như thế là gần hơn mức các đầu vào cho phép (@sec:ens-the-row). Với chuyển động quay tự do, độ lệch là $+5{,}1$, và với quy tắc trộn là $-0{,}73$.

Câu trả lời cho bước 6 là trái tim của bài thực hành này. Độ lớn của các con số không cho bạn biết con số nào đúng. Nhưng bạn biết rằng ngọn đồi giữa hai thung lũng cao 12,25 kJ/mol, gấp năm lần $RT$. Vậy nhóm ấy không quay tự do được, và loại được 12,09. Bạn cũng biết rằng đồ thị có đỉnh, nên lò xo cũng không đúng. *Bạn đã chọn bằng một điều biết được về ethane, chứ không bằng một quy tắc cho các sóng thấp.*

## Thay đổi một thứ {#sec:ens-odd-change}

Với ethane, hãy lấy $s = 3$ thay cho 6, một sơ suất mà chương trình mắc phải khi cấu trúc hơi méo. Điểm của nó dời đi bao nhiêu, và về phía nào? Bây giờ bạn có hai lỗi mà bạn phân biệt được: một con số $s$ bị quên làm entropy quá *cao*, còn một dao động xoắn bị coi là lò xo thì ở đây làm nó quá *thấp*. (Điểm dời lên $R\ln2 = 5{,}76$, từ $-0{,}75$ đến $+5{,}0$.)

::: misconception mis:ens-small-correction (Entropy là một hiệu chỉnh nhỏ)
**Ý nghĩ.** Năng lượng mới là kết quả thật. Entropy là một chi tiết người ta cộng vào lúc cuối, nếu có thời gian.

**Vì sao nghe có lí.** Chương trình in ra $E$ với mười chữ số, và mất hàng giờ cho nó. Entropy thì đến trong chớp mắt, trong một bảng nhỏ ở cuối. Và với những phản ứng có số phân tử bằng nhau ở hai vế, nó thường nhỏ *thật*.

**Sai ở đâu.** $TS$ của nitơ ở nhiệt độ phòng là 57 kJ/mol. Khi hai phân tử thành một, khoảng một nửa của tất cả phần ấy mất đi, nhiều hơn mười lần $RT$. Chúng tôi không tìm thấy nghiên cứu nào về người học với chuyện này. @sec:ens-two-staircases có các con số của hai phản ứng.

**Một phép thử.** Hãy che các con số của @fig:ens-same-staircase-two và với mỗi phản ứng trong hai phản ứng, nói xem $\Delta G$ có nằm gần $\Delta H$ không. Rồi nói bạn sẽ trả lời gì với một phản ứng mà trong đó một phân tử rã ra thành ba.
:::
