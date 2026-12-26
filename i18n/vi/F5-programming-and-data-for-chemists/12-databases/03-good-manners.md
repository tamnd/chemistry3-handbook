---
title: Phép lịch sự
source: content/F5-programming-and-data-for-chemists/12-databases/03-good-manners.md
source_hash: 4b69de9b
translator: agent:vi-2026-12
reviewed_by: ""
---

Một dịch vụ miễn phí giống như cây ăn quả bên lối đi chung. Ai cũng được hái một quả táo. Nếu có người lái xe tải đến và rung cây suốt đêm, sáng ra ở đó sẽ có một hàng rào. Và hàng rào ấy chắn luôn cả những người khác.

Một chương trình là một chiếc xe tải mà không hề có ý ấy. Nó không mệt, không ngoái nhìn, và không nhận ra rằng ở đầu bên kia có người đang thở dài. Vì vậy phải viết phép lịch sự vào trong nó.

## Ba mươi sáu nghìn câu hỏi {#sec:dbs-loop}

::: example ex:dbs-loop (Bữa trưa của chương trình)
Một chương trình hỏi một bản ghi trong một vòng lặp không bao giờ dừng. Mỗi câu trả lời mất 0,1 s. Trong một giờ có bao nhiêu câu hỏi đi ra?

*Trong một giây* có $1 / 0{,}1 = 10$ câu hỏi.

*Trong một giờ* có $10 \times 3600 = 36\,000$ câu. Tất cả đều hỏi cùng một điều, và sau câu đầu tiên thì đã biết câu trả lời.

*Có khoảng nghỉ.* Nếu chương trình đợi một giây sau mỗi câu trả lời, một câu hỏi mất $0{,}1 + 1 = 1{,}1$ s. Trong một giờ nó gửi $3600 / 1{,}1 = 3273$ câu.

*Có kho.* Nếu chương trình cất mỗi câu trả lời vào một tệp và tìm ở đó trước, nó gửi một câu hỏi. Ngày mai nó không gửi câu nào.
:::

::: figure fig:dbs-loop {fig=f5-12-ask-in-a-loop width=1}
Số câu hỏi trong một giờ của bốn chương trình, cả bốn đều cần cùng 50 bản ghi, hết lần này đến lần khác. Trên thang bên cạnh, mỗi nấc gấp mười nấc trước. Tính với 0,1 s cho mỗi câu trả lời.
:::

Trước bữa trưa bạn đã đoán bao nhiêu? Hầu hết chúng ta đoán quá thấp. Một người ngồi bấm chuột gửi chừng mười câu hỏi mỗi phút. Một dòng bị quên gửi sáu trăm câu.

Lỗi trong chương trình là một lỗi nhỏ. Nhưng hãy nhìn lại bức hình. Khoảng nghỉ làm cho hậu quả nhỏ đi mười lần. Kho làm cho nó biến mất. Vì vậy cả hai phải có mặt trong chương trình *trước khi* bạn biết chương trình có lỗi hay không.

Vì sao khoảng nghỉ giúp cho những người khác? @fig:dbs-queue có mười chương trình và một dịch vụ trả lời được hai câu hỏi mỗi giây. Mỗi chương trình gửi câu tiếp theo sau một thời gian cố định, dù câu trả lời đã về hay chưa. Với thời gian 5 s, mười chương trình gửi hai câu mỗi giây, và dịch vụ vừa vặn theo kịp. Với 2 s, chúng gửi năm câu, và ba trong năm câu phải đợi. Sau một phút, trong hàng đợi có 180 câu hỏi, và ai cũng phải đợi một phút rưỡi để được một quả táo.

::: figure fig:dbs-queue {fig=f5-12-queue-at-the-door width=1 interactive=queue-at-the-door}
Bạn chọn thời gian giữa hai câu hỏi của mỗi chương trình, và thấy hàng đợi trước cửa của dịch vụ. Tính cho mười chương trình và hai câu trả lời mỗi giây.
:::

Trong bức hình này có một cái mép sắc. Ở 5 s không có hàng đợi. Ở 4 s nó dài ra mãi mãi. Không dịch vụ nào gặp rắc rối một cách từ từ. Nó chạy tốt, vẫn chạy tốt, rồi thì không. Người gửi vài câu hỏi cuối cùng không thể thấy rằng đó chính là vài câu cuối cùng. Vì vậy không ai nên đi sát mép.

## Đọc quy định dán trên cửa {#sec:dbs-rules}

