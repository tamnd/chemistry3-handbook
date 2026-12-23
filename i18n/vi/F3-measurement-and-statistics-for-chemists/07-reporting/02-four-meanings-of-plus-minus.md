---
title: Bốn nghĩa của dấu cộng trừ
source: content/F3-measurement-and-statistics-for-chemists/07-reporting/02-four-meanings-of-plus-minus.md
source_hash: 9e022a67
translator: agent:vi-2026-12
reviewed_by: ""
---

Trên một bình định mức có dòng "100 mL ± 0,10 mL". Một bài báo viết "5,3 ± 0,3 mmol/L". Giấy chứng nhận của một mẫu chuẩn ghi "2,4 ± 0,4 mg/kg". Cả ba có cùng một dấu. Nhưng con số sau dấu ấy mỗi lần trả lời một câu hỏi khác, và nếu bạn coi chúng như nhau, kết quả của bạn sẽ sai đi một số lần mà bạn không thấy được.

## Một dấu và bốn câu hỏi {#sec:rep-one-sign}

Phần lớn các dấu ± bạn gặp trong hoá học thuộc một trong bốn loại ở @fig:rep-four-meanings.

*Một số đọc nằm cách trung bình bao xa?* Đây là độ lệch chuẩn $s$. Nó mô tả một phương pháp hay một đám đông mẫu. Lấy thêm số đọc không làm nó nhỏ đi.

*Trung bình được biết rõ đến đâu?* Đây là độ không đảm bảo đo chuẩn $u$. Với một trung bình đơn giản, nó là $s/\sqrt{N}$, và nhỏ đi khi bạn đo tiếp. Trong các trường hợp khác, nó đến từ bảng thành phần ở Chương 5.

*Giá trị nằm ở đâu, nếu tôi muốn hầu như lần nào cũng đúng?* Khi đó có người đã lấy $u$ rồi cố ý nới rộng ra, gấp hai lần hoặc cỡ ấy.

*Nhà sản xuất hứa điều gì?* Thể tích của bình nằm giữa 99,90 và 100,10 mL, nếu không thì bình đã không được phép rời nhà máy. Đây là một giới hạn. Nó không nói gì về chỗ của giá trị ở giữa hai đầu.

::: figure fig:rep-four-meanings {fig=f3-07-four-meanings width=1}
Bốn hình ảnh đằng sau cùng một dấu. Phần tô màu là bề rộng mà dấu ± cho biết. (a) Độ phân tán của từng số đọc. (b) Trung bình của bốn số đọc, và độ không đảm bảo đo chuẩn của nó. (c) Vẫn trung bình ấy, với khoảng rộng gấp đôi. (d) Hai giới hạn của nhà sản xuất, mọi giá trị ở giữa có khả năng như nhau.
:::

Loại thứ ba cần một cái tên, vì nó đứng trên phần lớn các giấy chứng nhận.

