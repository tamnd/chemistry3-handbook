---
title: Đếm nguyên tử carbon
source: content/A2-structure-determination-by-spectroscopy/03-twin-peaks/04-count-the-carbons.md
source_hash: 31f13497
translator: agent:vi-2026-12
reviewed_by: ""
---

Các halogen thì nói to. Carbon thì nói thầm. Bên cạnh mỗi pic cao của một ion hữu cơ có một pic tí hon, chỉ nặng hơn một đơn vị, và rất dễ bị bỏ qua. Nó giữ một con số mà nhà hoá học nào cũng muốn có.

## Láng giềng nhỏ ở M+1 {#sec:twp-m-plus-one}

Cứ khoảng một trăm nguyên tử carbon thì có một nguyên tử ¹³C. Trong phân tử có một nguyên tử carbon, bản nặng rất hiếm. Trong phân tử có hai mươi nguyên tử carbon, nó có hai mươi chỗ để ngồi, nên bản nặng dễ gặp gấp hai mươi lần. F1 đã làm phép đếm này cho một chất (@ex:cha-carbon). Bây giờ nó trở thành một công cụ.

Hãy dùng @thm:twp-binomial với $n$ nguyên tử carbon và $d = 1$. Bước đầu tiên là
$$ \frac{\text{M+1}}{\text{M}} = n\,\frac{q}{p} = n \cdot \frac{\qty{0.0107}{}}{\qty{0.9893}{}} = \qty{0.0108}{}\,n. $$ {#eq:twp-carbon}

*Mỗi nguyên tử carbon thêm 1,08 phần trăm vào M+1.* Lấy chiều cao của M+1, tính theo phần trăm của M, chia cho 1,08, và bạn có số nguyên tử carbon (@fig:twp-m-plus-one).

::: figure fig:twp-m-plus-one {fig=a2-03-m-plus-one width=1}
Đường thẳng dùng để đếm. Nét đậm: M+1 theo phần trăm của M. Nó tăng 1,08 với mỗi nguyên tử carbon và cứ tăng mãi. Nét mảnh: chiều cao của M và M+1 như trong một phổ in ra, với pic cao nhất là 100. Ở chỗ hai nét mảnh cắt nhau, láng giềng vượt lên trên. Chỉ tính cho carbon.
:::

Các nguyên tố khác góp thêm rất ít. Mỗi nguyên tử nitơ cho 0,37 phần trăm, lưu huỳnh 0,79, còn hydrogen chỉ 0,012. Khi ước lượng lần đầu, bạn bỏ qua chúng. Nếu biết có ba nguyên tử nitơ thì bạn trừ đi 1,1 trước đã.

::: example ex:twp-six-carbons (Sáu nguyên tử carbon)
Sáu nguyên tử carbon phải cho $6 \times 1{,}08 = 6{,}5$ phần trăm. Trong bản ghi của benzene, $\ce{C6H6}$, khi pic 78 được gán 100 thì pic 79 là 6,58 [@empaei2025]. Đọc ngược lại: $6{,}58/1{,}08 = 6{,}1$, vậy có sáu nguyên tử carbon.

Phân tử thứ hai có M+1 ở mức 10,8 phần trăm. Đó là mười nguyên tử carbon, và $\ce{C10H8}$ có thể là một ứng viên.

Con số "mười" chắc đến đâu? Chiều cao sai một điểm thì gần như sai một nguyên tử carbon, vì 1 chia cho 1,08 là 0,92. Hãy xem chlorobenzene, $\ce{C6H5Cl}$, đo trên cùng thiết bị. M+1 của nó là 5,76 phần trăm, tức 5,3 nguyên tử carbon. Phân tử có sáu. Vì thế người đọc cẩn thận viết "năm hoặc sáu, có thể bảy", chứ không viết "năm".
:::

Benzene có thể gây ung thư. Chlorobenzene dễ bắt lửa và có hại khi hít phải [@pubchem2026]. Chúng tôi có hai bản ghi và không có cái bình nào.

Còn một giới hạn thứ hai. Tỉ lệ ¹³C không giống nhau trong mọi thứ có carbon. F1 dùng 1,06 phần trăm và cho độ không đảm bảo 0,06, còn chương này dùng 1,07 theo cái bảng mà chúng tôi lấy cho mọi nguyên tố. Với mười nguyên tử carbon, bạn không thấy khác gì. Với năm mươi nguyên tử, độ không đảm bảo của tỉ lệ đáng giá khoảng ba nguyên tử carbon. Vậy quy tắc này tốt cho phân tử nhỏ, còn với phân tử lớn nó chỉ nói "khoảng chừng".

## Khi láng giềng cao hơn {#sec:twp-overtake}

::: example ex:twp-hundred-carbons (Một trăm nguyên tử carbon)
Với $n = 100$, @eq:twp-carbon cho 108 phần trăm. M+1 *cao hơn* M! Gán cho pic cao nhất số 100 thì M là $100/1{,}082 = 92{,}5$. Ở đây ta chỉ tính các nguyên tử carbon.

M thấp không phải vì có gì trục trặc. Chiều cao của nó là xác suất để *cả* một trăm nguyên tử carbon đều nhẹ, và xác suất ấy là $0{,}9893^{100} = 0{,}341$. Chỉ một phần ba số phân tử không có ¹³C nào.
:::

Từ 93 nguyên tử carbon trở lên, ion hay gặp nhất không còn là ion nhẹ nhất. Một protein có hàng nghìn nguyên tử carbon. Ion nhẹ nhất của nó hiếm đến mức không ai tìm thấy pic, và người ta đọc khối lượng ở giữa ngọn đồi. Kéo thanh trượt của @fig:twp-slider, bạn sẽ thấy ngọn đồi hình thành.

::: figure fig:twp-slider {fig=a2-03-carbon-slider width=1 interactive=carbon-slider}
Bốn điểm dừng trên một thanh trượt đi từ 1 đến 120 nguyên tử carbon. Cụm pic bắt đầu bằng một cột có láng giềng nhỏ, và kết thúc bằng một ngọn đồi. Chỉ tính cho carbon.
:::

## Lưu huỳnh trong góc {#sec:twp-sulfur}

Bây giờ hãy bước thêm một bước sang phải. Với phân tử gồm C, H, N và O, M+2 rất nhỏ. Hai nguyên tử ¹³C cùng lúc là chuyện hiếm: với mười nguyên tử carbon, chúng cho 0,5 phần trăm. Mỗi nguyên tử oxygen cho 0,2 phần trăm nhờ ¹⁸O. Vậy nếu một phân tử nhỏ có 4 hoặc 5 phần trăm ở M+2 thì bên trong phải có thứ khác.

::: example ex:twp-sulfur (Carbon oxide sulfide)
Bản ghi của carbon oxide sulfide, $\ce{COS}$, có các chiều cao 100; 1,91 và 4,70 ở 60, 61 và 62 [@empaei2025]. Hãy cộng những gì cái bảng ở @sec:twp-shares cho phép.

- M+1: ¹³C 1,08; ³³S 0,79 và ¹⁷O 0,04, cộng lại là 1,91.
- M+2: ³⁴S 4,47 và ¹⁸O 0,21, cộng lại là 4,68.

Cả hai đều khớp. Ở đây chỉ có quy tắc của carbon bị dẫn sai đường: 1,91 chia cho 1,08 cho hai nguyên tử carbon, mà thật ra chỉ có một. Lưu huỳnh cũng góp vào M+1.
:::

::: figure fig:twp-sulfur {fig=a2-03-sulfur-in-the-corner width=1}
Carbon oxide sulfide. Bên trái: ba cột trên thang quen thuộc. Bên phải: hai cột nhỏ dưới kính lúp, và những gì làm nên chúng. Số liệu đo: Empa, bản ghi MSBNK-Empa_Air_Pollution-EAP__COS của MassBank, CC BY; chúng tôi vẽ lại các cột từ danh sách.
:::

Khí này độc khi hít phải và rất dễ bắt lửa [@pubchem2026]. Trong một phổ thì nó là thầy giáo tốt, vì các chữ số thập phân của nó cũng kể đúng chuyện ấy. Pic ở 62 đứng cao hơn pic ở 60 đúng 1,9958 u. Bước từ ³²S đến ³⁴S là 1,9958 u. Hai ¹³C sẽ cho 2,0067 u, còn một ¹⁸O sẽ cho 2,0042 u. Thiết bị tốt thấy được chỗ khác nhau này, và khi ấy cả chiều cao lẫn khối lượng đều nói: lưu huỳnh.

Nhưng hãy cẩn thận với phân tử lớn. Hai nguyên tử ¹³C cho
$$ \frac{\text{M+2}}{\text{M}} = \frac{n(n-1)}{2}\cdot \qty{0.0108}{}^2. $$ {#eq:twp-two-heavy}
Với 10 nguyên tử carbon, tỉ số này là 0,5 phần trăm, với 20 là 2,2, và với 28 là 4,4: bằng một nguyên tử lưu huỳnh. Vì thế trước hết bạn đọc số nguyên tử carbon từ M+1. Rồi bạn tính xem chúng cho bao nhiêu ở M+2, và chỉ phần còn dư mới được nói thay cho lưu huỳnh.

::: check chk:twp-count-carbons
@fig:twp-check-carbons có hai nhóm pic không có halogen nào.

1. Ở mỗi nhóm, bạn đọc ra bao nhiêu nguyên tử carbon?
2. Nếu mỗi chiều cao chính xác đến một điểm thì bạn có thể sai bao nhiêu?
3. Nhóm B có 5,9 phần trăm ở M+2. Các nguyên tử carbon giải thích được bao nhiêu trong số đó? Còn phần dư thì sao?
:::

::: figure fig:twp-check-carbons {fig=a2-03-check-count-carbons width=1}
Hai nhóm pic cho @chk:twp-count-carbons. Các cột nhỏ được vẽ thêm một lần nữa, cao gấp mười. Nhóm A đo được: Empa, bản ghi MSBNK-Empa_Air_Pollution-EAP__BENZENE của MassBank, CC BY; chúng tôi vẽ lại các cột từ danh sách. Nhóm B được tính cho một công thức có ghi trong phần lời giải.
:::