Nhiều nơi có một trang quy định dành cho các chương trình. Địa chỉ của nó ở đâu cũng giống nhau: tên của nơi ấy, rồi đến `/robots.txt`. Nó là một văn bản thường, và bạn cũng đọc được bằng trình duyệt. Cách viết trang này chỉ là một lệ quen suốt 28 năm, rồi năm 2022 mới có người ghi lại thành tiêu chuẩn [@rfc9309].

::: figure fig:dbs-rules {fig=f5-12-page-of-rules width=1}
Trang quy định của máy chủ tập dượt. Nhóm thứ nhất dành cho mọi chương trình. Nhóm thứ hai dành cho một chương trình có tên, và nó đóng cả nơi này với chương trình ấy.
:::

Trang ấy chia thành các nhóm. Một nhóm bắt đầu bằng một cái tên, và dấu sao nghĩa là tất cả mọi người. Nếu trang có một nhóm mang chính tên bạn thì chỉ nhóm ấy có hiệu lực với bạn, nhóm dấu sao thì không. Dưới cái tên là những đường dẫn đã đóng. `Disallow: /drafts/` đóng mọi thứ bắt đầu bằng `/drafts/`. Nếu một đường dẫn khớp với hai dòng thì dòng dài hơn thắng: `/drafts/old/` lại mở. Dòng nói về khoảng nghỉ, `Crawl-delay`, không có trong tiêu chuẩn. Có nơi vẫn viết nó, và chúng ta làm theo.

Chỉ cần một hàm ngắn để đọc trang này. Có hai hàm phụ không in ở đây. `cutRule` cắt một dòng ở dấu hai chấm, còn `group` nói nhóm nào dành cho chúng ta: tên của chính ta nếu trang có tên ấy, nếu không thì dấu sao.

```go file=examples/F5/ask/rules.go region=closed
// Closed says whether a page of rules closes a path for the program with this name.
// Of all beginnings that fit the path, the longest one counts.
func Closed(rules, name, path string) bool {
    whose := group(rules, name)
    forUs, names, closed, longest := false, false, false, 0
    for _, line := range strings.Split(rules, "\n") {
        word, rest := cutRule(line)
        switch word {
        case "user-agent":
            forUs = names && forUs // a new group begins after other lines
            forUs = forUs || strings.EqualFold(rest, whose)
        case "allow", "disallow":
            if forUs && strings.HasPrefix(path, rest) && len(rest) > longest {
                closed, longest = word == "disallow", len(rest)
            }
        }
        if word != "" {
            names = word == "user-agent"
        }
    }
    return closed
}
```

Hãy đi theo nó với đường dẫn `/drafts/water` và cái tên `ask-lab/1.0`. Trang không có nhóm nào mang tên chúng ta, nên `whose` là dấu sao. Nhóm thứ nhất có dấu sao, nên `forUs` thành đúng. Đường dẫn bắt đầu bằng `/drafts/`, nên `closed` thành đúng và `longest` thành 8. Đường dẫn không bắt đầu bằng `/drafts/old/`, nên không có gì thay đổi. Nhóm thứ hai mang một cái tên khác, và `forUs` lại thành sai. Câu trả lời là: đóng.

Những quy định này không phải ổ khoá. Chương trình nào không đọc chúng thì vẫn lấy được trang. Chúng là một lời đề nghị, như tấm biển "xin đừng giẫm lên cỏ" là một lời đề nghị. Chúng ta làm theo, và ngoài phép lịch sự còn một lí do thứ hai. Ai đóng một đường dẫn thì thường biết điều mà bạn không biết: đằng sau nó là các bản nháp, hoặc nửa triệu trang giống hệt nhau, hoặc một cái máy dễ bị quá tải.

Nếu không có trang quy định thì sao? Khi ấy nơi đó không đòi hỏi gì riêng, và bạn vẫn hỏi thong thả. Còn nếu không đọc được trang ấy vì dịch vụ đang hỏng? Khi ấy ta không hỏi gì cả. Ta không thể biết trang ấy sẽ nói gì.

## Tìm trong nhà trước {#sec:dbs-store}

Đây là hàm làm tất cả theo đúng thứ tự. @fig:dbs-store vẽ nó thành một con đường có ba cánh cửa.

::: figure fig:dbs-store {fig=f5-12-store-of-answers width=1}
Trước hết tìm trong kho. Nếu câu trả lời có ở đó, không câu hỏi nào đi ra. Nếu không có, hãy xem quy định, hỏi một lần, và đặt câu trả lời vào kho. Lời từ chối thì không đặt vào đó.
:::

