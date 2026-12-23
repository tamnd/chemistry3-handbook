---
title: Một điện tích cho mỗi nguyên tử
source: content/P1-general-chemistry-the-structure-of-matter/10-dots-that-predict/02-formal-charge.md
source_hash: 8ff14445
translator: agent:vi-2026-12
reviewed_by: ""
---

Hai cách vẽ carbon dioxide đã qua hết các phép thử của bạn. Một cách là O=C=O. Trong cách kia, một oxygen có liên kết ba và oxygen còn lại có liên kết đơn. Cả hai đều có 16 electron, và trong cả hai, nguyên tử nào cũng đếm được tám. Nếu chỉ có một cách vẽ tốt, hai phép đếm của mục trước không cho bạn biết đó là cách nào.

Bạn cần một cách đếm thứ hai. Cách thứ nhất rất hào phóng: cả hai bên đều tính cặp dùng chung là của mình. Bây giờ hãy chia đều mỗi cặp dùng chung, mỗi bên một electron. Rồi hỏi từng nguyên tử xem nó có nhiều electron hơn số nó đem đến hay không.

@fig:lew-formal-charge-count làm việc đó bằng một cái kéo. Nhát cắt đi qua chính giữa mỗi liên kết. Trong O=C=O, mỗi nguyên tử oxygen giữ hai cặp riêng của nó và được một electron từ mỗi liên kết trong hai liên kết. Vậy là sáu, và nó cũng đã đem đến sáu. Carbon được bốn, và nó đã đem đến bốn. Sổ sách cân bằng.

::: figure fig:lew-formal-charge-count {fig=p1-10-formal-charge-count width=1}
Hai cách vẽ $\ce{CO2}$, mỗi liên kết bị cắt ở chính giữa. Bên trái, nguyên tử nào cũng nhận lại đúng số nó đã đem đến. Bên phải, một oxygen thiếu một electron, và oxygen kia thừa một.
:::

Trong cách vẽ thứ hai thì không cân. Oxygen có liên kết ba được $2 + 3 = 5$ electron, ít hơn số nó đem đến một. Oxygen có liên kết đơn được $6 + 1 = 7$, nhiều hơn một. Cách vẽ này nói rằng một electron đã chuyển từ nguyên tử oxygen này sang nguyên tử oxygen kia, băng qua cả phân tử. Nhưng hai đầu phân tử giống hệt nhau. Vì sao đầu này lại phải cho đầu kia một electron? Cách vẽ có sổ sách cân bằng là cách tốt hơn.

