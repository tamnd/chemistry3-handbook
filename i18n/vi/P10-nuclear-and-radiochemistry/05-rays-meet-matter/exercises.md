---
title: Bài tập
source: content/P10-nuclear-and-radiochemistry/05-rays-meet-matter/exercises.md
source_hash: 29e08bb1
translator: agent:vi-2026-12
reviewed_by: ""
---

Một sao là bước đầu tiên. Hai sao cần hai ý, hoặc một đồ thị. Ba sao có thể mất cả một buổi tối, và mỗi bài như thế có một gợi ý trong phần lời giải. Hãy đoán trước khi tính. Trong một bài ước lượng, lệch ba lần về phía nào cũng là kết quả tốt. Mọi chùm tia đều hẹp, nếu không nói gì khác. Các lớp giảm nửa nằm trong Bảng E (@sec:rys-half-layer), và một cặp ion trong không khí giá 34 eV. Các máy đếm, lớp chắn và tốc độ đếm là tự nghĩ ra cho trang này. Tất cả đều làm trên giấy, và không câu trả lời nào ở đây là bản thiết kế cho một lớp chắn.

## Những bước đầu tiên

::: exercise exr:rys-radium-pairs {level=1 kind=computation}
**Hoá đơn cho radium.** Hạt alpha của radium-226 (rađi) có 4,78 MeV. Quãng chạy của nó trong không khí là 3,4 cm.

- *(a)* Nó để lại bao nhiêu cặp ion trong không khí?
- *(b)* Các electron của những cặp này có tổng điện tích bao nhiêu?
- *(c)* Trung bình có bao nhiêu cặp trên một milimét? Hãy so với electron nhanh nhất của carbon-14, 156 keV, có đường đi 28 cm.
- *(d)* Hạt alpha này mất nhiều nhất bao nhiêu cho một electron trong một cú va?
:::

::: figure fig:rys-problem-sixteen {fig=p10-05-problem-sixteen-centimetres width=1}
Hai lớp nước bằng nhau trong một chùm 662 keV, dùng cho @exr:rys-sixteen-centimetres. Trong hai ô, bao nhiêu photon đã mất?
:::

::: exercise exr:rys-sixteen-centimetres {level=1 kind=computation}
**Mười sáu xentimét.** Một nghìn photon 662 keV gặp hai lớp nước, mỗi lớp 8,1 cm (@fig:rys-problem-sixteen).

- *(a)* Bao nhiêu photon ló ra sau lớp thứ hai mà không gặp biến cố nào?
- *(b)* Bao nhiêu photon gặp biến cố trong lớp thứ nhất, và bao nhiêu trong lớp thứ hai?
- *(c)* Hãy làm lại với @eq:rys-attenuation, với $\mu = 0{,}0858$ trên mỗi xentimét và 16 cm.
- *(d)* Bao nhiêu nước thì chỉ cho một photon trong một trăm đi qua?
:::

::: figure fig:rys-problem-layers {fig=p10-05-problem-four-layers width=1}
Bốn chùm tia và bốn lớp chắn, dùng cho @exr:rys-four-layers. Lớp giảm nửa ghi bên dưới mỗi hình.
:::

::: exercise exr:rys-four-layers {level=1 kind=context views=true}
**Bốn lớp chắn.** Hãy nhìn @fig:rys-problem-layers.

- *(a)* Hãy đếm số lớp giảm nửa trong mỗi trường hợp. Xếp bốn lớp chắn theo thứ tự, từ lớp cho qua nhiều nhất đến lớp cho qua ít nhất. Đừng tính luỹ thừa nào.
- *(b)* Bây giờ hãy tính bốn phần còn lại.
- *(c)* Lớp nào có khối lượng lớn nhất trên mỗi xentimét vuông? Nó có phải cũng là lớp tốt nhất không?
- *(d)* Giả sử cả bốn chùm đều có 140,5 keV. Khi ấy thứ tự thế nào?
:::

::: exercise exr:rys-half-to-two {level=1 kind=computation}
**Xa gấp bốn lần.** Cách một nguồn nhỏ nửa mét, một máy đếm chỉ 665 số đếm mỗi phút. Không có nguồn thì nó chỉ 25.

