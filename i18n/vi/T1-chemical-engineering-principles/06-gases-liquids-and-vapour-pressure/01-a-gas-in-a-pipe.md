---
title: Chất khí trong ống
source: content/T1-chemical-engineering-principles/06-gases-liquids-and-vapour-pressure/01-a-gas-in-a-pipe.md
source_hash: 13ab88f2
translator: agent:vi-2026-12
reviewed_by: ""
---

Một cái quạt thổi không khí qua bộ đun. Trước bộ đun, máy đo chỉ 500 m³ mỗi giờ, và không khí có 15 °C. Sau bộ đun, không khí có 75 °C, và một máy đo cùng loại chỉ 604 m³ mỗi giờ. Có ai mở một cửa sổ trên đường ống không?

Không ai cả. Vẫn những phân tử ấy đi qua cả hai máy đo (@fig:vap-gas-pipe-two-states). Sau bộ đun chúng nóng, mà ở cùng áp suất thì khí nóng cần nhiều chỗ hơn. Máy đo đếm số lít, nó không biết gì về phân tử.

::: figure fig:vap-gas-pipe-two-states {fig=t1-06-gas-pipe-two-states width=1}
Hai đoạn của cùng một ống, trước và sau bộ đun. Trong một giây, cùng mười hai phân tử đi qua cả hai vạch. Khi nóng, chúng chiếm một đoạn ống dài hơn.
:::

Vậy với chất khí có một lưu lượng thay đổi dọc đường, đó là thể tích, và một lưu lượng giữ nguyên, đó là lượng chất. Ta cần một cây cầu nối hai thứ ấy.

