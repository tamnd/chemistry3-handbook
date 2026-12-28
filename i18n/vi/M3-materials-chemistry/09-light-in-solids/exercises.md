---
title: Bài tập
source: content/M3-materials-chemistry/09-light-in-solids/exercises.md
source_hash: 76583635
translator: agent:vi-2026-12
reviewed_by: ""
---
Hãy lấy các chiết suất từ bảng ở @sec:lum-lean, $c = 2{,}998 \times 10^8$ m/s, $e = 1{,}602 \times 10^{-19}$ C, $\sigma_\mathrm{SB} = 5{,}670 \times 10^{-8}$ W/(m² K⁴) và $\varepsilon_0 = 8{,}854 \times 10^{-12}$ F/m. Không khí có chiết suất 1. Chi tiết nào không có tên là do chúng tôi tự nghĩ ra cho trang này. Mọi thiết kế đều là phép tính trên giấy.

## Những bước đầu tiên

::: exercise exr:lum-four-panes {level=1 kind=computation}
Một cửa sổ có bốn tấm kính với chiết suất 1,523, tấm này sau tấm kia, giữa chúng là không khí.

1. Ánh sáng đi qua bao nhiêu mặt?
2. Bao nhiêu ánh sáng đi qua, theo cách đếm đơn giản @eq:lum-simple-stack?
3. Bao nhiêu đi qua khi tính cả ánh sáng chạy qua chạy lại @eq:lum-stack?
4. Vì sao câu trả lời thứ hai lớn hơn?
5. Với bao nhiêu tấm kính thì một nửa ánh sáng quay lại? Dùng cách đếm tốt hơn.
:::

::: exercise exr:lum-six-looks {level=1 kind=context views=true}
Sáu thứ nằm trên bàn: một viên nước đá, một nhúm muối ăn, một viên ruby đỏ, một đồng xu mới bằng đồng, lớp bọt trên cốc nước xà phòng, và một tấm kính cửa sổ.

1. Xếp chúng vào bốn vẻ ngoài của @fig:lum-four.
2. Với mỗi vẻ ngoài, viết một dòng: các electron làm gì, và có nhiều mặt không?
3. Với mỗi vẻ ngoài, vẽ một thứ theo ba cách nhìn: mắt thấy gì, ánh sáng chạy trong nó ra sao, và các vùng của nó với phần đầy được tô đậm.
4. Thứ nào trong sáu thứ có thể đổi vẻ ngoài mà chất không đổi chút nào? Bằng cách nào?
:::

::: exercise exr:lum-diamond-angle {level=1 kind=computation}
1. Tính góc tới hạn của kim cương đối với không khí.
2. Tính góc ấy đối với nước.
3. Một chiếc nhẫn có viên kim cương nằm trong nước. Viên đá lấp lánh nhiều hơn hay ít hơn so với trong không khí? Nêu hai lí do, một lí do về góc và một lí do về phần bị hắt lại.
4. Một tia trong tinh thể muối ăn gặp mặt giáp không khí ở góc 42° so với đường vuông góc. Nó có ra được không?
:::

::: exercise exr:lum-faces-in-a-sheet {level=1 kind=estimation}
Một tờ giấy dày khoảng 0,1 mm. Trong một nghiên cứu, các sợi của bột gỗ rộng trung bình 26 µm [@chen2015paper]. Chúng nằm bẹp chồng lên nhau, giữa chúng là không khí.

1. Khi tờ giấy được ép, sợi bị bẹp đi. Hãy lấy cho nó độ dày 10 µm. Có khoảng bao nhiêu sợi nằm chồng lên nhau?
2. Trên đường đi qua có bao nhiêu mặt?
3. Nhiều sợi rỗng ruột, và chỗ rỗng có thể vẫn mở. Điều này làm con số của bạn thay đổi ra sao?
4. Bao nhiêu ánh sáng đi qua với 20 mặt, và bao nhiêu với 40 mặt? Dùng chiết suất 1,56.
5. Một tờ giấy thật cho ít ánh sáng đi qua hơn thế. Nêu một điều mà mô hình bỏ qua.
:::

## Hai ý cùng một lúc

::: exercise exr:lum-two-readings {level=2 kind=data}
Một sợi quang tự nghĩ ra được đo ở năm chỗ. Bảng cho công suất của phần ánh sáng còn ở trong nó.

