---
title: Hai bảng số
source: content/E4-geochemistry/01-the-recipe-of-the-earth/04-two-tables.md
source_hash: 7de7b4b8
translator: agent:vi-2026-12
reviewed_by: ""
---

Chương nào của tập này cũng trở lại với một bảng. Nó có hai cột: lớp vỏ mà ta đang sống trên đó, và thứ chondrite đã dựng nên ta. Hãy tập đọc nó ngay bây giờ, thật chậm, rồi bạn sẽ dùng được nó đến trang cuối.

## Một phần triệu là bao nhiêu? {#sec:wtc-one-in-a-million}

Những nguyên tố phổ biến của một khối đá được tính bằng phần trăm. Mọi nguyên tố khác được tính bằng ppm, phần triệu (@def:mlr-ppm). Một ppm là 1 mg trong 1 kg, hay 1 g trong một tấn. @fig:wtc-ppm cho thấy như thế là ít đến mức nào.

::: figure fig:wtc-ppm {fig=e4-01-one-in-a-million width=1}
Một ppm vẽ thành diện tích. Hình vuông lớn là một tờ giấy có một nghìn nhân một nghìn ô vuông nhỏ, tất cả là một triệu ô. Vùng đánh dấu là nickel của vỏ Trái Đất, 75 ô. Vàng thì chỉ cần một phần của một ô nhỏ.
:::

Hãy đổi đơn vị cho đến khi thấy dễ. Một phần trăm là 10 000 ppm. Vậy nhôm, với 8,23 phần trăm của vỏ Trái Đất, có 82 300 ppm, còn nickel, với 75 ppm, có 0,0075 phần trăm. Trong tập này, phần khối lượng có kí hiệu $w$, và nguyên tố được ghi bên cạnh làm chỉ số: $w_\mathrm{Ni} = 75$ ppm. Tập F3 có định nghĩa đầy đủ (@def:usi-mass-fraction).

Và đây là quy tắc quan trọng nhất của cả tập. *Một phần phải đi kèm đơn vị của nó và cái toàn thể của nó.* "Nickel là 1,8 phần trăm" chẳng nói lên điều gì. Của vỏ Trái Đất? Của cả Trái Đất? Của lõi? Mỗi trường hợp là một con số khác.

## Vỏ Trái Đất và chondrite {#sec:wtc-crust-and-chondrite}

Đây là bảng ấy. Cột vỏ Trái Đất là của S. R. Taylor, năm 1964, lấy từ một bộ sưu tập của Cục Khảo sát Địa chất Hoa Kỳ [@parker1967]. Cột chondrite là trung bình của nhóm CI, lấy từ danh sách mới nhất [@lodders2025].

| Nguyên tố | Vỏ | Chondrite | Nguyên tố | Vỏ | Chondrite |
| :--- | ---: | ---: | :--- | ---: | ---: |
| oxygen | 46,4 % | 46,6 % | manganese | 950 ppm | 1936 ppm |
| silicon | 28,15 % | 10,66 % | barium | 425 ppm | 2,41 ppm |
| nhôm | 8,23 % | 0,847 % | strontium | 375 ppm | 8,04 ppm |
| sắt | 5,63 % | 18,5 % | lưu huỳnh | 260 ppm | 5,18 % |
| calcium | 4,15 % | 0,915 % | chromium | 100 ppm | 2616 ppm |
| natri | 2,36 % | 0,496 % | nickel | 75 ppm | 1,118 % |
| magnesium | 2,33 % | 9,56 % | đồng | 55 ppm | 133 ppm |
| kali | 2,09 % | 544 ppm | chì | 12,5 ppm | 2,61 ppm |
| titanium | 0,57 % | 442 ppm | vàng | 0,004 ppm | 0,150 ppm |

: Mười tám nguyên tố của vỏ lục địa và của một chondrite CI, tính theo khối lượng. Bảng đầy đủ nằm trong `data/E4/crust-and-chondrite`.

