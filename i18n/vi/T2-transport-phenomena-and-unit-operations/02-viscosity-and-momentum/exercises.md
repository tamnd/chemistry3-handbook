---
title: Bài tập
source: content/T2-transport-phenomena-and-unit-operations/02-viscosity-and-momentum/exercises.md
source_hash: c3a7c726
translator: agent:vi-2026-12
reviewed_by: ""
---

Một sao là bước đầu tiên. Hai sao cần hai ý, hoặc cần số liệu. Ba sao có thể mất cả một buổi tối, và mỗi bài ba sao đều có gợi ý ở phần lời giải. Bài nào cũng hãy bắt đầu bằng một phác hoạ của đường phân bố. Nếu không nói gì khác thì nước có 998 kg/m³ và 1,0 mPa s, si-rô 60 % đường có 1286 kg/m³ và 58,5 mPa s, không khí có 1,2 kg/m³ và 0,018 mPa s, và $g = 9{,}81$ m/s². Số nào là bịa ra thì đề bài có nói.

## Những bước đầu tiên

::: exercise exr:vsc-six-liquids {level=1 kind=estimation}
Đây là sáu chất lưu: mật ong, nước, hắc ín, không khí, máu và dầu ô liu.

- *(a)* Xếp chúng theo thứ tự mà không xem lại, loãng nhất đứng đầu. Rồi so với @fig:vsc-ladder-of-viscosity.
- *(b)* Mỗi chất khác nước bao nhiêu luỹ thừa của mười?
- *(c)* Nếu bạn làm ấm hoặc làm lạnh, chất nào trong sáu chất có thể đổi chỗ với chất đứng cạnh?
:::

::: exercise exr:vsc-pull-a-tray {level=1 kind=computation}
Một cái khay 20 cm × 30 cm nằm trên lớp dầu ô liu 0,50 mm, có 56 mPa s. Có người kéo nó với 0,20 m/s.

- *(a)* Tốc độ cắt, ứng suất cắt và lực là bao nhiêu?
- *(b)* Nếu trong khe là nước thì lực là bao nhiêu?
- *(c)* Nếu kéo bằng 1,0 N thì trên dầu, khay đi nhanh đến đâu?
:::

::: exercise exr:vsc-change-one-number {level=1 kind=computation views=true}
Mỗi giây có 10 mL nước chảy qua một cái ống, ở 20 °C và chảy êm. Mỗi lần chỉ con số được nêu thay đổi.

- *Kí hiệu:* bao nhiêu nước chảy qua khi *(a)* ống dài gấp đôi, *(b)* áp suất gấp ba, *(c)* bán kính nhỏ đi 20 %, *(d)* nước có 0 °C, *(e)* bán kính gấp đôi và độ dài gấp mười sáu?
- *Đường cong:* phác đường phân bố tốc độ cho ống đầu tiên và cho trường hợp *(c)* trên cùng một trục.
- *Các hạt:* một vạch màu mảnh được kẻ thẳng ngang ống. Hãy vẽ nó sau một giây, trong cả hai ống.
:::

::: exercise exr:vsc-unit-of-eta {level=1 kind=derivation}
- *(a)* Tìm đơn vị của $\eta$ từ định luật Newton, và chỉ từ đó.
- *(b)* Tìm lại nó từ @eq:vsc-pipe-flow.
- *(c)* Chứng tỏ rằng $\eta/\rho$ có cùng đơn vị với hệ số khuếch tán.
- *(d)* Một người bạn viết $u = \rho g\delta/(2\eta)$ cho tốc độ ở mặt thoáng của màng. Khi ấy tốc độ có đơn vị gì?
:::

::: exercise exr:vsc-honeycomb {level=1 kind=context}
Người ta muốn thay một ống bằng nhiều ống nhỏ có *cùng tổng diện tích* (@fig:vsc-problem-honeycomb-of-tubes).

- *(a)* Với bốn ống nhỏ, mỗi ống rộng bao nhiêu? Ở cùng áp suất, cả bốn ống cho chảy qua bao nhiêu so với một ống rộng?
- *(b)* Tìm quy tắc cho $N$ ống nhỏ.
- *(c)* $N$ ống ấy có mặt thành gấp bao nhiêu lần?
- *(d)* Một cái máy phải đưa nhiệt từ chất lỏng vào thành ống. Vì sao người làm máy vẫn có thể chọn kiểu tổ ong?
:::

