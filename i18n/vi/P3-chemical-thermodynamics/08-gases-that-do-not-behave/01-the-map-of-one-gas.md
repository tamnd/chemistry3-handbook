---
title: Bản đồ của một chất khí
source: content/P3-chemical-thermodynamics/08-gases-that-do-not-behave/01-the-map-of-one-gas.md
source_hash: 05888301
translator: agent:vi-2026-12
reviewed_by: ""
---

Andrews để lại các bảng số, nên bạn có thể đứng sau lưng ông mà nhìn. Mỗi hàng của bảng có áp suất trên áp kế của ông và phần chỗ mà chất khí chiếm. Ta hãy vẽ các hàng ấy lên giấy xem chúng làm thành hình gì.

## Một đường nằm ngang {#sec:fug-flat-line}

@fig:fug-points có năm loạt số đo của ông. Mỗi màu là một nhiệt độ, và trong cùng một màu, chỉ có cái vít là thay đổi.

::: figure fig:fug-points {fig=p3-08-points-of-andrews width=1}
Các số đọc của Andrews ở năm nhiệt độ. Thể tích là của một mol, tính từ thang đo của chính ông. Áp suất là số trên áp kế không khí của ông. Các đường chỉ nối các điểm lại với nhau [@andrews1869].
:::

Hãy bắt đầu ở bên phải của loạt 13,1 °C và đi sang trái. Chất khí nhỏ lại và áp suất tăng. Ở 48,9 atm, các điểm rẽ ngoặt. Từ đó, thể tích giảm từ 0,289 xuống 0,050 L/mol, và trên cả quãng ấy áp suất chỉ tăng hơn một atmôtphe một chút. Rồi các điểm lại rẽ ngoặt và vọt lên. Ở góc thứ nhất, trong ống có hạt sương chất lỏng đầu tiên. Ở góc thứ hai, trong ống còn lại bọt khí cuối cùng.

Điều gì xảy ra giữa hai góc? Bạn ép, và chất khí nhường chỗ. Nhưng nó không đặc hơn. Một phần của nó chuyển thành chất lỏng, và phần còn lại vẫn thưa như trước. Vặn thêm thì có thêm chất lỏng chứ không có thêm áp suất. Một đường có áp suất không đổi, trên đó hai dạng nằm cạnh nhau: đoạn nằm ngang có nghĩa là thế.

(Vậy sao áp suất ở các điểm của ông vẫn nhích lên một chút? Khí của ông có lẫn khoảng một phần 500 không khí, và không khí không dễ đi vào chất lỏng như vậy. Đến cuối, cái bọt gần như toàn là không khí. Chính ông nói điều này.)

Bây giờ hãy nhìn 21,5 °C. Đoạn nằm ngang ở cao hơn và ngắn hơn. Ở 31,1 °C không còn đoạn nằm ngang nào, chỉ có một chỗ mà đường cong như bị mệt. Ở 48,1 °C, đến cả chỗ ấy cũng không còn.

## Vẽ đường ranh giới {#sec:fug-map}

Với các bảng số ngày nay, bạn có thể lấp các chỗ trống. @fig:fug-map là cùng hình ấy với những giá trị trơn, lấy từ các phương trình được khớp với hàng nghìn số đo [@nistgas2026]. Các đầu mút của những đoạn nằm ngang nằm trên một đường cong. Ta gọi đường cong này là *mái vòm*.

::: figure fig:fug-map {fig=p3-08-map-of-carbon-dioxide width=1}
Bản đồ của carbon dioxide. Mỗi đường là một nhiệt độ. Dưới mái vòm, hai dạng nằm cạnh nhau: ở đầu trái của một đoạn nằm ngang là chất lỏng, ở đầu phải là chất khí. Mái vòm chấm dứt ở điểm tới hạn [@nistgas2026].
:::

Có bốn vùng, và bạn gọi tên được từng vùng.

- *Bên phải mái vòm, dưới 31 °C:* khí. Ở đây người làm hoá học còn gọi nó là hơi, vì chỉ cần ép là nó hoá lỏng.
- *Bên trái mái vòm, dưới 31 °C:* lỏng. Các đường rất dốc, vì chất lỏng hầu như không chịu nhường chỗ.
- *Dưới mái vòm:* cả hai. Không có dạng carbon dioxide nào có thể tích này. Con số trên trục là trung bình của những gì ở trong ống.
- *Trên 31 °C:* một dạng duy nhất, và không có chữ nào thật hợp.

