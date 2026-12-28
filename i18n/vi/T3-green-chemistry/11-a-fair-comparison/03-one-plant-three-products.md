---
title: Một nhà máy, ba sản phẩm
source: content/T3-green-chemistry/11-a-fair-comparison/03-one-plant-three-products.md
source_hash: cea2c4f4
translator: agent:vi-2026-12
reviewed_by: ""
---

Con bò cho sữa và thịt. Nhà máy lọc dầu cho xăng, dầu diesel và nhựa đường. Ai hỏi về dấu chân của *sữa* thì phải cắt con bò làm hai phần, mà con bò không nói cắt ở đâu. Nhiều cuộc so sánh thắng hay thua ngay ở nhát cắt này, từ rất lâu trước khi có ai tính toán.

## Muối, nước và dòng điện {#sec:fpr-three-products}

Có một nhà máy mà ở đó nhát cắt còn khó tìm hơn. Muối và nước đi vào, cùng với dòng điện. Ba sản phẩm đi ra, và cả ba đều đem bán: chlorine (clo), sodium hydroxide và hydrogen (hydro). Không thể lấy một thứ mà không có hai thứ kia. Một nhà máy như thế chạy ra sao là chuyện của tập T4. Ở đây ta chỉ cần bảng cân đối của nó.

::: figure fig:fpr-three-products {fig=t3-11-three-products-one-current width=1}
Một mũi tên dòng điện đi vào, và ba sản phẩm đi ra. Các khối lượng tính cho một kilôgam chlorine.
:::

Các khối lượng suy ra từ các nguyên tử. Hai đơn vị muối và hai phân tử nước chứa đủ những gì cần cho một phân tử chlorine, hai đơn vị sodium hydroxide và một phân tử hydrogen. Tính ra gam, đó là 70,9 so với 80,0 so với 2,02. Vậy 1 kg chlorine lúc nào cũng đi kèm 1,13 kg sodium hydroxide và 0,028 kg hydrogen.

Dòng điện là khoản lớn. Hiệp hội các nhà sản xuất ở châu Âu đưa ra 2,4 kWh cho một kilôgam chlorine, và thêm 0,3 kWh cho máy bơm và những thứ còn lại [@eurochlor2022]. Chúng tôi lấy số tròn là 2,5 kWh. Bao nhiêu trong đó thuộc về chlorine?

## Ba cách chia {#sec:fpr-three-ways}

::: definition def:fpr-allocation (Phân bổ) {lean="none: một định nghĩa, không có gì để chứng minh"}
Một quá trình có nhiều sản phẩm và một gánh nặng chung $B$. **Phân bổ** là chia $B$ cho các sản phẩm theo một quy tắc. Quy tắc cho mỗi sản phẩm $i$ một trọng số $w_i$, và phần của nó là

