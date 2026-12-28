---
title: Giữ lại hay dẫn đi
source: content/M3-materials-chemistry/10-heat/06-hold-back-or-lead-away.md
source_hash: 431b039c
translator: agent:vi-2026-12
reviewed_by: ""
---
"Chúng tôi cần một vật liệu cho nhiệt." Với câu này thì không ai bắt đầu được. Nhiệt phải ở ngoài, phải đi khỏi, hay phải đợi? Mỗi việc trong ba việc cần một chất rắn khác.

## Giữ nó lại {#sec:xpn-hold-back}

Trong tuabin của máy bay, luồng khí nóng hơn mức mà kim loại của cánh tuabin chịu được. Cánh này rỗng, và không khí mát chạy bên trong. Bên ngoài nó có một lớp phủ gốm mỏng, thường là zirconia (zirconium oxide) có một ít yttria (yttrium oxide). NASA nghiên cứu các lớp phủ như vậy từ những năm 1940 [@miller2009].

::: figure fig:xpn-coat {fig=m3-10-coat-of-a-blade width=1}
Một thành nằm giữa khí nóng và không khí mát. Nhiệt độ dốc mạnh trong lớp phủ và thoải trong kim loại. Các bề dày không theo cùng một tỉ lệ.
:::

Lớp phủ làm được bao nhiêu? Một lớp phủ phun có khoảng 1,0 W/(m K) khi còn mới. Một miếng đặc của cùng loại gốm ấy có 2,0 đến 2,3 [@zhu2001]. Chỗ khác nhau là do rất nhiều lỗ rỗng dẹt, và mỗi lỗ rỗng là một bức tường đối với nhiệt. Hãy lấy một lớp phủ dày 0,25 mm và một mật độ dòng $\qty{1.0e6}{W/m^2}$, cả hai do chúng tôi chọn. Độ giảm nhiệt độ là
$$ \Delta T = \frac{J_q\,d}{\lambda_\mathrm{th}} = \frac{10^{6} \times \qty{0.25e-3}{}}{\qty{1.0}{}} = \qty{250}{K} . $$
Kim loại bên dưới mát hơn đúng chừng ấy, nhờ một lớp phủ không dày hơn ba tờ giấy.

Nhưng lớp phủ già đi. Sau hai mươi giờ trong cái nóng của phép thử, cũng bản báo cáo ấy cho 1,4 W/(m K). Các lỗ rỗng đã khép lại. Bây giờ độ giảm chỉ còn 179 K. Và còn một khó khăn thứ hai, bạn đã biết từ @sec:xpn-tied. Lớp phủ và kim loại không nở như nhau, và ở mỗi chuyến bay lớp phủ lại bị kéo rồi bị đẩy. Vậy lớp phủ phải làm ba việc: giữ nhiệt lại, nở như kim loại, và không thay đổi theo thời gian. Nếu chỉ tìm độ dẫn thấp nhất thì chẳng ai tìm ra nó.

## Dẫn nó đi {#sec:xpn-lead-away}

Cái đế của con chip là công việc ngược lại, và @ex:xpn-chip đã làm nửa đầu. Bây giờ hãy viết ra toàn bộ công việc. Bốn dòng dưới đây là bốn dòng của Chương 1.

| | Đế dưới con chip |
| --- | --- |
| Chức năng | Dẫn 10 W ra khỏi 1 cm² và giữ dòng điện lại. |
| Điều kiện | Không có dòng điện qua đế. Độ giảm nhiều nhất 5 K. Nở ít hơn 10 phần triệu cho mỗi kelvin, vì silicon có 2,3. |
| Mục đích | Rẻ nhất, khi các điều kiện đã được giữ. |
| Tự chọn | Chất rắn, và bề dày từ 0,5 đến 2 mm. |

