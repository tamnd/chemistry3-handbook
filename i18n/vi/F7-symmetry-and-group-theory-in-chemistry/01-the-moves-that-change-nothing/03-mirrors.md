---
title: Các phép gương
source: content/F7-symmetry-and-group-theory-in-chemistry/01-the-moves-that-change-nothing/03-mirrors.md
source_hash: 65d11bd1
translator: agent:vi-2026-12
reviewed_by: ""
---

Trong trò chơi của ta, cái cốc ở đầu chương có số 1. Nó thật sự không có phép nào khác sao? Hãy cắt cái cốc trong đầu, từ trên xuống dưới, qua đúng chính giữa cái quai. Hai nửa giống nhau, theo nghĩa của một tấm gương. Nếu mọi điểm của cốc đi xuyên qua mặt phẳng này sang phía bên kia thì cốc phủ kín chính nó.

Không người bạn nào làm được việc ấy bằng tay. Các điểm sẽ phải đi xuyên qua nhau. Vậy trong trò chơi, tấm gương không bao giờ làm bạn thắng hay thua. Nhưng gương giữ nguyên mọi khoảng cách, và sau đó cốc phủ kín chính nó. Theo @def:kal-move thì đó là một phép, và cái cốc có hai phép: $E$ và một phép gương.

## Tấm gương trong lòng phân tử {#sec:kal-mirror}

Ta viết phép gương là $\sigma$, chữ s của tiếng Hi Lạp, lấy từ chữ "Spiegel" trong tiếng Đức, nghĩa là gương. Yếu tố của nó là một mặt phẳng. Mỗi điểm đi thẳng đến mặt phẳng rồi đi thêm đúng chừng ấy ở phía sau. Điểm nào nằm trong mặt phẳng thì đứng yên.

Ammonia có một mặt phẳng như thế, đi qua nguyên tử nitơ và một nguyên tử hydrogen. Hai nguyên tử này nằm trong mặt phẳng nên đứng yên. Hai nguyên tử hydrogen kia đổi chỗ cho nhau.

::: figure fig:kal-ammonia-mirror {fig=f7-01-mirror-through-ammonia width=1 interactive=mirror-through-ammonia}
Một mặt phẳng gương của ammonia. Nguyên tử nitơ và một nguyên tử hydrogen nằm trong đó và đứng yên. Hai nguyên tử hydrogen kia đổi chỗ cho nhau.
:::

::: example ex:kal-ammonia-six (Sáu phép của ammonia)
1. *Không làm gì:* $E$, một phép.
2. *Phép quay:* trục có bậc 3, nên có hai phép, $C_3$ và $C_3^2$.
3. *Phép gương:* mặt phẳng có thể đi qua nguyên tử hydrogen thứ nhất, thứ hai hoặc thứ ba. Vậy có ba phép.

Cộng lại là $1 + 2 + 3 = 6$.

*Kiểm tra theo chỗ đứng.* Hãy đặt cho các nguyên tử hydrogen các số 1, 2, 3 trong đầu. Ba số đứng vào ba chỗ được $3 \times 2 \times 1 = 6$ cách. Mỗi phép trong sáu phép của ta cho một cách, và không có hai phép nào cho cùng một cách. Vậy không thiếu phép nào, và không phép nào đếm hai lần.
:::

Sáu phép này sẽ còn đi cùng bạn. Ở Chương 4, chúng có một cái bảng. Ở Chương 5, chúng thành những con số. Và ở Chương 6, chúng tạo ra bảng đặc biểu đầu tiên.

Nước có hai gương. Một gương đi qua nguyên tử oxygen và giữa hai nguyên tử hydrogen, và nó đổi chỗ hai nguyên tử ấy. Gương kia là mặt phẳng chứa cả ba nguyên tử. Nó không dời nguyên tử nào cả. Chẳng có gì đi đâu thì có còn là một phép không? Các nguyên tử đứng yên, nhưng khoảng không ở phía trên mặt phẳng đi xuống phía dưới. Một mũi tên chĩa ra khỏi mặt phẳng sẽ cho thấy chỗ khác nhau. Một orbital có dấu cộng ở một phía và dấu trừ ở phía kia cũng vậy. Vì thế ta tính nó là một phép. Phân tử phẳng nào cũng có gương này.

## Hai gương làm nên một phép quay {#sec:kal-two-mirrors}