::: theorem thm:vap-gas-flow (Lưu lượng của một chất khí) {lean="none: đây là định luật khí lí tưởng chia cho thời gian, và bài viết có trình bày bước này"}
Một chất khí có áp suất $p$ và nhiệt độ $T$ tính bằng kelvin đi qua một chỗ với lưu lượng thể tích $\dot V$. Khi đó lưu lượng mol $\dot n$ của nó tính được từ
$$ p\,\dot V = Z\,\dot n\,R\,T . $$ {#eq:vap-gas-flow}
Với khí loãng thì $Z = 1$. Hằng số khí là $R = \qty{8.314}{J/(mol K)}$, và áp suất ở đây là áp suất toàn phần, tính từ khoảng không trống rỗng.
:::

*Nó từ đâu ra.* Trong thời gian $t$ có lượng chất $n$ đi qua, chiếm thể tích $V$. Với khí loãng thì $pV = nRT$ (@eq:gas-ideal). Chia cả hai vế cho $t$. Vế trái có $V/t$, chính là $\dot V$, và vế phải có $n/t$, chính là $\dot n$. Con số $Z$ đợi đến @sec:vap-meet-z. Cho đến lúc ấy nó bằng 1, và bạn không cần viết ra.

Hãy thử với hai máy đo. Cả hai chỗ đều có khoảng 1,00 bar, tức là 100 000 Pa.
$$ \text{lạnh: } \frac{\qty{100000}{} \times 500}{\qty{8.314}{} \times \qty{288.15}{}} = \qty{20900}{mol/h}, \qquad \text{nóng: } \frac{\qty{100000}{} \times 604}{\qty{8.314}{} \times \qty{348.15}{}} = \qty{20900}{mol/h} . $$
Hai lượng khớp nhau. Không có cửa sổ nào mở.

## Từ thời tiết này sang thời tiết khác {#sec:vap-two-states}

Nhiều khi bạn chẳng cần đến mol. Bạn biết số lít ở một chỗ và muốn biết số lít ở chỗ khác. Viết @eq:vap-gas-flow cho cả hai chỗ rồi chia phương trình này cho phương trình kia. Lượng chất và $R$ triệt tiêu:
$$ \dot V_2 = \dot V_1 \cdot \frac{T_2}{T_1} \cdot \frac{p_1}{p_2} . $$ {#eq:vap-two-states}

Không cần học thuộc. Hãy hỏi hai lần: *điều này làm chất khí to ra hay nhỏ đi?* Nóng hơn thì to ra, nên nhiệt độ lớn hơn nằm ở trên. Áp suất lớn hơn thì nhỏ đi, nên áp suất lớn hơn nằm ở dưới.

::: example ex:vap-compressed-air (Khí nén cho một xưởng)
*Câu hỏi.* Mỗi giờ một máy nén hút vào 100 m³ không khí ở 20 °C và 1,00 bar. Nó đẩy không khí này vào một đường ống có 8,00 bar và 35 °C. Lưu lượng trong ống là bao nhiêu?

*Trước hết hãy nhìn áp suất.* Nó tăng gấp 8,00 lần, nên khí chỉ cần một phần tám chỗ: 12,5 m³/h.

*Rồi đến nhiệt độ.* Từ 293,15 lên 308,15 K, nó tăng 1,051 lần:
$$ \dot V_2 = \qty{100}{m^3/h} \times \frac{\qty{308.15}{}}{\qty{293.15}{}} \times \frac{\qty{1.00}{}}{\qty{8.00}{}} = \qty{13.1}{m^3/h} . $$

*Nhìn lại.* Áp suất làm gần hết công việc, còn 15 độ chỉ thay đổi 5 phần trăm. Nếu dùng độ Celsius thay cho kelvin thì thừa số đã là $35/20 = 1{,}75$. Phép tính sai trông như thế: nhiệt độ nhích một bước nhỏ mà thể tích nhảy một bước lớn.
:::

Có thêm khối lượng mol $M$, bạn tính được cả *khối lượng riêng* của chất khí, tức là khối lượng trong một mét khối:
$$ \rho = \frac{p\,M}{Z\,R\,T} . $$ {#eq:vap-density}
Không khí khô ở 20 °C và 101,3 kPa có $101{\,}300 \times 0{,}02897/(8{,}314 \times 293{,}15) = 1{,}20$ kg trong một mét khối. Ở 200 °C nó có 0,75. Vì thế không khí nóng bay lên, và ống khói hút được khói.

## Áp kế bắt đầu từ không khí {#sec:vap-gauge}

Bạn đo áp suất lốp xe đạp, và kim đứng ở số 0. Trong lốp không có gì sao? Trong đó đầy không khí, và không khí này có 1 bar, bằng không khí bên ngoài. Phần lớn áp kế chỉ cho biết phần *nhiều hơn* không khí. Định luật thì cần áp suất toàn phần, nên hãy cộng thêm áp suất của không khí:
$$ p = p_\text{áp kế} + p_\text{không khí} . $$

Một cái lốp "2,5 bar" thật ra có 3,5 bar ở bên trong. Trong xưởng của @ex:vap-compressed-air, kim chỉ 7,0 bar, còn phép tính dùng 8,00. Ai quên điều này thì được $100/7 = 14$ chứ không phải $100/8 = 12{,}5$. Ở áp suất cao, sai như thế là ít. Ở gần 1 bar thì hỏng hẳn: khi kim chỉ 0,5 bar, phép tính sai gấp ba lần.

## Mét khối tiêu chuẩn {#sec:vap-normal-litre}

Số lít của một chất khí đã thay đổi theo thời tiết, thì làm sao bán khí theo lít được? Người ta thoả thuận với nhau về một thời tiết. Một mét khối *tiêu chuẩn* là lượng khí chiếm 1 m³ ở một nhiệt độ và một áp suất đã thoả thuận. Khí trong ống có thể ở bất cứ trạng thái nào khác. Vậy mét khối tiêu chuẩn chỉ mang tên của một thể tích. Thật ra nó là một *lượng*, giống như một tá.

Ở đây có một cái bẫy. Không phải ai cũng thoả thuận cùng một thời tiết (@fig:vap-normal-litre).

::: figure fig:vap-normal-litre {fig=t1-06-normal-litre width=1}
Ba thoả thuận, và thể tích của một mol trong mỗi thoả thuận. Chữ "tiêu chuẩn" phải đi kèm thời tiết của nó, như con số phải đi kèm đơn vị. Các thoả thuận này được liệt kê trong [@wikipediastp2026].
:::

Nhà hoá học lấy 0 °C và 1,000 bar, khi ấy một mol có 22,71 L. Nhiều bảng và phiếu số liệu lấy 0 °C và 1,01325 bar, với 22,41 L. Với khí thiên nhiên, một tiêu chuẩn quốc tế lấy 15 °C và 1,01325 bar, với 23,64 L [@wikipediastp2026]. Giữa thoả thuận thứ hai và thứ ba chênh nhau 5,5 phần trăm. Với một bình khí thì chẳng ai để ý. Với lượng khí của cả một thành phố, 5 phần trăm hoá đơn là rất nhiều tiền, nên hợp đồng nào cũng nói ngay mình dùng thời tiết nào.

::: figure fig:vap-check-which-pipe {fig=t1-06-check-which-pipe width=1}
Cho câu 1 dưới đây. Ba ống to bằng nhau, và khí trong cả ba chạy với cùng tốc độ.
:::

::: check chk:vap-gas-in-a-pipe
1. Trong @fig:vap-check-which-pipe, mỗi giây ống nào có nhiều mol đi qua nhất? Ống nào ít nhất?
2. Một chất khí được đun từ 27 °C lên 327 °C ở cùng áp suất. Lưu lượng thể tích của nó tăng gấp mấy lần?
3. Áp kế của một bình khí chỉ 199 bar. Bạn đặt số nào vào @eq:vap-gas-flow?
4. Một máy đo chỉ 40 mét khối tiêu chuẩn mỗi giờ, tính ở 0 °C và 1,000 bar. Đó là bao nhiêu mol mỗi giờ?
:::
