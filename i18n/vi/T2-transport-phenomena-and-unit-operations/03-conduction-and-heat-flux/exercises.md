---
title: Bài tập
source: content/T2-transport-phenomena-and-unit-operations/03-conduction-and-heat-flux/exercises.md
source_hash: ca667616
translator: agent:vi-2026-12
reviewed_by: ""
---

Một sao là bước đầu tiên. Hai sao cần hai ý, hoặc cần số liệu. Ba sao có thể mất cả một buổi tối, và mỗi bài ba sao đều có gợi ý ở phần lời giải. Bài nào cũng hãy bắt đầu bằng câu hỏi "nhiệt trở nào lớn nhất?". Nếu không nói gì khác thì không khí sát tường có 0,125 m² K/W ở trong nhà và 0,040 m² K/W ở ngoài, còn các độ dẫn nhiệt lấy từ bảng ở @sec:cdc-conductivity. Số nào là bịa ra thì đề bài có nói.

## Những bước đầu tiên

::: exercise exr:cdc-pan {level=1 kind=computation}
Một cái bếp cho 1500 W vào cái chảo có đáy rộng 0,030 m². Đáy dày 5 mm.

- *(a)* Mật độ dòng nhiệt là bao nhiêu?
- *(b)* Nhiệt độ giảm bao nhiêu qua đáy bằng nhôm, và bao nhiêu qua đáy bằng thép không gỉ?
- *(c)* Nhiều chảo thép có một lớp nhôm bên trong đáy. Nó để làm gì? Hãy nghĩ đến ngọn lửa nóng ở vài chỗ mà không nóng ở chỗ khác.
:::

::: exercise exr:cdc-five-plates {level=1 kind=data}
Năm tấm dày 2 cm làm từ nhôm, thép không gỉ, kính cửa sổ, gỗ và bông khoáng. Qua mỗi tấm có một mật độ dòng 100 W/m².

- *(a)* Xếp chúng theo độ giảm nhiệt độ. Chỉ dùng @fig:cdc-ladder-of-conductivity, không dùng máy tính.
- *(b)* Tính năm độ giảm.
- *(c)* Tấm thép phải dày bao nhiêu thì mới có cùng độ giảm với tấm bông khoáng?
:::

::: exercise exr:cdc-which-layer {level=1 kind=context}
Ở mỗi trường hợp, hãy nói lớp nào giữ lại phần lớn nhiệt. Rồi nói đề nghị trong ngoặc có giúp được không.

- *(a)* Cửa sổ một lớp kính giữa hai phòng có không khí đứng yên. (Lấy kính dày gấp đôi.)
- *(b)* Nồi canh bằng thép trên bàn, trong không khí đứng yên. (Lấy nồi bằng đồng.)
- *(c)* Một người mặc áo mỏng ướt đứng trong gió. (Thay áo khô dày bằng thế, và đứng sau một bức tường.)
:::

::: exercise exr:cdc-unit-of-lambda {level=1 kind=derivation}
- *(a)* Hãy tìm đơn vị của $\lambda$ từ định luật Fourier, và chỉ từ đó.
- *(b)* Chứng tỏ rằng $a = \lambda/\rho c_p$ có đơn vị m²/s.
- *(c)* Một người bạn tìm thấy một bảng ghi $\lambda$ theo W/(m °C). Bạn ấy có phải đổi các con số không?
:::

::: exercise exr:cdc-cold-wall {level=1 kind=computation views=true}
Trong phòng là 22 °C, và mặt trong của bức tường ngoài có 14 °C. Ngoài trời là 0 °C.

- *Kí hiệu:* mật độ dòng từ phòng vào tường là bao nhiêu? Nhiệt trở của cả bức tường cùng với không khí ở hai phía là bao nhiêu?
- *Đường cong:* vẽ nhiệt độ từ không khí trong phòng đến không khí bên ngoài. Ghi con số ở mỗi ranh giới.
- *Các hạt:* các phân tử không khí sát tường làm gì, và các nguyên tử trong tường làm gì?
- Bạn đặt 10 cm bông khoáng ở phía ngoài. Mặt trong có nhiệt độ bao nhiêu?
:::

