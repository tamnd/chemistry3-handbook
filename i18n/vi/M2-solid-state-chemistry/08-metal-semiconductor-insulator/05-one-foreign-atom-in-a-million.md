---
title: Một nguyên tử lạ trong một triệu
source: content/M2-solid-state-chemistry/08-metal-semiconductor-insulator/05-one-foreign-atom-in-a-million.md
source_hash: d4ab1be8
translator: agent:vi-2026-12
reviewed_by: ""
---

Nếu mua đường ăn mà cứ một triệu hạt có một hạt muối, bạn vẫn gọi là tinh khiết. Với silicon thì đó là bẩn, và nó thay đổi tất cả. Trong mục này chúng ta chỉ *đếm* xem một nguyên tử lạ làm gì. Đưa nó vào bằng cách nào là tay nghề của nhà máy, và không thuộc về cuốn sách này.

## Thừa một, thiếu một {#sec:mse-one-more}

Silicon có bốn electron ngoài, và cả bốn ngồi trong các liên kết. Bây giờ hãy để một nguyên tử silicon được thay bằng phosphorus, hàng xóm của nó trong bảng tuần hoàn (@fig:mse-phosphorus). Phosphorus mang đến *năm* electron. Bốn trong số đó đi vào bốn liên kết, như trước. Electron thứ năm làm gì? Trong vùng đầy không có chỗ cho nó.

::: figure fig:mse-phosphorus {fig=m2-08-phosphorus-and-boron width=1}
Các liên kết quanh một nguyên tử lạ trong silicon, vẽ trải phẳng. Phosphorus có thừa một electron so với số mà các liên kết nhận được. Boron (bo) thiếu một.
:::

Với boron thì ngược lại. Boron đứng lệch một ô sang trái và chỉ mang đến *ba* electron. Một trong bốn liên kết có một chỗ trống. Electron từ một liên kết ở gần có thể dọn sang lấp chỗ ấy, và khi đó chỗ trống nằm ở nhà hàng xóm. Bạn biết kiểu đi này rồi. Đó là một lỗ trống.

Nguyên tử mang đến thừa một electron gọi là *chất cho* (donor), và nguyên tử lấy một electron ra khỏi vùng đầy gọi là *chất nhận* (acceptor). Silicon có chất cho thì dẫn điện bằng electron, và silicon có chất nhận thì dẫn điện bằng lỗ trống. Trong cả hai trường hợp, cả tinh thể vẫn không mang điện, vì nguyên tử phosphorus cũng có thêm một proton, còn nguyên tử boron bớt một proton.

## Một bước nhỏ đến mép vùng {#sec:mse-levels-in-gap}

Electron thứ năm có tự do không? Gần như có. Khi nó đi, nguyên tử phosphorus ở lại với một điện tích dương, và điện tích ấy kéo nó lại. Nhưng lực kéo thì yếu. Giữa hai bên là silicon, đầy những electron xê dịch một chút và lấy đi phần lớn lực kéo. Vì vậy electron chỉ bị giữ lỏng lẻo, bằng vài phần trăm electronvolt.

Trong hình vẽ, đó là một mức *trong* vùng cấm, sát dưới vùng dẫn (@fig:mse-levels). Với boron, đó là một mức sát trên vùng hoá trị, cách mép của nó 0,045 eV [@wikipediadoping2026]. Cả vùng cấm là 1,12 eV.

::: figure fig:mse-levels {fig=m2-08-levels-in-the-gap width=1}
Bên trái: silicon tinh khiết. Ở giữa: có phosphorus, một mức đầy nằm ngay dưới vùng trống. Bên phải: có boron, một mức trống nằm ngay trên vùng đầy. Các bước nhỏ được vẽ lớn hơn thật.
:::

Hãy so bước nhỏ này với nhiệt. Ở 300 K, $k_\mathrm{B}T$ là 0,026 eV. Bước ấy chưa lớn gấp đôi, và chỗ trống trong vùng thì nhiều hơn các nguyên tử lạ rất nhiều. Vì vậy ở nhiệt độ phòng, gần như nguyên tử phosphorus nào cũng đã cho electron của nó đi. Theo nghĩa này, những bước đến khoảng ba lần $k_\mathrm{B}T$ được tính là nhỏ [@wikipediashallowdonor2026].

Đó là chỗ khác với tinh thể tinh khiết. Ở đấy cứ năm triệu triệu nguyên tử bạn mới tìm thấy một electron ở trên vùng cấm. Ở đây nguyên tử lạ *nào* cũng cho một electron, và nó không phải chờ một cái rung lớn hiếm hoi.

## Đếm {#sec:mse-count-foreign}

::: example ex:mse-foreign (Một trong năm triệu)
*Silicon có $10^{16}$ nguyên tử phosphorus trong mỗi xentimét khối. Đó là phần bao nhiêu của các nguyên tử, và nó làm gì với số electron trong vùng dẫn?*

*Có bao nhiêu nguyên tử?* Ô mạng của silicon là một khối lập phương cạnh 543,1 pm và có tám nguyên tử [@wikipedialatticeconstant2026]. Thể tích của nó là $(5{,}431 \times 10^{-8}\ \text{cm})^3 = 1{,}602 \times 10^{-22}$ cm³. Vậy một xentimét khối có $8/(1{,}602 \times 10^{-22}) = 5{,}0 \times 10^{22}$ nguyên tử.

