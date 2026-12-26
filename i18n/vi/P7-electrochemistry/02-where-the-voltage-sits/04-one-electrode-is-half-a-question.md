---
title: Một điện cực là nửa câu hỏi
source: content/P7-electrochemistry/02-where-the-voltage-sits/04-one-electrode-is-half-a-question.md
source_hash: 0786f97f
translator: agent:vi-2026-12
reviewed_by: ""
---

"Lá kẽm này có điện áp bao nhiêu?" nghe giống như "Lá kẽm này nặng bao nhiêu?" Thật ra nó giống hơn với câu "Hà Nội cách bao xa?" Trước khi trả lời, bạn phải hỏi lại: cách chỗ nào?

## Với một sợi dây {#sec:sit-one-wire}

Ở đầu chương bạn đặt một dây lên lá kẽm trong nước muối, còn dây kia treo trong không khí. Chuyện xảy ra là thế này. Bên trong đồng hồ có một điện trở lớn, ở hầu hết các máy là 10 megaôm, nối hai lỗ cắm với nhau. Không điện tích nào vào được qua sợi dây đang treo. Vậy không có dòng điện nào qua điện trở, và hai lỗ cắm có cùng $\tilde\mu_\mathrm{e}$. Đồng hồ chỉ 0. Ở thang đo nhạy, nó có thể chỉ vài milivôn nhảy lung tung, vì sợi dây treo làm việc như một cái ăng-ten. Câu trả lời là C.

::: figure fig:sit-lonely-electrode {fig=p7-02-lonely-electrode width=1}
Bên trái: một dây ở trong không khí. Đồng hồ so một sợi dây với chính nó. Ở giữa: dây thứ hai cũng chạm vào kẽm, và câu trả lời lại là 0. Bên phải: dây thứ hai nhúng vào nước. Bây giờ có một con số, nhưng nó thuộc về một pin gồm kẽm và đồng.
:::

"Vậy thì tôi nhúng dây thứ hai vào nước." Tốt, và hãy nhìn xem bạn vừa làm gì. Dây ấy bằng đồng. Chỗ nó đi vào nước là một chỗ giáp ranh mới, có bậc của riêng mình. Bạn muốn biết bậc ở kẽm, mà bạn lại có một pin gồm kẽm và đồng. Hãy lấy dây bằng vàng, bằng carbon, bằng bất cứ thứ gì: thứ nào cũng đem theo bậc của nó. *Đồng hồ cần hai dây, và muốn chạm vào chất lỏng thì phải chạm bằng một thứ gì đó.*

Vậy một điện cực chỉ là nửa câu hỏi. Nửa kia phải được gọi tên.

## Mọi người lấy cùng một nửa kia {#sec:sit-agreement}

::: definition def:sit-hydrogen-scale (Thang hydrogen) {lean="none: một thoả thuận"}
Thế điện cực của một điện cực là sức điện động của một pin. Bên trái là điện cực hydrogen chuẩn, bên phải là điện cực này. Phần sinh ra ở chỗ hai chất lỏng gặp nhau thì không tính. Thế điện cực của chính điện cực hydrogen chuẩn bằng 0 theo thoả thuận, ở mọi nhiệt độ.
:::

Bạn đã biết điện cực này từ @sec:ele-zero: platinum, acid và khí hydrogen. Cái mới là cách đọc định nghĩa. Nó không nói rằng hydrogen không có bậc. Ở miếng platinum của nó có một bậc, như ở mọi kim loại, và không ai biết bậc ấy cao bao nhiêu. Thoả thuận chỉ nói rằng ta không bận tâm. Ta đặt cùng một thứ chưa biết ở bên trái của mọi pin, và nó mất đi trong mọi phép so sánh.

"Ở mọi nhiệt độ" cũng là một phần của thoả thuận. Bảng ghi rằng thế điện cực của silver chloride giảm từ 0,2366 V ở 0 °C xuống 0,2223 V ở 25 °C [@bates1954]. Điện cực nào trong hai điện cực đã thay đổi? Câu hỏi này không có câu trả lời. Cái thay đổi là pin gồm cả hai, còn ta ghi nó dưới tên của một điện cực.

Có cách nào biết chiều cao thật mà không cần điện cực thứ hai không? Người ta đã ước lượng: hydrogen cách khoảng 4,44 V so với một electron đứng yên ở bên ngoài tất cả [@wikipediastandardhydrogen2026]. Việc này cần nhiều hơn một cái vôn kế, và Chương 14 xem trong đó bao nhiêu là đo được. Không pin nào trong sách này cần đến con số ấy.

## Những cái thước khác {#sec:sit-rulers}