- *(a)* Ở 2,0 m thì nó chỉ bao nhiêu?
- *(b)* Có người quên nền và chia 665 cho 16. Sai bao nhiêu?
- *(c)* Ở khoảng cách nào thì nguồn mang đến đúng bằng nền?
- *(d)* Theo định luật bình phương, ở khoảng cách 1 cm nguồn sẽ mang đến 1,6 triệu số đếm mỗi phút. Hãy nêu hai lí do để không tin con số này.
:::

## Hai ý cùng một lúc

::: figure fig:rys-problem-counts {fig=p10-05-problem-six-counts width=1}
Sáu số đếm tự nghĩ ra sau lớp nước, trên một thang chia theo bậc mười, dùng cho @exr:rys-six-counts. Các thanh sai số là căn bậc hai của số đếm, và chúng hầu như không ló ra khỏi các vòng tròn.
:::

::: exercise exr:rys-six-counts {level=2 kind=data}
**Lớp giảm nửa từ sáu số đếm.** Một chùm hẹp đi qua nước, và nền đã được trừ. Các số đếm là tự nghĩ ra (@fig:rys-problem-counts).

| Nước, cm | 0 | 3 | 6 | 9 | 12 | 15 |
| :-- | ---: | ---: | ---: | ---: | ---: | ---: |
| Số đếm | 3988 | 3097 | 2250 | 1707 | 1311 | 955 |

- *(a)* Hãy tính lớp giảm nửa từ mỗi cặp số đứng cạnh nhau. Năm giá trị ấy cách nhau bao xa?
- *(b)* Hãy tính nó chỉ từ số đếm đầu và số đếm cuối, kèm một độ không chắc.
- *(c)* Hãy đặt thước kẻ qua cả sáu điểm. Bạn được bao nhiêu?
- *(d)* Đó là photon nào trong Bảng E? Bạn loại trừ được những photon nào?
:::

::: exercise exr:rys-technetium-electron {level=2 kind=computation}
**Một phần nhỏ.** Hãy dùng @law:rys-compton-edge.

- *(a)* Từ một photon 140,5 keV, một electron lấy được nhiều nhất bao nhiêu trong một cú va lấy một phần?
- *(b)* Đó là phần nào của photon? Hãy so với photon 661,7 keV.
- *(c)* Vì sao phần ấy nhỏ đến thế với một photon yếu? Hãy nghĩ đến một quả bóng gặp một quả nặng hơn nó nhiều.
- *(d)* Hãy chứng tỏ rằng một photon bị hất thẳng trở lại không bao giờ giữ được quá 256 keV, dù lúc đầu nó có nhiều đến đâu.
:::

::: exercise exr:rys-silent-counter {level=2 kind=context}
**Một máy đếm sau lớp thuỷ tinh.** Một máy đếm dành cho tia beta và gamma có thành thuỷ tinh với 30 mg trên mỗi xentimét vuông. Nó treo trong một tầng hầm có một ít radon-222 (rađon).

- *(a)* Hãy viết phương trình phân rã của radon-222 kèm một hạt alpha.
- *(b)* Trong nước, hạt alpha này đi qua được 4,3 mg/cm². Máy đếm có thấy được nó không?
- *(c)* Hạt alpha mạnh nhất của cả chuỗi có 7,69 MeV và đi qua được 73 µm nước. Điều này có làm thay đổi câu trả lời của bạn không?
- *(d)* Vậy mà trong tầng hầm máy đếm vẫn chỉ cao hơn ngoài vườn một chút. Nó thấy ai? Hãy dùng Chương 3.
- *(e)* "Máy đếm im lặng, vậy là không có gì." Hãy sửa câu này.
:::

::: figure fig:rys-problem-crystal {fig=p10-05-problem-four-photons width=1}
Bốn photon 662 keV trong một tinh thể, dùng cho @exr:rys-four-photons. Các con số là phần mà các electron nhận được, tính bằng keV. Các góc được vẽ thoải hơn góc thật.
:::

::: exercise exr:rys-four-photons {level=2 kind=context views=true}
**Bốn nét ghi.** Bốn photon 662 keV đi vào cùng một tinh thể (@fig:rys-problem-crystal).

