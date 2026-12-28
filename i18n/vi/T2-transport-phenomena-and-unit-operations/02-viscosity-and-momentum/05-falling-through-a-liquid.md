---
title: Rơi trong chất lỏng
source: content/T2-transport-phenomena-and-unit-operations/02-viscosity-and-momentum/05-falling-through-a-liquid.md
source_hash: 4f3ebf0d
translator: agent:vi-2026-12
reviewed_by: ""
---

Khuấy một thìa cát vào cốc nước rồi đợi. Sau vài giây cát đã nằm ở đáy, còn nước thì đục cả một giờ. Hạt nào trong cốc cũng là vụn đá cả. Sao những hạt mịn cứ lơ lửng ở đó?

## Trọng lượng, lực đẩy lên và lực cản {#sec:vsc-three-forces}

::: figure fig:vsc-forces-on-a-grain {fig=t2-02-forces-on-a-grain width=1}
Ba lực lên một hạt đang chìm. Trọng lượng kéo xuống. Lực đẩy lên bằng trọng lượng của phần nước đáng lẽ ở chỗ của hạt. Lực cản tăng theo tốc độ, cho đến khi ba lực cộng lại bằng không.
:::

Có ba lực lên một hạt (@fig:vsc-forces-on-a-grain). Hai trong số đó không bao giờ đổi. *Trọng lượng* kéo hạt xuống. *Lực đẩy lên*, còn gọi là lực đẩy Archimedes, đẩy hạt lên bằng trọng lượng của phần nước đáng lẽ ở chỗ của nó. Cả hai cùng nhau kéo một viên bi đường kính $d$ xuống với lực
$$ F = (\rho_\mathrm{p} - \rho)\,g\,\frac{\pi d^3}{6} , $$
trong đó $\rho_\mathrm{p}$ là khối lượng riêng của hạt.

Lực thứ ba là *lực cản*. Nước bám vào hạt và đi theo hạt. Nước ở xa thì đứng yên. Vậy quanh hạt, ở phía nào tốc độ cũng có độ dốc, và động lượng từ hạt đi ra nước. Năm 1851, George Gabriel Stokes tính được là bao nhiêu [@wikipediastokeslaw2026]. Muốn tính đầy đủ thì một lát mỏng không đủ, vì nước còn phải đi vòng quanh viên bi. Ta chỉ lấy kết quả.

