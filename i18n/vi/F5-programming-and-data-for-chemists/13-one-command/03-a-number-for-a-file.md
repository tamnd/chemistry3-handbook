---
title: Một con số cho một tệp
source: content/F5-programming-and-data-for-chemists/13-one-command/03-a-number-for-a-file.md
source_hash: b509842c
translator: agent:vi-2026-12
reviewed_by: ""
---

Có người gửi cho bạn một tệp với 405 số đo. Bạn đã có sẵn một tệp như vậy. Cùng tên, cùng kích thước, ngày tháng gần giống nhau. Có phải chính nó không? Bạn có thể in cả hai ra rồi đặt thước dưới từng dòng. Với 405 dòng, uống trà xong là bạn làm xong. Với 136 megabyte của kho dữ liệu thì không bao giờ xong.

## Một kí tự đổi, tất cả đổi {#sec:onc-one-character}

Chương trình làm thế này. Nó đọc tệp từ kí tự đầu đến kí tự cuối. Cứ mỗi mẩu đọc thêm, nó lại khuấy mẩu ấy vào một cái nồi con chứa mấy con số, theo một công thức cố định gồm những phép cộng và những lần đổi chỗ. Hết tệp, nó ghi ra những gì có trong nồi. Công thức chúng ta dùng tên là SHA-256. Nó được công bố năm 2001, là một tiêu chuẩn của Hoa Kỳ [@wikipediasha2026], và luôn cho 64 kí tự, mỗi kí tự là một chữ số hoặc một chữ cái từ `a` đến `f`. Bản tiêu chuẩn nói rõ nó dùng để làm gì: để biết một mẩu tin đã bị thay đổi hay chưa [@fips180].

::: definition def:onc-checksum (Tổng kiểm tra) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Tổng kiểm tra** của một tệp là một dãy kí tự ngắn, tính từ mọi kí tự của tệp theo một quy tắc cố định. Cùng một tệp luôn cho cùng một tổng kiểm tra. Với một quy tắc tốt, trong thực tế hai tệp khác nhau không bao giờ có cùng một tổng.
:::

Hai tệp gần giống hệt nhau thì trông ra sao? Hãy lấy cái tệp nhỏ nhất mà một nhà hoá học viết được.

::: example ex:onc-one-character (Nước, một lỗi gõ, và một chỗ xuống dòng)
Văn bản thứ nhất là `H2O`. Văn bản thứ hai có chữ số 0 thay cho chữ O, cái lỗi bạn đã gặp ở Chương 1. Văn bản thứ ba lại là `H2O`, nhưng có người đã bấm phím xuống dòng sau nó.

```text
$ go run ./F5/cmd/13-sums
"H2O"   04efabdc792a2658f89e4046af87f4cefeb5b6657dba8fecbc1fdc9c88125efd
"H20"   fecf15500e395a983126227d1aec183a70a4fda9b3e3d2168b099902d4b56eb6
"H2O\n" a35f9603601b414e85e3eab9e75154f2a547dc17adc1bd0efe065287d437b652
```

Ba kí tự hay bốn, kết quả vẫn luôn là 64 kí tự. Dòng thứ hai có hơi giống dòng thứ nhất không, vì hai văn bản giống nhau mà? Hãy tìm thử. Chẳng có chút gì giống cả.
:::

::: figure fig:onc-one-character {fig=f5-13-one-character-all-signs width=1}
Hai văn bản mà con mắt mệt mỏi tưởng là một, và tổng kiểm tra của chúng. Những kí tự bằng nhau ở cùng một chỗ được đánh dấu.
:::

Bây giờ đến dự đoán của bạn ở đầu chương. Trong tệp số đo, dòng 179 ghi `403,48.0,0.2387`. Hãy đổi nó thành 0.2388. Một trong 6496 kí tự giờ đã khác. Hai tổng kiểm tra bắt đầu bằng 681c1c51 và 16d54e10, và 61 trong 64 kí tự khác nhau. Gần như tất cả.

