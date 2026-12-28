---
title: Giọt nước biến mất
source: content/T2-transport-phenomena-and-unit-operations/04-ficks-law/04-a-drop-that-vanishes.md
source_hash: 957b7ed8
translator: agent:vi-2026-12
reviewed_by: ""
---

Cái cốc có thành để giữ cho không khí yên. Giọt nước thì không có gì che cả. Quanh nó, hơi nước đi ra mọi phía. Cái màng quanh một quả cầu dày bao nhiêu, khi chẳng ai dựng nó lên?

## Vỏ này đến vỏ khác {#sec:mfx-shells}

Hãy vẽ quanh giọt nước một quả cầu lớn hơn nó một chút. Rồi vẽ một quả cầu lớn gấp đôi (@fig:mfx-shell-round-a-drop). Toàn bộ hơi nước rời giọt nước đều qua quả cầu thứ nhất, và vẫn hơi nước ấy qua quả cầu thứ hai. Nhưng quả cầu thứ hai có diện tích gấp bốn. Vậy mỗi mét vuông của nó chỉ nhận một phần tư mật độ dòng.

::: figure fig:mfx-shell-round-a-drop {fig=t2-04-shell-round-a-drop width=1}
Cùng một dòng đi qua những lớp vỏ lớn dần. Cách tâm xa gấp đôi thì diện tích lớn gấp bốn, và mật độ dòng còn một phần tư.
:::

Trong màng phẳng, mật độ dòng ở đâu cũng như nhau, và đường phân bố thẳng. Ở đây càng ra ngoài thì mật độ dòng càng giảm, theo bình phương của khoảng cách $r$ đến tâm. Vậy độ dốc cũng giảm như thế: dốc ở sát giọt nước, thoải ở xa. Đường cong nào có độ dốc kiểu $1/r^2$? Bạn đã gặp nó ở F1. Đó là $1/r$ (@fig:mfx-profile-round-a-drop).

::: figure fig:mfx-profile-round-a-drop {fig=t2-04-profile-round-a-drop width=1}
Hơi nước quanh một giọt nước. Đường cong giảm theo $1/r$. Đường đứt nét kéo dài độ dốc ở bề mặt. Nó xuống đến giá trị của căn phòng sau đúng một bán kính của giọt.
:::