::: law law:vsc-stokes (Định luật Stokes) {lean="none: một kết quả về dòng chảy chậm quanh viên bi, lấy từ một nguồn, không suy ra ở đây"}
Viên bi đường kính $d$ đi chậm qua chất lỏng với tốc độ $u$ thì chịu lực cản
$$ F = 3\pi\eta\,d\,u . $$ {#eq:vsc-stokes}
Định luật đúng khi $\mathrm{Re} = \rho u d/\eta$ nhỏ hơn 1 nhiều. Ở $\mathrm{Re} = 1$, lực cản thật đã lớn hơn khoảng 15 %.
:::

Hãy nhìn xem trong đó có gì. Có *đường kính*, không có diện tích. Lực cản là do độ nhớt mà ra, còn khối lượng riêng của chất lỏng thì không có vai trò gì.

Lúc đầu hạt còn chậm và lực cản còn nhỏ. Hạt nhanh dần, lực cản tăng, và chẳng mấy chốc các lực cộng lại bằng không. Với hạt 0,1 mm, việc ấy mất vài phần nghìn giây. Từ đó trở đi tốc độ giữ nguyên. Đó là **vận tốc lắng**
$$ u = \frac{(\rho_\mathrm{p} - \rho)\,g\,d^2}{18\,\eta} . $$ {#eq:vsc-settling}

Lực kéo đi theo $d^3$ và lực cản theo $d$, nên còn lại $d^2$. *Hạt nhỏ bằng một phần mười thì cần thời gian gấp một trăm lần.* Bạn đã quen bình phương này. Nó có trong đồng hồ khuếch tán của Chương 1 và trong cái màng trên tường.

::: example ex:vsc-stokes (Cát, sương mù và sữa)
*Câu hỏi.* Mỗi thứ sau đây đi nhanh đến đâu? *Cát trong nước.* Một hạt 50 µm có khối lượng riêng 2650 kg/m³. Trong nước, với 998 kg/m³ và 1,0 mPa s, nó đạt
$$ u = \frac{(2650-998)\times\qty{9.81}{}\times(50\times10^{-6})^2}{18\times\qty{0.0010}{}}\ \text{m/s} = \qty{2.3e-3}{m/s} . $$
Nó cần 44 s cho 10 cm. Hạt 10 µm nhỏ bằng một phần năm, nên chậm hơn 25 lần: 0,09 mm/s, tức là 18 phút. Hạt 100 µm đạt 9,0 mm/s. Đó là chỗ định luật sắp hết đúng, vì $\mathrm{Re} = 0{,}9$.

*Một giọt sương mù trong không khí.* Nó có 10 µm, còn không khí có 1,2 kg/m³ và 0,018 mPa s. Vẫn công thức ấy cho 3,0 mm/s. Trong một phút nó rơi 18 cm.

*Một giọt béo trong sữa.* Hãy lấy 920 kg/m³ cho chất béo, 1030 kg/m³ và 1,5 mPa s cho chất lỏng quanh nó. Đó là các số tròn của chúng tôi. Giọt 3 µm có $-3{,}6\times10^{-7}$ m/s. Dấu trừ nói rằng nó đi lên, mỗi ngày 3,1 cm. Giọt 0,5 µm mỗi ngày lên được 0,9 mm.

*Nhìn lại.* Sương mù là nước, và nó rơi như nước. Chỉ có điều nó chậm đến mức một làn gió nhẹ nhất cũng nâng nó lên lại.
:::

::: figure fig:vsc-sinking-times {fig=t2-02-sinking-times width=1}
Thời gian đi hết 10 cm theo kích thước, cho cát trong nước, giọt nước trong không khí và giọt béo trong sữa. Trên cả hai trục, mỗi nấc là gấp mười. Ba đường có cùng độ dốc: nhỏ đi mười lần thì chậm đi một trăm lần. Do tính ra.
:::

## Cái gì rơi xuống trước {#sec:vsc-sorting}

Một con sông mang đá, cát và bùn vào hồ. Ở đó nước chậm lại, và mọi thứ bắt đầu chìm. Thứ to đến đáy trước, ngay gần cửa sông. Thứ mịn trôi ra rất xa rồi mới xuống đến đáy (@fig:vsc-sorting-by-water). Thế là cái hồ phân loại những gì con sông mang tới, chẳng cần ai làm việc.

::: figure fig:vsc-sorting-by-water {fig=t2-02-sorting-by-water width=1}
Một con sông chảy vào hồ. Sỏi nằm ở cửa sông, rồi đến cát, còn bùn mịn ra rất xa. Hình không đúng tỉ lệ.
:::

| Hạt | Kích thước | Thời gian qua 1 m nước lặng |
| --- | --- | --- |
| cát thô | 1 mm | 6 s |
| cát mịn | 0,1 mm | 2 phút |
| bùn mịn | 10 µm | 3 giờ |
| sét | 1 µm | 13 ngày |

Hàng đầu không phải từ Stokes mà ra, lát nữa bạn sẽ thấy. Hàng cuối chỉ đúng với nước lặng hoàn toàn. Chẳng có hồ nào như thế.

Bây giờ đến sữa. Sữa bò có những giọt béo, trung bình từ 2 đến 4 µm. Sau 12 đến 24 giờ, một lớp kem nổi lên trên. Các nhà máy sữa ép sữa ở áp suất cao qua những ống hẹp. Sau đó các giọt chỉ còn khoảng 0,4 µm [@wikipediamilk2026]. Bình phương nói gì? Nhỏ hơn tám lần thì chậm hơn 64 lần. Trong thời gian mà một chai sữa để được, chẳng có kem nào nổi lên (@fig:vsc-cream-on-milk).

::: figure fig:vsc-cream-on-milk {fig=t2-02-cream-on-milk width=1}
Hai cốc sữa sau một ngày. Với các giọt 3 µm, chất béo đang đi lên. Với các giọt 0,4 µm, hầu như chưa có gì xảy ra. Các giọt vẽ to hơn thật rất nhiều.
:::

> **Mô hình đơn giản thì quá chậm.** Theo công thức của ta, mỗi ngày chất béo lên được 3 cm. Trong một thùng cao đựng sữa tươi, kem nổi nhanh hơn thế. Chính trang ấy nói vì sao: các giọt tụ lại thành những chùm to, và cả chùm đi lên như một giọt to. Khi một con số không khớp, trước hết hãy hỏi xem $d$ có đúng là kích thước mà bạn nghĩ không.

## Định luật hết đúng ở đâu {#sec:vsc-stokes-stops}

Hãy đặt 1 mm vào công thức. Nó nói rằng hạt cát chìm với 0,9 m/s, mỗi giây một mét. Chưa ai thấy thế bao giờ. Hạt cỡ này làm nước xoáy lên phía sau nó, và việc ấy tốn hơn việc bám dính nhiều.

::: figure fig:vsc-where-stokes-stops {fig=t2-02-where-stokes-stops width=1}
Lực cản thật chia cho lực cản của Stokes, theo số Reynolds. Đến khoảng 0,1 thì định luật chỉ sai trong vòng 3 %. Ở 1 nó sai 15 %, và ở 100 lực cản lớn hơn 4,5 lần. Đường này là đường khớp của Schiller và Naumann.
:::

Với viên bi có $\mathrm{Re}$ từ 0,1 đến 1000, người ta thường dùng công thức khớp
$$ \frac{F}{F_\mathrm{Stokes}} = 1 + \qty{0.15}{}\,\mathrm{Re}^{\qty{0.687}{}} , $$ {#eq:vsc-schiller}
của Schiller và Naumann [@argatov2023]. Đây là một *công thức thực nghiệm*, tức là một đường kẻ qua các số đo, chứ không phải định luật. Với nó, hạt 1 mm chìm với 0,16 m/s, chậm hơn sáu lần so với Stokes. Hạt 0,1 mm có 8,0 thay cho 9,0 mm/s.

Vậy cách làm là thế này. Tính tốc độ bằng Stokes. Rồi tính Re với tốc độ ấy. Nếu nó dưới 0,1 thì xong. Nếu nó khoảng 1 thì tốc độ của bạn cao hơn thật khoảng 10 %. Nếu nó lớn hơn 1 nhiều thì con số ấy vô giá trị, và bạn làm lại từ đầu với công thức khớp.

::: check chk:falling-through-a-liquid
1. Một hạt chìm trong 20 s. Hạt cùng loại đá, to gấp ba, cần bao lâu? Cả hai đều có Re nhỏ hơn nhiều so với $\mathrm{Re} = 1$.
2. Mật ong nhớt gấp hàng nghìn lần nước. Vận tốc lắng của một hạt thay đổi thế nào, và Re thay đổi thế nào?
3. Hai viên bi cùng cỡ, một bằng thép và một bằng gỗ, đều nhỏ đến mức định luật Stokes đúng. Trong không khí, viên bằng thép có rơi nhanh hơn không?
4. Trong một con tàu lơ lửng quanh Trái Đất, không vật gì có trọng lượng. Khi ấy kem trong sữa làm gì?
:::
