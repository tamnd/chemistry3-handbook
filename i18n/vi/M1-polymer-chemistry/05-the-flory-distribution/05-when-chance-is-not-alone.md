---
title: Khi ngẫu nhiên không đứng một mình
source: content/M1-polymer-chemistry/05-the-flory-distribution/05-when-chance-is-not-alone.md
source_hash: 302c8eca
translator: agent:vi-2026-12
reviewed_by: ""
---

Một định luật tốt giúp bạn hai lần. Khi nó khớp, bạn biết điều gì đã xảy ra. Khi nó không khớp, bạn biết rằng đã xảy ra một điều khác. Phần này nói về cách dùng thứ hai.

## Một đường cong từ cái cột {#sec:flr-like-a-column}

Trước hết ta phải đặt định luật lên trục của một phép đo. Một cột gel xếp các mạch theo cỡ, và trục của nó là logarit của khối lượng: mỗi hệ số mười chiếm cùng một bề rộng (Chương 3). Trên một trục như thế các mạch dài bị ép sát vào nhau. Vì vậy đường cong có một hình dạng mới.

::: figure fig:flr-on-a-log-axis-like-sec {fig=m1-05-on-a-log-axis-like-sec width=1}
Ba ngọn đồi của @fig:flr-mass-share-three-conversions trên trục của một cột gel. Bây giờ chúng có cùng hình dạng và chỉ khác chỗ đứng. Kết quả tính.
:::

Hai điều đã đổi. Các ngọn đồi trở nên giống nhau về hình dạng, vì mọi phân bố Flory dài đều là cùng một đường cong ở một tỉ lệ khác. Và đỉnh không còn ở $X_\mathrm{n}$ nữa. Nó nằm ở $2X_\mathrm{n}$, gần trung bình khối. Định luật không đổi. Câu hỏi đã đổi: bây giờ mỗi dải có cùng một *hệ số* của độ dài chứ không phải cùng một số đơn vị.

Vậy hãy luôn nhìn cái trục trước khi đọc một cái đỉnh.

## Một con số 2,9 có thật {#sec:flr-real-curve}

Trong Chương 3 bạn đã làm việc với một polyethylene có thật, mẫu chuẩn SRM 1475. Trung bình số của nó là 18 310 g/mol, và trung bình khối là 53 070 g/mol [@nbs1475].

::: example ex:flr-two-point-nine (Có thể là một đám đông Flory không?)
Độ đa phân tán là $53\,070/18\,310 = 2{,}90$. Từ $\text{Đ} = 1 + p$ suy ra $p = 1{,}90$. Nhưng $p$ là một khả năng, và không khả năng nào lớn hơn 1.

Vậy các mạch này không phải đều được làm ra với một $p$.
:::

Khác ở chỗ nào? Hãy đặt một đường cong Flory có cùng trung bình số xuống dưới đường cong đo được (@fig:flr-flory-under-1475).

::: figure fig:flr-flory-under-1475 {fig=m1-05-flory-under-1475 width=1}
Phân bố đo được của SRM 1475 và định luật có cùng trung bình số. Đường cong đo được thấp hơn và rộng hơn. Dữ liệu: [@nbs1475]; định luật là kết quả tính.
:::

Đường cong đo được có nhiều hơn ở cả hai phía. Theo định luật thì 0,02 phần trăm khối lượng nằm trong các mạch trên 200 000 g/mol. Số đo là 3,4 phần trăm. Ở phía ngắn, định luật đặt 1,2 phần trăm khối lượng dưới 3000 g/mol, còn số đo là 1,8.

Những đường cong như thế từ đâu mà có? Cách dễ nhất là một hỗn hợp. Khi một chất xúc tác có vài loại chỗ để mạch lớn lên thì mỗi loại có $p$ riêng. Khi một cái nồi ấm hơn ở một bên thì cũng thế. Khi ấy có vài đám đông Flory trong một mẫu. *Một hỗn hợp các đám đông Flory dài có những trung bình khác nhau luôn có Đ lớn hơn 2.*

Nhưng hãy cẩn thận khi đi ngược lại. Một Đ bằng 2,9 cho bạn biết rằng không có một khả năng chung cho mọi mạch. Nó không cho bạn biết đó là vì lí do nào. Nhiều đường cong khác nhau có cùng một Đ. Muốn biết hơn thế, bạn phải nhìn cả đường cong, hoặc nhìn vào nhà máy.

## Hẹp hơn ngẫu nhiên {#sec:flr-narrower}

Một đám đông có thể hẹp hơn định luật không? Có, khi ai đó lấy đi một phần của sự ngẫu nhiên.

