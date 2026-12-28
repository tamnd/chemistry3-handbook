---
title: Bài tập
source: content/P8-surface-and-colloid-chemistry/02-curved-is-different/exercises.md
source_hash: 39dd3c4e
translator: agent:vi-2026-12
reviewed_by: ""
---

Nếu không nói gì khác, hãy dùng nước ở 25 °C: $\gamma = \qty{72.0}{mN/m}$, khối lượng riêng 997 kg/m³, thể tích mol 18,07 cm³/mol và độ dài Kelvin $l_\mathrm{K} = \qty{1.05}{nm}$. Dung dịch xà phòng có 25 mN/m. Lấy $g = \qty{9.81}{m/s^2}$. Mọi giọt, màng, thức ăn và máy móc ở đây đều chỉ có trên giấy.

## Những bước đầu {#sec:crv-first-steps}

::: exercise exr:crv-five-balls {level=1 kind=computation}
Hãy tìm áp suất thêm bên trong mỗi vật sau: một giọt nước bán kính 1,0 mm; một giọt sương 5 µm; một bong bóng xà phòng trong không khí 2,0 cm; một bọt không khí *trong nước* 0,10 mm; một bong bóng xà phòng trong không khí 50 µm. Hãy đếm các mặt trước. Hai vật nào có số mặt như nhau, dù một cái gọi là bọt còn cái kia gọi là giọt?
:::

::: exercise exr:crv-hollow-side {level=1 kind=derivation}
**Phía lõm.** Một mặt nước lõm vào như lòng một cái bát, và không khí nằm trong bát. Cho nước chiếm thêm một chút thể tích, để mặt nước tiến về phía không khí. Diện tích của nó lớn lên hay nhỏ đi? Hãy dùng hoá đơn ở @sec:crv-one-step-larger để nói áp suất cao hơn ở phía nào. Rồi viết một quy tắc trong một câu, đúng cho cả mặt lõm lẫn mặt lồi.
:::

::: exercise exr:crv-one-percent {level=1 kind=computation}
Hơi trong một cái hộp cao hơn hơi của chất lỏng phẳng 1,0 phần trăm. Giọt có bán kính nào thì cân bằng với nó? Hãy tính cho nước, và cho ethanol với 22 mN/m và thể tích mol 58,7 cm³/mol. Vì sao hai câu trả lời gần nhau đến thế, dù hai sức căng khác nhau nhiều?
:::

::: exercise exr:crv-melting-one-radius {level=1 kind=computation}
Nước nằm trong những lỗ tròn của silica có bán kính 10 nm, và trong những lỗ khác 50 nm. Một lớp 0,60 nm ở sát thành không đông. Nhiệt độ nóng chảy thấp hơn bao nhiêu trong mỗi loại lỗ? Dùng 51,9 K nm từ @ex:crv-ice-in-a-hole. Ở −3,0 °C, nước đá đã tan chảy trong các lỗ có bán kính đến bao nhiêu?
:::

## Hai ý cùng lúc {#sec:crv-two-ideas}

::: exercise exr:crv-two-plates {level=2 kind=estimation views=true}
**Hai tấm kính.** Giữa hai tấm kính phẳng có một lớp nước dày 10 µm. Nước làm ướt kính, nên rìa của lớp nước là một nửa đường tròn lõm về phía không khí. (a) Vẽ cái rìa nhìn từ bên cạnh, và đánh dấu hai bán kính. (b) So với không khí, áp suất trong nước là bao nhiêu? (c) Lớp nước có 0,025 mL. Nó phủ diện tích nào, và hai tấm kính giữ nhau với lực bao nhiêu? (d) Có người đặt hai tấm kính xuống dưới nước. Lực ấy còn lại gì?
:::

::: exercise exr:crv-fog-after-a-day {level=2 kind=context}
**Sương thô dần.** Một nghìn giọt sương bán kính 5 µm nhập thành một giọt, và không mất chút nước nào. Giọt ấy to bao nhiêu? Bao nhiêu bề mặt đã mất, và điều đó giải phóng bao nhiêu năng lượng? Mỗi giọt che ánh sáng phía sau nó bằng cái bóng tròn $\pi r^2$. Tổng các bóng nhỏ đi với thừa số bao nhiêu? Điều này nói gì về việc ta nhìn được xa đến đâu?
:::

::: exercise exr:crv-hill-at-zero {level=2 kind=computation}
Ở @ex:crv-cloud, hơi ở 20 °C và có áp suất gấp bốn lần hơi của cái ao. Bây giờ hãy làm lại ở 0 °C, với $\gamma = \qty{75.65}{mN/m}$ và 18,02 cm³/mol, và cũng với $x = 4$. Tìm độ dài Kelvin, bán kính tới hạn, số phân tử và chiều cao ngọn đồi tính bằng $kT$. Ở 20 °C, ngọn đồi là 45,5 $kT$. Để thành mây mà không có bụi, không khí lạnh cần nhiều hơn hay ít hơn $x = 4$?
:::

