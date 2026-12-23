---
title: Một chu trình
source: content/P2-general-chemistry-reactions-and-energy/07-the-way-over-the-hill/03-a-cycle.md
source_hash: fbb0497b
translator: agent:vi-2026-12
reviewed_by: ""
---

Trong phòng thí nghiệm của một trường học, giáo viên lấy potassium iodide thay cho men. Đó là một muối trắng, và nó tan trong peroxide mà không có màu. Chất lỏng bắt đầu xèo xèo, và cứ như thế suốt một giờ. Nhiều khi nó ngả sang vàng nhạt. Lúc khí không còn bay ra nữa, toàn bộ iodide vẫn nằm trong cốc, trừ chút màu vàng ấy.

Nghe như một câu đố. Nếu iodide không đụng đến thứ gì thì nó thay đổi được gì? Còn nếu nó có phản ứng thì sao nó vẫn còn đó? Trước khi giải câu đố, ta hãy đếm.

::: example ex:cat-turns (Mỗi ion phải làm việc bao nhiêu lần?)
Giáo viên cho 0,50 g potassium iodide (1 mol nặng 166,0 g) vào 100 g peroxide 3 phần trăm. Lượng iodide là
$$ \qty{0.50}{g} / \qty{166.0}{g/mol} = \qty{3.0e-3}{mol}, $$
còn peroxide là 0,0882 mol (@ex:cat-heat-same). Ứng với mỗi ion iodide có
$$ \qty{0.0882}{mol} / \qty{3.0e-3}{mol} = \qty{29}{} $$
phân tử peroxide. Tất cả đều phân huỷ. Vậy mỗi ion hẳn đã làm việc của mình hết lần này đến lần khác.
:::

@fig:cat-turns cho thấy phần của một ion.

::: figure fig:cat-turns {fig=p2-07-turns width=0.8}
Một ion iodide, màu tím, và 29 phân tử peroxide của nó. Nước ở giữa không được vẽ. Thật ra cứ một phân tử peroxide thì có khoảng 60 phân tử nước.
:::

Một thứ đã dùng một lần mà lại sẵn sàng để dùng lần nữa thì đã đi hết một vòng tròn.

## Đi một vòng {#sec:cat-once-round}

Giai đoạn thứ nhất thì bạn đã gặp ở Chương 6. Khi một ion iodide gặp một phân tử peroxide theo đúng hướng, nó lấy đi một trong hai nguyên tử oxygen. Giai đoạn thứ hai trả ion ấy về.

::: reaction rxn:cat-peroxide (Peroxide phân huỷ)
$$ \ce{2H2O2 -> 2H2O + O2} $$
:::

::: mechanism mech:cat-iodide-cycle (Iodide đi một vòng) {reaction=rxn:cat-peroxide intermediates="IO-"}
Giai đoạn 1. Iodide lấy một nguyên tử oxygen của phân tử peroxide thứ nhất, và còn lại nước. Đây là giai đoạn chậm.
$$ \ce{H2O2 + I- -> H2O + IO-} $$
Giai đoạn 2. Ion $\ce{IO-}$, tức là [hypoiodite]{.idx}, gặp một phân tử peroxide thứ hai. Nguyên tử oxygen đi vào một phân tử $\ce{O2}$, và iodide lại được tự do.
$$ \ce{H2O2 + IO- -> H2O + O2 + I-} $$
Trong nước, phần lớn $\ce{IO-}$ giữ một proton và là $\ce{HOI}$, chính là hypoiodous acid ở Chương 6. Phép cộng các giai đoạn thì vẫn thế. Ở giai đoạn thứ nhất, iodide và peroxide gặp nhau một với một; sau đó một phân tử peroxide thứ hai đưa $\ce{HOI}$ trở lại thành iodide. Người ta biết điều này nhờ các bậc phản ứng đo được trong đồng hồ vitamin C [@alsaleh2025].
:::

Hãy cộng hai giai đoạn. $\ce{IO-}$ sinh ra ở giai đoạn 1 và bị dùng ở giai đoạn 2, nên nó mất đi. $\ce{I-}$ bị dùng ở giai đoạn 1 và sinh ra ở giai đoạn 2, nên nó cũng mất đi. Còn lại đúng là phương trình của peroxide. @fig:cat-iodide-cycle vẽ hai giai đoạn thành một vòng tròn. Các nhà hoá học gọi đó là một [chu trình xúc tác]{.idx}.

::: figure fig:cat-iodide-cycle {fig=p2-07-iodide-cycle width=1 interactive=iodide-cycle}
Một vòng của chu trình. Nguyên tử màu tím có dấu thập là iodine. Hai phân tử peroxide đi vào, hai phân tử nước và một phân tử oxygen đi ra.
:::

