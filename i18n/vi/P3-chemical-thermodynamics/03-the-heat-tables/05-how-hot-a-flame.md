---
title: Ngọn lửa nóng đến đâu
source: content/P3-chemical-thermodynamics/03-the-heat-tables/05-how-hot-a-flame.md
source_hash: 4289ce0f
translator: agent:vi-2026-12
reviewed_by: ""
---

Ngọn lửa gas trên bếp màu xanh và mỏng. Nó nóng được đến đâu? Muốn có câu trả lời đầu tiên, bạn không cần nhiệt kế. Bạn cần hai cái bảng và một ý tưởng.

## Nhiệt ở lại hết {#sec:tab-flame-account}

Ý tưởng ấy là một cuốn sổ không có khoản chi. Giả sử methane và không khí đi vào ở 25 °C rồi cháy, và không chút nhiệt nào thoát ra. Nhiệt đi đâu? Chỉ còn một chỗ, là chính các sản phẩm. Chúng nóng lên cho đến khi chứa hết. @fig:tab-account vẽ điều đó.

::: figure fig:tab-account {fig=p3-03-flame-account width=1}
Cuốn sổ của một ngọn lửa không mất gì. Khí nguội đi vào, khí nóng đi ra, và không có nhiệt qua ranh giới. Nitrogen của không khí có mặt ở cả hai bên.
:::

Hãy nhìn nitrogen. Nó không cháy, nhưng cũng phải được làm nóng. Trong không khí, cứ mỗi phân tử oxygen thì có 3,76 phân tử nitrogen (chúng tôi tính luôn argon vào đó). Vậy phương trình đầy đủ là
$$ \ce{CH4 + 2O2} + \qty{7.52}{}\,\ce{N2} \longrightarrow \ce{CO2 + 2H2O(g)} + \qty{7.52}{}\,\ce{N2}. $$

::: example ex:tab-flame (Ngọn lửa methane nóng nhất, nếu không có gì tan vỡ)
*Bên trong ranh giới:* khí của một mol methane cùng với phần không khí của nó. *Đi qua ranh giới:* không có nhiệt. Áp suất giữ nguyên, nên từ khí nguội đến khí nóng $\Delta H = 0$.

Hãy đi hai bước. Trước hết là phản ứng ở 25 °C, tạo ra hơi nước, vì trong ngọn lửa không có nước lỏng. Các bảng cho phản ứng này \qty{-802.3}{kJ/mol}. Rồi 802,3 kJ ấy làm nóng các sản phẩm. Các bảng có lượng nhiệt mà một mol nhận vào kể từ 25 °C [@janaf1998]:

| Nhiệt độ | $\ce{CO2}$ | 2 $\ce{H2O}$ | 7,52 $\ce{N2}$ | Tổng, kJ |
| ---- | --- | --- | --- | --- |
| 2300 K | 109,7 | 176,8 | 503,8 | 790,3 |
| 2400 K | 115,8 | 187,5 | 531,2 | 834,5 |

Ta cần 802,3. Số này cao hơn hàng thứ nhất 12,0, còn từ hàng này sang hàng kia là 44,2. Vậy nhiệt độ là $2300 + 100 \times 12{,}0/44{,}2 = \qty{2327}{K}$.

*Chắc chắn đến đâu?* Một bài báo tính cùng trường hợp này được 2326 K [@marzouk2023].
:::

Hãy nhìn cột của nitrogen. Nó lấy 64 phần trăm lượng nhiệt mà chẳng làm gì để đáp lại. Bỏ nó đi thì sao? Với oxygen nguyên chất, cũng cuốn sổ ấy cho 5210 K. (Bài báo có 5170 K cho trường hợp này, kém chúng tôi chưa đến một phần trăm.) Vì thế thợ hàn có một bình oxygen chứ không chỉ có bình gas.

::: figure fig:tab-nitrogen {fig=p3-03-nitrogen-is-a-load width=1}
Những gì một phân tử methane phải làm nóng. Trong không khí, lúc cuối có hơn mười phân tử, còn trong oxygen chỉ có ba.
:::

## Không có gì nóng đến thế {#sec:tab-falls-apart}

Không có ngọn lửa methane nào ở 5210 K cả. Cuốn sổ của ta sai ở đâu? Ta đã cho rằng carbon dioxide và nước giữ nguyên vẹn. Trên 2000 K, một phần của chúng tan vỡ:
$$ \ce{CO2 -> CO + 1/2 O2}, \qquad \ce{H2O -> H2 + 1/2 O2}. $$
Tan vỡ thì phải lấy nhiệt trở lại. Ở 2000 K, đó là 278 kJ cho một mol carbon dioxide và 252 kJ cho một mol nước. @fig:tab-falls có phần đã vỡ. Ở 2000 K, đó là một hai phần trăm carbon dioxide và nửa phần trăm nước. Ở 3000 K, gần một nửa carbon dioxide không còn nữa.

::: figure fig:tab-falls {fig=p3-03-falls-apart width=0.95}
Phần đã vỡ của mỗi khí, nếu khí tinh khiết và ở 1 bar. Ở Chương 12 bạn sẽ tự tính những đường cong như thế. Ở đây chúng được tính từ các hằng số cân bằng của [@janaf1998].
:::

Vậy ngọn lửa càng nóng thì càng nhiều nhiệt đi vào các phân tử vỡ, và nó tự hãm mình lại. Với methane trong oxygen nguyên chất, đó là chênh lệch giữa 5170 K và 3050 K [@marzouk2023].

