---
title: Một dây chuyền phân nhánh
source: content/P4-chemical-kinetics/10-chains/06-a-chain-that-branches.md
source_hash: 848fd964
translator: agent:vi-2026-12
reviewed_by: ""
---

Cho đến giờ, mỗi giai đoạn của một vòng có một hạt mang ở bên trái và một ở bên phải. Vì vậy các lần khởi đầu mang hạt mang đến, các lần kết thúc lấy chúng đi, và số hạt mang dừng ở một mức. Nếu một giai đoạn cho *hai* hạt từ một hạt, như trong @fig:whl-branch, thì sao?

::: figure fig:whl-branch {fig=p4-10-one-becomes-two width=0.8}
Một giai đoạn tự đặt ra: một hạt mang X gặp một phân tử A và hai hạt mang bay ra. Số hạt mang tăng thêm một.
:::

::: definition def:whl-branching (Phân nhánh dây chuyền) {lean="none: một định nghĩa, không có gì để chứng minh"}
Trong một giai đoạn **phân nhánh dây chuyền**, số hạt mang đi ra nhiều hơn số hạt mang đi vào.
:::

Từ một bạn được hai, từ hai được bốn, rồi tám. Sau hai mươi lượt có một triệu. @fig:whl-tree đặt điều này cạnh một dây chuyền thường. Định luật của một cây gia phả không phải là định luật của một hàng dọc.

::: figure fig:whl-tree {fig=p4-10-tree-against-line width=1}
Bốn lượt. Bên trái, một dây chuyền chỉ quay: một hạt mang vẫn là một. Bên phải, một dây chuyền phân nhánh ở mỗi lượt: 1, 2, 4, 8, 16.
:::

Nhưng mỗi hạt mang cũng có thể gặp kết thúc của nó. Vậy đây là một cuộc đua. Số hạt mang đến từ các nhánh nhiều hơn, hay số hạt mất đi trong các lần kết thúc nhiều hơn? Hãy đếm cả hai cho một hạt mang trong một đơn vị thời gian, rồi lấy hiệu. Gọi hiệu ấy là $\varphi$ (đọc là *phi*). Nó là số nhánh trừ số lần kết thúc.

## Cuộc đua {#sec:whl-race}