::: figure fig:vsc-problem-honeycomb-of-tubes {fig=t2-02-problem-honeycomb-of-tubes width=1}
Một ống, bốn ống và mười sáu ống, cắt ngang. Diện tích để nước chảy qua trong cả ba đều như nhau.
:::

## Hai ý cùng một lúc

::: exercise exr:vsc-bottle-on-its-head {level=2 kind=estimation}
Một chai si-rô đứng dốc ngược cho chảy hết. Hãy coi thành trong của nó như một tấm phẳng, cao 10 cm và một vòng dài 20 cm.

- *(a)* Ở 20 °C, sau bao lâu thì trên thành chỉ còn 1,0 g?
- *(b)* Sau bao lâu thì còn 0,10 g?
- *(c)* Chai đứng trong tủ lạnh ở 5 °C, ở đó si-rô có 160 mPa s. Các thời gian thay đổi thế nào?
- *(d)* Có người rót vào một ít nước 40 °C rồi lắc chai. Con số nào của @eq:vsc-drain thay đổi nhiều nhất, và vì hai lí do nào?
:::

::: exercise exr:vsc-narrow-vessel {level=2 kind=context}
Hãy coi một mạch máu như một ống cứng, trong đó dòng chảy êm. Đây là một mô hình, không phải lời khuyên về sức khoẻ.

- *(a)* Cả ống mất 20 % bán kính. Với cùng áp suất, dòng chảy còn bao nhiêu?
- *(b)* Áp suất phải gấp bao nhiêu lần thì có lại dòng chảy cũ?
- *(c)* Bây giờ chỉ một phần mười độ dài mất 20 % bán kính. Dòng chảy còn bao nhiêu?
- *(d)* Trong đúng phần mười ấy, một nửa bán kính đã mất. Còn bao nhiêu? Hãy so hai câu trả lời cuối. Điều đó nói gì về một cái ống hẹp dần từng chút một?
- *(e)* Kể hai điều mà mô hình nói sai về một mạch máu thật.
:::

::: exercise exr:vsc-muddy-glass {level=2 kind=estimation}
Một cốc nước bùn sâu 10 cm đứng yên. Các hạt có 2650 kg/m³.

- *(a)* Sau một giờ, hạt lớn nhất còn lơ lửng được trong đó to bao nhiêu? Còn sau một ngày?
- *(b)* Cốc bên cạnh chỉ sâu 5 cm. Các kích thước thay đổi thế nào?
- *(c)* Nước ấm 40 °C có trong nhanh hơn không? Nhanh hơn bao nhiêu lần?
- *(d)* Sau ba ngày nước đã trong. Một vi khuẩn sống cỡ 1 µm có thể có 1100 kg/m³. Nó đã chìm được bao xa? Chữ "trong" nói gì về chữ "uống được"?
:::

::: exercise exr:vsc-four-weights {level=2 kind=data}
Hai bạn học sinh làm bài thực hành với tấm 10 cm × 10 cm và si-rô 60 % đường. Các con số là bịa ra.

| Thời gian, phút | 1 | 2 | 4 | 8 |
| --- | ---: | ---: | ---: | ---: |
| Anh, si-rô, g | 1,33 | 0,92 | 0,67 | 0,46 |
| Ben, si-rô, g | 1,48 | 1,07 | 0,82 | 0,61 |

- *(a)* Tính độ nhớt từ từng khối lượng của Anh, với @eq:vsc-lab. Phòng của bạn ấy có nhiệt độ bao nhiêu?
- *(b)* Làm như thế với số của Ben. Bạn thấy gì?
- *(c)* Vẽ cả hai hàng theo $1/\sqrt t$. Hai đường thẳng gặp trục ở bên trái tại đâu?
- *(d)* Rất có thể Ben đã làm gì khác đi? Nếu tính đến điều ấy thì độ nhớt của Ben là bao nhiêu?
:::

