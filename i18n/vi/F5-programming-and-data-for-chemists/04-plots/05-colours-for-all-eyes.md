---
title: Màu sắc cho mọi đôi mắt
source: content/F5-programming-and-data-for-chemists/04-plots/05-colours-for-all-eyes.md
source_hash: a4381b5f
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn vẽ ba đường cong màu đỏ sẫm, xanh lục sẫm và xanh lam. Trên màn hình của bạn, chúng khác nhau hết mức mà ba thứ có thể khác nhau. Rồi có người in trang ấy bằng một chiếc máy cũ không có màu. Một người khác nhìn vào màn hình của bạn, và người ấy chưa bao giờ thấy màu đỏ như bạn thấy. Đồ thị của bạn còn lại gì?

## Phần còn lại của màu {#sec:plt-lightness}

@fig:plt-grey có sáu màu, và dưới mỗi màu là thứ mà một máy in đen trắng làm ra từ nó.

::: figure fig:plt-grey {fig=f5-04-colours-in-grey width=1}
Sáu màu, và màu xám sáng ngang với từng màu. Con số là độ sáng.
:::

Màu vàng gần như biến mất. Xanh lục sẫm, đỏ sẫm và xanh lam đã thành cùng một màu xám, hoặc gần nhau đến mức bạn phải nhìn lại lần nữa. Khi in ra, *tên* của màu bị mất. Còn lại là màu ấy sáng đến đâu.

::: definition def:plt-lightness (Độ sáng) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Độ sáng** của một màu là con số cho biết màu ấy trông sáng đến đâu khi đặt cạnh màu trắng. Giấy trắng có 100 và màu đen có 0. Những bước bằng nhau của con số này được đặt ra để trông cũng như những bước bằng nhau.
:::

Làm sao có được con số ấy? Một màu trên màn hình do ba ngọn đèn tạo ra: đỏ, xanh lục và xanh lam. Mỗi đèn nhận một số từ 0 đến 255. Nhưng số ấy không phải là lượng ánh sáng. Nó đi lên theo một thang cong, để các bước hợp với mắt người. Vì vậy quy tắc có ba bước.

1. Đổi từng số trong ba số thành phần của nó so với ánh sáng đầy đủ.
2. Cộng ba phần ấy lại, sau khi nhân phần đỏ với 0,2126, phần xanh lục với 0,7152 và phần xanh lam với 0,0722 [@wikipediasrgb2026]. Xanh lục góp nhiều nhất, vì mắt ta nhạy nhất ở đó, còn xanh lam góp ít nhất.
3. Lấy căn bậc ba của tổng này, nhân 116, trừ 16 [@wikipediacielab2026]. Ở gần màu đen, một đường thẳng thay cho căn bậc ba.

::: example ex:plt-lightness (Đỏ và xanh lục, đầy đủ và sẫm)
*Đỏ đầy đủ* có ba số 255, 0, 0. Phần của đèn đỏ là 1, và tổng là 0,2126. Căn bậc ba là 0,597, và $116 \times 0{,}597 - 16 = 53$.

*Xanh lục đầy đủ* có 0, 255, 0, và tổng là 0,7152. Căn bậc ba là 0,894, và ta được 88. Vậy xanh lục đầy đủ sáng hơn đỏ đầy đủ rất nhiều. Khi in ra màu xám, bạn vẫn phân biệt được chúng.

*Đỏ sẫm*, 192, 0, 0, có phần là 0,527, và tổng là $0{,}2126 \times 0{,}527 = 0{,}112$. Kết quả là 40.

*Xanh lục sẫm*, 0, 128, 0, có phần là 0,216, và tổng là $0{,}7152 \times 0{,}216 = 0{,}154$. Kết quả là 46.

Nhiều đồ thị chọn hai màu sẫm này vì chúng trông dịu mắt. Chúng chỉ cách nhau 6.
:::

Trong Go, đây là ba bước ấy. Hàm `linear` làm bước thứ nhất, còn `math.Cbrt` là căn bậc ba.