::: law law:whl-growth (Sự tăng của các hạt mang) {lean="none: một mô hình với các con số không đổi"}
Cho các lần khởi đầu tạo ra $\sigma$ (đọc là *xích-ma*) hạt mang trong mỗi đơn vị thời gian, và cho mỗi hạt mang thêm $\varphi$ vào số hạt mang trong thời gian ấy. Khi đó
$$ \frac{\mathrm{d}n}{\mathrm{d}t} = \sigma + \varphi n, \qquad n = \frac{\sigma}{\varphi}\left(e^{\varphi t} - 1\right). $$ {#eq:whl-growth}
:::

Ở đây $\sigma$ đếm hạt mang chứ không đếm lần khởi đầu: một lần khởi đầu cho hai hạt mang thì tính là hai.

Một chữ cái quyết định tất cả, và đó là $\varphi$. Nếu $\varphi$ nhỏ hơn 0 thì hàm mũ tắt dần, và $n$ dừng ở $\sigma/|\varphi|$. Đó là trạng thái dừng quen thuộc. Nếu $\varphi$ lớn hơn 0 thì không có mức nào cả. Và để đi từ trường hợp thứ nhất sang trường hợp thứ hai thì chẳng cần thay đổi nhiều.

::: example ex:whl-growth (Năm hiệu số)
Trong mỗi đơn vị thời gian có một hạt mang ra đời. Sau 10, 20 và 50 đơn vị có bao nhiêu hạt?

| $\varphi$ | $n$ lúc 10 | $n$ lúc 20 | $n$ lúc 50 |
| --- | --- | --- | --- |
| −1 | 1,0 | 1,0 | 1,0 |
| −0,1 | 6,3 | 8,6 | 9,9 |
| 0 | 10 | 20 | 50 |
| 0,1 | 17 | 64 | 1474 |
| 1 | 22 025 | 490 triệu | 5 × 10²¹ |

*Hãy nhìn hàng thứ hai và hàng thứ tư.* Lúc 10, chúng là 6 và 17, và bạn có thể tưởng chúng cùng một loại. Lúc 50, một bên đã đứng yên ở 10, còn bên kia đã vượt quá một nghìn và sẽ không bao giờ đứng yên. Giữa hai bên chỉ là một thay đổi nhỏ của $\varphi$ khi nó đi qua 0.
:::

Trong @fig:whl-runaway, năm đường ấy chạy cạnh nhau.

::: figure fig:whl-runaway {fig=p4-10-steady-or-runaway width=1}
Số hạt mang cho năm giá trị của $\varphi$. Trục tăng theo từng nấc mười lần, nên một đoạn đi lên thẳng là một hàm mũ. Hai đường uốn về một mức, và hai đường thì không.
:::

Trong một chất khí thật không có gì tăng mãi. Chất tham gia bị dùng hết, và trước đó nó đã nóng lên, mà nhiệt làm mọi giai đoạn nhanh hơn. Một dây chuyền phân nhánh và thắng cuộc là một *vụ nổ*. Tất cả có thể đã xong trước khi có ai nhìn thấy nó bắt đầu.

Hãy dành một lúc cho @fig:whl-dial. Hãy vặn hai con số và tìm chỗ mà mức bỗng vọt đi mất.

::: figure fig:whl-dial {fig=p4-10-difference-dial width=1 interactive=difference-dial}
Số nhánh và số lần kết thúc cho mỗi hạt mang. Ba cách đặt: kết thúc thắng xa, kết thúc thắng sát nút, nhánh thắng sát nút. Trên trang web, bạn tự đặt cả hai con số.
:::

Bạn sẽ nhận ra một điều. Ở ngay dưới 0, mức mỗi lúc một cao: ở $\varphi$ = −0,1 nó là 10, ở −0,01 nó là 100, ở −0,001 nó là 1000. Nhìn từ xa thì một phản ứng yên và một phản ứng tăng vọt chẳng giống nhau. Nhưng ở sát ranh giới, phản ứng yên hầu như không báo trước.

## Một ranh giới trên bản đồ {#sec:whl-border}

Bây giờ hãy cho $\varphi$ phụ thuộc vào áp suất. Đây là một mô hình với các khí A và B tự đặt ra, nhưng ba phần của nó là những ý có thật. @fig:whl-walls cho thấy hai phần trong số đó.

- *Nhánh* cần một cuộc gặp với A. Áp suất gấp đôi thì số nhánh gấp đôi: $\beta p$.
- *Kết thúc ở thành bình.* Trong khí loãng, một hạt mang bay đến thành bình mà không gặp ai. Trong khí đặc, nó bị xô đẩy và mất nhiều thời gian mới đến đó: $\omega/p$.
- *Kết thúc với một hạt khác.* Trong khí đặc, một hạt mang có thể dính vào một phân tử, nếu một hạt thứ ba lấy năng lượng đi. Việc này cần ba hạt ở cùng một chỗ: $\tau p^2$.

Cộng lại
$$ \varphi = \beta p - \frac{\omega}{p} - \tau p^2. $$ {#eq:whl-two-walls}

::: figure fig:whl-walls {fig=p4-10-walls-and-partners width=1}
Hai cách kết thúc. Bên trái, khí loãng: hạt mang tìm thấy thành bình. Bên phải, khí đặc: nó tìm thấy hai hạt cùng một lúc. Ở khoảng giữa, nó chủ yếu tìm thấy A, và phân nhánh.
:::

Điều này có nghĩa gì với áp suất? Nếu áp suất thấp thì thành bình thắng. Nếu áp suất cao thì các hạt khác thắng. *Ở khoảng giữa, các nhánh có thể thắng.* Vậy có hai ranh giới chứ không phải một, và @fig:whl-map cho thấy chúng. Hãy đi từ trái sang phải ở một giá trị của $\beta$: yên, tăng vọt, rồi lại yên. Thêm khí thì nó dịu đi. Nếu có người nói với bạn như thế mà không có mô hình, bạn có tin không?

::: figure fig:whl-map {fig=p4-10-two-walls width=0.8}
Bản đồ của các khí A và B tự đặt ra, từ @eq:whl-two-walls với $\omega$ = 4 và $\tau$ = 1. Cả hai trục không có đơn vị. Phía trên đường cong, dây chuyền tăng vọt.
:::

Lúc đầu không ai tin.

## Chuyện về các giới hạn {#sec:whl-story}

Phosphorus phát sáng trong bóng tối ở trong không khí. Vào thế kỉ mười tám, người ta nhận thấy nó không phát sáng trong oxygen tinh khiết, và thôi phát sáng khi oxygen trở nên quá ít [@nobelchemistry1956]. Năm 1926, Yulii Khariton và Zinaida Valta ở Leningrad xem lại chuyện này và tìm thấy một ranh giới rõ rệt. Dưới nó thì không có gì. Trên nó thì có ánh sáng.

Max Bodenstein, lúc ấy là người đứng đầu của môn này, nói rằng điều đó *hẳn là sai* [@nobelchemistry1956]. Thời ấy không ai thấy được làm sao một tốc độ có thể nhảy từ không có gì đến một ngọn lửa. Đó cũng chính là Bodenstein có bảng số năm 1907 đã mở đầu chương này.

Nikolai Semenov, người đứng đầu phòng thí nghiệm ở Leningrad, không bỏ cuộc. Ông làm lại công việc ấy và lại tìm thấy ranh giới, cùng một ranh giới thứ hai ở áp suất cao. Lí do đến từ một ý tưởng của Christiansen và Hendrik Kramers năm 1923 mà họ đã không theo tiếp: một giai đoạn có thể cho hai hạt mang từ một. Ranh giới là chỗ mà $\varphi$ đi qua 0. Ở Oxford, Cyril Hinshelwood cũng tìm thấy một ranh giới thứ hai, với hydrogen và oxygen, và ông nhìn ra lí do của nó: kết thúc với một hạt thứ ba [@semenov1956, trang 492]. Năm 1956 Semenov và Hinshelwood cùng nhận giải Nobel. @fig:whl-limits xếp các năm thành một hàng.

::: figure fig:whl-limits {fig=p4-10-story-of-the-limits width=1}
Từ một ánh sáng yếu đến một ranh giới. Nguồn: bài phát biểu trong lễ trao giải Nobel [@nobelchemistry1956] và bài giảng của Semenov [@semenov1956].
:::

Trong bài giảng của mình, Semenov nói rằng ý ấy cũng đúng cho một dây chuyền với các hạt nhân nguyên tử [@semenov1956, trang 492]. Ở đó các hạt mang là neutron, và cũng chữ $\varphi$ ấy đứng giữa một nhà máy điện và một quả bom. S13 có câu chuyện đó.

Ở đây chúng tôi không cho một con số nào của giới hạn, không cho áp suất và không cho hỗn hợp nào. Bạn không cần chúng để hiểu ranh giới, và một con số trong sách sẽ không giữ cho bạn an toàn. Một chất khí thật có thành bình khác và một quá khứ khác. **Đừng bao giờ tự mình thử tìm một giới hạn.**

::: check chk:a-chain-that-branches
1. Một dây chuyền có 5 nhánh và 5,2 lần kết thúc cho mỗi hạt mang trong một giây, và có 40 hạt mang ra đời trong một giây. Số hạt mang dừng ở đâu?
2. Trong @fig:whl-runaway, nhìn vào trục thì làm sao bạn biết một đường là hàm mũ?
3. Một cái bình được làm rộng hơn, còn chất khí và áp suất của nó giữ nguyên. Số hạng nào của @eq:whl-two-walls thay đổi, và ranh giới dời về phía nào?
4. Hãy đi lên ở $p$ = 2 trong @fig:whl-map. Bạn vượt qua ranh giới ở $\beta$ nào?
:::
