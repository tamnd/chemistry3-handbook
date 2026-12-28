---
title: Giờ đầu tiên của bạn
source: content/F5-programming-and-data-for-chemists/00-front/03-f5-first-hour.md
source_hash: fa3ca0eb
translator: agent:vi-2026-12
reviewed_by: ""
---

Hết giờ này, trên màn hình của bạn có một dòng chữ do chính bạn làm ra. Từ bây giờ đến lúc ấy có nhiều bước nhỏ, và phần lớn các bước không dính dáng gì đến chương trình. Hãy làm chậm rãi. Nếu bạn có một người bạn từng làm việc này rồi thì đây là lúc nên rủ người ấy ngồi cùng. Máy tính không phải của bạn? Vậy hãy hỏi chủ máy trước.

## Một thứ phải cài {#sec:f5-install}

Bạn cần bộ công cụ của Go, và không cần gì khác. Bộ ấy miễn phí. Hãy tự tay gõ địa chỉ `go.dev/dl` vào trình duyệt, và đừng bấm theo một quảng cáo mời bạn cùng thứ ấy. Lấy tệp đầu tiên trên trang đó dành cho loại máy của bạn. Vào tháng 12 năm 2026, phiên bản mới nhất là 1.27.5, còn các chương trình của cuốn sách này đã chạy với 1.26.5. Phiên bản nào từ 1.26 trở đi chắc cũng dùng được.

| Máy tính của bạn | Tệp | Trang của Go bảo làm gì |
| :------------ | :--------------- | :------------------------------------------ |
| Windows 10 trở lên | tên kết thúc bằng `.msi` | mở tệp và làm theo các câu hỏi; rồi đóng mọi cửa sổ gõ lệnh và mở một cửa sổ mới |
| Mac, macOS 13 trở lên | tên kết thúc bằng `.pkg` | mở tệp và làm theo các câu hỏi; rồi mở một cửa sổ gõ lệnh mới |
| Linux | tên kết thúc bằng `.tar.gz` | làm theo ba dòng trên trang `go.dev/doc/install`; nhìn kĩ hai lần dòng xoá bản Go cũ, vì nó xoá mà không hỏi lại; dòng có `PATH` có khi chỉ có tác dụng sau khi bạn đăng nhập lại |

Các bước này lấy từ trang của dự án Go [@goinstall2026]. Máy Mac có một trong hai loại bộ xử lí, và trang ấy có tệp riêng cho từng loại. Mục "About This Mac" (Giới thiệu về máy Mac này) trong menu có hình quả táo cho biết máy của bạn thuộc loại nào.

## Một cửa sổ đang chờ một câu {#sec:f5-window}

Bây giờ bạn cần một cửa sổ để gõ lệnh. Trên Windows, mở menu Start, gõ `cmd` rồi nhấn Enter. Trên Mac, bấm vào hình kính lúp ở thanh trên cùng, gõ `Terminal` rồi bấm vào kết quả tìm được [@appleterminal2026]. Trên Linux, cửa sổ ấy cũng tên là terminal.

Cửa sổ hiện một đoạn chữ ngắn và một dấu nhấp nháy. Nó đang chờ. Hãy gõ dòng này, rồi nhấn Enter:

```text
$ go version
```

Dấu `$` thì không gõ. Trong sách này, nó có nghĩa là "gõ ở đây". Nếu câu trả lời bắt đầu bằng `go version go1.`, phần khó chịu nhất của giờ này đã qua. Nếu cửa sổ nói nó không biết từ `go`, hãy đóng nó, mở một cửa sổ mới và thử lại. Cách này thường có ích, vì cửa sổ chỉ biết đến chương trình mới vào lúc nó mở ra. Nếu vẫn không được, hãy cài Go lần nữa, và lần này đọc từng câu hỏi.

Để khỏi lạc đường, bạn cần bốn lệnh. Thư mục trên màn hình và thư mục trong cửa sổ này là một.

| Bạn muốn | Windows | Mac và Linux |
| :------------------------- | :-------------- | :-------------- |
| xem mình đang ở đâu | `cd` | `pwd` |
| xem ở đây có gì | `dir` | `ls` |
| tạo một thư mục mới | `mkdir water` | `mkdir water` |
| đi vào đó, rồi đi ra | `cd water`, `cd ..` | `cd water`, `cd ..` |

## Chín dòng, do tay bạn gõ {#sec:f5-eight-lines}

Tạo một thư mục và đi vào đó. Rồi báo cho Go biết rằng một chương trình sẽ sống ở đây:

```text
$ mkdir water
$ cd water
$ go mod init water
go: creating new go.mod: module water
```

Mở một chương trình viết chữ trơn. Trình soạn thảo đơn giản có sẵn trong máy là đủ tốt, còn một chương trình để viết thư, có phông chữ và lề trang, thì không. Trên Mac, trình soạn thảo đơn giản là TextEdit, và lúc mở ra nó để sẵn kiểu chữ dành cho thư. Vì thế trước khi gõ, hãy chọn "Make Plain Text" (Tạo văn bản thuần) trong menu "Format" (Định dạng) của nó [@appletextedit2026]. Rồi nhìn dấu ngoặc kép đầu tiên của bạn. Nếu dấu ấy cong, Go sẽ không nhận (thông báo 7 ở bên dưới). Hãy gõ:

```go file=examples/F5/cmd/00-water/main.go region=whole
package main

import "fmt"

func main() {
    name := "H2O"
    mass := 2*1.008 + 15.999
    fmt.Println(name, mass, "g/mol")
}
```