::: exercise exr:cdc-which-distance {level=1 kind=estimation}
Hãy nêu chiều dài nào là quan trọng, và ước lượng thời gian bằng đồng hồ ở @sec:cdc-clock.

- *(a)* Một quả táo 8 cm vừa ra khỏi tủ lạnh. Khi nào phần giữa của nó nhận ra căn phòng? Lấy con số của nước.
- *(b)* Cán của một cái thìa thép không gỉ dài 15 cm, và đầu thìa nằm trong canh nóng.
- *(c)* Vẫn cái thìa ấy, nhưng làm bằng gỗ.
- *(d)* Một cái chảo có đáy nhôm 5 mm đặt lên bếp nóng.
:::

## Hai ý cùng một lúc

::: exercise exr:cdc-snow {level=2 kind=estimation}
Đầu mùa đông, đất vẫn còn ấm. Ở một nơi kia, cứ xuống sâu một mét thì nhiệt độ tăng 3,6 K. Đất ở đó có $\lambda = 2$ W/(m K), số tròn của chúng tôi. Tuyết mới và khô có khoảng 0,11 W/(m K) [@wikipediathermalconductivities2026].

- *(a)* Mật độ dòng nhiệt từ đất đi lên là bao nhiêu?
- *(b)* Dòng này đi tiếp qua 20 cm tuyết. Mặt đất dưới tuyết ấm hơn mặt trên của tuyết bao nhiêu?
- *(c)* Đêm có −13 °C. Một cái cây nhỏ dưới tuyết thì thế nào, và một cái cây trên đồi trọc thì thế nào?
- *(d)* Chất nào trong tuyết làm việc này?
:::

::: exercise exr:cdc-three-panes {level=2 kind=computation}
Hãy lấy cửa sổ ở @ex:cdc-window.

- *(a)* Thêm lớp kính thứ ba với khe thứ hai. Mật độ dòng là bao nhiêu?
- *(b)* Tính nhiệt độ của mặt trong với một, hai và ba lớp kính.
- *(c)* Lớp kính thứ tư bớt được bao nhiêu? Vì sao chẳng ai bán cửa sổ có mười lớp kính?
- *(d)* Cũng có thể nạp argon vào khe, nó dẫn nhiệt kém hơn không khí. Con số nào trong tổng của bạn thay đổi?
:::

::: exercise exr:cdc-frost-depth {level=2 kind=data}
Một ống nước trong đất không được đóng băng. Hãy dùng các con số của @lab:cdc-ground.

- *(a)* Nhiệt độ trung bình của tháng 1 là −0,7 °C ở 20 cm và 0,6 °C ở 50 cm. Ở độ sâu nào thì là 0 °C?
- *(b)* Đó là trung bình của cả một tháng. Bây giờ hãy nghĩ đến một đợt rét đậm: ở bề mặt, nhiệt độ dao động với biên độ 10 K quanh trung bình 2 °C, với chu kì 28 ngày. Lấy $a = 1\times10^{-6}$ m²/s. $\delta$ là bao nhiêu?
- *(c)* Ở độ sâu nào thì dao động này vừa chạm đến 0 °C?
- *(d)* Băng giá thật không vào sâu đến thế. Nước trong đất làm gì khi nó đóng băng, và vì sao điều đó làm băng giá chậm lại?
:::

::: exercise exr:cdc-freezer-wall {level=2 kind=computation views=true}
Một tủ đông có −18 °C ở trong và đứng trong bếp 22 °C. Thành tủ có 6 cm xốp với $\lambda = 0{,}03$ W/(m K), số tròn của chúng tôi. Không khí có 0,125 m² K/W ở *cả hai* phía.

