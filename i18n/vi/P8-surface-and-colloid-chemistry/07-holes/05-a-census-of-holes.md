---
title: Tổng điều tra các lỗ
source: content/P8-surface-and-colloid-chemistry/07-holes/05-a-census-of-holes.md
source_hash: b36d2cc6
translator: agent:vi-2026-12
reviewed_by: ""
---

MCM-41 có một cái bậc, nên ta cho nó một bề rộng. Một thứ gel khô có những lỗ đủ mọi bề rộng, và đường cong của nó đi lên mà không có bậc rõ ràng. *Có đếm được chúng, từng loại một, như đếm dân của một thành phố không?*

## Từ một cái bậc đến một danh sách {#sec:por-step-to-list}

Hãy đi xuống theo đường cong, từ bên phải, bằng những bước nhỏ. Ở mỗi bước, $x$ thấp đi một chút. Khi ấy các lỗ nằm giữa hai bề rộng mất chất lỏng của chúng, và cái cân cho biết đó là bao nhiêu. Vậy mỗi bước trên đường cong cho một thanh trên hình vẽ: *từng này thể tích thuộc về các lỗ có bề rộng này.*

::: definition def:por-size-distribution (Phân bố kích thước mao quản) {lean="none: một định nghĩa"}
**Phân bố kích thước mao quản** của một chất rắn cho biết thể tích các lỗ của nó chia ra sao theo bề rộng. Trên trục đứng là thể tích cho mỗi nanômét bề rộng, $\Delta v/\Delta d$, tính bằng mL/(g nm). Vì thế *diện tích* của một thanh là một thể tích, và mọi thanh cộng lại là thể tích của các lỗ.
:::

::: figure fig:por-step-to-list {fig=p8-07-from-step-to-list interactive=step-to-list width=1}
Trên: một đường cong có một bậc. Dưới: danh sách rút ra từ nó. Bậc nằm xa về bên phải nghĩa là lỗ rộng, và bậc dốc nghĩa là các lỗ giống nhau. Một chất rắn tính ra.
:::

Ba người đã làm việc này thành một quy trình mà ngày nay vẫn dùng: Barrett, Joyner và Halenda, và nó mang ba chữ cái của họ, BJH. Chúng tôi chưa được xem bài báo của họ. Quy trình ấy có thêm một ý nữa, và bạn làm bằng tay được.

::: example ex:por-census (Hai thanh cho MCM-41)
*Câu hỏi.* Trên lượt xuống, MCM-41 giữ 8,66 mmol/g ở $x = 0{,}422$, rồi 7,21 ở 0,394 và 5,76 ở 0,362. Những lỗ nào đã cạn, và chúng có bao nhiêu thể tích?

*Các bề rộng.* Ba áp suất ứng với 3,48; 3,29 và 3,08 nm. Vậy bước thứ nhất là của các lỗ gần 3,4 nm và bước thứ hai là của các lỗ gần 3,2 nm.

*Chất lỏng đã rời đi.* Mỗi bước cho 1,45 mmol/g, và ở thể lỏng thì đó là $1{,}45\times0{,}0346 = \qty{0.050}{mL/g}$.

*Ý chính.* Đó chưa phải là thể tích của các lỗ. Khi một cái lỗ cạn, chỉ phần giữa đi ra, còn lớp áo ở lại. Phần giữa có bán kính $r = \qty{1.07}{nm}$, còn cả cái lỗ có $d/2 = \qty{1.69}{nm}$. Vậy cái lỗ lớn gấp $(1{,}69/1{,}07)^2 = 2{,}5$ lần phần giữa của nó.

*Các thanh.* $0{,}050\times2{,}5 = \qty{0.125}{mL/g}$ cho mỗi bước trong hai bước. Hãy chia cho bề rộng của các bước, 0,19 và 0,21 nm. Các thanh cao 0,65 và 0,60 mL/(g nm).

*Kiểm tra.* Bên cạnh chúng còn hai thanh nhỏ, từ 0,44 đến 0,42 và từ 0,36 đến 0,33. Tất cả cộng lại là 0,30 mL/g. Trong @ex:por-mcm, cả chất rắn giữ 0,31 mL/g ngay phía trên bậc. Vậy cuộc tổng điều tra đã tìm ra mọi cái lỗ.
:::

Lớp áo ở lại cũng mỏng đi sau mỗi bước, và việc này cũng cho ra một ít khí. Một chương trình lo phần ấy. Ở đây nó làm các thanh thay đổi chưa đến một phần mười.

## Ba mô hình, ba kích thước {#sec:por-three-models}