::: exercise exr:vsc-two-moving-plates {level=2 kind=derivation views=true}
Hai tấm phẳng có khe 2,0 mm, ở giữa là nước. Cả hai đều có thể chuyển động.

- *Kí hiệu:* tấm dưới đi sang phải với 0,10 m/s, tấm trên đi sang phải với 0,30 m/s. Tìm $u(x)$ từ cân bằng của một lát mỏng, và tìm ứng suất cắt. Làm lại khi tấm dưới đi sang *trái* với 0,10 m/s và tấm trên đi sang phải với 0,10 m/s.
- *Đường cong:* vẽ cả hai đường phân bố. Ở đâu nước đứng yên?
- *Các hạt:* bạn ngồi trên tấm dưới và nhìn nước. Bạn có biết được mình đang ở trường hợp nào không?
:::

::: exercise exr:vsc-two-layers {level=2 kind=derivation}
Giữa hai tấm phẳng có hai lớp, lớp này trên lớp kia: 1,0 mm dầu ô liu có 56 mPa s và 1,0 mm nước. Tấm phía dầu đứng yên, còn tấm phía nước chuyển động với 0,10 m/s.

- *(a)* Bên trong không sinh ra gì. Cân bằng nói gì về mật độ dòng trong hai lớp?
- *(b)* Tìm ứng suất cắt. Lớp nào quyết định nó?
- *(c)* Chỗ hai chất lỏng chạm nhau đi nhanh đến đâu? Hãy vẽ đường phân bố.
- *(d)* Dầu chảy qua ống cùng với nước, mà nước ở sát thành, thì dễ hơn là chảy không có nước. Hãy giải thích bằng hình vẽ của bạn.
:::

## Cho một buổi tối dài

::: exercise exr:vsc-flat-slit {level=3 kind=derivation}
Nước bị ép qua một khe phẳng giữa hai bức tường. Hai tường cách nhau $h$, khe rộng $b$ và dài $L$ theo dòng chảy.

- *(a)* Đặt $x = 0$ ở chính giữa. Viết cân bằng cho một tấm từ $-x$ đến $x$, và tìm ứng suất cắt.
- *(b)* Tìm đường phân bố tốc độ.
- *(c)* Chứng tỏ rằng $\dot V = \dfrac{b\,h^3}{12\,\eta}\,\dfrac{\Delta p}{L}$.
- *(d)* Một vết nứt trên tường rộng 0,10 mm, dài 1,0 m và sâu 2,0 cm. Nước phía sau có áp suất 10 kPa. Trong một phút, bao nhiêu nước chảy qua? Bao nhiêu, khi vết nứt chỉ rộng bằng một nửa?
- *(e)* Vì sao ở đây là bậc ba, còn trong ống là bậc bốn?
:::

::: exercise exr:vsc-dust-and-fog {level=3 kind=estimation}
Bụi có 2000 kg/m³. Trước hết hãy coi không khí đứng yên.

- *(a)* Hạt bụi 10 µm; 2,5 µm và 1 µm cần bao lâu để rơi 2,5 m?
- *(b)* Kiểm tra số Reynolds của hạt lớn nhất.
- *(c)* Không khí trong phòng chuyển động vài xentimét mỗi giây, chỗ này lên, chỗ kia xuống. Ba thời gian của bạn sẽ ra sao?
- *(d)* Bộ lọc chỉ lấy được bụi ra khỏi phần không khí đi qua nó. Phòng có 50 m³. Mỗi giờ quạt phải đưa bao nhiêu không khí qua bộ lọc thì mới lấy đi được nhiều bụi 1 µm hơn là để bụi tự rơi?
- *(e)* Đám mây gồm những giọt nước. Vì sao nó không rơi xuống? Hãy nêu hai lí do bằng con số.
:::

::: exercise exr:vsc-ring-in-ring {level=3 kind=derivation}
Một cây que mảnh bán kính $a$ nằm đúng trên trục của ống bán kính $R$. Chất lỏng chảy trong vành ở giữa.

