---
title: Màu sắc
source: content/I2-coordination-chemistry/05-colour/index.md
source_hash: c706d215
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:hue-opening {fig=i2-05-opening-ruby-and-emerald width=1}
Một viên ruby và một viên ngọc lục bảo đã mài. Nếu tinh khiết thì cả hai viên đều không có màu. Trong cả hai, một phần nhỏ aluminium (nhôm) được thay bằng chromium(III).
:::

Hai viên đá dưới ánh sáng trắng. Chẳng ai cần được bảo viên nào là viên nào.

Aluminium oxide tinh khiết không có màu, beryl tinh khiết cũng không. Trong viên đá đỏ, một phần nhỏ các ion aluminium đã nhường chỗ cho ion chromium. Trong viên đá lục cũng thế. Bạn sẽ chờ đợi chromium ở những trạng thái khác nhau. Một nguyên tố thường có nhiều điện tích, và mỗi điện tích có màu của mình. Nhưng ở đây cả hai lần đều là chromium(III), với ba electron d. Vậy thì bạn sẽ chờ đợi những láng giềng khác nhau, như ở muối đồng trắng và muối đồng xanh trong chương trước. Nhưng cả hai lần đều là sáu nguyên tử oxygen. Thế thì ít nhất các khoảng cách phải khác nhau. Cũng không, hoặc chỉ khác ít đến mức những phép đo tốt nhất cũng không phân biệt nổi.

Vậy người cẩn thận ở Chương 4, người ghi lại mọi điều về ion kim loại, lại một lần nữa viết hai lần cùng một dòng. Lần này sáu láng giềng cũng giống nhau. Thế mà bên cạnh hai dòng ấy là "đỏ" và "lục", hai màu nằm đối diện nhau trên vòng màu của bất kì hoạ sĩ nào.

*Làm sao một ion lại tạo ra hai màu đối nhau?*

Câu trả lời cần hai bước, và không bước nào khó. Bước thứ nhất chẳng dính gì đến hoá học. Ta phải học xem mắt làm gì với một thứ ánh sáng bị thiếu một phần. Nhiều người hiểu ngược bước này, nên nó đáng để bạn bỏ ra một buổi tối với một cốc nước và một chiếc điện thoại. Bước thứ hai là khe năng lượng của Chương 4. Ở đó ta chỉ mới nói về nó. Ở đây ta sẽ nhìn thấy nó.

Đến cuối, một phần của câu đố vẫn còn bỏ ngỏ một lúc, và chúng tôi sẽ nói rõ điều đó. Màu của hai viên đá có một lí do mà bạn tự tính được. Nhưng vì sao khe trong ruby lớn hơn, khi các khoảng cách như nhau, thì phải đến thế kỉ này người ta mới có câu trả lời tốt, nhờ máy tính. Và câu trả lời ấy nói rằng xưa nay ta đã đếm láng giềng quá chặt.

## Mục tiêu

Sau chương này, bạn có thể:

- đi từ quang phổ đến màu, và nói vì sao không có đường về chắc chắn;
- đọc khe năng lượng từ đỉnh của một dải, và nói khi nào không được làm thế;
- xếp các phối tử theo khe mà chúng tạo ra, và nói thứ tự này không phụ thuộc vào điều gì;
- nói vì sao phần lớn các màu này nhạt, vì sao có những màu đậm, và trong mỗi trường hợp quy tắc nào bị phá;
- phân loại một dải theo độ mạnh của nó: một spin phải lật, có tâm, không có tâm, hay một electron đổi chỗ ở;
- nói vì sao ruby đỏ còn ngọc lục bảo thì lục, và cách giải thích nào đã bị các khoảng cách đo được loại đi.

## Bạn đã sẵn sàng chưa?

Bạn cần bốn điều.

*Ánh sáng đi thành từng gói.* Bước sóng càng ngắn thì năng lượng của mỗi gói càng lớn (@sec:fla-light-comes-in-packets). Màu tím ở 400 nm và màu đỏ ở 700 nm.

*Số sóng.* Muốn đổi bước sóng tính bằng nm ra số sóng tính bằng $\unit{cm^-1}$, hãy lấy $10^7$ chia cho nó (@def:ifr-wavenumber). Một nghìn đơn vị này là 11,96 kJ/mol.

*Khe năng lượng.* Sáu phối tử đẩy năm orbital d lên hai cái kệ, ba ở dưới và hai ở trên. Khoảng cách giữa hai kệ là khe năng lượng, viết là $\Delta_\mathrm{o}$ (@def:cfs-crystal-field-splitting).

*Độ hấp thụ.* Khi một phần mười ánh sáng đi qua được thì độ hấp thụ là 1, và khi một phần trăm đi qua được thì nó là 2 (@def:sol-absorbance).

1. Trong một gói, ánh sáng nào có nhiều năng lượng hơn, xanh lam hay đỏ?
2. Ánh sáng 500 nm có số sóng bao nhiêu?
3. Titanium(III) có bao nhiêu electron d?
4. Độ hấp thụ bằng không. Bao nhiêu ánh sáng đi qua được?

Câu trả lời là: xanh lam; $\qty{20000}{cm^-1}$; một; tất cả.

## Dự đoán

Ánh sáng trắng chiếu vào một cốc thuỷ tinh đựng dung dịch có màu. Dung dịch lấy đi ánh sáng lam lục ở gần 500 nm, và một ít ở hai bên chỗ ấy. Mọi ánh sáng khác đi qua được. Với mắt bạn, dung dịch có màu gì?

- lam lục
- lục
- vàng
- tía, hồng hoặc đỏ

Hãy viết ra điều bạn chọn, kèm một câu nói lí do. @sec:hue-bite có câu trả lời.