Mà một ngọn lửa thật còn thêm một chỗ rò. Nó chạm vào thứ gì đó, và nó phát sáng. Ở một viện nghiên cứu tại Đức, ngọn lửa methane cháy trên một tấm kim loại được làm mát bằng nước, và người ta đo nhiệt độ của nó bằng tia laser. Ở đó nó có từ 1790 K đến 2100 K [@dlrflames2026]. Cho càng nhiều khí đi qua tấm kim loại thì ngọn lửa càng nóng, vì với mỗi lít khí, tấm ấy lấy được một phần nhỏ hơn. @fig:tab-three-temps đặt ba loại con số cạnh nhau.

::: figure fig:tab-three-temps {fig=p3-03-flame-temperatures width=1}
Bốn ngọn lửa nóng đến đâu? Thanh nhạt: không có gì vỡ và không có gì rò. Thanh đậm: sản phẩm được phép vỡ. Vạch đánh dấu: đo được với methane trong không khí, trên một tấm kim loại được làm mát. Số liệu: [@marzouk2023; @dlrflames2026].
:::

| Methane trong không khí | Nhiệt độ | Đã bỏ qua những gì |
| ------ | --- | ------ |
| sản phẩm giữ nguyên vẹn | 2326 K | phân tử vỡ, mọi chỗ mất nhiệt |
| sản phẩm được phép vỡ | 2224 K | mọi chỗ mất nhiệt |
| đo trên một tấm kim loại được làm mát | 1790 đến 2100 K | không bỏ gì, nhưng đây chỉ là một đầu đốt |

Hàng nào cũng thấp hơn hàng trên nó, và bạn nói được vì sao. Điều đó đáng giá hơn chính con số.

## Một ngọn lửa chậm {#sec:tab-body}

Cơ thể bạn cũng đốt đường, ở 37 °C và không có ngọn lửa. Trong bình thép, đường cho 16,5 kJ mỗi gam [@dickinson1915]. Trong cơ thể bạn, cũng gam đường ấy đi qua hàng chục bước. Cuối cùng nó cũng lại thành carbon dioxide và nước. Định luật Hess không hỏi về đường đi. Vậy năng lượng vẫn là 16,5 kJ cho mỗi gam, miễn là điểm đầu và điểm cuối như nhau.

Điểm cuối có như nhau không? Với đường và chất béo thì gần như thế. Với protein thì không. Cơ thể không biến nitrogen trong protein thành $\ce{N2}$. Nó thải nitrogen ra theo nước tiểu dưới dạng urea (urê), mà urea thì vẫn còn cháy được. Vậy ở protein, bình thép tìm thấy nhiều nhiệt hơn cơ thể bạn. @fig:tab-body có các con số của một bảng kinh điển của Mỹ.

::: figure fig:tab-body {fig=p3-03-body-as-slow-fire width=1}
Từ bình thép đến cơ thể, tính bằng kcal cho một gam. Một phần đi ra theo nước tiểu, và một phần không được hấp thụ. Cột cuối đã được làm tròn ngay trong nguồn [@merrill1955].
:::

## Trở lại gói bánh quy {#sec:tab-biscuit}

Bây giờ bạn trả lời được câu hỏi đầu tiên của chương. Ai đã đo 480 kcal? Không ai đốt chiếc bánh này. Nhà sản xuất biết trong bánh có bao nhiêu chất béo, carbohydrate, protein và chất xơ. Luật của Liên minh châu Âu cho mỗi thứ một con số [@eufood2025], và có người đã làm phép nhân. @fig:tab-label làm lại phép tính ấy.

::: figure fig:tab-label {fig=p3-03-label-to-kilojoule width=0.9}
Con số trên nhãn ra đời thế nào. Số gam trong 100 g bánh nhân với hệ số trong luật. Tổng là 480 kcal hay 2011 kJ. Gói bánh do chúng tôi đặt ra, các hệ số thì không.
:::

Các hệ số 4, 9 và 4 chính là những số trong @fig:tab-body, bỏ đi các chữ số sau dấu phẩy. Mà những số ấy bắt đầu từ một chiếc bình thép trong thùng nước. Vậy con số trên gói bánh là một phép đo, nhưng không phải đo chiếc bánh của bạn. Người ta đã đo từ lâu, trên những thứ chất béo, đường và bột khác. Cái nhãn cho bạn một giá trị trung bình, và nó không nói ra điều đó.

::: check chk:tab-flame
@fig:tab-check-flame có ba đầu đốt với cùng một thứ khí. Hình vẽ chỉ để suy nghĩ. Ở nhà không ai dẫn oxygen vào bếp, vì trong oxygen mọi thứ cháy nhanh hơn nhiều.

1. Ngọn lửa nào nóng nhất, và ngọn lửa nào nguội nhất? Hãy cho một lí do với mỗi ngọn lửa.
2. Không khí vào đầu đốt ở 400 °C chứ không phải 25 °C. Ngọn lửa có nóng hơn không? Nóng hơn 375 K, hay ít hơn?
3. Một ngọn lửa có lượng không khí gấp đôi mức cần. Nhiệt độ của nó ra sao, và vì sao?
4. Một nhãn hàng ghi: chất béo 10 g, carbohydrate 50 g, protein 10 g. Như vậy là bao nhiêu kcal?
:::

::: figure fig:tab-check-flame {fig=p3-03-check-flame width=1}
Cho @chk:tab-flame. Cùng một thứ methane, ba lần: với không khí, với oxygen, và với không khí dưới một chiếc nồi nguội.
:::

Bây giờ bạn đi theo được một lượng nhiệt từ nhiệt kế đến cái bảng, từ 25 °C vào lò nung, và từ cái bảng vào ngọn lửa. Tất cả chỉ là đếm. Chưa lần nào ta hỏi một phản ứng có xảy ra hay không. Túi lạnh ở P2 thu nhiệt mà vẫn xảy ra, và chương sau bắt đầu từ đó.