| Quãng đường / km | Công suất / mW |
| ---: | ---: |
| 10 | 0,64 |
| 20 | 0,40 |
| 30 | 0,26 |
| 40 | 0,158 |
| 50 | 0,101 |

::: figure fig:lum-problem-readings {fig=m3-09-problem-two-readings width=1}
Năm số đo, tự nghĩ ra cho bài này, trên thang luỹ thừa của mười.
:::

1. Vì sao trong hình này các điểm nằm trên một đường thẳng?
2. Tính độ hao theo dB/km từ số đo đầu và số đo cuối.
3. Lúc đầu công suất đi vào là bao nhiêu?
4. Có thể đi bao xa cho đến khi còn 1 phần trăm của nó?
5. Một sợi quang thứ hai hao thêm 1,0 dB ở một chỗ, nơi hai đoạn được nối không khéo. Trong hình, bạn sẽ thấy điều này thế nào?
:::

::: exercise exr:lum-stack-of-faces {level=2 kind=derivation}
Hai lớp đứng nối tiếp nhau. Lớp thứ nhất cho phần $T_1$ đi qua và hắt lại $R_1$, lớp thứ hai $T_2$ và $R_2$. Không ánh sáng nào bị giữ lại, nên với mỗi lớp $T + R = 1$.

1. Ánh sáng đi qua lớp 1 rồi chạy qua chạy lại giữa hai lớp. Cộng tất cả những gì ra khỏi phía sau lớp 2, và cho thấy rằng $T = T_1 T_2/(1 - R_1 R_2)$.
2. Cho thấy rằng $\dfrac{1 - T}{T} = \dfrac{R_1}{T_1} + \dfrac{R_2}{T_2}$. Vậy khi xếp các lớp nối tiếp nhau thì đại lượng $R/T$ *cộng* lại.
3. Tìm ra @eq:lum-stack cho $N$ mặt giống nhau.
4. Bao nhiêu ánh sáng đi qua một chồng 1000 mặt của sợi giấy trong không khí? Cách đếm đơn giản nói gì? Cách nào khớp với điều bạn biết về một cuốn sách dày giơ trước ngọn đèn?
:::

::: exercise exr:lum-greenhouse-pane {level=2 kind=context}
Một nhà kính trồng cây có các tấm kính đơn. Có thể phủ một lớp màng với $\epsilon = 0{,}15$ lên một mặt của mỗi tấm. Mỗi chi tiết có một việc, vậy hãy bắt đầu từ công việc.

::: figure fig:lum-problem-greenhouse {fig=m3-09-problem-greenhouse-pane width=1}
Một tấm kính có lớp màng ở phía cây hoặc ở phía gió. Các số cạnh mũi tên là lượng nhiệt mà mỗi đường mang đi với kính trần, tính bằng W/(m² K).
:::

Qua không khí, 3 W/(m² K) đi từ trong nhà đến kính và 19 đi từ kính ra gió. Bức xạ giữa một mặt và những gì quanh nó mang $\epsilon \times 5{,}14$ W/(m² K). Kính trần có $\epsilon = 0{,}83$.

1. Viết công việc của tấm kính trong một câu, có cả ngày và đêm.
2. Tính $U_\mathrm{w}$ cho tấm kính trần, cho lớp màng ở trong và cho lớp màng ở ngoài.
3. Phía nào tốt hơn, và vì sao? Hãy nói bằng hai nhiệt trở.
4. Trong những đêm lạnh, nước ngưng tụ trên mặt trong. Một lớp nước giữ lại gần hết bức xạ ở 10 µm. Câu trả lời của bạn thay đổi ra sao?
5. Bạn sẽ đặt lớp màng ở đâu, nếu bạn được phép thay đổi cửa sổ?
:::

::: exercise exr:lum-wet-shirt {level=2 kind=context views=true}
Một chiếc áo xanh lam nhạt có một vết sẫm ở chỗ nước rơi vào. Vết ấy là một màu *xanh lam* sẫm hơn chứ không xám.

1. Vẽ một mặt cắt qua vải khô và một mặt cắt qua vải ướt, có đường đi của ánh sáng. Lấy @fig:lum-spot làm mẫu.
2. Vẽ bên cạnh những gì mắt thấy, và phác hoạ phần ánh sáng trở lại theo bước sóng cho cả hai.
3. Vì sao chỗ ướt gửi lại ít ánh sáng hơn?
4. Vì sao phần ánh sáng trở lại từ đó xanh hơn trước?
5. Một giọt dầu có làm vết ấy sẫm hơn nước không? Nêu lí do, và nêu điều gì có thể làm hỏng dự đoán ấy.
:::

