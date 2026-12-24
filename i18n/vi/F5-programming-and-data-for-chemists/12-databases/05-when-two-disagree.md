---
title: Khi hai nguồn không khớp
source: content/F5-programming-and-data-for-chemists/12-databases/05-when-two-disagree.md
source_hash: cee6700e
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn hỏi một cơ sở dữ liệu và nhận một con số. Cho chắc, bạn hỏi cơ sở dữ liệu thứ hai, và nhận một con số khác. Bây giờ bạn biết ít hơn lúc đầu, hay ít ra có vẻ như thế. Thật ra bạn biết nhiều hơn. Hai con số khác nhau là một món quà: chúng chỉ cho bạn thấy ở đâu có một câu hỏi chưa ai đặt ra.

## Năm lí do {#sec:dbs-five-reasons}

Trước khi nghĩ đến một lỗi, hãy đi qua bốn lí do vô hại. @fig:dbs-five có đủ cả, mỗi lí do kèm một cặp số.

::: figure fig:dbs-five {fig=f5-12-five-reasons width=1}
Năm lí do khiến hai bản ghi của cùng một chất có thể khác nhau. Trong bốn trường hợp đầu, cả hai con số đều đúng.
:::

- *Đơn vị.* Nước sôi ở 100 và ở 373,15. Con số đầu tính bằng độ Celsius, con số sau tính bằng kelvin. Độ tan của muối ở 25 °C là 36,0 trong một danh sách và 26,5 trong danh sách khác [@pubchemsolubility2026]. Danh sách đầu tính số gam cho 100 g *nước*, danh sách sau tính số gam trong 100 g *dung dịch*. Hãy thử: $36{,}0 / (100 + 36{,}0) = 0{,}265$.
- *Dấu.* Nước đá tan chảy thì lấy vào 6,01 kJ/mol, và nước đông lại thì toả ra 6,01 kJ/mol. Danh sách này viết +6,01, danh sách kia viết −6,01. Chúng nói về hai chiều của cùng một bước.
- *Nhiệt độ.* Nước có khối lượng riêng 0,9999 g/cm³ ở 1 °C và 0,9970 g/cm³ ở 25 °C. Không kèm nhiệt độ thì hai chữ số cuối chẳng có nghĩa gì.
- *Dạng của chất.* Soda bán ngoài cửa hàng là $\ce{Na2CO3}$ với 105,99 g/mol, hoặc là $\ce{Na2CO3.10H2O}$ với 286,14 g/mol. Cái tên trên bao thường giống nhau. Kim cương và than chì đều là carbon, vậy mà khối lượng riêng của chúng là 3,52 và 2,26 g/cm³.
- *Một lỗi thật.* Máy chủ tập dượt cho đường 324,297 g/mol. Công thức cho 342,297. Hai chữ số đã đổi chỗ.

Chỉ trường hợp cuối cùng mới là lỗi. Nếu vội vứt đi một trong hai con số, bạn vứt luôn câu trả lời cho một câu hỏi mà bạn chưa thấy: ở nhiệt độ nào, ở dạng nào, cho 100 g của thứ gì?

Thứ tự cũng quan trọng. Hãy hỏi về đơn vị trước, vì việc ấy nhanh. Rồi đến dấu, nhiệt độ và dạng của chất. Nếu không điều nào giải thích được chỗ khác nhau, hãy đi tìm lỗi. Có những lỗi hay gặp, và mỗi lỗi để lại một dấu vết. Đổi chỗ hai chữ số cạnh nhau làm con số thay đổi một bội số của chín: $342 - 324 = 18$. Mất dấu phẩy thì sai mười lần. Sai dấu thì hai con số cách nhau hai lần giá trị ấy.

::: figure fig:dbs-check-disagree {fig=f5-12-check-disagree width=1}
Dùng cho câu 1 của phần tự kiểm tra bên dưới. Hai bản ghi cho một tính chất của nước. Chúng có mâu thuẫn không?
:::

