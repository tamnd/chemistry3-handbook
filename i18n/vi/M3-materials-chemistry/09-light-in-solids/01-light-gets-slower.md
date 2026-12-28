---
title: Ánh sáng đi chậm lại
source: content/M3-materials-chemistry/09-light-in-solids/01-light-gets-slower.md
source_hash: ed55b215
translator: agent:vi-2026-12
reviewed_by: ""
---
Một tấm kính hầu như không lấy gì của ánh sáng. Vậy mà trên đường đi vẫn có chuyện xảy ra. Ánh sáng ra muộn hơn một chút so với khi không có tấm kính, và một phần của nó quay lại. Cả hai có chung một nguyên nhân, và một con số nói được cả hai.

## Những electron ngả theo {#sec:lum-lean}

Ánh sáng là một điện trường dao động lên xuống, khoảng $5 \times 10^{14}$ lần trong một giây. Khi đi qua một nguyên tử, nó kéo các electron sang phía này rồi sang phía kia. Các electron ngả theo ánh sáng. Chúng không rời nguyên tử của mình, và trong một chất rắn trong suốt, chúng không giữ lại chút năng lượng nào.

Nhưng một điện tích dao động thì tự phát ra một sóng. Vậy mỗi nguyên tử trên đường đi phát ra một sóng nhỏ có cùng nhịp, chậm hơn một chút so với sóng đã lay nó. Hãy cộng tất cả các sóng nhỏ ấy với ánh sáng đi vào. Tổng lại là một sóng có cùng nhịp, và các đỉnh của nó tiến lên chậm hơn (@fig:lum-lean).

::: figure fig:lum-lean {fig=m3-09-electrons-lean-with-light width=1}
Một sóng đi qua một phiến. Trong phiến, các electron ngả lên ngả xuống theo ánh sáng. Ở đó các đỉnh sóng đứng gần nhau hơn, và ở phía sau phiến, sóng bị muộn. Không đúng tỉ lệ: giữa hai đỉnh sóng thật có hơn một nghìn nguyên tử.
:::

::: definition def:lum-refractive-index (Chiết suất) {concept=refractive-index lean="none: một định nghĩa bằng một tỉ số, không có gì để chứng minh"}
**Chiết suất** $n$ của một chất rắn cho biết các đỉnh sóng ánh sáng đi trong nó chậm hơn trong khoảng không bao nhiêu lần:

$$n = \frac{c}{v} = \frac{\lambda_\text{khoảng không}}{\lambda_\text{chất rắn}}$$ {#eq:lum-index}

Chiết suất không có đơn vị, và nó ứng với một bước sóng nhất định.
:::

Nhịp dao động không đổi ở mặt chất rắn, vì các electron dao động đúng như ánh sáng bảo chúng. Vậy *bước sóng* phải co lại. Ánh sáng vàng 589 nm có bước sóng 387 nm trong kính cửa sổ và 244 nm trong kim cương.

| Chất rắn hoặc chất lỏng | $n$ ở 589 nm |
| --- | ---: |
| nước đá | 1,310 |
| nước | 1,333 |
| magnesium fluoride | 1,378 |
| thuỷ tinh silica, tức là thuỷ tinh của SiO₂ tinh khiết | 1,458 |
| kính cửa sổ | 1,523 |
| muối ăn | 1,544 |
| sapphire, Al₂O₃ | 1,768 |
| zinc oxide | 2,003 |
| kim cương | 2,417 |
| titanium dioxide, dạng rutile | 2,613 |

Các giá trị lấy từ một bộ sưu tập mở gồm những chiết suất đo được [@polyanskiy2024]. Với những tinh thể có hai giá trị, chúng tôi ghi giá trị thường. Không khí làm ánh sáng chậm lại ít đến mức chúng ta lấy chiết suất của nó bằng 1.

Có hai điều làm chiết suất lớn. Thứ nhất, trong mỗi khoảng không gian phải có *nhiều* electron. Thứ hai, chúng phải *dễ ngả*. Electron bị giữ chặt thì ngả ít. Trong một fluoride đúng là như thế, và chính sự giữ chặt ấy cho nó một vùng cấm rộng. Zinc oxide giữ các electron lỏng hơn. Vùng cấm 3,35 eV của nó chỉ nằm ngay trên ánh sáng nhìn thấy [@strehlow1973], và chiết suất của nó lớn. Kim cương có cả vùng cấm rộng lẫn chiết suất lớn, vì các nguyên tử của nó nằm rất sát nhau.

## Một mặt hắt lại bao nhiêu {#sec:lum-one-face}

Buổi tối, khi đèn trong phòng đang sáng, hãy đến bên cửa sổ. Bạn thấy mình trong kính. Tấm kính không phải là gương, nhưng mỗi mặt của nó hắt lại một phần nhỏ ánh sáng.

Vì sao lại ở mặt kính? Ở trong kính, các sóng nhỏ của những lớp kề nhau triệt tiêu nhau theo hướng ngược lại. Ở mặt kính, lớp cuối cùng không có bạn, nên sóng của nó quay về. Bậc chiết suất càng lớn thì càng nhiều ánh sáng trở lại. Khi ánh sáng chiếu thẳng vào mặt nằm giữa hai chất trong suốt, phần ấy là

$$R = \left(\frac{n_1 - n_2}{n_1 + n_2}\right)^2$$ {#eq:lum-face}

Chúng ta nêu công thức này mà không chứng minh. Phần còn lại, $1 - R$, đi vào trong. Quy tắc này tính theo *hiệu* của hai chiết suất. Nó không hỏi mỗi chiết suất lớn bao nhiêu. Một mặt nằm giữa hai chất rắn có cùng chiết suất thì không hắt lại gì, và không ai thấy được nó.

::: figure fig:lum-one-face {fig=m3-09-one-face-throws-back width=1}
Phần ánh sáng chiếu thẳng mà một mặt tiếp xúc với không khí hắt lại. Đường cong là @eq:lum-face. Các điểm nằm ở chiết suất đo được của tám chất rắn và của nước [@polyanskiy2024].
:::

::: example ex:lum-one-face (Nước, kính, kim cương, silicon)
*Khi ánh sáng từ không khí đến, một mặt hắt lại bao nhiêu?*

*Nước.* Hiệu là $1{,}333 - 1 = 0{,}333$ và tổng là 2,333. Tỉ số là 0,143, và bình phương của nó là 0,020. Vậy 2,0 phần trăm trở lại.

*Kính cửa sổ.* $0{,}523/2{,}523 = 0{,}207$, và bình phương là 0,043. Đó là 4,3 phần trăm.

*Kim cương.* $1{,}417/3{,}417 = 0{,}415$, và bình phương là 0,172. Vậy 17 phần trăm trở lại, gấp bốn lần kính. Đây là một phần đáng kể trong vẻ lấp lánh của nó.

*Silicon.* Với ánh sáng vàng, chiết suất của nó khoảng 3,97 [@polyanskiy2024]. Bình phương của $2{,}97/4{,}97$ là 0,36. Hơn một phần ba trở lại, vì thế một tấm silicon trần trông như kim loại. Pin mặt trời không làm được việc khi mất nhiều như vậy, nên nó được phủ một lớp mỏng ở trên (@exr:lum-no-reflection).

*Nhìn lại.* Hãy cho ánh sáng đi ngược lại, từ kính ra không khí. Hiệu đổi dấu, và phép bình phương bỏ qua dấu ấy. Đi ra cũng mất 4,3 phần trăm như đi vào.
:::

Tấm kính có hai mặt. Mỗi mặt hắt lại 4,3 phần trăm, và một chút trong số đó chạy qua chạy lại trong kính. Tính hết cả thì 92 phần trăm ánh sáng đi qua, còn 8 phần trăm thì không. Kính cửa sổ tốt nhất thế giới cũng không cho hết ánh sáng qua, chừng nào các mặt của nó còn để trần.

## Xanh lam chậm hơn đỏ {#sec:lum-blue-slower}

Chiết suất ứng với một bước sóng. Nó thay đổi bao nhiêu theo màu? Năm 1965, Ian Malitson đo thuỷ tinh silica rất cẩn thận, từ vùng tử ngoại đến sâu trong vùng hồng ngoại. Ông gom các kết quả vào một công thức có sáu hằng số [@malitson1965]. @fig:lum-prism được vẽ từ công thức ấy.

::: figure fig:lum-prism {fig=m3-09-prism-and-colours width=1}
Bên trái: chiết suất của thuỷ tinh silica theo bước sóng, tính từ sáu hằng số của Malitson [@malitson1965]. Bên phải: một lăng kính bằng kính cửa sổ có góc 60° ở đỉnh. Nó bẻ ánh sáng tím nhiều hơn ánh sáng đỏ. Độ chênh được vẽ lớn hơn mức thật.
:::

Trong ánh sáng tím, ở 436 nm, chiết suất là 1,467. Trong ánh sáng đỏ, ở 656 nm, nó là 1,456. Chênh nhau chưa đến một phần trăm, mà đã đủ cho một dải cầu vồng. Lí do lại là vùng cấm. Photon của ánh sáng xanh lam mang nhiều năng lượng hơn, nên nó đứng gần hơn với cái bậc đủ để đưa một electron lên. Ánh sáng càng gần bậc ấy thì các electron càng ngả nhiều.

Muốn thấy các màu, ta cần một quy tắc về hướng.

::: law law:lum-refraction (Định luật khúc xạ) {lean="none: một định luật về các hướng đo được, nêu ở đây mà không chứng minh"}
Ánh sáng đi từ một chất rắn có chiết suất $n_1$ sang một chất rắn có chiết suất $n_2$. Các góc $\theta_1$ và $\theta_2$ được tính từ đường vuông góc với mặt. Khi đó

$$n_1 \sin\theta_1 = n_2 \sin\theta_2$$ {#eq:lum-refraction}
:::

Hãy nghĩ đến một hàng người nắm tay nhau đi, và đi chéo vào một bãi cát lún. Một đầu hàng đến cát trước và chậm lại, thế là cả hàng đổi hướng. Trong chất rắn chậm hơn, ánh sáng đi gần đường vuông góc hơn. Ánh sáng từ không khí đến với góc 45° thì đi trong kính cửa sổ với góc 27,7°, vì $\sin 45°/1{,}523 = 0{,}464$.

Lăng kính bẻ ánh sáng hai lần về cùng một phía. Với góc 60° ở đỉnh, lăng kính bằng kính cửa sổ bẻ ánh sáng tím 436 nm đi 40,1° và ánh sáng đỏ 656 nm đi 39,0°. Chênh nhau khoảng một độ. Trên bức tường cách đó 2 m, hai đầu của dải cầu vồng cách nhau gần 4 cm.

::: check chk:lum-which-stone
::: figure fig:lum-check-stone {fig=m3-09-check-which-stone width=1}
Ba viên đá trong suốt và phần ánh sáng mà một mặt của mỗi viên hắt lại.
:::

1. Viên nào có chiết suất lớn nhất? Làm sao thấy được điều đó mà không cần tính?
2. Một trong ba viên là muối ăn, một viên là sapphire, một viên là kim cương. Viên nào là chất nào?
3. Bạn đặt cả ba viên vào dầu ăn có chiết suất 1,47. Viên nào khó thấy nhất?
4. Một người bạn nói: "Kim cương hắt lại nhiều ánh sáng hơn vì nó cứng hơn." Bạn trả lời thế nào?
:::