Lưu lại trong thư mục `water` với tên `main.go`. Rồi xem bằng `dir` hoặc `ls`. Ở đó tên tệp có phải là `main.go.txt` không? Nếu phải, trình soạn thảo đã thêm một cái đuôi mà bạn không hề nhờ, và bạn sửa lại tên cho đúng.

Chương trình sẽ nói gì? Hãy viết ra trước. Rồi gõ:

```text
$ go run .
H2O 18.015 g/mol
```

Dấu chấm có nghĩa là "chương trình trong thư mục này". Lần chạy đầu có thể lâu một chút, vì Go phải dựng những phần nó cần trước đã. Các lần sau thì nhanh.

Đó là một chương trình. Bạn đã viết ra nó, và một cái máy đã làm điều bạn viết. Hãy ngắm nó một lát. Rồi làm hỏng nó.

## Tám thông báo mà bạn sẽ gặp {#sec:f5-eight-messages}

Hãy làm hỏng chương trình của bạn tám lần, mỗi lần một chỗ, và sửa lại sau mỗi lần. Trước mỗi lần chạy, hãy nói to xem thông báo sẽ là gì. @fig:f5-eight-messages có các chỗ hỏng và các thông báo. Bốn trong số đó cần một thứ mà chín dòng của bạn chưa có. Đây là những gì bạn gõ cho chúng:

| Thông báo | Gõ |
| :------ | :------------------------------------------------ |
| 2 | một dòng mới ở trên dòng có `mass`: `carbon := 12.011` |
| 3 | một dòng mới ở dưới `import "fmt"`: `import "math"` |
| 5 | hai dòng mới ở trên dòng có `mass`: `atoms := 2` và `hydrogen := 1.008`; rồi đổi dòng có `mass` thành `mass := atoms*hydrogen + 15.999` |
| 6 | một dòng mới ở dưới dòng có `name`: `name := "water"` |

Với thông báo 4, hãy bỏ dấu ngoặc tròn ở cuối dòng có `Println`, đừng bỏ dấu ở dòng cuối cùng. Với thông báo 8, gõ `cd ..` trước khi chạy. Hãy đọc cả phần đầu của thông báo. Phần ấy cho biết tệp, dòng, và chỗ trong dòng: `./main.go:8:23` là dòng 8, kí tự thứ 23. Hãy nhìn chỗ ấy trước, rồi nhìn lên một dòng, vì thiếu một dấu ngoặc thì thường đến dòng sau máy mới nhận ra.

::: figure fig:f5-eight-messages {fig=f5-00-eight-messages width=1}
Tám thông báo của Go 1.26.5, mỗi thông báo lấy từ một chương trình nhỏ mà chúng tôi đã làm hỏng theo cách này, bỏ phần chỉ chỗ ở đầu. Nghĩa của thông báo thì viết bằng lời của người, không phải lời của máy.
:::

Có khi năm thông báo ra cùng một lúc. Hãy lấy thông báo đầu tiên, sửa chỗ ấy rồi chạy lại. Bốn cái kia có thể biến mất, vì chúng cùng do một lần trượt tay mà ra.

Còn nếu bạn chưa từng thấy thông báo ấy? Vậy hãy sao chép nó, bỏ tên tệp của bạn đi, rồi tìm trên mạng. Đã có người gặp nó trước bạn.

## Các chương trình của cuốn sách này {#sec:f5-get-the-programs}

Hôm nay bạn dừng ở đây được rồi. Với Chương 1, bạn không cần gì ngoài thư mục của mình. Những chương trình lớn hơn đi cùng kho mã của cuốn sách, `github.com/tamnd/chemistry3-handbook`, và có hai cách để lấy.

- **Bằng trình duyệt.** Phía trên danh sách tệp có một nút "Code", và trong đó có "Download ZIP" (Tải ZIP) [@githubzip2026]. Bạn sẽ nhận cả bộ sách cùng mọi hình của nó: 376 MB vào tháng 12 năm 2026, và hơn 1 GB sau khi giải nén. Hãy làm việc này ở nơi mạng tốt. Bạn chỉ cần hai thư mục `examples` và `data`.
- **Bằng git,** nếu bạn có nó, thì chỉ hai thư mục ấy được tải về, khoảng 25 MB:

```text
$ git clone --depth 1 --filter=blob:none --sparse https://github.com/tamnd/chemistry3-handbook.git
$ cd chemistry3-handbook
$ git sparse-checkout set examples data
```

Rồi đi vào thư mục `examples` và chạy chương trình đầu tiên của cuốn sách. Nó nói đúng như chương trình của bạn.

```text
$ go run ./F5/cmd/01-water
H2O 18.015 g/mol
```

Không phải tải thêm gì nữa, bây giờ cũng như về sau, vì các chương trình chỉ dùng những gì có sẵn trong Go.

## Những gì chúng tôi chưa thử {#sec:f5-not-tried}

Các chương trình và thông báo trên trang này lấy từ một máy tính chạy Linux. Các bước cho Windows và cho Mac lấy từ trang của những người làm ra công cụ, đọc ngày 24 tháng 12 năm 2026, và chưa có ai làm thử chúng cho cuốn sách này. Tên tiếng Việt của các mục trong menu là do chúng tôi dịch, và máy của bạn có thể viết khác. Nếu một bước nào không đúng trên máy của bạn, lỗi không phải ở bạn. Xin hãy báo cho chúng tôi, vì đây là trang mà nhiều người bỏ cuộc nhất.