::: definition def:lew-formal-charge (Điện tích hình thức) {lean="none: a definition, with nothing to prove"}
**Điện tích hình thức** của một nguyên tử trong một công thức Lewis là
$$ q = v - l - b, $$ {#eq:lew-formal-charge}
trong đó $v$ là số electron ngoài cùng của nguyên tử tự do, $l$ là số electron riêng của nó trong hình vẽ và $b$ là số liên kết của nó. Liên kết đôi tính là hai và liên kết ba tính là ba.
:::

Ta ghi điện tích bên cạnh nguyên tử khi nó khác không. Đó chính là dấu ở oxygen của $\ce{OH-}$ trong @fig:lew-gallery: $6 - 6 - 1 = -1$.

## Điện tích của ion nằm ở đâu? {#sec:lew-ammonium}

Ammonia, $\ce{NH3}$, có một cặp riêng trên nitơ. Một ion hydrogen $\ce{H+}$ đến gần. Nó không có electron nào, chỉ có một chỗ trống cho hai electron. Cặp riêng trở thành cặp dùng chung, và ion $\ce{NH4+}$ được tạo ra, như @fig:lew-ammonium cho thấy. Lewis cũng đã dùng ví dụ này [@lewis1916].

::: figure fig:lew-ammonium {fig=p1-10-ammonium width=1}
Ammonia và một ion hydrogen tạo thành ion ammonium. Mũi tên cong cho thấy cặp electron đi đâu. Cả tám electron đều đã có từ trước, ở phía ammonia. Liên kết mới cùng loại với ba liên kết cũ, và trong ion thì không ai nói được liên kết nào đến sau cùng.
:::

Dấu cộng đi theo hydrogen mà đến. Trong hình vẽ của ion, nó lại đứng ở nitơ. Nó đã đi bộ sang đó chăng? Hãy đếm: mỗi hydrogen có một liên kết và không có electron riêng, nên $1 - 0 - 1 = 0$. Nitơ có bốn liên kết, nên $5 - 0 - 4 = +1$. Trước đó nitơ có cả hai electron của cặp riêng. Bây giờ nó dùng chung cặp ấy, và khi chia đều thì nó mất một.

Các điện tích trong một hình vẽ luôn cộng lại bằng điện tích của toàn thể. Đó không phải là chuyện tình cờ.

::: derivation der:lew-charge-sum (Tổng các điện tích hình thức)
Cộng @eq:lew-formal-charge cho mọi nguyên tử. Các electron ngoài cùng của những nguyên tử tự do cho tổng $B$, tức số electron mà các nguyên tử đem đến. Các electron riêng cho $L$. Mỗi cặp dùng chung là một liên kết của hai nguyên tử, nên nếu phân tử có $b$ cặp dùng chung thì các liên kết cho $2b$:
$$ \text{tổng của mọi } q = B - (L + 2b). $$
Nhưng $L + 2b$ là số electron trong hình vẽ. Vậy tổng này là số electron mà các nguyên tử tự do đã có, trừ đi số electron hiện có. Đó chính là điện tích của phân tử hay ion.
:::

::: lean der:lew-charge-sum
**Máy tính đã kiểm tra điều này.** Lean đã kiểm tra rằng các điện tích hình thức cộng lại bằng điện tích của toàn thể, với mọi cách vẽ chấm và gạch. Vậy tổng này như nhau trong một hình vẽ tốt và trong một hình vẽ dở. Nó tìm ra một electron bị mất. Nó không cho bạn biết hình vẽ nào tốt hơn.
:::

Vì thế tổng này thử lại phép đếm của bạn. Với phân tử, nó phải bằng không, và với $\ce{NH4+}$, nó phải bằng $+1$. Nếu không, bạn đã đánh rơi hoặc nhặt thêm một electron.

Hai cách đếm này viết ra rất nhanh bằng ngôn ngữ Go. Số `q` là cách chia đều, còn `count` là cách hào phóng, trong đó cả hai bên đều tính mỗi cặp dùng chung:

```go file=examples/P1/formal-charge/main.go region=charges
// charges gives the formal charge of each atom and the electrons that
// it counts as its own when both partners count a shared pair.
func charges(atoms []string, lone []int, bonds []bond) (q, count []int) {
    for i, a := range atoms {
        q = append(q, outer[a]-lone[i])
        count = append(count, lone[i])
    }
    for _, b := range bonds {
        for _, i := range []int{b.a, b.b} {
            q[i] -= b.lines         // one electron of each pair
            count[i] += 2 * b.lines // both electrons of each pair
        }
    }
    return q, count
}
```

Cả chương trình nằm trong thư mục `examples/P1/formal-charge` của kho mã nguồn đi kèm cuốn sách này. Bạn cho nó các nguyên tử cùng với số electron riêng, rồi các liên kết. Nó in ra hai con số của mỗi nguyên tử, và nó báo lỗi khi có nguyên tử không đếm đủ hoặc khi các điện tích không cộng lại bằng điện tích của toàn thể. Hãy bỏ quên một cặp riêng của một ion, và nó sẽ báo rằng thiếu hai electron.

## Chọn {#sec:lew-choosing}

Bây giờ bạn so sánh được các cách vẽ. Sau đây là các quy tắc, xếp theo mức quan trọng.

1. *Trước hết là đếm đủ.* Một cách vẽ mà nguyên tử nào cũng đếm đủ thì tốt hơn một cách vẽ có nguyên tử bị thiếu, dù nó có nhiều điện tích hơn.
2. *Điện tích nhỏ.* Toàn số không là tốt nhất. Điện tích 2 trên một nguyên tử là dấu hiệu xấu, và hai dấu cộng hay hai dấu trừ ở hai nguyên tử cạnh nhau cũng vậy.
3. *Dấu trừ về bên hút mạnh hơn.* Nếu buộc phải có dấu trừ, cách vẽ tốt hơn đặt nó trên nguyên tử có độ âm điện cao hơn.

Đó là những quy tắc kinh nghiệm. Chúng rút ra từ rất nhiều phân tử, và từ việc tách các điện tích ra xa nhau thì tốn năng lượng. Không quy tắc nào trong danh sách này chặt chẽ như phép đếm electron. Ví dụ tiếp theo cho thấy bạn có thể tin chúng đến đâu.

::: example ex:lew-thiocyanate (Ba cách vẽ một ion)
Ion thiocyanate $\ce{SCN-}$ có carbon ở giữa. Cách vẽ nào tốt nhất?

*Đếm.* $6 + 4 + 5 + 1 = 16$ electron và $3 \times 8 = 24$ chỗ, vậy có bốn cặp dùng chung. Chúng có thể nằm theo kiểu $2 + 2$, $1 + 3$ hoặc $3 + 1$. @fig:lew-thiocyanate-three có cả ba.

*Điện tích khi có hai liên kết đôi.* S: $6 - 4 - 2 = 0$. C: $4 - 0 - 4 = 0$. N: $5 - 4 - 2 = -1$.

*Điện tích khi S-C là liên kết đơn.* S: $6 - 6 - 1 = -1$. C: 0. N: $5 - 2 - 3 = 0$.

*Điện tích khi S-C là liên kết ba.* S: $6 - 2 - 3 = +1$. C: 0. N: $5 - 6 - 1 = -2$.

*Chọn.* Tổng nào cũng là $-1$, đúng như phải thế. Cách vẽ thứ ba có một điện tích 2 và nhiều hơn mức cần thiết hai điện tích, nên bị loại. Giữa hai cách đầu, quy tắc thứ ba quyết định. Nitơ có độ âm điện 3,04 và lưu huỳnh 2,58, nên dấu trừ thuộc về nitơ, và cách vẽ thứ nhất thắng.
:::

::: figure fig:lew-thiocyanate-three {fig=p1-10-thiocyanate-three width=1 interactive=charge-chooser}
Ba cách vẽ ion thiocyanate. Cả ba đều có 16 electron và mọi nguyên tử đếm đủ, và các điện tích trong mỗi cách vẽ cộng lại bằng $-1$. Trên trang web, bạn chuyển một cặp từ liên kết này sang liên kết kia trong bốn hạt.
:::

Có đúng thế không? Một tinh thể trả lời được, vì tia X đo được các khoảng cách trong đó. Trong một tinh thể có các ion $\ce{SCN-}$ tự do, liên kết từ C đến S dài 162,8 pm và liên kết từ C đến N dài 115,3 pm [@stephens1970]. @fig:lew-thiocyanate-ruler so chúng với những liên kết mà không ai nghi ngờ gì.

::: figure fig:lew-thiocyanate-ruler {fig=p1-10-thiocyanate-ruler width=1}
Độ dài liên kết tính bằng picômét. Vòng tròn rỗng: những phân tử chỉ có một cách vẽ tốt, đo trong chất khí [@nistgeometry2022]. Chấm đặc: ion thiocyanate trong một tinh thể [@stephens1970]. Liên kết với lưu huỳnh nằm giữa liên kết đơn và liên kết đôi. Liên kết với nitơ ngắn như một liên kết ba.
:::

Cách vẽ thắng cuộc đã báo trước hai liên kết đôi. Liên kết với lưu huỳnh dài hơn thế một chút, ngả về phía liên kết đơn. Liên kết với nitơ có độ dài của một liên kết ba. Vậy ion này mang nhiều nét của cách vẽ thứ hai, cách mà quy tắc thứ ba đã xếp hạng nhì. Các quy tắc đã loại được cách vẽ dở. Chúng không phân xử được giữa hai cách vẽ tốt, và có lẽ câu hỏi đã đặt sai. Có nhất thiết phải là cách này *hoặc* cách kia không? Mục sau bàn tiếp chuyện này.

Câu chuyện còn một đoạn nữa. Khi một ion hydrogen gắn vào nitơ, ion trở thành phân tử $\ce{HNCS}$. Bây giờ cách vẽ thứ nhất không có điện tích nào, còn cách thứ hai có một dấu trừ và một dấu cộng. Trong chất khí, liên kết từ C đến N dài 120,7 pm và liên kết đến S dài 156,7 pm [@nistgeometry2022]: cả hai đều dịch về phía độ dài của liên kết đôi.

## Điện tích hình thức không phải là điện tích thật {#sec:lew-formal-not-real}

Chữ "hình thức" là một lời cảnh báo. Chia đều mỗi cặp, mỗi bên một electron, chỉ là một cách ghi sổ. Trong Chương 9, bạn đã thấy một cặp dùng chung thật ít khi được chia đều.

::: example ex:lew-carbon-monoxide (Những điện tích lạ của carbon monoxide)
Carbon monoxide là một chất khí không màu, không mùi, và là chất độc làm chết người khi hít phải [@kinoshita2020]. Ở đây nó chỉ là một hình vẽ. Hãy vẽ CO và tính các điện tích hình thức. So sánh chúng với moment lưỡng cực đo được là 0,112 D [@nelson1967].

*Đếm.* $4 + 6 = 10$ electron và 16 chỗ, vậy có $(16 - 10)/2 = 3$ cặp dùng chung. Bốn electron còn lại thành một cặp riêng trên mỗi nguyên tử.

*Điện tích.* C: $4 - 2 - 3 = -1$. O: $6 - 2 - 3 = +1$. Hình vẽ đặt dấu trừ lên carbon, dù oxygen hút mạnh hơn.

*Nếu là điện tích trọn vẹn.* Hai hạt nhân cách nhau 112,8 pm [@nistgeometry2022]. Một điện tích electron ở khoảng cách 100 pm cho 4,803 D. Vậy các điện tích trọn vẹn sẽ cho
$$ \qty{4.803}{} \times \frac{\qty{112.8}{}}{100} = \qty{5.42}{} \text{ D}. $$

*So sánh.* Giá trị đo được bằng $0{,}112/5{,}42 = 0{,}021$ lần số ấy, khoảng 2 phần trăm. @fig:lew-formal-is-not-real vẽ cả hai.
:::

::: figure fig:lew-formal-is-not-real {fig=p1-10-formal-is-not-real width=1}
Công thức Lewis của carbon monoxide và moment lưỡng cực của nó. Thanh trắng là giá trị sẽ có nếu các dấu trong hình vẽ là những điện tích trọn vẹn. Thanh đậm là giá trị đo được [@nelson1967].
:::

Chuyện gì đã xảy ra? Ba cặp dùng chung bị kéo về phía oxygen, vì oxygen có độ âm điện cao hơn. Còn khi chia đều liên kết ba thì carbon nhận dấu trừ. Hai tác dụng này ngược nhau và gần như triệt tiêu nhau. Chỉ còn lại một phần nhỏ, và chiều của nó thật bất ngờ: đầu âm là carbon [@awoonorwilliams2016]. Vậy dấu trong hình vẽ thì đúng, còn độ lớn thì sai năm mươi lần.

Hãy dùng điện tích hình thức theo cách này. Nó tốt để so sánh các cách vẽ của cùng một phân tử, và nó thường đánh dấu nguyên tử mà ở đó sẽ có chuyện xảy ra. Nó không cho biết bạn sẽ tìm thấy bao nhiêu điện tích ở đó.

::: check chk:formal-charge
1. Tính các điện tích hình thức trong $\ce{H3O+}$, ở đó oxygen có ba liên kết và một cặp riêng.
2. Một hình vẽ của ion $\ce{CN-}$ có liên kết ba và một cặp riêng trên mỗi nguyên tử. Nguyên tử nào có dấu trừ?
3. Các điện tích hình thức trong hình vẽ một phân tử trung hoà của bạn cộng lại bằng $-1$. Sai ở đâu?
4. Carbon dioxide cũng có thể vẽ theo thứ tự C, O, O, thành C≡O-O. C có một cặp riêng, O ở giữa không có cặp nào và O cuối cùng có ba. Cả ba nguyên tử đều đếm đủ. Tính ba điện tích. Vì sao O=C=O tốt hơn?
5. Trong $\ce{NH4+}$, điện tích hình thức của N là $+1$, và nitơ có độ âm điện cao hơn hydrogen. Điện tích thật trên N lớn hơn hay nhỏ hơn $+1$?
:::