## Hai nhân chứng hay một {#sec:dbs-witness}

Giả sử hai cơ sở dữ liệu khớp nhau đến chữ số cuối cùng. Con số bây giờ đã chắc chắn chưa? Còn tuỳ chúng lấy nó ở đâu. @fig:dbs-two-sources có hai trường hợp.

::: figure fig:dbs-two-sources {fig=f5-12-two-sources-one-paper width=1}
Bên trái, hai cơ sở dữ liệu chép cùng một bài báo. Đó là một nhân chứng nói hai lần. Bên phải, hai nhóm đã đo, mỗi nhóm với mẫu của mình. Đó là hai nhân chứng.
:::

Nếu cả hai lấy con số từ cùng một bài báo, chúng buộc phải khớp nhau, kể cả khi bài báo sai. Cơ sở dữ liệu thứ hai không thêm được gì. Nó chỉ cho thấy việc chép đã suôn sẻ. Về ô mạng của nước đá, bộ sách này có một bảng của riêng mình, ở Tập F1. Bảng ấy khớp hoàn toàn với cơ sở dữ liệu. Bạn không nên lấy thế làm phục, vì chúng tôi chép nó từ đó ra.

Hai nhóm đo độc lập với nhau thì hầu như không bao giờ khớp đến chữ số cuối cùng. Nhiệt độ sôi của một chất lỏng thông dụng đã có người đo hàng chục lần, và các giá trị trải ra trên vài phần mười độ. Vậy đây là một câu nghe lạ mà đúng: hai nguồn chênh nhau chút ít là dấu hiệu tốt hơn hai nguồn không chênh chút nào.

::: misconception mis:dbs-two-is-proof (Hai cơ sở dữ liệu khớp nhau, vậy con số đúng)
*Ý nghĩ:* hai nguồn độc lập nói giống nhau, nên điều đó phải đúng.

*Điều đúng:* chúng chỉ độc lập khi không cùng lấy từ một bài báo. Hãy lần ngược cả hai con đường cho đến khi bạn đứng trước một phép đo. Hãy đếm các phép đo chứ không đếm các cơ sở dữ liệu, như trong @sec:dbs-witness.
:::

::: figure fig:dbs-error-two {fig=f5-12-error-two-is-proof width=1}
Ba trang nói 80 và một trang nói 78. Ba trang kia chép của nhau. Vậy là một chọi một, chứ không phải ba chọi một. Mọi con số đều do chúng tôi bịa ra.
:::

## Con số đứng lạc ra ngoài {#sec:dbs-outlier}

Nhiều khi chẳng có nguồn thứ hai nào. Nhưng có thể có láng giềng. Trong @fig:dbs-outlier, nhiệt độ sôi của các alkane mạch thẳng đứng thành một hàng, từ một nguyên tử carbon đến mười hai. Mỗi nguyên tử carbon thêm vào làm nhiệt độ sôi tăng lên, và lần nào cũng tăng ít hơn lần trước một chút.

::: figure fig:dbs-outlier {fig=f5-12-outlier-in-a-list width=1}
Nhiệt độ sôi của mười hai alkane mạch thẳng. Các chấm đặc là trung bình tính từ NIST Chemistry WebBook, trong bộ dữ liệu của Tập O1. Cái vòng rỗng là bịa ra: để vẽ hình này, chúng tôi cho hai chữ số của một giá trị đổi chỗ.
:::

Giá trị của nonane không nằm trên đường cong. Nhìn các bước thì dễ thấy hơn nhìn các điểm. Từ octane đến nonane, danh sách tăng 34,1 K, còn từ nonane đến decane chỉ tăng 14,4 K. Các bước xung quanh đều tăng 20 đến 30 K. Giá trị đúng là 423,8 K, và lần trượt tay bịa ra của chúng tôi biến nó thành 432,8 K. Hiệu là 9, và đó là dấu vết của một lần đổi chỗ.