Khi nhiệt độ tăng, chất lỏng trên đường sôi loãng dần ra và chất khí ở trên nó đặc dần lên. Ở đỉnh mái vòm, hai dạng đã trở thành một.

::: definition def:fug-critical-point (Điểm tới hạn) {concept=critical-point lean="none: tên của một trạng thái của một chất; mô hình là vật lí"}
**Điểm tới hạn** của một chất là trạng thái mà ở đó chất lỏng và chất khí của nó, nằm cạnh nhau, trở thành như nhau. Nhiệt độ $T_\mathrm{c}$, áp suất $p_\mathrm{c}$ và thể tích mol $V_\mathrm{c}$ của trạng thái ấy là các hằng số tới hạn. Trên $T_\mathrm{c}$, không áp suất nào tạo ra được một ranh giới giữa chất lỏng và chất khí.
:::

Với carbon dioxide, các giá trị là $T_\mathrm{c} = 304{,}13$ K, $p_\mathrm{c} = 73{,}77$ bar và $V_\mathrm{c} = 0{,}094$ L/mol [@nistgas2026]. Nhiệt độ ấy là 30,98 °C. Andrews viết 30,92 °C, với một cái ống thuỷ tinh và một bể nước ấm.

Và thế là bạn có nửa đầu của câu trả lời. Ở 48 °C, ông đã ở phía trên đỉnh mái vòm. Ông ép mạnh như trước, nhưng không có mái nào để chui xuống dưới.

## Bao nhiêu phần là chất lỏng? {#sec:fug-lever}

Ở chính giữa đoạn nằm ngang, bao nhiêu phần carbon dioxide là chất lỏng? Một nửa chăng? Hãy nhìn @fig:fug-lever trước khi trả lời.

::: figure fig:fug-lever {fig=p3-08-lever-on-the-line width=1}
Một đoạn nằm ngang ở 13,1 °C, coi như một cái đòn bẩy. Trạng thái của cả ống đặt trên điểm tựa. Cánh tay đòn dài hơn thuộc về phần nhỏ hơn. Các thể tích lấy từ [@nistgas2026].
:::

