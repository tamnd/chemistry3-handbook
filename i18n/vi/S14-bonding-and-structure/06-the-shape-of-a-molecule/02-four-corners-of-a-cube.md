---
title: Bốn đỉnh của một hình lập phương
source: content/S14-bonding-and-structure/06-the-shape-of-a-molecule/02-four-corners-of-a-cube.md
source_hash: e8873c0d
translator: agent:vi-2026-12
reviewed_by: ""
---

Methane có bốn nhóm quanh nguyên tử carbon của nó. Trên giấy, cách tốt nhất cho bốn vạch là một chữ thập, với 90° giữa hai hàng xóm. Nhưng phân tử đâu có sống trên giấy.

## Rời khỏi tờ giấy {#sec:shp-off-the-paper}

@fig:shp-balloons-two-three-four có câu trả lời cho câu hỏi ở đầu chương. Hai quả bóng làm thành một đường thẳng. Ba quả làm thành một tam giác phẳng. Bốn quả thì không chịu nằm phẳng. Chúng rời khỏi mặt phẳng, và câu trả lời là B: một quả lên trên, và ba quả như chân của một cái ghế đẩu.

::: figure fig:shp-balloons-two-three-four {fig=s14-06-balloons-two-three-four width=1}
Hai, ba và bốn quả bóng bay cùng cỡ, buộc lại với nhau ở một điểm. Đây là hình vẽ từ những vị trí được tính ra, không phải ảnh chụp.
:::

Vì sao cách này tốt hơn chữ thập? Trong @fig:shp-cross-against-tetrahedron, hãy nhìn một nhóm và tìm hàng xóm gần nhất của nó. Trong chữ thập, hàng xóm ấy cách 90°. Phía trên và phía dưới mặt phẳng có chỗ trống mà không ai dùng. Nếu hai nhóm ngả lên trên và hai nhóm ngả xuống dưới, mọi góc giữa các hàng xóm đều lớn lên. Chúng dừng lại ở 109,5°, và lúc này cả sáu góc bằng nhau.

::: figure fig:shp-cross-against-tetrahedron {fig=s14-06-cross-against-tetrahedron width=1}
Bốn nhóm trong một chữ thập phẳng, và bốn nhóm trong không gian. Bên dưới mỗi hình là góc đến hàng xóm gần nhất. Trong không gian, góc ấy lớn hơn.
:::

::: definition def:shp-tetrahedral (Dạng tứ diện) {lean="none: tên gọi của một hình dạng"}
Một phân tử có **dạng tứ diện** khi bốn nguyên tử đứng quanh một nguyên tử thứ năm, ở các đỉnh của một hình tứ diện. *[Hình tứ diện]{.idx}* là một khối có bốn đỉnh và bốn mặt là những tam giác bằng nhau. Góc giữa hai liên kết là 109,5°.
:::

## Hình lập phương trên bàn của bạn {#sec:shp-the-cube}

Một hình tứ diện thì khó hình dung, còn một hình lập phương thì dễ. Vậy hãy nhờ hình lập phương giúp. Hãy nhìn @fig:shp-cube-with-four-corners. Bắt đầu ở một đỉnh và chấm một chấm ở đó. Đi chéo qua một mặt đến đỉnh đối diện của mặt ấy, và chấm một chấm nữa. Cứ làm như vậy, cho đến khi không gặp đỉnh nào mới. Bạn có bốn chấm, và còn bốn đỉnh trống.

::: figure fig:shp-cube-with-four-corners {fig=s14-06-cube-with-four-corners width=1}
Bên trái, một hình lập phương có bốn đỉnh được đánh dấu. Không có hai đỉnh nào trong số đó chung một cạnh. Bên phải, cũng hình lập phương ấy với các đoạn nối giữa những đỉnh đã đánh dấu: một hình tứ diện.
:::

Mỗi đỉnh được đánh dấu cách ba đỉnh kia đúng một đường chéo của mặt. Vậy cả sáu khoảng cách giữa các chấm bằng nhau. Hãy đặt một nguyên tử carbon vào giữa hình lập phương và một H vào mỗi chấm, và bạn có methane.

Khối ấy cũng làm được từ một mảnh giấy. @fig:shp-net-of-a-tetrahedron cho thấy cách làm: một tam giác lớn, với những đoạn nối trung điểm các cạnh của nó. Ba tam giác bên ngoài gập lên, và ba đỉnh của chúng gặp nhau. Bài thực hành ở @sec:which-angles-do-balloons-choose lấy góc của hình tứ diện này làm một cái dưỡng đo góc.

