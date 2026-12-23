---
title: Lên dốc
source: content/P2-general-chemistry-reactions-and-energy/12-rust-silver-and-aluminium/03-uphill.md
source_hash: 391bb64a
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy nhớ lại pin kẽm - đồng của Chương 11. Nó cho 1,10 V, và electron chạy từ kẽm sang đồng. Bây giờ một thầy giáo tháo đèn khỏi dây và lắp vào đó một nguồn điện khác, theo chiều ngược. (Đừng bao giờ làm thế với pin ở nhà. Pin có thể chảy nước hoặc nổ.) Cực âm của nguồn quay về phía kẽm. Nguồn đẩy electron về phía kẽm, còn pin đẩy chúng ra xa kẽm. Ai thắng?

Bên nào có điện áp lớn hơn thì thắng. Nếu nguồn có 0,8 V thì electron vẫn đi sang đồng, chỉ chậm hơn. Ở đúng 1,10 V thì không có gì chuyển động. Trên 1,10 V thì mọi thứ trong @fig:cor-cell-and-reverse quay ngược lại.

::: figure fig:cor-cell-and-reverse {fig=p2-12-cell-and-reverse width=1 interactive=push-back}
Bên trái, pin tự làm việc. Bên phải, một nguồn điện có hơn 1,10 V đẩy electron quay lại, và mũi tên nào cũng đổi chiều. Trên trang web, bạn chọn điện áp của nguồn. Dòng điện ở đó tính theo một mô hình đơn giản có điện trở 10 ôm.
:::

Hãy nhìn bên phải của hình. Ion kẽm từ trong nước ra và bám lên lá kẽm. Nguyên tử đồng rời khỏi lá đồng. Phản ứng $\ce{Cu(s) + Zn^2+(aq) -> Cu^2+(aq) + Zn(s)}$ không bao giờ tự xảy ra, vậy mà bây giờ nó xảy ra. Thế là có câu trả lời cho câu hỏi ở cuối mục trước: nếu bạn đẩy thì các ion quay về thật.

::: definition def:cor-electrolysis (Sự điện phân) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Sự điện phân** là một phản ứng oxi hoá - khử không tự xảy ra, được một dòng điện từ bên ngoài bắt phải xảy ra.
:::

Mỗi lần sạc điện thoại là bạn làm việc ấy. Còn tên của hai kim loại thì sao? Tên đi theo electron, như đã nói ở @sec:ele-names-and-signs. [Anode]{.idx} là nơi electron được nhường đi. Lúc trước đó là kẽm, bây giờ là đồng. [Cathode]{.idx} là nơi electron được nhận vào, bây giờ là kẽm. Dấu không cho biết cực nào là anode, cực nào là cathode:

| | Pin tự làm việc | Có nguồn điện đẩy |
|:--|:--|:--|
| Anode: electron được nhường đi | cực âm | nối với cực dương của nguồn |
| Cathode: electron được nhận vào | cực dương | nối với cực âm của nguồn |

Vậy đừng học thuộc "anode là dương". Hãy hỏi electron được nhường đi ở đâu.

## Giá phải trả {#sec:cor-least}

Hòn đá tự rơi xuống, và nó đi lên nếu bạn nhấc. Công ít nhất phải bỏ ra là trọng lượng nhân với độ cao. Ở đây độ cao là một điện áp.

::: derivation der:cor-least-energy (Công ít nhất của sự điện phân) {lean="none: một sự cân đối năng lượng, tiền đề là vật lí"}
Một phản ứng có $\Delta G > 0$ chuyển $z$ mol electron cho mỗi mol phản ứng. Ta dùng một nguồn điện có điện áp $V$ để bắt nó xảy ra.

*Bước 1. Phản ứng cần bao nhiêu.* Hãy cho phản ứng đi ngược lại. Đó là một pin, và theo @eq:ele-gibbs nó cho nhiều nhất là công $zFE = \Delta G$. Nếu chiều thuận tốn ít hơn thế thì bạn cứ đi tới rồi đi lui, và mỗi vòng được một ít công từ chỗ không có gì. Vậy công ít nhất là
$$ W_\mathrm{least} = zFE = \Delta G. $$

*Bước 2. Nguồn cho bao nhiêu.* Điện tích $zF$ đi qua điện áp $V$, vậy nguồn thực hiện công $W = zFV$.

