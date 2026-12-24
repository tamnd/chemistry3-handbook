---
title: Những ý nghĩ sai về hỗn hợp
source: content/P3-chemical-thermodynamics/10-the-mixing-problem/08-wrong-about-mixtures.md
source_hash: c1e298f9
translator: agent:vi-2026-12
reviewed_by: ""
---

Hai người bạn nhìn một cái lọ đóng kín có nước và cồn, đã đứng trên giá một năm. Một người nói: "Trong đó chẳng có gì xảy ra. Nó cân bằng rồi." Người kia nói: "Mỗi giây, số phân tử rời chất lỏng còn nhiều hơn số người trên Trái Đất." Ai đúng?

::: misconception mis:mix-at-rest (Dung dịch cân bằng với hơi của nó thì đứng yên)
*"Khi cân bằng, sự bay hơi đã dừng lại."*

Người thứ hai đúng. Cái đã dừng lại là *sự thay đổi*. Các phân tử rời chất lỏng suốt ngày đêm, và trong cùng thời gian ấy, chừng ấy phân tử trở về. Cả lập luận ở @sec:mix-fewer-leave cần đến sự qua lại này. Nếu sự bay hơi đã dừng thì một kẻ lạ ở bề mặt không thể làm áp suất giảm, vì có ai định ra đi đâu. Hai $\mu$ bằng nhau nghĩa là số đi và số về bằng nhau, chứ không phải là không ai đi lại.
:::

Chúng tôi chưa tìm ra ý nghĩ này phổ biến đến mức nào. Có một nghiên cứu về việc các thầy cô tương lai nghĩ gì về cân bằng pha, nhưng chúng tôi chỉ mở được nhan đề của nó [@azizoglu2006].

## Có phải kẻ lạ chiếm mất chỗ? {#sec:mix-half-an-explanation}

::: misconception mis:mix-blocked-places (Áp suất giảm vì một phần bề mặt bị che)
*"Các kẻ lạ che mất một nửa bề mặt. Lí do là thế, và chỉ có thế."*

Đó là một nửa tốt của lí do. Bức tranh về bề mặt đã cho ta đúng định luật với hai phân tử to bằng nhau. Nhưng hãy cho vào nước một phân tử lớn, che mất chỗ của mười phân tử nước. Nếu đếm chỗ bị che thì áp suất phải giảm nhiều gấp mười lần so với một phân tử nhỏ. Các phép đo của Raoult ở @sec:mix-twelve-solvents nói rằng không phải thế. Điều đáng kể là số phân tử, không phải diện tích của chúng.
:::

Còn thiếu gì? Bức tranh ở @sec:mix-fewer-leave giả thiết rằng một kẻ lạ chiếm một chỗ, và một phân tử trên đường về đáp xuống nó dễ dàng như đáp xuống bất cứ phân tử nào khác. Với một kẻ lạ to thì cả hai điều đều là câu hỏi bỏ ngỏ, và bề mặt không trả lời chúng. Còn lại là chuyện số cách. Một phân tử nước trong hỗn hợp có nhiều cách tồn tại hơn trong nước tinh khiết, vì chỗ của các kẻ lạ có thể xếp theo rất nhiều kiểu. Nếu nó ra đi, một phần số cách ấy mất. Vậy ra đi khó hơn một chút, dù kẻ lạ là to hay nhỏ. Đó là số hạng $RT\ln x_\mathrm{A}$, và nó đến từ việc đếm chứ không từ việc che (@fig:mix-misconception-solute-blocks). Bức tranh về bề mặt dễ nhìn và đúng với các phân tử bằng nhau. Entropy thì đúng với mọi dung dịch loãng.

::: figure fig:mix-misconception-solute-blocks {fig=p3-10-misconception-solute-blocks width=1}
Trái: các chỗ ở bề mặt. Bức tranh này dùng được khi hai loại phân tử to bằng nhau. Phải: các kiểu xếp trong toàn bộ chất lỏng. Phép đếm này dùng được với mọi dung dịch loãng.
:::

## "Lí tưởng" có phải là "không có lực"? {#sec:mix-not-a-gas}

::: misconception mis:mix-ideal-no-forces (Trong dung dịch lí tưởng, các phân tử không hút nhau)
*"Khí lí tưởng, dung dịch lí tưởng: cả hai đều không có lực."*

Không có lực thì không có chất lỏng. Các phân tử của hai chất bromide giữ nhau chặt đến mức ở 85 °C hơi của chúng chỉ đạt một phần năm áp suất của không khí. Trong khí lí tưởng thì không có lực. Trong dung dịch lí tưởng thì có, và một cặp khác loại giữ nhau chặt bằng trung bình của hai cặp cùng loại (@fig:mix-what-ideal-means). Hai trường hợp có cùng một công thức cho $\mu$ (@sec:mix-push), vì ở cả hai nơi, láng giềng là ai cũng chẳng khác gì.
:::

## Dầu và nước có đẩy nhau không? {#sec:mix-no-enemies}

::: misconception mis:mix-oil-fears-water (Dầu và nước đẩy nhau)
*"Dầu kị nước. Nó sợ nước, nên hai thứ đẩy nhau ra xa."*

Nhỏ một giọt dầu lên mặt nước sạch. Nó không nhảy ra. Nó nằm trên nước và loang ra, vì các phân tử dầu và nước hút nhau. Chỉ có điều chúng hút nhau yếu hơn nước hút nước. Hai người mến nhau vẫn có thể ngồi ở hai phòng khác nhau, khi một người có những người bạn thân hơn. Cái tách hai lớp ra là việc nước giữ chính nó rất chặt, và chữ cái cho điều này ở @sec:mix-regular là $\Omega$: nó so cặp khác loại với trung bình của các cặp cùng loại.
:::

## Một điểm sôi đã đủ chưa? {#sec:mix-one-boiling-point}

::: misconception mis:mix-constant-boiling-is-pure (Cái gì sôi ở một nhiệt độ thì tinh khiết)
*"Nhiệt kế đứng yên suốt buổi chưng cất, vậy tôi có một chất tinh khiết."*

Có thể bạn có một hỗn hợp đẳng phí. Ở 35,17 °C và 655 mmHg, một hỗn hợp hai phần ba carbon disulfide và một phần ba acetone sôi cạn mà thành phần không đổi (@sec:mix-azeotrope). Muốn biết, hãy đun sôi nó ở một áp suất khác, hoặc đo một thứ khác: độ bẻ cong ánh sáng, khối lượng riêng, hay một sắc kí đồ.
:::

## Xem lại trang đầu {#sec:mix-back-to-predict}

Hãy trở lại dự đoán của bạn cho nửa chloroform và nửa acetone. Câu trả lời là 255,5 mmHg, thấp hơn cả hai chất lỏng tinh khiết. Nếu bạn viết "319, ở chính giữa" thì bạn đã dùng định luật Raoult trước khi biết tên nó. Nếu bạn viết "thấp hơn", bạn có lí do không? Bây giờ hãy viết một câu có các từ *giữ*, *ra đi* và *láng giềng*.
