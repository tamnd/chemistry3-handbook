---
title: Bài tập
source: content/T1-chemical-engineering-principles/11-the-whole-flow-sheet/exercises.md
source_hash: acdf5eef
translator: agent:vi-2026-12
reviewed_by: ""
---

Một sao là bước đầu tiên. Hai sao cần hai ý, hoặc một hình vẽ. Ba sao có thể mất cả buổi tối, và mỗi bài ba sao đều có gợi ý trong phần lời giải. Trong bảng của mình, hãy giữ nhiều hơn một hai chữ số so với đáp số bạn cần. Mọi con số đều do chúng tôi đặt ra.

## Những bước đầu tiên

::: exercise exr:wfs-bakery {level=1 kind=context}
Một xưởng bánh quy có sáu hộp.

| Hộp | Làm gì | Cần thứ đến từ |
| --------- | ---------------------------- | ------------------ |
| A cân | bột mì, đường và bơ cho một giờ | bên ngoài |
| B trộn | nhào thành bột bánh | A và D |
| C cán | cán bột ra thành tấm | B |
| D cắt | cắt thành bánh, đưa bột vụn về lại B | C |
| E nướng | nướng bằng không khí nóng | D và F |
| F làm nguội | làm nguội bánh bằng không khí, đưa không khí đã ấm về lại E | E |

- *(a)* Tìm thứ tự. Những hộp nào dính với nhau?
- *(b)* Hộp A gửi đi 100 kg mỗi giờ. Một phần tư lượng bột bánh đến D quay về dưới dạng bột vụn. Bắt đầu khi chưa có bột vụn, hãy tìm xem trong máy trộn có bao nhiêu sau một, hai, ba và bốn vòng.
- *(c)* Nó dừng ở đâu?
- *(d)* Một hôm người thợ không đưa bột vụn về mà bỏ đi. Bây giờ anh ấy cần bao nhiêu kilôgam nguyên liệu để có cùng số bánh ấy?
:::

::: exercise exr:wfs-one-round {level=1 kind=computation}
Lấy vòng ammonia của @ex:wfs-rounds, và đoán dòng tuần hoàn có 200 mol chất phản ứng và 20 mol argon.

- *(a)* Đi một vòng. Bao nhiêu quay về, và bao nhiêu ammonia được làm ra?
- *(b)* Con số nào trong hai con số thay đổi nhiều hơn?
- *(c)* Con số nào còn xa đích hơn, tính bằng phần trăm của đích?
- *(d)* *(b)* và *(c)* cùng nhau nói lên điều gì?
:::

::: exercise exr:wfs-finished-or-not {level=1 kind=data}
Ba bảng, mỗi bảng có bốn vòng cuối.

| Bảng | Vòng 7 | Vòng 8 | Vòng 9 | Vòng 10 |
| --- | ---: | ---: | ---: | ---: |
| P | 61,00 | 62,00 | 62,50 | 62,75 |
| Q | 61,00 | 62,00 | 62,90 | 63,71 |
| S | 61,00 | 60,00 | 60,90 | 60,09 |

- *(a)* Tìm hệ số $s$ cho mỗi bảng.
- *(b)* P và Q dừng ở đâu?
- *(c)* Ở bảng S, hệ số nhỏ hơn 0. Hãy đọc lại mấy dòng nằm dưới @thm:wfs-rest. Có dòng nào cần $s$ lớn hơn 0 không? S dừng ở đâu?
- *(d)* Có người dừng mỗi bảng khi mức thay đổi nhỏ hơn 1. Trong mỗi trường hợp, sai số lớn bao nhiêu?
:::

::: exercise exr:wfs-fewest-guesses {level=1 kind=context}
Một tiệm giặt cho nước của mình đi vòng. Dòng 1 chạy từ máy giặt đến một cái sàng, trong đó có nước, xà phòng, chất bẩn và xơ vải. Sau cái sàng, dòng 2 không còn xơ vải. Rồi một bộ lọc mịn giữ chất bẩn lại, và dòng 3 có nước cùng phần xà phòng còn lại. Ở hộp cuối, người ta thêm nước mới và xà phòng rồi làm ấm. Đó là dòng 4, và nó chạy vào máy giặt.

