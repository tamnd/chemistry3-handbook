---
title: Còn lại gì
source: content/P1-general-chemistry-the-structure-of-matter/03-who-runs-out-first/03-what-is-left.md
source_hash: abeee246
translator: agent:vi-2026-12
reviewed_by: ""
---

Cốc 5 đã lặng. Bây giờ trong cốc có gì? Không có soda, vì soda hết rồi. Có acid còn nằm chờ, có nước, có một muối, còn khí thì đã bay ra phòng. Mỗi thứ bao nhiêu?

Bạn có thể tính lần lượt từng số, rồi đánh rơi một số giữa đường. Một cái bảng ba hàng không cho bạn đánh rơi số nào. Bảng này dùng được cho mọi phản ứng trong bộ sách, nên hãy học một lần cho chắc.

## Ban đầu, thay đổi, cuối

Hãy bắt đầu với hộp ammonia trong @fig:lim-ammonia-box, ở đó bạn đếm được. Có bốn phân tử nitơ, sáu phân tử hydrogen, và phản ứng xảy ra hai lần.

| | $\ce{N2}$ | $\ce{H2}$ | $\ce{NH3}$ |
| --- | --- | --- | --- |
| Ban đầu | 4 | 6 | 0 |
| Thay đổi | −2 | −6 | +4 |
| Cuối | 2 | 0 | 4 |

Hàng thứ nhất là những gì bạn có. Hàng thứ hai là việc phản ứng làm: số lần xảy ra nhân với từng hệ số, dấu trừ cho chất bị dùng đi, dấu cộng cho chất tạo thành. Hàng thứ ba là tổng của hai hàng trên.

Hãy nhìn ba hàng và tìm xem tỉ lệ $1 : 3 : 2$ của phương trình nằm ở đâu. Nó nằm ở hàng giữa, và chỉ ở đó: 2, 6 và 4. Hàng đầu do bạn chọn. Hàng cuối là phần còn lại của những gì bạn chọn. Nhiều lỗi sinh ra vì đi tìm tỉ lệ của phương trình ở hàng đầu hoặc hàng cuối.

Bây giờ làm y như thế với mol. Cốc 5 nhận 2,00 g soda và 3,00 g acid, tức \qty{23.808}{mmol} và \qty{15.615}{mmol}. Thương nhỏ hơn là \qty{7.936}{mmol}, của soda. Đó là số lần phản ứng xảy ra. Hàng giữa trong @fig:lim-start-change-end là con số này nhân lần lượt với 3, 1, 3, 3 và 1.

::: figure fig:lim-start-change-end {fig=p1-03-start-change-end width=1}
Bảng của cốc 5 vẽ thành thanh, tính bằng mmol. Các thanh của hàng thay đổi vẽ thấp đi một nửa. Thanh chúc xuống là chất bị dùng đi, thanh hướng lên là chất tạo thành.
:::

::: example ex:lim-glass-five (Cuối cùng trong cốc 5 có gì?)
Hàng cuối của @fig:lim-start-change-end tính bằng mmol. Nhân mỗi lượng chất với khối lượng mol của nó là ra gam.

| | soda | acid | $\ce{CO2}$ | nước | citrate |
| --- | --- | --- | --- | --- | --- |
| Ban đầu, mmol | 23,808 | 15,615 | 0 | 0 | 0 |
| Thay đổi, mmol | −23,808 | −7,936 | +23,808 | +23,808 | +7,936 |
| Cuối, mmol | 0 | 7,679 | 23,808 | 23,808 | 7,936 |
| Cuối, g | 0 | 1,475 | 1,048 | 0,429 | 2,048 |

Tổng của hàng cuối là $1{,}475 + 1{,}048 + 0{,}429 + 2{,}048 = 5{,}000$ g. Lúc đầu có $2{,}00 + 3{,}00 = 5{,}00$ g. Hai số khớp nhau, và phải khớp như thế.
:::

Cộng các khối lượng chỉ tốn một dòng mà bắt được gần như mọi lỗi. Lần nào cũng nên làm. Nước trong bảng chỉ là nước do phản ứng sinh ra. Nước có sẵn trong cốc từ trước không tính vào đây.