$$ x_i = \frac{w_i}{\sum_j w_j}. $$ {#eq:fpr-share}

Các phần cộng lại bằng 1, nên không có gì bị mất và không có gì bị tính hai lần.
:::

Lấy gì làm trọng số? Có ba thứ thường dùng.

- *Theo khối lượng.* $w_i$ là số kilôgam của mỗi sản phẩm. Một cái cân kiểm tra được nó, và nó không thay đổi từ năm này sang năm khác.
- *Theo tiền.* $w_i$ là số tiền mà mỗi sản phẩm đem về: khối lượng nhân với giá. Ý nghĩ đằng sau: nhà máy chạy vì có người trả tiền, vậy ai trả nhiều hơn thì gây ra nhiều hơn.
- *Theo mol.* $w_i$ là lượng của mỗi sản phẩm tính bằng mol. Cách này gần với điều xảy ra trong nhà máy, vì dòng điện làm việc của nó với từng hạt một.

::: example ex:fpr-salt-and-current (Ai gánh 2,5 kilôoát giờ?)
Hãy chia 2,5 kWh cho một kilôgam chlorine theo cả ba cách. Cho các năm 2010 đến 2020, các nhà sản xuất đưa ra giá trung bình của một tấn: chlorine 165 euro, sodium hydroxide 224, hydrogen 1642 [@eurochlor2022].

| | Chlorine | Sodium hydroxide | Hydrogen |
| ------------------------------------ | ---: | ---: | ---: |
| khối lượng, kg | 1,000 | 1,128 | 0,0284 |
| giá trị, xu | 16,5 | 25,3 | 4,7 |
| số mol, theo tỉ lệ | 1 | 2 | 1 |
| phần theo khối lượng, phần trăm | 46 | 52 | 1 |
| phần theo tiền, phần trăm | 36 | 54 | 10 |
| phần theo mol, phần trăm | 25 | 50 | 25 |
| kWh cho 1 kg, theo khối lượng | 1,16 | 1,16 | 1,16 |
| kWh cho 1 kg, theo tiền | 0,89 | 1,21 | 8,84 |
| kWh cho 1 kg, theo mol | 0,62 | 1,11 | 22,0 |

*Một ô tính đầy đủ.* Theo tiền, tổng là $16{,}5 + 25{,}3 + 4{,}7 = 46{,}4$ xu. Chlorine chiếm $16{,}5/46{,}4 = 0{,}355$ của tổng ấy, và $0{,}355 \times 2{,}5 = 0{,}89$ kWh.

*Nhìn lại.* Với chlorine, con số lớn nhất chưa đến hai lần con số nhỏ nhất. Với hydrogen thì gấp mười chín lần. Sản phẩm nhỏ cảm thấy quy tắc rõ nhất. Các phần đã được làm tròn, nên trên trang giấy một hàng không nhất thiết cộng lại đúng 100.
:::

::: figure fig:fpr-three-ways {fig=t3-11-three-ways-to-share width=1}
Cùng 2,5 kWh ấy, cắt theo ba cách. Nhát cắt dời đi, còn chiều dài của thanh thì không đổi.
:::

Báo cáo của các nhà sản xuất làm đúng điều mà một báo cáo thành thật nên làm. Nó tính lại mọi thứ thêm hai lần nữa, với các quy tắc khác. Khi ấy một kilôgam hydrogen tính 0,64 kg CO₂e theo khối lượng và 4,92 kg theo tiền. Và về nhiều đề nghị chia dòng điện, báo cáo nói rằng chưa đề nghị nào được mọi người chấp nhận.

## Một cái giá có thể làm nó dời đi {#sec:fpr-price-moves}

Chia theo tiền có một tính chất nên biết. Giả sử giá chlorine giảm còn một nửa, vì người ta xây ít nhà hơn và bán được ít ống nhựa hơn. Nhà máy không làm gì mới. Không nguyên tử nào đi lối khác. Thế mà phần của chlorine giảm từ 36 xuống 22 phần trăm, và dấu chân của nó giảm theo. Nếu giá tăng gấp đôi, phần ấy leo lên 52 phần trăm.

::: figure fig:fpr-price {fig=t3-11-price-moves-the-share width=1}
Các phần theo tiền khi chỉ có giá chlorine thay đổi. Hàng giữa dùng giá trung bình của các năm 2010 đến 2020.
:::

Vậy một hãng có thể in "dấu chân cho một kilôgam của chúng tôi đã giảm 39 phần trăm" mà không thay một con ốc nào. Chia theo khối lượng thì có điểm yếu ngược lại. Nó không phân biệt một sản phẩm với một phụ phẩm mà hầu như không ai cần. Khi một xưởng cưa bán ván và cho không mùn cưa thì mỗi kilôgam mùn cưa sẽ phải gánh nhiều như mỗi kilôgam ván.

Vậy có cách nào đúng không? Không dụng cụ nào tìm ra được, vì cùng một lí do như ở Chương 3, khi một thứ muối bỗng nhiên có giá (@sec:cta-same-salt). Carbon dioxide đã thoát ra qua một ống khói, và nó không mang tên ai. Nhưng có những cách *sai*. Các phần phải cộng lại bằng một, và cùng một quy tắc phải dùng cho cả hai bên của cuộc so sánh.

::: example ex:fpr-three-favourites (Người bán nào cũng chọn quy tắc tốt nhất)
Ba sản phẩm do ba hãng bán. Hãng nào cũng in con số nhỏ nhất mà một trong ba quy tắc cho ra. Bao nhiêu trong 2,5 kWh không có ai gánh?

*Những quy tắc được yêu thích.* Chlorine theo mol, 0,625 kWh. Sodium hydroxide cũng theo mol: 1,108 kWh cho một kilôgam, vậy 1,250 kWh cho 1,128 kg. Hydrogen theo khối lượng: $1{,}159 \times 0{,}0284 = 0{,}033$ kWh.

*Tổng.* $0{,}625 + 1{,}250 + 0{,}033 = 1{,}908$ kWh.

*Nhìn lại.* Thiếu 0,59 kWh, gần một phần tư. Mỗi con số trong ba con số ấy, đứng riêng, đều thành thật. Chỉ khi đặt cả ba cạnh nhau mới thấy lỗ hổng.
:::

## Một đường ranh giới lớn hơn {#sec:fpr-larger-line}

Đôi khi chẳng cần cắt gì cả. Ta có thể vẽ đường ranh giới lớn đến mức mọi thứ đều nằm ở trong.

Một lò bánh tính 300 kg CO₂e cho bánh của một ngày. Nhiệt thừa của nó, 200 kWh, làm ấm nước của một bể bơi ở ngay bên cạnh. Một lò bánh khác làm cũng ngần ấy bánh với 280 kg, còn nhiệt của nó thì bay vào không khí. Bánh nào có dấu chân nhỏ hơn? (Các con số do chúng tôi đặt ra.)

Ai chia thì bây giờ phải quyết định bao nhiêu trong 300 kg thuộc về bể bơi. Ai vẽ một đường lớn hơn thì hỏi một câu khác: *muốn có cả bánh lẫn bể bơi ấm thì cần gì?*

- Với lò bánh thứ nhất: 300 kg, và có cả hai.
- Với lò bánh thứ hai: 280 kg, và bể bơi cần một cái lò hơi. Để có 200 kWh nhiệt, nó đốt lượng khí tính 40 kg. Cộng lại là 320 kg.

Lò bánh thứ nhất hơn 20 kg. Không ai phải cắt một ổ bánh ra thành bánh và nhiệt.

::: figure fig:fpr-larger {fig=t3-11-larger-line width=1}
Hai lò bánh và một bể bơi. Đường chấm đi quanh cả hai công việc, nên không phải chia gì cả.
:::

::: remark rem:fpr-larger-line (Có thể tránh việc chia)
Nếu một sản phẩm của quá trình chung thay thế cho một thứ gì đó, hãy vẽ đường ranh giới quanh *cả hai* công dụng. Rồi so sánh hai cách để làm được cả hai. Cái giá phải trả là một câu hỏi mới: nếu không có nó thì cái gì sẽ làm công việc thứ hai?
:::

Đó là một câu hỏi thật. Giả sử bể bơi có một bơm nhiệt và điện đến từ gió. Khi ấy cách thứ hai tính $280 + 5 = 285$ kg, và lò bánh thứ hai vượt lên trước. Bánh vẫn thế, lò vẫn thế. Người hàng xóm quyết định.

Bạn đã dùng cách này rồi. Trong Mục 11.2, chiếc túi mỏng thế chỗ cho một chiếc túi lót, và ta đã trừ chiếc túi lót đi. Đó chính là một đường lớn hơn, đi quanh việc đi chợ *và* cái thùng rác trong bếp. Báo cáo về túi nêu rõ thứ tự làm việc của mình: trước hết xem kĩ hơn vào bên trong quá trình, rồi mở rộng đường ranh giới, và chỉ chia nếu cả hai cách ấy không giúp được [@ukbags2011].

::: figure fig:fpr-check-likes {fig=t3-11-check-who-likes-which width=1}
Một trang trại bán dầu hạt và phần bã ép còn lại. Ba quy tắc, và điều chúng làm với một kilôgam mỗi thứ.
:::

::: check chk:fpr-likes (Tự kiểm tra)
1. Hãy nhìn @fig:fpr-check-likes. Người bán dầu in quy tắc nào? Người bán bã in quy tắc nào?
2. Trang trại có một gánh nặng 200 kg CO₂e cho 40 kg dầu và 60 kg bã. Hãy cho thấy các con số của mỗi hàng trả lại đủ 200 kg.
3. Bã ép nuôi bò và thế chỗ cho 50 kg đậu nành, thứ mà mỗi kilôgam sẽ tính 0,60 kg CO₂e. Với một đường ranh giới lớn hơn thì một kilôgam dầu tính bao nhiêu?
:::