```go file=examples/F5/ask/ask.go region=get
// Get gives the answer for one address, from the store or from the service.
func (a *Asker) Get(address string) ([]byte, error) {
    kept := filepath.Join(a.Store, url.QueryEscape(address))
    answer, err := os.ReadFile(kept)
    if err == nil {
        return answer, nil // we asked this before
    }
    err = a.mayAsk(address)
    if err != nil {
        return nil, err
    }
    answer, err = a.patient(address)
    if err != nil {
        return nil, err // a refusal is never kept
    }
    return answer, os.WriteFile(kept, answer, 0o644)
}
```

Kho là một thư mục. Mỗi câu trả lời là một tệp, và tên tệp làm ra từ địa chỉ. `os.ReadFile` thử đọc tệp ấy. Nếu đọc được, chúng ta xong việc, và đây là chỗ duy nhất trong sách mà *không có* lỗi lại nghĩa là "đi về nhà". Nếu không đọc được, chúng ta xem quy định, đi hỏi, rồi ghi câu trả lời lại.

Hãy nhìn dòng có lời ghi *a refusal is never kept*, lời từ chối thì không bao giờ giữ. Quên nó, kho của bạn sẽ đầy những lời xin lỗi. Ngày mai chương trình tìm thấy một lời xin lỗi trong nhà, tin rằng đó là bản ghi, và không bao giờ hỏi lại nữa.

Còn đây là chính việc đặt câu hỏi.

```go file=examples/F5/ask/ask.go region=once
// once waits for the pause to be over, sends one question and reads the answer.
func (a *Asker) once(address string) (reply, error) {
    question, err := http.NewRequest("GET", address, nil)
    if err != nil {
        return reply{}, err
    }
    question.Header.Set("User-Agent", a.Name)
    a.sleep(a.Pause - time.Since(a.last))
    a.Asked++
    back, err := a.client.Do(question)
    a.last = time.Now()
    if err != nil {
        return reply{}, fmt.Errorf("%s: no answer: %w", address, err)
    }
    text, err := io.ReadAll(back.Body)
    back.Body.Close()
    return reply{back.StatusCode, back.Header.Get("Content-Type"), text,
        back.Header.Get("Location"), back.Header.Get("Retry-After")}, err
}
```

`a.sleep` thì đợi. Trong một lượt chạy thật, nó là `time.Sleep`. Trong một bài kiểm thử, nó là một hàm không đợi gì cả mà chỉ ghi lại đáng lẽ phải đợi bao lâu, nên bài kiểm thử không tốn thời gian. Nếu câu trả lời trước đã về cách đây một giây hoặc lâu hơn, thời gian phải đợi bằng 0 hoặc nhỏ hơn 0, và Go không đợi chút nào.

Và ở đó có dòng với `User-Agent`. Đấy là cái tên mà chương trình dùng để chào.

## Nói bạn là ai, và đừng nói thêm {#sec:dbs-name}

Một dịch vụ ghi nhật kí. Nếu một chương trình vô ý gây hại, những người ở đó muốn biết đó là chương trình nào. Vì vậy hãy cho chương trình của bạn một cái tên thật thà kèm phiên bản, chẳng hạn `ask-lab/1.0`. Đừng để nó nói rằng nó là một trình duyệt.

::: figure fig:dbs-tell {fig=f5-12-what-you-tell-them width=1}
Hai câu hỏi cho cùng một bản ghi. Câu trên nói chương trình nào đang hỏi. Câu dưới nói cho người lạ biết bạn là ai, sống ở đâu và vì sao muốn biết. Người và nơi chốn đều do chúng tôi bịa ra.
:::

Nhưng đừng nói nhiều hơn thế. Mọi thứ trong một địa chỉ đều nằm lại trong nhật kí của bên kia, và thường nằm lại cả trong nhật kí của vài máy tính dọc đường. Vì vậy không ghi vào đó tên người, tên phố, tên trường, và cũng không ghi lí do vì sao bạn hỏi. Có nơi đề nghị cho một địa chỉ thư điện tử. Khi ấy một người lớn quyết định có đưa ra một địa chỉ chung hay không, một địa chỉ không thuộc về riêng ai.

Mật khẩu hay khoá truy cập thì không bao giờ nằm trong chương trình. Người ta chép chương trình, đưa cho bạn bè xem, đặt nó lên mạng, và cái khoá đi theo luôn. Các chương trình của sách này chỉ hỏi những nơi không đòi khoá nào.

## Nhanh quá {#sec:dbs-too-fast}

Nếu vẫn có một câu 429 thì sao? Bạn đã quá nhanh, hoặc một nghìn người khác đã quá nhanh. Khi ấy bạn đợi. Bao lâu? Nếu gõ cửa lại ngay, bạn làm hàng đợi dài thêm. Nếu đợi một giờ, bạn mất một giờ. Một thói quen tốt nằm ở giữa: đợi một giây, rồi hai, rồi bốn, rồi tám. Nếu rắc rối chỉ ngắn thôi, bạn mất ít thời gian. Nếu nó dài, bạn hỏi mỗi lúc một thưa hơn.

