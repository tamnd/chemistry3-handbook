---
title: Ánh sáng trong một sợi chỉ
source: content/M3-materials-chemistry/09-light-in-solids/03-light-in-a-thread.md
source_hash: bd339997
translator: agent:vi-2026-12
reviewed_by: ""
---
Ngọn đèn đưa ánh sáng đi khắp các phía, và sau một trăm mét, mỗi chỗ chỉ còn nhận được rất ít. Một sợi thuỷ tinh làm tốt hơn. Nó nhận ánh sáng ở một đầu, giữ ánh sáng suốt một trăm kilômét, qua mọi chỗ uốn, rồi trả lại ở đầu kia. Để làm được việc này, có hai điều phải ổn: ánh sáng không được *thoát ra*, và không được *hao đi*.

## Tia sáng không ra được {#sec:lum-cannot-leave}

Hãy trở lại định luật khúc xạ @eq:lum-refraction và cho tia sáng đi theo chiều kia, từ thuỷ tinh ra không khí. Bây giờ nó bẻ *ra xa* đường vuông góc. Trong thuỷ tinh là 30° thì khi ra nó đi với góc 49,6°. Hãy nghiêng tia thêm. Tia ở bên ngoài hạ dần về phía mặt, và ở một góc nào đó, nó nằm rạp trên mặt. Nghiêng thêm nữa thì sao? Khi ấy sin ở bên ngoài phải lớn hơn 1, mà không có góc nào như thế. Tia không ra được. Toàn bộ tia quay lại vào thuỷ tinh.

::: definition def:lum-total-reflection (Phản xạ toàn phần) {concept=total-reflection lean="none: định nghĩa của một từ, không có gì để chứng minh"}
**Phản xạ toàn phần** xảy ra ở mặt đi từ một chất rắn có chiết suất lớn hơn $n_1$ sang một chất có chiết suất nhỏ hơn $n_2$. Tia nào có góc tính từ đường vuông góc lớn hơn *góc tới hạn* $\theta_\mathrm{c}$ thì hoàn toàn không đi qua:

$$\sin\theta_\mathrm{c} = \frac{n_2}{n_1}$$ {#eq:lum-critical}
:::

Không gương kim loại nào làm được tốt như thế. Mỗi lần hắt lại, kim loại giữ mất một chút ánh sáng. Ở đây không mất gì, miễn là cả hai phía trong suốt và mặt thì sạch và nhẵn.

::: figure fig:lum-ray {fig=m3-09-ray-that-cannot-leave width=1 interactive=tilt-the-ray}
Một tia trong thuỷ tinh gặp mặt giáp không khí ở ba góc: 25°, 41,0° và 60°. Ở góc thứ nhất, phần lớn tia đi ra. Ở góc thứ hai, nó nằm trên mặt. Ở góc thứ ba, toàn bộ tia ở lại.
:::

::: example ex:lum-angle (Thuỷ tinh trong không khí, thuỷ tinh trong thuỷ tinh)
*Từ góc nào trở đi thì ánh sáng ở lại trong kính cửa sổ? Còn trong lõi của một sợi quang, với 1,450 ở trong và 1,444 ở ngoài?*

*Kính cửa sổ trong không khí.* $\sin\theta_\mathrm{c} = 1/1{,}523 = 0{,}6565$, nên $\theta_\mathrm{c} = 41{,}0°$.

*Lõi và lớp vỏ.* $\sin\theta_\mathrm{c} = 1{,}444/1{,}450 = 0{,}9959$, nên $\theta_\mathrm{c} = 84{,}8°$.

*Nhìn lại.* Trong không khí, các tia thuộc một khoảng góc rộng ở lại bên trong. Trong sợi quang, chỉ những tia lệch khỏi trục không quá 5,2° mới ở lại. Như thế là ít, mà vẫn đủ, vì ta có thể cho ánh sáng đi vào dọc theo trục.
:::

Với kim cương trong không khí, góc tới hạn là 24,4°. Ánh sáng đã vào một viên kim cương được mài thì gặp các mặt với góc lớn hơn thế, hết lần này đến lần khác, rồi mới tìm được đường ra ở phía trên. Đây là phần thứ hai của vẻ lấp lánh.

## Lõi và lớp vỏ {#sec:lum-core}

Một sợi thuỷ tinh trần trong không khí cũng dùng được. Những sợi đầu tiên, mà các bác sĩ dùng để nhìn vào dạ dày, được làm như thế. Nhưng ở chỗ hai sợi chạm nhau, ánh sáng đi từ sợi này sang sợi kia, và các sợi thì mòn dần [@nobelphysics2009popular]. Phản xạ toàn phần cần một mặt *sạch*, mà mặt ngoài của một sợi chẳng bao giờ sạch được lâu. Bụi, chất béo và nước có chiết suất lớn hơn 1, và mỗi thứ mở ra một cánh cửa cho ánh sáng.

Lời giải là đặt cái mặt quan trọng ấy vào *bên trong*. Sợi có một cái lõi, và quanh lõi là một lớp vỏ, cả hai đều bằng thuỷ tinh, và chiết suất của lớp vỏ nhỏ hơn một chút. Ánh sáng quay lại ở mặt nằm giữa hai thứ, nơi không ngón tay nào chạm tới được (@fig:lum-core).

::: definition def:lum-fibre (Sợi quang) {concept=optical-fibre lean="none: định nghĩa của một vật, không có gì để chứng minh"}
**Sợi quang** là một sợi mảnh có lõi với chiết suất lớn hơn và lớp vỏ với chiết suất nhỏ hơn. Ánh sáng đi gần như dọc theo trục được giữ lại trong lõi nhờ phản xạ toàn phần. Trong nghề, lớp vỏ này gọi bằng tiếng Anh là *cladding*.
:::

::: figure fig:lum-core {fig=m3-09-core-and-coat width=1}
Một sợi quang cắt dọc theo trục, với lõi và lớp vỏ. Tia đi gần trục quay lại ở mặt bên trong. Tia quá dốc rời khỏi lõi và mất đi trong lớp vỏ. Các góc được vẽ lớn hơn mức thật rất nhiều.
:::

Bậc chiết suất ở đây nhỏ, chỉ nửa phần trăm. Người ta có được nó bằng cách gài vài nguyên tử lạ vào tấm lưới của lõi. Trong sợi quang tốt đầu tiên, đó là titanium, về sau là germanium [@nobelphysics2009background]. Một nguyên tử như thế nằm vào chỗ của một nguyên tử silicon, nên tấm lưới vẫn trong suốt.

Lõi dùng cho đường dài chỉ rộng vài bước sóng. Với chúng, hình ảnh một tia sáng nảy qua nảy lại chỉ là cây nạng để dựa tạm. Một sóng lấp đầy cả lõi và tiến lên như một khối. Quy tắc về chiết suất thì vẫn đúng.

*Một lời dặn trước khi bạn gặp một sợi thật.* Không bao giờ nhìn vào đầu một sợi quang, một đầu cắm hay một ổ cắm có thể đang được dùng. Ánh sáng của nó nằm trong vùng hồng ngoại. Bạn sẽ không thấy gì, mà nó vẫn có thể làm bỏng mắt. Cũng không chạm vào và không cắt những sợi thuỷ tinh trần, vì mảnh vụn của chúng đâm vào da và rất khó tìm.

## Hao bao nhiêu trên đường đi {#sec:lum-loss}

Bây giờ đến đòi hỏi thứ hai. Giả sử một kilômét cho 96 phần trăm đi qua. Kilômét tiếp theo cho 96 phần trăm *của phần còn lại* đi qua, và cứ thế. Trong mỗi kilômét, phần ánh sáng giảm theo cùng một tỉ lệ, giống như số nguyên tử trong một sự phân rã. Trong nghề, người ta đếm nó bằng lôgarit.

$$\text{phần còn lại} = 10^{-\beta L/10}$$ {#eq:lum-decibel}

Ở đây $L$ là chiều dài, còn $\beta$ là *độ hao* tính bằng đêxiben trên mỗi kilômét, dB/km. Mười đêxiben để lại một phần mười, hai mươi để lại một phần trăm, ba mươi để lại một phần nghìn. Ba đêxiben để lại một nửa. Đêxiben của các đoạn nối tiếp nhau thì *cộng* lại, nên các kĩ sư thích dùng nó.

::: example ex:lum-fibre (Một trăm kilômét)
*Một sợi quang hao 0,17 dB trong mỗi kilômét. Sau 100 km còn bao nhiêu ánh sáng đến nơi, và đến đâu thì mất một nửa?*

*Độ hao.* $0{,}17 \times 100 = 17$ dB.

*Phần còn lại.* $10^{-1{,}7} = 0{,}020$. Vậy 2,0 phần trăm đến nơi.

*Một nửa.* Ta cần $10^{-0{,}017 L} = 0{,}5$, tức là $0{,}017 L = 0{,}301$, và $L = 17{,}7$ km.

*So sánh.* Thuỷ tinh trước năm 1966 hao khoảng 1000 dB trong một kilômét [@nobelphysics2009background]. Ở đó, sau 3 m đã mất một nửa, và sau 20 m còn 1 phần trăm. Sau 100 km thì phần còn lại là $10^{-10\,000}$, và không ngọn đèn nào trên đời cứu nổi.

*Nhìn lại.* Độ hao 0,17 dB để lại 96 phần trăm sau một kilômét. Điều đó khớp với câu nói rằng một sợi quang hiện đại giữ được hơn 95 phần trăm [@nobelphysics2009background].
:::

Vậy câu trả lời cho phần dự đoán là *b*, khoảng 2 phần trăm. Nếu bạn chọn *a*, bạn đã nghĩ đến loại thuỷ tinh mà bạn quen. Nếu bạn chọn *c*, bạn gần đúng cho một phần năm quãng đường.

::: figure fig:lum-far {fig=m3-09-how-far-it-goes width=1}
Phần ánh sáng còn lại theo quãng đường, tính từ @eq:lum-decibel cho ba loại thuỷ tinh. Thang quãng đường đi theo luỹ thừa của mười.
:::

Hai phần trăm nghe thật ít ỏi. Không phải vậy. Máy thu làm việc tốt với 1 phần trăm, rồi một bộ khuếch đại làm ánh sáng mạnh trở lại và gửi nó đi tiếp. Tuyến cáp ánh sáng đầu tiên qua Đại Tây Dương được đặt năm 1988 và dài 6000 km [@nobelphysics2009popular]. Với 0,17 dB/km, một quãng như thế nếu đi một mạch sẽ hao 1020 dB. Trong tất cả các photon mà mặt trời phát ra trong một năm, sẽ không có photon nào đến nơi. Nếu cứ một trăm kilômét có một trạm thì lại dễ.

## Sự tinh khiết đã làm được gì {#sec:lum-purity}

Ai đã lấy mất ánh sáng trong thứ thuỷ tinh cũ? Năm 1966, Charles Kao và George Hockham ở London hỏi câu ấy. Nhiều người nghĩ rằng lỗi là ở những chỗ uốn và ở thành sợi gồ ghề. Hai ông tìm ra rằng thành sợi không phải là vấn đề. Chính *chất liệu* mới là vấn đề. Vài ion lạ, nhất là ion sắt, đã lấy ánh sáng. Thuỷ tinh không có chúng hẳn sẽ xuống được dưới 20 dB/km. Đó là giới hạn mà một đường dây điện thoại cần: 1 phần trăm sau một kilômét [@nobelphysics2009background].

Hãy nhìn vào cạnh của một tấm kính cửa sổ, và bạn thấy điều hai ông muốn nói. Nó màu lục. Tấm kính có vẻ trong, vì quãng đường xuyên qua nó là 4 mm. Dọc theo cạnh, ánh sáng đi qua nửa mét, và sắt trong thuỷ tinh có đủ thời gian để lấy mất màu đỏ.

Năm 1970, một nhóm ở một nhà máy thuỷ tinh tại Mỹ kéo được sợi quang đầu tiên bằng thuỷ tinh silica đạt tới đích ấy. Vài năm sau còn 4 dB/km, rồi chưa đến 1 [@nobelphysics2009background]. Sợi quang tốt nhất có lõi đặc hao 0,154 dB/km vào năm 1985 và 0,14 ngày nay [@petrovich2025]. @fig:lum-years cho thấy con số ấy giảm ra sao. Trong hai mươi năm, nó nhỏ đi sáu nghìn lần. Nhờ công việc này, Kao nhận một nửa giải Nobel Vật lí năm 2009.

::: figure fig:lum-years {fig=m3-09-loss-by-year width=1}
Độ hao của sợi thuỷ tinh qua các năm, trên thang luỹ thừa của mười [@nobelphysics2009background; @petrovich2025]. Vòng rỗng là cái đích của năm 1966. Điểm cuối cùng là một sợi có lõi rỗng. Nguồn không ghi năm chính xác cho điểm ở 4 dB/km.
:::

Rồi con số ấy dừng lại. Suốt bốn mươi năm, độ hao hầu như không giảm nữa. Thuỷ tinh bây giờ tinh khiết đến mức các ion lạ không còn đáng kể. Phần còn lại là của chính thuỷ tinh (@fig:lum-steals).

- *Ở phía sóng ngắn*, thuỷ tinh tán xạ ánh sáng. Tấm lưới của nó không có quy luật lặp lại, và khi đông cứng, nó giữ lại những chỗ nhỏ đặc hơn một chút và những chỗ khác lỏng hơn một chút. Chúng tán xạ như những lỗ rỗng tí hon. Độ hao này tỉ lệ với $1/\lambda^4$ (@law:cfl-short-waves-scatter-more). Vì nó, ánh sáng 850 nm hao gấp 11 lần ánh sáng 1550 nm.
- *Ở phía sóng dài*, chính tấm lưới giữ lấy ánh sáng. Silicon và oxygen dao động ngược chiều nhau, và ánh sáng hồng ngoại lay được chúng.
- *Ở giữa* là một vết nước còn sót. Các nhóm O và H trong tấm lưới giữ lấy ánh sáng ở những bước sóng nhất định.

::: figure fig:lum-steals {fig=m3-09-what-steals-light width=1}
Phác hoạ ba kẻ trộm trong thuỷ tinh silica. Hai đường cong ở hai bên cắt nhau gần 1,55 µm. Ở đó độ hao nhỏ nhất, và các đường dài làm việc ở đó.
:::

Vậy màu tốt nhất cho một sợi quang lại không phải là một màu. Đó là ánh sáng hồng ngoại 1,55 µm, trong thung lũng giữa hai ngọn đồi. Chỗ ấy không do kĩ sư nào chọn. Tấm lưới silicon và oxygen đã chọn.

Có lối nào ra khỏi thung lũng không? Hãy lấy thuỷ tinh ra khỏi đường đi của ánh sáng. Năm 2025, một nhóm đưa ra một sợi quang có lõi *rỗng*. Những thành thuỷ tinh mỏng giữ ánh sáng ở trong, và nó chạy qua khoảng trống ở chính giữa. Sợi này hao 0,091 dB/km, ít hơn mọi sợi đặc, và ánh sáng trong nó nhanh hơn 45 phần trăm [@petrovich2025]. Sau 100 km sẽ còn 12 phần trăm.

::: check chk:lum-sea
::: figure fig:lum-check-sea {fig=m3-09-check-through-the-sea width=1}
Phần ánh sáng còn lại sau một bộ khuếch đại, với hai sợi quang. Đường đứt nét đánh dấu 1 phần trăm.
:::

1. Máy thu của bộ khuếch đại tiếp theo cần 1 phần trăm. Với sợi A, các bộ khuếch đại được đặt cách nhau bao xa, và với sợi B thì bao xa? Đọc hai khoảng cách ấy trên hình.
2. Sợi A hao 0,17 dB/km. Kiểm tra khoảng cách thứ nhất của bạn bằng @eq:lum-decibel.
3. Hai đoạn sợi quang hao 3 dB và 7 dB. Bao nhiêu ánh sáng đi qua cả hai?
4. Một tia trong lõi đi với góc 80° so với đường vuông góc của thành. Góc tới hạn là 84,8°. Nó có ở lại không?
:::
