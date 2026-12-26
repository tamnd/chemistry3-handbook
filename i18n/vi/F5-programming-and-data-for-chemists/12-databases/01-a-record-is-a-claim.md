---
title: Bản ghi là một lời khẳng định
source: content/F5-programming-and-data-for-chemists/12-databases/01-a-record-is-a-claim.md
source_hash: 64bbcfc1
translator: agent:vi-2026-12
reviewed_by: ""
---

Con số 129,171 chẳng là gì cả. Nó có thể là một giá tiền. Có "Å³" đứng sau, nó là một thể tích. Có "ô mạng của nước đá" đứng trước, nó là một câu nói về tự nhiên. Và có "Goto, Hondoh và Mae đo, năm 1990" đứng dưới, bạn biết phải hỏi ai. Bản ghi trong cơ sở dữ liệu là cả bó ấy, chứ không phải con số ở giữa.

## Những gì đi cùng một con số {#sec:dbs-fields}

@fig:dbs-anatomy tháo rời một bản ghi có thật. Đó là mục 1538173 của Crystallography Open Database, một bộ sưu tập tinh thể miễn phí. Lát nữa chúng ta sẽ cho chương trình đi hỏi chính bản ghi này.

::: figure fig:dbs-anatomy {fig=f5-12-anatomy-of-a-record width=1}
Một giá trị và bảy thứ quanh nó, cho ô mạng của nước đá thường. Trong bản ghi thật thì thiếu một thứ. Mục 1538173 của Crystallography Open Database, đọc vào tháng 12 năm 2026, theo Goto, Hondoh và Mae [@goto1990].
:::

Hãy đi chầm chậm qua từng thứ, vì từ nay bạn sẽ làm thế với mọi bản ghi.

- *Giá trị và đơn vị.* 129,171 ångström khối. Một ångström là $10^{-10}$ m.
- *Nó thuộc về cái gì.* Ô mạng cơ sở của nước đá, trong đó có bốn phân tử.
- *Điều kiện.* Nước đá co lại khi lạnh, nên một thể tích không kèm nhiệt độ chỉ là nửa câu nói. Bản ghi này không có nhiệt độ. Bài báo thì có, ngay trong phần tóm tắt ngắn: 243 K, tức là −30 °C.
- *Nguồn.* Ba tác giả, một tạp chí, một năm, một trang. Đây là dòng quan trọng nhất. Nó nói ai đã đo.
- *Ngày và phiên bản.* Lần sửa cuối của bản ghi là tháng 9 năm 2018. Vậy sau khi có người gõ nó vào, nó đã được sửa ít nhất một lần.
- *Giấy phép.* Nó nói bạn được làm gì với bản ghi. Bộ sưu tập này để dữ liệu của mình cho mọi người dùng tự do, không ai giữ bản quyền [@cod2026].
- *Số của bản ghi.* Nhờ nó, người khác tìm lại đúng bản ghi này chứ không phải một bản ghi giông giống.

Nói thêm một chút về điểm thứ ba. Chúng tôi không thấy chỗ trống ấy ngay. Chúng tôi đi tìm nhiệt độ, không thấy, rồi mở phần tóm tắt của bài báo. Một chỗ trống trong bản ghi rất khó thấy, vì ở đó không có gì. Vì vậy một danh sách như trên mới có ích: bạn đi dọc theo danh sách, chứ không lướt mắt qua trang.

::: definition def:dbs-record (Bản ghi) {lean="none: một định nghĩa, không có gì để chứng minh"}
Một *bản ghi* là một mục của cơ sở dữ liệu: một giá trị hay nhiều giá trị, cùng với đơn vị, với vật và điều kiện mà chúng thuộc về, với nguồn, ngày tháng, và một con số hay một khoá để tìm lại nó.
:::