Một điểm lạc ra ngoài là một câu hỏi, không phải một lời kết tội. Hàng nhiệt độ sôi của $\ce{H2S}$, $\ce{H2Se}$ và $\ce{H2Te}$ kéo dài xuống thì cho nước khoảng −90 °C. Nước sôi ở 100 °C. Nếu có ai đó đã "sửa" giá trị bất thường này, chúng ta đã mất liên kết hydrogen (@sec:ice-four-families). Vậy trước hết hãy nhìn, rồi hỏi nguồn, sau cùng mới nói đến lỗi. Và dù bạn làm gì, hãy ghi lại: giá trị cũ, giá trị mới, và lí do.

## Hai danh sách, một khoá {#sec:dbs-key}

Bây giờ đến công việc hay gặp nhất. Bạn có hai danh sách và muốn có một. Một danh sách có lượng chloride trong 50 mẫu nước. Danh sách kia có nhiệt độ của 50 mẫu nước. Dòng nào thuộc về dòng nào?

Dùng tên của nơi lấy mẫu thì thật hấp dẫn. "Cây cầu" có trong cả hai danh sách. Nhưng người ta đã lấy mười hai mẫu ở cây cầu, vào những ngày khác nhau. Dòng "cây cầu" nào cũng khớp với mọi dòng "cây cầu".

::: figure fig:dbs-join {fig=f5-12-join-by-key width=1}
Cùng hai danh sách ngắn ấy, ghép theo tên của nơi lấy mẫu và ghép theo số của mẫu. Ghép theo tên, hai dòng và hai dòng thành bốn cặp, mà hai cặp trong đó chưa bao giờ có thật.
:::

Với các chất cũng vậy. "Soda" ở nhà này là $\ce{Na2CO3}$, ở nhà bên là $\ce{NaHCO3}$ (@sec:nam-four). "Muối" có thể là bất cứ chất nào trong một nghìn chất. Tên gọi là để cho người dùng. Để ghép, ta cần một *khoá*: một thứ chỉ thuộc về một vật duy nhất, và có mặt trong cả hai danh sách. Số CAS thì được. InChIKey cũng được [@heller2015], hoặc con số ghi trên chai của mẫu.

::: algorithm alg:dbs-merge (Ghép hai danh sách)
1. Chọn một khoá mà cả hai danh sách đều có. Đừng bao giờ lấy tên gọi.
2. Tìm trong từng danh sách những khoá đứng ở đó hai lần. Nếu có, hãy dừng lại và để người quyết định.
3. Với mỗi khoá của danh sách thứ nhất, tìm khoá ấy trong danh sách thứ hai. Nếu có, viết một dòng với cả hai giá trị.
4. Ghi lại những khoá chỉ có trong danh sách thứ nhất, và những khoá chỉ có trong danh sách thứ hai.
5. Đếm. Số cặp cộng số khoá lẻ loi phải cho đúng độ dài của từng danh sách.
:::

```go file=examples/F5/ask/join.go region=join
// Join brings two lists together by their keys.
// It also gives the keys that only one list has.
func Join(a, b []Row) (pairs []Pair, onlyA, onlyB []string) {
    inB := map[string]string{}
    for _, row := range b {
        inB[row.Key] = row.Value
    }
    inA := map[string]bool{}
    for _, row := range a {
        inA[row.Key] = true
        value, found := inB[row.Key]
        if found {
            pairs = append(pairs, Pair{row.Key, row.Value, value})
        } else {
            onlyA = append(onlyA, row.Key)
        }
    }
    for _, row := range b {
        if !inA[row.Key] {
            onlyB = append(onlyB, row.Key)
        }
    }
    return pairs, onlyA, onlyB
}
```