::: figure fig:shp-net-of-a-tetrahedron {fig=s14-06-net-of-a-tetrahedron width=1}
Từ một tam giác phẳng đến một hình tứ diện. Các nét đứt là nếp gập. Mọi cạnh dài bằng nhau.
:::

## Con số 109,5° từ đâu ra {#sec:shp-where-the-angle-comes-from}

Phần lớn sách đưa ra con số này mà không nói vì sao. Bạn có thể tìm ra nó bằng một hình lập phương và một cái máy tính bỏ túi.

::: example ex:shp-the-angle (Góc ở giữa một hình lập phương)
Hãy lấy một hình lập phương có cạnh dài 1. Carbon ở giữa, và H đứng ở bốn đỉnh được đánh dấu. @fig:shp-three-lengths-in-a-cube cho thấy ba độ dài mà ta cần.

*Từ H đến H.* Hai đỉnh nằm chéo nhau qua một mặt. Mặt ấy là hình vuông có cạnh 1. Vậy khoảng cách là $\sqrt{1^2 + 1^2} = 1{,}414$.

*Từ C đến H.* Đó là một nửa của đoạn dài xuyên qua hình lập phương, từ một đỉnh đến đỉnh đối diện. Đoạn dài ấy là $\sqrt{1^2 + 1^2 + 1^2} = 1{,}732$, và một nửa của nó là 0,866.

*Tam giác.* Vậy C và hai H làm thành một tam giác có các cạnh 0,866; 0,866 và 1,414. Gọi góc ở C là $\theta$ (đọc là tê-ta), và cắt đôi tam giác qua C. Trong mỗi nửa xuất hiện một góc vuông. Cạnh đối diện với nửa góc là 0,707, và cạnh dài nhất là 0,866:
$$ \sin\left(\frac{\theta}{2}\right) = \frac{\qty{0.707}{}}{\qty{0.866}{}} = \qty{0.816}{} . $$
Vậy nửa góc là 54,7°, và cả góc là $\theta = 109{,}5°$.

*Kiểm tra không cần máy tính.* Nếu góc ở C là góc vuông thì hai H phải cách nhau $0{,}866 \times 1{,}414 = 1{,}22$. Chúng cách nhau 1,41. Như thế là nhiều hơn, nên góc phải lớn hơn 90°. Tốt.
:::

::: figure fig:shp-three-lengths-in-a-cube {fig=s14-06-three-lengths-in-a-cube width=1}
Bên trái, hình lập phương cạnh 1, với C ở giữa và hai trong bốn H. Bên phải, tam giác của C và hai H, lấy ra khỏi hình lập phương.
:::

Hình lập phương to hay nhỏ không quan trọng. Hãy làm nó lớn gấp đôi, và cả ba độ dài cũng gấp đôi. Góc thì vẫn vậy. Vì thế mọi phân tử có bốn nguyên tử bằng nhau quanh một nguyên tử, và không có cặp riêng ở đó, đều có góc này: $\ce{CH4}$, $\ce{CCl4}$, $\ce{SiH4}$. Góc đo được trong cả ba là 109,5° [@nistgeometry2022].

## Vẽ chiều sâu bằng cách nào {#sec:shp-wedges}

Hình vẽ một khối tứ diện cần một dấu hiệu cho "về phía bạn" và một dấu hiệu cho "ra xa bạn". Các nhà hoá học dùng ba loại nét, và @fig:shp-wedge-and-dashes cho thấy chúng.

- Nét thường nằm trong mặt phẳng tờ giấy.
- *[Nét nêm]{.idx}* đậm đi về phía bạn. Đầu rộng của nó ở gần bạn.
- Một dãy vạch ngắn, tức nét nêm đứt, đi ra xa bạn, về phía sau tờ giấy.

::: figure fig:shp-wedge-and-dashes {fig=s14-06-wedge-and-dashes width=1}
Bên trái, một bàn tay cầm mô hình methane sao cho hai liên kết nằm trên trang giấy. Bên phải, cũng phân tử ấy bằng các nét. Hãy dõi theo từng liên kết từ trái sang phải.
:::

Muốn vẽ một khối tứ diện, hãy vẽ hai nét thường làm thành một chữ V rộng. Rồi đặt nét nêm đậm và nét nêm đứt cạnh nhau vào khoảng trống ở phía bên kia. Một lỗi hay gặp là đặt nét nêm vào giữa hai nét thường. Hãy nhìn mô hình: ở đó không có liên kết nào.

