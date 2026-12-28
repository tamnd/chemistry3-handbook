---
title: Kim loại, chất bán dẫn, chất cách điện
source: content/M2-solid-state-chemistry/08-metal-semiconductor-insulator/index.md
source_hash: 04769952
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy xếp bốn chất rắn thành một hàng. Thứ nhất là một viên kim cương, và bạn đọc báo xuyên qua nó được. Thứ hai là sphalerite, một dạng của zinc sulfide (kẽm sunfua). Khi tinh khiết, nó là một thứ bột trắng. Thứ ba là gallium phosphide (gali photphua), một tinh thể màu cam. Thứ tư là silicon (silic), xám và bóng như một mẩu thép.

Bây giờ hãy bỏ màu đi và nhìn các nguyên tử. Trong cả bốn, mỗi nguyên tử có bốn hàng xóm ở các đỉnh của một hình tứ diện, và hình mẫu của mạng lưới thì giống nhau (@fig:mse-opening). Trong cả bốn, các liên kết đều là liên kết đơn, mỗi liên kết hai electron. *Vậy cái gì thay đổi từ viên này sang viên kia?*

::: figure fig:mse-opening {fig=m2-08-opening-row-of-stones width=1}
Bốn chất rắn cùng một mạng lưới. Vẻ ngoài lấy từ [@strehlow1973; @wikipediazincsulfide2026; @wikipediagalliumphosphide2026; @wikipediasilicon2026]. Các khối lập phương được vẽ cùng một cỡ, còn khối thật thì khác nhau.
:::

Hàng này còn một bí mật thứ hai. Hãy đặt từng chất vào giữa hai sợi dây điện. Kim cương là một trong những chất cách điện tốt nhất mà chúng ta biết. Silicon cho một chút dòng điện đi qua. Bây giờ hãy làm silicon ấm thêm mười độ, từ 27 lên 37 °C, ấm như bàn tay bạn. Nó dẫn điện tốt *gấp đôi*. Làm như vậy với một sợi dây đồng thì nó dẫn kém đi 4 phần trăm.

Người học thường giải thích tất cả bằng ba chữ "electron tự do". Kim loại có chúng, chất cách điện không có, còn chất bán dẫn có một ít. Nói vậy không sai, nhưng nó chẳng cho biết gì về nhiệt và chẳng cho biết gì về màu. Trong chương này, một con số làm cả hai việc: *vùng cấm* của Chương 7.

::: figure fig:mse-three-views {fig=m2-08-three-views-silicon width=1}
Silicon nhìn từ ba phía. Với mắt là một mẩu xám có ánh bóng. Với các nguyên tử là những liên kết, trong đó một electron đã rời chỗ. Trên giấy là một vùng đầy, một vùng trống, và một vùng cấm ở giữa.
:::

Và đây là ý nghĩ mà chương này lấy đi của bạn: *chất rắn nóng lên thì dẫn điện tốt hơn, vì khi ấy cái gì cũng chạy nhanh hơn.* Với đồng thì sai, còn với silicon thì đúng, nhưng vì một lí do khác.

## Mục tiêu

Sau chương này bạn có thể:

- nhìn các vùng được lấp thế nào và nói chất rắn ấy có dẫn điện không;
- nói độ dẫn điện thay đổi ra sao khi bạn làm ấm một kim loại và khi làm ấm một chất bán dẫn, và vì sao hai chất đi ngược chiều nhau;
- tính xem một chất rắn có vùng cấm đã biết dẫn tốt hơn bao nhiêu lần khi ấm thêm mười độ;
- đi từ một vùng cấm đến một màu, và nhận ra khi nào màu không đến từ vùng cấm;
- đếm số electron mà một nguyên tử lạ trong một triệu nguyên tử mang đến;
- nêu tên một chất rắn mà hình ảnh các vùng nói sai, và chỉ ra giả thiết nào đã hỏng.

## Bạn đã sẵn sàng chưa?

1. Một tinh thể có $N$ nguyên tử, và mỗi nguyên tử mang đến một orbital. Vùng có chỗ cho bao nhiêu electron?
2. $\mathrm{e}^{-10}$ và $\mathrm{e}^{-20}$, số nào lớn hơn, và lớn hơn bao nhiêu lần?
3. Một photon có bước sóng 620 nm. Năng lượng của nó là bao nhiêu eV?
4. Ở 300 K, $k_\mathrm{B}T$ lớn bao nhiêu, tính bằng eV và bằng kJ/mol?

Đây là các câu trả lời. Câu 1: vùng có $N$ mức, mỗi mức hai chỗ, nên chứa vừa $2N$ electron (@def:rtb-band). Câu 2: đó là $\mathrm{e}^{-10}$, và nó lớn hơn $\mathrm{e}^{10}$ lần, khoảng 22 000 lần. Câu 3: $1240/620 = 2{,}0$ eV (@eq:fla-packet). Câu 4: 0,02585 eV, tức 2,49 kJ/mol. Một eV cho mỗi hạt là 96,5 kJ cho mỗi mol.

::: informal (Bạn cần gì từ Chương 7)
Các orbital của một tinh thể làm thành vùng. Có bao nhiêu orbital cùng loại thì vùng có bấy nhiêu mức, và chúng sát nhau đến nỗi hình vẽ chỉ cho thấy một cái hộp. Chúng tôi vẽ các mức như những bậc thang, bậc nào có electron thì tô đậm. Vùng cấm $E_\mathrm{g}$ là một quãng năng lượng không có mức nào. Chữ $k$ đếm xem làn sóng quay nhanh đến đâu từ nguyên tử này sang nguyên tử kia, còn $k_\mathrm{B}$ là hằng số Boltzmann. Đừng lẫn hai chữ ấy.
:::

## Dự đoán

Cadmium sulfide (cađimi sunfua) có vùng cấm 2,42 eV. Nó chặn mọi ánh sáng mà photon mang nhiều hơn số ấy, và cho phần còn lại đi qua. Bột của nó có màu gì: xanh lam, xanh lục, vàng hay đỏ?

Hãy chọn một màu và viết ra, kèm lí do của bạn. Câu trả lời đến ở @sec:mse-edge. (Bạn sẽ không cầm thứ bột này trên tay. Các hợp chất của cadmium đều độc [@atsdrcadmium2026]. Trong cuốn sách này, nó chỉ là một hình vẽ và một con số.)