::: figure fig:dbs-wait {fig=f5-12-wait-twice-as-long width=1}
Năm câu hỏi, và bốn khoảng đợi mỗi lúc một dài hơn. Sau lần "nhanh quá" thứ năm, chương trình dừng lại và nói ra điều đó.
:::

```go file=examples/F5/ask/ask.go region=patient
// patient asks, and after "too fast" it waits 1, 2, 4 and 8 seconds. Then it stops.
func (a *Asker) patient(address string) ([]byte, error) {
    wait := time.Second
    for {
        got, err := a.once(address)
        if err != nil {
            return nil, err
        }
        err = meaning(address, got)
        if err != tooFast {
            return got.text, err
        }
        if wait > 8*time.Second {
            return nil, fmt.Errorf("%s: five times \"too fast\"; we stop here", address)
        }
        a.tell(fmt.Sprintf("%s: too fast, we wait %v", address, wait))
        a.sleep(wait)
        wait = 2 * wait
    }
}
```

::: example ex:dbs-too-fast (Năm lần không)
Máy chủ tập dượt nói "nhanh quá" với mọi câu hỏi về nước đá. Chương trình của chúng ta gửi bao nhiêu câu hỏi, và nó đợi bao lâu?

Nó hỏi một lần và nhận 429. Nó đợi 1 s rồi hỏi, 2 s rồi hỏi, 4 s rồi hỏi, 8 s rồi hỏi. Vậy là 5 câu hỏi. Các khoảng đợi cộng lại là $1 + 2 + 4 + 8 = 15$ s. Khi ấy `wait` bằng 16 s, lớn hơn 8, và nó dừng:

```text
... http://127.0.0.1:8012/record/ice: too fast, we wait 1s
... http://127.0.0.1:8012/record/ice: too fast, we wait 2s
... http://127.0.0.1:8012/record/ice: too fast, we wait 4s
... http://127.0.0.1:8012/record/ice: too fast, we wait 8s
http://127.0.0.1:8012/record/ice: five times "too fast"; we stop here
```

Nó không đi tiếp với một địa chỉ khác hay dưới một cái tên khác. "Nhanh quá" năm lần liền là một lời từ chối.
:::

Có những dịch vụ nói bạn nên đợi bao lâu, trong một dòng mang tên `Retry-After`. Khi ấy chương trình của chúng ta dừng ngay và cho bạn biết thời gian, vì chuyện một giờ nữa hay ngày mai làm gì thì phải do người quyết định.

::: algorithm alg:dbs-ask (Hỏi một nơi lạ)
1. Tìm trong kho. Nếu câu trả lời có ở đó thì dừng: bạn đã có nó.
2. Đọc trang quy định của nơi ấy, một lần. Nếu nó đóng địa chỉ này, hoặc nếu không đọc được nó, hãy dừng.
3. Nói tên của chương trình. Hỏi một thứ. Đợi câu trả lời.
4. Đợi hết khoảng nghỉ rồi mới hỏi câu tiếp theo.
5. Nếu câu trả lời là "nhanh quá", hãy đợi 1, 2, 4 và 8 giây. Rồi dừng.
6. Nếu câu trả lời là một lời từ chối nào khác, hãy dừng và nói ra. Đừng bao giờ tìm đường vòng.
7. Kiểm tra những gì đã về. Chỉ câu trả lời tốt mới vào kho.
:::

::: figure fig:dbs-check-manners {fig=f5-12-check-manners width=1}
Dùng cho câu 1 của phần tự kiểm tra bên dưới. Bốn chương trình đứng trước cửa nhà bạn. Mỗi chương trình có một tấm thẻ nói nó làm việc ra sao.
:::

::: check chk:good-manners
1. Bạn có một dịch vụ nhỏ, miễn phí. Hãy nhìn bốn tấm thẻ trong @fig:dbs-check-manners. Bạn cho chương trình nào vào, và bạn nói gì với các chương trình còn lại?
2. Một danh sách có 200 bản ghi. Mỗi câu trả lời mất 0,2 s, và bạn đợi 2 s giữa hai câu hỏi. Ngày đầu chương trình chạy bao lâu, và ngày thứ hai bao lâu, khi nó đã có kho?
3. Trang quy định viết `Disallow: /` dưới một dấu sao. Chương trình của bạn có được hỏi một bản ghi duy nhất không?
4. Vì sao chương trình không được đặt một câu 404 vào kho như thể đó là một bản ghi?
:::