Hãy xem những gì đã đi vào danh sách: một cái lỗ tròn, hở hai đầu, một mặt như quả cầu, một sức căng như trên mặt ao, một lớp áo như trên thành thoáng. Đường cong không biết gì về tất cả những thứ ấy. *Chúng ta* đã đặt chúng vào. Nếu có người đặt vào những thứ khác thì sao?

::: figure fig:por-which-model {fig=p8-07-which-model width=1}
Cùng những điểm của MCM-41, đọc theo hai cách. Với mặt cầu, các lỗ rộng 3,3 nm. Với mặt ống, trên lượt lên, chúng rộng 2,3 nm. Dấu thứ ba là bề rộng tính từ thể tích và thành, không cần mặt nào. Chúng tôi tính từ các điểm trong [@pygaps2026].
:::

| Mô hình | Các điểm | Bề rộng | Thể tích các lỗ trong danh sách |
| :-------------------------- | :------------- | -------: | -------: |
| mặt cầu | lượt xuống | 3,3 nm | 0,31 mL/g |
| mặt ống | lượt lên | 2,3 nm | 0,51 mL/g |
| bốn lần chỗ chứa chia cho thành | lớp và thể tích | 3,5 nm | 0,31 mL/g, lấy từ đường cong |

Table: Một chất rắn, ba bề rộng.

Bề rộng nào đúng? Đừng hỏi công thức nào trông đẹp hơn. Hãy để chất rắn trả lời. Với mặt ống, danh sách có 0,51 mL lỗ trong một gam. Nhưng một gam chỉ giữ 0,31 mL khi các lỗ đã đầy. *Một cuộc tổng điều tra tìm ra nhiều người hơn số giường của thành phố thì sai.* Vậy mặt ống bị loại. Lí do nằm ở @sec:por-chance: trong những lỗ nhỏ thế này, một cái nút tình cờ xuất hiện, và không ai đợi đến khi lớp áo hết đường.

Hai cách kia gần nhau, nhưng không trùng nhau. Một bản thảo (chưa qua phản biện) từ nước Bỉ có một trường hợp tương tự, một silica có lỗ rộng hơn. Nitơ cho 10,0 nm, tia X cho 9,0 nm, và ảnh của kính hiển vi điện tử cho 5,2 nm [@gommes2026]. Mỗi cách trong ba cách nhìn vào một thứ khác: vào một thể tích chất lỏng, vào trung bình của nhiều lỗ, vào cái bóng của vài lỗ. *Bề rộng của một cái lỗ gắn với phương pháp đo nó.* Hãy ghi phương pháp bên cạnh con số.

::: figure fig:por-room {fig=p8-07-room-in-a-gram width=1}
Bốn chất rắn giữ bao nhiêu nitơ lỏng trong một gam. Phần đậm đã có ở $x = 0{,}01$, phần giữa đến thêm cho tới $x = 0{,}5$, và phần nhạt đến thêm cho tới $x = 0{,}9$. Từ các điểm trong [@pygaps2026].
:::

@fig:por-room đặt bốn chất rắn cạnh nhau. Zeolite có phần lớn chỗ chứa trong những lỗ hẹp nhất. Than cũng thế, và nó có nhiều chỗ chứa hơn. MCM-41 đầy lên ở quãng giữa, còn silica gồm những quả cầu đặc thì đầy sau cùng. Nếu phải gọi tên từng chất rắn chỉ từ ba con số, bạn làm được.

## Đọc một đồ thị kích thước như thế nào {#sec:por-read-a-plot}

Đồ thị kích thước trong một bài báo trông như tấm ảnh chụp các lỗ. Thật ra nó là một phép tính kèm những giả thiết. Trước khi tin nó, hãy hỏi:

1. *Khí nào, lượt nào, mô hình nào?* Nếu không ghi ở đó thì cái đỉnh không có ý nghĩa.
2. *Có một đỉnh gần 3,7 nm lấy từ lượt xuống không?* Có thể nó thuộc về nitơ (@sec:por-false-step).
3. *Các thanh cộng lại có đúng không?* Thể tích của chúng phải bằng thể tích ở đoạn nằm ngang của đường cong.
4. *Trên đường cong có bậc nào không?* Một cái đỉnh mà không có bậc là do phép tính chứ không do chất rắn.

::: check chk:por-census
1. Một đường cong có hai bậc, một ở $x = 0{,}50$ và một ở 0,90. Các đỉnh trong danh sách nằm ở đâu?
2. Vì sao phải nhân lượng chất lỏng đã rời đi với một thừa số lớn hơn 1?
3. Thừa số ấy lớn hơn ở lỗ hẹp hay ở lỗ rộng?
4. Danh sách của một chất rắn cộng lại được 0,80 mL/g. Đường cong nằm ngang ở 23 mmol/g. Danh sách ấy có tốt không? (1 mmol/g là 0,0346 mL/g.)
:::