Một bản ghi hứa điều gì? Những người làm Crystallography Open Database đã trả lời rất cẩn thận. Họ coi bản ghi là lời của người đã đưa nó vào: *các tác giả này đã khẳng định điều này trong bài báo kia* [@grazulis2012]. Hãy đọc câu ấy hai lần. Cơ sở dữ liệu không nói rằng ô mạng của nước đá có thể tích này. Nó nói rằng có người đã báo cáo như vậy. Nếu các tác giả sai, bản ghi vẫn là một bản ghi tốt. Quy tắc đầu tiên mà chính những người ấy đặt ra cho công việc của mình rất ngắn: không bịa ra dữ liệu.

## Đường đi của một con số {#sec:dbs-way}

Một con số đi từ phòng thí nghiệm đến màn hình của bạn bằng cách nào? @fig:dbs-way đi theo một con số.

::: figure fig:dbs-way {fig=f5-12-way-of-a-number width=1}
Một con số đi từ tay này sang tay khác. Ở mỗi bước, có thể rơi mất hoặc thay đổi một thứ. Trong ví dụ bịa ra của chúng tôi, hai chữ số đổi chỗ ở bước thứ hai, và mọi bước sau chép lại lỗi ấy rất trung thành.
:::

Có người đo và viết một bài báo. Một người khác, thường là nhiều năm sau và ở một nước khác, đọc bài báo rồi gõ con số vào một biểu mẫu. Một cơ sở dữ liệu thứ hai lấy lại cơ sở dữ liệu thứ nhất, mỗi lần hàng nghìn bản ghi. Trang của bạn lấy từ đó. Phép đo chỉ làm một lần. Việc chép thì làm bốn lần.

Bước nào cũng có kiểu hỏng riêng. Tác giả lẫn hai cột. Người gõ đổi chỗ hai chữ số. Chương trình đổi đơn vị bị chạy hai lần. Cơ sở dữ liệu thứ hai làm rơi mất dòng chú thích "ở 80 °C". Và từ bước thứ hai trở đi, chẳng còn ai cầm bài báo trong tay nữa.

Chuyện ấy có hay xảy ra không? Với cấu tạo của các phân tử, đã có người đếm. Trong một cơ sở dữ liệu, có đến 8 phần trăm số hợp chất bị lỗi, còn ở vài nơi khác là từ 0,1 đến 3,4 phần trăm. Denis Fourches, Eugene Muratov và Alexander Tropsha đã gom các con số ấy lại, và họ nói thêm rằng một bài báo về hoá dược trung bình có hai lỗi như thế [@fourches2010]. Đó là kết quả đếm cho một số bộ sưu tập và một số năm nhất định. Bạn chỉ nên lấy từ đó độ lớn: không phải một phần triệu, cũng không phải cứ hai bản ghi thì sai một. Trong một danh sách vài trăm dòng, bạn nên tính trước là sẽ gặp một lỗi.

Vậy cơ sở dữ liệu không phải cuốn sách của sự thật, cũng không phải một đống rác. Nó là một cuốn sổ dày có nhiều người viết. Hãy đọc nó như đọc sổ của một đồng nghiệp giỏi: với lòng biết ơn, và với cây bút chì trong tay.

::: figure fig:dbs-check-record {fig=f5-12-check-record width=1}
Dùng cho câu 1 của phần tự kiểm tra bên dưới. Bốn bản ghi ngắn, đều do chúng tôi bịa ra. Ba bản ghi thiếu một thứ mà bạn cần.
:::

## Cái chuông trong chữ số cuối {#sec:dbs-check-digit}

Có một loại lỗi hay gặp đến mức người ta đã lắp chuông để báo. Bạn đã gặp nó ở Tập F4: chữ số cuối của số CAS tính ra từ các chữ số khác (@sec:smi-cas). Ở đó bạn làm cho một cái lọ. Bây giờ một chương trình phải làm việc ấy cho danh sách một nghìn dòng, và trước hết chúng ta làm lại bằng tay một lần, theo đúng cách của chương trình.

