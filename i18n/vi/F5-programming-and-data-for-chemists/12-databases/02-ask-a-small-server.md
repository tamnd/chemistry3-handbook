---
title: Hỏi một máy chủ nhỏ
source: content/F5-programming-and-data-for-chemists/12-databases/02-ask-a-small-server.md
source_hash: 3c122d3a
translator: agent:vi-2026-12
reviewed_by: ""
---

Con chó nằm đợi ở cửa, người phục vụ đứng cạnh nhà bếp, người thủ thư sau quầy: họ không làm gì cho đến khi có người hỏi. *Máy chủ* là một chương trình thuộc loại ấy. Nó đợi, trả lời một câu hỏi, rồi lại đợi. Tên gọi có chữ "máy", nhưng ở đây ta nói đến chương trình chứ không phải cái máy. Trong mục này bạn khởi động một máy chủ, và viết chương trình đi hỏi nó.

## Hai chương trình trên một máy tính {#sec:dbs-two-programs}

Bạn cần hai cửa sổ. Ở cửa sổ thứ nhất, bạn khởi động máy chủ tập dượt.

```text
$ go run ./F5/cmd/12-server
the practice server listens at http://127.0.0.1:8012
```

Rồi chẳng có gì xảy ra. Thế là đúng. Nó đang đợi. Cửa sổ ấy là của nó, cho đến khi bạn dừng nó bằng hai phím Ctrl và C.

Địa chỉ cho biết nó ở đâu. Máy tính nào cũng tự gọi mình là 127.0.0.1, nên chỉ những chương trình trên chính máy ấy mới hỏi được máy chủ này. Không câu hỏi nào ra khỏi nhà, và không ai ở ngoài vào được. 8012 là số của một cánh cửa, vì trên một máy tính có thể có nhiều máy chủ cùng ở. @fig:dbs-address ghi tên của mọi phần.

::: figure fig:dbs-address {fig=f5-12-address-in-parts width=1}
Các phần của một địa chỉ. Phần đầu nói câu hỏi dùng ngôn ngữ nào, rồi đến máy tính và cánh cửa. Phần còn lại là một đường dẫn, như trong một cây thư mục.
:::

Và đây là tất cả những gì đi qua dây, trong @fig:dbs-question.

::: figure fig:dbs-question {fig=f5-12-question-and-answer width=1}
Một câu hỏi và một câu trả lời. Chương trình đi hỏi gửi một dòng cùng tên của mình. Câu trả lời có một dòng với ba chữ số, một dòng nói đây là loại văn bản nào, và chính văn bản ấy.
:::

Hai bên đều gửi chữ thường, đọc được. Bộ quy tắc cho việc này có tên là HTTP, và mỗi trang bạn mở trong trình duyệt cũng đến theo cách ấy. Có điều, thứ mà máy chủ tập dượt đưa ra không phải là một trang cho mắt nhìn. Nó có một danh sách những câu hỏi mà một *chương trình* được phép gửi.

::: definition def:dbs-api (Giao diện lập trình ứng dụng) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Giao diện lập trình ứng dụng**, viết tắt theo tiếng Anh là API, là danh sách những câu hỏi mà một chương trình có thể đặt cho một chương trình khác, cùng với hình thức của các câu trả lời.
:::

API của máy chủ tập dượt rất nhỏ: viết `/record/` và một cái tên, bạn nhận một bản ghi. Chỉ có thế. Bây giờ đến chương trình ở cửa sổ thứ hai.

```go file=examples/F5/cmd/12-first/main.go region=first
func main() {
    reply, err := http.Get("http://127.0.0.1:8012/record/water")
    if err != nil {
        fmt.Println("no answer:", err)
        return
    }
    answer, err := io.ReadAll(reply.Body)
    reply.Body.Close()
    fmt.Println(reply.Status, err)
    fmt.Println(string(answer))
}
```

Hãy đọc nó với ngón tay đặt trên @fig:dbs-question. `http.Get` gửi câu hỏi đi và đợi câu trả lời. Gói `net/http` có sẵn trong Go, và nó lo phần nói chuyện. Nếu ở đó không có máy chủ nào, bạn nhận một lỗi. `reply` có ba phần của câu trả lời. `io.ReadAll` đọc văn bản đến hết, và `Close` gác máy. Dòng có `reply.Status` in ra ba chữ số, và sau chúng là lỗi của việc đọc. Khi không có lỗi, chỗ ấy là `<nil>`.

