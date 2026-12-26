---
title: Một dòng bạn gõ
source: content/F5-programming-and-data-for-chemists/13-one-command/04-one-line-that-you-type.md
source_hash: e9e8264d
translator: agent:vi-2026-12
reviewed_by: ""
---

Năm 2023, ba người ở Liège viết một bài báo mang một tin vui: muốn đo một enzyme, bạn không cần đến những giây đầu tiên của phản ứng. Một số đo ở giữa chừng là đủ, nếu bạn dùng đúng định luật [@frere2023]. Họ cho thấy điều đó bằng 18 lần đo của chính mình, và đưa cả 18 lên mạng. Vậy chúng ta không cần phải tin họ. Chúng ta có thể tự làm lại hình của họ.

## Hình mà chúng ta muốn có {#sec:onc-paper}

Enzyme mở vòng một phẩm màu vàng, và dung dịch chuyển sang đỏ. Bạn đã biết các lần đo từ @sec:cur-eighteen-runs, và biết định luật từ P4. Từ mỗi lần đo, các tác giả chỉ lấy những gì đã xảy ra sau 48,9 giây. Rồi họ vẽ một con số ấy theo ba cách.

::: figure fig:onc-paper {fig=f5-13-figure-of-the-paper width=1}
Ba đồ thị của bài báo, làm lại từ các số đo mở. A: tốc độ trung bình theo lượng phẩm màu lúc đầu. B: cùng những con số ấy trên một đường thẳng. C: định luật cho trọn lần đo. Mỗi chấm là một lần đo. Dữ liệu: Frère, Verlaine và Matagne 2023 [@frere2023].
:::

Hãy nhìn đồ thị A trong @fig:onc-paper. Nếu bạn đọc $K_\mathrm{M}$ từ đường cong, như người ta vẫn làm với các tốc độ đầu, bạn được 49 µmol/L. Thế là quá nhiều, vì trung bình trên 49 giây không phải là tốc độ đầu. Trong những lần đo ít phẩm màu nhất, khi ấy một nửa phẩm màu đã hết. Đồ thị C dùng định luật cho trọn lần đo, và cũng từ 18 chấm ấy ra được 29 µmol/L. Đó là điều bài báo muốn nói, gói trong hai con số.

Chúng ta muốn nhiều hơn. Các tác giả đã đo mỗi lần một phút hoặc lâu hơn, mỗi giây hai số đo, và chỉ dùng vài số trong đó. Chương trình của chúng ta khớp định luật với tất cả các số đo mà chúng ta có.

::: figure fig:onc-eighteen {fig=f5-13-eighteen-runs width=1}
Cả 18 lần đo và một cặp hằng số. Các chấm là số đo, cứ hai số thì vẽ một. Các đường cong là định luật cho trọn lần đo với $K_\mathrm{M} = 30{,}2$ µmol/L và $V = 33{,}0$ µmol/L trong một phút. Dữ liệu: Frère, Verlaine và Matagne 2023 [@frere2023].
:::

## Một chấm làm bằng tay {#sec:onc-one-dot}

Trước khi một chương trình làm ra 18 chấm, hãy làm một chấm bằng bút chì. Lấy lần đo 403. Ba dòng trong các tệp là đủ.

- Sau khi toàn bộ phẩm màu đã phản ứng, độ hấp thụ là 0,427. Số đo đầu tiên là 0,0970. Mỗi micromol phẩm màu đã phản ứng trong một lít làm độ hấp thụ thay đổi 0,015. Vậy lượng phẩm màu lúc đầu là $(0{,}427 - 0{,}0970)/0{,}015 = 22{,}00$ µmol/L.
- Ở giây 48 độ hấp thụ là 0,2387, và ở giây 51 là 0,2460. Chúng ta cần giá trị ở 48,9 giây, tức là ba phần mười quãng đường: $0{,}2387 + 0{,}3 \times 0{,}0073 = 0{,}2409$. Vậy phẩm màu còn lại $(0{,}427 - 0{,}2409)/0{,}015 = 12{,}41$ µmol/L.
- Trong 48,9 giây, tức là 0,815 phút, 9,59 µmol/L đã phản ứng. Tốc độ trung bình là $9{,}59/0{,}815 = 11{,}77$ µmol/L trong một phút.
- Cho đồ thị C, chúng ta còn cần $\ln(22{,}00/12{,}41)/0{,}815 = 0{,}703$ mỗi phút.