- *(a)* Ở mỗi chỗ trong bốn chỗ, bạn phải đoán bao nhiêu con số? Với dòng 4 thì tính cả nhiệt độ, vì bộ phận làm ấm cần biết nó.
- *(b)* Bạn cắt ở đâu?
- *(c)* Một người bạn cắt dòng 1 và dòng 3. Như thế có sai không?
- *(d)* Phải đưa gì ra khỏi vòng này để không có gì tích lại? Bạn phải thêm dòng nào?
:::

## Hai ý cùng một lúc

::: exercise exr:wfs-thirty-percent {level=2 kind=computation}
Một chất xúc tác mới: 30 phần trăm chất phản ứng phản ứng trong mỗi lượt. Mọi thứ khác trong vòng ammonia vẫn như cũ.

- *(a)* Viết quy tắc của một vòng cho chất phản ứng và cho argon.
- *(b)* Đi ba vòng từ một vòng rỗng.
- *(c)* Chất phản ứng dừng ở đâu, và nhà máy làm ra bao nhiêu ammonia?
- *(d)* Sau bao nhiêu vòng thì chất phản ứng chỉ còn cách đích 1 phần trăm? So với trường hợp 20 phần trăm mỗi lượt.
- *(e)* Argon thì sao?
:::

::: exercise exr:wfs-three-staircases {level=2 kind=data views=true}
@fig:wfs-problem-three-staircases có đường của ba nhà máy. Mỗi đường có độ dốc và độ cao lúc bắt đầu của nó.

::: figure fig:wfs-problem-three-staircases {fig=t1-11-problem-three-staircases width=1}
Cho @exr:wfs-three-staircases. Đường nét đứt là nơi hai số bằng nhau. Các cầu thang còn thiếu.
:::

- *(a)* Đọc độ dốc và độ cao của mỗi đường, rồi viết mỗi nhà máy thành một công thức.
- *(b)* Vẽ vào mỗi hình cầu thang bắt đầu từ số đoán 0, và lập bảng cho ba vòng đầu.
- *(c)* Nhà máy A và B dừng ở đâu? Nhà máy nào cần nhiều vòng hơn?
- *(d)* Dùng bước nhảy cho C. Con số nào hiện ra, và nó nghĩa là gì?
:::

::: exercise exr:wfs-solvent-loop {level=2 kind=computation}
Một nhà máy dầu dùng dung môi để rửa nốt phần dầu còn lại trong hạt đã ép (@fig:wfs-problem-solvent-loop). Rồi một nồi chưng cất lấy dầu ra khỏi dung môi, và dung môi quay lại. Mỗi giờ có 500 kg dung môi đi vòng, và 4,0 kg dầu đi vào cùng với hạt.

::: figure fig:wfs-problem-solvent-loop {fig=t1-11-problem-solvent-loop width=1}
Cho @exr:wfs-solvent-loop. Dung môi đi vòng và gặp hạt hết lần này đến lần khác.
:::

- *(a)* Nồi chưng cất lấy ra 90 phần trăm lượng dầu đến với nó. Đi ba vòng, bắt đầu từ dung môi sạch. Bao nhiêu dầu quay về cùng dung môi?
- *(b)* Nó dừng ở đâu?
- *(c)* Nồi chưng cất cũ đi và chỉ còn lấy ra được 25 phần trăm. Bây giờ nó dừng ở đâu, và cần bao nhiêu vòng để sai số còn 1 phần trăm?
- *(d)* Khi mọi thứ đã ở trạng thái dừng, trong cả hai trường hợp mỗi giờ có cùng một lượng dầu rời nồi chưng cất. Bao nhiêu, và vì sao?
- *(e)* Mỗi vòng mất 1 phần trăm dung môi. Mỗi giờ nhà máy cần thêm bao nhiêu dung môi mới?
:::

