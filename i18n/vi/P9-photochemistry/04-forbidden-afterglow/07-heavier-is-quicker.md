---
title: Nặng hơn thì nhanh hơn
source: content/P9-photochemistry/04-forbidden-afterglow/07-heavier-is-quicker.md
source_hash: eb8a622d
translator: agent:vi-2026-12
reviewed_by: ""
---

Ở mục thứ ba, một quy tắc nói: *hãy bình phương tỉ số của các khoảng cách spin-quỹ đạo, và bạn biết một spin lật nhanh hơn bao nhiêu.* Ở đây bạn dùng quy tắc ấy để dự đoán ba ánh lưu quang, rồi bạn xem người ta đã đo được gì.

**Chưa có người nào làm thử bài này.** Chúng tôi đã tính mọi con số.

::: lab lab:aft-heavier-is-quicker (Ba bình phương và hai thời gian sống) {kind=data data=halogen-levels}

Bạn cần giấy, một cây bút chì và một máy tính bỏ túi. Các con số do người khác đo. Không cần đèn nào và không cần chất nào.

**Trước khi bắt đầu.** Một phthalimide có bromine ở mép còn sáng 6,3 ms sau khi đèn tắt, khi đông cứng ở 77 K [@demangeat2024]. Bản có fluorine sẽ sáng bao lâu? Hãy viết dự đoán của bạn vào đây: ______

| Nguyên tử ở mép | $\Delta$, cm⁻¹ | $\Delta/\Delta_\mathrm{Br}$ | bình phương | $k_\mathrm{T}$ theo quy tắc, s⁻¹ | $\tau_\mathrm{T}$ theo quy tắc |
| --- | ---: | --- | --- | --- | --- |
| Fluorine | 404,14 | ______ | ______ | ______ | ______ |
| Chlorine | 882,35 | ______ | ______ | ______ | ______ |
| Bromine | 3685,24 | 1 | 1 | ______ | 6,3 ms, đo được |
| Iodine | 7603,15 | ______ | ______ | ______ | ______ |

$\Delta$ là khoảng cách của hai mức thấp nhất của nguyên tử [@nistatomiclevels2026], và $k_\mathrm{T} = 1/\tau_\mathrm{T}$ là hằng số tốc độ của mọi lối ra khỏi T₁ gộp lại.

1. *Bình phương.* Điền hai cột sau $\Delta$.
2. *Neo quy tắc lại.* Tính $k_\mathrm{T}$ của bromine từ thời gian sống của nó. Rồi nhân nó với các bình phương và điền hai cột cuối.
3. *Nhìn phép đo.* Bản có fluorine sáng khoảng 1,0 s. Quy tắc có làm tốt không?
4. *Sửa quy tắc.* Bản có hydrogen không có halogen, và nó cũng sáng khoảng 1,0 s. Vậy phân tử có một chỗ rò của riêng nó, $k_0 = 1{,}0\ \mathrm{s^{-1}}$. Bây giờ hãy viết $k_\mathrm{T} = k_0 + c\,\Delta^2$. Tìm $c$ từ bromine. Điều này cho gì với fluorine, chlorine và iodine?
5. *Nghi ngờ.* Với fluorine, quy tắc đã sửa tốt hơn hay tệ hơn? Lí do có thể là gì?
6. *Đánh cược.* Bài báo không có bản nào mang chlorine. Bạn được cược vào một trong ba thời gian cho nó: 0,8 s, 0,1 s hay 0,01 s. Bạn chọn thời gian nào, và cược bao nhiêu tiền tiêu vặt?

:::

## Điều bạn sẽ tìm thấy {#sec:aft-what-you-should-find}

| Nguyên tử ở mép | bình phương | $\tau_\mathrm{T}$ theo quy tắc | $\tau_\mathrm{T}$ theo quy tắc đã sửa | đo được |
| --- | ---: | ---: | ---: | ---: |
| Fluorine | 0,0120 | 0,52 s | 0,35 s | 1,0 s |
| Chlorine | 0,0573 | 0,11 s | 0,10 s | không có trong bài báo |
| Bromine | 1 | 6,3 ms | 6,3 ms | 6,3 ms |
| Iodine | 4,26 | 1,5 ms | 1,5 ms | không có trong bài báo |

Quy tắc thứ nhất trật fluorine một thừa số hai. Sau khi sửa, nó phải tốt hơn, vậy mà nó *tệ hơn*. Điều này đáng để nghĩ một phút. Bản thân việc sửa là đúng, vì một phân tử không có halogen nào cũng về nhà. Điều nó cho bạn biết là tám nguyên tử fluorine gần như không làm gì: 1,0 s khi có chúng và 1,0 s khi không. Bình phương của 404 so với bình phương của 3685 vẫn còn là quá nhiều cho chúng. Vậy từ fluorine đến bromine, tốc độ tăng *nhanh hơn* bình phương.

Vì sao? Một nguyên tử bromine không chỉ có từ tính mạnh hơn. Đám mây của nó cũng lớn hơn, và nó vươn xa hơn vào các vòng của phân tử. Khoảng cách của hai mức trong một nguyên tử tự do không biết gì về điều đó. Và cả hai thời gian sống đều chứa một phần không có ánh sáng, phần ấy có thể có một quy tắc của riêng nó.

*Một quy tắc với một con số cho mỗi nguyên tử cho thứ tự và độ lớn. Nó không cho chữ số thứ hai.* Nếu bạn cược 0,1 s cho chlorine thì bạn cược như quy tắc, và chúng tôi cũng sẽ làm vậy. Nhưng chúng tôi sẽ không cược nhiều.

::: check chk:aft-lab-rule
1. Những con số nào trong bảng sẽ thay đổi nếu thời gian sống với bromine là 5 ms?
2. Một người bạn vẽ $\log_{10}\tau_\mathrm{T}$ theo $\log_{10}\Delta$ cho fluorine và bromine và đo được độ dốc $-2{,}3$. Quy tắc đòi độ dốc nào?
3. Hai chấm có cho bạn biết được rằng một quy tắc là sai không?
:::