::: definition def:rep-coverage (Độ không đảm bảo đo mở rộng) {lean="none: một định nghĩa, không có gì để chứng minh"}
Hãy nhân một độ không đảm bảo đo chuẩn $u$ với một số $k$ do bạn chọn, bạn được [độ không đảm bảo đo mở rộng]{.idx}
$$ U = k\,u. $$ {#eq:rep-coverage}
Số $k$ là **hệ số phủ**. Nó thường nằm giữa 2 và 3.
:::

Số 2 từ đâu ra? Nếu các sai số theo hình chuông và $u$ được biết rõ, thì khoảng $x \pm 2u$ chứa giá trị thật trong chừng 95 trên 100 trường hợp (@mod:sca-bell). Bản hướng dẫn cũng nói vậy, và thêm rằng $k = 3$ cho chừng 99 [@jcgm2008, 6.3.3]. Cả hai con số đều hỏng khi $u$ đến từ ba hay bốn số đọc. Mục sau sẽ sửa chỗ này.

Chữ $U$ viết hoa không cho biết điều gì mới về phép đo. Nó chứa cùng thông tin như $u$, chỉ được kéo giãn ra. Vậy dùng nó để làm gì? Vì người đọc. Nhà hoá học tính tiếp thì cần $u$, vì bình phương của các độ không đảm bảo đo chuẩn mới cộng lại được. Khách hàng hỏi "trong này có ít hơn 0,5 không?" thì cần một khoảng đúng trong phần lớn trường hợp. Với khách hàng, $U$ là con số trung thực hơn.

## Trở về một lần độ không đảm bảo đo chuẩn {#sec:rep-back-to-u}

Muốn tính với con số của người khác, trước hết hãy đưa tất cả về cùng một loại. Loại ấy là $u$, và @fig:rep-back-to-u chỉ cách làm cho ba dòng ở trên.

::: example ex:rep-back-to-u (Ba con số từ ba nơi)
Tìm độ không đảm bảo đo chuẩn đằng sau từng dòng trong ba dòng ở đầu mục này.

1. *Cái bình, 100 mL ± 0,10 mL.* Đây là giới hạn $a = 0{,}10$ mL về mỗi phía. Nếu mọi giá trị giữa hai giới hạn có khả năng như nhau, thì cái bình giống như một cái cân có bước rộng bằng cả khoảng, $d = 2a$, và @eq:val-step cho
$$ u = \frac{2a}{\sqrt{12}} = \frac{a}{\sqrt{3}} = \qty{0.058}{mL}. $$
Một nhà sản xuất nhắm vào điểm giữa thì làm ra nhiều bình ở gần giữa hơn ở mép. Nếu bạn tin như thế, hình tam giác hợp hơn, và nó cho $a/\sqrt{6} = 0{,}041$ mL. @fig:rep-flat-or-triangle có cả hai hình. Không có chứng minh cho cách chọn nào. Hãy nói rõ bạn đã chọn cách nào.
2. *Giấy chứng nhận, 2,4 ± 0,4 mg/kg.* Trang sau của nó ghi "độ không đảm bảo đo mở rộng, $k = 2$". Vậy $u = 0{,}4/2 = 0{,}2$ mg/kg.
3. *Bài báo, 5,3 ± 0,3 mmol/L.* Dưới bảng có dòng "trung bình ± độ lệch chuẩn, $N = 9$". Vậy 0,3 là độ phân tán của từng kết quả, và trung bình có $u = 0{,}3/\sqrt{9} = 0{,}1$ mmol/L.

Không con số nào trong ba con số dùng được ngay như nó đứng.
:::

::: figure fig:rep-flat-or-triangle {fig=f3-07-flat-or-triangle width=1}
Hai điều có thể tin về cùng một cái bình 100 mL ± 0,10 mL, trên một thang tính bằng mL. (a) Mọi thể tích giữa hai giới hạn có khả năng như nhau, và một độ không đảm bảo đo chuẩn là 0,058 mL. (b) Phần lớn các bình nằm gần giữa, và nó là 0,041 mL. Phần tô màu trải ra mỗi phía một độ không đảm bảo đo chuẩn.
:::

::: figure fig:rep-back-to-u {fig=f3-07-back-to-u width=1}
Ba nơi, ba cách trở về độ không đảm bảo đo chuẩn. Những chữ bạn cần đứng cạnh con số, ở trang sau hoặc dưới bảng. Cái bình, giấy chứng nhận và bảng số là do chúng tôi vẽ.
:::

Lần nào cách trở về cũng cần một hai chữ không đứng cạnh dấu ±. Với bài báo bạn còn cần hai điều, là loại và số lượng số đọc. Nếu thiếu chúng thì sao? @fig:rep-same-number lấy một dòng, 10,0 ± 0,6, và đọc nó theo bốn cách. Đáp số lớn nhất gấp ba lần đáp số nhỏ nhất.

::: figure fig:rep-same-number {fig=f3-07-same-number width=0.85}
"10,0 ± 0,6" có thể có những nghĩa nào. Mỗi thanh là độ không đảm bảo đo chuẩn của trung bình, suy từ một cách đọc dấu ±. Với thanh đầu, số lượng số đọc là 9.
:::

Nhìn con số, bạn không tìm ra được cách đọc nào đúng. Xem độ lớn có thể giúp: nếu một phương pháp dùng cân tốt mà ghi "± 5 phần trăm" thì khó là độ không đảm bảo của một trung bình. Nhưng đó là đoán. Bạn có thể viết thư hỏi các tác giả, và nếu họ không trả lời, hãy nói trong báo cáo của bạn rằng bạn đã hiểu theo nghĩa nào và nghĩa kia sẽ làm thay đổi điều gì.

## Bạn nên viết thế nào {#sec:rep-what-to-write}

Chỉ cần nửa câu là người đọc của bạn khỏi mọi rắc rối ấy. Ở đây Bản hướng dẫn có một lời khuyên bất ngờ. Nó nói nên tránh dấu ± mỗi khi có thể đối với độ không đảm bảo đo chuẩn, vì quá nhiều người đọc tưởng đó là một khoảng rộng gần như chắc chắn [@jcgm2008, 7.2.2]. Nó thích dấu ngoặc hơn, hoặc một dòng như "$m = 2{,}3001$ g với $u = 0{,}0009$ g".

Dấu ấy sẽ không biến mất, và trong sách này chúng tôi cũng dùng nó. Nhưng chúng tôi không bao giờ để nó đứng mà thiếu nghĩa. Dưới đây là một mẫu câu cho mỗi người trong ba nhà hoá học ở đầu chương:

1. "Các lần cân phân tán với độ lệch chuẩn 0,0018 g ($N = 4$)."
2. "Trung bình là 2,3001(9) g, trong ngoặc là độ không đảm bảo đo chuẩn từ bốn lần cân."
3. "Trung bình là 2,3001 ± 0,0029 g. Khoảng này được dựng để chứa trung bình của vô số lần cân trong 95 trên 100 trường hợp như vậy ($N = 4$, $k = 3{,}18$)."

Hãy đọc lần lượt cả ba. Cuộc cãi nhau không còn nữa. Không ai nghĩ người thứ hai làm tốt hơn người thứ nhất. Mỗi dòng nói rõ đã làm gì, và từ dòng nào bạn cũng tính ra được hai dòng kia (@fig:rep-three-lines-one-story).

::: figure fig:rep-three-lines-one-story {fig=f3-07-three-lines-one-story width=1}
Ba con số sau dấu ± vẽ thành độ dài, tất cả theo một tỉ lệ, và các bước đi giữa chúng. Với $N = 4$, bước nào cũng đi được theo cả hai chiều.
:::

Nếu một báo cáo chỉ có chỗ cho một con số, hãy lấy độ không đảm bảo đo chuẩn và cho biết $N$. Mọi thứ khác suy ra từ hai con số ấy.

::: check chk:four-meanings
1. Bản hướng dẫn có ví dụ này cho một khối lượng: "(100,02147 ± 0,00079) g", với $k = 2{,}26$ [@jcgm2008, 7.2.4]. Độ không đảm bảo đo chuẩn là bao nhiêu?
2. Một nhiệt kế được bán với dòng "± 0,5 °C". Đây là loại nào trong bốn loại, và bạn lấy $u$ nào?
3. Bạn cân 25 viên thuốc. Một người bạn hỏi: "Các viên thuốc khác nhau bao nhiêu?" Người thứ hai hỏi: "Trung bình một viên thuốc nặng bao nhiêu?" Trong mỗi câu trả lời, số nào đứng sau dấu ±?
4. Một bảng ghi 12 ± 3 mg/L và không nói gì thêm. Độ không đảm bảo đo chuẩn có thể nằm giữa hai giá trị nào, nếu số 3 thuộc một trong bốn loại và có nhiều nhất 9 số đọc?
:::

Mỗi lần muốn một khoảng đúng "95 trên 100", ta đều cần một $u$ biết rõ. Rayleigh có bốn lần cân. Vậy $k$ bằng 2 còn đáng giá gì?