*Bước 3. So sánh.* Nguồn phải cho ít nhất bằng lượng mà phản ứng cần, nên $V \ge E$. Phần nó cho vượt quá mức ít nhất là
$$ W - W_\mathrm{least} = zF\,(V - E). $$ {#eq:cor-extra}
Không ai lấy lại được phần này. Nó thành nhiệt.
:::

::: example ex:cor-water (Tách nước tốn bao nhiêu?)
Cần bao nhiêu công để tách hai mol nước, tức 36 g, thành hydrogen và oxygen?

Phương trình là $\ce{2H2O(l) -> 2H2(g) + O2(g)}$ và nó chuyển bốn electron. Năng lượng Gibbs cho hai mol này là \qty{+474}{kJ}. Đó chính là phản ứng ở mục "Bạn đã sẵn sàng chưa?", phản ứng không thể tự xảy ra. Điện áp nhỏ nhất là
$$ E = \frac{\Delta G}{zF} = \frac{\qty{474000}{J/mol}}{4 \times \const[5]{F}} = \qty{1.23}{V}. $$
Bạn biết con số này. Đó là khoảng cách giữa bậc của oxygen và bậc của hydrogen.
:::

Không ai tách nước bằng 1,23 V cả, vì ở điện áp ấy thì chờ đến bao giờ cũng không xong. Electron phải đi qua hai bề mặt, bọt khí phải hình thành, và ion phải di chuyển trong nước. Việc nào cũng đòi một phần điện áp cho riêng nó. @fig:cor-uphill-ladder cho thấy hoá đơn ở 1,5 V và ở 1,8 V. Phần ít nhất thì lần nào cũng thế. Phần còn lại là cái giá để xong việc ngay hôm nay.

::: figure fig:cor-uphill-ladder {fig=p2-12-uphill-ladder width=0.8}
Công của nguồn điện cho hai mol nước, tính bằng kJ. Phần dưới được cất trong hai chất khí. Phần trên vạch là công không ai lấy lại được.
:::

Về nhiệt thì có một điều bất ngờ nhỏ. Tách hai mol nước cần tất cả 572 kJ năng lượng [@wagman1968], mà chỉ 474 kJ trong đó phải là công. 98 kJ còn lại có thể là nhiệt lấy từ căn phòng. Vậy một bình điện phân ở 1,23 V sẽ làm căn phòng *lạnh đi*. Ở 1,8 V nguồn cho 695 kJ, nhiều hơn cả 572 kJ, và bình làm căn phòng ấm lên với 123 kJ. Chỗ đổi chiều là 1,48 V.

## Hai ống khí {#sec:cor-water-split}

@fig:cor-water-split cho thấy thí nghiệm như một giáo viên vẫn làm. Hai lá platinum đứng trong nước có pha ít sodium sulfate, và trên mỗi lá úp một ống chứa đầy chính thứ nước ấy.

::: figure fig:cor-water-split {fig=p2-12-water-split width=0.85}
Nước giữa hai lá platinum. Thể tích khí ở phía trên cathode gấp đôi thể tích khí ở phía trên anode.
:::

Đây là thí nghiệm do giáo viên làm hoặc làm cùng giáo viên, với nguồn điện áp thấp. Hydrogen cháy được, và lẫn với oxygen thì nó nổ. Ống phải nhỏ, không được có ngọn lửa nào ở gần, và hai khí không bao giờ được vào chung một ống. Không được lấy muối ăn thay cho sodium sulfate. Có muối ăn thì anode có thể sinh ra chlorine, một khí độc.

Ở cathode nước nhận electron, và ở anode nước nhường electron:
$$ \ce{2H2O(l) + 2e- -> H2(g) + 2OH-(aq)} \qquad \ce{2H2O(l) -> O2(g) + 4H+(aq) + 4e-} $$

Cùng những electron ấy đi qua cả hai lá. Một phân tử $\ce{O2}$ nhường bốn electron, và với bốn electron bạn làm được hai phân tử $\ce{H2}$. Vậy cứ hai thể tích hydrogen thì có một thể tích oxygen. Hai cái ống đếm electron hộ bạn.

Các phương trình còn nói thêm một điều. Nước ở cathode trở thành base và nước ở anode trở thành acid. Một giọt chất chỉ thị cho thấy hai màu từ lúc ống còn chưa đầy. Bạn đã gặp nửa thứ nhất trong @fig:cor-three-views-rust, hay gần như thế: ở đó oxygen nhận electron, và nước cũng trở thành base.

Sodium sulfate làm gì? Hãy tìm nó trong các phương trình. Không có. Các ion của nó mang điện tích đi qua nước, như chiếc cầu vẫn làm, và lúc kết thúc nó còn nguyên như lúc đầu.

## Ai đi trước? {#sec:cor-who-first}

Trong nước ấy còn có ion sodium. Vì sao chúng không nhận electron để thành natri? Và nếu bạn cho muối ăn vào nước thì ion chloride có thể nhường electron ở anode. Một bình đựng nước muối có hai bên nhận và hai bên nhường. @fig:cor-which-ion-first đặt cả bốn lên cái thang.

::: figure fig:cor-which-ion-first {fig=p2-12-which-ion-first width=0.95}
Nước muối giữa hai điện cực. Hai bậc của nước vẽ cho pH 7, hai bậc kia vẽ cho 1 mol/L. Mỗi mũi tên là một cặp, kèm điện áp nhỏ nhất mà nó cần.
:::

Nguồn điện phải nâng electron từ một trong hai bậc dưới lên một trong hai bậc trên. Khi điện áp tăng từ từ, con đường ngắn nhất mở ra trước. Nó đi từ oxygen lên hydrogen và cần 1,23 V. Cặp chlorine và hydrogen cần 1,77 V. Cặp chlorine và natri cần 4,07 V, mà từ lâu trước đó nước đã lấy hết electron rồi. Vì thế không ai lấy được natri kim loại từ nước muối. Người ta làm natri khi không có nước, từ muối nóng chảy.

::: pitfall pit:cor-ions-present (Sản phẩm là các ion của muối)
"Trong cốc có sodium chloride, vậy điện phân cho natri và chlorine." Trong cốc còn có nước, và nước thì nhiều hơn hẳn. Trước khi gọi tên một sản phẩm, hãy viết ra *tất cả* những gì có thể nhận electron và tất cả những gì có thể nhường electron. Rồi hỏi xem đoạn leo nào ngắn nhất.
:::

Bây giờ hãy thử quy tắc ấy. Mỗi năm thế giới sản xuất hơn 70 triệu tấn chlorine, phần lớn bằng cách điện phân nước muối [@xiao2023]. Theo cái thang của chúng ta thì phải ra oxygen mới đúng. Sai ở đâu?

Cái thang cho bạn biết điện áp nhỏ nhất. Nó không cho biết tốc độ. Để làm ra một $\ce{O2}$, hai phân tử nước phải mất bốn ion hydrogen và bốn electron, và hai nguyên tử oxygen phải tìm được nhau. Việc đó đi qua nhiều giai đoạn, và nó chậm. Hai ion chloride thì cần ít việc hơn nhiều. Vậy trong nước muối đặc, ở một kim loại được chọn riêng cho việc này, chlorine về trước, dù đoạn leo của nó dài hơn. Khi chọn kim loại không khéo thì oxygen vẫn ra cùng, và người ta tốn nhiều công sức để ngăn nó [@xiao2023].

Chính điều đó đã xảy ra trong hình đầu tiên của mục này mà chúng tôi chưa nói gì. Kẽm đứng cao hơn hydrogen, nên ở lá kẽm đáng lẽ hydrogen phải ra trước. Nhưng trên kẽm nó ra chậm đến mức phần lớn electron đến với các ion kẽm. Bạn đã thấy chuyện này rồi. Trong Chương 11, oxygen đáng lẽ có thể kéo rất mạnh ở những đồng xu, mà nó lại quá chậm.

Vậy hãy dùng cái thang làm câu trả lời đầu tiên: nó nói điều gì *có thể* xảy ra ở một điện áp. Khi hai đoạn leo gần bằng nhau, hãy hỏi đoạn nào nhanh hơn, và hãy hỏi thí nghiệm.

::: check chk:uphill
1. Một bộ pin 1,5 V được nối ngược vào pin kẽm - đồng, cực dương của nó về phía kẽm. Điều gì xảy ra?
2. Khi điện phân, anode nối với cực dương của nguồn. Trong một cục pin đang thắp đèn, anode là cực âm. Ở cả hai trường hợp, điều gì giống nhau?
3. Một dung dịch có $\ce{Cu^2+}$ và $\ce{Zn^2+}$, mỗi thứ 1 mol/L. Bạn tăng điện áp từ từ. Kim loại nào ra trước ở cathode?
4. Các ống của @fig:cor-water-split có 12 mL hydrogen. Có bao nhiêu oxygen, và nếu một phần khí tan vào nước thì khí nào hụt đi nhiều hơn?
:::

Hai cái ống đã gợi cho ta một điều. Bốn electron làm ra hai phân tử hydrogen, không bao giờ là ba. Vậy dòng điện đếm nguyên tử. Biết cường độ dòng điện và thời gian thì phải biết được khối lượng của một lớp bạc trước khi vớt chiếc thìa ra. Còn nếu cân chiếc thìa thì phải biết được một mol electron mang bao nhiêu điện tích.
