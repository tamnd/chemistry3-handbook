---
title: Hai lối ra
source: content/P10-nuclear-and-radiochemistry/03-a-clock-with-no-winding/04-two-ways-out.md
source_hash: 44c1d5da
translator: agent:vi-2026-12
reviewed_by: ""
---

Có những hạt nhân được lựa chọn. Một hạt nhân kali-40 có thể phóng ra một electron và thành calcium-40, hoặc nuốt một electron của chính nguyên tử mình và thành argon-40. Vậy nó có hai chu kì bán rã chăng?

## Hai lối ra, một chiếc đồng hồ {#sec:clk-two-exits}

Hãy nghĩ đến một bình nước có hai lỗ, một lỗ rộng và một lỗ hẹp (@fig:clk-two-exits). Mực nước hạ xuống vì cả hai. Ai nhìn mực nước thì thấy *một* sự hạ xuống. Còn ai nhìn một trong hai tia nước thì thấy nó yếu đi trong cùng khoảng thời gian ấy, vì cả hai tia đều sống nhờ cùng một mực nước.

::: figure fig:clk-two-exits {fig=p10-03-two-exits-one-clock width=1}
Một cái bình có hai lỗ. Hai tia nước rộng hẹp khác nhau, còn mực nước đẩy chúng thì chung cho cả hai. Với nguyên tử, mực nước là số nguyên tử còn lại. Hình vẽ để nêu ý: nước không theo định luật phân rã đến từng chữ.
:::

Với một nguyên tử, mỗi lối ra có xác suất riêng cho mỗi giây, $\lambda_1$ và $\lambda_2$. Cả hai đều có thể xảy ra, nên xác suất để ra đi nói chung là tổng:

$$ \lambda = \lambda_1 + \lambda_2, \qquad t_{1/2} = \frac{\ln 2}{\lambda_1 + \lambda_2}. $$ {#eq:clk-sum}

::: definition def:clk-branching (Tỉ số phân nhánh) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Tỉ số phân nhánh** của một kiểu phân rã là phần của mọi phân rã đi theo kiểu ấy:
$$ b_i = \frac{\lambda_i}{\lambda}. $$ {#eq:clk-branching}
Tỉ số phân nhánh của mọi kiểu phân rã của một nuclit cộng lại bằng 1.
:::

Bạn đã biết điều này từ các phân tử bị kích thích, ở đó phần của một lối đi là hiệu suất lượng tử (@def:glw-quantum-yield). Hạt nhân chia số phận của mình theo cùng một cách.

## Kali-40 {#sec:clk-potassium}

Với kali-40, chu kì bán rã là $1{,}248\times 10^{9}$ năm. Lối đến calcium lấy 89,28 phần trăm số phân rã, còn sự bắt electron lấy 10,72 phần trăm [@iaealivechart2026].

::: figure fig:clk-potassium-split {fig=p10-03-potassium-split width=1}
Một trăm phân rã của kali-40: 89 kết thúc ở calcium-40 và 11 ở argon-40. Giá trị từ dịch vụ số liệu [@iaealivechart2026].
:::

::: example ex:clk-potassium-shares (Mười một nguyên tử argon)
Trong quả chuối của @ex:clk-banana, mỗi giây có 13,4 nguyên tử kali-40 phân rã. Bao nhiêu nguyên tử thành argon?
$$ \qty{0.1072}{}\times \qty{13.4}{Bq} = \qty{1.4}{Bq}, \qquad \qty{0.8928}{}\times \qty{13.4}{Bq} = \qty{12.0}{Bq}. $$
Trong một trăm giây, khoảng 144 nguyên tử argon được tạo ra, và 1196 nguyên tử calcium.

*Nếu chỉ có một lối ra mở thì sao?* Khi ấy chu kì bán rã sẽ dài hơn. Chỉ với lối ra thứ nhất, nó là $1{,}248/0{,}8928 = 1{,}40$ tỉ năm, và chỉ với lối ra thứ hai là $1{,}248/0{,}1072 = 11{,}6$ tỉ năm. Không ai thấy hai khoảng thời gian này trong một mẫu nào. Chúng chỉ là một cách khác để viết $\lambda_1$ và $\lambda_2$.
:::

Argon là một chất khí, và một khoáng vật lớn lên từ khối nóng chảy hầu như không có chút argon nào. Những gì về sau tìm thấy trong một tinh thể kín đã được tạo ra ngay tại đó, từng nguyên tử một. Vì vậy chính lối ra hẹp là lối cho biết tuổi của đá núi lửa. Chiếc đồng hồ đếm mười một trong một trăm, và ai quên 89 nguyên tử kia thì tìm ra một tuổi sai. Chương 7 làm phép tính này.

::: check chk:clk-exits
1. Một nuclit có hai kiểu phân rã với $\lambda_1 = 0{,}03$ và $\lambda_2 = 0{,}01$ mỗi giờ. Tỉ số phân nhánh và chu kì bán rã là bao nhiêu?
2. Một máy đếm chỉ thấy các phân rã đi theo lối hẹp. Nó tìm ra chu kì bán rã nào?
3. Sau một chu kì bán rã của kali-40, trong 1000 nguyên tử có bao nhiêu nguyên tử là kali, calcium và argon?
:::