```text
$ go run ./F5/cmd/12-first
200 OK <nil>
{"number": "7732-18-5", "name": "water",
 "formula": "H2O", "mass": 18.015, "unit": "g/mol",
 "source": "computed in Chapter 1",
 "date": "2026-12-24", "licence": "CC BY 4.0"}
```

*Làm hỏng nó.* Hãy dừng máy chủ rồi hỏi lại.

```text
no answer: Get "http://127.0.0.1:8012/record/water": dial tcp 127.0.0.1:8012: connect: connection refused
```

"Connection refused", kết nối bị từ chối, nghe có vẻ thô lỗ. Nó chỉ có nghĩa là không ai mở cánh cửa mang số này. Khi thấy nó, trước hết hãy xem máy chủ có đang chạy không.

## Ba chữ số {#sec:dbs-status}

Số 200 là phần có ích nhất của câu trả lời, và người mới học hay bỏ qua nó. Nó nói mọi việc ra sao. Chữ số đầu trong ba chữ số cho biết câu trả lời thuộc họ nào.

::: figure fig:dbs-status {fig=f5-12-status-three-digits width=1}
Năm câu trả lời mà bạn sẽ gặp, và một chương trình tốt làm gì với từng câu.
:::

Hãy nghĩ đến quầy thư viện. "Sách của bạn đây" là 200. "Cuốn ấy chuyển sang phòng 7 rồi, bạn sửa lại danh sách nhé" là 301. "Chúng tôi chưa bao giờ có cuốn này" là 404. "Xin mời từng người một!" là 429. "Thang máy hỏng rồi" là 500. Bạn sẽ không làm cùng một việc cả năm lần, và chương trình của bạn cũng không nên. Với 404, hỏi lại chẳng ích gì. Với 429, bạn đợi. Với 500, lỗi không phải ở bạn, và gõ cửa mạnh hơn cũng không giúp gì.

Số 429 trẻ nhất trong năm số. Nó có từ năm 2012, cho đúng việc này: một chương trình gửi quá nhiều câu hỏi trong thời gian ngắn [@rfc6585].

Hàm `meaning` biến các chữ số thành một câu. Cái hộp `got` giữ những phần của câu trả lời mà chúng ta cần: các chữ số, loại văn bản, và có khi là một địa chỉ mới hoặc một khoảng thời gian phải đợi.

```go file=examples/F5/ask/ask.go region=meaning
// meaning turns the three digits into a sentence, or into nil when all is well.
func meaning(address string, got reply) error {
    say := ""
    switch {
    case got.status == 200 && strings.HasPrefix(got.kind, "text/html"):
        say = "a page came, and we wanted data"
    case got.status == 200:
        return nil
    case got.status >= 300 && got.status < 400:
        say = "the record moved to " + got.moved + "; correct your list"
    case got.status == 404:
        say = "no such record; is the address right?"
    case got.status == 429 && got.wait == "":
        return tooFast
    case got.status == 429:
        say = "too fast; come back after " + got.wait
    case got.status >= 500:
        say = "the service has a fault of its own; try once more tomorrow"
    default:
        say = "the service says no; we do not ask again"
    }
    return fmt.Errorf("%s: %d: %s", address, got.status, say)
}
```

`switch` đi từ trên xuống và lấy dòng đầu tiên vừa khớp. Với 200, hàm cho `nil`, nghĩa là mọi việc đều ổn. Với 429, nó cho một lỗi riêng mang tên `tooFast`, vì ở mục sau sẽ có một hàm khác xử lí lỗi ấy. Tất cả những gì nó không biết đều kết thúc ở dòng cuối: *dịch vụ nói không; ta không hỏi lại nữa.* Một câu trả lời lạ được coi là "không", và không bao giờ là "có".

::: figure fig:dbs-check-status {fig=f5-12-check-status width=1}
Dùng cho câu 2 của phần tự kiểm tra bên dưới. Bốn câu trả lời đã về. Chương trình làm gì với từng câu?
:::