Trước khi đọc tiếp, hãy nhìn bảng một phút. *Ba nguyên tố nào lạ nhất?*

*Nickel* là một. Chondrite có nhiều nickel gấp 150 lần vỏ Trái Đất. *Vàng* là một, nhiều gấp 37 lần. *Lưu huỳnh* (sulfur) nhiều gấp 200 lần. Còn *sắt*, thứ ta tưởng rất phổ biến, trong vỏ Trái Đất chỉ còn một phần ba so với chondrite.

Bây giờ nhìn phía kia. *Kali* (potassium) trong vỏ nhiều hơn 38 lần, và *barium* nhiều hơn 176 lần. Vỏ Trái Đất có quá ít nguyên tố này và quá nhiều nguyên tố kia.

Vậy vỏ Trái Đất không phải là một mẫu công bằng của vật liệu xây dựng. Có thứ gì đó đã phân loại các nguyên tố, và đó không phải là ngẫu nhiên: sắt, nickel và vàng đã cùng nhau ra đi. Chương 2 tìm ra quy tắc. Lúc này chỉ cần một câu hỏi. *Chúng đã đi đâu?*

## Đếm khối lượng, hay đếm nguyên tử {#sec:wtc-mass-or-atoms}

Hãy kể với một người bạn rằng gần một nửa vỏ Trái Đất là oxygen, và người ấy có thể hỏi: một nửa khối lượng hay một nửa số nguyên tử? Hỏi như thế là phải, vì hai câu trả lời khác nhau.

::: example ex:wtc-mass-or-atoms (Bao nhiêu phần vỏ Trái Đất là oxygen?)
*Đổi các phần theo khối lượng thành các phần theo số nguyên tử.*

Lấy 100 g vỏ Trái Đất. Chia mỗi khối lượng cho khối lượng của một mol:

| | Khối lượng, g | Khối lượng mol, g/mol | Lượng chất, mol |
| :--- | ---: | ---: | ---: |
| O | 46,4 | 16,00 | 2,900 |
| Si | 28,15 | 28,09 | 1,002 |
| Al | 8,23 | 26,98 | 0,305 |
| Ca | 4,15 | 40,08 | 0,104 |
| Na | 2,36 | 22,99 | 0,103 |
| Fe | 5,63 | 55,85 | 0,101 |
| Mg | 2,33 | 24,31 | 0,096 |
| K | 2,09 | 39,10 | 0,053 |
| Ti | 0,57 | 47,87 | 0,012 |

Chín dòng này có 99,9 g và 4,676 mol. Tất cả các nguyên tố khác cộng lại chỉ được một phần mười gam, và ta bỏ chúng ra. Phần của oxygen theo số nguyên tử là

$$ \frac{\qty{2.900}{}}{\qty{4.676}{}} = \qty{0.620}{} . $$

Vậy vỏ Trái Đất có 46 phần trăm oxygen theo khối lượng và 62 phần trăm theo số nguyên tử. Sắt thì có 5,6 phần trăm theo khối lượng và chỉ 2,2 phần trăm theo số nguyên tử, vì nguyên tử sắt nặng.

*Kiểm tra.* Vỏ Trái Đất có 2,9 nguyên tử oxygen ứng với một nguyên tử silicon. Thạch anh có 2, mà đá còn có các kim loại khác nữa, và mỗi kim loại mang theo một ít oxygen. Vậy hơn 2 một chút là đúng.
:::

Bây giờ hãy làm như thế với cả tám nguyên tố, như trong @fig:wtc-eight.

::: figure fig:wtc-eight {fig=e4-01-crust-in-eight-elements width=1 interactive=crust-in-eight-elements}
Tám nguyên tố phổ biến nhất của vỏ Trái Đất, theo khối lượng và theo số nguyên tử. Trên trang web, bạn chuyển từ cách đếm này sang cách đếm kia, rồi sang chondrite.
:::