*Phần của nguyên tử lạ.* $10^{16}/(5{,}0 \times 10^{22}) = 2{,}0 \times 10^{-7}$. Đó là một nguyên tử trong năm triệu.

*Các electron.* Mỗi nguyên tử phosphorus cho một electron, nên có $10^{16}$ electron. Ở 300 K, tinh thể tinh khiết có $10^{10}$. Gấp *một triệu* lần.

*Nhìn lại.* Không ai tìm ra những nguyên tử này bằng một cái cân. Chúng thay đổi khối lượng của tinh thể hai phần trong một trăm triệu. Với dòng điện thì chúng là tất cả.
:::

Bạn có hình dung được một trong năm triệu không? Hãy lấy một cuốn sách 170 trang. Trên mỗi trang có 170 hàng, mỗi hàng 170 chấm. Như vậy là $170^3 = 4\,913\,000$ chấm. Một trong số đó, trên một trang, màu đỏ (@fig:mse-book).

::: figure fig:mse-book {fig=m2-08-one-in-five-million width=1}
Một nguyên tử lạ trong một khối 170 nhân 170 nhân 170, vẽ thành một chấm đỏ trong một cuốn sách. Trang ấy được vẽ với đủ các hàng, và phần lớn các chấm nhoà vào nhau trước mắt.
:::

Bây giờ hãy quay ngược câu hỏi. Silicon phải sạch đến đâu thì mới cho thấy độ dẫn điện *của chính nó*? Số nguyên tử lạ phải ít hơn $10^{10}$ cặp trong một xentimét khối. Đó là một nguyên tử trong $5 \times 10^{12}$, hay một người trên sáu trăm Trái Đất. Độ dẫn điện của "silicon tinh khiết" trong @fig:mse-powers là con số của một tinh thể mà gần như chưa ai từng cầm trên tay. Germanium có vùng cấm nhỏ hơn nên làm ra nhiều cặp hơn, và với nó thì dễ hơn.

::: figure fig:mse-carriers-share {fig=m2-08-carriers-against-foreign-atoms width=1}
Số electron trong vùng dẫn của silicon ở 300 K theo tỉ lệ phosphorus, cả hai tính theo luỹ thừa của mười. Ở bên trái, con số do các cặp của chính silicon quyết định. Ở bên phải là do các nguyên tử lạ.
:::

Còn các lỗ trống? Chúng ít đi. Sự cân bằng trong @der:mse-half đúng với mọi tinh thể: ở một nhiệt độ đã cho, tích $np$ là cùng một con số, dù ai mang electron đến. Nếu $n$ tăng một triệu lần thì $p$ giảm một triệu lần, vì mỗi lỗ trống gặp nhiều hơn gấp một triệu lần những electron có thể lấp nó. Vậy trong một xentimét khối, silicon có phosphorus có $10^{16}$ electron và chỉ $10^{4}$ lỗ trống.

## Làm nó ấm lên {#sec:mse-warm-doped}

Bạn có một tinh thể với $10^{16}$ nguyên tử lạ và làm nó ấm từ 300 lên 310 K. Nó có dẫn điện tốt gấp đôi không?

Không. Số cặp của chính nó thì đúng là tăng gấp đôi, từ $10^{10}$ lên $2 \times 10^{10}$. Nhưng đứng cạnh $10^{16}$ thì chừng ấy chẳng là gì. Mọi nguyên tử lạ đã cho electron của mình rồi, nên không có hạt tải điện mới nào đến. Quãng đường tự do ngắn đi một chút, và tinh thể dẫn điện *kém* đi một chút, như một kim loại. Phải nóng thêm vài trăm độ nữa thì các cặp của chính nó mới thắng, và khi ấy đường thẳng dốc của @fig:mse-log-paper trở lại.

Vậy câu "ấm lên thì nó dẫn điện tốt hơn" nói về chất rắn tinh khiết. Một tinh thể có *nhiều* nguyên tử lạ còn đi thêm một bước. Khi chúng gần nhau đến mức các electron thừa của chúng cảm thấy nhau, những mức nhỏ chập lại thành một vùng, và vùng này đầy một phần. Bạn biết điều ấy nghĩa là gì. Germanium có nhiều nguyên tử lạ đến thế cư xử như một kim loại. Trong một nghiên cứu năm 2026, chưa đến một phần tư số sinh viên nghĩ đến điều này [@reisner2026].

::: check chk:mse-foreign
1. Một nguyên tử silicon được thay bằng nhôm, một nguyên tử khác bằng arsenic. Nguyên tử nào là chất cho và nguyên tử nào là chất nhận?
2. Một tinh thể có $10^{16}$ nguyên tử phosphorus và $10^{16}$ nguyên tử boron trong mỗi xentimét khối. Ở 300 K nó dẫn điện tốt đến đâu?
3. Carbon có bốn electron ngoài, như silicon. Điều gì xảy ra nếu cứ một triệu nguyên tử silicon thì một nguyên tử được thay bằng carbon?
4. Vì sao kim cương có boron là chất bán dẫn ở nhiệt độ phòng, còn kim cương tinh khiết thì không?
:::