::: derivation der:fug-lever (Quy tắc đòn bẩy) {lean="none: hai tổng trên các phần của một cái ống; mô hình là vật lí"}
Trong ống có một mol. Một phần $x$ của nó là chất lỏng, và $1-x$ là chất khí. Chất lỏng có thể tích mol $V_\mathrm{l}$, chất khí có $V_\mathrm{g}$. Các thể tích cộng lại với nhau, nên
$$ V = x\,V_\mathrm{l} + (1-x)\,V_\mathrm{g}. $$
Bỏ ngoặc, $V = V_\mathrm{g} - x\,(V_\mathrm{g} - V_\mathrm{l})$, rồi giải ra phần chất lỏng:
$$ x = \frac{V_\mathrm{g} - V}{V_\mathrm{g} - V_\mathrm{l}}. $$ {#eq:fug-lever}
Trên tử là quãng đường từ $V$ đến đầu *khí*, và dưới mẫu là cả đoạn nằm ngang. Vậy phần chất lỏng chính là cánh tay đòn ở phía *bên kia*.

*Hai phép thử.* Ở $V = V_\mathrm{g}$, phần chất lỏng là 0, ở $V = V_\mathrm{l}$ nó là 1.
:::

Ở 13,1 °C, hai đầu mút là 0,293 và 0,0526 L/mol. Ở chính giữa, tại 0,173, một nửa số *phân tử* ở trong chất lỏng. Nhưng có phải một nửa cái *ống* không? Chất lỏng chiếm $0{,}5 \times 0{,}0526 = 0{,}026$ L trong số 0,173 L, tức là 15 phần trăm. Vậy ở giữa chừng, bạn thấy một vũng nhỏ nằm dưới rất nhiều khí, mà một nửa số phân tử lại ở trong cái vũng ấy.

## Đi vòng qua đỉnh {#sec:fug-around}

Một mái vòm có đỉnh thì dẫn đến một chuyện lạ. Bạn có thể đi vòng qua nó. Trong @fig:fug-surface, áp suất là độ cao dựng trên thể tích và nhiệt độ, và các đoạn nằm ngang nằm trên một sườn dốc thu lại ở một điểm.

::: figure fig:fug-surface {fig=p3-08-pvt-surface-3d width=1 interactive=pvt-surface-3d}
Carbon dioxide vẽ thành một mặt. Sang phải: nhiều chỗ hơn. Ra phía sau: nóng hơn. Lên trên: áp suất cao hơn. Mảng tô đậm là vùng có chất lỏng và chất khí nằm cạnh nhau. Phía sau điểm tới hạn, mặt ấy tiếp tục mà không còn vùng này [@nistgas2026].
:::

Lấy một mol khí ở 21 °C và 50 bar. Làm nó ấm lên đến 50 °C. Ép nó đến 150 bar. Rồi làm nó nguội trở lại 21 °C. @fig:fug-walk vẽ con đường ấy. Cuối cùng bạn có một chất lỏng: đặc, khó nén, và nếu bây giờ bạn hạ áp suất thì nó sôi. Nó đã thành chất lỏng từ lúc nào?

::: figure fig:fug-walk {fig=p3-08-walk-around-the-top width=1}
Hai con đường từ khí đến lỏng. Đường ngắn đi qua đoạn nằm ngang, với một mặt phân cách trong ống. Đường dài đi vòng qua đỉnh. Trên đường dài, không lúc nào có mặt phân cách [@nistgas2026].
:::

Không lúc nào cả. Andrews đã đi con đường này, nhìn cái ống suốt cả quãng, và không thấy gì. Chất khí chuyển thành chất lỏng qua những bước mà không ai đếm được. Câu ông viết về việc ấy đến nay vẫn không cũ: "Trạng thái khí thông thường và trạng thái lỏng thông thường, nói gọn, chỉ là hai dạng cách xa nhau của cùng một trạng thái của vật chất" [@andrews1869, page 314].

Đây là nửa sau của câu trả lời. Chất lỏng không đi đâu cả. "Lỏng" và "khí" là hai cái tên cho hai đầu của một đoạn nằm ngang. Ở đâu không có đoạn nằm ngang, ở đó không có chỗ nào để đổi tên.

Cũng có thể thấy điều này ở một thể tích cố định, trong một ống kín và chắc với 0,094 L cho mỗi mol, tại một phòng thí nghiệm được xây cho áp suất cao. @fig:fug-border vẽ những gì thấy trong ống khi nó ấm lên. Mặt chất lỏng không hạ xuống và không dâng lên. Nó mờ đi.

::: figure fig:fug-border {fig=p3-08-border-that-fades width=1}
Một ống kín với 0,094 L cho mỗi mol, vẽ ở ba nhiệt độ. Các khối lượng riêng ghi dưới ống là của hai dạng. Áp suất trong ống trên 70 bar, nên đây là cảnh để xem ở phòng thí nghiệm có tấm chắn, không phải trong bếp [@nistgas2026].
:::

Ở gần điểm ấy, Andrews thấy "những vân di động hoặc lung linh khắp cả khối chất". Tại đó, một thay đổi rất nhỏ của áp suất hay nhiệt độ làm khối lượng riêng thay đổi nhiều. Vì thế những vùng thưa và vùng đặc cứ hiện ra rồi mất đi, và ánh sáng đi qua chúng giống như đi qua không khí trên mặt đường nóng.

::: check chk:fug-map
1. @fig:fug-check-map có bốn trạng thái, từ A đến D. Trạng thái nào là chất khí mà chỉ cần ép là hoá lỏng? Ở trạng thái nào bạn thấy một mặt phân cách?
2. Một cái ống ở 13,1 °C đang ở 0,12 L/mol. Bao nhiêu phần số phân tử ở trong chất lỏng? Hai đầu mút là 0,293 và 0,0526 L/mol.
3. Một bình thép chứa carbon dioxide có cả lỏng và khí ở 20 °C. Có người xả ra một ít khí. Lát sau, khi bình trở lại 20 °C, áp kế chỉ bao nhiêu?
4. "Trên 31 °C, carbon dioxide luôn là chất khí, ép mạnh đến đâu cũng vậy." Bạn sẽ hỏi người nói câu này điều gì?
:::

::: figure fig:fug-check-map {fig=p3-08-check-gas-or-liquid width=0.9}
Cho @chk:fug-map. Mái vòm của một chất và bốn trạng thái. Đường ở trên là đường ở nhiệt độ tới hạn.
:::

Bảng số thì chỉ là bảng số. Mỗi điểm trong đó đều phải đo. Liệu một phương trình có vẽ được cả tấm bản đồ, kể cả mái vòm không? Van der Waals đã thử, với hai hằng số, bốn năm sau Andrews.