Đó là toàn bộ phép tính của bài báo cho một lần đo. Phần còn lại là làm y như thế mười bảy lần nữa, kẻ hai đường qua các chấm, và kiên nhẫn. Chương trình thì có thừa kiên nhẫn.

```go file=examples/F5/rebuild/runs.go region=read
for i, name := range ends[0] {
    run := Run{Name: name}
    for j, owner := range readings[0] {
        if owner != name {
            continue
        }
        dye := (ends[1][i] - readings[2][j]) / perMicromole
        if len(run.Dye) == 0 {
            run.Start, run.Line = dye, j+2 // line 1 has the names
        }
        run.Times = append(run.Times, readings[1][j])
        run.Dye = append(run.Dye, dye)
    }
    runs = append(runs, run)
}
```

Với mỗi lần đo, nó đi qua mọi số đo và giữ lại những số có đúng tên. `ends` có các tên và các độ hấp thụ cuối cùng, `readings` có các tên, các thời điểm và các độ hấp thụ. Số đo đầu tiên của một lần đo cũng là điểm xuất phát của nó. Và có thêm một từ mà phép tính không cần đến: `run.Line` giữ số thứ tự của dòng trong tệp. Để làm gì? Vì sẽ có người đặt ngón tay lên một chấm mà hỏi: cái này từ đâu ra?

::: figure fig:onc-follow {fig=f5-13-follow-one-point width=1 interactive=follow-one-point}
Đường về từ một chấm: đồ thị, dòng trong bảng của chúng ta, số đo, và dòng của nó trong tệp. Trên trang web, bạn tự chọn chấm. Dữ liệu: Frère, Verlaine và Matagne 2023 [@frere2023].
:::

Bên cạnh các đồ thị, chương trình viết ra một cái bảng nhỏ là `rates.csv`. Mỗi chấm có một dòng trong đó, và con số thứ hai của dòng là số thứ tự của một dòng trong `readings.csv`: ở đó có số đo cuối cùng trước 48,9 giây. Với lần đo 403, dòng ấy là `403,179,22.00,11.77,0.703`. Lai lịch của một chấm chỉ gồm ba kí tự như thế. Trong các bài báo bạn từng xem chưa hình nào có nó, mà nó chẳng tốn gì.

## Sáu bước xếp hàng {#sec:onc-chain}

Bạn đã viết xong mọi phần. Chúng nằm trong các gói của Chương 3, 4 và 5, cùng với các bài kiểm thử. Còn thiếu cái hàng.

::: figure fig:onc-chain {fig=f5-13-chain-of-programs width=1}
Sáu bước, và một lệnh bao trùm tất cả. Màu xám là những gì đã đo, màu xanh lam là chương trình, và khung nét đứt là thứ do chương trình làm ra.
:::

::: algorithm alg:onc-rebuild (Một lệnh duy nhất)
1. So sánh các tệp thô với tổng kiểm tra của chúng. Nếu có tệp không khớp thì dừng.
2. Xoá mọi thứ do chương trình làm ra.
3. Đọc, tính và vẽ, luôn theo cùng thứ tự và với cùng hạt giống.
4. Ghi mọi kết quả vào một thư mục, và không ghi vào chỗ nào khác.
5. So sánh các kết quả với tổng kiểm tra của chúng, và nói trong một câu là việc đã xong ra sao.
:::

Bước 2 là bước làm người ta xót. Xoá các kết quả đi để làm gì, khi đằng nào chương trình cũng ghi đè lên chúng? Vì những tệp mà nó *không* ghi đè. Tháng trước, một đồ thị mang tên `hanes.svg`. Hôm nay nó tên là `straight.svg`, mà tệp cũ vẫn nằm đó với các hằng số cũ. Một năm nữa sẽ có người tưởng nó là một kết quả. Nhưng chỉ xoá những gì có trong danh sách của bạn, từng tên một. Một chương trình đổ sạch cả một thư mục rồi sẽ có ngày nhận phải thư mục khác.

