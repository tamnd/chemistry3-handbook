---
title: Điều một lò xo không bao giờ làm
source: content/Q2-computational-chemistry/09-balls-and-springs/04-what-a-spring-never-does.md
source_hash: "fd8177bb"
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy kéo hai nguyên tử của một phân tử hydrogen ra xa nhau. Lúc đầu chúng kéo lại, mỗi lúc một mạnh. Rồi đến một chỗ nào đó liên kết chịu thua, và còn lại hai nguyên tử tự do. Trong cùng phép thử ấy, một lò xo làm gì?

## Không liên kết nào đứt {#sec:spr-no-break}

Ở đáy, hai đường cong của @fig:spr-no-break là một. Liên kết có thung lũng ở 74 pm, và lò xo có $k_r = 0{,}173$ kJ/mol cho mỗi picomet vuông. Ở độ dài gấp đôi, đường cong tính được ở mức 272 kJ/mol. Nó phẳng dần rồi dừng ở 454, và tại đó liên kết đã đứt. Lò xo thì ở 953 kJ/mol và còn lên nữa.

::: figure fig:spr-no-break {fig=q2-09-spring-that-cannot-break width=1}
Năng lượng của hai nguyên tử hydrogen theo khoảng cách của chúng. Vòng tròn rỗng: tính với mọi cấu hình trong bộ aug-cc-pVTZ, lấy từ Tập Q1, Chương 14. Đường màu cam: lò xo có cùng đáy thung lũng.
:::

*Một lò xo không có chỗ nào để hết.* Bạn kéo xa đến đâu thì vẫn luôn có một lực đưa hai nguyên tử trở lại. Vậy một chương trình dùng @eq:spr-terms không bao giờ làm đứt một liên kết. Bạn làm hộp nóng đến đâu hay chờ bao lâu cũng thế.

Nó cũng không bao giờ tạo ra liên kết. Danh sách các liên kết được viết ra trước khi lần chạy bắt đầu. Nếu hai nguyên tử vốn sẽ tạo liên kết trong thế giới thật gặp nhau, chương trình coi chúng là một cặp ở xa, và chúng nảy ra.

::: remark rem:spr-reactive (Không sửa được điều này sao?)
Người ta có thể viết một đường cong phẳng dần thay cho lò xo. Khi đó riêng liên kết này đứt được. Nhưng khi một liên kết đứt thì nhiều thứ khác cũng đổi: các góc bên cạnh nó, các điện tích, các góc xoắn. Mọi hằng số ấy đều phải biết chuyện này. Có những trường lực thử làm thế, và có những trường lực khác học tất cả từ các phép tính. Cuối mục này có một hình về cách thứ hai.
:::

## Không điện tích nào dời chỗ {#sec:spr-no-charge}

Các điện tích cũng đứng trong bảng. Khi acetic acid gặp ammonia, một proton có thể sang bên kia, và còn lại hai phân tử mang điện. Trong trường lực, proton không đi được, vì liên kết của nó là một lò xo. Còn các điện tích thì vẫn như trong bảng.

Một thay đổi nhỏ hơn cũng thiếu mất. Khi một phân tử nước đến gần một điện tích, các electron của nó dịch một chút về phía ấy. Moment lưỡng cực lớn lên. Ở @sec:spr-charges, những người làm mô hình nước đã đặt sẵn một giá trị trung bình của việc này vào các điện tích. Giá trị trung bình ấy đúng cho một phân tử ở giữa chất lỏng. Nó kém đúng hơn ở bề mặt, và sai với một phân tử đứng một mình.

## Không loại nguyên tử mới nào {#sec:spr-kinds}

Trước khi bắt đầu, trường lực hỏi bạn một câu: đây là loại nguyên tử nào? Với nó, carbon này không phải là carbon kia.

MMFF94 có 95 loại nguyên tử được đánh số [@tosco2014]. Nguyên tử carbon của methane là loại 1. Nguyên tử carbon trong một liên kết đôi là loại 2, và trong một vòng benzene là loại 37 (@fig:spr-kinds). Mỗi loại có những lò xo riêng. Làm thế là hợp lí, vì một liên kết của ethyne ngắn hơn nhiều so với một liên kết của ethane. Nhưng nó kéo theo hai điều. Một nguyên tử giữ loại của mình suốt cả lần chạy. Và một nguyên tử không khớp loại nào thì không có hằng số. Khi ấy một chương trình tốt sẽ dừng lại. Một chương trình tồi thì lấy hằng số của một loại trông giống giống, và không nói gì.

::: figure fig:spr-kinds {fig=q2-09-kinds-of-one-atom width=1}
Năm phân tử, và loại mà MMFF94 gán cho các nguyên tử carbon của chúng trong chương trình RDKit.
:::

## Khớp ở đây, dùng ở kia {#sec:spr-outside}

Ngay cả với butane, một trường lực cũng có thể rời khỏi mảnh đất mà nó đứng.

Ở đây chúng tôi làm một phép khớp trên một nửa đường cong, với bảy điểm cách nhau 15° (@fig:spr-outside). Bên trong dải, sai số là 0,05 kJ/mol. Như thế tốt gấp năm lần phép khớp với cả đường cong. Rồi chúng tôi sang nửa bên kia. Ở 0°, ba cosin nói 13,2 kJ/mol, còn chương trình có 20,7. Thung lũng gauche ở 60° cao hơn anti 0,7 kJ/mol, thay vì 2,9.

