---
title: Hai mươi tám ngày
source: content/T3-green-chemistry/08-designed-to-disappear/02-twenty-eight-days.md
source_hash: b7478db4
translator: agent:vi-2026-12
reviewed_by: ""
---

Một nhà sản xuất có hai phân tử giặt sạch như nhau. Phân tử nào sẽ hết? Không ai đợi được đến lúc con sông trả lời. Vì thế có một phép thử. Nó kéo dài bốn tuần, và phần lớn những gì luật pháp biết về "phân huỷ sinh học được" đều dựa vào đó.

## Một cái lọ có không khí {#sec:dgr-a-jar}

::: figure fig:dgr-jar {fig=t3-08-jar-with-air width=1}
Phép thử dưới dạng mô hình. Một ít chất nằm trong nước, cùng với một ít bùn của nhà máy xử lí nước thải. Ở đó không có gì khác để ăn. Một đồng hồ đo đếm phần hơi thở.
:::

Phòng thí nghiệm cho một lượng nhỏ chất ấy vào nước có vài thứ muối. Họ thêm một ít bùn, và trong bùn có vi sinh vật. Chất ấy là thức ăn duy nhất của chúng. Cái lọ đứng trong bóng tối, ở gần nhiệt độ phòng, có đủ không khí. Rồi người ta đo, ngày này qua ngày khác.

(Cuốn sách này không có thí nghiệm nào về việc ấy. Một cái lọ như thế nuôi sinh vật trong nước bẩn, và thứ đó không thuộc về căn bếp.)

Đo được cái gì? Không phải là "chất ấy đã hết". Đó là ý nghĩ đầu tiên, và là một ý yếu, như @sec:dgr-four-ways sẽ cho thấy. Tốt hơn là đo *hơi thở* của vi sinh vật. Chúng dùng oxygen, và chúng tạo ra carbon dioxide. Cả hai đều đếm được, và không cái nào xuất hiện nếu chất ấy chỉ trốn đi.

