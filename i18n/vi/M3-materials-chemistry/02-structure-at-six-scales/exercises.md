---
title: Bài tập
source: content/M3-materials-chemistry/02-structure-at-six-scales/exercises.md
source_hash: a5628166
translator: agent:vi-2026-12
reviewed_by: ""
---
Một sao là bước đầu tiên. Hai sao cần hai ý, hoặc cần dữ liệu. Ba sao có thể mất cả buổi tối, và mỗi bài ba sao có một gợi ý ở phần lời giải. Hãy coi các hạt là hình lập phương, trừ khi bài nói khác. Mọi con số không ghi nguồn đều do chúng tôi nghĩ ra.

## Những bước đầu tiên

::: exercise exr:spo-grains-in-a-coin {level=1 kind=estimation}
Một đồng xu rộng 20 mm và dày 1,6 mm. Các hạt của nó rộng 20 µm.

- *(a)* Nó có bao nhiêu hạt? Trước hết hãy đoán luỹ thừa của mười.
- *(b)* Giữa hai mặt của nó có bao nhiêu hạt xếp chồng lên nhau?
- *(c)* Diện tích của mọi biên giới lớn bao nhiêu? Hãy so với hai mặt của đồng xu.
:::

::: exercise exr:spo-a-dry-and-a-wet-brick {level=1 kind=computation}
Một viên gạch có các cạnh 24,0 cm; 11,5 cm và 7,1 cm. Khi khô nó nặng 3,20 kg, và sau khi ngâm lâu nó nặng 3,59 kg. Nếu không có lỗ rỗng, chất rắn của nó có 2,60 g/cm³.

- *(a)* Độ xốp của nó là bao nhiêu?
- *(b)* Lỗ hở chiếm bao nhiêu phần thể tích, và lỗ kín chiếm bao nhiêu?
- *(c)* Viên gạch nằm ngoài trời vào mùa đông lạnh. Khi thành băng, nước cần thêm 9 phần trăm chỗ. Những lỗ nào có thể làm hỏng viên gạch, và khi nào thì chúng không làm hỏng?
:::

::: exercise exr:spo-ten-lengths {level=1 kind=context views=true}
Mười thứ: cạnh ô mạng của sắt, bề dày của một tờ giấy, một cái thìa, một hạt trong thép, một hạt muối ăn, bước sóng của ánh sáng đỏ, một biên giới giữa hai hạt, một móng tay, một phiến cementite trong pearlite, một phân tử đường.

- *(a)* Hãy xếp chúng theo thứ tự từ lớn đến nhỏ mà không nhìn @fig:spo-ladder.
- *(b)* Vẽ một đường chia theo luỹ thừa của mười từ 10 cm đến 0,1 nm rồi đánh dấu chúng. Bây giờ mới được nhìn.
- *(c)* Những thứ nào trong mười thứ thuộc về cấu trúc tế vi?
- *(d)* Trên đường của bạn, khoảng trống rộng nhất nằm giữa hai hàng xóm nào?
:::

::: exercise exr:spo-atoms-along-a-grain {level=1 kind=computation}
Một hạt sắt là hình lập phương cạnh 20 µm. Cạnh của ô mạng là 286,6 pm, và hai nguyên tử thuộc về ô mạng.

- *(a)* Có bao nhiêu ô mạng nằm dọc theo một cạnh của hạt?
- *(b)* Hạt có bao nhiêu nguyên tử?
- *(c)* Nó nặng bao nhiêu? Một nguyên tử nặng $\qty{9.27e-23}{g}$.
- *(d)* Nếu hạt ấy nằm một mình trên giấy trắng, bạn có nhìn thấy nó không?
:::

## Đi xa hơn một chút

::: exercise exr:spo-half-the-width {level=2 kind=derivation}
Lấy một khối thép hình lập phương cạnh $L$, gồm những hình lập phương nhỏ cạnh $d$.

