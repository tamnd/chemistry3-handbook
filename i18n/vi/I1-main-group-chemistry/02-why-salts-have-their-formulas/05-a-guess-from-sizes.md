---
title: Đoán từ kích thước
source: content/I1-main-group-chemistry/02-why-salts-have-their-formulas/05-a-guess-from-sizes.md
source_hash: 4095519b
translator: agent:vi-2026-12
reviewed_by: ""
---

Một người bạn đưa cho bạn một công thức, $\ce{CaCl2}$, và không nói thêm lời nào. Không tinh thể, không tia X, không kiểu mạng. Nó giữ chặt đến đâu? Nếu trả lời được câu này mà chỉ sai vài phần trăm, bạn có thể thử bất cứ muối nào người ta viết ra được trên giấy.

Nghe như đòi hỏi quá nhiều. Nhưng hãy nhìn lại chiếc thang và bảng các kiểu mạng lần nữa. Trong đó có hai gợi ý.

## Hai điều có thật và một công thức ngắn {#sec:cyc-short-formula}

Gợi ý thứ nhất: hãy chia hằng số Madelung cho số ion trong công thức, và mọi kiểu mạng trông giống nhau. Trong Mục 2.3, chúng ta tìm được 0,87; 0,88; 0,82 và 0,84. Một kiểu mạng chưa biết chắc cũng không cách xa những số này.

Gợi ý thứ hai: cái ngoặc $(1 - 1/n)$ lúc nào cũng gần 1. Với $n$ từ 5 đến 12, nó chạy từ 0,80 đến 0,92. Mà ion to thì có $n$ lớn hơn. Vậy ta có thể viết một cái ngoặc chỉ cần biết khoảng cách.

Anatoli Kapustinskii gộp cả hai gợi ý vào một công thức. Ông lấy một hằng số duy nhất cho mọi kiểu mạng, và thay khoảng cách bằng tổng kích thước của hai ion [@libretextskapustinskii2026]. @fig:cyc-guess-without-a-structure cho thấy còn lại những việc gì: đếm số ion, nhân các điện tích, cộng hai kích thước.

::: figure fig:cyc-guess-without-a-structure {fig=i1-02-guess-without-a-structure width=1}
Tất cả những gì công thức ngắn đòi hỏi. Với CaCl₂: ba ion, các điện tích 2 và 1, các kích thước 104 và 180 pm.
:::

