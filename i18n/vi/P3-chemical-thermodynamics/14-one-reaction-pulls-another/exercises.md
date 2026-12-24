---
title: Bài tập
source: content/P3-chemical-thermodynamics/14-one-reaction-pulls-another/exercises.md
source_hash: 834a53ca
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy viết mỗi phản ứng cùng với chất chung của nó trước khi cộng bất cứ thứ gì. Trên bản đồ, mọi con số là cho 1 mol $\ce{O2}$, vì vậy hãy nhìn kĩ xem câu hỏi cần 1 mol oxide hay 1 mol kim loại. Hằng số khí là 8,314 J/(mol K), còn các con số của bản đồ nằm trong bảng ở @sec:cou-same-mole.

## Những bước đầu {#sec:cou-short-ones}

::: exercise exr:cou-tin-copper {level=1 kind=computation}
Tìm thiếc và đồng trên bản đồ (@fig:cou-ellingham-turn). (a) Ở 1000 K, kim loại nào trong hai kim loại lấy oxygen của kim loại kia? Viết phản ứng cho 1 mol $\ce{O2}$. (b) Tính $\Delta G^\circ$ và $K$. (c) Viết phản ứng cho 1 mol $\ce{Cu2O}$. Bây giờ $\Delta G^\circ$ và $K$ bằng bao nhiêu?
:::

::: exercise exr:cou-coupled-or-not {level=1 kind=context}
Trong mỗi trường hợp có hai điều xảy ra. Hãy nói điều này có kéo được điều kia không, và gọi tên thứ mà chúng có chung. (a) Một cây nến cháy bên cạnh một cái đinh đang gỉ. (b) Một thanh kẽm tan trong một cốc, đồng bám lên một thanh khác ở cốc thứ hai, và một sợi dây cùng một mảnh giấy ướt nối hai cốc với nhau. (c) Đá vôi tách ra trong lò nung, và một cái quạt thổi carbon dioxide đi. (d) Nước đá tan trong bàn tay bạn trong khi bàn tay đốt đường glucose.
:::

::: exercise exr:cou-unknown-line {level=1 kind=data}
@fig:cou-problem-unknown-line có đường đo được của một kim loại chưa biết, tạo ra một oxide rắn. (a) Đọc độ dốc của nó ở phần bên trái và tìm $\Delta S^\circ$. (b) Đường có một chỗ gãy. Ở nhiệt độ nào? Ở đó kim loại nóng chảy hay sôi? (c) Đó là kim loại nào? Kẽm sôi ở 1180 K, magnesium ở 1366 K và chì ở 2021 K.
:::

::: figure fig:cou-problem-unknown-line {fig=p3-14-problem-unknown-line width=0.9}
Dùng cho @exr:cou-unknown-line. Các chấm là cho 1 mol $\ce{O2}$, cứ 100 K một chấm.
:::

## Hai ý {#sec:cou-two-ideas}

::: exercise exr:cou-oxygen-over-zinc {level=2 kind=computation}
Oxide kẽm ở 1200 K đứng cùng với hơi kẽm ở 1 bar. (a) Tính áp suất của $\ce{O2}$. (b) Trong 1 L có bao nhiêu phân tử $\ce{O2}$? (c) Bây giờ hãy lấy hơi kẽm đi. Trong một bình trống, chỉ có oxide nhả khí ra, cứ mỗi $\ce{O2}$ thì có hai nguyên tử kẽm. Bạn chờ đợi những áp suất nào? (d) Một cái bơm hút khí này đi ngang qua một bức vách lạnh. Bạn tìm thấy gì trên vách?
:::

::: exercise exr:cou-slopes-derive {level=2 kind=derivation}
(a) Hãy xuất phát từ $\mathrm{d}\mu_\mathrm{B}/\mathrm{d}T = -S_\mathrm{B}$ cho mọi chất và dẫn ra @eq:cou-slope. (b) Các entropy ở 298 K, tính bằng J/(mol K), là 66,50 cho $\ce{PbO}$ và 64,80 cho chì, 92,40 cho $\ce{Cu2O}$ và 33,14 cho đồng. Tìm cả hai độ dốc. (c) Vì sao oxide đồng có đường nằm ngang hơn? Hãy giải thích bằng bốn nguyên tử đồng.
:::