Hàm dựng hai map trước, để tìm một khoá là thấy ngay, và chương trình không phải mỗi lần lại đi dọc cả danh sách. Vòng lặp thứ nhất đổ các giá trị của `b` vào một map. Trong vòng lặp thứ hai, mỗi dòng của `a` tìm bạn cặp của mình. Vòng lặp thứ ba đi qua `b` một lần nữa, vì danh sách thứ nhất không biết gì về những dòng chỉ có trong danh sách thứ hai.

```text
rows: 50 and 50
keys that stand twice: [] []
pairs by the number of the sample: 47
only in the first list: ["W-07" "W-23" "W-41"]
only in the second list: ["W23" "W-7" "w-41"]
```

@fig:dbs-vanish cho thấy chuyện gì đã xảy ra. Cả hai danh sách đều có 50 dòng, nhưng chỉ có 47 cặp tìm thấy nhau. Hãy nhìn những khoá lẻ loi. Người này viết W-07, người kia viết W-7. Với bạn, đó là cùng một cái chai. Với chương trình, đó là hai xâu kí tự khác nhau.

::: figure fig:dbs-vanish {fig=f5-12-rows-that-vanish width=1}
Năm mươi dòng và năm mươi dòng cho 47 cặp. Ba dòng không có bạn cặp chính là cùng ba mẫu ấy, gõ theo một cách khác. Mọi mẫu đều do chúng tôi bịa ra.
:::

Nhiều chương trình ghép hai danh sách mà không nói gì về những dòng đã rơi mất. Bạn nhận 47 dòng, trông chúng ổn cả, và giá trị trung bình sai một chút. Vì vậy bước 4 là bước quan trọng nhất trong năm bước. Danh sách nào đã mất một thứ thì phải nói ra. Rồi một người sửa ba khoá ấy, ngay trong danh sách và có ghi chú, và ghép lại.

Còn tên của nơi lấy mẫu? Từ 50 mẫu, nó cho ra 510 cặp. Ít ra lỗi ấy còn kêu to.

## Bạn được mang gì theo {#sec:dbs-licence}

Bạn đã tìm được con số, đã kiểm tra nó, và nó nằm trong bảng của bạn. Bạn có được in nó ra không? Còn tuỳ bạn lấy gì, và @fig:dbs-licence có ba trường hợp.

::: figure fig:dbs-licence {fig=f5-12-licence-of-a-number width=1}
Một con số, một bức hình và cả một bộ sưu tập. Người ta bỏ càng nhiều công vào hình thức thì giấy phép càng có nhiều điều để nói. Luật không giống nhau ở mọi nước.
:::

Một giá trị đo riêng lẻ là một sự thật, và ở hầu hết các nước không ai sở hữu một sự thật. Một văn bản hay một bức hình về nó thì thuộc về người đã làm ra. Cả một bộ sưu tập cũng có thể được bảo vệ, ở vài nước bằng một luật riêng. *Giấy phép* của một bản ghi nói chủ nhân cho phép làm gì. Nếu không có giấy phép, bạn không biết, và khi ấy bạn hỏi. Trang này không phải lời khuyên của luật sư. Nhưng có một điều đúng ở mọi nơi: hãy nói con số lấy từ đâu. Bạn nợ điều ấy với những người đã đo, và cả với người đọc muốn kiểm tra bạn.

::: check chk:when-two-disagree
1. Hãy nhìn hai bản ghi trong @fig:dbs-check-disagree. Chúng có mâu thuẫn không?
2. Hai danh sách cho nhiệt của một phản ứng là −110,5 và +110,5 kJ/mol. Hãy nêu hai lí do có thể có.
3. Ba trang mạng cho cùng một nhiệt độ nóng chảy. Bạn phải tìm hiểu điều gì trước khi nói "ba nguồn"?
4. Một danh sách có 80 dòng, danh sách kia có 90. Ghép lại được 75 cặp. Mỗi danh sách còn thừa bao nhiêu khoá? Bạn làm gì với chúng?
:::
