---
title: Ánh sáng trong chất rắn
source: content/M3-materials-chemistry/09-light-in-solids/index.md
source_hash: 6816d581
translator: agent:vi-2026-12
reviewed_by: ""
---
Chiếc túi giấy của tiệm bánh có một vết. Trong túi đã có một món làm với bơ, và giấy hút lấy chất béo. Ban ngày, hãy giơ chiếc túi trước cửa sổ: vết ấy sáng như một tấm kính nhỏ. Bây giờ đặt túi lên một mặt bàn tối màu. Cũng vết ấy lại là chỗ tối nhất trên giấy (@fig:lum-opening).

Giấy thì trắng, còn chất béo gần như không màu. Không có gì bị cháy, và không có gì được nhuộm. *Chất béo đã làm gì với tờ giấy?*

::: figure fig:lum-opening {fig=m3-09-opening-spot-in-a-bag width=1}
Một chiếc túi, hai cách nhìn. Trước ánh sáng ban ngày, vết ấy sáng, còn trên mặt bàn tối, nó tối.
:::

Vết ấy có họ hàng. Nước đá trong suốt, còn tuyết trắng. Nước trong suốt, còn đám mây trắng. Tấm kính cửa sổ trong suốt, còn thuỷ tinh nghiền thành bột mịn thì trắng như bột mì. Trong mỗi cặp, chất là một. Bên màu trắng không chứa chất trắng nào cả.

Vậy vẻ ngoài không phải là của riêng một chất rắn. Nó đến từ ba điều cùng lúc: các electron làm gì với ánh sáng, ánh sáng phải đi qua bao nhiêu mặt, và giữa các mặt ấy có gì. Vùng cấm trong M2 Chương 8 là điều thứ nhất (@sec:mse-edge). Chương này thêm hai điều còn lại, rồi cho chúng đi làm.

::: figure fig:lum-three-views {fig=m3-09-three-views-window-glass width=1}
Kính cửa sổ với ba cách nhìn. Với mắt, đó là một tấm để nhìn xuyên qua. Các nguyên tử là một tấm lưới silicon và oxygen không có quy luật lặp lại. Trên giấy, đó là một vùng đầy, một vùng trống, và một vùng cấm mà ánh sáng nhìn thấy không vượt qua được.
:::

Trong tập này, mỗi chi tiết có một việc, và việc ấy quyết định thế nào là tốt. Với ánh sáng, chương này có năm việc. Mỗi việc có một con số cho biết bao nhiêu là đủ. Các con số ở cột cuối do chúng tôi tự chọn, để có một cái đích trước mắt.

| Chi tiết | Việc của nó | Thế nào là đủ |
| --- | --- | --- |
| tấm kính | cho ánh sáng ban ngày vào | 80 phần trăm đi qua |
| sợi thuỷ tinh | đưa một tín hiệu đi xa 100 km | 1 phần trăm đến nơi |
| lớp màng trên màn hình | trong suốt và dẫn được dòng điện | 85 phần trăm đi qua, một ô vuông dưới 100 Ω |
| lớp bột trong bóng đèn | đổi xanh lam thành vàng | chưa đến một phần năm thành nhiệt |
| lớp phủ trên cửa sổ | giữ hơi ấm trong phòng | mất nhiệt bằng một nửa kính trần |

Và đây là ý nghĩ mà chương này lấy đi của bạn: *vật trắng thì làm từ một chất trắng, còn vật trong suốt cho ánh sáng qua vì không có gì chắn đường.* Thuỷ tinh cũng đầy nguyên tử như phấn. Các electron của nó gặp ánh sáng trên suốt quãng đường.

## Mục tiêu

Sau chương này bạn có thể:

- tính phần ánh sáng mà một mặt hắt lại, từ hai con số;
- nói vì sao một chất rắn trong suốt, trắng, có màu hay là gương, và cần thay đổi gì để một chất trắng thành trong;
- nói ánh sáng ở lại trong sợi quang bằng cách nào, và tính còn lại bao nhiêu sau một quãng đường;
- giải thích làm sao một lớp màng vừa trong suốt vừa dẫn điện, và nó thành gương ở đâu;
- tính lượng nhiệt ít nhất mà một bóng đèn trắng có bột huỳnh quang phải toả ra;
- tính lượng nhiệt mà cửa sổ để mất, khi có và khi không có lớp màng bạc.

## Bạn đã sẵn sàng chưa?

1. Một chất rắn có vùng cấm 8 eV. Ánh sáng nhìn thấy có đủ năng lượng để đưa một electron vượt qua nó không?
2. Một sóng có bước sóng 500 nm trong không khí. Trên một phần mười milimét có bao nhiêu đỉnh sóng của nó?
3. $\sin 30°$ bằng bao nhiêu, và góc nào có sin bằng 0,5?
4. $\log_{10} 0{,}01$ là số nào? Còn $10^{-1{,}7}$ bằng bao nhiêu?

Đây là các câu trả lời. Ở câu 1 là không. Mỗi photon của ánh sáng nhìn thấy mang khoảng 1,8 đến 3,1 eV, nên chất rắn có vùng cấm này để nó đi qua (@eq:mse-edge). Ở câu 2 có 200 đỉnh, vì 100 000 nm chia cho 500 nm là 200. Ở câu 3, sin của 30° bằng 0,5, vậy góc ấy là 30°. Ở câu 4, số thứ nhất là −2. Số thứ hai là 0,020, tức là 2 phần trăm.

::: informal (Bạn cần gì từ các tập trước)
Ánh sáng là một sóng của điện trường, và nó đến thành từng gói, gọi là photon (@eq:fla-packet). Ánh sáng đỏ có bước sóng gần 700 nm, lục gần 550 nm, tím gần 400 nm. Chất rắn có các vùng năng lượng, và giữa vùng đầy cuối cùng với vùng trống đầu tiên là vùng cấm $E_\mathrm{g}$. Photon nào có năng lượng nhỏ hơn vùng cấm thì không tìm được bậc nào mà nó đủ sức trả.
:::

## Dự đoán

Một sợi thuỷ tinh mảnh như sợi tóc dài 100 km. Ánh sáng đi vào ở một đầu. Ở đầu kia còn bao nhiêu đi ra?

- *a*: không còn gì đo được;
- *b*: khoảng 2 phần trăm;
- *c*: khoảng một nửa.

Hãy chọn một câu và viết ra, kèm lí do của bạn. Nếu cần, hãy nghĩ đến một cái chai thuỷ tinh: nhìn từ cạnh, thuỷ tinh có màu lục sẫm. Câu trả lời có trong @sec:lum-loss.