Vì sao không phải cả 64? Vì ba kí tự tình cờ trùng nhau. Có 16 kí tự có thể có, nên cứ 16 lần thì một lần kí tự mới trùng với kí tự cũ. Trong 64 kí tự, khoảng 60 phải thay đổi. Chúng tôi đã thử 928 lần, mỗi lần đổi một kí tự khác nhau trong tệp này, rồi đếm: trung bình 60,0 kí tự. Cái nồi đã được khuấy kĩ đến mức một tệp bị sửa không còn gì chung với tệp cũ, ngoài may rủi.

::: figure fig:onc-change-a-letter {fig=f5-13-change-a-letter width=1 interactive=change-a-letter}
Một dòng số đo, một chữ số bị đổi, và 64 kí tự trước và sau. Trên trang web, bạn tự đổi các chữ số.
:::

Vì thế chương trình không nói hai tệp khác nhau *ở đâu*. Nó chỉ nói rằng chúng khác nhau. Muốn biết chỗ nào, bạn so sánh hai tệp từng dòng một, như `git diff` vẫn làm. Và bây giờ bạn cũng biết tên của các bước ở @sec:onc-beads là gì. Git tính một tổng kiểm tra trên cả thư mục, câu và ngày, bằng một quy tắc cũ hơn cho 40 kí tự, rồi in ra bảy kí tự đầu. Nếu ai đổi một chữ trong một bước cũ, tên của bước ấy và của mọi bước sau nó sẽ thay đổi.

## Nó nói được gì và không nói được gì {#sec:onc-can-say}

Hai câu là đủ, và hai câu ấy không chắc chắn như nhau.

- *Tổng kiểm tra khác nhau, vậy hai tệp khác nhau.* Điều này chắc chắn, vì quy tắc không có chút may rủi nào.
- *Tổng kiểm tra giống nhau, vậy hai tệp giống nhau.* Đây không phải một chứng minh. Số tệp có thể có nhiều hơn số tổng kiểm tra, nên ở đâu đó phải có hai tệp chung một tổng. Nhưng với 64 kí tự, bạn phải thử nhiều tệp đến mức chưa ai từng thấy chuyện đó tình cờ xảy ra. Nhiều bao nhiêu, bạn sẽ tính ở @exr:onc-too-short.

Và có một câu thứ ba mà người ta hay thêm vào, một câu sai: "Tổng kiểm tra đúng, vậy dữ liệu đúng." Tổng kiểm tra của một con số sai cũng tốt y như của một con số đúng. Nó nói rằng không có gì thay đổi kể từ khi có người tính ra nó, và chỉ thế thôi.

Trong Go, một dòng làm hết việc này, và nó đến từ gói `crypto/sha256`.

```go file=examples/F5/rebuild/sum.go region=sum
// Sum gives the checksum of a file as 64 signs.
func Sum(name string) (string, error) {
    body, err := os.ReadFile(name)
    if err != nil {
        return "", err
    }
    return fmt.Sprintf("%x", sha256.Sum256(body)), nil
}
```

`os.ReadFile` đưa cả tệp vào bộ nhớ. `Sum256` khuấy rồi trả lại 32 con số từ 0 đến 255. Khuôn `%x` viết mỗi số bằng hai kí tự, và thế là chúng ta có 64. Không có Go trong tay? Máy tính của bạn đã có sẵn một lệnh cho việc này: `shasum -a 256` trên máy Mac, `sha256sum` trên Linux, và `certutil -hashfile` với chữ `SHA256` ở cuối trên Windows. Tất cả phải in ra cùng những kí tự ấy. Một quy tắc cố định là để cho như thế.

## Một danh sách bên cạnh dữ liệu {#sec:onc-list}

Vậy mỗi thư mục dữ liệu có thêm một tệp nữa. Trong đó mỗi tệp có một dòng, ghi tổng kiểm tra và tên của tệp.