- *(a)* Hãy chứng tỏ rằng các biên giới có diện tích $3L^3/d$, khi $L$ lớn hơn $d$ rất nhiều.
- *(b)* Tưởng tượng cắt mỗi hạt thành tám hình lập phương bằng nhau. Số hạt, diện tích biên giới và số mầm thay đổi bao nhiêu lần?
- *(c)* Ở câu (a), những biên giới ở mặt ngoài của khối đã bị đếm sai. Sai số này lớn bao nhiêu với $L = \qty{1}{cm}$ và $d = \qty{50}{\micro m}$?
- *(d)* Mỗi mét vuông biên giới tốn 1 J, một con số do chúng tôi chọn. Có bao nhiêu năng lượng nằm trong các biên giới của 5 cm³, khi hạt rộng 50 µm và khi hạt rộng 50 nm? Khi bị làm nóng, chất rắn nào trong hai chất rắn có nhiều lí do để thay đổi hơn?
:::

::: exercise exr:spo-three-counts-of-a-steel {level=2 kind=data views=true}
Ba người đặt một lưới 100 điểm lên @fig:spo-pearlite, mỗi người một chỗ. Họ đếm các điểm nằm trên những vùng có sọc, và được 71; 80 và 70. Chương trình của chúng tôi đã làm ba lần đếm này.

- *(a)* Tính trung bình và nói xem nó chắc đến mức nào. Dùng độ xê dịch của ba số và @eq:spo-count-error.
- *(b)* Hãy tự thử với 25 điểm. Bạn cách trung bình bao xa, và được phép cách bao xa?
- *(c)* Những vùng có sọc là pearlite: cứ một gam cementite, $\ce{Fe3C}$, có bảy gam sắt. Những vùng nhẵn hầu như không chứa carbon. Thép này có bao nhiêu phần trăm carbon theo khối lượng? Coi các khối lượng riêng là bằng nhau.
- *(d)* Nêu hai lí do khiến con số này có thể sai, dù mỗi lần đếm đều đúng.
:::

::: exercise exr:spo-sponge-brick-filter {level=2 kind=context}
Bốn vật có việc phải làm: (1) miếng bọt biển lau bàn, (2) viên gạch cho tường ngoài của một ngôi nhà, (3) cái lọc giữ cát lại khi nước chảy qua, (4) cái chén uống trà của bạn.

- *(a)* Với mỗi vật, hãy nói xem nó có cần lỗ rỗng không, loại nào, và lớn khoảng bao nhiêu. So với một hạt cát 0,2 mm.
- *(b)* Vật nào trong bốn vật hỏng việc nếu lỗ rỗng của nó đổi từ hở sang kín, và vật nào hỏng việc nếu đổi ngược lại?
- *(c)* Một cửa hàng quảng cáo viên gạch: "Có tới 40 phần trăm lỗ rỗng!" Hãy viết ra hai câu hỏi cho cửa hàng.
- *(d)* Cho miếng bọt biển những lỗ rỗng của cái lọc. Nó làm việc gì kém đi?
:::

::: exercise exr:spo-two-tiles {level=2 kind=derivation views=true}
@fig:spo-problem-two-tiles cho thấy mặt cắt của hai viên gạch. Cả hai có cùng độ xốp. Ở P, lỗ rỗng ít và rộng, ở Q thì nhiều và hẹp, và mỗi lỗ là một ống thẳng xuyên qua viên gạch.

- *Điều bạn thấy:* viên nào cho nước đi qua nhanh hơn? Hãy nêu một lí do trước khi tính.
- *Con số:* các ống của P rộng 0,40 mm, các ống của Q rộng 0,10 mm. Ứng với mỗi ống của P, Q có bao nhiêu ống?
- *Hạt:* phần nước chạm vào thành ống không chuyển động. Ở viên nào có nhiều nước nằm gần thành ống hơn, và nhiều hơn mấy lần?
- *Kí hiệu:* lượng nước mà một ống cho đi qua tỉ lệ với luỹ thừa bậc bốn của bề rộng ống. Hãy chứng tỏ rằng khi độ xốp bằng nhau, dòng chảy qua viên gạch tỉ lệ với bình phương của bề rộng ống, và tính tỉ số giữa P và Q.
- *Công việc:* hai viên gạch phải giữ lại những hạt cát 0,2 mm. Bạn lấy viên nào, và phải trả giá gì?
:::

