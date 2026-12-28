---
title: Trật tự không cần bước
source: content/F7-symmetry-and-group-theory-in-chemistry/13-crystals/05-order-without-a-step.md
source_hash: 0297ef5a
translator: agent:vi-2026-12
reviewed_by: ""
---

Bây giờ hai câu đứng đối đầu nhau. Một mạng không cho phép phép quay một phần năm hay một phần mười vòng: ta có một lập luận, và nó vững. Hợp kim của Shechtman cho thấy mười điểm sắc nét trong một vòng: ta có một phép đo, và nó cũng vững. Nếu cả hai đều không sai thì chính ta đã chen vào giữa chúng một điều không thuộc về đó. Điều gì vậy?

## Một hàng gồm dài và ngắn {#sec:wlp-long-short}

Hãy bắt đầu với một thứ đơn giản hơn hợp kim nhiều: một hàng các đoạn nằm trên một đường thẳng. Có đoạn dài, L, và có đoạn ngắn, S. Bắt đầu với một chữ L, và dùng đi dùng lại quy tắc này: *thay mỗi L bằng L S, và thay mỗi S bằng L.*

::: example ex:wlp-row-of-long-and-short (Một hàng có quy tắc mà không có bước)
| Dòng | Hàng | Số đoạn |
| ---- | ------------------------------------------ | ---- |
| 1 | L | 1 |
| 2 | LS | 2 |
| 3 | LSL | 3 |
| 4 | LSLLS | 5 |
| 5 | LSLLSLSL | 8 |
| 6 | LSLLSLSLLSLLS | 13 |
| 7 | LSLLSLSLLSLLSLSLLSLSL | 21 |

: Bảy dòng đầu tiên.

*Xem một dòng được làm ra thế nào.* Mỗi dòng là dòng ngay trước nó, nối tiếp bằng dòng trước đó nữa. Vì thế số đoạn cũng cộng theo cách ấy: 1; 2; 3; 5; 8; 13; 21.

*Đếm từng loại.* Dòng thứ bảy có 13 chữ L và 8 chữ S. Số L chia cho số S là 13/8 = 1,625. Ở dòng sau, nó là 21/13 = 1,615, rồi 34/21 = 1,619. Nó tiến gần mãi đến một con số. Số nào? Nếu một dòng có số L gấp $r$ lần số S thì dòng tiếp theo có số L gấp $1 + 1/r$ lần. Con số nào giữ nguyên được thì phải thoả $r = 1 + 1/r$. Từ đó có $r = \tfrac12(1 + \sqrt5) = 1{,}618$, tức là tỉ lệ vàng.

*Có bước không?* Giả sử hàng vô tận này lặp lại sau một khúc nào đó, chẳng hạn khúc có $p$ đoạn dài và $q$ đoạn ngắn. Khi ấy tỉ số trên một hàng dài là $p/q$, một phân số. Vậy ta hỏi: tỉ lệ vàng có thể là một phân số không? Cho $p/q$ là phân số ấy, viết với những số nguyên nhỏ nhất có thể. Từ $r = 1 + 1/r$ suy ra $r = 1/(r - 1) = q/(p - q)$. Đó vẫn là tỉ số ấy, viết với những số nguyên *nhỏ hơn*, và điều này không thể có. Vậy nó không phải là phân số, và hàng này không có bước.
:::

Bạn đã biết kiểu lập luận này: lấy cái nhỏ nhất, rồi tìm ra một cái nhỏ hơn. Ở mục thứ hai, nó loại phép quay một phần năm vòng. Ở đây, nó loại cái bước.

::: figure fig:wlp-long-short {fig=f7-13-long-and-short-row width=1}
Hàng dài ra qua từng dòng. Mỗi dòng bắt đầu bằng dòng ở trên nó, và không khúc nào cứ trở lại mãi theo một nhịp đều.
:::

Vậy mà hàng này không hề hỗn loạn. Bạn không bao giờ thấy hai chữ S cạnh nhau, và không bao giờ thấy ba chữ L. Ai biết quy tắc thì viết ra được đoạn thứ một triệu. Hàng này có trật tự. Cái nó không có là bước.

## Hai loại viên {#sec:wlp-two-tiles}

Trên mặt phẳng cũng có chuyện như thế. Vào giữa những năm 1970, Roger Penrose tìm ra những sàn chỉ làm từ hai loại viên, có thể lát ra vô tận nhưng không bao giờ có bước [@nobel2011chemistry]. Một cặp như thế là hai hình thoi có cạnh bằng nhau: một hình béo với các góc 72° và 108°, và một hình gầy với các góc 36° và 144° (@fig:wlp-two-tiles).