Điện cực hydrogen là một thứ phiền phức. Nó cần khí lấy từ bình thép, mà hydrogen thì cháy. Trong việc hằng ngày người ta dùng một điện cực đứng yên lặng trong ống thuỷ tinh của nó, và viết tên nó bên cạnh con số. Khi ấy bạn phải đổi thước. Độ cao so với mặt biển và độ cao so với mặt hồ khác nhau đúng bằng độ cao của mặt hồ:
$$ E_\text{so với hydrogen} = E_\text{so với điện cực so sánh} + E_\text{của điện cực so sánh, so với hydrogen}. $$ {#eq:sit-ruler}

::: figure fig:sit-rulers-side-by-side {fig=p7-02-rulers-side-by-side width=1}
Ba cái thước bên cạnh cùng những cặp ấy. Các vạch nằm ở cùng chỗ, chỉ có mốc 0 là dời đi. Các thế điện cực được tính từ [@wagman1968]. Hai mốc 0 kia là 0,210 V cho silver chloride với potassium chloride 3 mol/kg và 0,244 V cho calomel [@wikipediasilverchloride2026; @wikipediasaturatedcalomel2026].
:::

::: example ex:sit-other-ruler (Một con số từ cái thước khác)
Một bài báo cho 0,401 V "so với Ag/AgCl" cho một cặp ở trong nước. Các tác giả dùng một điện cực có $E = \qty{0.222}{V}$ so với hydrogen. Trên thang hydrogen thế điện cực là bao nhiêu, và một điện cực calomel có 0,244 V sẽ cho số nào?

*So với hydrogen.* Điện cực so sánh ở 0,222 V, và cặp này ở cao hơn nó 0,401 V: $0{,}401 + 0{,}222 = \qty{0.623}{V}$.

*So với calomel.* Cặp này ở 0,623 V và calomel ở 0,244 V: $0{,}623 - 0{,}244 = \qty{0.379}{V}$.

*Cách thứ hai.* Không dùng đến hydrogen. Calomel nằm cao hơn điện cực so sánh thứ nhất $0{,}244 - 0{,}222 = \qty{0.022}{V}$, nên con số nhỏ đi 0,022: $0{,}401 - 0{,}022 = \qty{0.379}{V}$.
:::

Chỗ hay vấp là cái dấu. Đừng học thuộc "cộng" hay "trừ". Hãy vẽ một đường thẳng, đánh ba dấu lên đó rồi đọc khoảng cách.

::: figure fig:sit-shift-the-zero {fig=p7-02-shift-the-zero width=1}
Mốc 0 dời từ hydrogen sang silver chloride rồi sang đồng. Cả ba con số bên cạnh các vạch đều đổi. Khoảng cách giữa kẽm và bạc, 1,56 V, thì không.
:::

Trong @fig:sit-shift-the-zero, mọi thứ một pin làm được vẫn như cũ. Chỉ có hiệu mới đẩy được cái gì đi. Người ở một hành tinh khác, nơi hydrogen hiếm, có thể lấy đồng làm mốc 0. Bình điện nào của họ cũng chạy như của ta.

Bây giờ đến chỗ cần xem kĩ, thứ giúp bạn đỡ mất thì giờ nhất trong thư viện.

| Bài báo viết | Mốc 0 của thước ấy, V | Một cặp ở 0,500 V trên thước ấy, so với hydrogen |
| ---------------------------------------- | ------------ | ---------------- |
| "vs SHE" (hydrogen chuẩn) | 0 | 0,500 |
| "vs SCE" (calomel, bão hoà) | 0,244 | 0,744 |
| "vs Ag/AgCl, saturated KCl" (KCl bão hoà) | 0,197 | 0,697 |
| "vs Ag/AgCl, 1 mol/kg KCl" | 0,235 | 0,735 |
| "vs Ag/AgCl" | ? | ? |

Các mốc 0 lấy từ [@wikipediasilverchloride2026; @wikipediasaturatedcalomel2026]. Hàng cuối cùng là hàng bạn gặp nhiều nhất. Vì sao không ai điền được nó?

::: check chk:one-electrode-is-half-a-question
1. Ở hàng cuối bạn chỉ biết rằng nồng độ muối nằm giữa 1 mol/kg và bão hoà. Con số không chắc đến mức nào?
2. Một cặp có −0,10 V so với calomel bão hoà. Nó đứng ở bên nào của hydrogen?
3. Một pin có 0,85 V. Cả hai nửa đều đo so với silver chloride, rồi bạn đổi cả hai sang thang hydrogen. Con số 0,85 V ra sao?
4. Một người bạn chạm một dây của đồng hồ vào cục pin, thấy 0, và bảo pin đã hết. Bạn nói gì?
:::
