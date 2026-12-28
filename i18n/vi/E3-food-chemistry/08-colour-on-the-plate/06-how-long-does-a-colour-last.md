---
title: Một màu giữ được bao lâu?
source: content/E3-food-chemistry/08-colour-on-the-plate/06-how-long-does-a-colour-last.md
source_hash: 68594a4a
translator: agent:vi-2026-12
reviewed_by: ""
---

Một thứ nước uống được làm vào tháng Một và được uống vào tháng Sáu. Màu đỏ của nó đến từ ngô tím. Ngay từ tháng Một, người làm phải biết nước uống sẽ trông ra sao vào tháng Sáu. Muốn vậy cần một con số, một định luật, và phải biết rõ cả hai dùng được đến đâu.

## Định luật về phần còn lại {#sec:rgo-what-is-left}

Trong nhiều phản ứng kiểu này, mỗi phân tử tự vỡ ra, hoặc phản ứng với một thứ có rất dư, chẳng hạn nước. Khi ấy cứ mỗi giờ lại mất cùng một *phần*. Đó là sự mất đi bậc nhất, và bạn đã biết chu kì bán huỷ của nó (@eq:fas-half-life).

::: law law:rgo-colour-left (Phần màu còn lại) {lean="none: một định luật về sự giảm dần, lấy từ động học của phản ứng, dùng cho một màu"}
Nếu một sắc tố mất đi trong một phản ứng bậc nhất có chu kì bán huỷ $t_{1/2}$, thì phần còn lại sau thời gian $t$ là
$$ \frac{c}{c_0} = 2^{-t/t_{1/2}}. $$ {#eq:rgo-left}
Điều này đúng ở một nhiệt độ, một pH và một lượng không khí. Nếu các sản phẩm không hấp thụ ánh sáng ở cùng bước sóng ấy thì độ hấp thụ cũng giảm theo cùng một cách.
:::

Câu cuối nói về máy đo. Máy đo độ hấp thụ, và theo định luật Beer và Lambert, độ hấp thụ tỉ lệ với nồng độ của chất hấp thụ ánh sáng (@law:bee-beer-lambert). Nhưng một sản phẩm màu nâu thì hấp thụ ánh sáng ở mọi chỗ, mỗi chỗ một ít. Khi ấy máy thấy một "màu" không còn là màu của sắc tố nữa.

::: example ex:rgo-purple-corn (Một giờ ở 121 °C)
**Nước uống trong bồn nóng.** *Màu của ngô tím trong một thứ nước uống mẫu có chu kì bán huỷ 3,43 h ở 121 °C [@ali2026]. Sau 15, 30 và 60 phút, màu còn lại bao nhiêu?*

*Lời giải.* Với 15 phút, $t/t_{1/2} = 0{,}25/3{,}43 = 0{,}073$, và $2^{-0{,}073} = 0{,}95$. Với 30 phút là $2^{-0{,}146} = 0{,}90$, và với 60 phút là $2^{-0{,}292} = 0{,}82$.

*Kiểm tra.* Các tác giả thấy rằng 17,9 phần trăm đã mất sau 60 phút. Định luật cho 18,3 phần trăm. Hai con số khớp tốt, và chúng buộc phải khớp, vì chu kì bán huỷ được tính từ chính giờ ấy. Một phép thử dùng chính số liệu đã làm ra con số thì không phải là phép thử.
:::

::: figure fig:rgo-colour-left {fig=e3-08-colour-left width=1}
Phần còn lại, với các chu kì bán huỷ 1 h, 4 h và 16 h, tính bằng @eq:rgo-left. Bên trái là thang chia đều, bên phải là thang logarit. Ở bên phải, định luật bậc nhất nào cũng là một đường thẳng.
:::

Phía bên phải của @fig:rgo-colour-left là lí do khiến các nhà hoá học thích thang logarit. Một đường thẳng ở đó là dấu hiệu của sự mất đi bậc nhất. Dấu hiệu ấy tốt đến đâu thì bạn sẽ tìm ra trong @lab:rgo-a-half-life.

## Một chu kì bán huỷ vô lí {#sec:rgo-no-sense}

Cũng bài báo ấy có bốn chu kì bán huỷ cho cùng một thứ bột: 39,1 h ở 50 °C, 4,27 h ở 70 °C, 2,22 h ở 90 °C, và 3,43 h ở 121 °C [@ali2026]. Hãy xem lần lượt từng con số.

Từ 50 °C lên 70 °C, màu mất nhanh gấp 9,2 lần. Đó là hệ số 3,0 cho mỗi 10 °C. Từ 70 °C lên 90 °C, nó chỉ nhanh gấp 1,9 lần, tức hệ số 1,4 cho mỗi 10 °C. Còn từ 90 °C lên 121 °C, nó *chậm hơn*. Chưa phản ứng nào ta gặp cho đến giờ làm như vậy.

Đã có gì sai? Có lẽ phép đo chẳng có gì sai. Các phép thử không kéo dài như nhau. Phép thử ở 121 °C dừng sau một giờ, khi vẫn còn 82 phần trăm. Chu kì bán huỷ lấy từ một phép thử như thế là một phép ngoại suy. Nó nói sẽ mất bao lâu nếu mọi chuyện cứ tiếp diễn như trong giờ đầu. Còn phép thử ở 50 °C kéo dài 72 giờ. Cuối cùng còn 14 phần trăm, trong khi @eq:rgo-left cho 28 phần trăm với chu kì bán huỷ ghi trong bảng. Vậy ở đó sự mất màu nhanh dần theo thời gian, hoặc nó không có bậc nhất.

Từ đây rút ra ba điều, và chúng có ích không chỉ cho màu sắc. Một chu kì bán huỷ dài hơn phép thử là một lời dự báo. Chỉ so sánh được hai chu kì bán huỷ khi cả hai phép thử đã đi qua cùng một đoạn giảm. Và một bảng hằng số tốc độ thì cần được xem lại đơn vị. Trong bảng này, đơn vị in ra là "mỗi phút", nhưng ba trong bốn hằng số chỉ khớp với chu kì bán huỷ của chúng nếu đó là mỗi giờ.

## Nóng và ngắn, hay mát và dài? {#sec:rgo-warm-and-short}

Các lát đào đỏ khô trong 180 phút ở 70 °C và trong 270 phút ở 50 °C [@tan2022]. Trong không khí nóng, mỗi phút mất nhiều sắc tố hơn. Trong không khí mát thì có nhiều phút hơn. Bên nào thắng? Trong nghiên cứu ấy, sự mất mát lớn nhất ở 70 °C, nhưng ba nhiệt độ không khác nhau quá mức tản mát của các mẫu.

Còn có một điều bất ngờ. Một trong hai sắc tố chính, cyanidin 3-glucoside, lúc đầu *tăng* rồi sau mới giảm. Một định luật chỉ biết có giảm thì không có chỗ cho chuyện này. Có thể mô đã mở ra và thả thêm sắc tố, hoặc một chất khác đã biến thành nó. Bài báo không nói chắc là cách nào.

Vậy với một thức ăn thật, câu hỏi có ba phần, và đó là quy tắc của cuốn sách này: bao nhiêu, bao lâu, ấm đến đâu. Với một thứ nước uống ở 121 °C trong vài phút, mất vài phần trăm. Cũng thứ nước uống ấy, để trên kệ nửa năm, có thể mất hết.

## Màu cho biết gì, và không cho biết gì {#sec:rgo-what-it-tells}

| Bạn thấy | Nó cho biết | Nó không cho biết |
| ------------ | ------------ | ------------ |
| thịt nâu ở mặt trên | sắt đã mất một electron; nó đã gặp một ít oxygen trong một thời gian | có vi sinh vật hay không, và bao nhiêu |
| thịt đỏ tươi | có nhiều oxygen, hoặc NO hay một vị khách khác bám chặt | nó bao nhiêu ngày tuổi |
| thịt xay nâu ở bên trong sau khi nấu | protein đã mở ra | rằng nó đã đủ nóng [@carpenter2024] |
| đậu cô ve màu ô liu | ở lâu trong nhiệt, hoặc có acid | rằng đậu đã cũ |
| nước bắp cải tím xanh lam | có kiềm, hoặc có một kim loại | là cái nào trong hai |
| nước uống nhạt màu | thời gian, ánh sáng, hơi ấm, hoặc pH không hợp | nó có bao nhiêu vitamin |

Dòng thứ ba cần nói thêm một lời. Trong thịt bò xay lấy từ gói có nhiều oxygen, sắt đã sẵn sàng hoá nâu, và nó có thể hoá nâu trong chảo trước khi thịt đạt đến nhiệt độ giết được vi trùng [@carpenter2024]. Trông nó đã chín mà thật ra chưa. Vậy màu không thay được nhiệt kế. Theo chiều ngược lại, thịt có thể đã đạt nhiệt độ ấy mà vẫn hồng. Dù theo chiều nào, mắt cũng không biết được.

::: check chk:how-long-does-a-colour-last
1. Một màu có chu kì bán huỷ 6 tuần. Sau 12 tuần còn lại bao nhiêu, và sau 3 tuần còn lại bao nhiêu?
2. Một phép thử kéo dài hai ngày, và còn 95 phần trăm màu. Bản báo cáo ghi "chu kì bán huỷ 27 ngày". Bạn muốn biết điều gì?
3. Các điểm của một màu nằm trên một đường thẳng ở thang logarit. Độ dốc của đường ấy cho bạn điều gì?
4. Một gói thịt xay đỏ ở bên ngoài và nâu ở bên trong. Hãy nêu một lí do không liên quan gì đến tuổi của thịt.
:::