Hãy lần theo các nguyên tử bằng ngón tay. Nguyên tử iodine không bao giờ rời vòng tròn. Nguyên tử oxygen nằm trên nó ở phía dưới đến từ phân tử peroxide thứ nhất, và nó rời đi ở bên trái. Trong 100 g peroxide với nửa gam muối của ta, mỗi ion đi 15 vòng thì peroxide hết.

## Vì sao iodide làm được {#sec:cat-weak-bond}

Vì sao con đường này có ngọn đồi thấp hơn? Khi không có chất xúc tác, hai nguyên tử oxygen phải bị kéo rời nhau, và mãi về sau mới có liên kết mới giữ lấy chúng. Đó là đoạn leo 210 kJ/mol. Có iodide thì liên kết cũ không phải đứt trước. Một liên kết mới lớn dần trong lúc liên kết cũ yếu dần, như @fig:cat-iodide-arrows cho thấy bằng các mũi tên cong của tập P1.

::: figure fig:cat-iodide-arrows {fig=p2-07-iodide-arrows width=1}
Giai đoạn 1 với các electron của nó. Một cặp electron của ion iodide tạo ra liên kết mới, còn cặp electron của liên kết $\ce{O-O}$ về với nguyên tử oxygen ở xa. Sau đó một proton đổi chỗ. Hình nào cũng có điện tích −1.
:::

Ion iodide có bốn cặp electron và giữ chúng lỏng lẻo, vì nó là một ion lớn. Liên kết $\ce{O-O}$ là chỗ yếu của phân tử: 210 kJ/mol, trong khi một liên kết $\ce{O-H}$ của nước là 463,5. @fig:cat-peroxide-3d cho thấy liên kết này như xương sống của một hình gấp khúc, để hở cả hai bên.

::: figure fig:cat-peroxide-3d {fig=p2-07-peroxide-3d width=1 interactive=peroxide-3d}
Hydrogen peroxide, với vị trí các nguyên tử lấy từ phổ của chất khí [@herberth2021]. Khi bạn nhìn dọc theo liên kết $\ce{O-O}$, hai liên kết $\ce{O-H}$ lệch nhau 114°.
:::

Ta không vẽ mũi tên cho giai đoạn 2. Đã có vài cách giải thích hai nguyên tử oxygen tìm đến nhau ở đó như thế nào, và ta không có phép đo nào để chọn giữa các cách ấy.

Giản đồ năng lượng của vòng tròn có hai ngọn đồi, và $\ce{IO-}$ nằm trong thung lũng ở giữa (@fig:cat-cycle-profile). Giai đoạn 1 là giai đoạn chậm, nên ngọn đồi của nó quyết định, và con số 56 kJ/mol ở @sec:another-path là của nó. Với ngọn đồi thứ hai, ta không có con số nào. Ta chỉ biết rằng $\ce{IO-}$ không dồn lại, nên lối ra khỏi thung lũng phải nhanh.

::: figure fig:cat-cycle-profile {fig=p2-07-cycle-profile width=1}
Giản đồ năng lượng của một vòng, tính bằng kJ/mol. Độ cao thứ nhất là 56 kJ/mol ở @sec:another-path. Độ sâu của thung lũng và ngọn đồi thứ hai chỉ là vẽ phác.
:::

Một giản đồ cho thấy một vòng. Ở cuối nó lại là $\ce{I-}$, thấp hơn 189 kJ tính cho 2 mol peroxide, và vòng tiếp theo bắt đầu từ đó.

## Hai chất mà phương trình không nhắc đến {#sec:cat-two-hidden}

$\ce{I-}$ và $\ce{IO-}$ đều tham gia, và phương trình không nói gì về cả hai. Vậy mà một ion là chất xúc tác, còn ion kia là chất trung gian (@def:fas-intermediate). Làm sao phân biệt chúng?

Hãy nhìn thứ tự các giai đoạn. Chất xúc tác bị dùng trước rồi sinh ra sau. Chất trung gian sinh ra trước rồi bị dùng sau. Phép thử chỉ có thế, và nó làm được trên giấy.

Trong bình cầu thì phép thử là lượng chất. @fig:cat-catalyst-or-intermediate theo dõi một mô hình nhỏ: chất A gắn vào một chất xúc tác và thành X, rồi X cho sản phẩm và trả chất xúc tác về tự do. Trong (b), chất xúc tác lúc đầu ở mức cao, hạ xuống, rồi trở về mức cũ. Chất trung gian bắt đầu từ không, tăng lên, và kết thúc ở không.

