---
title: Tìm theo quy tắc và tìm ngẫu nhiên
source: content/Q2-computational-chemistry/07-too-many-shapes/03-search-by-rule-and-by-chance.md
source_hash: "e13b5ed5"
translator: agent:vi-2026-12
reviewed_by: ""
---

Một chương trình tối ưu hoá đi xuống dốc. Nó không bao giờ leo qua một con đèo để nhìn thung lũng bên cạnh. Vì thế, hình dạng bạn nhận được là do hình dạng bạn bắt đầu quyết định. Muốn tìm những hình dạng khác, bạn phải bắt đầu ở những chỗ khác. Mục này hỏi: ở đâu, bao nhiêu lần, và khi nào thì được dừng.

## Một chỗ xuất phát, một hình dạng {#sec:cnf-one-start}

::: definition def:cnf-search (Tìm kiếm cấu dạng) {concept=conformer-search lean="none: tên của một cách làm việc"}
Một cuộc **tìm kiếm cấu dạng** cho một chương trình tối ưu hoá chạy từ nhiều hình dạng của một phân tử, bỏ đi những kết quả trùng nhau, và trả về danh sách các thung lũng khác nhau cùng năng lượng của chúng.
:::

Chúng tôi đã làm việc này cho alanine, phân tử ở phần mở đầu. Một chương trình tạo ra 100 chỗ xuất phát ngẫu nhiên. Trường lực MMFF94 đưa mỗi chỗ xuống đáy thung lũng của nó.

::: figure fig:cnf-one-start {fig=q2-07-one-start-one-shape width=1}
Một trăm chỗ xuất phát của alanine và nơi chúng kết thúc. Mỗi chấm là một chỗ xuất phát, và độ cao là năng lượng của thung lũng theo MMFF94. Chúng tôi tự tính bằng RDKit.
:::

100 chỗ xuất phát kết thúc trong sáu thung lũng. Ba thung lũng được tới 24 lần mỗi cái, và thung lũng hiếm nhất sáu lần. Chỉ với một chỗ xuất phát, bạn đã nhận được một trong sáu thung lũng, và không có thông báo nào rằng còn những cái khác. Chương trình không nói dối. Nó đã trả lời đúng câu hỏi được đặt ra: "Thung lũng nào nằm ở chân của *sườn dốc này*?"

## Lưới điểm hay bốc thăm {#sec:cnf-grid}

Có hai cách chọn các chỗ xuất phát.

*Theo quy tắc.* Bạn đi qua mọi tổ hợp của các góc. Với alanine, chúng tôi đã lập một danh sách 36 chỗ ở @sec:cnf-three-choices. Không gì bị quên, miễn là danh sách các góc của bạn tốt. Nhưng con số tăng như $3^n$, và đến mười liên kết thì hết đường.

*Ngẫu nhiên.* Bạn bốc thăm các góc, hoặc chỗ của các nguyên tử. Bạn dừng lúc nào cũng được, kể cả với một mạch dài. Nhưng bạn không bao giờ biết chắc là mình đã có đủ.

::: figure fig:cnf-rule-chance {fig=q2-07-rule-or-chance width=1}
Hai góc của một phân tử làm hai cạnh của một tấm bản đồ. Bên trái là các chỗ xuất phát trên một lưới điểm. Bên phải là cùng số chỗ xuất phát nhưng ngẫu nhiên: một số nằm sát nhau, và có những lỗ hổng. Mỗi thung lũng gom các chỗ xuất phát trong vùng của riêng nó. Hình vẽ.
:::

Cách thứ ba là đi bộ. Nó bắt đầu từ một hình dạng đang có, đẩy phân tử một cái, tối ưu hoá, rồi đi tiếp từ đó. Chương trình CREST làm việc này với GFN2-xTB. Nó để phân tử chuyển động và đẩy phân tử ra khỏi mọi hình dạng mà nó đã thấy [@pracht2020]. Đây là dụng cụ cho mười liên kết trở lên.

Bây giờ hãy xem hai danh sách của chúng tôi tìm được gì.