## Câu trả lời nằm trong các ô {#sec:dbs-json}

Văn bản của bản ghi có dấu ngoặc, dấu ngoặc kép và dấu hai chấm. Cách viết ấy có tên là JSON. Bên trái mỗi dấu hai chấm là một cái tên, bên phải là giá trị của nó. Chữ thì có dấu ngoặc kép, số thì không.

::: figure fig:dbs-json {fig=f5-12-answer-as-text width=1}
Một bản ghi viết bằng JSON, và ô trong chương trình mà mỗi dòng đi vào. Thứ tự các dòng không quan trọng. Các tên thì quan trọng.
:::

Bạn có thể cắt văn bản này bằng những công cụ của Chương 1. Nhưng đã có người làm sẵn, và làm tốt. Gói `encoding/json` nhận một văn bản và điền vào một `struct`, tức là một cái hộp có các ngăn mang tên, như ở Chương 2.

```go file=examples/F5/ask/record.go region=record
// Record is one record of the practice server.
type Record struct {
    Number, Name, Formula string
    Mass                  float64 // the molar mass
    Unit                  string
    Source, Date, Licence string
}

// Read turns the text of an answer into a record.
func Read(answer []byte) (Record, error) {
    var r Record
    err := json.Unmarshal(answer, &r)
    if err != nil {
        return r, fmt.Errorf("expected a record in JSON, and the answer begins with %q",
            first(answer))
    }
    return r, nil
}
```

`json.Unmarshal` đặt mỗi giá trị vào ngăn có cùng tên. Dấu `&` trước chữ `r` có nghĩa: hãy điền vào *chính* cái hộp này, chứ không phải vào một bản sao của nó. Nếu văn bản hoàn toàn không phải JSON thì có lỗi, và câu của chúng ta cho thấy văn bản bắt đầu ra sao. Những kí tự đầu tiên hầu như lần nào cũng nói cho bạn biết thứ gì đã đến thay vào đó.

::: example ex:dbs-empty-drawer (Cái ngăn vẫn trống)
Có người ở dịch vụ gặp một ngày xui xẻo và viết `"mas": 18.015` thay vì `"mass"`. Chương trình của bạn nhận được gì?

Không có lỗi nào. Gói ấy gặp một cái tên nó không biết, bỏ qua, và đi tiếp. Ngăn `Mass` chưa bao giờ có gì đặt vào, và trong Go, một ngăn trống dành cho số thì chứa 0. Vậy bây giờ chương trình của bạn tin rằng một mol nước có khối lượng 0 g.

Một số 0 có nghĩa "chẳng ai nói cho tôi biết" trông y như một số 0 có người đã đo. Vì vậy chương trình kiểm tra trước khi tin.
:::

Phép kiểm tra không cần nguồn thứ hai. Nó dùng những gì phải khớp với nhau ngay trong một bản ghi: phải có nguồn, đơn vị phải là đơn vị ta cần, chữ số cuối phải khớp, và khối lượng phải đúng bằng khối lượng mà công thức cho ra.

```go file=examples/F5/ask/record.go region=check
// Check looks at a record in three ways that need no second source.
func (r Record) Check() error {
    if r.Source == "" || r.Unit != "g/mol" {
        return fmt.Errorf("%s: source %q and unit %q; expected a source and g/mol",
            r.Name, r.Source, r.Unit)
    }
    err := CheckNumber(r.Number)
    if err != nil {
        return err
    }
    atoms, err := formula.Parse(r.Formula)
    if err != nil {
        return err
    }
    mass, err := formula.Mass(atoms)
    if err == nil && math.Abs(mass-r.Mass) > 0.01 {
        err = fmt.Errorf("%s: the record says %.3f g/mol, and the formula %s gives %.3f",
            r.Name, r.Mass, r.Formula, mass)
    }
    return err
}
```

Ở đây công sức của Chương 1 trở lại. `formula.Parse` và `formula.Mass` biết rằng $\ce{H2O}$ cho 18,015. Với bản ghi có cái ngăn trống, chương trình nói:

```text
water: the record says 0.000 g/mol, and the formula H2O gives 18.015
```