```go file=examples/F5/rebuild/write.go region=clear
// Made has the names of all files that this program makes. Each of them can be made again.
var Made = []string{"rates.csv", "rate.svg", "straight.svg", "whole.svg", "table.txt"}

// Clear deletes the files of Made in this folder, and no other file.
func Clear(folder string) error {
    if err := os.MkdirAll(folder, 0o755); err != nil {
        return err
    }
    for _, name := range Made {
        err := os.Remove(folder + "/" + name)
        if err != nil && !errors.Is(err, os.ErrNotExist) {
            return err
        }
    }
    return nil
}
```

`MkdirAll` tạo ra thư mục nếu chưa có. `os.Remove` xoá một tệp. Nếu tệp không có ở đó thì với Go đó là một lỗi, còn với chúng ta chẳng sao cả, nên chương trình đi tiếp.

Có vài thứ nên đổi được mà không phải sửa chương trình: dữ liệu nằm ở đâu, kết quả đi đâu, hạt giống nào. Ta ghi chúng ngay trong lệnh, mỗi thứ một tên với dấu trừ đứng trước. Một cái tên như thế gọi là cờ, tiếng Anh là flag.

```go file=examples/F5/cmd/13-rebuild/main.go region=flags
data := flag.String("data", "../data/P4/frere-enzyme", "the folder with what was measured")
made := flag.String("made", "made", "the folder for what this program makes")
seed := flag.Int("seed", 1921, "the first number of the die")
skip := flag.Int("skip", 0, "how many readings to leave out at the start of each run")
flag.Parse()
```

Mỗi dòng có cái tên, giá trị được dùng khi bạn không nói gì, và một câu cho người đọc. Nếu bạn chỉ gõ `-h` sau lệnh, chương trình in ra những câu ấy. `flag.Parse` đọc những gì đã được gõ. Ở đây có một điều phải học: `data` không phải là chính đoạn văn bản, mà là chỗ văn bản sẽ nằm. Thêm một dấu sao đằng trước, `*data`, bạn được thứ nằm ở đó.

Bây giờ đến cái hàng.

```go file=examples/F5/cmd/13-rebuild/main.go region=steps
stop(rebuild.Compare(*data, *data+"/SHA256SUMS", "extract/readings.csv", "extract/runs.csv"))
stop(rebuild.Clear(*made))
runs, err := rebuild.Read(*data+"/extract", *skip)
stop(err)
rates, err := rebuild.Rates(runs, 48.9)
stop(err)
uK, uV, err := rebuild.Bags(runs, *seed, 300)
stop(err)
constants, err := rebuild.Constants(runs, rates, uK, uV)
stop(err)
stop(rebuild.Write(*made, rates, constants))
fmt.Print(constants)
stop(rebuild.Compare(*made, "F5/data/13-made.txt", rebuild.Made...))
fmt.Println("5 files made, and all have the checksums of the book")
```

::: figure fig:onc-command {fig=f5-13-the-one-command width=1}
Cũng những dòng ấy, mỗi dòng kèm một từ: cái gì đi vào, cái gì đi ra, và chương trình dừng ở đâu nếu có gì không ổn.
:::

Hãy đọc to lên. So sánh, dọn, đọc, tốc độ, túi, hằng số, ghi, so sánh. Sau mỗi từ là một hàm có bài kiểm thử. `stop` không làm gì cả nếu không có lỗi. Nếu có, nó in thông báo và kết thúc chương trình ngay, nên không có gì được xây trên một bước hỏng.

Đây là một chương trình dài một trang, và nó chứa cả một bài báo.

## Kết quả ra sao {#sec:onc-came-out}

::: example ex:onc-frere (Hình 2 của một bài báo năm 2023)
Bạn đang ở trong thư mục `examples`. Bạn gõ một dòng, đợi vài giây, rồi đọc:

```text
$ go run ./F5/cmd/13-rebuild
K_M in umol/L, V in umol/L per minute, k_cat per second
rate after 48.9 s      K_M     48.7 +- 3.6    paper 49 +- 2.7
                       V       37.7 +- 1.5    paper 37 +- 1.3
law after 48.9 s       K_M     29.1 +- 2.0    paper 29 +- 4
                       V       32.3 +- 1.3    paper 33 +- 1.3
law, whole runs        K_M     30.2 +- 2.3    paper 31 +- 3
                       V       33.0 +- 1.4    paper 33.2 +- 1.4
                       k_cat    918 +- 39     paper 920 +- 40
5 files made, and all have the checksums of the book
```

Khối thứ nhất là đồ thị A, khối thứ hai là đồ thị C, còn khối thứ ba dùng mọi số đo của mọi lần đo ("whole runs"). Số ± của khối thứ ba đến từ 300 cái túi chứa trọn từng lần đo (@alg:cur-bootstrap). Số vòng xúc tác là $V$ chia cho lượng enzyme: $33{,}0/60/0{,}0006 = 917$. Chương trình chia trước rồi mới làm tròn, nên nó được 918.
:::

::: figure fig:onc-ours {fig=f5-13-ours-and-theirs width=1}
Các hằng số của bài báo và của chúng tôi, với các thanh độ không đảm bảo. Trong mỗi cặp, hai thanh chồng lên nhau. Dữ liệu: Frère, Verlaine và Matagne 2023 [@frere2023], và các phép khớp của chúng tôi.
:::

Thật thích khi con số của người khác chạy ra từ cỗ máy của chính mình. Hãy nhìn @fig:onc-ours, rồi hãy dè chừng cảm giác ấy. Hai chấm của một cặp gần nhau vì bên dưới cả hai là cùng những số đo. Đây không phải một lần đo thứ hai. Nó nói rằng con đường từ số đo đến hằng số đúng như bài báo kể.

Thế vì sao chúng không bằng hẳn nhau? 48,7 không phải là 49, và 29,1 với ± 2,0 không phải là 29 với ± 4. Chúng tôi đã làm ba điều theo cách khác.

::: figure fig:onc-differently {fig=f5-13-what-we-did-differently width=1}
Ba chỗ mà đường của chúng tôi không trùng với đường của bài báo, và mỗi chỗ dời $K_\mathrm{M}$ của đồ thị A đi bao xa.
:::

1. *Năm chấm hay mười tám.* Trong hình của bài báo, các lần đo có cùng lượng phẩm màu là một chấm, đặt ở lượng đã định trước: 11,1; 22,1; 35; 52,2 và 64 µmol/L. Chúng tôi vẽ riêng từng lần đo, đặt ở lượng tính từ số đo cuối cùng. Nếu đưa năm chấm của họ vào phép khớp của chúng tôi, bạn được 47,7.
2. *Một số đo, hay một đường nối giữa hai số đo.* Các tác giả có hai số đo mỗi giây. Cuốn sách này giữ lại một trong sáu số, nên chúng tôi kẻ một đường từ giây 48 đến giây 51. Nếu lấy số đo ở giây 48 cho mọi lần đo, bạn được 48,3, còn với số đo ở giây 51 là 49,7.
3. *Đằng sau dấu ± là gì.* Dấu ± của chúng tôi đến từ độ phân tán của các chấm, hoặc từ những cái túi. Lời văn của bài báo không nói dấu ± của nó được tính ra sao, hoặc chúng tôi đã không tìm thấy. Vậy không ai nói được 2,7 và 3,6 có mâu thuẫn nhau không.

Cả ba đều nhỏ. Chúng nằm trong các thanh, và không điều nào là sai lầm. Nhưng nếu không biết đến chúng, bạn sẽ ngồi cả buổi tối trước con số 48,7 mà tìm một cái lỗi không hề có.

## Điều cỗ máy nhận ra {#sec:onc-noticed}

Hãy nhìn lại đồ thị C. Khi chúng tôi đặt đồ thị của mình cạnh đồ thị đã in, các đường trông giống nhau, còn các con số bên dưới thì không. Các số của chúng tôi đi từ 0,38 đến 0,93, và các trung bình của chúng đi từ 0,40 đến 0,86. Trong bài báo, năm chấm nằm ở 0,32; 0,35; 0,46; 0,58 và 0,70. Chúng tôi đã dùng một chương trình để đọc chúng từ hình. Chuyện gì đã xảy ra?