Hãy hình dung bàn tay phải của bạn trước một tấm gương. Bàn tay trong gương là bàn tay trái. Bây giờ hãy thêm một tấm gương thứ hai soi lại ảnh ấy. Trong đó bạn lại thấy một bàn tay phải. Hai gương đã trả trái và phải về như cũ. Nhưng bàn tay không còn ở chỗ ban đầu. Nó đã quay.

::: figure fig:kal-turn-by-mirrors {fig=f7-01-two-mirrors-are-a-turn width=1}
Một bàn tay, ảnh của nó trong gương thứ nhất, và ảnh của ảnh ấy trong gương thứ hai. Hình cuối chính là bàn tay đầu, quay đi một góc gấp đôi góc giữa hai gương.
:::

::: proposition prop:kal-two-mirrors (Hai tấm gương) {lean="none: một mệnh đề về hình vẽ, giải thích trong phần suy ra ngay sau đó"}
Hai gương dựng đứng trên bàn và gặp nhau ở một đường thẳng, dưới góc $\alpha$. Làm phép gương thứ nhất rồi phép gương thứ hai thì được một phép quay $2\alpha$ quanh đường thẳng ấy, theo chiều từ gương thứ nhất sang gương thứ hai.
:::

::: derivation der:kal-two-mirrors (Vì sao là gấp đôi góc) {lean="none: hai phép trừ góc, bạn đọc thử lại bằng số"}
Hãy nhìn mặt bàn từ trên xuống. Gương thứ nhất đứng ở góc 0, gương thứ hai ở góc $\alpha$. Một điểm đứng ở góc $\varphi$.

*Bước 1.* Gương thứ nhất đưa $\varphi$ đến $-\varphi$, sang phía bên kia và xa bằng thế.

*Bước 2.* Gương thứ hai đứng ở $\alpha$. Điểm ở $-\varphi$ cách gương này một góc $\alpha + \varphi$. Sau gương, nó cách xa đúng chừng ấy ở phía bên kia, tức là ở $\alpha + (\alpha + \varphi)$, bằng $2\alpha + \varphi$.

*Bước 3.* Vậy $\varphi$ đã thành $\varphi + 2\alpha$. Điều này đúng với mọi $\varphi$, và khoảng cách đến đường thẳng không đổi. Mọi điểm đều đã quay cùng một góc $2\alpha$.
:::

Hãy thử bằng số. Với $\alpha = 60°$ và một điểm ở 10°, gương thứ nhất cho −10°, gương thứ hai cho 130°. Điểm ấy đã quay 120°.

Bây giờ hãy so với ammonia. Ba gương của ammonia gặp nhau ở trục, và hai gương cạnh nhau làm thành góc 60°. Vậy hai phép gương liên tiếp là một phép quay 120°, chính là phép $C_3$. Các phép quay của ammonia ẩn trong những tấm gương của nó.

::: figure fig:kal-mirror-or-turn {fig=f7-01-check-mirror-or-turn width=1}
Cho phần tự kiểm tra: bốn cặp lá cờ. Ở cặp nào quay lá thứ nhất thì được lá thứ hai, và ở cặp nào phải nhờ gương?
:::

## Góc của bản lề {#sec:kal-hinge}

Hãy trở lại với hai tấm gương có nét mực ở giữa. Thứ bạn nhìn thấy là trọn một vòng 360°, cắt thành nhiều lát. Lát ở giữa hai gương là lát thật. Hai lát bên cạnh là ảnh trong gương trái và ảnh trong gương phải. Sau chúng là ảnh của các ảnh. Lát nào cũng rộng bằng góc của bản lề.

Ở 60° có sáu lát, và cả vòng có sáu nhánh. Ở 70°, năm lát lấp đầy 350°, còn thừa 10°. Đó là chỗ ngôi sao bị gãy. Vẽ gì giữa hai gương cũng không chữa được, vì lỗi nằm ở góc.

::: figure fig:kal-hinge {fig=f7-01-hinge-of-two-mirrors width=1 interactive=hinge-of-two-mirrors}
Một nhánh sao giữa hai gương, nhìn từ trên, cùng mọi ảnh thuộc về vòng tròn. Ở 60° và ở 72°, hình khép kín. Ở 70° có một khe hở phía sau bản lề.
:::