@fig:shp-methane-in-three-drawings vẽ cùng một phân tử theo ba cách. Các nét nói nguyên tử nào ở phía trước. Quả cầu và que cho thấy các góc. Hình thứ ba cho các nguyên tử độ lớn mà ở đó chúng chạm vào những phân tử khác. Ở hình ấy bạn không thấy que nào, cũng không thấy khoảng trống nào giữa C và H. Nó gần sự thật nhất về độ lớn, và kém nhất khi cần đếm liên kết.

::: figure fig:shp-methane-in-three-drawings {fig=s14-06-methane-in-three-drawings width=1}
Methane trong ba hình vẽ. Mỗi hình cho thấy một điều mà các hình kia giấu đi.
:::

::: figure fig:shp-three-views-methane-shape {fig=s14-06-three-views-methane-shape width=1}
Methane dưới ba góc nhìn. Điều bạn thấy là một ngọn lửa, còn chính chất khí thì không có màu. Các hạt là những khối tứ diện xoay tự do. Các kí hiệu có nét nêm đậm và nét nêm đứt, để hình dạng không bị mất trên giấy.
:::

## Chỉ có một cái chai {#sec:shp-only-one-bottle}

Bây giờ ta trả lời được câu hỏi của chương.

::: example ex:shp-one-bottle (Một dạng của dichloromethane)
Hãy đặt C vào giữa hình lập phương. Chọn hai đỉnh bất kì trong bốn đỉnh được đánh dấu cho Cl. H chiếm hai đỉnh còn lại. Bạn làm ra được mấy phân tử khác nhau?

Trên chữ thập có hai loại cặp chỗ: hàng xóm, cách nhau 90°, và đối diện, cách nhau 180°. Vậy sẽ có hai phân tử.

Trên khối tứ diện có sáu cặp đỉnh. Cặp nào cũng nằm chéo nhau qua một mặt, và cặp nào cũng cho cùng một góc ở C. Không cặp nào đặc biệt. Vì thế, dù bạn đặt hai Cl ở đâu, bạn cũng xoay được phân tử cho đến khi nó trùng với bất kì cặp nào khác trong sáu cặp. Có một phân tử, một chất và một cái chai.
:::

::: figure fig:shp-one-bottle {fig=s14-06-one-bottle width=1}
Một phân tử dichloromethane, nhìn từ hai phía. Khi ép phẳng lên giấy, góc nhìn thứ nhất cho hình vẽ có hai hàng xóm, còn góc nhìn thứ hai cho hình vẽ có hai nguyên tử đối diện.
:::

Nhà hoá học Hà Lan Jacobus van 't Hoff đã dùng lập luận này vào những năm 1870. Khi ấy không ai nhìn thấy được phân tử, cũng không ai đo được góc. Ông đếm các chất, và ông chọn các đỉnh của khối tứ diện làm lối ra [@vanthoff1891, pages 22 and 23]. Một cái chai không hề có đã cho ông biết hình dạng.

::: misconception mis:shp-the-drawing-is-the-shape (Công thức Lewis cho thấy hình dạng)
*"Trong hình vẽ góc là 90°, vậy trong phân tử nó cũng là 90°."* Hình bên trái trong @fig:shp-misconception-flat-cross là một công thức Lewis tốt. Nó nói rằng C dùng chung một cặp với mỗi H. Nó không nói gì về góc, cũng như sơ đồ tàu điện ngầm không nói gì về khoảng cách. Một nghiên cứu với sinh viên ở mọi trình độ cho thấy sinh viên vẫn gặp khó khăn với những hình vẽ này, và nhiều người không thấy chúng dùng để làm gì [@cooper2010]. Chúng dùng cho việc này: nói trước một chất sẽ ra sao. Vì vậy sau mỗi công thức Lewis, hãy đi thêm một bước: đếm các nhóm, và để chúng tách nhau ra (@sec:shp-count-groups).
:::

::: figure fig:shp-misconception-flat-cross {fig=s14-06-misconception-flat-cross width=1}
Cùng một chữ thập, đọc theo hai cách. Nếu đọc như danh sách các cặp chung thì nó đúng. Nếu đọc như một hình dạng thì nó sai.
:::

::: check chk:shp-wedges-and-corners
1. Một người bạn vẽ methane với bốn nét nêm đậm. Hình vẽ ấy nói gì, và vì sao nó không thể đúng?
2. Hãy đánh dấu bốn đỉnh của một hình lập phương như trong @fig:shp-cube-with-four-corners. Bạn được gì khi nối bốn đỉnh *còn lại*?
3. Trên một chữ thập phẳng, $\ce{CH3Cl}$ sẽ có mấy dạng? Phân tử này có cho thấy được rằng chữ thập là sai không?
:::