Máy tính cũng điền được bảng này, và chương trình rất ngắn. Dưới đây là chương trình viết bằng ngôn ngữ Go. Mỗi hệ số mang dấu của hàng giữa, trừ cho chất bị dùng đi và cộng cho chất tạo thành.

```go file=examples/P1/who-runs-out/main.go region=table
// table lets the reaction run as often as it can.
func table(start, coef []float64) (change, end []float64) {
    runs := math.Inf(1)
    for i, c := range coef {
        if c < 0 { // used, not made
            runs = min(runs, start[i]/-c)
        }
    }
    for i, c := range coef {
        change = append(change, c*runs)
        end = append(end, start[i]+c*runs)
    }
    return change, end
}
```

Vòng lặp thứ nhất tìm thương nhỏ nhất. Vòng thứ hai viết hàng giữa rồi cộng vào hàng đầu. Chương trình đầy đủ nằm trong thư mục `examples/P1/who-runs-out` của kho mã nguồn của sách này. Đưa cho nó các lượng chất của cốc 5, nó in ra ba hàng đầu của bảng trong @ex:lim-glass-five.

## Một ngọn lửa thiếu không khí

Methane là thành phần chính của khí thiên nhiên. Nó cháy theo $\ce{CH4 + 2O2 -> CO2 + 2H2O}$. Nếu thiếu oxygen thì sao? Trên giấy, ta có thể cho 16,0 g methane gặp 48,0 g oxygen.

::: example ex:lim-methane (Methane khi thiếu oxygen)
Có $16{,}0/16{,}043 = 0{,}997$ mol methane và $48{,}0/31{,}998 = 1{,}500$ mol oxygen. Hai thương là $0{,}997/1 = 0{,}997$ mol và $1{,}500/2 = 0{,}750$ mol. Thương của oxygen nhỏ hơn, vậy oxygen hết trước, và phản ứng xảy ra \qty{0.750}{mol} lần.

Cuối cùng còn $0{,}997 - 0{,}750 = 0{,}247$ mol methane, \qty{0.750}{mol} carbon dioxide và \qty{1.500}{mol} nước. Tính bằng gam là $3{,}97 + 33{,}01 + 27{,}02 = 64{,}00$ g. Ban đầu có $16{,}0 + 48{,}0 = 64{,}0$ g.
:::

Trong @fig:lim-methane-box, bạn đếm được đúng tỉ lệ ấy chỉ với mười phân tử. Cứ bốn phân tử methane thì có một không tìm được oxygen.

::: figure fig:lim-methane-box {fig=p1-03-methane-box width=1}
Bốn phân tử methane và sáu phân tử oxygen, trước và sau. Còn dư một phân tử methane. Xám là carbon.
:::

::: pitfall pit:lim-flame (Ngọn lửa thật làm gì)
Bảng chỉ đếm điều phương trình nói, còn ngọn lửa thật khi thiếu oxygen thì không theo đúng như thế. Một phần carbon chỉ nhận được một nguyên tử oxygen, và carbon monoxide sinh ra. Đó là khí độc mà bạn không nhìn thấy, cũng không ngửi thấy. Vì vậy lò sưởi hay nồi hơi trong nhà phải luôn có đủ không khí từ bên ngoài vào. Cái bảng không nói dối. Nó đếm một phản ứng, mà phản ứng ấy không phải là phản ứng duy nhất.
:::

Vì thế, những người làm đầu đốt cố ý để chất khác hết trước. Đầu đốt nhận nhiều không khí hơn mức phương trình cần. Khi ấy khí đốt là chất phản ứng hết, còn oxygen dư. Làm sao một kĩ thuật viên biết không khí thừa đến đâu là quá nhiều? Chị đặt một cảm biến vào ống khói. Trong @fig:lim-chimney, chính chỗ oxygen còn dư báo cho chị biết.

::: figure fig:lim-chimney {fig=p1-03-chimney width=0.86}
Khí khô trong ống khói gồm những gì khi methane cháy hoàn toàn. Ở số 1, methane nhận vừa đúng lượng không khí nó cần. Tính cho không khí có 20,95 phần trăm oxygen, không kể hơi nước.
:::

Hãy thử xem. Cảm biến báo 4 phần trăm oxygen. Từ số 4 trên trục đứng, đi ngang đến đường màu đỏ rồi đi xuống. Đầu đốt đang nhận chừng 1,2 lần lượng không khí nó cần. Không có ý tưởng về chất phản ứng hết thì con số kia chẳng nói lên điều gì.

