---
title: Quang hợp
source: content/B2-metabolism-and-bioenergetics/12-photosynthesis/index.md
source_hash: 9483b0c5
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:psn-opening {fig=b2-12-opening-tree-on-a-balance width=1}
Một tấn gỗ khô ở một bên. Ở bên kia là những thứ đã làm ra nó. Gần như tất cả lấy từ không khí, và một phần đã quay lại đó. Tính cho gỗ viết là CH₂O.
:::

Một cái cây đổ trong rừng, và sáu người không nhấc nổi thân cây. Nó nặng vài tấn. Bây giờ hãy nhìn cái hố nơi bộ rễ từng nằm. Ở đó đâu có thiếu mất vài tấn.

Bốn trăm năm trước, Jan Baptista van Helmont muốn biết thật chính xác điều này. Ông trồng một cây liễu nhỏ vào chậu có 200 pound đất khô. Sau năm năm, cây nặng thêm 164 pound, còn đất nhẹ đi hai ounce [@vanhelmont1662]. (Cả câu chuyện có ở @sec:scp-willow.) Vậy cái cây không đến từ đất. Ông đưa ra câu trả lời duy nhất còn lại với ông: gỗ là nước.

Ông đã cân gần như mọi thứ. Có một thứ ông không cân, vì ông không biết là nó có thể quan trọng. Đó là không khí quanh những chiếc lá (@fig:psn-opening).

Và cũng trong chiếc lá ấy có câu đố thứ hai. Lá nhả ra oxygen. Hơi thở nào của bạn cũng có một ít oxygen ấy. Lá lấy vào CO₂, và nó lấy vào H₂O. Cả hai đều có nguyên tử oxygen. Chất nào trong hai chất cho ta O₂ để thở? Trước khi đọc tiếp, hãy chọn một. Cả hai đều là lời đoán hay, và một trong hai thì sai.

::: figure fig:psn-three-views {fig=b2-12-three-views-leaf width=1}
Một chiếc lá, ba cách nhìn: màu xanh trong nắng, một chồng bọng nhỏ bên trong một tế bào của lá, và đường đi của một electron trên cái thang thế. Hình vẽ, không theo tỉ lệ.
:::

Trong mười chương, bạn đã tháo đường ra từng mảnh. Bạn cho các electron của nó đi xuống một cái thang, từ NADH đến oxygen, và cú rơi trả tiền cho ATP. Chương này khép vòng lại. Nó nâng các electron trở lên, từ nước đến một chất mang, và nó dựng đường từ CO₂. Đi lên thì tốn năng lượng. Ánh sáng trả.

Bạn sẽ gặp lại bạn cũ trong áo mới: một chuỗi chất mang, một bức tường, H⁺ ở một phía của tường, một bánh xe có răng, và ba nguyên tử carbon với một phosphate. Gần như mọi thứ trong chiếc lá đều là thứ bạn đã biết. Mới thì chỉ có hai: một sắc tố nâng được một electron, và một enzyme bắt được CO₂.

Quy tắc của cả tập vẫn đi cùng chúng ta. **Hãy giữ bốn cuốn sổ: nguyên tử carbon, electron, proton và năng lượng Gibbs.** Hai cuốn thì bạn khép trong ánh sáng, và hai cuốn thì bạn khép mà không cần đến nó.

Một lời về an toàn. Mọi việc ở đây diễn ra trên giấy. Bài thực hành cần kéo và những dải giấy. Chúng tôi không nêu tên chất nào làm chiếc lá ngừng việc, và cái cụm tách nước được cho xem như một cấu trúc, không phải như một thứ để làm ra. Các quy tắc cho mọi bài thực hành có ở @sec:b2-rules.

## Mục tiêu

Học xong chương này, bạn có thể:

- tính năng lượng của một mol photon từ bước sóng;
- vẽ đường đi của các electron trên cái thang, theo hình chữ Z;
- đếm số photon, H⁺, ATP và NADPH cho một O₂;
- đọc được dạng của các chớp sáng, thứ cho thấy bốn bước trước mỗi O₂;
- đi theo mười lăm nguyên tử carbon qua một vòng của chu trình Calvin;
- nói được vì sao enzyme bắt CO₂ lại nhầm, và vài loài cây làm gì với chuyện ấy.

## Bạn đã sẵn sàng chưa?

1. Một cặp electron đi từ NADH đến O₂. Nó đi lên hay đi xuống trên cái thang, và ai nhận năng lượng? (Chương 4.)
2. H⁺ trở về qua một bánh xe nằm trong tường. Cái vành có tám răng, và trọn một vòng quay làm ra ba ATP. Như vậy một ATP cần bao nhiêu H⁺? (Chương 11.)
3. NADH và NADPH khác nhau ở đâu? (Chương 4.)
4. Photon nào có nhiều năng lượng hơn, photon của ánh sáng đỏ hay của ánh sáng xanh lam? (@law:lin-photon.)

Lời đáp: đi xuống, và tế bào nhận năng lượng ấy dưới dạng sức đẩy của H⁺ qua một bức tường; 8/3, tức là 2,7; một nhóm phosphate ở xa đầu làm việc, nhờ đó tế bào dùng được một chất để đốt và chất kia để xây; xanh lam, vì sóng của nó ngắn hơn.

::: remark rem:psn-photon (Bạn cần biết gì về photon)
Ánh sáng đến thành từng gói. Một gói có năng lượng $E = hc/\lambda$, và chỉ bước sóng là đáng kể. *Nhiều* ánh sáng hơn nghĩa là nhiều gói hơn, không phải gói lớn hơn. Một photon do một phân tử nhận, nhận trọn hoặc không nhận gì. Nếu bạn muốn thấy điều này từ đâu ra, hãy đọc @sec:lin-one-straight-line.
:::

## Dự đoán

Để làm ra một phân tử O₂, chiếc lá cần bao nhiêu photon: một, bốn, hay tám?

Hãy viết ra một con số và một lí do. Phép đếm có ở @sec:psn-books-of-light.