| | chỗ xuất phát | thung lũng khác nhau (MMFF94) | hai thung lũng thấp nhất |
|---|---|---|---|
| ngẫu nhiên | 100 | 6 | không tìm thấy |
| theo quy tắc | 36 | 11 | tìm thấy |

Cuộc bốc thăm đã bỏ sót năm trong mười một thung lũng, trong đó có hai thung lũng thấp nhất với trường lực này. Sao lại thế được, khi đã thử nhiều lần như vậy?

Đó không phải là một cuộc bốc thăm công bằng. RDKit rút thăm với một bảng các góc được ưa chuộng, và bảng ấy lấy từ các tinh thể [@riniker2015]. Với nhóm acid, bảng này có một ý kiến rõ ràng. Trong cả 100 chỗ xuất phát, hydrogen của $\ce{OH}$ đứng ở phía của oxygen có liên kết đôi. Năm thung lũng bị thiếu có nó ở phía kia. Chương trình tối ưu hoá không lật nó sang được, vì giữa hai phía có một ngọn đồi.

Và phía bị thiếu ấy không phải là lỗi của trường lực. Một trong hai hình dạng mà vi sóng nhìn thấy năm 2004 có hydrogen nằm ở đó [@blanco2004]. **Một cuộc tìm kiếm với một nghìn lần thử như thế cũng sẽ không bao giờ cho thấy nó.**

## Khả năng bỏ sót một hình dạng {#sec:cnf-missed}

Với một cuộc bốc thăm công bằng, ta nói được danh sách an toàn đến đâu.