Hãy chia các con số của năm chấm cho nhau. Với các lượng của họ, chương trình của chúng tôi tìm được 0,397; 0,431; 0,565; 0,724 và 0,861. Các số đã in bằng từ 0,80 đến 0,81 lần số của chúng tôi. Mà 48,9 giây là 0,815 phút. Vậy có vẻ như trong hình đã in, lôgarit chưa được chia cho thời gian. Ngoài ra, chữ trên hai trục còn bị đổi chỗ cho nhau, trong khi câu bên dưới hình thì viết đúng.

Điều này có làm kết quả thay đổi không? Không. Đường thẳng trong hình có độ dốc 36,4. Tính cả thời gian vào thì được $36{,}4 \times 0{,}815 = 29{,}6$, khớp với số 29 trong lời văn. Các tác giả đã tính đúng hằng số, và ở đâu đó trên đường đến cái hình, hai điều nhỏ đã trượt đi. Chúng tôi chưa hỏi họ, nên hãy coi đây là điều chúng tôi nhìn thấy chứ không phải điều họ nói.

Chuyện này có thể xảy ra với bạn không? Nó xảy ra với bất cứ ai vẽ hình lúc đêm khuya. Vì thế cái hình nên chạy ra từ chính chương trình đã tính hằng số. Và ở đây bạn thấy dữ liệu mở có ích để làm gì. Các tác giả đã cho đi những gì họ đo được, nên một người lạ tìm ra được một sơ suất ở nhãn, và cùng lúc biết chắc rằng kết quả vẫn vững. Không có dữ liệu thì bạn chỉ biết băn khoăn.

## Làm hỏng nó {#sec:onc-break-it}

Một chương trình lúc nào cũng chỉ nói "mọi việc đều ổn" thì có thể nó mù. Vậy chúng ta làm hỏng nó, ba lần.

*Một hạt giống khác.* Con xúc xắc bắt đầu ở chỗ khác, nên những cái túi cũng khác. Các kết quả đi vào một thư mục riêng, để kết quả của chúng ta vẫn nguyên như cũ.

```text
$ go run ./F5/cmd/13-rebuild -seed 7 -made made/seed7
K_M in umol/L, V in umol/L per minute, k_cat per second
rate after 48.9 s      K_M     48.7 +- 3.6    paper 49 +- 2.7
                       V       37.7 +- 1.5    paper 37 +- 1.3
law after 48.9 s       K_M     29.1 +- 2.0    paper 29 +- 4
                       V       32.3 +- 1.3    paper 33 +- 1.3
law, whole runs        K_M     30.2 +- 2.2    paper 31 +- 3
                       V       33.0 +- 1.4    paper 33.2 +- 1.4
                       k_cat    918 +- 39     paper 920 +- 40
made/seed7/table.txt: its checksum begins with 36620501, and this is not in F5/data/13-made.txt; is it another version?
```

Hãy tìm chỗ thay đổi. Chỉ có một chữ số: 2,3 đã thành 2,2. Mọi hằng số vẫn thế, vì con xúc xắc chẳng liên quan gì đến chúng, còn một độ không đảm bảo tính từ 300 cái túi thì bản thân nó cũng hơi không chắc chắn. Bốn tệp kia đã qua được phép so sánh. Cái bảng thì không, và chương trình nói ra điều đó. Hạt giống là để làm việc này: không phải làm cho con số tốt hơn, mà làm cho nó không đổi.

*Một chữ số trong các số đo.* Bạn đã thấy chuyện này ở @sec:onc-list. Chương trình dừng lại trước cả bước đầu tiên.

*Một lựa chọn khác.* Bỏ số đo đầu tiên của mỗi lần đo, và vặn lùi đồng hồ lại.

