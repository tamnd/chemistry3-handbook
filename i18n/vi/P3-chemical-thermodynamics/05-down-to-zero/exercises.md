---
title: Bài tập
source: content/P3-chemical-thermodynamics/05-down-to-zero/exercises.md
source_hash: cda0b03b
translator: agent:vi-2026-12
reviewed_by: ""
---

Một sao là một bước đầu tiên. Hai sao cần hai ý, hoặc một hình vẽ, hoặc con số của người khác. Ba sao có thể mất cả một buổi tối, và bài nào cũng có một gợi ý ở phần lời giải. Một cây bút chì và một máy tính bỏ túi là đủ cho tất cả. Không bài nào bảo bạn làm lạnh hay làm nóng thứ gì.

Các giá trị sau dùng cho cả trang. $R = 8{,}314$ J/(mol K). $S^\circ$ ở 25 °C tính bằng J/(mol K): $\ce{N2(g)}$ 191,61; $\ce{H2(g)}$ 130,68; $\ce{O2(g)}$ 205,15; $\ce{CO(g)}$ 197,66; $\ce{CO2(g)}$ 213,79; $\ce{H2O(l)}$ 69,95; $\ce{H2O(g)}$ 188,84; than chì 5,74.

## Những bước đầu tiên

::: exercise exr:low-ammonia-boils {level=1 kind=computation}
Ammonia lỏng sôi ở 239,8 K dưới áp suất của không khí và nhận 23,33 kJ/mol.

1. Bước nhảy entropy của nó lớn bao nhiêu?
2. Với 85 J/(mol K), quy tắc Trouton cho lượng nhiệt là bao nhiêu?
3. Chỗ chênh cho bạn thấy tính chất nào của phân tử?
:::

::: exercise exr:low-rank {level=1 kind=context}
Không dùng bảng, hãy xếp năm thứ sau theo entropy của một mol ở 25 °C: một viên kim cương, khí helium trong quả bóng bay, nước lỏng, đường trong lọ đường, và khí carbon dioxide mà bạn thở ra. Hãy nêu một lí do cho mỗi cặp đứng cạnh nhau. Nếu bí, hãy xem @fig:low-entropy-table và @fig:low-size.
:::

::: exercise exr:low-two-solids {level=1 kind=data views=true}
@fig:low-problem-solids có $C_p/T$ của hai chất rắn, kèm các ô vuông.

1. Ở 200 K, chất nào có entropy lớn hơn? Trước hết hãy quyết định bằng mắt.
2. Đếm các ô cho cả hai và cho biết hai entropy.
3. Vẽ tay xem $S$ tăng theo $T$ ra sao cho cả hai chất rắn, trên cùng một hình. Ở đâu hai đường cong có cùng độ dốc?
:::

::: figure fig:low-problem-solids {fig=p3-05-problem-two-solids width=0.9}
Cho @exr:low-two-solids. Hai chất rắn tưởng tượng. Một ô rộng 20 K và cao 0,1 J/(mol K²).
:::

## Hai ý

::: exercise exr:low-ice-strips {level=2 kind=data}
Đây là nhiệt dung của nước đá tính bằng J/(mol K), theo công thức của [@feistel2006].

| $T$, K | $C_p$ | $T$, K | $C_p$ | $T$, K | $C_p$ |
| --- | --- | --- | --- | --- | --- |
| 10 | 0,267 | 100 | 15,75 | 200 | 28,25 |
| 20 | 2,007 | 120 | 18,40 | 220 | 30,81 |
| 40 | 6,087 | 140 | 20,88 | 240 | 33,40 |
| 60 | 9,594 | 160 | 23,30 | 260 | 36,03 |
| 80 | 12,817 | 180 | 25,75 | 273 | 37,75 |

1. Dùng quy tắc một phần ba đến 10 K. Sau đó lấy các dải 20 K, với các giá trị ở 20 K, 40 K và cứ thế tiếp tục làm điểm giữa, cho đến 270 K. Thêm một dải cuối đến 273,15 K. Ở đó entropy của nước đá là bao nhiêu?
2. Nóng chảy nhận 6007 J/mol. Làm nước ấm lên đến 25 °C thì thêm 6,60 J/(mol K). Bạn đến con số nào?
3. Bảng có 69,95 cho nước. Khoảng hụt là bao nhiêu, và nó thuộc về ai?
:::

::: exercise exr:low-power {level=2 kind=derivation}
Ở gần không kelvin, một tinh thể gồm các lớp phẳng có thể có $C_p = aT^2$, còn các electron của kim loại cho $C_p = \gamma T$. Đặt $C_p = aT^n$ với $n$ bất kì lớn hơn không. Entropy bằng mấy phần của $C_p$? Hãy kiểm tra câu trả lời của bạn với $n = 3$. Ở $n = 0$ có gì hỏng, và đó là quy tắc cũ nào về chất rắn?
:::