::: exercise exr:crv-one-formula {level=2 kind=derivation views=true}
**Một công thức cho mọi mặt.** Hãy đưa áp suất Laplace của một mặt có hai bán kính vào bước đi từ áp suất đến hơi. Chứng tỏ rằng

$$ \ln x = \frac{\gamma V_\mathrm{m}}{RT}\left(\frac1{r_1}+\frac1{r_2}\right). $$

Tìm $x$ cho một quả cầu, cho một yên ngựa có hai bán kính bằng nhau, và cho cái cổ nước ở @ex:crv-neck. Rồi lấy một cái lỗ tròn bán kính 5,0 nm, hở ở hai đầu và được nước làm ướt. Trong lúc lỗ đầy dần, mặt nước là một cái ống chứa hơi, quanh nó là thành chất lỏng. Khi lỗ đã đầy và bắt đầu cạn, mặt nước ở mỗi đầu là nửa quả cầu. Lỗ đầy ở $x$ nào, và cạn ở $x$ nào? Hãy phác hoạ lượng nước trong lỗ theo $x$, lúc đi lên và lúc đi xuống.
:::

::: exercise exr:crv-bread {level=2 kind=context}
**Bọt trong bột nhào.** Bột nhào giữ nhiều bọt khí nhỏ. Hãy lấy 45 mN/m cho bề mặt của nó; con số này chỉ là lời đoán để làm phép tính. Tìm áp suất thêm trong một bọt bán kính 50 µm và trong một bọt 0,50 mm. Khí do men sinh ra tan trong bột và di chuyển qua bột. Nó đi vào những bọt nào? Trong lúc ủ lâu, số bọt thay đổi thế nào? Và vì sao việc đánh không khí vào bột lúc đầu lại quan trọng?
:::

::: exercise exr:crv-ice-cream {level=2 kind=context}
**Kế hoạch cho một cái tủ đông.** Trong một món kem lạnh trên giấy, tinh thể trung bình có bán kính 40 µm lúc mới làm xong và 80 µm mười ngày sau. Lấy định luật căn bậc ba. Lúc nào các tinh thể có 50 µm? Một đồng nghiệp nói: "Chúng lớn thêm 4 µm mỗi ngày, nên đó là sau hai ngày rưỡi." Chỗ sai nằm ở đâu? Hãy nêu hai điều trong công thức làm kem hay ở cửa hàng có thể làm sự lớn lên chậm lại.
:::

::: exercise exr:crv-oat-flakes {level=2 kind=estimation}
**Bữa sáng.** Hai vòng yến mạch nổi trên sữa, và chúng tiến lại gần nhau. Giữa chúng, sữa đứng cao hơn ở chỗ xa, vì sữa làm ướt chúng (@fig:crv-problem-oat-flakes). Hãy coi sữa như nước. Giữa hai vòng nó cao hơn 1,0 mm. Áp suất của nước ở đỉnh ngọn đồi này là bao nhiêu so với không khí? Mỗi vòng bị đẩy vào trong với áp suất trung bình bao nhiêu, và với lực bao nhiêu, nếu mặt ướt rộng 1 cm và cao 1 mm? Một vòng có khối lượng 0,2 g. Tốc độ của nó tăng nhanh đến mức nào?
:::

::: figure fig:crv-problem-oat-flakes {fig=p8-02-problem-oat-flakes width=0.85}
Hai vòng nổi, nhìn từ bên cạnh, cho bài tập ở trên. Chất lỏng leo lên ở mỗi thành, và giữa hai vòng thì hai chỗ leo gặp nhau.
:::

## Nghĩ lâu hơn {#sec:crv-think-longer}

::: exercise exr:crv-wall-area {level=3 kind=derivation}
**Vì sao bong bóng ở cạnh nhau.** Hai bong bóng xà phòng bằng nhau có chung một vách phẳng. (a) Ba cái màng gặp nhau dọc theo một vòng tròn. Mỗi màng kéo với cùng một lực. Chứng tỏ rằng các góc giữa chúng phải là 120°. (b) Các phần tròn có bán kính $r$. Chứng tỏ rằng vách có bán kính $\tfrac{\sqrt3}2r$, và mỗi bong bóng chứa $\tfrac98\pi r^3$ không khí. (c) So sánh diện tích của tất cả các màng với diện tích của hai bong bóng riêng lẻ có cùng lượng không khí. Chúng tiết kiệm được bao nhiêu phần trăm?
:::

::: exercise exr:crv-salt-in-a-drop {level=3 kind=derivation}
**Một giọt có muối.** Một giọt mây giữ $n$ ion của muối, và các ion ấy ở lại trong giọt mãi mãi. Muối làm áp suất hơi của nước giảm đi một phần, đúng bằng phần của các ion trong tất cả các hạt. (a) Chứng tỏ rằng với một giọt có nước nhiều hơn muối rất nhiều thì