::: figure fig:onc-list {fig=f5-13-list-of-checksums width=1}
Danh sách những gì chương trình của chúng ta làm ra, với tám kí tự đầu trong 64. Nếu một tệp thay đổi, dòng của nó không còn khớp nữa.
:::

Chương trình của chúng ta xem một danh sách như thế hai lần. Trước khi bắt đầu, nó hỏi các số đo có đúng là những số đo chúng ta đã có không. Cuối cùng, nó hỏi các kết quả của chính nó có đúng là những kết quả in trong sách này không. Cả hai câu hỏi đều đến cùng một hàm.

```go file=examples/F5/rebuild/sum.go region=compare
// Compare looks whether these files of a folder have the checksums of a list.
func Compare(folder, list string, names ...string) error {
    lines, err := os.ReadFile(list)
    if err != nil {
        return err
    }
    for _, name := range names {
        sum, err := Sum(folder + "/" + name)
        if err != nil {
            return err
        }
        if !strings.Contains(string(lines), sum+"  "+name+"\n") {
            return fmt.Errorf("%s/%s: its checksum begins with %s, and this is not in %s; "+
                "is it another version?", folder, name, sum[:8], list)
        }
    }
    return nil
}
```

Ba dấu chấm nghĩa là bạn muốn đưa bao nhiêu tên cũng được. Với mỗi tên, hàm tính tổng kiểm tra rồi tìm dòng ấy trong danh sách. Thông báo nói đã đọc được gì, ở đâu, và đáng lẽ phải có gì, như trong @alg:hlo-error. Lời phỏng đoán ở cuối ("is it another version?", có phải phiên bản khác không) là một câu hỏi.

Hãy chép các số đo ra một bản sao, đổi một chữ số ấy trong lần đo 403, rồi khởi động chương trình với bản sao của bạn.

```text
$ go run ./F5/cmd/13-rebuild -data bad
bad/extract/readings.csv: its checksum begins with 16d54e10, and this is not in bad/SHA256SUMS; is it another version?
```

Nó dừng lại trước khi vẽ dù chỉ một điểm. Không có danh sách thì nó đã chạy đến cuối. Các hằng số sẽ vẫn như cũ ở mọi chữ số được in, vì một số đo trong 405 dời chúng đi ít hơn thế. Sẽ không ai nhận ra, và bài báo sẽ được làm từ những dữ liệu mà chưa ai từng đo.

## Còn gì khác phải giữ nguyên {#sec:onc-fixed}

Dữ liệu giờ đã cố định. Nhưng ngày mai cùng những dữ liệu ấy vẫn có thể cho một kết quả khác. @fig:onc-fixed có sáu thứ bạn phải giữ.

::: figure fig:onc-fixed {fig=f5-13-what-must-be-fixed width=1}
Sáu thứ quyết định một con số được in ra. Nếu cả sáu đều như cũ thì tệp cũng như cũ, từng chữ một.
:::

1. *Dữ liệu.* Tổng kiểm tra trông coi chúng.
2. *Chương trình.* Lịch sử ở @sec:onc-beads biết đó là bước nào.
3. *Các phiên bản.* Chương trình của bạn gọi những chương trình khác, và chúng cũng thay đổi. Trong thư mục của chúng ta, tệp `go.mod` nói chương trình được viết cho phiên bản nào của Go, và chúng ta không dùng gì ngoài những thứ đi kèm Go. Nếu bạn dùng mười gói của người khác, hãy ghi ra mười phiên bản.
4. *Hạt giống.* Không có hạt giống cố định thì 300 cái túi lần nào cũng là 300 cái túi khác (@sec:cur-a-die). Khi ấy, đến cả một chương trình hoàn hảo cũng cho một số ± khác.
5. *Thứ tự.* Bạn đã biết chuyện những tệp đến theo một thứ tự khác trên một máy tính khác (@sec:tst-files). Hãy sắp xếp chúng. Và đừng bao giờ để một kết quả phụ thuộc vào thứ tự của một map.
6. *Các chữ số.* Điều này cần một ví dụ.

