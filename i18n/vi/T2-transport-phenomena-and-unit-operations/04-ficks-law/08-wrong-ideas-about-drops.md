---
title: Quan niệm sai về giọt nước và chất khí
source: content/T2-transport-phenomena-and-unit-operations/04-ficks-law/08-wrong-ideas-about-drops.md
source_hash: 5ed59dc5
translator: agent:vi-2026-12
reviewed_by: ""
---

Có bốn quan niệm gây cản trở cho chương này. Với quan niệm cuối, đã có một bài kiểm tra trên 408 sinh viên [@fisher2011]. Với ba quan niệm đầu, chúng tôi không có số đếm nào, và chúng tôi ghi lại vì các con số của chương này nói ngược lại chúng.

::: misconception mis:mfx-same-share (Mỗi giây giọt nước mất cùng một phần của nó)
**Quan niệm.** Giọt nước mất nước theo đúng thể tích của nó. Sống được nửa đời thì nước còn một nửa.

**Vì sao nghe có lí.** Nhiều thứ mất dần theo cách ấy, ví dụ một loại thuốc trong máu. Và đúng là mỗi giây giọt lớn mất nhiều hơn giọt nhỏ.

**Sai ở đâu.** Lượng nước mất đi theo *bề ngang* của giọt, vì giọt nhỏ mặc chiếc áo mỏng hơn (@sec:mfx-square-law). Sống được nửa đời thì chỉ còn 35 phần trăm nước (@fig:mfx-error-volume-law). Mà nếu mỗi giây mất cùng một phần thì giọt nước không bao giờ hết.

**Một phép thử.** Hãy nhìn hexane ở @lab:mfx-drops. Cứ mười giây, bình phương của nó giảm cùng một *lượng*, và nó xuống đến không.
:::

::: figure fig:mfx-error-volume-law {fig=t2-04-error-volume-law width=1}
Thể tích của một giọt nước theo thời gian. Quan niệm sai là một đường cong mỗi giây mất cùng một phần và không bao giờ kết thúc. Định luật bình phương thì kết thúc ở một lúc xác định.
:::

::: misconception mis:mfx-only-when-it-boils (Nước chỉ bay hơi khi sôi)
**Quan niệm.** Muốn thành hơi, nước cần 100 °C. Trong phòng lạnh, nó vẫn là chất lỏng.

**Vì sao nghe có lí.** Trong bếp, người ta chỉ thấy hơi nước bốc lên từ cái nồi nóng.

**Sai ở đâu.** Ở nhiệt độ nào cũng có phân tử rời bề mặt. Ở 20 °C, một cái cốc mất vài gam trong một ngày (@ex:mfx-glass). Sự sôi là chuyện khác: những bọt hơi lớn lên *bên trong* chất lỏng, và không khí không còn quyết định gì nữa (@sec:mfx-when-it-counts).

**Một phép thử.** Hãy cân các cốc của @lab:mfx-two-glasses. Không ai đun chúng cả.
:::

::: misconception mis:mfx-equal-is-rest (Khi đã cân bằng, hai bên có cùng nồng độ)
**Quan niệm.** Oxygen đi từ không khí vào nước cho đến khi một lít nước có nhiều oxygen như một lít không khí.

**Vì sao nghe có lí.** Trong *một* chất lưu thì đúng như thế. Mọi đường phân bố của Chương 1 đều kết thúc bằng một đường nằm ngang.

**Sai ở đâu.** Hai pha cân bằng với nhau khi thế hoá học bằng nhau. Với oxygen, đó là lúc trong nước ít hơn trong không khí ba mươi lần (@sec:mfx-jump). Với ammonia thì trong nước nhiều hơn cả nghìn lần.

**Một phép thử.** Hãy tính mật độ dòng bằng @eq:mfx-two-films với $c_\mathrm{w} = c_\mathrm{g}$ và $s$ = 0,032. Nó đi theo hướng nào?
:::

::: misconception mis:mfx-net-zero (Mật độ dòng toàn phần bằng không nghĩa là không có gì chuyển động)
**Quan niệm.** Không khí trong cốc có mật độ dòng toàn phần bằng không, vậy không khí đứng im.

**Vì sao nghe có lí.** Chính chúng tôi cũng nói thế: "một chất khí đứng yên". Và trong bài kiểm tra với 408 sinh viên, 37, 24 và 23 phần trăm của ba nhóm đã chọn một câu kiểu này cho một hỗn hợp đã đều.

**Sai ở đâu.** Số không ở đây là một *hiệu*. Không khí tự đi xuống theo độ dốc của mình và được dòng khí mang lên, và cả hai việc lúc nào cũng tiếp diễn (@sec:mfx-air-has-a-slope, @fig:mfx-error-flux-zero-no-motion). @mis:stw-then-they-stop là cùng quan niệm ấy, trong một cái cốc.

**Một phép thử.** Nếu không khí chẳng làm gì thì nó không có độ dốc. Nhưng sát mặt nước có ít không khí hơn ở miệng cốc.
:::

::: figure fig:mfx-error-flux-zero-no-motion {fig=t2-04-error-flux-zero-no-motion width=1}
Hai chất khí nhìn từ ngoài thì như nhau. Bên trái không có gì chuyển động. Bên phải, bao nhiêu phân tử qua vạch đi lên thì có bấy nhiêu phân tử đi xuống. Chỉ bên phải mới là một chất khí.
:::