::: exercise exr:cou-carbon-for-iron {level=2 kind=estimation}
Một cái lò cần bao nhiêu carbon cho một tấn sắt từ $\ce{Fe2O3}$? Hãy tìm một giới hạn dưới và một con số thật thà hơn. (a) Giả sử toàn bộ carbon rời đi dưới dạng $\ce{CO2}$ và lấy hết oxygen của quặng. (b) Bây giờ hãy dùng @fig:cou-gas-in-a-furnace: khí đã làm xong bước cuối ở 1000 K vẫn còn 59 % $\ce{CO}$. Giả sử toàn bộ $\ce{CO}$ được tạo ra bằng cách đốt carbon trong không khí. (c) Vì sao khí ở câu (b) làm hai bước đầu mà không tốn thêm gì?
:::

::: exercise exr:cou-muscle {level=2 kind=data}
Ba tế bào đã được đo, ở 37 °C [@milo2015a]:

| | ATP | ADP | phosphate |
| --- | --- | --- | --- |
| vi khuẩn đang lớn | 3 mM | 0,4 mM | 10 mM |
| cơ bắp người khi nghỉ | 8 mM | 9 µM | 4 mM |
| cũng cơ bắp ấy, đang hồi phục sau khi làm nặng | 8 mM | 7 µM | 1 mM |

(a) Tính $\Delta G'$ cho mỗi tế bào với −31 kJ/mol. (b) Trong ba nồng độ, nồng độ nào làm nên phần lớn sự khác nhau giữa vi khuẩn và cơ bắp? Hãy thử lại trên @fig:cou-cell-price. (c) Nguồn cho −54, −68 và −72 kJ/mol. Các con số của bạn có sai không?
:::

::: exercise exr:cou-map-to-k {level=2 kind=data views=true}
@fig:cou-problem-map-to-k có các đường của hai kim loại tự đặt ra P và Q cùng đường của carbon, và ba tấm thẻ. Mỗi thẻ cho biết $\log K$ của ba phản ứng ở một nhiệt độ: carbon với oxide của P, carbon với oxide của Q, và Q với oxide của P. (a) Thẻ nào ứng với 600 K, thẻ nào với 1000 K và thẻ nào với 1400 K? (b) Trên bản đồ, khoảng chênh giữa P và Q gần như bằng nhau ở cả ba nhiệt độ. Vì sao thanh của nó trên các thẻ lại khác nhau đến thế?
:::

::: figure fig:cou-problem-map-to-k {fig=p3-14-problem-map-to-k width=1}
Dùng cho @exr:cou-map-to-k. Bên trái: các đường cho 1 mol $\ce{O2}$. Bên phải: ba tấm thẻ, không theo thứ tự. Thanh hướng sang phải nghĩa là $K$ lớn hơn 1.
:::

::: exercise exr:cou-magnesium {level=2 kind=context}
Đường của $\ce{MgO}$ có −804,6 kJ ở 1600 K và −722,2 kJ ở 1800 K. Đường của $\ce{CO}$ có −503,2 và −537,0 kJ. (a) Từ nhiệt độ nào trở lên thì carbon làm ra được magnesium ở 1 bar? (b) Magnesium sôi ở 1366 K. Nó rời đi ở dạng nào, và cùng với cái gì? (c) Điều gì xảy ra khi khí này nguội từ từ? (d) Hãy đề nghị một thay đổi về áp suất làm cho nhiệt độ ấy thấp xuống, và nói vì sao nó có tác dụng.
:::

::: exercise exr:cou-hydrogen-share {level=2 kind=computation}
Bản báo cáo còn có các giá trị cho một $\ce{FeO}$ tự đặt ra, có đúng một sắt cho mỗi oxygen, −205,9 kJ/mol ở 1000 K. (a) Một khối khí gồm $\ce{H2}$ và $\ce{H2O}$ phải có phần hydrogen bằng bao nhiêu để làm ra sắt từ chất này ở 1000 K? (b) So với 68 % của wüstite có thật. Nếu lấy nhầm chất rắn thì bạn mắc sai số lớn bao nhiêu?
:::

## Ba sao {#sec:cou-take-your-time}