Cần bao nhiêu oxygen để biến tất cả thành carbon dioxide và nước? Công thức cho biết điều đó. Với một chất có $c$ nguyên tử carbon, $h$ nguyên tử hydrogen và $o$ nguyên tử oxygen trong phân tử,
$$ n(\mathrm{O_2}) = c + \frac{h}{4} - \frac{o}{2}. $$ {#eq:dgr-oxygen-demand}
Mỗi nguyên tử carbon lấy một O₂ và thành CO₂. Bốn nguyên tử hydrogen lấy một O₂ và thành hai phân tử nước. Phần oxygen đã có sẵn trong phân tử thì không phải mang đến nữa. Lượng này là nhu cầu *lí thuyết*, và những gì đồng hồ đo chỉ ra thì ghi thành một phần của nó.

::: example ex:dgr-oxygen-of-a-soap (Oxygen cho một phân tử giặt rửa)
Sodium dodecyl sulfate, C₁₂H₂₅NaO₄S, làm sạch trong nhiều loại dầu gội. Một cái lọ có 10 mg chất ấy trong một lít. Nếu đạt 60 phần trăm thì vi sinh vật cần bao nhiêu oxygen? Nhiều hơn hay ít hơn phần mà một lít nước giữ được?

*Phương trình.*
$$ \mathrm{C_{12}H_{25}NaO_4S + 18\,O_2 \rightarrow 12\,CO_2 + 12\,H_2O + NaHSO_4} $$

*Các khối lượng.* Một mol nặng 288,4 g, và 18 mol O₂ nặng 576,0 g. Vậy mỗi gam cần $576{,}0/288{,}4 = 2{,}00$ g oxygen.

*Trong lọ.* Mười miligam cần 20,0 mg cho cả chặng đường, và 12,0 mg cho 60 phần trăm.

*Nhìn lại.* Ở 20 °C, một lít nước sạch giữ 9,09 mg oxygen khi nó cân bằng với không khí [@rounds2020]. Vậy phần có trong nước không đủ. Cái lọ cần không khí ở bên trên, hoặc phải ít chất hơn nhiều. Phép tính này cũng đúng trong một con sông: thứ gì dễ ăn thì lấy mất hơi thở của cá (@sec:bod-room-for-oxygen).
:::

## Mốc phải đạt {#sec:dgr-pass-mark}

::: figure fig:dgr-twenty-eight {fig=t3-08-twenty-eight-days width=1}
Ba chất tự nghĩ ra trong phép thử. Dải xám là cửa sổ mười ngày. Với mỗi đường cong, nó mở ra khi đạt 10 phần trăm.
:::

Hãy đọc @fig:dgr-twenty-eight từ trái sang phải. Lúc đầu chưa có gì xảy ra. Những vi sinh vật dùng được chất ấy còn ít, và chúng cần thời gian để đông lên. Rồi đường cong đi lên. Rồi nó cong lại và dừng ở dưới 100 phần trăm.

Vì sao nó không tới 100? Vì vi sinh vật làm hai việc với thức ăn. Một phần nó đốt để sống, và từ phần kia nó xây tế bào mới. Carbon trong tế bào mới không ở trong khí. Nhưng đó cũng không còn là chất ban đầu nữa.

::: figure fig:dgr-where-carbon {fig=t3-08-where-the-carbon-goes width=1}
100 nguyên tử carbon của một chất dễ ăn nằm ở đâu sau bốn tuần, theo các số tròn của chúng tôi. Đồng hồ đo thấy phần khí.
:::

Vì thế người ta không đặt mốc ở 100. Nếu 60 phần trăm oxygen đã dùng hết, người ta coi như toàn bộ chất ấy đã bị tháo rời.

::: definition def:dgr-ready-biodegradability (Khả năng phân huỷ sinh học nhanh) {lean="none: một định nghĩa, không có gì để chứng minh"}
Một chất có **khả năng phân huỷ sinh học nhanh** (ready biodegradability) nếu nó đạt một trong các phép thử 28 ngày đã thống nhất, trong nước có không khí và với một lượng nhỏ vi sinh vật. Mốc là 60 phần trăm lượng oxygen hoặc carbon dioxide lí thuyết, hoặc 70 phần trăm carbon hoà tan. Trong nhiều quy định, phải đạt mốc trong vòng mười ngày sau 10 phần trăm đầu tiên.
:::

Các con số này là của Liên minh châu Âu [@eutestwords2011]. Ba chữ của định nghĩa gánh phần chính.

- *Phép thử:* đây là kết quả của một cách làm, không phải là một tính chất như điểm nóng chảy.
- *Thời gian:* 28 ngày, và thường có thêm cửa sổ mười ngày.
- *Mốc:* 60 hoặc 70 phần trăm, và đã đo cái gì là điều quan trọng. Carbon hoà tan cũng giảm khi chất ấy bám vào bùn.

Với các chất giặt rửa, luật của Liên minh châu Âu đòi 60 phần trăm trong 28 ngày. Ở đó, cửa sổ mười ngày không tính [@eudetergents2004]. Vậy với cùng một đường cong, một chất có thể đạt theo luật này mà không đạt theo luật khác.

Cái đuôi thẳng của @sec:dgr-what-happened là một ví dụ. Trong một báo cáo năm 2005, hai nghiên cứu nằm ngay dưới nhau, cả hai theo cùng một phương pháp. Một nghiên cứu đạt 83 phần trăm và giữ được cửa sổ. Nghiên cứu kia đạt 66,7 phần trăm và không giữ được [@oecdlas2005]. Cùng một phân tử, cùng một phương pháp, khác bùn.

## Không đạt nghĩa là gì {#sec:dgr-fail}

::: figure fig:dgr-failed {fig=t3-08-failed-is-not-for-ever width=1}
Một chất tự nghĩ ra đã không đạt. Đến ngày 28 mới được 29 phần trăm. Nếu có người đợi thêm, nó đã qua mốc vào ngày 35.
:::

Một cái lọ có ít vi sinh vật và ít thức ăn. Nếu loài phù hợp hiếm gặp, chúng có thể cần nhiều tuần mới đông lên được. Trong một con sông hay một nhà máy xử lí nước thải đã gặp chất này nhiều năm, chúng có sẵn ở đó rồi. Quy định của châu Âu nói thẳng điều này. Không đạt không nhất thiết có nghĩa là chất ấy sẽ tồn tại lâu trong thiên nhiên [@eutestwords2011].

Vậy không đạt nghĩa là: *chưa cho thấy được*. Đó là một lí do để nhìn kĩ hơn, bằng một phép thử dài hơn hoặc gần với con sông hơn. Đó không phải là bằng chứng rằng chất ấy ở lại.

Một ví dụ có hai kết quả cho thấy chuyện này đi xa đến đâu. Pentaerythritol là một phân tử nhỏ có bốn nhóm alcohol. Một phòng thí nghiệm tìm thấy 13 phần trăm sau 28 ngày, một phòng khác tìm thấy 97 phần trăm sau 12 ngày [@oecdpentaerythritol1998]. Bên nào đúng? Cả hai, mỗi bên cho thứ bùn của mình.

## Đạt thì không hứa điều gì {#sec:dgr-pass}

Đạt là một kết quả mạnh, vì cái lọ là một nơi sống nghèo nàn. Diethyl malonate, một ester nhỏ, thuộc nhóm nhanh. Trong hai bình, 90 và 94 phần trăm carbon hoà tan của nó đã hết sau bảy ngày [@oecdmalonates2005]. Một chất như thế nhiều khả năng cũng hết trong phần lớn các con sông.

Nhưng phép thử đã chạy với không khí, ở gần 20 °C, trong nước ngọt, với một chất duy nhất trong lọ. Nó không nói gì về những điều sau.

- *Bùn không có không khí.* Có không khí thì cái đuôi thẳng đạt. Không có không khí thì nói chung nó không bị phân huỷ [@oecdlas2005].
- *Cái lạnh.* Trong một con sông mùa đông, mọi thứ chạy chậm hơn (@ex:dgr-cold-river).
- *Các mảnh.* Đồng hồ đo đếm hơi thở và không gọi tên phần còn lại.
- *Tác hại.* Một chất hết trong một tuần vẫn có thể giết một con cá ngay ngày đầu tiên.
- *Đồ vật.* Phép thử dành cho một chất ở trong nước. Một cái thìa hay một cái túi là chuyện khác.

::: check chk:dgr-pass-or-fail
Người ta đã thử bốn chất (@fig:dgr-pass-or-fail).

1. Những chất nào đạt 60 phần trăm vào ngày 28? Chúng có giữ được cửa sổ mười ngày không?
2. Với chất nào bạn sẽ xin một phép thử dài hơn, và vì sao?
3. Một báo cáo viết về R: "Nó sẽ không bao giờ bị phân huỷ." Phép thử đã cho thấy điều gì?
:::

::: figure fig:dgr-pass-or-fail {fig=t3-08-check-pass-or-fail width=1}
Bốn đường cong tự nghĩ ra. Nét đứt là mốc 60 phần trăm.
:::