::: exercise exr:wfs-jump-of-the-bottle {level=2 kind=computation}
Trong cái chai của @ex:rec-salt-loop có 8,0 g muối sau vòng thứ nhất và 14,4 g sau vòng thứ hai.

- *(a)* Lượng muối dừng ở đâu? Dùng bước nhảy.
- *(b)* Một cái chai khác bắt đầu với 100 g muối. Sau một vòng nó có 88 g, sau hai vòng 78,4 g. Lại nhảy.
- *(c)* Một chiếc cân bỏ túi chỉ hiện số gam tròn, 8 và 14. Bây giờ bước nhảy rơi vào đâu?
- *(d)* Bạn làm gì nếu chỉ có chiếc cân ấy?
:::

::: exercise exr:wfs-one-screw-three-answers {level=2 kind=data}
Đây là nhà máy ammonia của ta với ba chất xúc tác.

| Phần phản ứng trong một lượt, phần trăm | Ammonia, mol | Dòng tuần hoàn, mol | Dòng xả, mol |
| ---: | ---: | ---: | ---: |
| 10 | 40,4 | 748 | 19,2 |
| 20 | 45,0 | 390 | 10,0 |
| 30 | 46,8 | 252 | 6,5 |

- *(a)* Vẽ ba cột ấy theo phần phản ứng trong một lượt, mỗi cột tính theo tỉ lệ so với giá trị của nó ở 20 phần trăm.
- *(b)* Một chất xúc tác già đi, trong một năm giảm từ 30 xuống 20 phần trăm. Máy đo nào cho thấy trước tiên?
- *(c)* Với 100 phần trăm thì nhà máy sẽ làm gì? Hãy tính.
- *(d)* Một kĩ sư nói: "Dòng tuần hoàn đã tăng gấp đôi, vậy là có người mở một cái van." Còn có thể là gì khác, và bạn hỏi gì?
:::

::: exercise exr:wfs-two-loops-one-cut {level=2 kind=context}
Trong @fig:wfs-problem-plant-with-two-loops có bốn hộp và hai vòng.

::: figure fig:wfs-problem-plant-with-two-loops {fig=t1-11-problem-plant-with-two-loops width=1}
Cho @exr:wfs-two-loops-one-cut. Bốn hộp. Mũi tên nào không có chỗ xuất phát thì đến từ bên ngoài, và ta đã biết nó.
:::

- *(a)* Viết mỗi vòng thành một danh sách các mũi tên của nó.
- *(b)* Cắt ở đâu thì một nhát là đủ? Sau đó bạn tính các hộp theo thứ tự nào?
- *(c)* Một người bạn cắt hai mũi tên chạy ngược về. Cô ấy tính được các hộp theo thứ tự nào? Cách của cô ấy phải trả giá gì?
- *(d)* Một ống mới chạy từ S đến P. Bây giờ có bao nhiêu vòng, và một nhát cắt có còn đủ không?
:::

::: exercise exr:wfs-table-to-staircase {level=2 kind=data views=true}
Có người làm mất quy tắc của một nhà máy, nhưng bảng các vòng thì còn: 0; 30,0; 51,0; 65,7; 76,0.

- *(a)* Vẽ các điểm (số đoán, số quay về) lên giấy kẻ ô. Có bốn điểm. Chúng nằm trên cái gì?
- *(b)* Đọc độ dốc và độ cao lúc bắt đầu, rồi viết quy tắc.
- *(c)* Vẽ đường hai số bằng nhau và cầu thang. Hai đường cắt nhau ở đâu?
- *(d)* Tìm lại đích ấy bằng @eq:wfs-rest từ hai mức thay đổi cuối.
:::

## Ba sao

::: exercise exr:wfs-derive-rest {level=3 kind=derivation}
Trong bài, chúng tôi đã tìm phần còn lại sau lần thay đổi cuối bằng một mẹo ngắn. Bây giờ hãy tìm nó bằng một tổng.

