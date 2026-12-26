---
title: Các bảng
source: content/F5-programming-and-data-for-chemists/99-back/02-f5-tables.md
source_hash: e12ea51f
translator: agent:vi-2026-12
reviewed_by: ""
---

Những trang này dành cho lúc cuốn sách nằm cạnh bàn phím và bạn quên mất một thứ.

## Go trong một trang {#sec:f5-one-page-of-go}

Cả tập này không cần nhiều từ hơn những từ ở đây. @fig:f5-one-page-of-go viết chúng đúng như khi bạn gõ.

::: figure fig:f5-one-page-of-go {fig=f5-00-one-page-of-go width=1}
Bạn viết gì, và dòng ấy làm gì. Số ở bên phải là chương mà dòng ấy xuất hiện lần đầu.
:::

| Ch. | Từ mới của ngôn ngữ |
| :-- | :---------------------------------------------------------------------- |
| 1 | `package`, `import`, `func main`, `fmt.Println`; các kiểu `int`, `float64`, `string`, `rune`, `byte`; `for`, `if`, `switch`; hàm có hai kết quả; slice và `append`; map; `error` |
| 2 | bài kiểm thử và `t` của nó; bảng các trường hợp; `struct`; gói `math` |
| 3 | `os.Open`, `os.Args`, `bufio.Scanner`; `strings.Split`, `Fields`, `TrimSpace`; `strconv.ParseFloat`; `math.NaN`; phương thức |
| 4 | nơi để ghi ra (writer) và `fmt.Fprintf`; hàm cho ra một hàm |
| 5 | hàm mà bạn đưa cho một hàm khác |
| 7 | `complex128`, một con số có hai phần |
| 8 | slice gồm các slice, dùng làm bảng |
| 10 | `math/rand/v2` với một hạt giống mà bạn ghi lại được |
| 11 | con trỏ, để nói "chính phân tử ấy chứ không phải bản sao"; hàm tự gọi chính nó |
| 12 | `net/http`, `encoding/json`, `time.Sleep` |
| 13 | `crypto/sha256`; cờ đặt sau tên chương trình |

Chương 6 và Chương 9 không có từ mới nào.

## Các lệnh mà bạn gõ {#sec:f5-commands}

Hãy đứng trong thư mục `examples`. Cột thứ nhất dùng được trên cả ba loại máy tính, theo như trang của Go nói.

| Bạn gõ | Điều xảy ra |
| :--------------------------- | :------------------------------------------------- |
| `go version` | cho biết phiên bản Go của bạn; nếu lệnh này hỏng thì mọi lệnh khác cũng hỏng |
| `go run ./F5/cmd/01-water` | dựng chương trình trong thư mục này rồi chạy nó |
| `go test ./F5/formula` | chạy các bài kiểm thử của một thư mục; `ok` nghĩa là không có đèn nào đỏ |
| `go test ./F5/...` | chạy các bài kiểm thử của mọi thư mục trong tập; lần đầu mất vài phút |
| `gofmt -l .` | nêu tên những tệp có khoảng trống và dòng chưa đúng dạng thường dùng; `gofmt -w` sắp lại cho đúng |
| Ctrl và C | dừng một chương trình không chịu kết thúc |

## Con số sai nào trông thì đúng? {#sec:f5-wrong-numbers}

Mỗi chương một dòng. Chương trình chạy, không có thông báo nào, và con số sai. Cột cuối là thói quen tìm ra nó. Nếu bạn chỉ chép một bảng từ cuốn sách này, hãy chép bảng này.

