---
title: Đường hấp phụ ẩm
source: content/E3-food-chemistry/01-water/04-the-sorption-curve.md
source_hash: 3c791cd1
translator: agent:vi-2026-12
reviewed_by: ""
---

## Bánh quy tắm trong không khí {#sec:jam-biscuit}

Một gói bánh quy mở nằm trên bàn suốt hai ngày mưa. Nhìn thì bánh vẫn thế. Nhưng bẻ thì không gãy nữa, chúng cong đi. Chẳng ai đổ nước lên bánh cả.

Nước đến từ không khí. Hãy nhớ hoạt độ nước là gì: sự cân bằng với không khí bên trên. Bánh quy khô có hoạt độ thấp. Không khí ẩm trong bếp có độ ẩm tương đối 70 phần trăm, nên ứng với hoạt độ 0,70. Hai bên không cân bằng. Nước đi vào bánh cho đến khi hoạt độ của bánh cũng là 0,70.

Như thế là bao nhiêu gam? Đây là một câu hỏi mới. Hoạt độ nói khi nào nước ngừng đi vào, chứ không nói đã có bao nhiêu nước vào. Với si-rô thì bạn tính được. Bánh quy lại là chất rắn, có tinh bột, protein, đường và những lỗ nhỏ, và không ai đếm được phân tử của nó bằng một công thức. Phải đo thôi. Người ta đặt các mẩu bánh vào những hộp có không khí với độ ẩm đã biết, đợi cho đến khi chúng không đổi nữa, rồi cân.

::: definition def:jam-sorption-isotherm (Đường đẳng nhiệt hấp phụ ẩm) {lean="none: một định nghĩa"}
**Đường đẳng nhiệt hấp phụ ẩm** của một thực phẩm là đường cong cho biết nó giữ bao nhiêu nước ở mỗi hoạt độ nước, tại một nhiệt độ. Ta viết $w$ cho số gam nước trên 100 g *chất khô*.
:::

*Đẳng nhiệt* nghĩa là "cùng một nhiệt độ". Đường cong dịch đi khi nhiệt độ đổi, nên đường nào cũng có nhiệt độ ghi bên cạnh. Để cho gọn, ta cũng gọi nó là *đường hấp phụ ẩm*. *Sự hấp phụ* thì bạn đã gặp với đất ở Tập E2 (@sec:mvl-grain): các phân tử bám lên một chất rắn hoặc đi vào trong nó. Và hãy cẩn thận với $w$. Bảng thành phần thực phẩm cho số gam nước trong 100 g *thực phẩm*. Ở đây là số gam nước ứng với 100 g thực phẩm *không kể* nước của nó. Với đồ khô, hai con số gần như nhau. Với dưa chuột, chúng là 95 và 2000.

::: figure fig:jam-damp-biscuit {fig=e3-01-damp-biscuit width=1}
Đường hấp phụ ẩm của một loại bánh quy, tính từ @eq:jam-gab với những hằng số được chọn sẵn. Trong căn bếp có độ ẩm đi từ 40 lên 70 phần trăm, bánh hút thêm 5,2 g nước cho mỗi 100 g chất khô. Vạch độ giòn là giá trị đã công bố cho ngũ cốc ăn sáng [@wikipediawateractivity2026].
:::

Với 5 g nước trên 100 g thì không ai thấy giọt nào, vậy mà bánh hết giòn (@fig:jam-damp-biscuit). Mục 1.6 nói vì sao chút nước ấy lại làm được nhiều đến thế.

## Ba đoạn của một đường cong {#sec:jam-three-pieces}

Phần lớn thực phẩm cho đường cong cùng một kiểu. Đường cong dốc, rồi thoải hơn, rồi lại dốc. Mỗi đoạn có câu chuyện riêng (@fig:jam-pieces).

::: figure fig:jam-pieces {fig=e3-01-three-pieces width=1}
Ba đoạn của đường cong ứng với điều gì. Trong thực phẩm thật, ba đoạn chuyển dần sang nhau, và các ranh giới ở 0,25 và 0,7 chỉ là ước chừng. Đường cong là mô hình của @fig:jam-damp-biscuit.
:::

*Lớp thứ nhất.* Tinh bột và protein có những chỗ giữ nước tốt, trước hết là các nhóm OH. Những phân tử đầu tiên gặp chỗ còn trống, và ở lại đó. Vì vậy đường cong lên ngay từ đầu.