- *Mọi mạch bắt đầu cùng một lúc, và không mạch nào dừng.* Khi ấy mỗi mạch có cùng một thời gian để lớn. Độ dài vẫn khác nhau đôi chút, như số giọt mưa trên những viên gạch bằng nhau. Chương 10 làm ra những mạch như thế, với Đ gần 1,05.
- *Hai mạch nối nhau ở hai đầu đang lớn.* Mỗi nửa là một mạch Flory. Một nửa ngắn thường gặp một nửa dài, và tổng nằm gần trung bình hơn. Điều này cho Đ bằng 1,5, và bạn sẽ gặp nó ở Chương 7.
- *Mỗi mạch được chép theo một bản thiết kế.* Một tế bào làm ra một protein có đúng một độ dài, và Đ là 1.

| Đ | Trông nó thế nào | Một lí do cho ra nó |
| ---- | ------------------------ | ---------------------------------------- |
| 1 | một độ dài | chép theo một bản thiết kế, như protein |
| 1,05 | một ngọn đồi hẹp | mọi mạch bắt đầu cùng lúc, và không mạch nào dừng |
| 1,5 | hẹp hơn định luật | hai mạch ngẫu nhiên nối thành một |
| 2 | đường cong Flory | một khả năng cho mọi đầu |
| 3 | rộng hơn ở cả hai phía | vài đám đông trong một mẫu |
| 10 | một ngọn đồi rộng, hoặc hai ngọn đồi | những đám đông có trung bình rất khác nhau, hoặc mạch phân nhánh |

Table: Một độ đa phân tán có thể cho biết điều gì. Các con số đã làm tròn, và mỗi con số cũng có thể có những lí do khác.

## Trở về định luật {#sec:flr-exchange}

Có một con đường thứ hai dẫn đến phân bố Flory, và nó không cần mạch nào lớn lên cả. Trong một polyester nóng, các đầu không chỉ nối với nhau. Đầu alcohol của một mạch có thể tấn công một liên kết nối ở giữa một mạch khác. Liên kết nối mới đóng lại, và liên kết nối cũ mở ra (@fig:flr-pieces-are-exchanged). Bạn đã gặp nước đi này ở @exr:stg-name-the-moves.

::: figure fig:flr-pieces-are-exchanged {fig=m1-05-pieces-are-exchanged width=1}
Một đầu alcohol tấn công một liên kết nối của một mạch khác. Trước và sau đều có hai mạch, và số đơn vị vẫn thế. Nhưng các độ dài đã đổi.
:::

Hãy đếm các mạch: trước là hai, sau là hai. Đếm các đơn vị: không đổi. Vậy trung bình số ở nguyên chỗ cũ. Nhưng các mẩu bị cắt ở những chỗ ngẫu nhiên. Sau đủ nhiều lần trao đổi như thế, không ai còn nói được một mạch từ đâu đến, và mỗi liên kết nối nằm ở một chỗ ngẫu nhiên. Đó lại là phân bố Flory.

::: figure fig:flr-two-narrow-ones-become-one {fig=m1-05-two-narrow-ones-become-one width=1}
Các mạch 30 đơn vị và 90 đơn vị, số mạch mỗi loại bằng nhau. Các mẩu được trao đổi một cách ngẫu nhiên. Hai ngọn đồi hẹp tan vào một đường cong duy nhất của định luật, có trung bình 60 đơn vị. Mô phỏng, với định luật là đường liền.
:::

Một polyester hẹp không giữ được sự hẹp ấy khi bị giữ nóng. Trung bình số của nó không dời, mà Đ của nó vẫn đi về 2. Sự ngẫu nhiên rất kiên nhẫn.

::: figure fig:flr-check-what-happened {fig=m1-05-check-what-happened width=1}
Ba mẫu K, L và M trên trục của một cột gel. Kết quả tính.
:::

::: check chk:flr-when-chance-is-not-alone
1. Trong @fig:flr-check-what-happened, mẫu nào là một đám đông Flory, mẫu nào hẹp hơn, và mẫu nào là một hỗn hợp? Mẫu nào có thể do một sự polymer hoá sống làm ra?
2. Hai mẫu có cùng một Đ bằng 2,9. Chúng có cùng một đường cong không?
3. Một polyester bị giữ nóng trong một thời gian dài ở một chỗ kín, nên không gì rời đi. Đ của nó đã là 1,2. Điều gì xảy ra với trung bình số, và điều gì với trung bình khối của nó?
4. Một cột gel cho thấy đỉnh của một đường cong Flory ở 40 000 g/mol. Trung bình số là khoảng bao nhiêu?
:::