Không cách nào trong hai cách là "cách đúng". Hãy dùng khối lượng khi bạn cân và khi bạn lập phép cân bằng, vì khối lượng được bảo toàn. Hãy dùng số nguyên tử khi bạn hỏi một tinh thể được dựng thế nào. Và hãy ghi lại bạn đã dùng cách nào.

## Một giá trị chắc đến đâu? {#sec:wtc-how-sure}

Hãy nhìn lại bảng. Trong danh sách đầy đủ có ghi "thiếc, 2 ppm". Ai đã đo con số này? Không ai bỏ được cả vỏ Trái Đất vào cối xay. Có người đã lấy nhiều khối đá, nhờ phân tích, rồi tính trung bình. Có hai chỗ có thể sai: *ở phép phân tích* và *ở việc chọn đá*. Bộ sưu tập năm 1967 thành thật về cả hai, vì nó in sáu cột số cạnh nhau [@parker1967]. Trong @fig:wtc-two-columns, bạn thấy hai hàng của nó.

::: figure fig:wtc-two-columns {fig=e4-01-two-columns-one-crust width=1}
Thiếc và tungsten (wolfram) trong vỏ Trái Đất, theo năm tác giả, xếp theo năm công bố. Từ 1937 đến 1964 vỏ Trái Đất không thay đổi. Các phép phân tích thì có [@parker1967].
:::

*Phép phân tích.* Năm 1937, Goldschmidt cho 40 ppm với thiếc và 69 với tungsten. Năm 1964, Taylor cho 2 và 1,5. Như thế là chênh nhau 20 lần và 46 lần. Làm sao biết một phòng thí nghiệm làm việc có tốt không? Hãy gửi cùng một thứ bột cho nhiều phòng. Một khối granite ở Rhode Island đã được nghiền, và bột của nó được gửi đi. Với strontium trong bột ấy, năm 1951 bốn phòng thí nghiệm hàng đầu cho những con số từ 120 đến 900 ppm. Ngay cả sau năm 1954, các câu trả lời vẫn trải từ 200 đến 350 [@parker1967]. Mà chỉ cho một thứ bột! Vậy với các nguyên tố vết, một giá trị cũ có thể sai nhiều hơn hẳn những gì chữ số cuối của nó gợi ra.

*Việc chọn đá.* Với sắt, mọi cột nằm giữa 4,65 và 5,63 phần trăm. Chênh lệch này không chỉ do sai sót khi phân tích. Ở đây các tác giả không thống nhất về hỗn hợp. Taylor lấy một phần đá sẫm màu và một phần đá nhạt màu, còn Vinogradov lấy một phần và hai phần [@parker1967]. Đá sẫm màu có nhiều sắt hơn. Hai người đều có thể đo không sai chút nào mà vẫn ra hai lớp vỏ khác nhau.

Ta làm gì với điều đó? Ta lấy *một* cột, nói rõ tên nó, và nhớ rằng còn những cột khác. Với các nguyên tố phổ biến, ta sẽ tin hai chữ số. Với các nguyên tố vết, ta tin luỹ thừa của mười, và hầu như không tin hơn thế. Chừng ấy vẫn đủ. Con số 150 của nickel có thể là 100 hay 200, nhưng không bao giờ là 1.

::: check chk:wtc-percent-of-what
@fig:wtc-check-of-what cho bốn câu. Câu nào cũng thiếu một điều gì đó.

1. Nói xem mỗi câu thiếu gì.
2. Viết lại hai câu đầu cho đầy đủ, với các con số trong mục này.
3. 0,004 ppm vàng nhiều hơn hay ít hơn 0,004 phần trăm? Chênh nhau bao nhiêu lần?

::: figure fig:wtc-check-of-what {fig=e4-01-check-percent-of-what width=1}
Bốn câu, dùng cho câu tự kiểm tra.
:::
:::

Bây giờ bạn đọc được một bảng nguyên tố và nói được nó chắc đến đâu. Và bạn có một câu đố. Sắt, nickel và vàng của vật liệu xây dựng không có mặt trong những khối đá quanh bạn. *Ta lại biết một nơi đang giấu thứ gì đó rất nặng.*
