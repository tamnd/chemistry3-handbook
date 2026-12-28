---
title: Tóm tắt
source: content/P8-surface-and-colloid-chemistry/07-holes/summary.md
source_hash: 225a33a0
translator: agent:vi-2026-12
reviewed_by: ""
---

Chương này bắt đầu ở một cái cửa mà không cây thước nào vào được. Bạn đã đo những cái cửa như thế bằng một thứ hơi đậu xuống thành, và bằng một kim loại không muốn đi vào.

::: figure fig:por-summary {fig=p8-07-summary-holes width=1}
Cả chương trong bốn bức tranh: rộng bao nhiêu, khi nào đầy, khi nào cạn, và một cú đẩy cho biết gì.
:::

- *Ba loại.* Dưới 2 nm, từ 2 đến 50 nm, và lớn hơn. Các ranh giới nằm ở chỗ một cách làm đầy mới bắt đầu (@def:por-classes).
- *Chỗ chứa và thành.* Tỉ số của hai thứ là một phần tư bề rộng của một cái lỗ tròn. Các lỗ nhỏ có nhiều thành mà ít chỗ chứa (@eq:por-room-and-walls).
- *Sáu đường cong.* Một vách đá ở bên trái nghĩa là lỗ hẹp. Một cái bậc nghĩa là mao quản trung bình. Một đoạn đi lên ở tận cùng bên phải nghĩa là khe rộng (@def:por-types).
- *Cái lỗ ướt trước khi không khí bão hoà.* Mặt lõm giữ chất lỏng lại. Khi lỗ đầy, một bề mặt mất đi, và phần được ấy trả cho việc hơi còn loãng (@thm:por-condensation).
- *Từ một cái bậc đến một bề rộng.* MCM-41 có bậc ở 0,39, và các lỗ của nó rộng 3,3 đến 3,5 nm (@ex:por-mcm).
- *Rời đi muộn.* Trên lượt lên, lớp áo có mặt ống, còn trên lượt xuống thì có mặt cầu. Một cái cổ có thể đóng kín một cái hang (@sec:por-two-faces, @sec:por-neck-and-cave).
- *Một chỗ sụt gần 0,45* trên lượt xuống có thể là chuyện của nitơ, và khi ấy nó không cho biết gì về chất rắn (@sec:por-false-step).
- *Đồ thị kích thước là một tổng có kèm giả thiết.* Các thanh của nó cộng lại phải bằng thể tích mà chất rắn chứa được (@sec:por-three-models).
- *Thuỷ ngân* phải được đẩy vào, và áp suất cho bề rộng của cái cửa, không phải của căn phòng phía sau (@sec:por-door-not-room).
- *Khi làm việc.* Viên hút ẩm cho giày, viên gạch trong mưa, băng giá trong hòn đá và cái sàng cho phân tử, mỗi thứ cần một bề rộng riêng (@sec:por-dry-a-box).

## Các công thức và giới hạn của chúng

| Công thức | Ở đâu | Đúng khi |
| ------------------------ | ------------ | ------------------------------ |
| $A_\mathrm{s} = 4v_\mathrm{p}/d$ | @eq:por-room-and-walls | các lỗ là ống tròn có cùng một bề rộng |
| $r = d/2 - t$ | @eq:por-free-room | thành có một lớp áo dày $t$ |
| $\ln x = -l_\mathrm{K}/r$ | @eq:por-condensation | chất lỏng thấm ướt, lỗ rộng hơn khoảng 3 nm, và mặt chất lỏng là một nửa quả cầu |
| $x_\mathrm{down} = x_\mathrm{up}^2$ | @eq:por-loop | ống hở và thẳng, không có cái nút nào xuất hiện do ngẫu nhiên, và lớp áo như nhau trên cả hai lượt |
| $t = 0{,}354\,(5/{-\ln x})^{1/3}$ nm | @eq:por-layer | nitơ ở 77 K trên một thành thoáng. Đây là một phép khớp |
| $p = -4\gamma\cos\theta_\mathrm{c}/d$ | @eq:por-washburn-pressure | chất lỏng không thấm ướt, và trước đó lỗ trống |
| $d = 1{,}48/p$, với µm và MPa | @eq:por-mercury-rule | thuỷ ngân với 140° và 0,484 N/m |
| $v_\mathrm{p} = ah/m - 1/\rho$ | @eq:por-paper | chất rắn giữa các lỗ có khối lượng riêng $\rho$ |

## Điều gì hỏng, và cái gì giúp được

| Chỗ trượt | Cái gì giúp được |
| ------------------------------ | -------------------------------------------- |
| Quên lớp áo | Vẽ cái lỗ với hai lớp áo của nó, và cộng thêm $2t$ |
| Lẫn bán kính với bề rộng | Các công thức Kelvin có $r$, các bảng có $d$ |
| Lấy thể tích ở $x = 0{,}98$ | Hãy lấy ở chỗ đường cong phẳng. Đoạn cuối là của các khe |
| Thấy lỗ 3,7 nm trong mọi chất rắn | Xem lượt lên có cái bậc nào không |
| Từ thuỷ ngân mà đọc ra một cái hang | Lần nào cũng nói "cửa" |
| Lẫn MPa với bar | 1 MPa là 10 bar. Không khí có 0,1 MPa |

## Kí hiệu

| Kí hiệu | Ý nghĩa và đơn vị | Ở đâu |
| ------------ | -------------------------------------------- | ------------ |
| $d$, $w$ | bề rộng của một lỗ tròn và của một khe, nm hoặc µm | @sec:por-room-and-walls |
| $v_\mathrm{p}$ | thể tích các lỗ trong một gam, mL/g | @eq:por-room-and-walls |
| $A_\mathrm{s}$ | diện tích thành trong một gam, m²/g | @eq:por-room-and-walls |
| $r$ | bán kính của khoảng trống giữa các lớp áo, nm | @eq:por-free-room |
| $t$ | bề dày của lớp áo, nm | @eq:por-free-room |
| $x$ | áp suất tương đối, một số không có đơn vị | @def:bet-relative-pressure |
| $l_\mathrm{K}$ | độ dài Kelvin: 0,953 nm với nitơ ở 77 K; 1,05 nm với nước ở 25 °C | @thm:por-condensation |
| $x_\mathrm{up}$, $x_\mathrm{down}$ | chỗ một cái lỗ đầy, và chỗ nó cạn | @thm:por-loop |
| $\Delta v/\Delta d$ | chiều cao của một thanh trong đồ thị kích thước, mL/(g nm) | @def:por-size-distribution |
| $\theta_\mathrm{c}$ | góc tiếp xúc | @thm:por-washburn-pressure |

## Sáu câu hỏi cho ngày mai

Hãy trả lời khi đã gập sách, sau đây một ngày. Câu nào không nhớ ra thì đến mục ghi trong ngoặc.

1. Vì sao các nhà hoá học vạch ranh giới ở 2 nm và ở 50 nm? (@sec:por-what-fits-in)
2. Vì sao hơi có thể thành lỏng trong một cái lỗ ở $x = 0{,}4$? Hãy nói bằng một bề mặt. (@sec:por-hollow-face)
3. Trên lượt lên cái lỗ có mặt nào, và trên lượt xuống có mặt nào? (@sec:por-two-faces)
4. Vì sao MCM-41 hầu như không có vòng? (@sec:por-chance)
5. Làm sao bạn thấy được một mô hình của đồ thị kích thước là sai? (@sec:por-three-models)
6. Thuỷ ngân đo cái gì, cái cửa hay căn phòng, và vì sao? (@sec:por-door-not-room)