```text
$ go run ./F5/cmd/13-rebuild -skip 1 -made made/skip1
K_M in umol/L, V in umol/L per minute, k_cat per second
rate after 48.9 s      K_M     48.4 +- 3.6    paper 49 +- 2.7
                       V       37.5 +- 1.6    paper 37 +- 1.3
law after 48.9 s       K_M     28.6 +- 1.9    paper 29 +- 4
                       V       32.0 +- 1.3    paper 33 +- 1.3
law, whole runs        K_M     29.8 +- 2.3    paper 31 +- 3
                       V       32.8 +- 1.4    paper 33.2 +- 1.4
                       k_cat    911 +- 40     paper 920 +- 40
made/skip1/rates.csv: its checksum begins with d3d10791, and this is not in F5/data/13-made.txt; is it another version?
```

Với lựa chọn này, bốn trong năm tệp ra khác đi, vì giờ đây mỗi lần đo bắt đầu ở một số đo khác. Chương trình dừng ở tệp khác biệt đầu tiên mà nó gặp. Nó không nói rằng lựa chọn của bạn tệ. Nó nói rằng đây không phải là cái bảng trong sách, và để phần suy nghĩ lại cho bạn.

## Như cũ, hay đúng? {#sec:onc-same-or-true}

Có một từ cần được cảnh báo. Người ta nói một kết quả *tái lập được*, và mỗi người hiểu một kiểu. Ở F3, độ tái lập có một con số: những bàn tay khác, những phòng thí nghiệm khác, cùng một phương pháp, và các kết quả phân tán đến đâu (@def:man-reproducibility). Ở đây, điều chúng ta có ít hơn nhiều. Cùng những tệp ấy, cùng lệnh ấy, cùng kết quả in ra ấy. Trong chương này chúng ta gọi đó là *dựng lại*. Dựng lại chỉ cần một buổi tối, không cần enzyme nào.

::: misconception mis:onc-rebuilt-is-true (Ai cũng dựng lại được, vậy là đúng)
*Ý nghĩ:* Lệnh chạy trên mọi máy tính, và mọi tổng kiểm tra đều khớp. Vậy kết quả đúng.

*Điều đúng:* Một phân tích sai vẫn dựng lại được một cách hoàn hảo. Nếu hệ số 0,015 sai thì mọi người lạ đều nhận được cùng một số vòng xúc tác sai, với một câu vui vẻ ở cuối. Chương trình ở @sec:onc-find-the-day từng in ra 838 đã làm thế rất trung thành, lần nào cũng vậy. Thứ mà việc dựng lại mang đến cho bạn không phải là sự thật mà là một cơ hội đi tìm sự thật: giờ đây ai cũng nhìn thấy số 0,015 và hỏi được nó từ đâu ra.
:::

Vậy dựng lại là bậc thấp nhất của một cái thang. Trên bậc ấy, có người lấy cùng những số đo rồi phân tích chúng theo cách của mình. Cao hơn nữa, có người pha lại enzyme. Ở mỗi bậc, bạn biết thêm một điều mà bậc dưới không nói được. Nhưng thiếu bậc đầu tiên thì bạn không bao giờ biết mình đang bất đồng về chuyện gì.

::: figure fig:onc-check-chain {fig=f5-13-check-chain width=1}
Dùng cho phần tự kiểm tra: một chuỗi khác, cho một đường cong nóng chảy. Mỗi mũi tên nghĩa là tệp ở bên phải được làm ra từ những tệp ở bên trái. Chuỗi này do chúng tôi bịa ra.
:::

::: check chk:one-line-that-you-type
1. Hãy nhìn @fig:onc-check-chain. Nhãn trên một trục của đồ thị bị sai, và bạn sửa chương trình vẽ. Những tệp nào phải được làm lại? Còn nếu bạn thay đổi đường nền thì sao?
2. Hãy tính chấm của lần đo 403 cho đồ thị B: lượng lúc đầu chia cho tốc độ. Đơn vị của nó là gì?
3. Có người nói: "Xoá các kết quả đi trước là phí công. Tôi chỉ làm lại những gì đã thay đổi." Hãy nêu một mối nguy, và một trường hợp mà người ấy nói đúng.
4. Hằng số bạn dựng lại là 30,2, còn bài báo ghi 31. Có gì sai không? Bạn cần con số nào trước khi trả lời?
:::

Nó chạy, trên máy tính này. Bạn đã biết điều đó đáng giá bao nhiêu rồi.
