---
title: Giữa đám đông
source: content/P4-chemical-kinetics/12-in-a-crowd/index.md
source_hash: 938ab93f
translator: agent:vi-2026-12
reviewed_by: ""
---

Trời đã tối, và quảng trường chật kín người đang chờ một buổi hoà nhạc. Hai người bạn lạc nhau. Mỗi người chen sang trái một chút, sang phải một chút, và chỉ thấy toàn lưng người. Phải nửa giờ họ mới gặp nhau. Nhưng hãy xem điều gì xảy ra sau đó. Họ đứng cạnh nhau, và chẳng có chỗ nào để bước đi. Có ai đó xô, và vai họ va vào nhau. Họ lại va, rồi lại va nữa. Trước khi đám đông kịp tách họ ra, họ đã chạm nhau rất nhiều lần.

::: figure fig:cro-opening {fig=p4-12-opening-crowd width=1}
Một quảng trường nhìn từ trên cao. Mỗi hình tròn là một cái đầu. Hai người bạn được đánh dấu, và nét mảnh là đường đi của một người qua đám đông. Một quảng trường tự đặt ra, do một chương trình vẽ.
:::

Một phân tử trong cốc nước lúc nào cũng sống như thế. Nó không có đường nào thông thoáng. Bốn phía đều có láng giềng, và nó chỉ rời được chỗ của mình khi một láng giềng nhường chỗ.

Trong các chương vừa rồi, phần lớn các phân tử có chỗ để bay. Một phân tử khí băng qua căn phòng bằng những chặng bay dài và thẳng, gặp một phân tử khác, rồi không bao giờ thấy lại nó (@sec:hit-free-path). Phần lớn hoá học trên Trái Đất, và gần như toàn bộ hoá học trong người bạn, diễn ra ở thế giới kia, giữa đám đông. Vậy đây là câu hỏi của chương này. *Một đám đông làm gì với một phản ứng?* Nó làm phản ứng chậm đi, vì các bạn phản ứng khó chen đến với nhau? Hay nó làm phản ứng nhanh lên, vì những bạn đã gặp nhau thì ở lại cùng nhau?

::: figure fig:cro-three-views {fig=p4-12-three-views-cage width=1}
Một cốc nước theo ba cách nhìn. Bạn thấy một chất lỏng nằm yên. Giữa các phân tử, hai bạn phản ứng ngồi trong một cái lồng và va vào nhau. Trong công thức, đường đi đến với nhau có hằng số tốc độ riêng của nó, và chất lỏng định ra hằng số ấy qua độ nhớt $\eta$.
:::

## Mục tiêu

Sau chương này, bạn có thể:

- nói cái lồng là gì, và ánh sáng đã cho thấy rằng có nó bằng cách nào;
- tính hằng số tốc độ cao nhất mà một chất lỏng cho phép, từ độ nhớt của nó;
- tìm ra cái gì định ra tốc độ: đường đi đến với nhau, hay hành động khi đã ở bên nhau;
- đoán trước điện tích làm gì với một hằng số tốc độ, và một nhúm muối không tham gia phản ứng thì làm gì;
- nói vì sao cùng một giai đoạn có thể chạy nhanh gấp một trăm nghìn lần trong một chất lỏng khác.

## Bạn đã sẵn sàng chưa?

1. Trong một chất khí ở điều kiện phòng, hằng số cho mọi lần gặp là khoảng $1{,}7 \times 10^{11}$ L/(mol s). Bạn phản ứng có nồng độ 0,001 mol/L. Nếu lần gặp đầu tiên kết thúc đời một phân tử thì phân tử ấy sống bao lâu?
2. Hai ion đứng cách nhau 1 nm, một lần trong khoảng không và một lần trong nước. Ở đâu chúng hút nhau mạnh hơn, và mạnh hơn khoảng bao nhiêu lần?
3. Một giọt mực nằm dưới đáy cốc nước, và không ai khuấy. Trong một giờ có gì xảy ra, và ai làm mực di chuyển?

Đây là các câu trả lời. Ở câu 1, nó sống $1/(1{,}7 \times 10^{11} \times 0{,}001) = 6 \times 10^{-9}$ s, tức sáu nanôgiây (@sec:hit-constant). Ở câu 2, chúng hút nhau mạnh hơn trong khoảng không, khoảng 80 lần. Các phân tử nước quay cực của mình về phía các ion và che đi phần lớn điện tích. Ở câu 3, mực lan ra từ từ. Không ai làm nó di chuyển: mỗi hạt bị các láng giềng xô qua xô lại, và nhiều bước nhỏ ngẫu nhiên đưa mực từ chỗ có nhiều đến chỗ có ít. Đó là *sự khuếch tán*, và đây là tất cả những gì bạn cần biết về nó.

::: remark rem:cro-diffusion (Sự khuếch tán trong bốn dòng)
Một hạt trong chất lỏng đi những bước ngẫu nhiên. Sau thời gian $t$, nó thường ở cách chỗ xuất phát $\sqrt{6Dt}$, và $D$ là *hệ số khuếch tán* của nó. Với một phân tử nhỏ trong nước, $D$ khoảng $\qty{2e-9}{m^2/s}$. Để đi xa gấp bốn lần, nó cần thời gian gấp *mười sáu* lần. Nếu nồng độ $c$ không giống nhau ở mọi nơi thì số hạt bước ra khỏi chỗ đông nhiều hơn số hạt bước ra khỏi chỗ vắng. Vì vậy qua một diện tích $S$ có một dòng $S \cdot D \cdot \mathrm{d}c/\mathrm{d}r$ chảy từ nơi nhiều đến nơi ít.
:::

## Dự đoán

Một acid và một base gặp nhau trong nước, và $\ce{H3O+}$ gặp $\ce{OH-}$. Với hai phân tử *trung hoà* trong nước, không hằng số tốc độ nào có thể cao hơn $7 \times 10^{9}$ L/(mol s) nhiều. Bạn chờ đợi gì ở hai ion này: một hằng số thấp hơn, gần bằng, hay cao hơn? Nếu không bằng, hãy cho biết bao nhiêu lần. Hãy viết ra cùng với lí do của bạn. @sec:cro-two-protons có câu trả lời, và nó gồm hai nửa.
