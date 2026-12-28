---
title: Các điểm, và thứ ngồi trên các điểm
source: content/M2-solid-state-chemistry/01-cubes-from-a-salt-shaker/02-points-and-what-sits-on-them.md
source_hash: b9086e60
translator: agent:vi-2026-12
reviewed_by: ""
---

Giấy dán tường có một bông hoa cứ lặp lại. Bạn có thể nói bông hoa kế tiếp ở đâu mà không cần nhắc gì đến cánh hoa: "sang phải nửa mét". Bạn cũng có thể tả bông hoa mà không nhắc gì đến bông kế tiếp. Đó là hai câu hỏi khác nhau. Với tinh thể, ta cũng tách chúng ra như vậy, và phần lớn chỗ rắc rối của chương này biến mất.

## Trước hết là các bước {#sec:cub-first-the-steps}

Hãy bắt đầu từ các bước. Ở Tập F7, một hình mẫu phẳng có được mạng của nó chính từ các bước (@def:wlp-lattice). Trong không gian cũng vậy. Hãy lấy mọi bước đưa tinh thể vô tận về trùng với chính nó, sao cho không ai nhận ra là nó đã bị dời đi. Cho tất cả các bước bắt đầu từ một điểm. Đầu mút của chúng là các điểm của *mạng* tinh thể.

Một điểm không có kích thước và không có màu. Nó chỉ nói: *đứng ở đây nhìn ra, thế giới trông y hệt như khi đứng ở kia*. Mọi điểm của một mạng đều như nhau, về loại hàng xóm, về khoảng cách và về hướng.

::: figure fig:cub-one-lattice {fig=m2-01-one-lattice-three-places width=1 interactive=one-lattice-three-places}
Cùng một mạng, đặt ba lần vào cùng một mẩu muối. Các điểm lúc đầu nằm trên ion chloride, rồi trên ion sodium, rồi ở những chỗ chẳng có gì. Tinh thể không thay đổi, và cái lưới cũng không. Các quả bóng vẽ nhỏ để thấy vị trí. Ô mạng của NaCl, tệp 9003308.
:::

Hãy xem @fig:cub-one-lattice cho kĩ, vì nó chứa ý chính của cả chương. Ở hình thứ nhất, bạn có thể nghĩ rằng các điểm *chính là* các ion chloride. Ở hình thứ hai, chúng là các ion sodium. Ở hình thứ ba, chúng lơ lửng giữa các ion, mà đó vẫn là mạng ấy, với những bước ấy. Vậy điểm mạng không phải là nguyên tử. Nó là chỗ từ đó bạn bắt đầu đếm.

## Rồi đến thứ ngồi trên đó {#sec:cub-what-sits-on-them}

::: definition def:cub-basis (Gốc của tinh thể) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Gốc của tinh thể** là nhóm nguyên tử, ion hoặc phân tử thuộc về một điểm mạng, kèm theo vị trí của từng thành viên so với điểm ấy. Khi bạn đặt đúng nhóm này lên mọi điểm, lúc nào cũng cùng một tư thế, bạn có cả tinh thể:
$$ \text{mạng} + \text{gốc} = \text{tinh thể}. $$
:::

::: figure fig:cub-points-and-motif {fig=m2-01-points-and-motif width=1}
Một lớp muối viết thành phép cộng. Bên trái, các điểm của một mạng phẳng. Ở giữa là gốc: một Cl⁻ trên điểm và một Na⁺ cách nửa bước về bên phải. Bên phải, nhóm ấy nằm trên mọi điểm. Không ion nào bị thừa ra, và không chỗ nào có hai ion.
:::

Với muối, một cặp là đủ: một ion chloride trên điểm và một ion sodium ở bên cạnh. Cặp này là công cụ để đếm, không phải là phân tử. Bạn cũng có thể lấy ion sodium bên trái, hoặc ion ở phía trên. Sáu cách chọn đều tốt như nhau, và đó là bằng chứng rõ nhất rằng không cách nào đặc biệt. @mis:cub-molecule sẽ trở lại chuyện này.