*Thêm nhiều lớp.* Chỗ tốt đã có chủ. Các phân tử đến sau ngồi lên những phân tử nước khác, và ở đó chúng được giữ không hơn gì trong nước lỏng. Đường cong thoải ra.

*Nước trong các lỗ nhỏ.* Ở hoạt độ cao, nước bắt đầu lấp đầy những khe hẹp, còn đường và muối bắt đầu tan. Lúc này hoạt độ chỉ nhích một chút là đã thêm nhiều gam.

Ba đoạn ấy là một hình ảnh giúp ta suy nghĩ, không phải ranh giới giữa ba loại nước. Cùng một phân tử có thể giây này bám trên thành, giây sau nằm trong khe.

## Một phương trình, ba hằng số {#sec:jam-gab}

Trong Tập P8, bạn sẽ gặp một phương trình cho các lớp khí trên chất rắn, của Brunauer, Emmett và Teller. Với thực phẩm, người ta dùng một dạng của nó có thêm một hằng số. Dạng này mang tên ba người đã lần lượt tìm ra nó.

::: law law:jam-gab (Phương trình Guggenheim, Anderson và de Boer) {lean="none: một mô hình với các hằng số được khớp"}
Ở một nhiệt độ, thực phẩm có hoạt độ nước $a_\mathrm{w}$ giữ
$$ w = \frac{w_0\,C_\mathrm{G}\,K_\mathrm{G}\,a_\mathrm{w}}{(1 - K_\mathrm{G}\,a_\mathrm{w})(1 - K_\mathrm{G}\,a_\mathrm{w} + C_\mathrm{G}\,K_\mathrm{G}\,a_\mathrm{w})} $$ {#eq:jam-gab}
gam nước trên 100 g chất khô. Ở đây $w_0$ là lượng nước của lớp thứ nhất khi đã đầy, $C_\mathrm{G}$ cho biết lớp thứ nhất giữ nước tốt hơn các lớp sau bao nhiêu, và $K_\mathrm{G}$ so các lớp sau với nước lỏng.
:::

Trông nó nặng nề, nhưng ba hình nhỏ làm cho nó nhẹ đi (@fig:jam-constants). Hằng số $w_0$ kéo cả đường cong lên cao. $C_\mathrm{G}$ lớn cho chỗ gập sớm ở đầu, còn $C_\mathrm{G}$ nhỏ thì chỗ gập ấy mất. Và $K_\mathrm{G}$ quyết định đoạn cuối: càng gần 1, đường cong càng dốc.

::: figure fig:jam-constants {fig=e3-01-three-constants width=1 interactive=isotherm-three-sliders}
Mỗi hằng số làm gì. Đường đứt nét có $w_0 = 7$, $C_\mathrm{G} = 15$ và $K_\mathrm{G} = 0{,}75$ ở cả ba hình. Đường liền có một trong ba hằng số bị thay đổi. Trục đứng: nước tính bằng g trên 100 g chất khô. Mô hình.
:::

::: example ex:jam-biscuit (Một chiếc bánh quy đi từ sa mạc vào phòng tắm)
Lấy $w_0 = 7$ g trên 100 g, $C_\mathrm{G} = 15$ và $K_\mathrm{G} = 0{,}75$. Bánh giữ bao nhiêu nước ở các hoạt độ 0,1; 0,2; 0,4; 0,6; 0,8 và 0,9?

Đoán trước đã: lớp thứ nhất đầy khi có 7 g. Chỗ ấy hẳn nằm đâu đó ở khoảng giữa.

Phép tính cho 0,6: $K_\mathrm{G}\,a_\mathrm{w} = 0{,}45$. Tử số là $7 \times 15 \times 0{,}45 = 47{,}25$. Mẫu số là $0{,}55 \times (0{,}55 + 6{,}75) = 4{,}015$. Thương là 11,8. Làm như vậy, bạn được

| $a_\mathrm{w}$ | 0,1 | 0,2 | 0,4 | 0,6 | 0,8 | 0,9 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| $w$, g trên 100 g | 4,2 | 6,0 | 8,7 | 11,8 | 16,8 | 20,9 |

*Điều này có nghĩa là:* lớp thứ nhất đã "đầy" từ gần 0,28. Từ căn phòng khô nhất đến căn phòng ẩm nhất, bánh hút thêm 17 g trên 100 g. Đây là các giá trị của mô hình. Các hằng số được chọn sao cho đường cong giống đường của nhiều thực phẩm giàu tinh bột, chứ không ai cân chiếc bánh này.
:::

## Hai đường cong đo được {#sec:jam-two-curves}

Thực phẩm thật khác nhau rất nhiều. Qua nhiều năm, một nhóm nghiên cứu ở Nhật Bản đã làm khô nhiều thứ, đặt chúng vào không khí có độ ẩm đã biết ở 25 °C, rồi khớp @eq:jam-gab với từng kết quả. Kashiwakura và các đồng tác giả có các hằng số trong một bảng [@kashiwakura2024]. @fig:jam-two-curves được tính từ hai dòng của bảng ấy.

::: figure fig:jam-two-curves {fig=e3-01-two-curves width=1}
Hai thứ bột khô ở 25 °C: maltodextrin, tức là tinh bột cắt thành những mẩu ngắn, và phần tan được của xoài sấy, chủ yếu là đường. Các đường cong tính từ những hằng số đã công bố [@kashiwakura2024]. Các con số ở 0,5 là số gam trên 100 g chất khô.
:::

Ở hoạt độ 0,5, maltodextrin giữ 7,7 g còn xoài giữ 17,6 g. Các phân tử đường nhỏ của trái cây hút nhiều hơn gấp đôi. Chúng đông hơn, chuyển động dễ hơn, và ở hoạt độ cao hơn thì chúng tan trong chính phần nước bắt được. Vì thế bột trái cây vón cục ngay trong căn bếp mà bột mì vẫn chảy rời. Người đóng gói khéo biết dùng điều này. Bọc xoài thật kín, còn bột mì thì để trong giấy cũng được.

Các hằng số có một chỗ lạ. Lớp thứ nhất của xoài có 16,1 g, của maltodextrin có 4,3 g. Nếu tin vào hình ảnh các lớp, xoài phải có số chỗ trên thành nhiều gấp bốn. Nhưng bột đường không có những bức thành đứng đợi nước. Các phân tử của nó để nước vào nằm xen giữa. Phương trình khớp tốt, mà câu chuyện về các lớp thì ở đây không đúng. Chuyện này xảy ra thường xuyên. Khớp tốt không chứng tỏ hình ảnh đằng sau là đúng.

## Bản đồ của những thay đổi {#sec:jam-map}

Một thực phẩm có thể hỏng mà không cần vi sinh vật nào. Chất béo bị ôi, sữa bột ngả nâu. Những thay đổi ấy không cần sự sống, nhưng nước cũng có tiếng nói. @fig:jam-map vẽ chúng trên cùng một thang.

::: figure fig:jam-map {fig=e3-01-stability-map width=1}
Hoạt độ nước điều khiển bốn thay đổi ra sao. Mỗi đường cong có thang riêng, và chỉ hình dạng là đáng kể. Chỗ thấp của đường chất béo theo [@lavelli2022]. Đường của sự hoá nâu chỉ có hình dạng phỏng chừng, và chúng tôi không tìm được số đo mở nào cho nó. Hình vẽ cho ý tưởng.
:::

Đường của chất béo có một điều bất ngờ. Bạn sẽ nghĩ: càng khô càng tốt. Với chất béo trong thực phẩm sấy khô thì không phải vậy. Nó giữ được lâu nhất ở hoạt độ khoảng 0,2 đến 0,4, gần lúc lớp thứ nhất đầy [@lavelli2022]. Khô hơn nữa thì nó lại ôi nhanh hơn. Một lí do mà người ta nêu ra là lớp nước mỏng phủ lên các ion kim loại, vốn giúp oxygen (oxi) hoạt động nếu không bị phủ. Chương 7 trở lại chuyện này với một gói khoai tây chiên lát, và Chương 5 trở lại với sự hoá nâu.

::: check chk:jam-curve
Hãy dùng @fig:jam-damp-biscuit.

1. Bánh giữ bao nhiêu nước trong không khí có độ ẩm 40 phần trăm, và bao nhiêu ở 80 phần trăm?
2. Một chiếc bánh giữ 6 g nước trên 100 g chất khô. Nó cân bằng với không khí có độ ẩm bao nhiêu?
3. Bạn đậy chiếc bánh của câu 2 vào hộp cùng một lát bánh mì mới. Mỗi thứ sẽ ra sao?
:::