::: exercise exr:lum-double-film {level=2 kind=computation}
Một chất dẫn điện trong suốt có $1/\kappa = 5{,}2 \times 10^{-6}$ Ω m. Một lớp màng của nó dày 70 nm.

1. Tính điện trở của một ô vuông.
2. Lớp màng được làm dày gấp đôi. Bây giờ một ô vuông có bao nhiêu? Một ô vuông có cạnh dài gấp đôi thì có bao nhiêu?
3. Một dải dài 12 cm và rộng 4 mm. Tính điện trở của nó với lớp màng 70 nm.
4. Một pin mặt trời lớn đòi 10 Ω cho một ô vuông. Lớp màng phải dày bao nhiêu? So sánh với một bước sóng của ánh sáng lục.
5. Có gì không ổn với lớp màng này, và nhà sản xuất làm gì thay vào đó? Hãy nghĩ đến những ngón kim loại mảnh trên một pin mặt trời.
:::

::: exercise exr:lum-check-a-sentence {level=2 kind=context}
*Kiểm tra một câu.* Câu này được nghĩ ra cho trang này: "Loại kính mới của chúng tôi cho toàn bộ ánh sáng vào và chặn toàn bộ nhiệt ở ngoài."

1. Phần nào của câu không thể đúng với bất cứ tấm kính trần nào? Cho một con số.
2. Mặt trời chiếu gần như một vật đen ở 5772 K. Khi đó 12 phần trăm năng lượng của nó nằm dưới 0,40 µm, 37 phần trăm từ 0,40 đến 0,70 µm, và 51 phần trăm ở trên. Ánh sáng làm gì trong phòng khi nó chiếu xuống một sàn nhà tối màu?
3. Một tấm kính chặn được nhiều nhất bao nhiêu năng lượng của mặt trời, nếu nó cho toàn bộ ánh sáng nhìn thấy vào?
4. Từ "nhiệt" ở đây có thể có hai nghĩa. Kể tên cả hai, và nói lớp màng bạc lo việc nào vào mùa đông.
5. Viết một câu trung thực cho cùng loại kính ấy. Câu phải có một con số, và phải nói rõ công việc.
:::

## Cho một buổi tối dài

::: exercise exr:lum-two-warm-faces {level=3 kind=derivation}
Hai mặt lớn đứng đối diện nhau. Một mặt đen ở nhiệt độ $T_1$ phát ra $\sigma_\mathrm{SB}T_1^4$ trên mỗi mét vuông.

::: figure fig:lum-problem-faces {fig=m3-09-problem-two-warm-faces width=1}
Bức xạ xuất phát từ mặt trái chạy qua chạy lại. Ở mỗi mặt, một phần được nhận và phần còn lại bị hắt lại.
:::

1. Mặt trái phát ra $\epsilon_1\sigma_\mathrm{SB}T_1^4$. Ở lần gặp đầu tiên, mặt phải nhận phần nào của lượng ấy, và phần nào trở lại?
2. Đi theo bức xạ qua lại và cộng tất cả những gì mặt phải nhận. Cho thấy rằng tổng là $\sigma_\mathrm{SB}T_1^4/(1/\epsilon_1 + 1/\epsilon_2 - 1)$.
3. Viết điều tương tự cho chiều ngược lại rồi lấy hiệu.
4. Với $T_1$ gần $T_2$, cho thấy rằng $T_1^4 - T_2^4 \approx 4\bar T^3(T_1 - T_2)$. Với 288 K và 278 K thì điều này đúng đến đâu?
5. Đặt một tấm mỏng có $\epsilon = 0{,}03$ ở cả hai mặt vào giữa hai tấm kính trần, không chạm vào chúng. Bức xạ giảm đi bao nhiêu lần, so với khi có một lớp màng trên một tấm kính?
:::

::: exercise exr:lum-no-reflection {level=3 kind=derivation}
Một lớp mỏng trong suốt có chiết suất $n_1$ nằm trên thuỷ tinh có chiết suất $n_2$. Ánh sáng đến từ không khí và chiếu thẳng vào nó.