Gốc có thể nhỏ hoặc lớn:

| Chất rắn | Trên mỗi điểm mạng |
| ---------------- | ------------------------------------------ |
| đồng | một nguyên tử |
| sodium chloride | một Na⁺ và một Cl⁻ |
| kim cương | hai nguyên tử carbon (cacbon) |
| fluorite (fluorit), CaF₂ | một Ca²⁺ và hai F⁻ |
| đường | hai phân tử C₁₂H₂₂O₁₁, 90 nguyên tử |

Hãy nhìn kim cương. Nó chỉ có một loại nguyên tử, vậy mà trên mỗi điểm có hai. Hai nguyên tử ấy không giống nhau theo nghĩa của mạng: một nguyên tử có bốn hàng xóm theo bốn hướng, còn nguyên tử kia có bốn hàng xóm theo bốn hướng ngược lại. Không bước nào dẫn từ nguyên tử này sang nguyên tử kia.

## Khi nào thì đó là một mạng? {#sec:cub-when-is-it-a-lattice}

Có một phép thử nhanh. Trong ý nghĩ, hãy đứng ở một điểm và nhìn quanh. Rồi sang một điểm khác mà không quay đầu. Bạn có thấy y như trước không? Nếu điểm nào cũng cho câu trả lời có, chúng làm thành một mạng.

::: figure fig:cub-not-a-lattice {fig=m2-01-not-a-lattice width=1}
Một lớp muối. Bên trái, ion nào cũng có dấu. Từ một ion chloride nhìn sang phải, bạn thấy sodium. Từ một ion sodium nhìn sang phải, bạn thấy chloride. Vậy các dấu này không làm thành một mạng. Bên phải, cứ hai ion mới có một dấu: từ dấu nào nhìn ra cũng như nhau.
:::

Nếu gộp tâm của tất cả các ion trong muối, ta được một lưới gồm những khối lập phương nhỏ có cạnh 282 pm. Cái lưới ấy dễ làm ta xiêu lòng. Nó sẽ đúng nếu hai loại ion là như nhau. Trong lịch sử khoa học, chuyện ấy suýt xảy ra với potassium chloride (kali clorua): K⁺ và Cl⁻ đều có 18 electron, mà tia X thì nhìn thấy electron. Vì thế những bức ảnh đầu tiên của KCl trông như thể nó có cái lưới nhỏ, còn ảnh của NaCl thì không. Chính sự khác nhau này đã giúp W. L. Bragg tìm ra hình mẫu của cả hai vào năm 1913 [@bragg1922].

::: pitfall pit:cub-salt-lattice (Một từ, hai nghĩa)
Trong phòng thí nghiệm, bạn nghe nói "mạng của muối" để chỉ chính các ion, và Tập S14 cũng dùng từ này theo nghĩa ấy. Trong tập này, "mạng" nghĩa là các điểm. Khi nói về các ion, chúng ta dùng "tinh thể" hoặc "cấu trúc". Vậy không có "mạng caesium chloride (xesi clorua)". Chỉ có *cấu trúc* caesium chloride, và nó đứng trên mạng lập phương đơn giản nhất, như bạn sẽ thấy ở @sec:places-as-shares.
:::

::: check chk:points-and-what-sits-on-them
1. Trong @fig:cub-check-points, ở mỗi hình mẫu có một điểm được đánh dấu. Hãy đánh dấu mọi điểm giống hệt nó. Bao nhiêu hình tròn và bao nhiêu tam giác thuộc về một điểm?
2. Có thể có điểm mạng ở giữa một nguyên tử không? Ở giữa một chỗ trống thì sao?
3. Gốc của đồng là một nguyên tử. Bạn có thể lấy hai nguyên tử làm gốc không? Khi ấy bạn phải thay đổi điều gì?
:::

::: figure fig:cub-check-points {fig=m2-01-check-mark-the-points width=1}
Cho câu tự kiểm tra 1. Hai hình mẫu phẳng kéo dài mãi, mỗi hình có một điểm được đánh dấu.
:::