```go file=examples/F5/plot/grey.go region=lightness
// Lightness says how light a colour of a screen looks, from 0 for black to
// 100 for white. Red, green and blue go from 0 to 255.
func Lightness(red, green, blue float64) float64 {
    light := 0.2126*linear(red) + 0.7152*linear(green) + 0.0722*linear(blue)
    if light < 0.008856 {
        return 903.3 * light
    }
    return 116*math.Cbrt(light) - 16
}

// linear gives the share of the full light that a number from 0 to 255 stands for.
func linear(number float64) float64 {
    v := number / 255
    if v <= 0.04045 {
        return v / 12.92
    }
    return math.Pow((v+0.055)/1.055, 2.4)
}
```

`go run ./F5/cmd/04-grey` in ra một bảng nhỏ gồm sáu màu. Theo thứ tự, đó là đỏ đầy đủ, xanh lục đầy đủ, đỏ sẫm, xanh lục sẫm, vàng và giấy:

```text
full red    53
full green  88
dark red    40
dark green  46
yellow      97
paper      100
```

Hãy nhìn hai dòng cuối. Màu vàng là 97 và giấy là 100. Một đường màu vàng trên giấy trắng chỉ hợp với phòng sáng và mắt trẻ, mà có khi cũng không xong. Trên màn hình đen, chính màu vàng ấy lại là một trong những màu tốt nhất bạn có thể chọn. Vậy độ sáng lúc nào cũng là chuyện của hai bên: đường vẽ và thứ nằm phía sau nó.

## Cầu vồng vẽ ra những đường biên {#sec:plt-rainbow}

Màu sắc thường đứng thay cho con số, chẳng hạn trên bản đồ nhiệt độ, hay trong hình một phổ thay đổi theo thời gian. Nhiều chương trình đưa ra một dải cầu vồng cho việc này, từ xanh lam qua xanh lục và vàng đến đỏ. Trông thật phong phú. Nó làm gì với các con số?

::: figure fig:plt-rainbow {fig=f5-04-rainbow-lies width=1}
Một ngọn đồi thoai thoải nhìn từ trên xuống, bằng hai bộ màu, mỗi bộ có bản màu xám của mình. Ngọn đồi có một đỉnh và không có đường biên nào.
:::

Hãy đi theo bản màu xám của cầu vồng trong @fig:plt-rainbow từ bên trái vào giữa. Nó sáng dần, rồi lại tối đi. Chỗ sáng nhất là ở màu vàng, mà màu vàng không nằm ở đỉnh đồi cũng không nằm ở chân đồi. Vì thế mắt thấy một dải sáng ở mỗi bên và một cái hố tối ở giữa, trong khi ở đó chỉ có một ngọn đồi thoai thoải. Khi nhìn bản có màu, mắt thấy đường biên ở những chỗ màu đổi nhanh. Dữ liệu không có gì như vậy. Ba nhà nghiên cứu viết rằng cầu vồng có thể làm lệch điều bạn thấy hơn 7 phần trăm của toàn bộ khoảng dữ liệu [@crameri2020].

Cặp ở dưới bắt đầu bằng màu tối và sáng dần theo những bước đều. Bản màu xám của nó vẫn có một ngọn đồi, và không ai phải hỏi màu nào nghĩa là "nhiều hơn".

Quy tắc thì ngắn: nếu màu đứng thay cho những con số có thứ tự, hãy để độ sáng tăng theo con số, bằng những bước đều. Nếu có một điểm giữa đáng chú ý, chẳng hạn điểm đóng băng trên bản đồ, hãy để độ sáng giảm từ đó về cả hai phía.

## Những đôi mắt khác {#sec:plt-other-eyes}

Mắt có ba loại tế bào để nhìn màu, gọi là *tế bào nón*. Ở một số người, một loại bị thiếu hoặc làm việc khác đi, và khi đó một số màu trông giống nhau. Khoảng 8 trong 100 người nam và 1 trong 200 người nữ có đôi mắt như thế [@crameri2020]. Trong một buổi giảng có năm mươi người nam thì chừng bốn người như vậy.