Các con số trong điều kiện là tự chọn. Hãy cầm chúng đi qua Bảng G ở @sec:xpn-what-stops. Đồng và nhôm dẫn điện, nên bị loại. Thuỷ tinh hữu cơ làm giảm nhiệt độ quá nhiều. Alumina qua được với 3,0 K và 4,6 phần triệu. Aluminium nitride có độ giảm nhỏ hơn, nhưng bảng của chúng ta không có giá trị cho độ nở của nó. Vì vậy ta chưa thể nói là nó qua được. Với *mục đích* này, alumina thắng, vì nó là chất thông dụng. Hãy đổi 10 W thành 100 W, và alumina làm giảm 30 K. Khi ấy nó bị loại, và còn lại chất kia, nếu độ nở của nó giữ đúng điều kiện.

Vậy công việc đã quyết định, chứ không phải chất rắn. Một con số trong điều kiện thay đổi, thế là lựa chọn đầu tiên không còn.

## Để nó đợi {#sec:xpn-wait}

Có khi nhiệt đến vào buổi trưa mà đến đêm mới cần. Kho chứa có thể là một chất rắn ấm, và @sec:xpn-gram-or-litre cho biết nó chứa được bao nhiêu. Nhưng có một mẹo. Khi một chất rắn *nóng chảy*, nó nhận nhiệt mà không ấm lên.

::: figure fig:xpn-store {fig=m3-10-store-that-melts width=1}
Nhiệt mà một gam nhận vào, theo nhiệt độ, cho một loại sáp và cho nước. Sáp là octadecane, và chúng tôi chỉ vẽ chỗ nóng chảy của nó cùng 2 J/(g K) ở trước và sau đó, một giá trị tự chọn.
:::

Octadecane là một loại sáp có 18 nguyên tử carbon trong mỗi phân tử. Nó nóng chảy ở 28 °C và lúc ấy nhận 242 J/g [@webbookoctadecane2026]. Nước ấm lên 20 K thì nhận 84 J/g. Vậy một gam sáp chứa nhiều gấp ba, mà trong một khoảng nhiệt độ hẹp hơn nhiều. Nước đá ở 0 °C còn nhận nhiều hơn nữa, 334 J/g [@osborne1939], nhưng chẳng ai muốn một căn phòng 0 °C.

Sáp cũng có mặt yếu, và đó lại là độ dẫn nhiệt. Nó dẫn nhiệt kém. Nhiệt phải đi vào giữa kho, xuyên qua phần sáp đã chảy. Vì vậy một kho như thế gồm những hạt nhỏ, hoặc có các lá kim loại bên trong. Lại một lần nữa, một chất rắn không làm hết được cả công việc.

## Bốn dòng trước mỗi lần chọn {#sec:xpn-four-lines}

Hãy nhìn lại cái tay cầm ở đầu chương. Bây giờ bạn cũng viết được các dòng của nó.

| | Tay cầm của chảo |
| --- | --- |
| Chức năng | Đỡ một cái chảo 2 kg và giữ nhiệt khỏi bàn tay. |
| Điều kiện | Dưới 43 °C ở chỗ tay nắm. Chịu được 180 °C ở gốc, và chịu được nước. |
| Mục đích | Nhẹ nhất. |
| Tự chọn | Chất rắn, chiều dài đến 20 cm, và hình dạng tiết diện. |

Gỗ giữ nhiệt tốt nhất, nhưng gốc 180 °C làm nó nâu đi, và nước làm nó trương lên. Thép không gỉ chịu được cả hai, và cách chảo 12 cm thì nó đủ mát. Vậy quyết định đã ngăn vết bỏng không phải là một chất rắn. Đó là một dòng chữ có một con số: *dưới 43 °C ở chỗ tay nắm*. Có người đã viết dòng ấy trước khi ai đó nghĩ đến thép.

::: check chk:xpn-lines
1. Trong ba việc, giữ lại, dẫn đi hay để đợi, miếng lót tay làm việc nào? Còn đáy của cái chảo?
2. Bảng cho con chip nêu điều kiện 5 K. Với 10 W trên 1 cm², đế bằng alumina được dày bao nhiêu?
3. Một ngôi nhà cần một kho nhận nhiệt ở 28 °C. Nhiệt lượng 10 MJ phải vào được kho. Cần bao nhiêu kilôgam octadecane?
4. Có người viết "Mục đích: một vật liệu có độ dẫn nhiệt thấp". Vì sao đó không phải là một mục đích?
:::