::: example ex:onc-digits (Một tổng theo hai thứ tự)
Một phân tử glucose có 6 C, 12 H và 6 O. Một chương trình cộng hết carbon trước, rồi hết hydrogen, rồi hết oxygen. Một chương trình khác đi dọc theo phân tử và cộng C, H, H, O, sáu lần. Trên giấy, cả hai được 180,156. Hai chương trình in ra:

```text
180.15599999999992   180.156
```

Chúng lệch nhau 8 đơn vị ở chữ số thứ mười bốn sau dấu phẩy. Phép cộng nào cũng bị làm tròn một chút (@def:tst-rounding-error), và theo thứ tự khác thì những mất mát nhỏ ấy cũng khác. Về mặt hoá học thì chẳng đáng gì. Đối với tổng kiểm tra, đó là một tệp khác: một tệp bắt đầu bằng 601cdc5e, tệp kia bằng 88be75c8.

Bây giờ hãy in cả hai với ba chữ số sau dấu phẩy. Cả hai đều ghi 180.156, và cả hai có tổng kiểm tra 88be75c8.
:::

::: figure fig:onc-digits {fig=f5-13-last-digit-differs width=1}
Cùng một tổng theo hai thứ tự. Bảng ghi mọi chữ số thì mỗi máy tính cho một tệp khác. Bảng ghi những chữ số có nghĩa thì ở đâu cũng là cùng một tệp.
:::

Bạn không cần đến chương trình thứ hai mới gặp chuyện này. Hai máy tính có thể lệch nhau ở chữ số cuối với cùng một chương trình, vì có bộ xử lí làm một phép nhân và một phép cộng trong một bước rồi chỉ làm tròn một lần. Quy định của Go cho phép điều đó [@gospec2026]. Vậy hãy in những chữ số có nghĩa, và không in thêm. Bạn đã biết quy tắc này từ F1, ở đó nó là chuyện trung thực (@def:rep-significant-digits). Ở đây nó làm thêm một việc: cái bảng trung thực chính là cái bảng không đổi.

Thế đã an toàn chưa? Gần như thế. Nếu một giá trị nằm đúng ở ranh giới giữa hai chữ số cuối, một chênh lệch nhỏ nhất vẫn có thể biến 0,25 thành 0,2 trên máy này và thành 0,3 trên máy kia. Chúng tôi đã tìm chuyện đó trong năm tệp của chính mình, và @sec:onc-other-machine kể đã tìm ra sao.

::: figure fig:onc-check-same-file {fig=f5-13-check-same-file width=1}
Dùng cho phần tự kiểm tra: bốn cặp tệp với những kí tự đầu của tổng kiểm tra. Chúng do chúng tôi bịa ra.
:::

::: check chk:a-number-for-a-file
1. Hãy nhìn @fig:onc-check-same-file. Cặp nào có hai tệp giống nhau, cặp nào khác nhau, và cặp nào thì bạn không nói được?
2. Một cái bảng được mở trong chương trình bảng tính rồi lưu lại mà không thay đổi gì. Tổng kiểm tra lại khác. Hãy nêu hai lí do.
3. Có người nói: "Tôi gửi tệp và tổng kiểm tra của nó trong cùng một bức thư, nên không ai sửa được nó trên đường đi." Câu này sai ở đâu?
4. Vì sao chương trình của chúng ta so sánh các số đo *trước khi* bắt đầu, chứ không chỉ so sánh kết quả ở cuối?
:::

Bạn gọi tên được một tệp, một thư mục và một ngày. Mọi thứ giữ cố định được thì đã cố định. Vậy mảnh cuối cùng rất ngắn: một dòng mà bạn gõ.