## Bên trong máy chủ {#sec:dbs-small-server}

Đứng ngoài, bạn không đoán được một máy chủ làm việc ra sao. Vào trong, nó chỉ là một `switch`. Đây là trái tim của máy chủ tập dượt. Một đường dẫn đi vào, ba chữ số và một văn bản đi ra.

::: figure fig:dbs-small-server {fig=f5-12-small-server width=1}
Máy chủ tập dượt làm gì với một đường dẫn. Hai câu trả lời tốt ngay, một câu đã dời chỗ, một câu đến muộn, một câu đến ở lần hỏi thứ ba, và những câu còn lại hỏng theo bốn cách khác nhau.
:::

```go file=examples/F5/ask/practice.go region=practice
// answer gives the three digits and the text for one path.
func (p *Practice) answer(path string) (int, string) {
    p.asked[path]++
    switch path {
    case "/robots.txt":
        return 200, rules
    case "/record/water", "/record/salt":
        return 200, records[path]
    case "/record/table-salt": // the address of last year
        return 301, "/record/salt"
    case "/record/caffeine": // an answer that takes its time
        time.Sleep(p.Slow)
        return 200, records[path]
    case "/record/sugar": // the first two questions come at a bad moment
        if p.asked[path] < 3 {
            return 429, "too fast"
        }
        return 200, records[path]
    case "/record/ice": // too fast, whatever you do
        return 429, "too fast"
    case "/record/aspirin": // a page, and no record
        return 200, apology
    case "/record/quartz":
        return 500, "something broke in here"
    }
    return 404, "no such record"
}
```

`p.asked` là một map đếm xem mỗi đường dẫn đã có người hỏi bao nhiêu lần. Các bản ghi là những văn bản có sẵn. Quanh trái tim này còn vài dòng ghi nhật kí và gửi câu trả lời đi. Chúng tôi không in chúng ở đây.

Bạn có thấy nó khó tính đến mức nào không? Caffeine mất ba giây. Đường thì nói "nhanh quá" hai lần, và đưa bản ghi ở câu hỏi thứ ba. Nước đá thì nói "nhanh quá" mãi mãi. Thạch anh thì hỏng. Còn aspirin tệ hơn cả, vì nó nói 200.

## Một trang, không phải bản ghi {#sec:dbs-page}

Hãy hỏi máy chủ tập dượt về aspirin và chỉ nhìn ba chữ số. Chúng nói rằng mọi việc đều ổn. Rồi hãy nhìn văn bản.

::: figure fig:dbs-apology {fig=f5-12-answer-that-is-a-page width=1}
Cả hai câu trả lời đều bắt đầu bằng 200. Câu bên trái là một bản ghi. Câu bên phải là một trang cho người đọc, trong đó có một lời xin lỗi.
:::

Ngoài đời chuyện này xảy ra luôn. Một dịch vụ đang ngủ, hoặc muốn bạn đăng nhập, hoặc đã dời đi. Nó gửi một trang thân thiện cho mắt người, và ba chữ số nói 200, vì *trang* ấy đã đến nơi không trục trặc gì. Chương trình nào tin vào các chữ số thì sẽ đặt lời xin lỗi vào bảng của mình.

Có hai cách để nhận ra. Dòng nói về loại văn bản ghi `text/html`, tức là một trang, mà ta thì muốn `application/json`. Hàm `meaning` xem chỗ đó. Và nếu dịch vụ nói sai cả loại văn bản, thì `Read` không làm ra bản ghi được, và nó cho bạn biết văn bản bắt đầu ra sao, bằng `<!doctype html>`.

::: check chk:ask-a-small-server
1. Máy chủ tập dượt lắng nghe ở `127.0.0.1`. Máy tính của người hàng xóm có hỏi nó được không?
2. Hãy nhìn @fig:dbs-check-status. Trong bốn câu trả lời, câu nào khiến chương trình phải đợi? Câu nào dẫn đến việc sửa danh sách của bạn?
3. Một bản ghi đến với `"unit": "kg/mol"` và `"mass": 0.018015`. Nó có sai không? `Check` làm gì?
4. Vì sao thấy 200 vẫn chưa đủ để giữ lại một câu trả lời?
:::