Gọi $r_\mathrm{d}$ là bán kính của giọt nước, $c_\mathrm{s}$ là nồng độ ở bề mặt giọt và $c_\infty$ là nồng độ của căn phòng. Khi ấy
$$ c = c_\infty + (c_\mathrm{s} - c_\infty)\,\frac{r_\mathrm{d}}{r} . $$ {#eq:mfx-ball-profile}
Ở bề mặt, độ dốc là $-(c_\mathrm{s} - c_\infty)/r_\mathrm{d}$. Vậy mật độ dòng ở đó là
$$ J = \frac{D\,(c_\mathrm{s}-c_\infty)}{r_\mathrm{d}} . $$ {#eq:mfx-ball-flux}

Hãy so với @eq:mfx-film. Đây là một màng phẳng có bề dày $\delta = r_\mathrm{d}$. *Giọt nước mặc một cái màng dày bằng chính bán kính của mình.* Câu này là điều cốt lõi của mục. Giọt nhỏ mặc chiếc áo mỏng, nên mỗi mét vuông của giọt nhỏ mất nhiều hơn.

## Bình phương giảm đều {#sec:mfx-square-law}

::: theorem thm:mfx-square-law (Định luật bình phương) {lean="none: một cân bằng trên giọt nước mô hình, không phải một mệnh đề thuần tuý toán học"}
Một giọt tròn của một chất lỏng, có đường kính $d_0$, khô đi trong không khí đứng yên ở nhiệt độ cố định. Khối lượng riêng của chất lỏng là $\rho$ và khối lượng mol của nó là $M$. Khi ấy *bình phương* của đường kính giảm đều theo thời gian:
$$ d^2 = d_0^2 - b\,t , \qquad b = \frac{8\,D\,M\,(c_\mathrm{s}-c_\infty)}{\rho} . $$ {#eq:mfx-square-law}
Giọt nước hết sau khoảng thời gian $d_0^2/b$.
:::

::: derivation der:mfx-square-law (Từ chiếc áo đến bình phương) {for=thm:mfx-square-law lean="none: các bước là những cân bằng của một mô hình"}
1. *Cái gì đi ra.* Giọt nước có bề mặt $\pi d^2$, và mật độ dòng là $2D(c_\mathrm{s}-c_\infty)/d$. Tích của chúng là lượng nước đi ra trong một giây, $2\pi D\,(c_\mathrm{s}-c_\infty)\,d$. Nó tỉ lệ với *bề ngang* của giọt, không tỉ lệ với bề mặt.
2. *Cái gì đang có.* Giọt nước chứa lượng chất $\rho\,\pi d^3/(6M)$.
3. *Một lớp mỏng.* Cho đường kính co lại một chút $\Delta d$. Lượng chất giảm đi $\rho\,\pi d^2\,\Delta d/(2M)$. Đặt nó bằng lượng đi ra trong khoảng thời gian $\Delta t$:
$$ \frac{\rho\,\pi d^2}{2M}\,\Delta d = 2\pi D\,(c_\mathrm{s}-c_\infty)\,d\,\Delta t . $$
4. *Nhìn vào bình phương.* Khi $d$ co lại $\Delta d$, bình phương của nó giảm đi $2d\,\Delta d$. Chia bước 3 cho $\pi d$ rồi sắp xếp lại:
$$ 2d\,\Delta d = \frac{8DM\,(c_\mathrm{s}-c_\infty)}{\rho}\,\Delta t . $$
Ở vế phải không có gì phụ thuộc vào $d$. Vậy mỗi giây bình phương mất đi cùng một lượng.
:::

::: figure fig:mfx-square-law {fig=t2-04-square-law width=1}
Cùng một giọt nước vẽ ba lần: đường kính, bình phương của đường kính và thể tích, theo thời gian. Bình phương giảm theo một đường thẳng. Thể tích lúc đầu giảm nhanh, về cuối giảm chậm, còn đường kính thì ngược lại.
:::

Hãy nhìn @fig:mfx-square-law và đoạn cuối của giọt nước. Đã qua một nửa thời gian, và bình phương còn một nửa. Đường kính vẫn còn 71 phần trăm, nhưng nước chỉ còn 35 phần trăm. Trong phần mười cuối của đời mình, giọt nước co từ một phần ba bề ngang cho đến khi không còn gì. Đó là điều bạn thấy trên lá: rất lâu gần như không đổi, rồi biến mất.

::: example ex:mfx-drop (Ba giọt nước ở nhiệt độ cố định)
*Câu hỏi.* Các giọt 10 µm, 0,1 mm và 1 mm sống được bao lâu ở 20 °C và 50 phần trăm, nếu chúng luôn ở 20 °C?

*Tốc độ giảm.*
$$ b = \frac{8\times\qty{2.4e-5}{m^2/s}\times\qty{0.0180}{kg/mol}\times\qty{0.480}{mol/m^3}}{\qty{998}{kg/m^3}} = \qty{1.66e-9}{m^2/s} . $$

*Thời gian sống.* Với 1 mm là $(10^{-3})^2/(1{,}66\times10^{-9}) = 600$ s, tức là 10 phút. Với 0,1 mm là một phần trăm của số đó, 6 s. Với 10 µm là 0,06 s.

*Nhìn lại.* Rộng gấp mười thì sống lâu gấp trăm. Vì vậy đám sương gồm những giọt nhỏ tan ngay ở cửa một căn phòng khô, còn vũng nước thì nằm lại hàng giờ. Nhưng các giọt nước không ở mãi 20 °C, và phần sau sẽ sửa chỗ đó.
:::

## Giọt nước lạnh đi {#sec:mfx-drop-cold}

Nước bay hơi thì mang nhiệt đi, mỗi mol 44,5 kJ (Tập T1). Không ai sưởi cho giọt nước. Vậy nó lạnh đi, cho đến khi nhiệt từ không khí vào bằng nhiệt mà hơi nước mang ra (@fig:mfx-drop-gets-cold).

::: figure fig:mfx-drop-gets-cold {fig=t2-04-drop-gets-cold width=1}
Nhiệt độ của một giọt nước 1 mm trong nửa phút đầu, trong không khí đứng yên 20 °C với độ ẩm 50 phần trăm. Nó giảm xuống 13,3 °C rồi dừng ở đó. Tính với một nhiệt độ chung cho cả giọt.
:::

Nhiệt đi vào qua đúng chiếc áo mà hơi nước đi ra. Vậy cả hai cùng có bề dày $r_\mathrm{d}$, và nó biến khỏi cân bằng:
$$ \lambda\,(T_\infty - T_\mathrm{s}) = D\,L_\mathrm{v}\,(c_\mathrm{s} - c_\infty) . $$ {#eq:mfx-cold-drop}
Ở đây $\lambda$ là độ dẫn nhiệt của không khí, khoảng 0,0257 W/(m K) [@wikipediathermalconductivities2026], và $L_\mathrm{v}$ là nhiệt bay hơi của một mol. Vế trái tăng khi giọt nước lạnh đi. Vế phải giảm, vì trên mặt nước lạnh có ít hơi nước hơn. Hãy thử vài nhiệt độ:

| Giọt nước ở | $c_\mathrm{s}$ tính bằng mol/m³ | nhiệt vào, vế trái, tính bằng mW/m | nhiệt cần có, vế phải, tính bằng mW/m |
| ------: | ---: | ---: | ---: |
| 20 °C | 0,960 | 0 | 513 |
| 16 °C | 0,760 | 103 | 299 |
| 14 °C | 0,672 | 154 | 205 |
| 13,3 °C | 0,644 | 172 | 175 |
| 12 °C | 0,594 | 206 | 122 |

Vậy giọt nước dừng lại ở gần 13,3 °C. Con số này có ba điều đáng ngạc nhiên.

- *Nó không phụ thuộc vào kích thước.* Giọt sương mù và giọt mưa lạnh như nhau, chỉ có điều giọt nhỏ lạnh sớm hơn.
- *Độ chênh đã nhỏ đi nhiều.* Nó không còn là 0,480 mà là 0,164 mol/m³. Vậy giọt nước lạnh sống *lâu gấp ba*: 0,2 s; 18 s và 30 phút thay cho ba thời gian ở trên.
- *Bây giờ nhiệt cũng quyết định.* Giọt nước trên hòn đá ấm lấy nhiệt từ hòn đá, và khi ấy các con số đầu tiên gần sự thật hơn.

Trong không khí chuyển động, giọt nước dừng lại ở 13,8 °C và sống lâu gấp 2,6 lần so với ở 20 °C. Lí do có ở Chương 5. Chúng ta tính với không khí đứng yên.

::: figure fig:mfx-life-of-a-drop {fig=t2-04-life-of-a-drop width=1 interactive=mfx-life-of-a-drop}
Thời gian sống của một giọt nước ở 20 °C theo bề ngang ban đầu, cho ba độ ẩm. Cả hai thang chia theo bước gấp mười, và đường có độ dốc bằng hai. Các giọt lạnh đúng đến mức không khí đứng yên làm chúng lạnh. Trên màn hình, hai thanh trượt chỉnh kích thước và độ ẩm.
:::

Bây giờ câu hỏi mở đầu đã có câu trả lời. Hai giọt nước trên lá rộng 1 mm và 2 mm. Trong không khí đứng yên 20 °C với độ ẩm 50 phần trăm, giọt nhỏ sống nửa giờ, giọt lớn sống hai giờ. Nếu mặt trời sưởi ấm chiếc lá thì chúng mất nhanh hơn, có thể đến ba lần. Mà lúc mặt trời mọc thì hầu như không bao giờ không khí khô đến thế. Với 90 phần trăm, giọt 2 mm sống 11 giờ, và với 100 phần trăm thì nó ở lại (@fig:mfx-life-of-a-drop).

> **Giọt nước nằm trên lá.** Quả cầu của chúng ta treo tự do. Nửa quả cầu nằm trên một chiếc lá phẳng, lá không hút nước và không đưa nhiệt, cũng sống lâu đúng như thế. Lí do là một tấm gương. Chiếc lá cắt quả cầu cùng chiếc áo của nó thành hai nửa bằng nhau, và không có hơi nước nào qua chỗ cắt.

## Rơi hay biến mất? {#sec:mfx-fall}

::: example ex:mfx-fall (Giọt nước có xuống đến sàn không?)
*Câu hỏi.* Các giọt 0,1 mm và 10 µm rời miệng người hay bình xịt ở độ cao 2 m, ở 20 °C và 50 phần trăm. Giọt nào xuống đến sàn?

*Sự rơi.* Quả cầu nhỏ trong không khí rơi với tốc độ không đổi, $v = \rho g d^2/18\eta$ (@law:vsc-stokes) [@wikipediastokeslaw2026]. Không khí có độ nhớt $\eta$ = 1,8 × 10⁻⁵ Pa s [@wikipediaviscosity2026]. Với 0,1 mm
$$ v = \frac{998\times\qty{9.81}{}\times(10^{-4})^2}{18\times\qty{1.8e-5}{}} = \qty{0.30}{m/s} , $$
và 2 m mất khoảng 7 s. Thật ra là 8 s: ở đây Re bằng 2, và ở Re = 2 thì định luật Stokes cho tốc độ lớn hơn khoảng một phần năm (@sec:vsc-stokes-stops). Giọt nước lạnh sống 18 s. Vậy nó xuống đến sàn, nhỏ hơn lúc đầu.

*Giọt nhỏ.* Kích thước bằng một phần mười thì tốc độ bằng một phần trăm: 3 mm/s, tức là 11 phút cho 2 m. Nó sống 0,2 s. Trong khoảng thời gian ấy nó rơi chưa đến một milimét.

*Nhìn lại.* Thời gian rơi tỉ lệ với một chia cho bình phương của kích thước, còn thời gian sống tỉ lệ với chính bình phương ấy. Vậy hai đường cắt nhau rất dốc (@fig:mfx-fall-or-vanish). Ranh giới giữa "xuống đến nơi" và "không bao giờ xuống đến nơi" rất rõ, và nó nằm ở gần một phần mười milimét.
:::

::: figure fig:mfx-fall-or-vanish {fig=t2-04-fall-or-vanish width=1}
Thời gian rơi 2 m và thời gian biến mất, theo kích thước của giọt nước, cho không khí 20 °C với độ ẩm 50 phần trăm. Hai đường cắt nhau ở gần 0,08 mm. Tính cho những giọt đã lạnh và giữ nguyên tốc độ.
:::

::: figure fig:mfx-cloud-of-a-sneeze {fig=t2-04-cloud-of-a-sneeze width=1}
Một đám giọt đủ cỡ rời khỏi miệng. Giọt lớn rơi theo đường cong. Giọt nhỏ khô trong chớp mắt, và những gì tan trong nó ở lại trong không khí thành một hạt nhỏ. Các kích thước được vẽ to hơn thật.
:::

Giọt nước tinh khiết thì biến mất. Giọt nước bọt hay nước biển thì không, vì muối và những thứ khác còn lại. Người ta treo những giọt nước bọt trong một luồng âm thanh, và chúng khô còn khoảng một phần năm bề ngang ban đầu, dù độ ẩm là bao nhiêu trong khoảng từ 6 đến 65 phần trăm [@lieber2021]. Bề ngang bằng một phần năm thì rơi chậm hơn 25 lần, nếu hạt khô nặng bằng giọt nước cùng cỡ. Vậy một cái hắt hơi có hai kết cục: một phần xuống sàn sau vài giây, và một phần bay lơ lửng hàng giờ (@fig:mfx-cloud-of-a-sneeze).

::: check chk:a-drop-that-vanishes
1. Một giọt 2 mm và một giọt 1 mm khô bên cạnh nhau. Trong một giây, giọt nào mất nhiều nước hơn, và gấp bao nhiêu lần?
2. Sau mười phút, bình phương của một đường kính đã giảm từ 4 xuống 3 mm². Khi nào thì giọt nước hết?
3. Giọt nước lạnh dừng lại ở một nhiệt độ không phụ thuộc vào kích thước của nó. Vì sao?
4. Vì sao cái khăn ướt sờ vào thấy lạnh, dù nó treo trong phòng ấm?
:::