- *(a)* Với mỗi photon, máy đếm ghi một nét ở năng lượng nào?
- *(b)* Nét nào nằm trong khoảng trống giữa mép và đỉnh? Vì sao quy tắc của mép không cấm nó?
- *(c)* Trong bốn photon, có hai photon nào chỉ phân biệt được nhờ đường đi mà không nhờ nét ghi không?
- *(d)* Tinh thể được làm rộng gấp đôi. Nét của photon nào trong bốn photon có thể dời chỗ, và dời đến đâu?
:::

::: exercise exr:rys-ten-half-layers {level=2 kind=derivation}
**Mười lớp giảm nửa.**

- *(a)* Không dùng máy tính, hãy chứng tỏ rằng mười lớp giảm nửa cho qua ít hơn một phần nghìn một chút.
- *(b)* Cần bao nhiêu lớp giảm nửa để còn một phần mười? Đó là *lớp giảm mười*.
- *(c)* Lớp ấy dày bao nhiêu trong chì với 662 keV?
- *(d)* Hãy chứng tỏ rằng hai lớp bằng hai vật liệu khác nhau, lớp này sau lớp kia, cho qua cùng một phần dù xếp theo thứ tự nào. Với những tia nào trong chương này thì đổi thứ tự là khác nhau, và vì sao cách chứng minh của bạn thất bại ở đó?
:::

::: exercise exr:rys-apron {level=2 kind=context}
**Một câu trung thực cho tấm tạp dề.** *"Tạp dề chì chặn mọi bức xạ."* Hãy lấy một lớp chì 0,50 mm.

- *(a)* Phần nào của một chùm hẹp đi qua ở 50 keV, ở 140,5 keV và ở 662 keV? Ở 50 keV, $\mu/\rho$ là 8,04 cm²/g.
- *(b)* Với năng lượng nào trong số này thì câu trên gần đúng?
- *(c)* Hãy viết một câu đúng dài chừng ấy.
- *(d)* Sau đó tấm tạp dề có phóng xạ không?
:::

## Mỗi bài một buổi tối

::: figure fig:rys-problem-water {fig=p10-05-problem-two-energies width=1}
Phần còn lại của một chùm hẹp sau lớp nước, ở hai năng lượng, dùng cho @exr:rys-lead-in-water. Thang đứng chia theo bậc mười.
:::

::: exercise exr:rys-lead-in-water {level=3 kind=data}
**Kể về chì bằng nước.** Bao nhiêu nước làm được như một lớp chì? Hãy dùng @fig:rys-problem-water và Bảng E.

- *(a)* 1,0 cm chì cho 29 phần trăm đi qua ở 662 keV. Hãy đọc từ đồ thị xem bao nhiêu nước làm được như thế, và kiểm tra lại bằng phép tính.
- *(b)* 1,0 mm chì cho 6,8 phần trăm đi qua ở 140,5 keV. Ở đây là bao nhiêu nước?
- *(c)* Bao nhiêu nước tương đương với 1,0 cm chì ở 140,5 keV? Vì sao bạn không tìm thấy điểm nào cho nó trên đồ thị?
- *(d)* Hãy so các *khối lượng* trên một xentimét vuông ở (a) và (c). Chì tiết kiệm cái gì, mét hay kilôgam?
- *(e)* Hãy làm lại ở 1461 keV. Ở đây các khối lượng có gì lạ, và vì sao?
:::

::: exercise exr:rys-broad {level=3 kind=context views=true}
**Nhiều hơn công thức.** Hãy nhìn phía bên phải của @fig:rys-narrow. Một mô hình đã cho các con số này với một chùm rộng 662 keV đi vào một tấm nước rộng, tính cho mỗi 100 photon đi vào:

| Nước, số lớp giảm nửa | 0,5 | 1 | 2 | 3 | 4 |
| :-- | ---: | ---: | ---: | ---: | ---: |
| ló ra còn nguyên | 71 | 50 | 25 | 12,6 | 6,5 |
| ló ra sau khi tán xạ | 20 | 31 | 39 | 35 | 26 |
| năng lượng trung bình của photon tán xạ, keV | 433 | 396 | 345 | 310 | 289 |