- *Kí hiệu:* tính mật độ dòng và nhiệt độ của hai mặt.
- *Đường cong:* vẽ bậc thang từ căn bếp đến túi đậu đông lạnh. Nhiệt đi theo hướng nào?
- *Các hạt:* vì sao xốp có bọt nhỏ tốt hơn xốp có vài lỗ to?
- Tủ có 3 m² thành. Một ngày có bao nhiêu nhiệt đi vào, tính bằng kWh?
:::

::: exercise exr:cdc-large-egg {level=2 kind=estimation}
Một quả trứng gà cần một thời gian nhất định để phần giữa đạt đúng nhiệt độ.

- *(a)* Một quả trứng ngỗng có cùng hình dạng và nặng gấp đôi. Nó cần thời gian lâu gấp mấy lần?
- *(b)* Trứng đà điểu dài gấp khoảng ba lần trứng gà, số tròn của chúng tôi. Còn quả này thì sao?
- *(c)* Một người bạn nói: "Nặng gấp đôi thì lâu gấp đôi." Trong trường hợp nào thì bạn ấy đúng?
:::

::: exercise exr:cdc-empty-wall {level=2 kind=context}
Nhà cũ thường có tường hai lớp: gạch, một khe 5 cm, gạch.

- *(a)* Nếu không khí trong khe đứng yên hoàn toàn thì khe có nhiệt trở bao nhiêu? Hãy dùng bảng.
- *(b)* Giá trị đo được chỉ khoảng 0,18 m² K/W. Không khí làm gì trong khe, và còn gì đi qua khe mà không cần đến không khí?
- *(c)* Có người nhồi bông khoáng vào khe. Bông dẫn nhiệt tốt hơn không khí đứng yên. Vì sao bức tường vẫn tốt lên?
- *(d)* Trong bình thuỷ, khe không chứa chút khí nào, và thành của nó sáng như gương. Hai con đường nào bị chặn ở đây?
:::

::: exercise exr:cdc-three-walls {level=2 kind=context}
@fig:cdc-problem-three-walls vẽ nhiệt độ trong ba bức tường. Mỗi bức có ba lớp dày bằng nhau, và nhiệt đi từ trái sang phải.

- *(a)* Ở bức tường nào thì cả ba lớp có cùng độ dẫn nhiệt?
- *(b)* Đọc các độ giảm trong tường B. Lớp nào dẫn nhiệt tốt nhất, và ba độ dẫn so với nhau thế nào?
- *(c)* Có một bức tường không ở trạng thái dừng. Bức nào, và nhìn vào đâu mà biết? Nó đang ấm lên hay lạnh đi?
- *(d)* Nhìn hình có nói được A hay B mất nhiều nhiệt hơn không?
:::

::: figure fig:cdc-problem-three-walls {fig=t2-03-problem-three-walls width=1}
Ba bức tường, mỗi bức có ba lớp. Các độ dốc nói gì? Các đường phân bố là bịa ra.
:::

## Cho một buổi tối dài

::: exercise exr:cdc-side-by-side {level=3 kind=derivation}
Một bức tường có các lớp nằm *cạnh* nhau. Một phần $f$ diện tích của nó là vật liệu có $\lambda_1$, phần còn lại có $\lambda_2$. Bề dày là $d$, và hai mặt có nhiệt độ $T_1$ và $T_2$.

- *(a)* Bây giờ hai phần có chung cái gì, mật độ dòng hay độ giảm nhiệt độ?
- *(b)* Chứng tỏ rằng mật độ dòng trung bình là $\big(f\lambda_1 + (1-f)\lambda_2\big)(T_1 - T_2)/d$.
- *(c)* Các con vít thép xuyên qua 10 cm bông khoáng, từ mặt này sang mặt kia. Chúng chiếm 0,1 % diện tích. Phần mất đi tăng bao nhiêu phần trăm?
- *(d)* Khi nào thì cộng các nhiệt trở, và khi nào thì cộng nghịch đảo của chúng?
:::

