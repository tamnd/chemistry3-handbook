---
title: Năng lượng biết nhảy
source: content/P9-photochemistry/07-energy-that-jumps/index.md
source_hash: e946ef92
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:rul-opening {fig=p9-07-opening-two-dyes-on-a-string width=1}
Một sợi DNA, vẽ hai lần, với cùng hai chất màu. Chỉ số cặp base giữa chúng là khác nhau. Các phần năng lượng được đo trên từng sợi riêng lẻ [@hellenkamp2017preprint]. Các sợi được vẽ để nhìn cho dễ, còn các khoảng cách thì đúng tỉ lệ.
:::

Một mẩu DNA ngắn trôi trong một giọt nước. Đó là một sợi nhỏ và cứng, và có người đã buộc hai chất màu vào nó. Chúng ta chiếu một thứ ánh sáng mà chỉ chất màu thứ nhất nhận được. Vậy chỉ chất màu thứ nhất phải phát sáng.

Nhưng nó không phát sáng một mình. Chất màu thứ hai cũng phát sáng, bằng màu của chính mình, dù ánh sáng của chúng ta đi ngang qua nó. Có một thứ gì đó đã đi từ chất thứ nhất sang chất thứ hai.

Bây giờ ta lấy một sợi khác. Nó có cùng hai chất màu và cùng thứ ánh sáng, nhưng giữa chúng có ít cặp base hơn. Khi có 23 cặp giữa hai chất màu, trong một trăm phần năng lượng có 15 phần đến được chất thứ hai. Khi có 15 cặp, 56 trong một trăm phần đến nơi [@hellenkamp2017preprint].

Chất màu thứ nhất cách chất thứ hai 8 nanômét ở sợi này và 6 nanômét ở sợi kia. Đó là khoảng một phần trăm chiều dài của một sóng ánh sáng. Trong một kính hiển vi thường, cả hai chất màu là một đốm. Không thấu kính nào tách được chúng ra. Vậy mà *màu* của đốm ấy vẫn khác nhau.

*Một màu có đo được một khoảng cách không?*

Có, và ngày nào nó cũng làm việc ấy trong nhiều phòng thí nghiệm. Muốn tin nó, bạn phải biết cái gì nhảy, vì sao nó chỉ nhảy xa được chừng ấy, và câu trả lời có thể sai đến đâu. Ở cuối chương, hai mươi phòng thí nghiệm nhận được cùng những ống nghiệm qua bưu điện. Không ai cho họ biết các khoảng cách. Khi ấy ta sẽ thấy cái thước này tốt đến đâu.

Có một dòng về an toàn cho cả chương. Những phép đo như thế dùng laser và đèn làm hại mắt và da, và chúng thuộc về một phòng thí nghiệm có người được đào tạo. Tất cả những gì bạn cần ở đây là giấy.

## Mục tiêu

Sau chương này bạn có thể:

- nêu ba dấu hiệu cho thấy năng lượng đã nhảy, và nói vì sao không có photon nào bay giữa hai bên;
- tính phần nhảy sang từ một khoảng cách, và khoảng cách từ một phần;
- nói cái thước cần gì ở hai phổ, ở hai hướng và ở chất lỏng;
- cho biết một khoảng cách kèm độ không đảm bảo, và nói cái thước mù ở đâu;
- chọn giữa một cú nhảy qua một khoảng cách và một sự trao đổi cần chạm vào nhau.

## Bạn đã sẵn sàng chưa?

Bạn cần bốn điều.

*Những lối ra chạy đua.* Một phân tử kích thích có nhiều lối ra. Mỗi lối có một hằng số tốc độ. Phần của một lối là hằng số tốc độ của nó chia cho tổng, và thời gian sống là một chia cho tổng (@der:jab-shares).

*Sự phát sáng nằm về phía đỏ.* Một chất màu cho ra ánh sáng có sóng dài hơn ánh sáng nó nhận (@def:glo-stokes-shift). Sự phát sáng của nó là một ngọn đồi, và ánh sáng nó nhận là một ngọn đồi khác ở bên trái.

*Hai lưỡng cực.* Năng lượng giữa hai lưỡng cực giảm theo luỹ thừa ba của khoảng cách giữa chúng (@eq:sti-two-dipoles).

*Các cặp spin.* Trong một singlet, spin của mọi electron triệt tiêu nhau. Trong một triplet, có hai spin không như vậy (@def:spi-singlet-triplet).

1. Một phân tử kích thích có thời gian sống 4 ns. Nó có thêm một lối ra, với hằng số tốc độ $0{,}25\ \mathrm{ns^{-1}}$. Bây giờ thời gian sống của nó là bao nhiêu, và phần nào đi theo lối mới?
2. Hai lưỡng cực được đưa ra xa nhau gấp đôi. Năng lượng giữa chúng còn lại bao nhiêu?
3. $2^6$ bằng bao nhiêu? $0{,}5^6$ bằng bao nhiêu?
4. Một chất màu nhận ánh sáng tốt nhất ở 515 nm. Đỉnh của sự phát sáng ở 500 hay ở 527 nm?

Các câu trả lời là: 2 ns và một nửa; một phần tám; 64 và 1/64, khoảng 0,016; ở 527 nm.

## Dự đoán

Hai chất màu đứng ở khoảng cách mà một nửa năng lượng nhảy sang. Rồi chúng được đưa ra xa nhau, cho đến khi khoảng cách lớn gấp đôi. Bây giờ bao nhiêu nhảy sang?

- một phần tư;
- một phần mười sáu;
- chưa đến một phần năm mươi.

Hãy viết câu trả lời của bạn và mức chắc chắn của bạn, từ 0 đến 100. Mục 2 sẽ quay lại câu này.
