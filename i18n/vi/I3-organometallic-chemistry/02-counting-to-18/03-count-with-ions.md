---
title: Đếm với các ion
source: content/I3-organometallic-chemistry/02-counting-to-18/03-count-with-ions.md
source_hash: d4a91d7d
translator: agent:vi-2026-12
reviewed_by: ""
---

Mở một cuốn sách khác, hoặc nghe một người ở trường đại học khác, bạn có thể gặp phép đếm của $\ce{HMn(CO)5}$ bằng những lời này: "Manganese(I) có 6, hydride có 2, năm carbon monoxide có 10, vậy là 18." Họ không có số 7 mà bạn đã viết, cũng không có số 1. Thế mà tổng vẫn như nhau. Đó có phải là may mắn không?

## Cắt mỗi liên kết về một phía {#sec:ctn-one-side}

::: figure fig:ctn-cut-one-side {fig=i3-02-cut-to-one-side width=1}
Liên kết giữa một kim loại và một nhóm methyl, cắt theo hai cách. Bên trên cắt ở giữa: mỗi bên giữ một electron. Bên dưới cắt về một phía: nhóm methyl lấy cả hai và có điện tích 1−, còn kim loại có điện tích 1+.
:::

Lần này, một láng giềng X lấy *cả* cặp khi ra đi. Nó đi dưới dạng ion: $\ce{H-}$, $\ce{Cl-}$, $\ce{CH3-}$, và vòng thì là $\ce{C5H5-}$. Kim loại ở lại với một điện tích dương. Điện tích ấy là số oxi hoá mà bạn đã biết từ P2.

Láng giềng L mang theo cặp của chính nó trong cả hai cách cắt. Với nó, không có gì thay đổi.

::: definition def:ctn-ionic-count (Phép đếm ion) {lean="none: một quy tắc đếm, không có gì để chứng minh"}
Lấy mỗi X đi cùng với cả hai electron của liên kết, và tìm [[oxidation-number|số oxi hoá]] của kim loại: điện tích của phức cộng 1 cho mỗi X. Số nhóm trừ số oxi hoá cho số electron d. Rồi cộng 2 cho mỗi L *và* 2 cho mỗi X, với láng giềng phẳng thì cộng số electron của ion của nó, và cộng 1 cho mỗi liên kết với một kim loại khác. Điện tích đã được dùng rồi, nên không trừ nó lần thứ hai.
:::

Khi là ion, vòng có sáu electron, năm của chính nó và một của kim loại. Sáu trong một vòng phẳng là con số mà có thể bạn đã biết từ benzene. Đó là một lí do vì sao nhiều người thích phép đếm ion: các mảnh của nó thường là những ion mà ta gặp được trong một muối.

::: example ex:ctn-same-total-other-way (Một hình vuông, đếm hai lần)
*Câu hỏi.* Hãy đếm $\ce{IrCl(CO)(PPh3)2}$ theo cả hai cách. Người ta gọi nó là phức Vaska, theo tên nhà hoá học đã nghiên cứu nó. Iridium ở nhóm 9. (Cái tên này trở lại ở Chương 7.)

*Với các mảnh trung hoà.* Iridium 9, chlorine 1, carbon monoxide 2, hai phosphine 4. Không có điện tích. Tổng cộng 16.

*Với các ion.* Phức không có điện tích, và có một X. Vậy số oxi hoá là 1, và iridium(I) có $9 - 1 = 8$ electron d. Bốn láng giềng mỗi bên mang đến 2, kể cả chloride. Đó là 8. Tổng cộng $8 + 8 = 16$.

*Tổng* là 16 theo cả hai cách, và không phải 18. Đừng quay lại tìm lỗi. Không có lỗi nào.
:::

::: figure fig:ctn-two-counts {fig=i3-02-two-counts-one-total width=1}
Sáu phức, đếm theo cả hai cách. Các cột thì khác nhau, còn cột cuối thì giống nhau.
:::

## Vì sao tổng không đổi được {#sec:ctn-why-same}

Hãy đi qua @fig:ctn-two-counts từng dòng và nhìn một phức có một X. Trong phép đếm thứ hai, kim loại có ít đi một electron, còn láng giềng mang đến thêm một. Bên này mất bao nhiêu thì bên kia được bấy nhiêu. Với hai X, chuyện ấy xảy ra hai lần.

::: figure fig:ctn-pair-goes {fig=i3-02-where-the-pair-goes width=1}
Một electron đổi cột. Trong phép đếm cộng hoá trị, nó đứng ở cột kim loại, trong phép đếm ion thì ở cột láng giềng. Số chấm vẫn như nhau.
:::

::: proposition prop:ctn-both-counts-agree (Hai phép đếm khớp nhau) {lean="none: một đẳng thức ngắn giữa các tổng, viết đầy đủ ở dưới"}
Với mọi phức mà mỗi láng giềng là một L, một X hoặc một láng giềng phẳng, phép đếm cộng hoá trị và phép đếm ion cho cùng một tổng.
:::