::: figure fig:cat-catalyst-or-intermediate {fig=p2-07-catalyst-or-intermediate width=1}
Lượng các chất trong một chu trình mẫu, tính từng bước nhỏ với các hằng số tốc độ do ta chọn: 1,00 mmol/L chất A và 0,20 mmol/L chất xúc tác. Ở lúc nào thì chất xúc tác và X cộng lại cũng bằng 0,20.
:::

Hãy nhìn chỗ trũng. Lúc 16 s, hơn một nửa chất xúc tác đang gắn với A. Nó không mất đi đâu. Nó đang làm việc. Nếu bạn dừng phản ứng ở đó và đi tìm chất xúc tác, bạn sẽ thấy ít hơn lượng đã cho vào. Định nghĩa thì nói về lúc cuối.

::: pitfall pit:cat-no-part (Chất xúc tác không tham gia phản ứng)
"Chất xúc tác làm phản ứng nhanh lên mà không tham gia phản ứng." Nhiều cuốn sách từng viết câu này. Một thứ không tham gia thì không thể làm thay đổi tốc độ. Chất xúc tác phản ứng ở một giai đoạn và được tạo lại ở một giai đoạn khác. Nhìn cả chu trình thì nó như chưa hề có chuyện gì; nhìn riêng một giai đoạn thì nó là một chất phản ứng.
:::

## Không phải lúc nào cũng là chất xúc tác {#sec:cat-role}

Trong đồng hồ vitamin C ở Chương 6, cũng hai chất ấy gặp nhau, và giai đoạn thứ nhất của chúng cũng y như vậy. Nhưng ở đó, khi vitamin C đã hết, iodide biến thành iodine và cốc chuyển sang màu xanh. Ở đó iodide là chất phản ứng. Có gì khác?

Trong đồng hồ có acid và chỉ có ít peroxide. $\ce{HOI}$ sinh ra ở giai đoạn 1 gặp iodide thường xuyên hơn gặp peroxide, và với thêm một proton, hai chất thành iodine và nước. Trong cốc sủi bọt của ta thì có nhiều peroxide và không có acid, nên phần lớn $\ce{HOI}$ trở lại thành iodide. Một ít đi lối kia, và đó là màu vàng nhạt.

Vậy "chất xúc tác" không phải là tên của một loại chất, như "muối" hay "kim loại". Đó là một vai trò mà một chất có trong một phản ứng, ở những điều kiện nhất định. Khi còn nằm trên giá thì chưa chất nào là chất xúc tác cả.

Chất xúc tác thật thì có hỏng dần. Giả sử mỗi giờ, một giai đoạn phụ làm hỏng một phần vạn chất xúc tác. Trong một buổi chiều thì chẳng ai để ý. Sau một năm trong nhà máy, tức là 8760 giờ, chỉ còn $e^{-0{,}876} = 0{,}42$, và chưa đến một nửa chất xúc tác còn làm việc.

Một chu trình quay nhanh đến mức nào? Trong cốc này, mỗi ion iodide đi 15 vòng trong khoảng một giờ, tức là bốn phút một vòng. Lúc đầu, khi còn nhiều peroxide, nó đi nhanh hơn, và lúc cuối thì chậm hơn. Một phân tử catalase làm cùng công việc ấy nhanh hơn nhiều. Khi làm việc nhanh nhất, mỗi phân tử catalase của 16 loài sinh vật xử lí từ 54 000 đến 833 000 phân tử peroxide trong một giây [@switala2002, abstract]. Vòng tròn thì gần như vẫn là vòng ấy. Enzyme làm tốt hơn ở chỗ nào?

::: check chk:a-cycle
1. Trên tầng cao của khí quyển, một nguyên tử chlorine gặp ozone: Cl + O₃ → ClO + O₂. Sau đó ClO + O → Cl + ?. Hãy viết nốt giai đoạn thứ hai, cộng hai giai đoạn lại, và chỉ ra chất xúc tác và chất trung gian.
2. Giả sử giáo viên trong @ex:cat-turns lấy 1,00 g muối chứ không phải 0,50 g. Mỗi ion đi bao nhiêu vòng? Thời gian thay đổi thế nào?
3. Một học sinh dừng phản ứng ở giữa chừng và chỉ tìm thấy 60 phần trăm chất xúc tác. Bạn ấy nói: "Nó bị tiêu thụ rồi." Thí nghiệm nào cho biết bạn ấy có đúng không?
4. Trong giai đoạn 1, hãy đếm tổng số electron ở lớp ngoài cùng của $\ce{I-}$ và $\ce{H2O2}$, rồi của $\ce{H2O}$ và $\ce{IO-}$.
:::