::: figure fig:wlp-two-tiles {fig=f7-13-two-tiles-no-step width=1}
Một sàn gồm hình thoi béo và hình thoi gầy, làm ra bằng một quy tắc cắt mỗi viên thành những viên nhỏ hơn. Mỗi loại viên chỉ đứng theo năm hướng.
:::

Hãy đếm số viên béo rồi chia cho số viên gầy. Trong hình của chúng tôi, với 1140 viên, ta được 1,59, và càng nhiều viên thì con số càng tiến đến 1,618. Lại là tỉ lệ vàng, và nó vẫn không phải là phân số. Vậy ở đây cũng không thể có bước.

Hãy chép sàn này lên một tấm phim trong, rồi trượt bản sao trên sàn (@fig:wlp-copy). Trên một bức tường gạch, bản sao khớp sau một bước, và khớp ở khắp nơi. Ở đây bạn trượt, rồi lại trượt. Bỗng nhiên một nửa số góc khớp, còn phần kia thì không. Đi tiếp, và bạn tìm được một chỗ tốt hơn, rồi xa hơn nữa lại một chỗ tốt hơn. Chúng tôi cho một chương trình tìm chỗ tốt nhất. Trong phạm vi 3,5 cạnh kể từ chỗ bắt đầu, cách trượt tốt nhất đưa 61 % số góc vào đúng góc. Trong phạm vi 5,5 cạnh là 75 %, 8,5 cạnh là 83 %, 13,5 cạnh là 88 %. Không bao giờ được 100 %.

::: figure fig:wlp-copy {fig=f7-13-copy-that-never-fits width=1 interactive=copy-that-never-fits}
Các góc của sàn, và một bản sao của chúng đã bị đẩy đi. Những vùng lớn thì khớp, và ở giữa có những hòn đảo mà không gì khớp.
:::

Vậy một sàn như thế *gần như* lặp lại, và giống đến mức nào tuỳ bạn muốn, miễn là bạn chịu đi đủ xa. Cái "gần như" ấy là thứ mà kính hiển vi của Shechtman đã thấy.

## Vì sao mười điểm sáng {#sec:wlp-ten-points}

Làm sao đứng ở ngoài mà biết bên trong có trật tự? Người ta cho sóng đi xuyên qua, sóng electron hoặc tia X, rồi xem chúng đi ra ở đâu. Mỗi nguyên tử gửi tiếp một phần nhỏ của sóng. Ở phần lớn các hướng, những phần ấy lệch nhịp và triệt tiêu nhau. Ở một vài hướng, chúng cùng nhịp, và bạn được một điểm sáng. (Tập A6 làm việc này cho đầy đủ. Ở đây máy tính cộng các sóng lại.)

Với một hàng có bước, ta nghĩ sẽ thấy những điểm sắc nét, và đồ thị thứ nhất trong @fig:wlp-points cho thấy chúng. Với một hàng lộn xộn thì chỉ có một điểm ở giữa, là phần ánh sáng đi thẳng qua. Ở đó, hàng nào cũng có mọi sóng cùng nhịp, nên nó không cho bạn biết gì. Hai bên nó chỉ có những gò thấp và rộng. Còn hàng L và S? Hãy nhìn đồ thị thứ ba. *Các điểm cũng sắc nét y như thế.* Chúng đứng ở những chỗ khác, và giữa hai điểm mạnh lúc nào cũng có những điểm yếu hơn. Nhưng chúng vẫn là điểm. Vậy điểm sắc nét không nói "có một bước". Nó nói "trật tự vươn đi xa".

::: figure fig:wlp-points {fig=f7-13-points-from-a-row width=1}
Độ mạnh của sóng theo từng hướng, cho ba hàng gồm 144 đoạn: hàng có bước, hàng với các đoạn trộn ngẫu nhiên, và hàng theo quy tắc L và S.
:::

Hãy làm như thế với các góc của sàn Penrose. Kết quả là hình đầu tiên của chương này (@fig:wlp-opening). Alan Mackay đã làm phép thử ấy từ trước bài báo của Shechtman, với những đĩa tròn thay cho nguyên tử, và đã thấy mười điểm sáng trên một vòng tròn [@nobel2011chemistry].