::: figure fig:spo-problem-two-tiles {fig=m3-02-problem-two-tiles width=1}
Hai viên gạch nhìn từ trên xuống. Màu trắng là chỗ trống. Phần trắng có cùng diện tích ở cả hai viên.
:::

::: exercise exr:spo-size-from-a-line {level=2 kind=data}
Trên bức ảnh của một kim loại, có người vẽ năm đường thẳng, mỗi đường 500 µm. Chúng cắt 11; 14; 9; 12 và 13 biên giới.

- *(a)* Độ dài cắt trung bình là bao nhiêu?
- *(b)* Trong một milimét khối có bao nhiêu milimét vuông biên giới?
- *(c)* Nếu các hạt là hình lập phương thì chúng rộng bao nhiêu, và trong một milimét khối có bao nhiêu hạt?
- *(d)* Cả năm đường đều chạy từ trái sang phải. Kim loại này đã được cán, và các hạt của nó dài theo hướng ấy. Các câu trả lời từ (a) đến (c) sai ở chỗ nào, và nên đặt các đường ra sao?
:::

::: exercise exr:spo-pure-crystal {level=2 kind=context}
*Kiểm tra một câu.* Một cửa hàng trên mạng bán bình nước với lời giới thiệu: "Làm bằng thép tinh thể tinh khiết. Cấu trúc nguyên tử hoàn hảo, không khe hở, không biên giới, giữ đồ uống của bạn lạnh suốt 24 giờ."

- *(a)* Chữ "tinh thể" đúng ở chỗ nào?
- *(b)* Một cái bình có 40 cm³ thép với hạt 30 µm thì có bao nhiêu hạt? Còn "không biên giới" thì sao?
- *(c)* Giả sử cái bình là một tinh thể duy nhất. Đồ uống có giữ lạnh được lâu hơn không? Phần nào của loại bình này lo việc ấy?
- *(d)* Hãy viết lại câu ấy, sao cho nó đúng mà vẫn bán được bình.
:::

## Cho một buổi tối dài

::: exercise exr:spo-where-the-rule-fails {level=3 kind=derivation}
Quy tắc $x \approx 3\delta/d$ đến từ hình lập phương.

- *(a)* Hãy tự tìm lại @eq:spo-border-exact mà không nhìn, rồi tìm số hạng tiếp theo sau $3\delta/d$.
- *(b)* Từ bề rộng $d$ nào trở lên thì dạng ngắn lớn hơn giá trị chính xác chưa đến một phần mười, với $\delta = \qty{0.6}{nm}$?
- *(c)* Làm lại điều đó cho những hạt là quả bóng có bề rộng $d$, mỗi quả có lớp vỏ dày $\delta/2$. Bạn nhận ra điều gì?
- *(d)* Hạt thật không phải hình lập phương mà cũng không phải quả bóng. Gọi $S$ là diện tích biên giới trong mỗi đơn vị thể tích. Hãy giải thích vì sao $x\approx S\delta$ đúng với mọi hình dạng của hạt, rồi thử lại với các hình lập phương.
:::

::: exercise exr:spo-one-atom-in-ten {level=3 kind=computation views=true}
Từ cỡ hạt nào thì cứ mười nguyên tử có một nằm ở biên giới? Lấy $\delta = \qty{0.6}{nm}$.

- *Kí hiệu và con số:* giải @eq:spo-border-exact để tìm $d$. So với dạng ngắn.
- *Hạt:* dọc theo cạnh của một hạt như thế có bao nhiêu nguyên tử, và cả hạt có bao nhiêu nguyên tử? Sắt có 85 nguyên tử trong mỗi nanomét khối.
- *Đường cong:* tìm điểm ấy trên @fig:spo-share-at-the-border.
- *Điều bạn thấy:* có người cho bạn xem hai tấm sắt sáng bóng, một tấm có hạt 50 µm và một tấm có hạt cỡ này. Cả hai cùng màu. Giữa chúng, thứ nào khác nhau trong các thứ sau: khối lượng, sự nóng chảy của cả tấm, lực làm nó lõm, đường đi của một nguyên tử lạ qua nó?
- Ở một chỗ nóng, các hạt có giữ được cỡ nhỏ như thế không? Hãy dùng điều bạn biết về cái giá của biên giới.
:::