::: law law:cnf-missed (Khả năng bỏ sót một hình dạng) {lean="none: tích của các xác suất độc lập"}
Một lần thử tìm thấy một hình dạng nào đó với xác suất $p$. Khi ấy $n$ lần thử độc lập đều bỏ sót nó với xác suất
$$ (1-p)^n. $$ {#eq:cnf-missed}
:::

::: example ex:cnf-missed (Sáu mươi lần đã đủ chưa?)
*Cứ hai mươi lần thử thì một lần tìm thấy một hình dạng. Xác suất để 60 lần thử bỏ sót nó là bao nhiêu? Cần bao nhiêu lần thử để hạ xác suất ấy xuống 1 phần trăm?*

*Sáu mươi lần thử.* $(1 - 0{,}05)^{60} = 0{,}046$. Trong 22 cuộc tìm kiếm thì có một cuộc mà hình dạng ấy không nằm trong danh sách.

*Để còn 1 phần trăm.* $n = \ln 0{,}01/\ln 0{,}95 = 89{,}8$. Bạn cần 90 lần thử.

*Đọc nó.* Bạn không bao giờ biết $p$ của một hình dạng mà bạn chưa thấy. Định luật cho biết một hình dạng phải hiếm đến đâu mới thoát khỏi bạn. Sau 90 lần thử, một hình dạng có $p$ trên 5 phần trăm đã được tìm thấy với xác suất ít nhất là 99 phần trăm.
:::

::: figure fig:cnf-got-all {fig=q2-07-have-we-got-all interactive=have-we-got-all width=1}
Số hình dạng khác nhau của alanine đã tìm thấy sau mỗi lần thử, với hai danh sách. Trên màn hình, bạn có thể đi qua từng lần thử một. Cả hai đường đều nằm ngang dần, nhưng ở hai độ cao khác nhau. Chúng tôi tự tính bằng MMFF94.
:::

Có một dấu hiệu thứ hai, và nó chỉ cần danh sách của chính bạn. Hãy đếm những hình dạng mà bạn đã thấy đúng *một lần*. Chia cho số lần thử. Đó là một phỏng đoán tốt cho xác suất để lần thử tiếp theo đem lại cái mới. Alan Turing và I. J. Good tìm ra quy tắc này khi làm việc với các mật mã [@wikipediagoodturing2026]. Nếu danh sách của bạn có nhiều hình dạng mới chỉ gặp một lần, hãy làm tiếp.

::: example ex:cnf-alanine-starts (Cuộc bốc thăm nói gì về chính nó)
*Trong danh sách ngẫu nhiên, sáu hình dạng được thấy 24, 24, 24, 14, 8 và 6 lần. Quy tắc nói gì? Còn với danh sách theo quy tắc, trong đó một trong mười một hình dạng chỉ được thấy một lần?*

*Ngẫu nhiên.* Không hình dạng nào chỉ được thấy một lần, nên phỏng đoán là $0/100$. Lần thử tiếp theo sẽ không đem lại gì mới.

*Theo quy tắc.* Phỏng đoán là $1/36 = 3$ phần trăm. Quy tắc này được làm ra cho việc bốc thăm, nên đây chỉ là một gợi ý.

*Đọc nó.* Phỏng đoán thứ nhất đúng. Thêm một trăm lần thử nữa có lẽ cũng tìm thấy đúng sáu hình dạng ấy. Nhưng danh sách vẫn sai, vì với năm hình dạng kia, $p$ gần bằng không trong cuộc bốc thăm này. **Một đường nằm ngang cho bạn biết cách tìm này đã hết. Nó không cho bạn biết các hình dạng đã hết.** Hãy dùng hai cách khác nhau rồi so sánh.
:::

## Rẻ trước, tốt sau {#sec:cnf-funnel}

Một trường lực cần một phần nhỏ của một giây cho một thung lũng của alanine. Một phiếm hàm cần nhiều phút. Vì thế không ai đi tìm bằng phiếm hàm. Bạn tìm bằng phương pháp rẻ, sắp xếp, và chỉ đưa những cái tốt nhất cho phương pháp sau.

::: figure fig:cnf-funnel {fig=q2-07-funnel-of-methods width=1}
Một cái phễu cho alanine. Các chỗ xuất phát đi vào trường lực, các thung lũng của nó đi vào GFN2-xTB, và những gì còn lại đi vào một phiếm hàm như B3LYP-D4. Ở đầu hẹp, mỗi hình dạng tốn hơn nhiều so với ở đầu rộng. Hình vẽ. Số chỗ xuất phát và số thung lũng là của cuộc tìm kiếm của chính chúng tôi.
:::

Giữa hai bước, danh sách thay đổi theo hai cách. Các thung lũng có thể nhập làm một. Từ mười một thung lũng của MMFF94, GFN2-xTB làm ra chín, vì có hai cặp chạy vào nhau. Và thứ tự có thể đổi, đôi khi đổi hẳn.

::: figure fig:cnf-order {fig=q2-07-order-changes width=1}
Cùng những hình dạng của alanine theo hai phương pháp, mỗi hình dạng một đường nối. Trái: MMFF94. Phải: GFN2-xTB. Năng lượng tính từ hình dạng thấp nhất của từng phương pháp. Chúng tôi tự tính.
:::

Hãy nhìn các đường cắt nhau. Hình dạng thấp nhất của GFN2-xTB là số 4 trong trường lực, và ở đó nó nằm cao hơn đáy 17,3 kJ/mol. Hai hình dạng thấp nhất của trường lực nằm ở 10,3 và 12,6 kJ/mol trong GFN2-xTB. Tính ra các phần thì đây là một phân tử khác. Theo MMFF94, 99,8 phần trăm alanine có hydrogen của nhóm acid ở phía xa. Theo GFN2-xTB, chưa đến 2 phần trăm.

Vậy bao nhiêu phần của danh sách được đi tiếp sang bước sau? Bạn giữ lại mọi hình dạng trong một *cửa sổ năng lượng* phía trên hình dạng thấp nhất, và cửa sổ phải rộng hơn sai số của phương pháp rẻ.

::: figure fig:cnf-window {fig=q2-07-window-of-energy width=1}
Cánh cổng thứ nhất phải rộng bao nhiêu? Mỗi vòng tròn là một hình dạng của alanine: năng lượng của nó theo MMFF94 và theo GFN2-xTB. Với một cửa sổ 12 kJ/mol, chỉ hai hình dạng ở bên trái được đi tiếp, và hình dạng tốt nhất bị mất. Chúng tôi tự tính.
:::

Một cửa sổ 12 kJ/mol nghe có vẻ rộng rãi, vì nó gần bằng năm lần $RT$. Với alanine, nó đã vứt đi hình dạng tốt nhất và giữ lại hai hình dạng khác. Muốn giữ mọi hình dạng trong vòng 10 kJ/mol kể từ hình dạng tốt nhất, cửa sổ phải rộng 27 kJ/mol. Khi chỉ có mười một thung lũng, lựa chọn đúng là giữ hết.

**Cái gì đã bị loại thì ở ngoài luôn.** Một hình dạng mà cánh cổng thứ nhất đã loại thì không bao giờ trở lại. Không phương pháp nào về sau sửa được điều đó, dù nó tốt đến đâu. Khi bạn đọc "chúng tôi dùng cấu dạng bền nhất", hãy hỏi phương pháp nào đã đứng gác cổng.

## Cùng một hình dạng hay không? {#sec:cnf-same}

Một chương trình so các kết quả bằng những con số. Hai năng lượng không bao giờ bằng nhau đến mọi chữ số, nên nó cần các giới hạn.

::: law law:cnf-same (Khi nào hai kết quả là một hình dạng) {lean="none: một quy tắc làm việc với các giới hạn tự chọn"}
Hai kết quả của cùng một phương pháp được coi là cùng một hình dạng nếu năng lượng và ba hằng số quay của chúng trùng nhau trong những giới hạn mà bạn nêu ra. Hai ảnh gương của nhau trùng nhau ở cả hai thứ ấy. Muốn phân biệt chúng, hãy so các góc có kèm dấu.
:::

Cuộc tìm kiếm của chúng tôi lấy 0,02 kJ/mol và 0,2 phần trăm cho trường lực. Ba hằng số quay cho biết các khối lượng nằm quanh tâm như thế nào (@def:rgd-rotational-constant). Chúng không phụ thuộc vào việc phân tử được xoay ra sao, cũng không phụ thuộc vào số thứ tự của các nguyên tử. Vì thế, chúng hợp với việc này hơn một danh sách toạ độ.

::: figure fig:cnf-same-or-not {fig=q2-07-same-or-not width=1}
Ba cặp kết quả, đặt chồng lên nhau. Trái: cùng một hình dạng từ hai chỗ xuất phát. Giữa: một ảnh gương, ở đây là hai dạng gauche của butane. Phải: một hình dạng khác.
:::

Nếu các giới hạn quá rộng, hai hình dạng thành một, và một phần bị mất. Nếu chúng quá hẹp, một hình dạng được đếm hai lần. Khi ấy phần của nó tăng gấp đôi. Lỗi thứ hai rất dễ mắc với một chương trình tối ưu hoá cẩu thả, vì các lần chạy dừng ở những chỗ hơi khác nhau.

Hai hàm ngắn đưa @law:cnf-missed vào mã. Hàm thứ hai trả lời câu hỏi của ví dụ.

```go file=examples/Q2/shapes/shapes.go region=missed
// Missed is the probability that a number of tries never ends in a shape
// that one try reaches with the probability p.
func Missed(p float64, tries int) float64 {
    return math.Pow(1-p, float64(tries))
}

// Tries is how many tries push this probability to the limit or lower.
func Tries(p, limit float64) int {
    return int(math.Ceil(math.Log(limit) / math.Log(1-p)))
}
```

::: check chk:cnf-stop
1. @fig:cnf-check-stop có hai đường cong của số hình dạng mới theo số lần thử. Với phân tử nào thì bạn dừng?
2. Một cuộc tìm kiếm đã tìm thấy 12 hình dạng trong 80 lần thử, và 8 trong số đó chỉ một lần. Bạn làm gì?
3. Chương trình tối ưu hoá của bạn đã dừng với các lực nhỏ. Một người bạn nói: "Vậy đây là hình dạng thấp nhất." Bạn trả lời thế nào?
:::

::: figure fig:cnf-check-stop {fig=q2-07-check-when-to-stop width=1}
Dành cho câu 1 của @chk:cnf-stop. Số hình dạng mới theo số lần thử, với hai phân tử.
:::
