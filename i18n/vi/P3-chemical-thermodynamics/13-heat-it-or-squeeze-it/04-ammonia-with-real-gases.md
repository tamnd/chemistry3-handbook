---
title: Ammonia với khí thực
source: content/P3-chemical-thermodynamics/13-heat-it-or-squeeze-it/04-ammonia-with-real-gases.md
source_hash: f975b93c
translator: agent:vi-2026-12
reviewed_by: ""
---

Ở 100 atmôtphe thì chẳng ai nên gọi một chất khí là lí tưởng. Chương 8 đã cho ta dụng cụ để xử lí việc này: hệ số hoạt áp $\phi$ của từng chất khí trong hỗn hợp. Vậy 16,2 phần trăm của ta là câu trả lời cho một khối khí không có thật. Bây giờ ta sửa lại. Bạn chờ đợi điều gì: lí thuyết tốt hơn có đến gần 16,35 hơn không?

## Ba chất khí, ba hệ số {#sec:sqz-phi-three}

Hoạt độ của một chất khí trong hỗn hợp là $\phi_\mathrm{B}\,x_\mathrm{B}\,p/p^\circ$. Nếu $\phi$ lớn hơn 1, chất khí ấy đẩy mạnh hơn khí lí tưởng. Nếu nhỏ hơn 1, các phân tử bên cạnh đang giữ nó lại. Ta dùng phương trình Peng-Robinson với các quy tắc trộn của Chương 8 (@eq:fug-mix-ab, @eq:fug-phi-pr-mix). Ở 450 °C cả ba chất khí đều nóng hơn nhiệt độ tới hạn của mình rất nhiều, và các hệ số ở gần 1 trên một quãng dài (@fig:sqz-phi-of-three).

::: figure fig:sqz-phi-of-three {fig=p3-13-phi-of-three width=1}
Hệ số hoạt áp của ba chất khí ở 450 °C, trong hỗn hợp đang cân bằng ở mỗi áp suất. Ở 100 atmôtphe, chúng là 1,036; 1,023 và 0,994.
:::

Nitơ và hydrogen đẩy mạnh hơn khí lí tưởng một chút. Trong một khối khí nóng đến thế, các phân tử chủ yếu cảm thấy rằng chúng chiếm chỗ. Ammonia là chất dính nhất trong ba chất, và hệ số của nó ở dưới 1 một chút. Cả hai tác dụng đều có lợi cho ammonia. Các bạn cùng phản ứng nóng lòng rời hỗn hợp hơn, còn ammonia thì bằng lòng ở lại.

## Một hệ số cho tất cả {#sec:sqz-factor}

Trong @eq:sqz-k-phi, ba con số gộp thành một, $K_\phi = \phi(\ce{NH3})^2/(\phi(\ce{N2})\,\phi(\ce{H2})^3)$. Hãy nhìn các số mũ. Hydrogen chỉ lớn hơn 1 có 2,3 phần trăm, nhưng nó được tính ba lần. Ở 100 atmôtphe, $K_\phi$ là 0,891. Hỗn hợp đứng yên ở chỗ như thể hằng số của nó là $4{,}90/0{,}891 = 5{,}50$, tính theo đơn vị $10^{-5}$. @fig:sqz-k-phi có hệ số này cho đến 1000 atmôtphe.

::: figure fig:sqz-k-phi {fig=p3-13-k-phi width=1}
Hệ số $K_\phi$ ở 450 °C theo áp suất. Nó bắt đầu từ 1 rồi giảm. Ở 300 atmôtphe nó là 0,66, và ở 1000 thì là 0,22.
:::

Bản thân $K$ không đổi. Áp suất vẫn không động được đến nó. Thứ dịch đi là phép tính ta làm từ các phần mol. Nếu bạn bỏ qua $\phi$ và tính $Q_x(p^\circ/p)^2$ từ một hỗn hợp đã đo, bạn sẽ được một "hằng số" lớn dần theo áp suất. Trong các bài báo cũ có những cột như vậy. Hằng số đâu có lớn lên. Chỉ là chất khí không còn lí tưởng nữa.

Với một khí trơ, cũng dụng cụ này cho ta độ dịch nhỏ mà @sec:sqz-argon còn để ngỏ: đưa argon vào hỗn hợp, tính lại mọi $\phi$, rồi tìm cân bằng mới.

## Đi vòng tròn {#sec:sqz-round}

Ở đây có một cái nút. Muốn tính $\phi$ thì phải biết hỗn hợp. Muốn tìm hỗn hợp thì cần $\phi$. Chương 8 đã gặp đúng cái nút này, và nó được gỡ theo cùng một cách: đoán, tính, rồi lấy câu trả lời làm lời đoán tiếp theo (@fig:sqz-iterate).

::: example ex:sqz-real (Ammonia ở 100 atmôtphe, khí thực)
Hệ là hỗn hợp của @ex:sqz-ideal, bây giờ với khí thực. Ta cần phần ammonia của nó ở 450 °C và 101,325 bar.

*Vòng thứ nhất.* Bắt đầu với câu trả lời của khí lí tưởng, 16,18 phần trăm. Với hỗn hợp này, phương trình Peng-Robinson cho $\phi$ là 1,0359 với nitơ, 1,0231 với hydrogen và 0,9947 với ammonia. Vậy
$$ K_\phi = \frac{\qty{0.9947}{}^2}{\qty{1.0359}{} \times \qty{1.0231}{}^3} = \qty{0.892}{}, \qquad q = \frac{\qty{0.2303}{}}{\sqrt{\qty{0.892}{}}} = \qty{0.2439}{}. $$
@eq:sqz-root biến số này thành $y = 0{,}1686$.