::: example ex:dbs-check-digit (Cái phong bì)
7732-18-5 có thể là số của nước không? Còn 7732-81-5?

*Bỏ chữ số cuối ra.* Đó là 5. Các chữ số còn lại xếp thành hàng là 7 7 3 2 1 8.

*Đếm vị trí từ bên phải,* bắt đầu bằng 1. Số 8 đứng ở vị trí 1, số 1 ở vị trí 2, số 2 ở vị trí 3, và số 7 đầu tiên ở vị trí 6. @fig:dbs-sum có cả hàng.

*Nhân rồi cộng.* $1 \times 8 + 2 \times 1 + 3 \times 2 + 4 \times 3 + 5 \times 7 + 6 \times 7 = 105$.

*Nhìn chữ số cuối của tổng.* Đó là 5, và trong con số có 5. Chúng khớp nhau.

*Bây giờ đến số kia.* Ở đây số 1 đứng ở vị trí 1 và số 8 ở vị trí 2. Tổng là $1 + 16 + 6 + 12 + 35 + 42 = 112$. Con số này cần chữ số 2 ở cuối, mà nó lại có 5. Vậy chưa có ai nhận số này từ sổ đăng kí.
:::

::: figure fig:dbs-sum {fig=f5-12-check-digit-sum width=1}
Phép cộng cho số của nước. Mỗi chữ số nhân với vị trí của nó, đếm từ bên phải. Chỉ chữ số cuối của tổng là đáng kể.
:::

::: algorithm alg:dbs-check-digit (Thử một số CAS)
1. Nhìn hình thức: hai đến bảy chữ số, dấu nối, hai chữ số, dấu nối, một chữ số. Nếu khác thế, hãy dừng và nói ra.
2. Xếp các chữ số của hai phần đầu thành một hàng.
3. Nhân mỗi chữ số với vị trí của nó, đếm từ bên phải và bắt đầu bằng 1. Cộng tất cả lại.
4. So chữ số cuối của tổng với phần cuối. Nếu khác nhau, hãy nói ở đó đang có chữ số nào và cần chữ số nào.
:::

Đoạn mã đầu tiên làm bước 3. Các chữ số đi vào thành một xâu kí tự không có dấu nối.

```go file=examples/F5/ask/number.go region=digit
// LastDigit takes all digits of a CAS number but the last, and gives the last one.
func LastDigit(digits string) int {
    sum := 0
    for i, r := range digits {
        place := len(digits) - i // counted from the right: 1, 2, 3
        sum = sum + place*int(r-'0')
    }
    return sum % 10
}
```

Vòng lặp đi qua các chữ số từ trái sang phải, như khi bạn đọc. Còn vị trí thì đếm từ bên phải. Vì vậy dòng có `place` đảo chiều đếm: với `"773218"`, chữ số đầu tiên có `i` = 0 và vị trí $6 - 0 = 6$. Phần `int(r-'0')` biến một kí tự thành con số của nó, như ở Chương 1 (@sec:hlo-cut). Còn `sum % 10` là số dư khi chia cho mười, tức là chữ số cuối.

Đoạn mã thứ hai đặt các bước 1, 2 và 4 quanh đó.

```go file=examples/F5/ask/number.go region=number
// CheckNumber gives no error when the last digit of a CAS number agrees with the others.
func CheckNumber(number string) error {
    parts := strings.Split(number, "-")
    if !threeParts(parts) {
        return fmt.Errorf("%q: expected 2 to 7 digits, 2 digits and 1 digit, with hyphens",
            number)
    }
    need := LastDigit(parts[0] + parts[1])
    if parts[2] != strconv.Itoa(need) {
        return fmt.Errorf("%s: the last digit is %s, and the other digits need %d",
            number, parts[2], need)
    }
    return nil
}
```