| Ch. | Con số trông thì đúng | Sai ở đâu | Cái gì bắt được nó |
| :-- | :------------------------- | :------------------------- | :------------------------------- |
| 1 | nước có 17,007 g/mol | số 2 của hydrogen bị bỏ quên | một trường hợp làm bằng tay (@sec:hlo-break-it) |
| 2 | sáu bài kiểm thử, và bài nào cũng xanh | số 9 không còn được coi là chữ số | một bài kiểm thử ở mỗi mép (@sec:tst-survivor) |
| 3 | trung bình là 0,40 thay vì 0,50 | một trường trống bị đọc thành 0 | chỗ trống là `NaN`, không bao giờ là 0 (@sec:fil-empty) |
| 4 | cột này dài gấp 1,4 lần cột kia, cho 102 và 100 | trục bắt đầu ở 95 | cột bắt đầu từ 0 (@law:plt-bar-from-zero) |
| 5 | một sóng, khớp xong không có lời cảnh báo nào | phép khớp nằm trong một thung lũng sai | bắt đầu ở mười chỗ (@sec:cur-ten-starts) |
| 6 | diện tích 390,8 thay vì 300,8 mV s | cái nền vẽ nằm ngang, còn nền thật thì đi lên | vẽ cái nền vào đồ thị (@sec:pks-slope) |
| 7 | một vạch ở 1601 trên mỗi xentimét | đó là vạch ở 2350, bị đọc quá thưa | đọc thêm một lần với bước nhỏ hơn (@sec:fou-step) |
| 8 | còn lại 0,005567 của A, thừa 13% | dung sai quá rộng rãi | chạy lại với một dung sai nhỏ hơn (@sec:mny-tolerance) |
| 9 | 3,4% calcium có bạn đi cùng, thay vì 7,8% | một hằng số trong một bảng | một bảng thứ hai (@sec:eqc-two-tables) |
| 10 | một nửa của 30 bản sao là 15 | một tế bào là một lần gieo xúc xắc | một nghìn tế bào và độ phân tán của chúng (@sec:rnd-many-cells) |
| 11 | sodium benzoate không có vòng nào | hai mảnh bị đếm thành một | đếm số mảnh (@sec:gph-two-pieces) |
| 12 | nonane sôi ở 432,8 K thay vì 423,8 K | hai chữ số đổi chỗ cho nhau | nhìn các chất bên cạnh nó (@sec:dbs-outlier) |
| 13 | số vòng xúc tác 838 thay vì 918 mỗi giây | một thay đổi nhỏ vào một ngày thứ Tư | một lịch sử, và mỗi lần nhìn là một bài kiểm thử (@sec:onc-find-the-day) |

Hãy nhìn dọc cột cuối. Không chỗ nào viết "hãy cẩn thận". Sự cẩn thận đến tối thì mệt, còn con đường thứ hai đến cùng một con số thì không.

## Các khối lượng dùng trong tập {#sec:f5-masses}

Tính bằng g/mol, từ các giá trị rút gọn của nguyên tử khối chuẩn [@ciaaw2026]. Bộ phân tích cú pháp của Chương 1 cho ra các tổng này, và bạn có thể dùng chúng để kiểm thử chương trình của mình.

| Công thức | $M$ tính bằng g/mol | Nó kiểm thử điều gì |
| :------------------- | ------------: | :--------------------------------- |
| $\ce{H2O}$ | 18,015 | chương trình đầu tiên |
| $\ce{NaCl}$ | 58,44 | kí hiệu có hai chữ cái |
| $\ce{C12H22O11}$ | 342,297 | con số có hai chữ số |
| $\ce{CH3COOH}$ | 60,052 | cùng một nguyên tố đứng ở nhiều chỗ |
| $\ce{Ca(OH)2}$ | 74,092 | một dấu ngoặc |
| $\ce{Al2(SO4)3}$ | 342,132 | con số nằm trong dấu ngoặc |
| $\ce{CuSO4.5H2O}$ | 249,677 | dấu chấm, và con số đứng trước nhóm |
| $\ce{KAl(SO4)2.12H2O}$ | 474,372 | mọi thứ cùng một lúc |

## Các con số của một cái chuông {#sec:f5-bell}