::: exercise exr:cdc-ball {level=3 kind=derivation}
Một quả cầu nóng bán kính $r_1$ mặc một lớp áo đến bán kính $r_2$. Diện tích mặt cầu là $4\pi r^2$.

- *(a)* Chứng tỏ rằng $\dot Q = \dfrac{4\pi\lambda(T_1 - T_2)}{1/r_1 - 1/r_2}$.
- *(b)* Lấy $r_1 = 10$ cm, $\lambda = 0{,}04$ W/(m K) và 50 K. Tính $\dot Q$ cho các lớp áo 2, 5, 10 và 30 cm.
- *(c)* Điều gì xảy ra khi lớp áo dày lên mãi không ngừng? Hãy so với tường phẳng và với cái ống.
- *(d)* Vì sao con vật nhỏ cần nhiều thức ăn cho mỗi kilôgam hơn con vật lớn? Hãy dùng kết quả của câu (c).
:::

::: exercise exr:cdc-thin-wire {level=3 kind=derivation}
Một sợi dây bán kính $r_1$ có lớp áo đến $r$. Không khí lấy nhiệt từ bề mặt với hệ số $h$.

- *(a)* Viết tổng của hai nhiệt trở cho một mét dây.
- *(b)* Chứng tỏ rằng tổng này nhỏ nhất ở $r = \lambda/h$.
- *(c)* Lớp vỏ nhựa có $\lambda = 0{,}2$ W/(m K), số tròn của chúng tôi, và $h$ là 10 W/(m² K). Đến bán kính nào thì lớp vỏ còn giúp dây khỏi nóng lên?
- *(d)* Vì sao tường phẳng không có bán kính nào như thế?
:::

::: exercise exr:cdc-wall-makes-heat {level=3 kind=derivation}
Bê tông mới đổ thì đông cứng lại và sinh ra nhiệt trong lúc ấy. Một bức tường dày $2L$ sinh ra nhiệt $q$ trong mỗi mét khối và mỗi giây. Cả hai mặt giữ ở cùng nhiệt độ $T_0$. Trạng thái là dừng.

- *(a)* Vì sao ở chính giữa độ dốc bằng không?
- *(b)* Bao nhiêu nhiệt đi qua mặt phẳng ở khoảng cách $x$ tính từ giữa?
- *(c)* Chứng tỏ rằng ở giữa nóng hơn hai mặt $qL^2/2\lambda$.
- *(d)* Lấy $q = 300$ W/m³ và $\lambda = 1{,}7$ W/(m K), số tròn của chúng tôi. Phần giữa nóng hơn bao nhiêu ở bức tường dày 1 m, và ở bức tường dày 20 cm? Bạn gặp lại quy tắc nào của Chương 1?
:::

::: exercise exr:cdc-paint-claim {level=3 kind=context}
*Điều này có đúng được không?* Chúng tôi viết câu này cho cuốn sách: "Chỉ một lớp sơn của chúng tôi, dày 0,3 mm, giúp bạn bớt 40 % tiền sưởi."

- *(a)* Lấy bức tường gạch ở @ex:cdc-wall. Lớp sơn phải có nhiệt trở bao nhiêu thì phần mất đi mới giảm 40 %?
- *(b)* Muốn thế thì $\lambda$ của sơn phải là bao nhiêu?
- *(c)* Hãy so nó với $\lambda$ của không khí đứng yên. Bạn kết luận gì?
- *(d)* Nếu lớp sơn dẫn nhiệt kém bằng không khí đứng yên thì nó bớt được nhiều nhất là bao nhiêu?
- *(e)* Người bán trả lời: "Sơn của chúng tôi hắt bức xạ trở lại." Bây giờ anh ta nói đến con số nào trong tổng? Giả sử trong 8 W/(m² K) ở mặt trong, 5 là do bức xạ, số tròn của chúng tôi. Một tấm gương hoàn hảo bớt được nhiều nhất là bao nhiêu ở đó?
:::