- *(a)* Mức thay đổi cuối là $d$, và mỗi mức thay đổi bằng $s$ lần mức ngay trước nó. Viết ra ba mức thay đổi tiếp theo.
- *(b)* Phần còn lại là tổng của mọi mức thay đổi sẽ đến. Tìm nó bằng cấp số nhân của Tập F1.
- *(c)* So với @eq:wfs-rest.
- *(d)* Với $s = 1$ thì tổng ấy làm gì? Đó là vòng nào?
:::

::: exercise exr:wfs-derive-jump {level=3 kind=derivation}
Một nhà máy có quy tắc là đường thẳng, $g(x) = c + qx$, với $q$ khác 1.

- *(a)* Tìm điểm bất động của nó bằng một dòng đại số.
- *(b)* Thay $g_0 = c + q x_0$ và $g_1 = c + q x_1$ vào @eq:wfs-jump, và chứng tỏ rằng ta được cùng kết quả.
- *(c)* Ở chỗ nào trong các dòng của mình, bạn cần $x_0$ và $x_1$ khác nhau?
- *(d)* Có người nhảy từ chính điểm bất động, $x_1 = x^*$. Kết quả là gì?
:::

::: exercise exr:wfs-hours-after-a-start {level=3 kind=estimation}
Một nhà máy có các con số của vòng ammonia của ta khởi động với một vòng rỗng. Sau bao nhiêu giờ thì bạn được lấy mẫu để biết lượng argon của nhà máy ở trạng thái dừng? Bạn phải tự giả sử một con số: khí cần bao lâu cho một vòng.

- *(a)* Chọn thời gian cho một vòng, và nói vì sao bạn thấy nó hợp lí. Cho cả giá trị nhỏ nhất và lớn nhất.
- *(b)* Chất phản ứng và argon cần bao nhiêu vòng để sai số còn 1 phần trăm?
- *(c)* Như vậy là bao nhiêu giờ?
- *(d)* Có người giảm dòng xả còn một nửa. Dùng độ dốc trong @sec:wfs-one-valve. Bây giờ bạn chờ bao lâu?
:::

::: exercise exr:wfs-too-good {level=3 kind=context}
Một chương trình tính vòng của ta với một dòng xả tí hon và viết: "Nhà máy dùng được 99,98 phần trăm chất phản ứng." Ông chủ rất vui. Có thể đúng không?

- *(a)* Bao nhiêu chất phản ứng ra theo dòng xả, và dòng xả lớn bao nhiêu?
- *(b)* Argon chiếm phần nào trong đó?
- *(c)* Dòng tuần hoàn lớn bao nhiêu, nếu trong mỗi lượt vẫn có một phần năm chất phản ứng phản ứng?
- *(d)* Mọi phép cân bằng đều khớp. Vậy nhà máy trong chương trình sai ở đâu?
:::

::: exercise exr:wfs-steady-and-wrong {level=3 kind=data}
Một bảng số cho vòng ammonia của ta đã đứng yên. Vòng nào cũng hiện ra cùng những con số này, tính bằng mol:

| Chỗ | Chất phản ứng | Argon |
| ------------------------------ | ---: | ---: |
| khí mới | 99,00 | 1,000 |
| dòng tuần hoàn | 342,96 | 32,33 |
| trước thiết bị phản ứng | 441,96 | 33,33 |
| sau thiết bị phản ứng, không kể ammonia | 353,57 | 33,33 |
| dòng xả | 8,84 | 0,833 |

Bảng nói rằng 44,20 mol ammonia được làm ra.

- *(a)* Người dừng ở đây đã làm phép kiểm tra nào?
- *(b)* Vẽ đường bao quanh cả nhà máy. Cái gì đi vào, cái gì đi ra?
- *(c)* Bây giờ hãy kiểm tra từng hộp. Hộp nào không khớp?
- *(d)* Trong bảng này, phần nào của khí sau thiết bị phản ứng quay về? Ai đó đã gõ số gì?
- *(e)* Đi thêm mười vòng nữa có lộ ra lỗi không?
:::