Cho một pic Gauss có chiều cao $h$ và bề rộng $\sigma$ (@sec:pks-limits). Diện tích của nó là 2,5066 $h\sigma$, và bề rộng ở nửa chiều cao là 2,3548 $\sigma$. Cột cuối dành cho cái nền vẽ thẳng từ chân này sang chân kia: nó còn cắt mất thêm một ít ở đáy.

| Giới hạn | Phần diện tích ở bên trong, với nền thật | Với cái nền từ chân sang chân |
| :----------- | -----------------: | -----------------: |
| ±2 $\sigma$ | 95,4% | 73,9% |
| ±2,5 $\sigma$ | 98,8% | 90,0% |
| ±3 $\sigma$ | 99,7% | 97,1% |

## Nếu bạn phải làm bằng Python {#sec:f5-python}

Nhiều phòng thí nghiệm làm việc bằng Python. Các ý của cuốn sách này không phụ thuộc vào ngôn ngữ, và chương trình đầu tiên trông như thế này:

```text
name = "H2O"
hydrogen = 1.008
oxygen = 15.999
mass = 2*hydrogen + oxygen
print(name, mass, "g/mol")
```

Nó in ra `H2O 18.015 g/mol`, giống của chúng ta. Chúng tôi đã chạy nó bằng Python 3.14.8, cùng mọi dòng Python khác trên trang này. Đây là những gì thay đổi, và chỗ chúng cắn bạn:

| | Go | Python |
| :---------------- | :------------------------------ | :------------------------------ |
| kiểu của một cái hộp | cố định; hai kiểu không trộn với nhau | không viết ra; về sau hộp có thể nhận kiểu khác |
| bảy chia hai | `7/2` là 3, `7.0/2` là 3.5 | `7/2` là 3.5, và `7//2` là 3 |
| âm bảy chia hai | `-7/2` là −3 | `-7//2` là −4 |
| số dư của −7 chia cho 10 | `-7%10` là −7 | `-7 % 10` là 3 |
| làm tròn 2,5 thành số nguyên | `math.Round(2.5)` là 3 | `round(2.5)` là 2 |
| một khoá không có trong map | cho ra 0; kết quả thứ hai nói rõ điều ấy | chương trình dừng với `KeyError` |
| dấu chấm trong $\ce{CuSO4.5H2O}$ | `len` đếm được 11 byte | `len` đếm được 10 kí tự |
| một số quá lớn đối với `int` | hoá thành số âm, không nói một lời | dài ra đến chừng nào cần |
| phần thuộc về một vòng lặp | nằm giữa `{` và `}` | nằm lùi sang phải |
| một cái tên sai | trình biên dịch tìm ra trước khi có gì chạy | chỉ lộ ra khi chạy đến dòng ấy, có khi sau cả giờ |

Có những thứ giống nhau ở cả hai, và cái bẫy của chúng cũng giống nhau. Một `float64` của Go là một `float` của Python, và ở ngôn ngữ nào thì $0{,}1 + 0{,}2$ cũng không bằng 0,3. Thay cho hàm `near` của Chương 2 có `math.isclose`. Một slice của Go là một danh sách (list) của Python, và ở cả hai, cái tên thứ hai cho nó không phải là một bản sao: hãy sửa `y[0]`, thế là `x[0]` cũng đã đổi.

Dòng cuối của bảng là lí do cho lựa chọn của chúng tôi. Trong Python, một lần gõ trượt có thể nằm chờ ở một dòng ít khi chạy đến. Vì thế các bài kiểm thử của Chương 2 ở đó còn đáng giá hơn. Và người mới học Python sẽ sớm gặp những gói lớn, chỉ cần một dòng là khớp được một đường cong hay lấy được diện tích một pic. Hãy dùng chúng, vì chúng tốt. Đọc xong cuốn sách này, bạn biết phải hỏi chúng điều gì: bạn bắt đầu ở đâu, bạn đã vẽ cái nền nào, bước của bạn dài bao nhiêu?