::: exercise exr:cou-one-flask {level=3 kind=derivation}
Hãy chứng minh $K_3 = K_1K_2$ mà không dùng $\Delta G$ nào, chỉ dùng chất khí trong một bình. Hãy lấy quặng thiếc, thiếc, carbon, $\ce{CO}$ và $\ce{O2}$. (a) Viết hai điều kiện cân bằng của @eq:cou-tin và @eq:cou-coal bằng các áp suất. (b) Trong một bình đang cân bằng, cả hai điều kiện đúng *cùng một lúc*, với một áp suất $\ce{O2}$. Hãy khử áp suất ấy đi và tìm điều kiện cho $p_{\ce{CO}}$. (c) Tính áp suất này ở 1000 K. (d) Điều gì xảy ra nếu bạn giữ áp suất của $\ce{CO}$ ở 1 bar? Trong chứng minh của mình, bạn đã dùng điều kiện của @sec:cou-condition ở chỗ nào?
:::

::: exercise exr:cou-two-paths {level=3 kind=computation}
**Hai con đường.** Hãy tìm nhiệt độ mà ở đó carbon và wüstite cân bằng với $\ce{CO}$ ở 1 bar, theo hai cách. (a) Từ hai đường của bản đồ. (b) Chỉ từ một bảng ở 298 K: viết $\ce{2Fe_{0.947}O + 2C -> 1.894Fe + 2CO}$, tính $\Delta H^\circ$ và $\Delta S^\circ$, rồi đặt $K = 1$. Các enthalpy tạo thành là −266,3 kJ/mol cho wüstite và −110,5 cho $\ce{CO}$. Các entropy tính bằng J/(mol K) là 56,60 cho wüstite, 5,74 cho carbon, 27,09 cho sắt và 197,27 cho $\ce{CO}$. (c) Hai cách khác nhau bao nhiêu? Bạn tin cách nào hơn, và cách kia đã bỏ qua điều gì?
:::

::: exercise exr:cou-sodium-sugar {level=3 kind=computation}
Một tế bào có 10 mM $\ce{Na+}$ ở bên trong và 150 mM ở bên ngoài, và bên trong là −70 mV, ở 37 °C. (a) Một $\ce{Na+}$ giữ được nhiều nhất bao nhiêu đường ở bên trong, tính bằng tỉ số giữa bên trong và bên ngoài? (b) Một cái cổng khác lấy hai $\ce{Na+}$ cho một phân tử đường. Bây giờ tỉ số ấy là bao nhiêu? (c) Một chất độc làm mất điện áp nhưng để nguyên các nồng độ. Cái cổng dùng một sodium còn lại gì? (d) Thế thì vì sao tế bào vẫn cần ATP?
:::

::: exercise exr:cou-judge-machine {level=3 kind=context}
**Hãy làm giám khảo.** Một công ty tự đặt ra bán một cái hộp có hai ngăn thép kín, ở giữa là một tấm đồng dày. Trong ngăn bên trái, hydrogen cháy với oxygen. Ngăn bên phải chứa nước ở 25 °C. "Sự cháy cho 237 kJ/mol năng lượng Gibbs. Tấm đồng của chúng tôi ghép nó với nước, và nước tách thành hydrogen và oxygen ở 25 °C, với hiệu suất 60 %." (a) Cái gì đi qua tấm đồng? (b) Nước trong ngăn bên phải có tách ra được không? Hãy dùng $\Delta G^\circ$ và định luật thứ hai. (c) Bạn phải đặt cái gì vào chỗ của tấm đồng để câu quảng cáo ấy có thể đúng? (d) Khi đó bạn được bao nhiêu hydrogen, so với lượng bạn đốt? Bạn sẽ đòi công ty cho xem một phép đo nào?
:::

::: exercise exr:cou-table-to-map {level=3 kind=data views=true}
Một phòng thí nghiệm đã đo hằng số của $\ce{2M(s) + O2(g) -> 2MO(s)}$ cho một kim loại mới M:

| $T$, K | 500 | 700 | 900 | 1100 | 1300 |
| --- | --- | --- | --- | --- | --- |
| $\log K$ | 52,76 | 34,85 | 24,90 | 18,57 | 14,18 |

(a) Đổi mỗi con số thành $\Delta G^\circ$ và vẽ đường ấy vào một bản sao của @fig:cou-lab-ellingham-page. (b) Đọc $\Delta H^\circ$ và $\Delta S^\circ$ từ đó. Entropy có như bạn chờ đợi không? (c) Những kim loại nào trên bản đồ lấy được oxygen của $\ce{MO}$ ở 1000 K? (d) Từ nhiệt độ nào trở lên thì carbon làm ra được M? (e) Vẽ một hình các chất rắn và chất khí trước và sau phản ứng, sao cho hình ấy giải thích được độ dốc.
:::