::: derivation der:ctn-both-counts-agree (Hai phép đếm, viết bằng chữ) {lean="none: tổng được viết đầy đủ"}
Cho kim loại thuộc nhóm $g$. Phức có điện tích $q$, có $l$ láng giềng loại L, $x$ láng giềng loại X và $m$ liên kết với các kim loại khác.

Phép đếm cộng hoá trị là
$$N = g + 2l + x + m - q.$$

Với phép đếm ion, mỗi X ra đi với điện tích 1−. Vậy số oxi hoá là $q + x$, và kim loại có $g - q - x$ electron d. Mỗi L và mỗi X mang đến 2:
$$N' = (g - q - x) + 2l + 2x + m = g + 2l + x + m - q.$$

Đó là cùng một biểu thức. Láng giềng phẳng cũng khớp vào đây. Nhóm allyl là một L và một X, với $2 + 1 = 3$ electron khi là mảnh trung hoà và $2 + 2 = 4$ khi là ion. Vòng Cp là hai L và một X, 5 và 6.
:::

Vậy bạn được chọn. Trong tập này, phép đếm cộng hoá trị đứng trước, vì nó không cần số oxi hoá và có ít bước dễ sai hơn. Nhưng các nhà hoá học lúc nào cũng nói đến "một kim loại $\mathrm{d}^8$" và "rhodium(I)", và những từ ấy đến từ phép đếm ion. Nên bạn cần cả hai. Có một điều bạn không bao giờ được làm. Đừng bắt đầu bằng cách này rồi kết thúc bằng cách kia.

::: pitfall pit:ctn-mixed-counts (Sáu và một)
"Manganese(I) có 6, hydrogen mang đến 1, năm carbon monoxide mang đến 10, vậy là 17." Số 6 đến từ phép đếm ion, còn số 1 đến từ phép đếm cộng hoá trị. Khi một phép đếm dừng ở 17 hoặc 19, hãy xem chỗ này trước tiên.
:::

## Vậy số oxi hoá là gì? {#sec:ctn-assigned}

::: figure fig:ctn-assigned {fig=i3-02-oxidation-number-is-assigned width=1}
Ion $\ce{[ReH9]^2-}$. Chín nguyên tử hydrogen đứng quanh rhenium, cách từ 167 đến 170 pm, đo trong một tinh thể muối potassium của nó [@cod1520899]. Số oxi hoá 7 nằm trên một tấm thẻ khác, vì chưa ai đo nó cả.
:::

Hãy lấy một trường hợp lạ và đếm theo cả hai cách. Trong $\ce{[ReH9]^2-}$, rhenium giữ chín nguyên tử hydrogen. Rhenium ở nhóm 7.

- Với các mảnh trung hoà: $7 + 9 + 2 = 18$. Kim loại là một nguyên tử.
- Với các ion: số oxi hoá $-2 + 9 = 7$, không còn electron d nào, và chín hydride, mỗi cái một cặp. $0 + 18 = 18$. Kim loại có điện tích 7+.

Một tinh thể, hai câu chuyện: một nguyên tử rhenium không có điện tích nào, và một ion rhenium có bảy. Chuyện nào đúng? Không chuyện nào. Cho hay lấy trọn một cặp là luật chơi, còn trong một liên kết thật thì cặp ấy được dùng chung. Muốn có bảy điện tích trên một nguyên tử, bạn phải trả một cái giá khổng lồ, và bên cạnh chín hạt mang dấu trừ thì các electron sẽ chảy ngược về ngay. Thứ đo được là khoảng cách, và nó không nằm trong câu chuyện nào của hai câu chuyện ấy.

Vậy số oxi hoá không phải là điện tích trên kim loại. Nó nói ta đã ghi bao nhiêu electron vào phía các láng giềng. Dù thế nó vẫn có ích. Ở Chương 7, có một bước nâng nó lên hai đơn vị, và ai có bút chì cũng kiểm tra được.

::: remark rem:ctn-measured-counted-assigned (Ba từ của tập này)
*Đo được* là một khoảng cách, một dải, một nam châm, một khối lượng. *Đếm được* là tổng: một phép cộng mà ai cũng ra như nhau, nếu công thức và kiểu liên kết là đúng. *Được gán* là số oxi hoá, và cùng với nó là số electron d. Khi đọc một câu về một kim loại, hãy hỏi câu ấy thuộc loại nào trong ba loại.
:::

::: figure fig:ctn-check-both {fig=i3-02-check-both-ways width=1}
Dùng cho @chk:ctn-both-ways. Ba phức, hai cách.
:::

::: check chk:ctn-both-ways
Hãy điền các ô trống của @fig:ctn-check-both cho $\ce{HRh(CO)(PPh3)3}$, $\ce{[Fe(CO)4]^2-}$ và $\ce{Cp2Ru}$.

1. Tổng theo cả hai cách là bao nhiêu?
2. Mỗi kim loại có số oxi hoá nào?
3. Một trong ba số oxi hoá là số âm. Điều đó nói gì, và không nói gì?
:::