::: exercise exr:low-three-reactions {level=2 kind=computation}
Trước hết hãy đoán dấu của $\Delta S^\circ$ ở 25 °C, rồi mới tính.

1. $\ce{2CO(g) + O2(g) -> 2CO2(g)}$
2. $\ce{C(s) + O2(g) -> CO2(g)}$, với than chì
3. $\ce{H2O(l) -> H2O(g)}$

Với phản ứng nào thì $\Delta G$ gần như không đổi ở mọi nhiệt độ?
:::

::: exercise exr:low-coins {level=2 kind=estimation}
Có người đổ một lọ 1000 đồng xu ra sàn. Mỗi đồng xu ngửa một trong hai mặt của nó.

1. $k_\mathrm{B}\ln W$ của hoạ tiết sấp ngửa bằng bao nhiêu?
2. Một hạt đường 0,1 mg có entropy khoảng $\qty{1e-4}{J/K}$. Bạn cần bao nhiêu đồng xu để được cùng con số ấy?
3. Khi nào một tinh thể gồm các phân tử hai đầu có nhiều entropy hơn cái sàn của bạn, và vì sao?
:::

::: exercise exr:low-sulfur {level=2 kind=context}
Lưu huỳnh có hai dạng tinh thể. Dạng tà phương bền ở dưới 95,2 °C, dạng đơn tà bền ở trên nhiệt độ ấy. Nếu làm lạnh nhanh dạng đơn tà thì nó giữ nguyên như thế, ngay cả ở gần 0 K. Ở nhiệt độ chuyển dạng, 368,3 K, một mol nhận 401 J.

Một bảng có các tổng tính từ không cho 368,3 K: dạng tà phương 37,01 J/(mol K), dạng đơn tà 38,10 J/(mol K) [@robie1995].

1. Vẽ vòng đi cho lưu huỳnh như ở @fig:low-round-trip, với chỗ chuyển dạng ở 368,3 K. Nó có khép kín không?
2. Có người đề nghị một phép thử khác: làm tinh thể tà phương ấm lên từ không đến 25 °C, đốt nó, rồi làm y như vậy với tinh thể đơn tà. Phép thử này kiểm tra điều gì, định luật thứ nhất hay định luật thứ ba?
3. Vì sao phép thử này gặp may khi tinh thể đơn tà biến đổi chậm?
:::

::: exercise exr:low-co-judge {level=2 kind=context}
Một học sinh viết: "Carbon monoxide rắn giữ 4,6 J/(mol K) ở không kelvin. Chọn tự do giữa hai kiểu thì phải được 5,76. Vậy phép đo sai 20 phần trăm, hoặc định luật thứ ba chỉ đúng 80 phần trăm."

Hãy viết câu trả lời gồm ba ý: con số 4,6 nói lên điều gì, vì sao nó có thể nhỏ hơn 5,76, và nếu với carbon monoxide nó *lớn hơn* 5,76 thì người ta sẽ tìm thấy gì.
:::

::: exercise exr:low-glass-of-water {level=2 kind=context}
Một cái cốc đựng 300 mL nước ở 25 °C, khối lượng riêng 0,997 g/mL.

1. Entropy của nó là bao nhiêu?
2. Nếu nước ấm thêm 1 K thì entropy tăng bao nhiêu?
3. Có người cho cốc nước vào tủ lạnh, và entropy của nó giảm. Như thế có vi phạm định luật thứ hai không?
4. Bao nhiêu phần entropy ở câu 1 là phần dư của nước đá?
:::

## Ba sao

::: exercise exr:low-metal {level=3 kind=derivation}
Một kim loại có $C_p = \gamma T + aT^3$ ở gần không kelvin.

1. Hãy tìm công thức cho entropy của nó.
2. Đồng có 0,743 mJ/(mol K) ở 1 K và 1,77 mJ/(mol K) ở 2 K [@nsrds1968]. Tìm $\gamma$ và $a$.
3. Bạn chờ đợi nhiệt dung nào ở 4 K? Bảng có 5,82 mJ/(mol K).
4. Dưới nhiệt độ nào thì các electron chiếm hơn một nửa *nhiệt dung*, và dưới nhiệt độ nào thì chúng chiếm hơn một nửa *entropy*?
:::

::: exercise exr:low-one-percent {level=3 kind=data}
Con số 167,59 của benzoic acid chắc đến đâu? Hãy xét ba sai số. Khi cần, hãy dùng các giá trị $S$ của @fig:low-strips.