::: figure fig:spr-outside {fig=q2-09-fitted-here-used-there width=1}
Ba cosin, chỉ khớp với các điểm từ 90° đến 180° (dải đỏ), rồi đem dùng từ 0° đến 90°. Vòng tròn rỗng: các điểm của GFN2-xTB.
:::

*Sai số nhỏ ở chỗ bạn đã khớp không nói gì về sai số ở chỗ khác.* Vậy câu hỏi đầu tiên cho một trường lực là câu này: nó được khớp với cái gì?

- Các điện tích của một trường lực nổi tiếng cho protein đến từ các phép tính Hartree-Fock với bộ 6-31G*. Các cặp ở xa của nó được đặt nhờ những lần mô phỏng chất lỏng, và các lò xo của nó nhờ những sóng và cấu trúc đo được [@cornell1995].
- Một trường lực khác lấy các góc xoắn từ những đường cong Hartree-Fock của hơn 50 phân tử và ion. Các cặp ở xa của nó được đặt nhờ 34 chất lỏng tinh khiết. Khối lượng riêng và nhiệt hoá hơi của chúng ra với sai số trung bình 2 % [@jorgensen1996].

Vậy trường lực thứ hai là lựa chọn đầu tiên tốt cho khối lượng riêng của một chất lỏng giống 34 chất kia. Với một kim loại trong dung dịch, bài báo không cho bạn lí do nào để tin nó.

## Tin nó đến đâu {#sec:spr-trust}

Bây giờ là một phép thử bằng số. Butane và cyclohexane đã được đo, và chúng tôi đã tính cả hai. @fig:spr-disagree có các đường cong của butane.

::: figure fig:spr-disagree {fig=q2-09-where-shapes-disagree width=1}
Butane theo trường lực MMFF94, theo GFN2-xTB, và đường cong mà những người khác đã khớp với ánh sáng đo được của chất khí (Tập O1, Chương 5).
:::

| kJ/mol, tính từ anti | 0° | gauche | 120° |
| --- | ---: | ---: | ---: |
| từ các phép đo | 16,6 | 2,8 | 15,2 |
| MMFF94 | 21,8 | 3,3 | 16,6 |
| GFN2-xTB | 20,7 | 2,5 | 10,7 |

Table: Hai ngọn đồi và một thung lũng của butane.

Không chương trình nào thắng ở mọi nơi. Cả hai có thung lũng gauche lệch không quá 0,5 kJ/mol. Cả hai làm ngọn đồi ở 0° cao quá 4 hoặc 5. Ở 120°, trường lực chỉ cao quá 1,4, còn GFN2-xTB thấp quá 4,5. Điều này đáng để nhìn lại lần nữa: *một phương pháp có electron không phải lúc nào cũng tốt hơn một phương pháp không có electron.* MMFF94 có những hằng số cho góc xoắn của chính cái mạch này. GFN2-xTB thì phải phục vụ mọi nguyên tố cho đến radon bằng một bộ quy tắc [@bannwarth2019].

Với cyclohexane (@fig:spr-rings), hai chương trình khớp với Tập O1 trong phạm vi 4 kJ/mol. Cả ba đều đặt dạng ghế thấp nhất và dạng thuyền cao nhất. Nếu câu hỏi của bạn là hình dạng nào thắng thì thế là đủ. Nếu bạn muốn biết tỉ lệ của một hình dạng ở 300 K thì có thể chưa đủ, vì 2,5 kJ/mol làm tỉ lệ đổi đi 2,7 lần.

::: figure fig:spr-rings {fig=q2-09-chair-by-two-roads width=1}
Cyclohexane: năng lượng của dạng xoắn và dạng thuyền so với dạng ghế theo MMFF94 và GFN2-xTB, bên cạnh các giá trị mà Tập O1, Chương 5 dùng.
:::

## Một trường lực biết học {#sec:spr-learning}

Nếu công thức không phải có hai mươi hằng số cho một phân tử mà có một trăm nghìn thì sao? Khi đó nó có thể đi theo một bề mặt tính có electron sát hơn nhiều. Không ai chọn bằng tay được ngần ấy hằng số. Một chương trình có thể chỉnh chúng cho hợp với hàng nghìn hình dạng đã tính. Một công thức như thế cũng là trường lực, vì nó cho một năng lượng theo các vị trí. Giá của nó nằm giữa giá của B3LYP và của MMFF94, và Tập Q10 có các con số.

@fig:spr-learning cho thấy phần dễ quên, trạm 4. Một trường lực đã học là một phép khớp như mọi phép khớp khác, và nó có thể rời khỏi mảnh đất của mình như ba cosin của @fig:spr-outside. Vậy một lần chạy cẩn thận thì ở mỗi bước đều hỏi hình dạng này có giống những hình dạng đã đưa vào không. Tập Q10 kể cách hỏi điều đó.

::: figure fig:spr-learning {fig=q2-09-field-from-learning width=1 interactive=field-from-learning}
Vòng đi của một trường lực biết học, hình vẽ. Trên trang web, bạn đi qua nó từng trạm một.
:::

::: check chk:spr-use
@fig:spr-check-use có sáu việc cho một trường lực thuộc loại trong chương này.

1. Với những việc nào thì bạn dùng được nó?
2. Với mỗi việc còn lại: câu nào trong mục này cấm việc ấy?
:::

::: figure fig:spr-check-use {fig=q2-09-check-may-i-use-it width=1}
Sáu việc.
:::
