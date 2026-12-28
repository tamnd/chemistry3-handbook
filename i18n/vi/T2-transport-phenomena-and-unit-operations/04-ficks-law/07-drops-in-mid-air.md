---
title: Giọt nước giữa không trung
source: content/T2-transport-phenomena-and-unit-operations/04-ficks-law/07-drops-in-mid-air.md
source_hash: 1a05dedc
translator: agent:vi-2026-12
reviewed_by: ""
---

Giọt nước trên lá thì chạm vào lá, và giọt nước trên sợi chỉ thì nhận nhiệt từ sợi chỉ. Có thể treo một giọt mà nó không chạm vào gì cả không? Có thể, nếu có siêu âm thật mạnh giữ nó. Hai nhà nghiên cứu ở gần Tokyo đã cho từng giọt lơ lửng như thế và quay phim trong lúc chúng khô đi [@niimura2019]. Không ai nghe thấy âm thanh ấy. Các bình phương có giảm theo đường thẳng không?

::: lab lab:mfx-drops (Ba giọt lơ lửng) {kind=data data=T2/drops}

Chưa có người nào làm bài thực hành này. Chúng tôi đọc các điểm từ hình của bài báo, chính xác đến khoảng 0,01.

**Các con số.** Bảng ghi *bình phương* của đường kính, chia cho giá trị đầu tiên của nó. Không khí có khoảng 25 °C và độ ẩm khoảng 50 phần trăm. Giọt nước và giọt ethanol bắt đầu với 1,4 mm, giọt hexane với 1,6 mm. @fig:mfx-data-lab-drops có mọi điểm mà chúng tôi đã đọc.

| Thời gian, giây | 0 | 50 | 100 | 150 | 200 | 250 | 300 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| nước | 1,00 | 0,98 | 0,93 | 0,91 | 0,88 | 0,84 | 0,81 |
| ethanol | 1,00 | 0,73 | 0,53 | 0,44 | 0,41 | 0,38 | 0,35 |

| Thời gian, giây | 0 | 10 | 20 | 30 | 40 |
| --- | ---: | ---: | ---: | ---: | ---: |
| hexane | 1,00 | 0,79 | 0,58 | 0,39 | 0,20 |

::: figure fig:mfx-data-lab-drops {fig=t2-04-data-lab-drops width=1}
Bình phương của đường kính, chia cho giá trị đầu tiên, theo thời gian, cho ba giọt lơ lửng. Các điểm được đọc từ hình của Niimura và Hasegawa (2019), CC BY 4.0. Một trong ba giọt không đi theo đường thẳng.
:::

**Việc của bạn.**

1. Vẽ đồ thị cho ba hàng số. Hàng nào theo định luật bình phương từ điểm đầu đến điểm cuối?
2. Tìm độ dốc của hexane và của nước. Nhân mỗi độ dốc với bình phương của đường kính ban đầu. Đó là tốc độ giảm $b$ của @eq:mfx-square-law.
3. Nếu đường của mỗi giọt ấy cứ đi tiếp thì khi nào giọt hết?
4. Tính $b$ của nước từ định lí, cho một giọt ở 25 °C trong không khí 50 phần trăm. Lấy $D = 2{,}5\times10^{-5}$ m²/s và 1,28 mol/m³ cho không khí đầy hơi. So với câu 2. Nêu một lí do cho sự khác nhau.
5. Tính $b$ của ethanol hai lần, từ 50 s đầu và từ 100 s cuối. Giá trị sau giống với giọt nào trong hai giọt kia?
6. Đến 200 s, *thể tích* của giọt ethanol còn lại bao nhiêu phần? Theo bạn, đó là chất lỏng nào? Hãy nhớ rằng giọt ấy lạnh và không khí thì ẩm.

:::

## Các giọt nói gì {#sec:mfx-drops-answer}

Hãy che phần này lại cho đến khi bạn có bảng của riêng mình.

*Hexane* là học trò ngoan nhất. Mỗi giây, bình phương của nó giảm 0,020, theo một đường thẳng. Vậy $b = 0{,}020\times(1{,}6\times10^{-3})^2 = 5{,}1\times10^{-8}$ m²/s, và giọt hết sau 50 s.

*Nước* cũng giảm đều, nhưng chậm hơn ba mươi lần. Độ dốc là 6,4 × 10⁻⁴ trong một giây, nên $b = 1{,}3\times10^{-9}$ m²/s, và giọt nước cần khoảng 26 phút. Định lí với giọt nước 25 °C cho $2{,}3\times10^{-9}$, gần gấp đôi. Lí do là cái lạnh. Một máy ảnh nhiệt cho thấy bề mặt ở 20 đến 23 °C, chính xác đến 2 °C. Với 22 °C, định lí cho $1{,}6\times10^{-9}$, với 21 °C thì cho $1{,}4\times10^{-9}$. Độ ẩm chỉ được biết chính xác đến 10 phần trăm, và điều đó làm $b$ thay đổi khoảng 30 phần trăm. Vậy định luật và giọt nước khớp với nhau, trong chừng mực có thể nói được.

Có một điều không khớp. Theo @eq:mfx-cold-drop, giọt nước trong không khí đứng yên 25 °C phải lạnh xuống 17 °C. Máy ảnh thì nói rằng nó ấm hơn thế. Chúng tôi không biết vì sao.

*Ethanol* thì cong. Trong 50 s đầu, $b$ là $1{,}1\times10^{-8}$ m²/s. Sau 200 s, nó là $1{,}2\times10^{-9}$ m²/s, chậm như nước. Các tác giả nêu lí do: đến lúc ấy nó *đã là* nước. Giọt ấy lạnh, và hơi nước trong không khí ẩm đọng lên nó. Ethanol rời đi, và nước ở lại. Ở 200 s, bình phương là 0,41, vậy thể tích là $0{,}41^{1{,}5} = 0{,}26$ của lúc đầu, và phần lớn chỗ ấy không phải từ trong chai mà ra.

Vậy một đường cong không có nghĩa là định luật sai. Nó nói rằng có chuyện khác đã bắt đầu. Định lí nói về *một* chất lỏng, còn ở đây có hai.