Vậy hãy lấy 360 chia cho góc rồi xem có được số nguyên không. Đã đủ chưa? Với nhánh sao của ta thì đủ. Với những vật khác thì còn một điểm nữa, và rất dễ bỏ sót. Hãy hình dung giữa hai gương là một chữ F bằng giấy thay cho nhánh sao. Ở 60° và 90°, ta có một vòng chữ gọn gàng. Ở 72° thì có gì đó không ổn, dù 360/72 bằng 5.

Hãy đi quanh bản lề, từ lát này sang lát kia. Mỗi gương lật chữ một lần: F, F ngược, F, F ngược. Với *sáu* lát, bạn đi ba bước sang trái hoặc ba bước sang phải, và hai lối đều dừng ở cùng một lát, lát đối diện. Lối nào cũng cho một chữ đã lật ba lần. Chúng khớp nhau. Với *năm* lát, bạn đi hai bước sang trái và hai bước sang phải, và dừng ở hai lát nằm cạnh nhau. Mỗi chữ đã lật hai lần, nên cả hai đều là chữ F xuôi. Hai chữ xuôi đứng cạnh nhau, trong khi ở mọi chỗ khác một chữ xuôi đứng cạnh một chữ ngược. Cái vòng không khép lại được.

Với nhánh sao thì không ai thấy điều này. Một nhánh có hai nửa như nhau thì trùng với ảnh trong gương của chính nó, nên xuôi hay ngược cũng thế.

::: proposition prop:kal-hinge (Bản lề) {lean="none: một mệnh đề về các ảnh trong hai gương, giải thích trong đoạn văn trước đó"}
Hai gương đứng làm thành một góc, ở giữa có một vật. Hãy lấy 360° chia cho góc ấy. Kết quả đếm cả vật lẫn các ảnh.

- Số nguyên *chẵn*: các ảnh khép kín với mọi vật.
- Số nguyên *lẻ*: các ảnh chỉ khép kín với vật có hai bên như nhau so với đường chia đôi góc.
- *Không phải* số nguyên: các ảnh của một nhánh không bao giờ khép kín.

Chỉ vật nào tự nó đã có các phép quay của một ngôi sao nhiều nhánh hơn thì mới thoát khỏi dòng cuối. Một cung tròn quanh bản lề là vật như thế: góc nào nó cũng khép kín.
:::

::: figure fig:kal-angles {fig=f7-01-angles-that-close width=0.85}
Kết quả của 360° chia cho góc. Chỗ nào đường cong gặp một số nguyên thì ở đó các ảnh của một vật có hai bên như nhau khép kín. Các điểm tô đặc là số chẵn, khép kín với mọi vật.
:::

::: example ex:kal-hinge (Những góc nào khép kín?)
| Góc | 360° / góc | khép kín với |
| --- | --- | --- |
| 90°, 60°, 45°, 36°, 30° | 4; 6; 8; 10; 12 | mọi vật |
| 72°, 40° | 5; 9 | vật có hai nửa như nhau, nằm trên đường giữa |
| 70°, 50° | 5,14; 7,2 | không nhánh nào, không chữ nào |

*Vì sao ở 72° lại có mười phép?* Theo @prop:kal-two-mirrors, hai gương làm nên một phép quay $2 \times 72° = 144°$. Hãy làm đi làm lại: 144°, 288°, 432° tức là 72°, 216°, 360°. Vậy trong đó có phép quay 72°, và cùng với $E$ là năm phép quay. Theo chúng là năm phép gương. Muốn khép kín với mọi vật thì cần mười lát, nhưng chỉ có chỗ cho năm.
:::

Đây không chỉ là một món đồ chơi. Lấy hai gương làm thành góc bằng 180° chia cho một số nguyên, cộng với tất cả những gì sinh ra từ đó, ta được các phép của mọi ngôi sao có các nhánh bằng nhau. Chẳng hạn ở 60°, ta được sáu phép của ammonia nhìn từ trên xuống.

::: check chk:mirrors
1. Hãy nhìn @fig:kal-mirror-or-turn. Ở những cặp nào, lá cờ thứ hai là ảnh trong gương mà quay kiểu nào trên giấy cũng không có được?
2. $\ce{BF3}$ có mấy gương? Đừng quên cái gương không dời nguyên tử nào.
3. Hai gương làm thành góc 45°. Một vật qua gương thứ nhất rồi qua gương thứ hai thì quay bao nhiêu độ?
4. Trong khoảng từ 100° đến 130°, bản lề khép kín ở những góc nào, và với những vật nào?
:::

Phép gương cần một mặt phẳng. Phép tiếp theo chỉ cần một điểm.
