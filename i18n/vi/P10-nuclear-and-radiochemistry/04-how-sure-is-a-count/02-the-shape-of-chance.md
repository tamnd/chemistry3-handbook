---
title: Hình dáng của sự ngẫu nhiên
source: content/P10-nuclear-and-radiochemistry/04-how-sure-is-a-count/02-the-shape-of-chance.md
source_hash: a7d22636
translator: agent:vi-2026-12
reviewed_by: ""
---

"Lệch chừng ba, lên hoặc xuống" là đủ cho nhiều ngày. Nhưng có những câu hỏi cần nhiều hơn. Một nguồn có trung bình bằng bốn thì bao lâu lại không cho tiếng nào? Nếu bạn không thấy gì, nguồn vẫn có thể mạnh đến đâu? Với những câu hỏi như thế, ta cần xác suất của *từng* số đếm, chứ không chỉ bề rộng của cả ngọn đồi.

## Nhiều ô, ít lần trúng {#sec:sur-many-chances}

Hãy lấy một mẻ bánh mì nho khô. Người thợ bánh đã trộn 1000 hạt nho vào bột cho 250 cái bánh, nên trung bình mỗi bánh có bốn hạt. Không ai đặt từng hạt vào chỗ. Một cái có bảy, một cái khác có một, và thỉnh thoảng lại có khách quay lại với một cái bánh không có hạt nào. Máy đếm cũng gặp tình huống ấy. Hàng triệu nguyên tử có thể phân rã trong phút này, mỗi nguyên tử với một xác suất rất nhỏ, và trung bình có bốn nguyên tử phân rã.

::: figure fig:sur-rare-chances {fig=p10-04-rare-chances-add-up width=1}
Bốn tấm, mỗi tấm 100 ô, được mô phỏng. Trong mỗi ô, xác suất có một tiếng lách tách là 4 phần 100. Các tấm có 3, 7, 3 và 5 tiếng.
:::

Chỉ có điều này là quan trọng: có nhiều chỗ mà một điều gì đó có thể xảy ra, xác suất ở mỗi chỗ rất nhỏ, và không chỗ nào biết gì về chỗ khác. Khi ấy xác suất của từng số đếm được suy ra từ trung bình, và không từ gì khác. Trung bình 4 đến từ một triệu nguyên tử hay từ một triệu triệu nguyên tử, điều đó không quan trọng.

Tập F1 rút ra công thức bằng cách đếm các cách (@der:cha-rare). Đây là con đường thứ hai dẫn đến nó. Con đường này ngắn hơn, và bạn đi hết nó bằng một máy tính bỏ túi.

::: derivation der:sur-steps (Từ không đến một đến hai) {lean="none: một giới hạn và một tỉ số, nói bằng lời; công thức là của F1"}
*Ta cần:* một phút cắt thành $N$ lát mỏng, mỗi lát có một tiếng lách tách với xác suất $m/N$, trong đó $m$ là trung bình.

