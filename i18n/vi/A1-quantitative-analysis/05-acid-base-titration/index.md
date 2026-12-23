---
title: Chuẩn độ acid-base
source: content/A1-quantitative-analysis/05-acid-base-titration/index.md
source_hash: affa2689
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:abt-opening {fig=a1-05-opening-fiftieth-drop width=1}
Giọt thứ 49 và giọt thứ 50. Các màu là màu thật của quỳ, không phải màu dùng làm dấu hiệu: đỏ khi pH dưới 5, xanh lam khi pH trên 8.
:::

Trên bàn có một cái bình, đặt dưới một burette. Trong bình có 25 mL hydrochloric acid 0,0099 mol/L, và một ít quỳ (tiếng Anh: litmus) làm nó đỏ. Từ burette rơi xuống sodium hydroxide 0,10 mol/L, từng giọt 0,05 mL. Có người đếm.

Một, hai, ba. Cái bình đỏ. Hai mươi. Đỏ. Đến bốn mươi thì bạn bắt đầu nghĩ đến bữa trưa. Bốn mươi tám, bốn mươi chín: đỏ. Rồi giọt thứ năm mươi rơi xuống, và cả bình xanh lam.

Giọt thứ năm mươi ra từ cùng cái burette như các giọt khác. Nó to bằng chúng, và nó mang cùng một lượng hydroxide. Nó đã làm được gì mà bốn mươi chín giọt kia không làm được?

Người ta đã dùng mẹo này hơn hai trăm năm nay. Vào thế kỉ mười tám, acid là một acid vô cơ, base là potash hoặc soda, và chất màu là quỳ [@harveyac92]. Đến nay nó vẫn là một trong những phép đo tốt nhất của hoá học. Với một ống thuỷ tinh, một chất màu và một chút kiên nhẫn, bạn tìm được một lượng chất đúng đến một phần nghìn, và không bộ phận nào của dụng cụ này cần ổ cắm điện.

Bạn đã gặp mẹo này rồi. Tập P2 đếm các giọt rồi biến chúng thành một nồng độ (@sec:sol-the-sign), và về sau đi theo pH của giấm trên suốt con đường của nó (@sec:buf-four-places). Vì vậy chương này không bắt đầu lại từ đầu. Nó hỏi phương pháp làm được gì và hỏng ở đâu. Bạn sẽ có một phương trình vẽ được đường cong của mọi acid, chính xác, và chỉ với một cây bút chì. Bạn sẽ biết những acid nào không chuẩn độ được trong nước, một chất màu chọn sai làm mất bao nhiêu mililít, và vì sao một chất khí có thể kéo một phép chuẩn độ đã xong quay trở lại.

Rồi bạn tự làm lấy, với một quả chanh. Không cần burette. Một cái cân đọc được đến một phần trăm gam còn làm tốt hơn.

::: figure fig:abt-look-here {fig=a1-05-look-here-first width=1}
Nhìn vào đâu. Độ cao của một điểm trên vách đứng là chuyện của chất màu. Chỗ của nó dọc theo trục mới là kết quả. Chương này thuộc về động từ "đo".
:::

## Mục tiêu

Sau chương này bạn có thể:

- nói trong bình có gì ở mỗi đoạn của đường cong, và vì sao pH nhảy vọt tuy giọt nào cũng làm việc như nhau;
- tính cả đường cong của một acid bất kì từ một phương trình, mỗi lần một hàng;
- nhìn vào một hằng số và một nồng độ rồi nói phép chuẩn độ có làm được không, trước khi có ai cầm đến một cái cốc;
- chọn một chất chỉ thị, và cho biết sai số của một chất chọn sai tính bằng mililít;
- giải thích carbon dioxide làm gì với chỗ kết thúc, và nói một acid có nhiều proton sẽ cho thấy mấy bậc;
- tìm lượng acid của một quả chanh bằng cân nhà bếp, với một độ không đảm bảo mà bạn bảo vệ được.

## Bạn đã sẵn sàng chưa?

Từ Tập P2 bạn cần phép tính đứng sau mỗi phép chuẩn độ: lượng chất bằng nồng độ nhân thể tích, $n = cV$, và một hydroxide lấy một proton (@eq:sol-titration). Bạn cũng cần hằng số acid. Ở chỗ pH bằng $\mathrm{p}K_\mathrm{a}$, một nửa số acid đã mất proton (@sec:buf-half-way). Từ Chương 4 của tập này bạn cần hai điều. Trong mọi dung dịch, điện tích dương và điện tích âm bằng nhau (@law:spc-charge-balance), và *điện tích trung bình* $\bar{z}$ cho biết ở một pH cho trước, tính trung bình, một phân tử acid đã mất mấy proton (@def:spc-mean-charge).

1. Một giọt 0,050 mL có nồng độ 0,10 mol/L chứa bao nhiêu micromol hydroxide?
2. 25,0 mL một acid có một proton cần 18,0 mL base 0,100 mol/L. Nồng độ của acid lúc đầu là bao nhiêu?
3. Một acid có một proton có $\mathrm{p}K_\mathrm{a} = 4{,}76$. Ở pH 4,76, $\bar{z}$ bằng bao nhiêu, và ở pH 8 nó gần bằng bao nhiêu?
4. Trong nước ở 25 °C, $[\ce{H3O+}][\ce{OH-}] = 10^{-14}$. Ở pH 10, $[\ce{OH-}]$ bằng bao nhiêu?

Đáp số là: 5,0 µmol; 0,0720 mol/L; 0,5 và gần bằng 1 (đúng ra là 0,9994); $10^{-4}$ mol/L.

## Dự đoán

Citric acid có ba proton mà một base lấy đi được. Một máy đo pH đứng trong bình, và base chảy vào chậm rãi cho đến khi cả ba đã đi hết. Đường cong sẽ có mấy chỗ dốc đứng: một, hai hay ba?

Hãy lấy bút chì vẽ đường cong như bạn chờ đợi, và viết một lí do bên cạnh. @sec:abt-citric có câu trả lời.
