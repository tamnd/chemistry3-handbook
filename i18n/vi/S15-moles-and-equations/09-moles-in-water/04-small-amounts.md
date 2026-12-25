---
title: Những lượng nhỏ
source: content/S15-moles-and-equations/09-moles-in-water/04-small-amounts.md
source_hash: 44bd4ce9
translator: agent:vi-2026-12
reviewed_by: ""
---

"Trong nước có chì." Tin này có xấu không? Điều đó tuỳ vào một con số, và con số ấy sẽ nhỏ. Phần trăm không hợp với những con số nhỏ. Không ai cảm được 0,0000015 % là bao nhiêu. Vì vậy người ta đã chọn một phần nhỏ hơn.

## Một phần triệu {#sec:mlr-one-in-a-million}

::: definition def:mlr-ppm (Phần triệu) {lean="none: một định nghĩa, không có gì để chứng minh"}
Một phần trăm là một phần trong một trăm. Theo cùng cách ấy, ta đếm bằng **phần triệu**, viết tắt là ppm. 1 ppm là một phần trong một triệu. Một gam trong một triệu gam là 1 ppm. Vậy 1 ppm cũng là 1 mg trong mỗi kilôgam.
:::

Một lít nước sạch nặng khoảng 1 kg. Vì thế với nước, bạn có thể đọc theo cách thứ ba: 1 ppm gần bằng 1 mg trong mỗi lít. Điều này đúng cho nước uống, không đúng cho siro.

Một phần triệu nhỏ đến mức nào? Bạn cần một hình ảnh lớn. Hãy tưởng tượng một giọt màu rơi vào một cái cốc, một cái xô, một bồn tắm và một bể bơi.

::: figure fig:mlr-drop-in-the-bath {fig=s15-09-drop-in-the-bath width=1 interactive=drop-in-the-bath}
Một giọt 0,05 mL trong bốn lượng nước. Trong bồn có 50 L, giọt ấy là một phần triệu. Trên trang web, bạn chọn vật đựng và số giọt.
:::

::: example ex:mlr-drop-in-a-bath (Một giọt trong một bồn tắm nhỏ)
Một giọt có thể tích khoảng 0,05 mL [@wikipediadrop2026]. Nó rơi vào một bồn có 50 L nước. Đó là một phần mấy?

*Đoán.* Gần một phần nghìn hơn, hay gần một phần triệu hơn?

*Giải.* Hãy đưa cả hai về cùng một đơn vị. 50 L là 50 000 mL. Khi ấy
$$ \frac{\qty{0.05}{}\ \text{mL}}{\qty{50000}{}\ \text{mL}} = \qty{0.000001}{} = \frac{1}{\qty{1000000}{}}. $$
Đó là 1 ppm.

*Nhìn lại.* Một mililít có 20 giọt, nên trong bồn có $20 \times 50\,000 = 1\,000\,000$ giọt. Một trong số đó là giọt của bạn. (Ở đây chúng tôi so sánh thể tích, không so sánh khối lượng. Với một giọt màu trong nước, hai cách cho kết quả gần như nhau.)
:::

Còn có những từ khác cùng loại. @fig:mlr-ladder-of-parts xếp chúng lên một cái thang. Từ phần trăm xuống ppm, bạn giảm 10 000 lần. Từ ppm xuống ppb, tức phần tỉ, bạn giảm thêm 1000 lần nữa. Chữ b trong ppb là *billion* của tiếng Anh. Trong sách này, *billion* là một tỉ, tức một nghìn triệu, còn trong vài ngôn ngữ, một từ rất giống lại chỉ một triệu triệu.

::: figure fig:mlr-ladder-of-parts {fig=s15-09-ladder-of-parts width=1}
Một cái thang các phần. Mỗi vạch nhỏ bằng một phần mười của vạch bên trái. Các chữ bên dưới là ví dụ.
:::

## Giới hạn cho nước uống {#sec:mlr-limits}

Một phòng thí nghiệm tìm thấy những lượng nhỏ của nhiều chất trong nước máy. Lượng nào thì được phép? Mỗi nước viết một danh sách riêng. @fig:mlr-limits-for-water cho thấy năm con số trong danh sách của Hoa Kỳ [@epadrinking2026].