- *(a)* Với mỗi lớp, hãy tính công thức cho kết quả thấp hơn bao nhiêu lần.
- *(b)* Vì sao hệ số này tăng theo bề dày?
- *(c)* Vì sao số photon tán xạ lúc đầu tăng rồi sau đó giảm?
- *(d)* Hãy tính hệ số ấy cho *năng lượng* ló ra. Nó lớn hơn hay nhỏ hơn hệ số cho số photon?
- *(e)* Với photon 50 keV trong chì thì hệ số sẽ lớn hơn hay nhỏ hơn?
:::

::: figure fig:rys-problem-body {fig=p10-05-problem-own-photons width=1}
Một người coi như một hình trụ nước, dùng cho @exr:rys-own-photons. Các photon xuất phát từ khắp nơi bên trong.
:::

::: exercise exr:rys-own-photons {level=3 kind=estimation}
**Bạn toả sáng.** Trong một người nặng 70 kg, mỗi giây có chừng 4400 hạt nhân kali-40 phân rã (@sec:dec-you). Trong 10,7 phần trăm số phân rã, một photon 1461 keV rời hạt nhân.

- *(a)* Mỗi giây có bao nhiêu photon như thế sinh ra?
- *(b)* Hãy coi người ấy là một hình trụ nước (@fig:rys-problem-body). Ước lượng phần thoát ra ngoài mà không gặp biến cố nào.
- *(c)* Mỗi giây có bao nhiêu photon rời khỏi bạn?
- *(d)* Có người ngồi xuống cách bạn một mét. Phía quay về bạn có 0,6 m². Mỗi giây có bao nhiêu photon của bạn đến được người ấy?
- *(e)* Đó có phải là một lí do để ngồi xa nhau hơn không? Hãy so với những gì chính người kia tự tạo ra.
:::

::: exercise exr:rys-long-line {level=3 kind=derivation}
**Một nguồn như sợi chỉ.** Một sợi chỉ dài và thẳng phát ra $\lambda$ photon trên mỗi mét trong mỗi giây, đều ra mọi phía.

- *(a)* Bằng một hình vẽ các mặt trụ, hãy tìm xem số photon đi qua mỗi mét vuông thay đổi theo khoảng cách $r$ thế nào.
- *(b)* Hãy cộng các mẩu nhỏ của sợi chỉ lại nhờ @law:rys-inverse-square. Chứng tỏ rằng một quả cầu nhỏ ở khoảng cách $r$ hứng $\lambda/(4r)$ photon trên mỗi mét vuông tiết diện của nó.
- *(c)* Sợi chỉ chỉ dài 2,0 m. Số ấy giảm mấy lần khi đi từ 10 ra 20 cm, và mấy lần khi đi từ 4 ra 8 m, cả hai đều đối diện điểm giữa sợi chỉ? Hãy dùng $I \propto \frac{2}{r}\arctan\frac{L}{2r}$.
- *(d)* Trước một bức tường lớn phát tia ở khắp mặt thì quy tắc là gì?
:::

::: exercise exr:rys-air-above {level=3 kind=estimation}
**Mái nhà bằng không khí.** Các photon 1 MeV đến từ trên trời và gặp lớp không khí phía trên một thành phố.

- *(a)* Phía trên mỗi xentimét vuông có bao nhiêu gam không khí? Hãy lấy áp suất của không khí, $1{,}013\times10^5$ Pa.
- *(b)* Một lớp nước có cùng khối lượng thì dày bao nhiêu, và một lớp chì thì dày bao nhiêu?
- *(c)* Với không khí, $\mu/\rho = 0{,}0636$ cm²/g ở 1 MeV [@hubbell2004]. Phần nào xuống tới nơi mà không gặp biến cố nào?
- *(d)* Trên một ngọn núi cao 5500 m, một nửa không khí nằm bên dưới bạn. Ở đó phần ấy là bao nhiêu?
- *(e)* Vậy mà bức ảnh của @fig:rys-lab-photo chụp trên một ngọn núi lại đầy các vết. Làm sao có thể như thế?
:::
