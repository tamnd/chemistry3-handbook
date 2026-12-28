---
title: Sáu mươi mốt phòng thí nghiệm
source: content/P8-surface-and-colloid-chemistry/06-layers-on-layers/05-sixty-one-laboratories.md
source_hash: 58e32717
translator: agent:vi-2026-12
reviewed_by: ""
---

Một quy tắc chỉ có ích khi người ta dùng nó, và dùng nó theo cùng một cách. *Làm thế nào để biết họ có làm thế không?*

## Cùng một bộ điểm {#sec:bet-one-set}

Năm 2022, một nhóm đã làm một việc đơn giản mà khôn ngoan. Họ lấy đường cong của 18 chất rắn. Họ xoá tên và đổi thang của từng đường. Rồi họ gửi cùng những tệp ấy đến 61 phòng thí nghiệm, với một yêu cầu duy nhất: hãy tính diện tích BET [@osterrieth2022].

Hãy nghĩ xem phép thử này *không* có những gì. Không ai cân, không ai làm lạnh, không có khí nào rò. Bột như nhau, vì làm gì có bột. Phương trình như nhau, và nó đã hơn tám mươi tuổi. Điều duy nhất còn lại là việc chọn cửa sổ.

::: figure fig:bet-areas-of-61 {fig=p8-06-areas-of-61 width=1}
Tám trong 18 chất rắn. Điểm là trung bình của các phòng thí nghiệm, và thanh dài bằng khoảng cách từ kết quả thấp nhất đến kết quả cao nhất. Chúng tôi biết độ dài của thanh mà không biết vị trí của nó, nên chúng tôi đặt nó quanh trung bình. Số liệu của nghiên cứu ấy [@osterrieth2022].
:::

Không chất nào trong 18 chất rắn được tất cả cùng tính ra một số. Khoảng cách nhỏ nhất giữa kết quả cao nhất và thấp nhất là 356 m²/g, ở một zeolite có khoảng 800. Đó là gần một nửa của chính giá trị ấy, từ cùng một tệp.

## Trường hợp tệ nhất {#sec:bet-one-case}

::: figure fig:bet-one-case {fig=p8-06-one-case-far-apart width=1}
NU-1104, một tệp. Kết quả thấp nhất là 1757 và cao nhất là 9341 m²/g.
:::

Với chất rắn NU-1104, một phòng thí nghiệm được 1757 và một phòng khác được 9341 m²/g. Số sau gấp hơn năm lần số trước [@osterrieth2022]. Vậy đáp án thứ ba trong câu hỏi của chúng ta là đúng, mà vẫn còn quá nhẹ tay.

Những người này có cẩu thả không? Trong các phòng thí nghiệm, 90 phần trăm nói rằng họ đã dùng các quy tắc của Rouquerol [@osterrieth2022]. Vậy phần lớn biết bốn quy tắc. Nhưng thường có nhiều cửa sổ cùng giữ được chúng. Đường cong của NU-1104 đi lên theo bậc. Người ta có thể đặt cửa sổ trước một bậc hoặc sau bậc ấy.

Hãy nhìn một độ phân tán như thế bằng con mắt của F3. Độ phân tán của một phép đo lặp lại sẽ nhỏ đi khi bạn lấy trung bình của nhiều lần. *Độ phân tán này không do ngẫu nhiên.* Ngày mai mỗi phòng thí nghiệm sẽ lại được đúng con số của mình. Nó đến từ những quyết định, và trung bình của các quyết định không phải là con số tốt hơn. Nó chỉ là một trung bình.

## Để một chương trình chọn? {#sec:bet-let-a-program}

Các tác giả đã viết một chương trình, BETSI. Nó thử mọi cửa sổ có thể có, bỏ hết những cửa sổ phạm một quy tắc, rồi lấy một trong số còn lại theo một công thức cố định [@betsi2026]. Hai người dùng nó sẽ được cùng một con số.

Đó có phải là con số *đúng* không? Hãy cẩn thận. Với NU-1104, chương trình cho 5684 m²/g, và trong những cửa sổ mà nó cho phép, các kết quả vẫn chênh nhau 235. Điều nó bỏ đi là bàn tay của con người. Nếu một chất rắn không có lớp thứ nhất rõ ràng, chương trình cũng không tạo ra được lớp ấy.

| Chất rắn | Trung bình của 61 | Cao nhất trừ thấp nhất | BETSI |
| :--- | ---: | ---: | ---: |
| HKUST-1 | 1520 | 583 | 1556 |
| Zeolite-13X | 813 | 356 | 833 |
| MCM-41 | 994 | 1186 | 1001 |
| ZIF-8 | 1672 | 2085 | 1709 |
| NU-1104 | 5553 | 7584 | 5684 |

: Năm trong 18 chất rắn, tất cả tính bằng m²/g [@osterrieth2022].

Hãy nhìn MCM-41. Trung bình của nó và giá trị của chương trình lệch nhau chưa đến 1 phần trăm. Vậy mà có một cặp phòng thí nghiệm cách nhau 1186, nhiều hơn cả chính diện tích ấy. *Một trung bình đẹp có thể che giấu một đám đông hỗn loạn.*

## Hãy ghi ra {#sec:bet-write-it-down}

Vậy một người có thể làm gì? Với người khác thì không nhiều. Nhưng ai cũng nói được mình đã làm gì. Nghiên cứu ấy yêu cầu lúc nào cũng ghi khoảng áp suất và số điểm bên cạnh mỗi diện tích [@osterrieth2022]. Chúng tôi sẽ viết thế này:

> Diện tích BET 217 m²/g (nitơ, 77 K, 0,162 nm², cửa sổ 0,05 đến 0,30, 9 điểm, $C$ = 21).

::: figure fig:bet-write-down {fig=p8-06-what-to-write-down width=1}
Một kết quả và sáu bạn đi kèm. Có chúng, ai cũng làm lại được phép tính. Không có chúng, chẳng ai làm được.
:::

Đó chỉ là một dòng chữ, và nó chẳng tốn gì. Còn có một việc tốt hơn nữa. *Hãy tặng lại các điểm đo.* Diện tích là một ý kiến về đường cong. Đường cong mới là thứ đã được đo. Chính các tác giả nói thế: thí nghiệm "là đường đẳng nhiệt hấp phụ", và "không phải là diện tích BET" [@osterrieth2022].

::: check chk:bet-sixty-one
1. Vì sao người ta đổi thang của từng đường cong trước khi gửi tệp đi?
2. Cả 61 kết quả đều đến từ một tệp. Độ phân tán của chúng có cho bạn biết dụng cụ đo tốt đến mức nào không?
3. Hai bài báo cho 1450 và 1520 m²/g với cùng một chất rắn. Không bài nào in cửa sổ. Chất rắn thứ hai có tốt hơn không?
4. Bạn sẽ thêm gì vào câu "diện tích bề mặt: 900 m²/g"?
:::