::: figure fig:mlr-limits-for-water {fig=s15-09-limits-for-water width=1}
Năm con số cho nước uống ở Hoa Kỳ, tính bằng miligam trong mỗi lít. Con số của chì và con số của đồng là mức phải hành động, không phải giới hạn.
:::

Hãy đọc trục này thật chậm. Đi sang trái một bậc là ít đi mười lần. Nitrate đứng cách chì gần ba bậc về bên phải, nên lượng được phép lớn hơn gần một nghìn lần.

Con số của chì cần một lời giải thích riêng. Đó là một *mức phải hành động*. Khi hơn một phần mười số mẫu lấy từ các vòi nước của một thị trấn có trên 0,015 mg/L, nơi cấp nước phải làm một việc gì đó. Điều này không có nghĩa là ít chì hơn thì vô hại. Mục tiêu của chính cơ quan ấy đối với chì là số không. Năm 2027, mức phải hành động hạ xuống 0,010 mg/L [@wikipedialeadcopper2026].

Một con số có nghĩa gì với sức khoẻ của bạn, đó là câu hỏi dành cho nơi cấp nước hoặc cơ quan y tế. Trang này dạy bạn đọc con số.

## Đi thêm một bước: nhỏ không phải là không có {#sec:mlr-not-zero}

Ở mức phải hành động, một lít nước có bao nhiêu nguyên tử chì?

::: example ex:mlr-lead (Từ mg trong một lít đến số nguyên tử)
*Đoán.* Một trăm? Một triệu? Nhiều hơn nữa?

*Từ gam sang mol.* 0,015 mg là $1{,}5 \times 10^{-5}$ g, và chì có 207,2 g/mol:
$$ n = \frac{\qty{1.5e-5}{}\ \text{g}}{\qty{207.2}{}\ \text{g/mol}} = \qty{7.24e-8}{}\ \text{mol}. $$
Vậy nồng độ là $7{,}24 \times 10^{-8}$ mol/L. Với những con số như thế, người ta dùng một đơn vị nhỏ hơn. Một phần triệu của một mol là 1 µmol, và ở đây ta có 0,0724 µmol/L.

*Từ mol sang số nguyên tử.*
$$ \qty{7.24e-8}{} \times \qty{6.02e23}{} = \qty{4.4e16}{}. $$
Mỗi lít có khoảng 40 triệu tỉ nguyên tử chì.

*Nhìn lại.* Một khối lượng nhỏ vẫn là một số hạt khổng lồ, vì mỗi hạt nhẹ vô cùng. @fig:mlr-small-is-not-zero cho thấy điều đó với một cốc nước.
:::

::: figure fig:mlr-small-is-not-zero {fig=s15-09-small-is-not-zero width=1}
Một cốc nước ở mức phải hành động của chì. Khối lượng chì là ba phần triệu gam, và số nguyên tử có mười sáu chữ số.
:::

Vậy khi giấy của phòng thí nghiệm ghi "không có chì", điều đó không bao giờ có nghĩa là không có một nguyên tử nào. Nó có nghĩa là có ít hơn mức mà máy nhìn thấy được. Một bản kết quả tốt ghi rõ mức ấy: "chì: dưới 0,001 mg/L".

::: check chk:small-amounts
1. @fig:mlr-check-ppm có ba cái nhãn. Loại nước nào có nhiều fluoride (florua) nhất?
2. Mỗi kilôgam nước biển có 1,3 mg fluoride. Hãy nói điều đó bằng ppm.
3. 0,02 % là bao nhiêu ppm?
4. Phòng thí nghiệm viết "arsenic (asen): dưới 0,002 mg/L". Một người hàng xóm đọc thành: "Trong này không có arsenic." Bạn nói gì?
:::

::: figure fig:mlr-check-ppm {fig=s15-09-check-ppm width=1}
Cho câu hỏi 1. Ba cái nhãn do chúng tôi nghĩ ra, với ba đơn vị.
:::
