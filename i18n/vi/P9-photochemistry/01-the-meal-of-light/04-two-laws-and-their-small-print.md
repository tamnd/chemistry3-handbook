---
title: Hai định luật và hàng chữ nhỏ
source: content/P9-photochemistry/01-the-meal-of-light/04-two-laws-and-their-small-print.md
source_hash: 3067ccb6
translator: agent:vi-2026-12
reviewed_by: ""
---

Không phải có một định luật cho việc này mà có hai. Cả hai đều ngắn, và cả hai nghe như chẳng nói gì. Rồi bạn đọc đến hàng chữ nhỏ, và chúng trở nên thú vị. *Mỗi định luật cấm điều gì?*

## Chỉ những gì được nhận {#sec:mea-only-what-is-taken}

Định luật thứ nhất có từ năm 1817, khi Theodor Grotthuss viết nó ra, và từ năm 1842, khi John William Draper tự mình tìm ra nó một lần nữa [@wikipediaphotoelectrochemical2026].

::: law law:mea-only-absorbed-light (Chỉ ánh sáng bị hấp thụ mới có tác dụng) {evidence=xp:mea-one-colour-at-a-time lean="none: một định luật thực nghiệm"}
Ánh sáng chỉ có thể khởi động một phản ứng trong một chất nếu chất ấy hấp thụ nó. (Định luật Grotthuss và Draper, định luật đầu trong hai **định luật quang hoá**.)
:::

Nó cấm điều gì? Nó cấm bạn đếm thứ ánh sáng chỉ đi ngang qua. Một photon đi xuyên qua cốc, hoặc bị thành cốc hắt trở lại, thì chưa làm gì cả, dù nó lớn đến đâu. Khi hỏi "việc này tốn bao nhiêu ánh sáng?", bạn phải hỏi về phần ánh sáng đã *ở lại*.

::: figure fig:mea-only-taken {fig=p9-01-only-what-is-taken width=1}
Ba chùm sáng mạnh như nhau và một cốc có chất màu vàng. Cốc nhận gần hết ánh sáng xanh lam và nhận một phần ánh sáng xanh lục, còn ánh sáng đỏ đi qua như thể ở đó không có gì. Chỉ phần ở lại mới có tác dụng. Các con số là tự nghĩ ra.
:::

Bạn đã biết cách đếm phần này. Một cốc có độ hấp thụ $A$ cho phần $10^{-A}$ đi qua (@def:sol-absorbance). Tất cả phần còn lại ở lại. Gọi $I_0$ là số photon đến trong mỗi giây cho mỗi lít, tính bằng mol, và $I_\mathrm{a}$ là số photon bị hấp thụ. Khi ấy