## Cố ý

Khi làm bánh kẹp, bạn không muốn thừa bánh mì hay phô mai. Trong hoá học, người ta tính trước cả phần thừa. Thường thì một chất đắt, một chất rẻ. Khi ấy người ta lấy dư chất rẻ để chất đắt được dùng đến hết.

Tên lửa là một trường hợp lạ hơn. Thùng nhiên liệu lớn của Tàu Con Thoi chở 616 tấn oxygen lỏng và 103 tấn hydrogen lỏng [@nasashuttle]. Phản ứng là $\ce{2H2 + O2 -> 2H2O}$. Chất nào hết trước?

Thương của oxygen là $6{,}165\times10^{8}/31{,}998 = 1{,}93\times10^{7}$ mol, của hydrogen là $1{,}026\times10^{8}/(2 \times 2{,}016) = 2{,}54\times10^{7}$ mol. Thương của oxygen nhỏ hơn, dù nó nặng gấp sáu. Đốt hết chỗ oxygen chỉ cần 78 tấn hydrogen. Khoảng một phần tư lượng hydrogen không có oxygen để cháy, như @fig:lim-rocket-tanks cho thấy.

::: figure fig:lim-rocket-tanks {fig=p1-03-rocket-tanks width=1}
Lượng chở trong thùng của Tàu Con Thoi, tính bằng tấn [@nasashuttle]. Phần hydrogen vẽ nét đứt không cháy được, vì oxygen đã hết. Cách chia này do chúng tôi tính.
:::

Chở theo 25 tấn khí không cháy được có phải là nhầm không? Không. Tên lửa bị đẩy đi nhờ khí phụt ra khỏi nó, mà phân tử nhẹ thì phụt ra nhanh hơn phân tử nặng. Hydrogen là phân tử nhẹ nhất. Phần không cháy vẫn nóng lên, và vẫn đẩy. Các kĩ sư không cần một tỉ lệ hoàn hảo. Họ cần tốc độ.

## Từ cái hộp đến phương trình

Đến giờ, phương trình luôn có trước. Hãy làm ngược lại. Có người cho bạn xem một cái hộp trước và sau phản ứng, và bạn phải tìm phương trình. Trong @fig:lim-box-to-equation, lúc trước có năm phân tử carbon monoxide và hai phân tử oxygen, lúc sau có một phân tử carbon monoxide và bốn phân tử carbon dioxide.

::: figure fig:lim-box-to-equation {fig=p1-03-box-to-equation width=1 interactive=box-to-equation}
Một cái hộp trước và sau, không có phương trình. Các hàng bên dưới là cái bảng của mục này, điền từ hình.
:::

Đừng chép nguyên những gì thấy trong hộp thành $\ce{5CO + 2O2 -> CO + 4CO2}$. Phân tử còn dư chẳng làm gì cả. Hãy lấy phần thay đổi: bốn $\ce{CO}$ và hai $\ce{O2}$ mất đi, bốn $\ce{CO2}$ mới có thêm. Đó chính là phương trình, và nó còn rút gọn được. Chia cho hai:

$$ \ce{2CO + O2 -> 2CO2} $$

Phương trình là hàng giữa của bảng, viết bằng những số nguyên nhỏ nhất. Những gì còn lại trong hộp chỉ là chuyện riêng của cái hộp ấy.

::: check chk:what-is-left
1. Một cái hộp có năm $\ce{N2}$ và chín $\ce{H2}$. Lập bảng cho $\ce{N2 + 3H2 -> 2NH3}$, khi phản ứng xảy ra nhiều lần nhất có thể.
2. Hàng nào của bảng phải theo đúng tỉ lệ các hệ số? Những hàng nào thì không cần?
3. Với cốc 1, có 2,00 g soda và 0,50 g acid, cuối cùng còn lại bao nhiêu gam soda?
4. Cảm biến trong ống khói cho thấy không có chút oxygen nào. Hãy nêu hai cách hiểu tin báo này. Cách nào là nguy hiểm?
5. Một bạn cộng được 5,3 g các chất ở cuối bảng, trong khi đầu bảng là 5,0 g. Đây có phải là phản ứng tạo thêm khối lượng không? Bạn sẽ làm gì?
:::