*Vòng thứ hai.* Với 16,86 phần trăm ammonia, các hệ số hầu như không nhúc nhích, $K_\phi = 0{,}891$ và $y = 0{,}1687$. Vòng thứ ba không làm thay đổi gì. Câu trả lời là 16,9 phần trăm.

*Cách thứ hai.* Với một thay đổi nhỏ, bạn thấy trước được kết quả mà không cần máy tính. Khi $y$ nhỏ, phần ammonia tăng theo $q$, và $q$ tăng theo $1/\sqrt{K_\phi}$. Ở đây $1/\sqrt{0{,}891}$ là 1,06. Như thế 16,2 sẽ lên thành 17,1. Nhưng đường cong trong @fig:sqz-one-equation-one-root cong xuống, nên ta được ít hơn, khoảng bảy phần mười của mức tăng ấy. Bảy phần mười của 0,95 là 0,7, và $16{,}2 + 0{,}7 = 16{,}9$.
:::

::: figure fig:sqz-iterate {fig=p3-13-iterate width=1}
Cái nút và cách gỡ nó. Ở 100 atmôtphe, hai vòng là đủ. Ở 300 atmôtphe thì cần ba: 32,0; 35,3; 35,4.
:::

## Lí thuyết tốt hơn lại lệch nhiều hơn {#sec:sqz-worse}

Bây giờ hãy so sánh. Khối khí của thế giới lí tưởng có 16,2 phần trăm, khối khí của Peng và Robinson có 16,9, và khối khí trong ống có 16,35 (@fig:sqz-better-theory-worse-hit). Lí thuyết đơn giản lệch 0,2. Lí thuyết tốt hơn lệch 0,5.

::: figure fig:sqz-better-theory-worse-hit {fig=p3-13-better-theory-worse-hit width=1}
Ba câu trả lời cho một câu hỏi, 450 °C và 100 atmôtphe. Trục không bắt đầu từ số không, vì vậy hãy nhìn con số, đừng nhìn chiều dài.
:::

Bạn sẽ làm gì? Bạn có thể vứt lí thuyết tốt hơn đi. Bạn có thể đi tìm một mô hình khác của chất khí để kéo con số xuống. Cả hai đều là ý dở, và ta nói được vì sao. Ở đây ta có lí do vững chắc để tin $\phi$. Chương 8 đã thử phương trình ấy trên những chất khí có người đo thật (@sec:fug-test, @sec:fug-hot-gases). Và các dấu đúng như ta chờ đợi ở những phân tử nóng có chiếm chỗ.

Còn một cách khác để đọc ba con số. *Có lẽ câu trả lời của khí lí tưởng đã đúng vì một lí do sai.* Giả sử một chỗ khác trong phép tính của ta hơi lệch và cho quá nhiều ammonia. Định luật khí lí tưởng thì cho quá ít. Khi ấy hai lỗi che cho nhau, và bạn sửa một lỗi thì lỗi kia lộ ra (@fig:sqz-two-errors-cancel).

::: figure fig:sqz-two-errors-cancel {fig=p3-13-two-errors-cancel width=1}
Hai độ dịch ở 450 °C, tính bằng điểm phần trăm. Ở 100 atmôtphe, chúng bằng nhau về độ lớn và ngược dấu. Ở 10 atmôtphe, một trong hai gần như biến mất. Mục tiếp theo cho biết vì sao phải dịch nhiệt.
:::

Làm sao tìm ra? Bằng cách đi đến nơi mà một trong hai lỗi không thể có mặt. Ở 10 atmôtphe, chất khí nào cũng gần như lí tưởng, $K_\phi$ là 0,99, và câu trả lời của khí thực với khí lí tưởng chỉ khác nhau một phần hai trăm. Nếu lỗi nằm ở chất khí thì ở 10 atmôtphe độ lệch phải biến mất. Larson và Dodge cũng đã đo ở đó. Đó là mục tiếp theo.

Trước hết là một lời dặn về phía áp suất cao. @fig:sqz-ideal-real-measured đi đến 1000 atmôtphe. Khí lí tưởng và khí của Peng và Robinson chia tay nhau, 52 với 64 phần trăm. Bên nào gần sự thật hơn? Bảng số của Larson và Dodge dừng ở 100, và một phương trình chỉ có hai hằng số cho mỗi chất khí thì không làm chứng được ở 1000. Phần nét đứt là phép tính, chưa phải là hiểu biết.

::: figure fig:sqz-ideal-real-measured {fig=p3-13-ideal-real-measured width=1}
Ammonia ở 450 °C cho đến 1000 atmôtphe, với khí lí tưởng và với khí thực. Các điểm của năm 1923 dừng ở 100. Xa hơn nữa, chúng tôi không có điểm đo nào.
:::

::: check chk:ammonia-real
1. Với một phản ứng khác, $\ce{A + B <=> C}$, @fig:sqz-check-phi-direction cho ba giá trị $\phi$ ở một áp suất nào đó. Hỗn hợp thực có nhiều C hơn hay ít C hơn hỗn hợp lí tưởng?
2. Ở 1000 atmôtphe, $K_\phi$ là 0,219. So với khí lí tưởng, $q$ tăng bao nhiêu lần?
3. Có người đo được $y = 0{,}1635$ ở 100 atmôtphe và tính $K$ bằng @eq:sqz-one-equation cho khí lí tưởng. Kết quả quá lớn hay quá nhỏ?
4. "Ở đây định luật khí lí tưởng gần với thí nghiệm hơn, nên với ammonia nó là định luật tốt hơn." Bạn trả lời thế nào?
:::

::: figure fig:sqz-check-phi-direction {fig=p3-13-check-phi-direction width=0.85}
Dùng cho câu 1. Hệ số hoạt áp của ba chất khí tự đặt ra.
:::