$$ I_\mathrm{a} = I_0\left(1 - 10^{-A}\right). $$ {#eq:mea-photons-absorbed}

Hãy thử xem. Ở $A = 0{,}05$, phần ở lại là 11 phần trăm, ở $A = 1$ là 90 phần trăm, và ở $A = 2$ là 99 phần trăm. Từ 2 lên 3, bạn được thêm chưa đến một phần trăm nữa. Vậy một dung dịch vàng nhạt bỏ phí phần lớn ánh sáng, còn một dung dịch đậm thì hầu như không bỏ phí gì. Nhưng trong dung dịch đậm, ánh sáng đã hết ngay ở lớp mỏng đầu tiên, và phía sau cốc nằm trong bóng tối.

Định luật này có một người họ hàng trong đời thường. Loại giấy ảnh cũ cho ảnh đen trắng nhận ánh sáng xanh lam và xanh lục mà bỏ lại ánh sáng đỏ. Vì thế người ta làm việc với nó dưới đèn đỏ hoặc đèn màu hổ phách [@wikipediasafelight2026]. Không phải tờ giấy ấy chống chọi được với ánh sáng đỏ. *Nó không nhận ánh sáng đỏ.*

## Một photon, một phân tử {#sec:mea-one-photon-one-molecule}

Định luật thứ hai trẻ hơn. Nó không thể ra đời trước photon. Johannes Stark và Albert Einstein tìm ra nó độc lập với nhau, trong khoảng từ 1908 đến 1913 [@wikipediaphotoelectrochemical2026].

::: law law:mea-one-photon-one-molecule (Một photon, một phân tử) {evidence=xp:lin-photoelectric lean="none: một định luật thực nghiệm"}
Mỗi photon bị hấp thụ kích thích một phân tử, không hơn. (Định luật Stark và Einstein, định luật thứ hai trong hai định luật quang hoá.)
:::

Còn định luật này cấm điều gì? Ở bước đầu tiên, một photon không thể chia cho hai phân tử. Và không ai để dành nó được: không có nửa photon nào nằm trong phân tử mà đợi nửa kia. Vậy bạn có thể đếm số *phân tử có ngôi sao* bằng cách đếm photon, từng hạt một, như đếm vé ở cửa.

::: figure fig:mea-one-one {fig=p9-01-one-photon-one-molecule width=1 interactive=one-photon-one-molecule}
Mười photon đã được nhận, và mười phân tử có ngôi sao. Bước sóng ngắn hơn làm mỗi ngôi sao giàu hơn. Nó không làm ra thêm ngôi sao nào. Hình chỉ là phác hoạ.
:::

Hãy xem hai thứ bạn thay đổi được trong dạng chuyển động của @fig:mea-one-one. Số photon cho *số lượng* ngôi sao. Màu cho *năng lượng* trong mỗi ngôi sao. Hai thứ ấy không trộn vào nhau. Khi ai đó nói "nhiều ánh sáng hơn", hãy hỏi ngay người ấy muốn nói thứ nào.

Bây giờ đến chỗ hay sai nhất với định luật này. Nó nói rằng mười photon làm ra mười phân tử *kích thích*. Nó không nói rằng mười phân tử *phản ứng*. Một phân tử kích thích còn những lối ra khác. Có khi chỉ một trong mười phân tử phản ứng, còn chín phân tử kia trả năng lượng ra thành ánh sáng hoặc hơi ấm. Phần làm được việc bạn đang đếm là hiệu suất lượng tử, và với trang báo vàng thì nó thấp hơn một rất nhiều (@exr:mea-one-letter). Chương 5 nói về cách đo nó.

## Hàng chữ nhỏ {#sec:mea-small-print}

Có khi nào một photon cho nhiều hơn một phân tử sản phẩm không? Theo định luật thứ hai thì có vẻ không thể. Vậy mà điều ấy vẫn xảy ra, và không có gì trong định luật bị phá vỡ, vì định luật chỉ nói về *bước đầu tiên*.

::: figure fig:mea-small-print {fig=p9-01-small-print width=1}
Bốn trường hợp ở rìa của định luật thứ hai. Trong mỗi trường hợp, bước đầu tiên vẫn là một photon cho một phân tử, trừ hàng cuối cùng.
:::

*Một phản ứng dây chuyền.* Bước đầu tiên có thể làm ra một hạt tự mình đi tiếp. Trường hợp nổi tiếng là hydrogen với chlorine, một hỗn hợp phát nổ dưới ánh sáng. Với mỗi photon xanh lam được nhận, có thể hình thành đến một triệu phân tử HCl [@wikipediaquantumyield2026]. Ánh sáng làm đứt một phân tử chlorine, đúng như bảng giá trong @fig:mea-price-list cho phép. Rồi hai nguyên tử chạy qua khối khí, và mỗi nguyên tử mở đầu một hàng dài những bước không cần ánh sáng. P4 đếm những hàng như thế bằng độ dài dây chuyền (@def:whl-chain-length).

::: figure fig:mea-million {fig=p9-01-a-million-from-one width=1}
Số phân tử sản phẩm cho mỗi photon bị hấp thụ, trên một thang mà mỗi bậc là một hệ số mười. Giá trị của hydrogen và chlorine là con số trên lấy từ [@wikipediaquantumyield2026]. Ở mỗi hàng, định luật cho phép nhiều nhất một phân tử *kích thích*. Với chiếc lá, đó là một O₂ cho ít nhất tám photon (@sec:psn-price).
:::

Vậy ánh sáng không phải là thức ăn cho phản ứng này. Nó là que diêm. Toàn bộ năng lượng của một triệu phân tử ấy đi ra từ các liên kết. *Khi một hiệu suất lớn hơn một, hãy tìm một phản ứng dây chuyền.*

*Một photon làm một phân tử vỡ thành hai.* Khi ấy bạn thấy hai mảnh cho mỗi photon. Ở đây cũng không có gì sai: đó vốn là một phân tử.

*Hai photon trong một phân tử.* Dưới ánh nắng hay ánh đèn, một phân tử đã nhận một photon thì mất năng lượng từ rất lâu trước khi photon thứ hai đến. Trong chùm của một laser mạnh thì khác. Các photon đến sát nhau tới mức một phân tử có thể nhận hai photon, lần lượt hoặc cùng một lúc. Khi ấy định luật thứ hai, ở dạng đơn giản, không còn đúng. Đó là một định luật cho ánh sáng bình thường, và chữ "bình thường" có thể nói bằng con số. Bạn làm việc ấy trong @exr:mea-two-in-one.

*Một photon mất đi.* Đây là trường hợp thường gặp nhất. Phân tử nhận photon, có ngôi sao của mình, rồi trở về như chưa có chuyện gì. Định luật vẫn đúng, và bạn không có sản phẩm nào.

Hãy đọc lại định luật với tất cả những điều này trong đầu. Đó là một định luật về việc *khởi động*. Những gì xảy ra sau lúc khởi động là hoá học, và phần ấy chiếm hết phần còn lại của tập này.

::: check chk:mea-which-law
1. Trong @fig:mea-check-laws có bốn câu. Câu nào phá định luật thứ nhất, câu nào phá định luật thứ hai, và câu nào không phá định luật nào?
2. Một dung dịch có $A = 0{,}30$ ở bước sóng của ngọn đèn. Phần nào của các photon có thể có tác dụng?
3. Một trăm photon được nhận, và ba phân tử sản phẩm hình thành. Có bao nhiêu phân tử đã bị kích thích? Điều này có phá định luật nào không?
4. Một phản ứng cho 2000 phân tử sản phẩm với mỗi photon. Bạn nghi điều gì?
5. Vì sao năm 1842 Draper không thể tìm ra định luật thứ hai?

::: figure fig:mea-check-laws {fig=p9-01-check-which-law width=1}
Bốn câu cho phần tự kiểm tra.
:::
:::

Nếu photon là những tấm vé thì phải có người đếm vé. *Trong ánh sáng của một ngọn đèn có bao nhiêu photon?*