::: figure fig:lum-problem-layer {fig=m3-09-problem-no-reflection width=1}
Hai sóng trở lại, mỗi sóng từ một mặt của lớp. Chúng triệt tiêu nhau khi mạnh bằng nhau và gặp nhau đỉnh trên hõm.
:::

1. Hai sóng phải mạnh bằng nhau. Cho phần bị hắt lại của hai mặt bằng nhau, và cho thấy rằng $n_1 = \sqrt{n_2}$.
2. Sóng thứ hai đi đường dài hơn. Cả hai sóng đều bị lật ngược ở mặt của mình, vì lần nào chiết suất cũng tăng. Cho thấy rằng lớp ấy phải dày $\lambda/4n_1$.
3. Tính cả hai con số cho kính cửa sổ, 1,525, và ánh sáng lục 550 nm.
4. Không chất rắn bền nào có chiết suất nhỏ như thế. Magnesium fluoride có 1,378. Với một lớp dày đúng mức, phần còn bị hắt lại là $\left(\dfrac{n_2 - n_1^2}{n_2 + n_1^2}\right)^2$. Tính phần ấy và so sánh với kính trần.
5. Một tấm silicon có chiết suất khoảng 4 với ánh sáng lục. Pin mặt trời đòi lớp nào?
:::

::: exercise exr:lum-edge-at-two {level=3 kind=computation}
Một lớp màng phải cho mọi ánh sáng đến 2,0 µm đi qua và hắt lại những gì dài hơn. Lấy $\varepsilon_\infty = 4$ và $m^*$ bằng 0,35 lần $9{,}109 \times 10^{-31}$ kg.

1. Rút $n_\mathrm{e}$ ra từ @eq:lum-mirror-edge và tính nó.
2. Một lớp màng có $1{,}2 \times 10^{27}$ electron trong một mét khối và dày 70 nm có 74 Ω cho một ô vuông. Trong lớp màng mới, các electron di chuyển cũng dễ như thế. Tính số ôm của nó với cùng độ dày.
3. Lớp màng này hợp với việc nào: màn hình, pin mặt trời cho ánh sáng hồng ngoại, hay cửa sổ cho một nước nóng? Nêu lí do cho từng việc.
4. Có người muốn mép nằm ở 0,40 µm. Cần bao nhiêu electron, và lớp màng ấy trông ra sao?
:::

::: exercise exr:lum-glass-rainbow {level=3 kind=data}
Một lăng kính có góc $A = 60°$ ở đỉnh. Tia nào đi qua nó một cách đối xứng thì bị nó làm lệch đi

$$\delta = 2\arcsin\!\left(n \sin\frac{A}{2}\right) - A$$

1. Tìm ra công thức này từ @eq:lum-refraction. Tia ở bên trong chạy song song với đáy.
2. Lấy chiết suất của thuỷ tinh silica cho màu tím, vàng và đỏ từ bảng ở @sec:lum-table-compare. Tính ba góc.
3. Dải từ tím đến đỏ dài bao nhiêu trên một bức tường cách 3 m?
4. Với kính cửa sổ, các góc là 40,10°, 39,22° và 39,00°. Bạn lấy loại thuỷ tinh nào làm lăng kính, và loại nào làm thấu kính? Công việc của mỗi thứ là gì?
5. Từ chiết suất nào trở đi thì không ánh sáng nào đi qua được lăng kính này theo cách đối xứng?
:::

::: exercise exr:lum-thin-silver {level=3 kind=estimation}
Bên trong bạc, ánh sáng lục giảm còn $1/\mathrm{e}$ độ mạnh sau 12,6 nm, tính từ chiết suất đo được [@polyanskiy2024]. Một lớp nguyên tử bạc dày khoảng 0,24 nm.

1. Ước lượng một lớp màng được phép dày bao nhiêu để cho một nửa ánh sáng lục đi qua. Bỏ qua phần mà các mặt hắt lại.
2. Đó là bao nhiêu lớp nguyên tử?
3. Phép tính đầy đủ của chúng tôi cho một lớp màng 10 nm trên thuỷ tinh cho 66 phần trăm đi qua, còn cách của bạn cho một con số khác. Số nào lớn hơn? Hãy tìm một lí do.
4. Bao nhiêu ánh sáng lọt qua một tấm gương 100 nm?
5. Một lớp màng 5 nm thật trên thuỷ tinh thường chẳng phải là một lớp màng. Bạn nghĩ các nguyên tử bạc ra sao, và vì sao điều đó làm hỏng công việc?
:::