::: figure fig:plt-eyes {fig=f5-04-eyes-of-others width=1 interactive=eyes-of-others}
Ba đường cong màu đỏ sẫm, xanh lục sẫm và xanh lam: như mắt của đa số người thấy, như một đôi mắt không có tế bào nón nhạy với xanh lục sẽ thấy, và trong màu xám. Trên trang mạng, bạn chọn đôi mắt, và đổi sang màu đen, cam và xanh lam. Các màu được tính bằng một mô hình đã công bố [@machado2009].
:::

Ở hình giữa của @fig:plt-eyes, đỏ và xanh lục đã thành cùng một màu nâu. Người có đôi mắt như thế nghe "đường đỏ nằm trên đường xanh lục" mà không có gì để nhìn theo.

::: misconception mis:plt-same-eyes (Mọi đôi mắt thấy cùng những màu như nhau)
*Người ta nghĩ:* tôi thấy các đường này là đỏ và xanh lục. Vậy ai cũng thấy.

*Thật ra:* chừng mười hai người nam thì có một người không trông cậy vào đó được. Thường thì người ấy không nói ra, vì cả đời đã gặp những đồ thị như vậy. Cách chữa không phải là một đồ thị đặc biệt cho vài người. Hai màu khác nhau cả về độ sáng (@sec:plt-lightness) thì tốt cho tất cả: cho những đôi mắt khác, cho chiếc máy in cũ, cho ngọn đèn kém trong giảng đường.
:::

Hình này là kết quả của phép tính, và chưa có ai có đôi mắt như vậy nhìn thử hình này giúp chúng tôi. Nếu bạn quen một người có đôi mắt như thế, hãy đưa hình cho người ấy xem và hỏi.

## Không chỉ dựa vào màu {#sec:plt-patterns}

Có một cách chắc hơn việc chọn màu tốt hơn: điều gì cũng nói hai lần.

::: figure fig:plt-patterns {fig=f5-04-letters-and-patterns width=1}
Phẩm màu ở ba khoảng cách đến ngọn đèn, tính ra. Bên trái, chỉ có màu cho biết đường nào là đường nào, và bạn phải nhìn sang chú giải rồi quay lại. Bên phải, đường nào cũng có tên ở cuối và có kiểu nét của riêng mình.
:::

Ở bên phải của @fig:plt-patterns, bạn có thể bỏ hết màu đi mà không mất gì. Khoảng cách được ghi ở cuối mỗi đường, nên mắt không phải đi đến chú giải. Các kiểu nét là nét liền, nét đứt và nét chấm, và các màu cũng khác nhau về độ sáng. Chỉ một trong ba thứ ấy là đủ. Có cả ba thì chúng sống sót qua bản sao của một bản sao.

Bạn không cần chương trình nào để thử đồ thị theo cách này. Hãy in nó ra màu xám, hoặc dùng điện thoại chụp một tấm ảnh đen trắng, rồi đưa cho một người bạn với câu hỏi: "Đường nào là đường nào?"

::: figure fig:plt-check-grey {fig=f5-04-check-grey width=1}
Dùng cho phần tự kiểm tra: bốn cặp màu.
:::

::: check chk:colours-for-all-eyes
1. Cặp nào trong @fig:plt-check-grey biến mất khi in ra màu xám? Hãy dùng các con số của @fig:plt-grey.
2. Một đồ thị có đường cong màu vàng trên giấy trắng. Một người bạn in nó to hơn. Làm thế có ích không? Điều gì mới có ích?
3. Một tấm bản đồ cho thấy độ acid của một cái hồ bằng màu cầu vồng, và trong đó có một vòng màu vàng sắc nét. Bạn hỏi gì trước khi chèo thuyền ra đó?
4. Bạn chỉ được dùng một màu cho một đồ thị có ba đường cong. Bạn làm thế nào để phân biệt chúng?
:::