::: exercise exr:spo-a-ball-is-cut {level=3 kind=derivation views=true}
Một quả bóng bán kính $R$ bị một mặt phẳng cắt ở khoảng cách $h$ tính từ tâm. Khi mặt phẳng đã trúng quả bóng, mọi khoảng cách từ 0 đến $R$ có xác suất như nhau.

- *(a)* Hãy chứng tỏ rằng hình tròn có bán kính $r = \sqrt{R^2-h^2}$, và vẽ $r/R$ theo $h/R$.
- *(b)* Tìm trung bình của $r$ như một diện tích dưới đường cong của bạn. Bạn không cần tích phân: hãy nhìn hình dạng của đường cong.
- *(c)* Bao nhiêu phần các hình tròn lớn hơn $0{,}9R$, và bao nhiêu phần nhỏ hơn $0{,}5R$?
- *(d)* Trên một mặt cắt, hình tròn lớn nhất trong năm mươi hình có bán kính 12 µm. Bạn nói gì về các quả bóng, nếu chúng đều cùng một cỡ? Và nói gì, nếu bạn không biết điều đó?
- *(e)* Một chất rắn có quả bóng lớn và quả bóng nhỏ, trong mỗi milimét khối số lượng hai loại bằng nhau. Mặt phẳng trúng loại nào thường hơn? Vì sao điều đó làm cho số hình tròn là một cách đếm bóng rất dở?
:::

::: exercise exr:spo-points-for-one-percent {level=3 kind=estimation}
Một người mua muốn biết tỉ lệ của pha tối với sai số một phần trăm. Tỉ lệ ấy khoảng 30 phần trăm.

- *(a)* Cần bao nhiêu điểm ném ngẫu nhiên? Và với tỉ lệ nào thì cần nhiều điểm nhất?
- *(b)* Mỗi điểm mất hai giây. Bạn phải ngồi đó bao lâu?
- *(c)* Bức ảnh chỉ cho thấy 200 hạt, và mỗi hạt tối hay không là do ngẫu nhiên. Tỉ lệ của *cả miếng* chắc đến mức nào, dù bạn đo bức ảnh này một cách hoàn hảo?
- *(d)* Vậy dùng một giờ thế nào là tốt nhất: nhiều điểm trên một ảnh, hay ít điểm trên nhiều ảnh? Hãy lập một kế hoạch có con số.
- *(e)* Một chương trình đếm hết hàng triệu điểm của một bức ảnh rồi in ra "31,0417 phần trăm". Bạn tin những chữ số nào, và chương trình phải quyết định điều gì mà bạn đã quyết định bằng mắt?
:::

::: exercise exr:spo-too-dense {level=3 kind=data}
Một khối alumina đã được đo cẩn thận. Khối lượng riêng của nó là $4{,}06 \pm 0{,}01$ g/cm³. Alumina không có lỗ rỗng có 3,987 g/cm³.

- *(a)* Vì sao không thể nói đơn giản rằng khối này có ít lỗ rỗng hơn các khối khác?
- *(b)* Hãy đưa ra ba cách giải thích. Với mỗi cách, hãy nói bạn sẽ đo gì tiếp theo.
- *(c)* Trên một mặt cắt, người ta thấy hai pha, và 104 trong 1000 điểm nằm trên pha thứ hai. Pha này có 6,00 g/cm³, một con số do chúng tôi chọn. Nếu không có lỗ rỗng thì khối lượng riêng sẽ là bao nhiêu?
- *(d)* Vậy độ xốp là bao nhiêu? Nó chắc đến mức nào, nếu tính cả sai số của việc đếm?
- *(e)* Một khối khác của cùng cửa hàng có đúng 3,987 g/cm³. Một người bạn nói: "Vậy khối này tinh khiết và đặc." Bạn trả lời thế nào?
:::