`strings.Split` cắt một xâu kí tự ở mỗi dấu nối và trả lại các mảnh. Hàm phụ `threeParts` xem độ dài của chúng, và chúng tôi không in nó ở đây. Cả chương trình nằm trong thư mục `examples/F5/ask` của kho mã đi cùng sách. Chúng ta đưa cho nó hai con số của mình và một số thiếu một dấu nối, và nó nói:

```text
7732-18-5 agrees
7732-81-5: the last digit is 5, and the other digits need 2
"57-501": expected 2 to 7 digits, 2 digits and 1 digit, with hyphens
```

Hãy nhìn dòng thứ hai lần nữa. Chương trình không hỏi "có phải bạn định viết 7732-18-5 không?". Nó có thể hỏi thế. Nhưng nếu có người gõ sai một chữ số khác, chữ số cuối cũng có thể ra đúng như vậy. Chương trình biết là *có* chỗ sai, chứ không biết sai *ở đâu*. Nếu nó tự sửa con số, nó đã bịa ra dữ liệu.

*Làm hỏng nó.* Hãy bỏ `place*` khỏi tổng, để các chữ số chỉ cộng với nhau. Khi ấy tổng của nước là 28, và tổng của con số sai cũng là 28. Với bản này, bạn sẽ không bao giờ nhận ra hai chữ số đã đổi chỗ. Chính phép nhân làm cho vị trí có ý nghĩa.

Trong @fig:dbs-swap bạn có thể tự thử.

::: figure fig:dbs-swap {fig=f5-12-swap-two-digits width=1 interactive=swap-two-digits}
Bạn thay một chữ số trong số của nước, hoặc cho hai chữ số cạnh nhau đổi chỗ. Tổng thay đổi, và chữ số cuối khớp hay không khớp.
:::

::: misconception mis:dbs-in-the-database (Có trong cơ sở dữ liệu thì là đúng)
*Ý nghĩ:* chuyên gia làm ra cơ sở dữ liệu và máy tính kiểm tra nó, vậy con số trong đó là sự thật.

*Điều đúng:* máy tính kiểm tra được hình thức và tổng. Nó không kiểm tra được thế giới. Số 7647-14-5 có chữ số cuối khớp. Nếu nó đứng ở dòng của nước thì nó sai ở đó, vì nó là số của muối ăn, và chẳng tổng nào cho bạn biết điều ấy. @sec:dbs-check-digit nói tổng nghe được những gì.
:::

::: figure fig:dbs-error-knows {fig=f5-12-error-database-knows width=1}
Hai cái chuông, và mỗi cái nghe được gì. Tổng nghe thấy một lần trượt tay. Còn chuyện con số thuộc về một cái lọ khác thì chỉ có nguồn thứ hai mới cho biết.
:::

Tổng bỏ sót bao nhiêu lần trượt tay? Ở Tập F4 bạn đã tìm ra chỗ chúng nấp: ở các vị trí chẵn là những chỗ chênh nhau năm, ở vị trí 5 là mọi chỗ chênh nhau một số chẵn (@der:smi-check-digit). Với số của nước, chúng tôi cho chương trình thử hết. Có 63 cách gõ sai một chữ số, và bảy cách lọt qua. Có năm lần đổi chỗ hai chữ số cạnh nhau làm con số thay đổi, và cả năm đều bị phát hiện, kể cả lần có chữ số cuối. Với giá một chữ số thì đó là cái chuông tốt. Nhưng chuông không reo chưa chứng minh được là trong nhà không có ai.

::: check chk:a-record-is-a-claim
1. Hãy nhìn @fig:dbs-check-record. Trong bốn bản ghi, bản nào dùng được ngay? Mỗi bản còn lại thiếu gì?
2. Một bản ghi viết "nguồn: một cơ sở dữ liệu khác". Đó có phải là nguồn không?
3. Hãy thử 58-08-2 và 58-80-2 trên một phong bì. Số nào có thể có?
4. Số của muối và số của nước nằm nhầm dòng trong một danh sách. Chuông nào reo?
:::