1. Mọi nhiệt dung đều lớn quá một phần trăm, vì đọc sai bộ đốt nóng.
2. Chỉ các giá trị dưới 45 K lớn quá một phần trăm.
3. Nhiệt kế chỗ nào cũng chỉ cao quá 0,1 K. Khi ấy lượng nhiệt nào cũng đúng mà phép chia nào cũng sai. Hãy chứng tỏ rằng tổng bị hụt khoảng $\delta \int C_p/T^2\,\mathrm{d}T$ với $\delta = 0{,}1$ K, rồi ước lượng nó. Chia diện tích của mỗi dải ở @fig:low-strips, từ dải thứ hai trở đi, cho nhiệt độ ở giữa dải. Với quãng từ 15 K đến 30 K, lấy 8,9 J/(mol K) ở 22 K, và bỏ qua phần dưới 15 K.

Trong ba sai số, cái nào tệ nhất? Với mỗi sai số, bạn phải cẩn thận ở vùng nhiệt độ nào?
:::

::: exercise exr:low-hot-end {level=3 kind=derivation views=true}
@fig:low-problem-back có entropy của một chất tưởng tượng theo nhiệt độ.

1. Làm sao tìm $C_p$ từ đường cong này? Hãy viết công thức.
2. Dùng thước làm tiếp tuyến, đọc $C_p$ ở 100 K và ở 250 K.
3. Vẽ tay xem $C_p$ thay đổi theo $T$ ra sao trên cả quãng. Ở 200 K bạn làm gì?
4. Nhìn đường cong này, bạn có biết được chất ấy có giữ phần dư ở không kelvin hay không?
:::

::: figure fig:low-problem-back {fig=p3-05-problem-hot-end width=0.9}
Cho @exr:low-hot-end. Entropy của một mol. Hai tiếp tuyến được vẽ sẵn để giúp bạn.
:::

::: exercise exr:low-steps {level=3 kind=derivation}
Mỗi cặp bước ở @fig:low-steps làm nhiệt độ giảm một nửa. Bắt đầu từ 1 K.

1. Sau $n$ cặp, bạn có nhiệt độ nào? Cần bao nhiêu cặp để xuống dưới một phần triệu kelvin?
2. Giả sử mỗi cặp mất một giờ. Khi nào bạn đến 0 K?
3. Bây giờ giả sử mỗi cặp chỉ mất một nửa thời gian của cặp trước. Khi ấy tất cả các cặp cộng lại mất hai giờ. Bây giờ bạn đã đến 0 K chưa? Điều gì phải xảy ra với phần nhiệt rời khỏi muối ở mỗi bước?
4. Vẽ hai đường cong sao cho định luật bị vi phạm, với đường cong trong từ trường mạnh thấp hơn ở 0 K. Chỉ ra trên hình bạn sẽ đến được không bằng cách nào.
:::

::: exercise exr:low-gibbs-slope {level=3 kind=computation}
Với $\ce{CO(g) + H2O(g) -> CO2(g) + H2(g)}$, năng lượng Gibbs là −13,07 kJ/mol ở 700 K, −6,25 kJ/mol ở 900 K, và 0,11 kJ/mol ở 1100 K [@janaf1998].

1. Tìm $\Delta S$ ở giữa mỗi bước.
2. Tính $\Delta S^\circ$ ở 25 °C từ các giá trị ở đầu trang này. Hãy so sánh.
3. Với ammonia, độ biến thiên entropy đi từ −198 đến −227 giữa 25 °C và 413 °C. Ở đây nó thay đổi ít hơn nhiều, trên một quãng dài hơn. Bạn thấy quy tắc nào về số phân tử?
:::

::: exercise exr:low-glass-law {level=3 kind=derivation}
@fig:low-problem-glass có nhiệt dung của một chất tưởng tượng, một lần khi nó là tinh thể rồi chất lỏng, một lần khi nó là thuỷ tinh. Tinh thể nóng chảy ở 200 K và nhận 8,00 kJ/mol. Chất lỏng có thể lạnh xuống dưới 200 K mà không đông. Từ 140 K đến 200 K, nhiệt dung của nó lớn hơn nhiệt dung của tinh thể 60 J/(mol K). Ở 140 K nó cứng lại, và dưới nhiệt độ ấy thuỷ tinh có cùng nhiệt dung với tinh thể.

1. Chất lỏng có nhiều entropy hơn tinh thể bao nhiêu ở 200 K, ở 140 K, và khi là thuỷ tinh ở 0 K?
2. Vì sao điều này không vi phạm định luật thứ ba?
3. Giả sử chất lỏng không cứng lại ở 140 K. Ở nhiệt độ nào nó sẽ có cùng entropy với tinh thể? Vì sao điều đó kì lạ?
:::

::: figure fig:low-problem-glass {fig=p3-05-problem-glass width=0.9}
Cho @exr:low-glass-law. Nhiệt dung của một chất tưởng tượng. Nét liền: tinh thể, rồi chất lỏng. Nét đứt: chất lỏng đã lạnh đi quá nhanh.
:::
