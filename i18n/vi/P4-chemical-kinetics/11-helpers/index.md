---
title: Những chất giúp việc
source: content/P4-chemical-kinetics/11-helpers/index.md
source_hash: de0212fd
translator: agent:vi-2026-12
reviewed_by: ""
---

Hai cái cốc đứng cạnh nhau, mỗi cốc có một nhãn. Trong cả hai là cùng một chất lỏng trong suốt mua ở hiệu thuốc, hydrogen peroxide 3 phần trăm. Trong cốc bên trái không có gì xảy ra, hôm nay cũng như ngày mai. Trong cốc bên phải có một nhúm men khô, và nó sủi bọt như đang sôi. @fig:hel-opening vẽ hai cốc ấy.

::: figure fig:hel-opening {fig=p4-11-opening-two-glasses width=1}
Cùng một chất lỏng, hai lần, mỗi cốc 40 mL, nửa phút sau khi men vào cốc bên phải. Bọt là oxygen. Cả hai cốc đều có nhãn, vì không ai được tưởng nhầm chúng là nước.
:::

Dưới cả hai cốc, bạn có thể viết cùng một phương trình:
$$ \ce{2H2O2 -> 2H2O + O2}. $$
Men không có trong đó. Không chút nào của nó bị dùng hết. Khi bọt đã tan, bạn có thể rót thêm peroxide mới và nó lại sủi. Vậy men đã thay đổi điều gì?

Bạn biết câu trả lời ngắn từ P2: men là một *chất xúc tác* (@def:cat-catalyst), và nó mở ra một lối khác có ngọn đồi thấp hơn. Câu trả lời ấy tốt, và nó có một lỗ hổng. Nó không cho bạn biết nhanh hơn *bao nhiêu*. Men gấp đôi cho bọt gấp đôi. Nhưng peroxide gấp đôi thì không phải lúc nào cũng cho bọt gấp đôi, và quá nhiều một chất phản ứng có thể làm phản ứng gần như đứng lại. Một ngọn đồi trên hình vẽ không nói gì về điều đó. Muốn biết, bạn cần những định luật của các chất giúp việc, và chương này có chúng.

*Cũng có một điều mà không chất giúp việc nào làm được.* Bạn sẽ gặp điều ấy ở Mục 1, và từ đó trở đi bạn có thể vứt bỏ một nửa số quảng cáo về các thứ bột thần kì mà không cần thử.

Những chất giúp việc của chương này là một acid, một ion kim loại, một enzyme và một sợi dây nóng. Chúng trông khác nhau hết mức có thể. Nhưng trong tất cả, có một cái gì đó đi vòng rồi trở về, và câu hỏi lúc nào cũng là một: *trong một vòng của mình, chất giúp việc tiêu thời gian ở đâu?*

## Mục tiêu

Sau chương này bạn có thể:

- cộng tốc độ của hai lối, và nói bao nhiêu phần của phản ứng đi theo lối mới;
- đọc một đường cong của tốc độ theo pH, và lấy ra từ nó ba hằng số;
- theo một ion kim loại đi hết vòng tròn của nó, kiểm tra xem vòng tròn có khép kín không, và tìm ra ai đang chờ;
- suy ra định luật của một enzyme, nói khi nào dùng nó là hợp lí, và chọn một cách đọc tốt cho hai hằng số của nó;
- dùng cũng định luật ấy cho một bề mặt, và đi từ bậc một đến bậc 0;
- giải thích một đường cong có đỉnh, và một sản phẩm làm chậm chính phản ứng của mình.

## Bạn đã sẵn sàng chưa?

1. Một phản ứng có chất xúc tác và cũng phản ứng ấy không có nó: cái nào toả nhiều nhiệt hơn, và cái nào có nhiều sản phẩm hơn lúc cuối?
2. Một chất được tạo ra với tốc độ không đổi $r$ và mất đi với tốc độ $k[\mathrm{X}]$. Ở nồng độ nào thì X giữ nguyên?
3. Một dung dịch có pH 3. $[\mathrm{H^+}]$ bằng bao nhiêu, và $[\mathrm{OH^-}]$ ở 25 °C bằng bao nhiêu?

Đây là các câu trả lời. Ở câu 1, không cái nào cả: nhiệt và điểm cuối như nhau (@sec:cat-same-ends trong P2). Ở câu 2, tại $[\mathrm{X}] = r/k$, nơi phần đến bằng phần đi. Đó là một *trạng thái dừng*. Chương 6 kể chuyện của nó, và @der:whl-1907 đã dùng nó. Ở câu 3, đó là $10^{-3}$ mol/L và $10^{-11}$ mol/L, vì tích của hai số là $10^{-14}$ (@def:pro-ph trong P2). Nếu câu 1 khó, hãy đọc @sec:cat-two-roads trước. Nếu câu 2 khó, hãy nghĩ đến một bồn tắm có vòi đang mở và lỗ thoát đang mở.

## Dự đoán

Bạn tăng gấp đôi peroxide trong cốc có men. Từ 0,4 lên 0,8 phần trăm, bọt đến nhanh gần gấp đôi. Điều gì xảy ra từ 1,5 lên 3 phần trăm? Lại nhanh gấp đôi, hơn gấp đôi, hay chưa đến gấp đôi? Hãy viết ra một trong ba câu ấy cùng với lí do của bạn. @sec:an-enzyme-that-is-full cho câu trả lời của một định luật, và trong @lab:hel-yeast-and-peroxide bạn có thể hỏi một cái cốc.