Nhưng vì sao lại *mười*, khi hình năm cạnh và góc 72° đều chỉ về số năm? Hãy nhìn một hướng và hướng ngược lại. Theo hướng ngược lại, sóng nào cũng mang dấu ngược lại, cho mọi nguyên tử cùng một lúc. Nếu chúng cùng nhịp ở hướng này thì cũng cùng nhịp ở hướng kia. Vậy độ mạnh bằng nhau, và điểm nào cũng có một người bạn ở phía bên kia điểm giữa. Một vòng năm trở thành một vòng mười.

## Câu còn thiếu {#sec:wlp-missing-sentence}

Hãy trở lại @sec:wlp-turned-step và đọc lần nữa lập luận chống lại số năm. Nó nói: "lấy một bước ngắn nhất". Lỗ hổng ở đây, mà đó không phải là lỗ hổng của lập luận. Đó là một điều kiện. *Nếu* có bước *thì* không có phép quay một phần năm vòng. Hợp kim có phép quay ấy. Vậy nó không có bước. Chỉ có thế. Nó không phạm luật nào.

Điều người ta đã tin là một câu khác: "Ở đâu có trật tự, ở đó có bước." Câu này chưa từng được ai chỉ ra. Chỉ là nó quen quá, đến mức không ai nói to lên.

::: misconception mis:wlp-never-five (Không bao giờ có số năm)
**Ý nghĩ ấy:** "Tinh thể không bao giờ cho phép phép quay một phần năm vòng, nên không chất rắn nào có nó được." **Sự thật:** Nửa đầu đúng với tinh thể *có mạng*. Nửa sau quên mất điều kiện. @sec:wlp-two-tiles có một hình mẫu với trật tự hoàn hảo mà không có bước, và các điểm của nó đứng thành vòng mười. Khi dùng một định luật, hãy nói cả chữ "nếu" cùng với chữ "thì" của nó. (Chúng tôi không biết nghiên cứu nào đếm chỗ nhầm này. Nhưng câu chuyện năm 1982 cho thấy các chuyên gia cũng đã nhầm như thế.)
:::

::: definition def:wlp-quasicrystal (Giả tinh thể) {lean="none: một định nghĩa"}
**Giả tinh thể** là một chất rắn có trật tự vươn xa như trong tinh thể, nên sóng cho những điểm sắc nét, nhưng không có một mạng các bước.
:::

Cái tên này đến từ Paul Steinhardt và Dov Levine, vào đêm Giáng sinh năm 1984, năm tuần sau bài báo của Shechtman và các đồng nghiệp. Không phải ai cũng vui. Linus Pauling, người có hai Giải Nobel, là một trong những người phê phán gay gắt nhất. Năm 1992, hiệp hội của các nhà nghiên cứu tinh thể sửa chính định nghĩa của mình. Trước đó, tinh thể là chất có một hình mẫu "sắp xếp đều đặn, lặp lại". Bây giờ, đó là bất kì chất rắn nào mà "hình nhiễu xạ" về cơ bản là "rời rạc" [@nobel2011chemistry]. Rời rạc nghĩa là gồm những điểm tách riêng nhau. Chữ "lặp lại" đã biến mất. Theo định nghĩa mới, giả tinh thể *là* một tinh thể, và trong chương này, khi nói đến loại cũ, ta phải nói "tinh thể có mạng".

Từ đó đến nay, người ta đã làm ra hàng trăm giả tinh thể trong phòng thí nghiệm. Năm 2009, người ta tìm thấy một giả tinh thể trong tự nhiên, trong những mẫu lấy từ sông Khatyrka ở miền đông nước Nga. Nó gồm nhôm, đồng và sắt, và được gọi là icosahedrite [@nobel2011chemistry]. Tên này lấy từ khối hai mươi mặt, khối có sáu trục bậc 5. Bạn đã gặp các phép của khối ấy ở Chương 2, trên quả bóng đá bằng carbon (@sec:knd-cube). Ở đó, chúng thuộc về một vật riêng lẻ. Bây giờ chúng thuộc về cả một chất rắn.

::: check chk:wlp-quasi
1. Hãy viết tiếp hai dòng sau dòng LSLLS mà không nhìn bảng. Bạn kiểm tra số đoạn thế nào?
2. Có người đưa cho bạn xem một hàng có 500 chữ L và 309 chữ S và nói rằng đó là một khúc của hàng vô tận của chúng ta. Bạn nhìn vào đâu để biết? Đếm thôi thì đã đủ chưa?
3. Một chất bột cho những điểm sắc nét xếp thành vòng sáu. Điều đó có chỉ ra rằng nó có mạng không?
4. Câu nào sai: "Mạng không cho phép phép quay bậc 5"; "Chất rắn có trật tự nào cũng có mạng"; "Sàn Penrose không có bước"?
:::