1. *Không tiếng nào.* Mọi lát đều phải trống. Xác suất là $(1 - m/N)^N$. Khi các lát đủ mỏng, nó thành $e^{-m}$. Với $m = 4$ và một nghìn lát, nó là 0,0182, còn $e^{-4}$ là 0,0183.
2. *Thêm một tiếng.* Hãy lấy một phút có $n - 1$ tiếng. Đặt thêm một tiếng vào một lát trống bất kì. Khi các lát mỏng thì có khoảng $N$ lát như thế, và mỗi lát phải trả thừa số $m/N$. Gộp lại, đó là một thừa số $m$.
3. Nhưng như vậy thì mỗi phút có $n$ tiếng đã được tạo ra $n$ lần, vì tiếng nào trong số ấy cũng có thể là tiếng ta đặt vào sau cùng. Vậy hãy chia cho $n$:
$$ P(n) = \frac{m}{n}\, P(n-1) . $$ {#eq:sur-next}
4. Hãy đi lên từng bước, bắt đầu từ $P(0) = e^{-m}$. Sau $n$ bước, bạn có
$$ P(n) = \frac{m^n}{n!}\, e^{-m} . $$ {#eq:sur-poisson}

*Nó nói gì.* Chừng nào $n$ còn nhỏ hơn trung bình, mỗi bước làm xác suất lớn lên. Qua khỏi trung bình, mỗi bước làm nó nhỏ đi. Đỉnh đồi nằm ở trung bình.
:::

Đó là phân bố Poisson, chính là phân bố trong @eq:cha-poisson. Biết một trung bình là biết mọi xác suất.

## Khi trung bình bằng bốn {#sec:sur-mean-of-four}

::: example ex:sur-mean-of-four (Bao lâu thì có một phút im lặng?)
*Câu hỏi.* Trung bình là 4 tiếng trong một phút. Bao nhiêu phần các phút không có tiếng nào, và bao nhiêu phần có đúng bốn tiếng?

*Không tiếng nào.* $P(0) = e^{-4} = 0{,}0183$, tức là 1,8 phần trăm. Đó là khoảng một phút trong mỗi giờ.

*Lên đồi.* Hãy nhân với $4/1$, rồi với $4/2$, với $4/3$ và với $4/4$:

| Số tiếng | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| :-- | --: | --: | --: | --: | --: | --: | --: | --: | --: |
| Xác suất, phần trăm | 1,8 | 7,3 | 14,7 | 19,5 | 19,5 | 15,6 | 10,4 | 6,0 | 3,0 |

*Đúng bốn tiếng:* 19,5 phần trăm. Cứ năm phút thì bốn phút cho một số khác với trung bình.

*Nhìn lại.* Bước cuối cùng lên đồi là nhân với $4/4 = 1$. Vậy 3 tiếng cũng dễ gặp như 4 tiếng. Có lẽ bạn đã không đoán ra điều này, mà bảng thì cho thấy ngay. Chín xác suất ấy cộng lại được 97,9 phần trăm, phần còn lại là những số đếm lớn hơn.
:::

::: figure fig:sur-shape {fig=p10-04-shape-for-a-mean width=1 interactive=shape-for-a-mean}
Xác suất của từng số đếm khi trung bình là 4, tính bằng @eq:sur-poisson. Các cột đậm nằm cách trung bình không quá một căn bậc hai, từ 2 đến 6. Trong hình động, bạn chọn trung bình.
:::

Hãy nhìn hình dáng ấy. Nó không cân. Ở bên trái, ngọn đồi dừng ở số không, vì không ai đếm được ít hơn không. Ở bên phải, một cái đuôi mỏng kéo dài mãi. Một phút có từ 9 tiếng trở lên xảy ra trong hai phần trăm số trường hợp. Nếu ai đó chỉ cho bạn xem đúng một phút ấy, bạn sẽ tin là có một nguồn mạnh.

## Khi nào một hình chuông là đủ {#sec:sur-bell}

Khi trung bình là 400, không ai muốn trèo 400 bậc. May thay, không cần làm thế. Khi trung bình tăng lên, ngọn đồi rời xa bức tường ở số không và trở nên cân đối, rồi một đường cong hình chuông có độ phân tán $\sqrt{m}$ thế chỗ nó (@sec:cha-bell-ends).

::: figure fig:sur-bell {fig=p10-04-bell-over-bars width=1}
Các xác suất khi trung bình là 4 và khi trung bình là 40, vẽ bằng cột. Đường nét là một đường cong hình chuông có cùng trung bình và có độ phân tán $\sqrt{m}$. Hình được tính ra.
:::

Khi trung bình là 4, hình chuông là một người bạn tồi. Nó cho xác suất cả ở những số đếm dưới không. Khi trung bình là 40, khó mà phân biệt được các cột với hình chuông trong hình. Một quy tắc quen thuộc nói: từ khoảng 25 trở lên, hãy dùng hình chuông. Khi ấy bạn cũng được dùng các tỉ lệ của nó. Khoảng 68 phần trăm số đếm nằm cách trung bình không quá một căn bậc hai, và 95 phần trăm không quá hai.

Với tỉ lệ thứ nhất trong hai tỉ lệ này, chúng tôi đã kiểm tra xem nó tốt đến đâu. Khi trung bình là 40, các số đếm từ 34 đến 46 xuất hiện trong 70 phần trăm số phút. Khi trung bình là 4, các số đếm từ 2 đến 6 xuất hiện trong 80 phần trăm. Các số nguyên không lấp khít một khoảng liền, nên vẫn còn chênh vài phần trăm.

## Không có tiếng nào. Rồi sao? {#sec:sur-none-seen}

Bạn đã đếm, và không có tiếng nào. Quy tắc căn bậc hai sẽ cho $0 \pm 0$. Đọc lên thì nó là "chắc chắn không có gì", và điều đó vô lí. *Một phút duy nhất không có tiếng lách tách nào không cho thấy rằng không có nguồn nào.* Ở đây quy tắc hỏng, vì nó đặt số đếm vào chỗ của trung bình, và việc ấy chỉ ổn khi cả hai đều lớn.

Vậy hãy lật ngược câu hỏi. Với từng trung bình có thể có, hãy hỏi bao lâu thì nó im lặng một lần.

::: figure fig:sur-nothing-came {fig=p10-04-nothing-came width=1}
Xác suất để không thấy tiếng lách tách nào, theo trung bình, $e^{-m}$. Khi trung bình là 3, xác suất ấy là 5 phần trăm.
:::

::: example ex:sur-none-seen (Đáng lẽ phải có ba)
*Câu hỏi.* Một nguồn đáng lẽ cho trung bình 3 tiếng trong thời gian đo. Bao lâu thì có một lần không có tiếng nào? Và khi bạn không thấy tiếng nào thì suy ra được gì?

*Xác suất.* $P(0) = e^{-3} = 0{,}0498$. Trong 5 phần trăm số trường hợp thì không có tiếng nào.

*Lật ngược lại.* Nếu trung bình lớn hơn 3, một lần đo im lặng sẽ hiếm hơn 5 phần trăm. Vì vậy ta nói: "Trung bình nằm dưới 3, và tôi sai nhiều nhất là một trường hợp trong hai mươi." Nếu bạn đã đếm mười phút thì tốc độ đếm nằm dưới 0,3 mỗi phút.

*Nhìn lại.* Điều này đúng với mọi biến cố hiếm. Một cái máy dập thuốc viên, và trong 300 viên, phép thử không tìm thấy viên nào vỡ. Bao nhiêu phần trăm bị vỡ? Có thể không viên nào, nhưng rất có thể là đến $3/300$, một phần trăm. Không ai đã thử 300 viên mà được phép hứa nhiều hơn.
:::

"Ba chia cho số lần thử" là một quy tắc đáng giữ. Bạn dùng được nó cho một loại thuốc mới đã đưa cho 300 người mà không ai gặp một tác dụng phụ nào đó, hay cho một cây cầu đã đứng vững 30 năm.

::: figure fig:sur-check-chance {fig=p10-04-check-what-chance width=1}
Dùng cho các câu hỏi tự kiểm tra. Xác suất của các số đếm từ 0 đến 7 với một trung bình nào đó, được tính ra.
:::

::: check chk:sur-the-shape-of-chance
1. Trong @fig:sur-check-chance có hai cột cạnh nhau cao bằng nhau. Trung bình là bao nhiêu? Hãy dùng @eq:sur-next.
2. Cũng từ hình ấy, hãy đọc xem trong bao nhiêu phần trăm số trường hợp bạn không thấy tiếng nào, và trong bao nhiêu phần trăm bạn thấy nhiều nhất một tiếng.
3. Trung bình là 1. Hãy tính các xác suất của 0, 1 và 2 bằng ba bước.
4. Một máy đếm đã im lặng 20 phút. Bạn loại trừ được những tốc độ đếm nào?
:::