$$ \ln x = \frac{l_\mathrm{K}}{r} - \frac{b}{r^3}, \qquad b = \frac{3nv}{4\pi}, $$

trong đó $v = \qty{0.0300}{nm^3}$ là thể tích của một phân tử nước. (b) Đồ thị có một đỉnh. Tìm bán kính và độ cao của đỉnh. (c) Một hạt NaCl có bán kính 25 nm (2165 kg/m³, 58,44 g/mol). Tìm đỉnh. Ở đúng 100 phần trăm, giọt có bán kính bao nhiêu? (d) Một hạt cùng kích thước sẽ cần gì nếu nó không có muối và chỉ được nước phủ lên?
:::

::: exercise exr:crv-hill-on-a-grain {level=3 kind=derivation}
**Nửa ngọn đồi.** Một giọt nằm trên một mặt sàn phẳng và gặp mặt sàn theo góc $\theta_\mathrm{c}$, đo ở phía trong nước. Nó là một phần của quả cầu bán kính $r$, và thể tích của nó bằng thể tích cả quả cầu nhân với

$$ f = \frac{(2+\cos\theta_\mathrm{c})(1-\cos\theta_\mathrm{c})^2}{4}. $$

Giá của mọi bề mặt của nó, đã trừ phần mặt sàn tiết kiệm được, cũng bằng giá của cả quả cầu nhân với $f$. (a) Bây giờ đỉnh đồi ở đâu, và cao bao nhiêu? (b) Tính $f$ cho 60°, và thử công thức ở 90° và 180°. (c) Trong hơi sạch, ngọn đồi là 45,5 $kT$ ở $x = 4$ và 182 $kT$ ở $x = 2$. Mặt sàn biến chúng thành bao nhiêu? (d) Điều này nói gì về cửa sổ trong mùa đông?
:::

::: exercise exr:crv-cluster-water {level=3 kind=context}
**Nước đóng thành gói nhỏ.** Một quảng cáo, do chúng tôi đặt ra cho bài này, nói: "Nước của chúng tôi gồm những cụm tí hon rộng 1 nm. Chúng giữ nguyên suốt nhiều tuần." Hãy chỉ xét phần vật lí. (a) Coi mỗi cụm là một quả cầu có bề mặt. Các cụm trong một lít có bao nhiêu diện tích, và nó tốn bao nhiêu? So sánh với nhiệt làm một lít nóng lên từ 0 đến 100 °C. (b) Nước như thế có áp suất hơi bao nhiêu? (c) Hình ảnh nào về nước lỏng đã sai ở đây, ngay từ trước khi tính?
:::

::: exercise exr:crv-melting-data {level=3 kind=data views=true}
**Bốn cái lỗ.** Các điểm của @fig:crv-melting-against-size là [@jahnert2008]:

| Bán kính của lỗ / nm | Nhiệt độ nóng chảy / K |
| ----------------------- | ----------------- |
| 1,515 | 215,0 |
| 1,715 | 224,9 |
| 1,955 | 233,3 |
| 2,215 | 239,7 |

(a) Tinh thể mỏng hơn cái lỗ một lớp $t$. Chứng tỏ rằng $1/\Delta T$ theo $R$ phải là một đường thẳng, và nói độ dốc cùng điểm bằng 0 của nó nghĩa là gì. (b) Vẽ nó, rồi tìm $t$ và hằng số $C$ trong $\Delta T = C/(R-t)$. (c) Mặt chung giữa nước đá và nước có giá bao nhiêu? (d) Các tác giả đưa ra 0,60 nm và 52,4 K nm. Bạn lệch bao nhiêu, và vì sao hai con số có thể cùng lệch một chút với nhau?
:::

::: exercise exr:crv-nuclei-in-a-cubic-metre {level=3 kind=estimation}
**Đợi một cái mầm.** Một cụm cần năng lượng $\Delta G^*$ thì có mặt với phần khoảng $e^{-\Delta G^*/kT}$ của tất cả các phân tử. Lấy hơi sạch ở 20 °C, nơi cái ao có 2339 Pa. (a) Có bao nhiêu phân tử trong một mét khối ở $x = 4$, và bao nhiêu mầm tới hạn? Nếu chúng đứng thành hàng cạnh nhau, hàng ấy dài bao nhiêu (bán kính 0,78 nm)? (b) Làm lại ở $x = 2$, nơi ngọn đồi là 182 $kT$. (c) Một cái mầm chỉ sống một phần rất nhỏ của một giây. Hãy dùng các con số của bạn để nói vì sao không khí thứ nhất tạo mưa còn không khí thứ hai thì không bao giờ.
:::
