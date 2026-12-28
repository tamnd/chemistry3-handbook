---
title: Kết hợp các orbital
source: content/F7-symmetry-and-group-theory-in-chemistry/10-combining-orbitals/index.md
source_hash: 22f5b6e9
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:cmb-opening {fig=f7-10-opening-two-peaks-four-bonds width=1}
Hai phép đo trên cùng một phân tử. Bên trái là bốn liên kết bằng nhau. Bên phải là các electron ngoài, và chúng nằm ở hai độ sâu, sáu và hai. Hai chỗ ấy là đo được, còn hình dạng và chiều cao của các đường cong là vẽ ra.
:::

Methane có bốn liên kết. Chúng dài bằng nhau, và liên kết nào cũng tạo cùng một góc với ba liên kết kia. Bây giờ hãy chiếu ánh sáng cứng vào chất khí này và hỏi lấy ra một electron thì tốn bao nhiêu. Bốn liên kết bằng nhau giữ tám electron, nên bạn nghĩ sẽ có một giá. Dụng cụ cho thấy hai. Sáu electron tốn khoảng 14,5 eV mỗi cái, và hai electron tốn khoảng 23 eV [@marie2024].

Cả hai phép đo đều đúng. Vậy các liên kết bằng nhau, còn các electron trong đó thì không. Sao lại thế được? Tập P1 đã chỉ ra một lối thoát, với bốn liên kết tác động lên nhau (@der:mag-four-bonds). Trong chương này, bạn sẽ thấy vì sao không còn lối nào khác: hình tứ diện *phải* chia bốn thành một và ba. Nó không thể làm ra hai và hai, cũng không thể làm ra bốn cái như nhau.

::: figure fig:cmb-three-views {fig=f7-10-three-views-benzene-orbitals width=1}
Benzene ba lần: chất lỏng trong một cái chai đóng kín của phòng thí nghiệm, vòng sáu nguyên tử carbon với sáu nguyên tử hydrogen, và sáu hàng dấu. Nhãn cũ cảnh báo bằng một ngọn lửa và một cái đầu lâu: chất lỏng này cháy được, và nó độc. Hơi của nó làm tăng nguy cơ mắc bệnh bạch cầu, một loại ung thư máu [@ncibenzene2024]. Cái chai vẫn đóng.
:::

Hãy tưởng tượng bốn người đánh trống đứng quanh một cái trống lớn. Cả bốn có thể đánh xuống cùng một lúc. Hoặc hai người đánh trong khi hai người kia giơ dùi lên, và có ba cách chọn bạn. Khi nghe tiếng trống, bạn nghe cả bốn người cùng nhau. Không ai nói được phần nào của âm thanh là của người thứ nhất.

::: figure fig:cmb-drummers {fig=f7-10-four-drummers width=1}
Bốn người đánh trống, tất cả cùng nhau hoặc hai người ngược với hai người. Dấu cộng là chiếc dùi đi xuống, dấu trừ là chiếc dùi đi lên.
:::

Electron trong phân tử cũng giống như âm thanh ấy. Một orbital không thuộc về một nguyên tử hay một liên kết. Nó thuộc về cả bộ khung, nên trong mỗi phép nó phải làm điều mà bộ khung làm. Vì thế các hàng của Chương 6 trở lại ở đây, viết bằng chữ thường.

Có một thói quen bạn phải bỏ, dù nó nghe hợp lí. Bạn thấy hai đám mây chạm nhau, và bạn kết hợp chúng. Nhưng chạm nhau chưa đủ. Độ xen phủ có thể một nửa là cộng, nửa kia là trừ, và khi ấy chẳng còn lại gì. Cái quyết định là hàng.

## Mục tiêu

Sau chương này, bạn có thể:

- nói những orbital nào có thể gặp nhau và những orbital nào không bao giờ gặp nhau, mà không cần tính tích phân;
- làm ra một tổ hợp thuộc một hàng cho trước từ một đám mây duy nhất, bằng cách cộng trên các phép;
- vẽ sơ đồ mức của nước và của ammonia, với tên của mọi mức;
- nói vì sao methane có bốn liên kết bằng nhau và hai mức;
- lập bảng của hình lục giác và viết ra sáu tổ hợp của benzene.

## Bạn đã sẵn sàng chưa?

1. Trong hình vẽ một orbital, hai màu có nghĩa gì? Chuyện gì xảy ra ở nơi hai sóng trái dấu gặp nhau?
2. Bảng của ammonia có những hàng nào, và ba đặc biểu 3; 0; 1 của nó tách thành gì?
3. Tích của hai hàng nào chứa hàng thứ nhất, hàng toàn số 1?
4. Còn lại gì khi bạn lấy trung bình của một hình mẫu trên mọi phép của một nhóm?
5. Khi một nhóm có thêm tâm, làm thế nào năm hàng thành mười hàng?

Trả lời: Ở câu 1, hai màu là hai dấu của sóng, và hai dấu ngược nhau thì triệt tiêu (@sec:waves-add-or-cancel). Ở câu 2, các hàng là $\mathrm{A_1}$, $\mathrm{A_2}$ và $\mathrm{E}$, còn 3; 0; 1 là $\mathrm{A_1} + \mathrm{E}$ (@prop:apt-reduction). Ở câu 3, đó chỉ là tích của một hàng với chính nó (@prop:apt-only-with-itself). Ở câu 4, còn lại là phần mà không phép nào làm thay đổi, và nó bằng 0 nếu không có phần như thế (@prop:chr-mean-is-zero). Ở câu 5, mỗi hàng được viết hai lần, một lần với dấu cộng và một lần với dấu trừ cho mọi phép có chứa tâm (@sec:apt-double).

## Dự đoán

Ba nguyên tử hydrogen đứng ở ba đỉnh của một hình tam giác. Mỗi nguyên tử mang đến một đám mây tròn, orbital 1s của nó. Hãy kết hợp ba đám mây với dấu cộng và dấu trừ, theo mọi cách độc lập với nhau. Có bao nhiêu tổ hợp? Bao nhiêu trong số đó có cùng năng lượng? Hãy viết hai con số ra. Câu trả lời nằm ở @ex:cmb-ammonia-three và ở @exr:cmb-triangle-or-chain.