- *(a)* Viết cân bằng cho vành từ $r$ đến $r + \mathrm dr$. Chứng tỏ rằng $r\,\tau_\mathrm{s} = \dfrac{\Delta p}{2L}\,r^2 + C$, với một số $C$ mà bạn chưa biết.
- *(b)* Tìm đường phân bố, với hai điều kiện ở hai thành.
- *(c)* Ở bán kính nào thì tốc độ lớn nhất? Lấy $a = R/10$.
- *(d)* Dòng chảy bằng dòng của ống trống nhân với
$$ 1 - k^4 - \frac{(1-k^2)^2}{\ln(1/k)}, \qquad k = a/R . $$
Một cây que có bán kính bằng một phần mười làm mất bao nhiêu dòng chảy? Còn cây que bằng một phần trăm?
- *(e)* Trong *(d)*, cây que chiếm 1 % diện tích. Vì sao nó làm mất nhiều hơn thế?
:::

::: exercise exr:vsc-ketchup {level=3 kind=data views=true}
Có người đặt tương cà vào giữa hai tấm phẳng. Các điểm là bịa ra, và các điểm thật cũng trông như thế.

| Tốc độ cắt, 1/s | 5 | 10 | 20 | 40 | 80 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Ứng suất cắt, Pa | 26 | 29 | 34 | 44 | 64 |

- *Đường cong:* vẽ các điểm. Đó là đường nào trong bốn đường của @fig:vsc-four-curves? Đọc ứng suất khởi đầu.
- *Kí hiệu:* tính $\tau_\mathrm{s}/\dot\gamma$ cho điểm đầu và điểm cuối. Với 1100 kg/m³, lớp dày đến đâu thì ở mãi trên tường thẳng đứng?
- *Các hạt:* chai đứng dốc ngược. Trong cổ chai có một cái nút tương cà. Hãy cân trọng lượng của nó với ứng suất khởi đầu ở thành cổ chai. Cổ chai phải rộng bao nhiêu thì tương cà tự chảy ra? Vỗ vào chai thì được gì?
:::

::: exercise exr:vsc-can-it-be-true {level=3 kind=context}
*Điều này có đúng được không?* Chúng tôi viết câu này cho cuốn sách: "Vòi phun mới của chúng tôi có đường kính bằng một nửa. Vì thế nó chỉ cho qua một nửa lượng dầu, và bạn tiết kiệm được một nửa tiền sưởi."

- *(a)* Theo định luật Hagen và Poiseuille thì còn lại bao nhiêu phần?
- *(b)* Vòi phun là một cái lỗ ngắn, không phải một cái ống dài. Trong lỗ ngắn, tốc độ hầu như không phụ thuộc vào bề rộng. Khi ấy còn lại bao nhiêu phần?
- *(c)* Ngôi nhà vẫn mất nhiệt nhiều như trước. Lò đốt sẽ làm gì?
- *(d)* Hãy viết giúp người bán một câu đúng.
:::

::: exercise exr:vsc-break-the-fourth-power {level=3 kind=data}
Hai ống trơn, mỗi ống dài 10 m. Một ống có đường kính 20 mm, ống kia 10 mm. Bảng ghi dòng nước chảy qua. Các con số được tính bằng công thức của Chương 6, chưa ai đo chúng.

| Áp suất, Pa | 20 | 50 | 10 000 | 100 000 |
| --- | ---: | ---: | ---: | ---: |
| 20 mm, mL/s | 7,9 | 19,6 | 397 | 1480 |
| 10 mm, mL/s | 0,49 | 1,23 | 60,5 | 226 |

- *(a)* Trong mỗi cột, chia hàng thứ nhất cho hàng thứ hai. Ở đâu thì luỹ thừa bậc bốn đúng?
- *(b)* Tính Re cho từng con số. Ranh giới ở đâu?
- *(c)* Từ 10 000 đến 100 000 Pa, áp suất gấp mười. Dòng chảy tăng bao nhiêu lần? Nếu chảy êm thì sao?
- *(d)* Hai cột cuối đi theo luỹ thừa bậc mấy của đường kính?
- *(e)* Hãy nói bằng lời một lí do vì sao trong dòng chảy rối, ống hẹp *ít* thiệt hơn so với trong dòng chảy êm.
:::