::: model mod:cyc-kapustinskii (Công thức ngắn của Kapustinskii) {lean="none: một công thức chỉnh cho khớp với các tinh thể đã đo, không phải định luật"}
Một đơn vị công thức có $\nu$ ion với các điện tích $z_+$ và $z_-$, và $r$ là tổng kích thước của hai ion. Khi đó
$$ E_\mathrm{latt} \approx \qty{121380}{kJ.pm/mol} \times \frac{\nu\,\lvert z_+z_-\rvert}{r}\left(1 - \frac{\qty{34.5}{pm}}{r}\right). $$ {#eq:cyc-kapustinskii}
Đây là một công thức chỉnh cho khớp. Với các muối từ lithium đến rubidium, nó cho kết quả nhỏ hơn 2 đến 5 phần trăm, và với các muối của caesium là 8 phần trăm. Với các fluoride và chloride từ magnesium đến barium, nó đúng trong vòng 2 phần trăm.
:::

Hằng số ấy không có gì bí ẩn. Nó là $C$ nhân với một nửa hằng số Madelung của muối mỏ: $138\,935 \times 0{,}874 = 121\,400$. Vậy công thức coi mọi tinh thể như thể đều là muối mỏ. Số 34,5 pm đứng thay cho lực đẩy. Với muối ăn, $34{,}5/282$ là 0,122, như thể $n$ bằng 8,2.

## Các kích thước từ đâu ra? {#sec:cyc-sizes}

Tia X đo khoảng cách từ hạt nhân đến hạt nhân, chứ không đo kích thước. P1 đã cho thấy khoảng cách trong bốn tinh thể có thể cắt thành các kích thước nếu ta thoả thuận trước một trong số đó, 133 pm cho $\ce{F-}$ (@der:pul-ionic-radii). Từ đó chúng ta đi tiếp và cắt thêm nhiều tinh thể nữa. $\ce{KBr}$ cho kích thước của $\ce{Br-}$, $\ce{CaF2}$ cho kích thước của $\ce{Ca^2+}$, và cứ thế.

| Ion | pm | Ion | pm | Ion | pm |
| --- | --: | --- | --: | --- | --: |
| $\ce{Li+}$ | 68 | $\ce{Mg^2+}$ | 74 | $\ce{F-}$ | 133 |
| $\ce{Na+}$ | 99 | $\ce{Ca^2+}$ | 104 | $\ce{Cl-}$ | 180 |
| $\ce{K+}$ | 134 | $\ce{Sr^2+}$ | 118 | $\ce{Br-}$ | 196 |
| $\ce{Rb+}$ | 149 | $\ce{Ba^2+}$ | 135 | $\ce{I-}$ | 219 |
| $\ce{Cs+}$ | 177 | | | $\ce{O^2-}$ | 137 |

Những con số như thế có ý nghĩa gì không? Hãy thử chúng ở chỗ chúng chưa được dùng đến. Với $\ce{NaBr}$, chúng dự báo $99 + 196 = 295$ pm, và số đo là 298,9. Với $\ce{RbI}$ là 368 so với 367. Tốt.

Với $\ce{LiCl}$, chúng dự báo 248, còn tinh thể có 257. Vậy là trượt 9 pm, nhiều nhất trong bảng của chúng ta. @fig:cyc-chlorides-touch cho thấy vì sao. Ion lithium nhỏ đến nỗi các ion chloride chạm *lẫn nhau* trước khi chạm vào nó. Nó lắc lư trong hốc của mình. Nhưng nếu thế thì khoảng cách giữa hai ion chloride phải gấp đôi kích thước của $\ce{Cl-}$. Trong $\ce{LiCl}$, khoảng cách ấy là $\sqrt2 \times 257{,}0 = \qty{363}{pm}$, và một nửa là 182 pm. Bảng của chúng ta ghi 180. Hai con đường khác nhau dẫn đến gần như cùng một kích thước, và đó là bằng chứng tốt nhất cho thấy ý tưởng về kích thước ion có phần đúng.

::: figure fig:cyc-chlorides-touch {fig=i1-02-chlorides-touch width=1}
Một lớp của KCl và một lớp của LiCl, đúng tỉ lệ. Trong KCl, các ion trái dấu chạm nhau. Trong LiCl, các ion chloride chạm nhau, còn ion lithium thì thừa chỗ.
:::

::: example ex:cyc-calcium-chloride (Công thức của người bạn)
Với $\ce{CaCl2}$, ta có $\nu = 3$, $\lvert z_+z_-\rvert = 2$ và $r = 103{,}5 + 180{,}3 = \qty{283.8}{pm}$. Vậy
$$ E_\mathrm{latt} \approx \qty{121380}{} \times \frac{3 \times 2}{\qty{283.8}{}} \times \left(1 - \frac{\qty{34.5}{}}{\qty{283.8}{}}\right) = 2566 \times \qty{0.878}{} = \qty{2254}{kJ/mol}. $$
Chiếc thang của $\ce{CaCl2}$ có 2255. Sát đến thế là nhờ may mắn. Với $\ce{MgCl2}$, công thức cho 2478, còn chiếc thang cho 2524.
:::

Với muối ăn, giờ bạn có nhiều hơn một ước tính, nên hãy phân biệt chúng cho rõ. Born và Landé cho 753, với $n = 8$ và khoảng cách đo được. Công thức ngắn cho 756 với cùng số đo 282,0 pm ấy. Với tổng của hai kích thước, 279,0 pm, nó cho 762. Chiếc thang đứng ở 787, và không ước tính nào đến gần nó hơn 3 phần trăm.

Bây giờ hãy quay lại thứ muối không hề có. Trong Mục 2.2, mạng của nó là đi vay. Lần này hãy hỏi công thức ngắn xem $\ce{Na^2+}$ phải nhỏ đến đâu. Muốn đạt 4711 kJ/mol mà $\ce{NaCl2}$ cần, $r$ phải là 103 pm. Nhưng riêng ion chloride đã có 180. Ngay cả một ion $\ce{Na^2+}$ không có chút kích thước nào cũng không đủ. Vậy phán quyết vẫn đứng vững mà không cần vay ai.

## Điện tích trước, kích thước sau {#sec:cyc-charge-first}

Cái gì làm cho một tinh thể bền chặt? @fig:cyc-small-and-charged đặt các mạng đã đo của halide thuộc hai nhóm vào một hình. Chúng nằm trên hai đường cong. Trên cùng một đường, ion nhỏ hơn thì giữ chặt hơn. Nhưng bước nhảy từ đường này sang đường kia lớn hơn mọi điều mà kích thước làm được.

::: figure fig:cyc-small-and-charged {fig=i1-02-small-and-charged width=1}
Năng lượng mạng lưới theo khoảng cách giữa các láng giềng. Bên dưới là những muối có ion mang một điện tích. Bên trên là những fluoride có ion kim loại mang hai điện tích. Các đường là công thức ngắn. Với các fluoride, khoảng cách là tổng của hai kích thước. Số liệu: [@wagman1982; @swanson1953a; @swanson1955a] và các khoảng cách của Mục 2.4.
:::

Bạn thấy được điều ấy trong @eq:cyc-kapustinskii. Từ $\ce{CsI}$ đến $\ce{LiF}$, khoảng cách rút từ 396 xuống 201 pm, gần một nửa. Như thế được hệ số 1,7. Gấp đôi cả hai điện tích thì được ngay 4. Vậy khi so hai muối, hãy nhìn điện tích trước, rồi đến số ion, rồi mới đến kích thước. Theo cách này, bạn xếp được tám chất rắn mà chỉ tính nhẩm:

$$ \ce{CsI} < \ce{KBr} < \ce{NaCl} < \ce{LiF} < \ce{BaCl2} < \ce{CaCl2} < \ce{CaF2} < \ce{MgO}. $$

Công thức cho chúng 560, 659, 762, 999, 2054, 2254, 2630 và 3855 kJ/mol. Bảy chất đầu khớp với chiếc thang của chúng trong vòng 8 phần trăm. Chất cuối cùng thì không kiểm tra được bằng thang, vì không ai đo được $\ce{O^2-}$ tự do.

## Nó dùng để làm gì? {#sec:cyc-melting}

Không nhiệt kế nào chỉ được năng lượng mạng lưới, nhưng nhiệt kế chỉ được lúc một tinh thể nóng chảy. Trong chất nóng chảy, các ion rời chỗ được, tuy vẫn ở sát nhau, nên nóng chảy chỉ tốn một phần nhỏ của năng lượng mạng lưới. Dù vậy, thứ tự vẫn có thể được giữ. @fig:cyc-melting-follows-lattice có bốn muối của natri. Từ fluoride đến iodide, mạng yếu dần, và nhiệt độ nóng chảy giảm từ 1269 xuống 933 K [@janaf2026].

::: figure fig:cyc-melting-follows-lattice {fig=i1-02-melting-follows-lattice width=0.9}
Nhiệt độ nóng chảy của bốn muối natri theo năng lượng mạng lưới của chúng. Số liệu: [@janaf2026; @wagman1982].
:::

Bốn điểm thẳng hàng chưa phải là một định luật. Thứ tự ấy đúng nhất bên trong một họ nhỏ như thế, nơi chỉ có một thứ thay đổi. Giữa các họ thì còn nhiều thứ khác cũng quan trọng.

## Một quy tắc chỉ đúng một nửa {#sec:cyc-size-ratio}

Có các kích thước rồi, ta dễ muốn hỏi thêm. Chúng có dự báo được cả *kiểu mạng* không? Có một quy tắc cũ cho việc này. Hãy nghĩ đến những quả bóng. Một quả nhỏ nằm giữa những quả lớn thì chạm bốn quả, to hơn một chút thì chạm sáu, và to gần bằng nhau thì chạm tám. Hình học cho các giới hạn của tỉ số nhỏ trên lớn: đến 0,414 là bốn láng giềng, đến 0,732 là sáu, và trên nữa là tám.

Đó là một ý hay, với một dự báo rõ ràng. @fig:cyc-size-ratio-map thử nó với 17 muối của các kim loại kiềm.

::: figure fig:cyc-size-ratio-map {fig=i1-02-size-ratio-map width=1}
Tỉ số của hai kích thước cho 17 muối, và kiểu mạng mà mỗi muối thật sự có. Điểm nằm trong dải nào thì quy tắc dự báo số láng giềng ghi ở dải ấy. Chấm đặc là nghe theo quy tắc, chấm rỗng là không.
:::

Nó đúng cho 10 trong 17 muối. Năm muối đáng lẽ có tám láng giềng thì lại có sáu, và hai muối đáng lẽ có bốn thì cũng có sáu. Một sách giáo khoa cũng nói thế về quy tắc này: với những muối ấy nó đúng khoảng một nửa [@libretextsradius2026]. Vì sao nó trượt nhiều như vậy? Bạn đã biết lí do. Hằng số Madelung của sáu và của tám láng giềng chênh nhau chưa đến một phần trăm. Khi phần được thua nhỏ như thế thì những điều nhỏ quyết định, chẳng hạn lực đẩy giữa các ion cùng dấu hay những đám mây nghiêng. Một quy tắc về các quả bóng không nhìn thấy chúng.

Thất bại này dạy ta một điều về các mô hình. Ước tính *năng lượng* thì tốt, vì nó cộng hàng triệu lực hút. Dự báo *kiểu mạng* thì kém, vì nó treo trên hiệu nhỏ của hai số lớn.

Thế còn những ion không phải quả bóng, như sulfate (sunfat) hay một ion có đuôi dài? Chúng không có kích thước nào để tra. Nhưng chúng chiếm chỗ, và thể tích của một đơn vị công thức có thể thay cho khoảng cách. Với ý này, một nhóm nghiên cứu năm 1999 đã giải thích vì sao một muối mà người ta từng thử làm lại không hình thành [@jenkins1999].

::: figure fig:cyc-check-rank-four {fig=i1-02-check-rank-four width=1}
Dùng cho phần tự kiểm tra: bốn tinh thể, vẽ đúng tỉ lệ, kèm điện tích của các ion.
:::

::: check chk:a-guess-from-sizes
1. Hãy xếp bốn chất rắn ở @fig:cyc-check-rank-four theo năng lượng mạng lưới, không dùng máy tính. Mỗi bước nêu một lí do.
2. Hãy ước tính năng lượng mạng lưới của $\ce{SrCl2}$ bằng @eq:cyc-kapustinskii và bảng kích thước.
3. Không thể đo riêng kích thước của một ion. Cái gì đo được, và cái gì là thoả thuận?
4. Quy tắc tỉ số kích thước trượt ở $\ce{KF}$, muối có hai ion to bằng nhau. Nó dự báo điều gì, và vì sao xét về năng lượng thì sai lầm ấy nhỏ?
:::

Cho đến giờ, mỗi lần trượt chỉ vài phần trăm, luôn lệch về một phía, và chúng ta chấp nhận được. Bây giờ đến một ion kim loại to bằng ion sodium và mang điện tích như ion sodium. Các muối của nó trượt xa gấp ba.
