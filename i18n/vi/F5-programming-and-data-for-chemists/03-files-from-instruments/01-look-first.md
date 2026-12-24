---
title: Nhìn trước đã
source: content/F5-programming-and-data-for-chemists/03-files-from-instruments/01-look-first.md
source_hash: 5d3b14b2
translator: agent:vi-2026-12
reviewed_by: ""
---

Một tệp mới vừa đến. Với một chai hoá chất mới thì bạn biết phải làm gì: đọc nhãn rồi mới mở. Với tệp, phần lớn mọi người làm ngược lại. Họ đổ thẳng nó vào một chương trình, và thấy một đường cong hiện ra là hài lòng.

Hãy dành cho tệp năm phút. Bạn sẽ ngạc nhiên vì thấy được nhiều đến thế mà chưa cần chút khoa học nào.

## Từ ánh sáng đến đoạn chữ {#sec:fil-light-to-text}

Tệp từ một thiết bị đo là gì? Nói "một bảng số" thì dễ. Nhưng hãy đi theo một số đo trên đường của nó.

::: figure fig:fil-from-light {fig=f5-03-from-light-to-text width=1}
Đường đi của một số đo. Ở mỗi mũi tên có một điều được chọn, được làm tròn hay bị bỏ bớt, và tệp không nói ra.
:::

Ánh sáng rơi vào đầu thu và sinh ra một điện áp. Điện áp thành một số nguyên, một số đếm. Chương trình chia hai số đếm cho nhau rồi lấy logarit, và đó là độ hấp thụ (@def:sol-absorbance). Nó làm tròn con số ấy và viết ra thành các kí tự: `0`, `.`, `1`, `5`, `9`, `3`. Rồi đến dấu chấm phẩy, rồi xuống dòng, và có khi còn một chương trình khác mở tệp ra, "giúp" một chút rồi lưu lại.

Vậy tệp không phải là bảng. Nó là một hàng dài kí tự, y như công thức hoá học ở Chương 1. Cái bảng là thứ do *bạn* làm ra từ nó, theo những quy tắc. Nếu bạn dùng sai quy tắc, bạn vẫn được một cái bảng, chỉ có những con số trong đó là sai.

## Sáu câu hỏi cho một tệp mới {#sec:fil-six-questions}

::: algorithm alg:fil-look-first (Nhìn trước đã)
1. Tệp có bao nhiêu dòng, và theo bạn thì phải có bao nhiêu?
2. Mười dòng đầu trông ra sao? Các con số bắt đầu từ đâu?
3. Mười dòng cuối trông ra sao?
4. Dấu nào đứng giữa các trường, và dấu nào là dấu thập phân?
5. Giá trị nhỏ nhất và lớn nhất của từng cột là bao nhiêu? Có thể như thế không?
6. Những trường nào không phải là số?
:::

::: figure fig:fil-look-first {fig=f5-03-look-first-list width=1}
Sáu câu hỏi, và chỗ trong tệp trả lời cho từng câu.
:::

Không câu nào hỏi về hoá học. Nhưng ở câu thứ năm, hoá học của bạn bước vào. Độ hấp thụ 48 thì không thể có, nhiệt độ 49,4 nằm giữa 46 và 44 thì lạ, và một lần đo kéo dài một giờ thì không thể kết thúc sau 0,99 phút.

Bây giờ hãy lấy tệp ở trang đầu chương và làm thử. Một chương trình nhỏ giúp bạn khỏi phải cuộn màn hình. Nó đọc tệp vào một slice gồm các dòng:

```go file=examples/F5/cmd/03-look/main.go region=open
    path := os.Args[1]
    file, err := os.Open(path)
    if err != nil {
        fmt.Println(err)
        os.Exit(1)
    }
    all := []string{}
    lines := bufio.NewScanner(file)
    for lines.Scan() {
        all = append(all, lines.Text())
    }
```

Có ba từ mới. `os.Args` là slice chứa những gì bạn gõ khi khởi động chương trình: `os.Args[0]` là chính chương trình, còn `os.Args[1]` là từ đầu tiên đứng sau, ở đây là đường dẫn của một tệp. `os.Open` mở tệp ấy ra để đọc, và báo lỗi nếu không có tệp. Còn `bufio.Scanner` đưa ra đoạn chữ theo từng dòng. Mỗi lần gọi `lines.Scan()` là sang dòng tiếp theo và biết có còn dòng nào không, và `lines.Text()` là chính dòng ấy.

Hãy để ý chữ `Open`. Tệp mở theo cách này thì đọc được, nhưng không ghi được. Chúng ta sẽ trở lại chuyện ấy ở @sec:fil-raw-stays.

Phần còn lại của chương trình đếm và so sánh. Đây là điều nó nói:

```text
$ go run ./F5/cmd/03-look ../data/F5/frere-raw/raw/vo201.csv
145 lines; the sign between the fields seems to be ";"
   1  Title;pvo201
   2  Operator;
   3  Ordinate ;min
   4  Abscissa ;A
   5  Date;08-12-20 18:27
   6   ;
   7  Sample;Start
   8  Sample 1;0.000000
   9   ;
  10  min;Sample 1
      ...
 136  1.041.667;0.1561
 137  1.050.000;0.1567
 138  1.058.333;0.1572
 139  1.066.667;0.1577
 140  1.075.000;0.1582
 141  1.083.333;0.1588
 142  1.091.667;0.1593
 143  1.100.000;0.1598
 144  ;
 145  final;0,217

column 1: 120 numbers, the smallest is 0.000000 in line 11, the largest 0.991667 in line 130
          fields that are no number: 15, the first is "1.000.000" in line 131
column 2: 133 numbers, the smallest is 0.0534 in line 11, the largest 0.1598 in line 143
          fields that are no number: 2, the first is "" in line 144
```

Hãy che đoạn sau lại và tự nhìn. Trong kết quả này, bạn muốn hỏi về bao nhiêu chỗ?

Chúng tôi tìm được sáu. Từ dòng 131 trở đi, thời gian có thêm dấu chấm thứ hai. Dòng cuối có dấu *phẩy* thập phân, `0,217`, trong khi các dòng khác dùng dấu chấm. Dòng 144 chỉ có một dấu chấm phẩy, ngoài ra không có gì. Người vận hành không có tên. Phần đầu ghi "Ordinate" (tung độ) cho số phút và "Abscissa" (hoành độ) cho độ hấp thụ, mà trong phần lớn sách thì thời gian mới là hoành độ. Và `08-12-20` có thể đọc là một ngày tháng Mười hai hay một ngày tháng Tám, thậm chí là ngày 20 tháng 12 năm 2008. Hai chỗ đầu sẽ làm một chương trình dừng lại hoặc mắc lừa. Những chỗ kia chỉ làm người biết suy nghĩ dừng lại.

Hãy để ý con số thời gian lớn nhất đã làm lộ chuyện ra sao. Một lần đo có 133 số đo, cứ nửa giây một số, thì kéo dài 66 s, tức 1,1 phút. Chương trình tìm thấy số lớn nhất là 0,991667. Vậy các con số kết thúc quá sớm, và phía sau có thứ gì đó mà nó không hiểu.

## Hai cách đọc một thời điểm {#sec:fil-two-points}

::: example ex:fil-two-points (Lúc ấy là lúc nào?)
Dòng ấy ghi `1.091.667;0.1593`. Có ba cách đọc, tuỳ bạn bỏ đi một dấu chấm hay cả hai.

| Cách đọc | Thành số | Tức là |
| ---- | ---- | ---- |
| dấu chấm thứ nhất là dấu thập phân | 1,091667 phút | 65,5 s |
| dấu thứ hai mới là dấu thập phân | 1091,667 phút | 18 tiếng |
| không dấu nào cả | 1 091 667 phút | hơn hai năm |

Chính tệp ấy trả lời. Dòng trước ghi `1.083.333`, dòng sau ghi `1.100.000`, và dòng lành cuối cùng là `0.991667`. Theo cách đọc thứ nhất, mỗi bước dài 0,008333 phút, tức 0,5 s, và đó đúng là bước của cả 120 dòng lành phía trước. Theo cách thứ hai, thời gian nhảy hơn 15 tiếng giữa hai dòng. Vậy đó là 1,091667 phút, tức 65,5 s.
:::

Dấu chấm thứ hai từ đâu ra? Tệp không nói. Chúng ta chỉ đoán được thôi. Nhiều chương trình bảng tính viết một triệu là `1.000.000` khi được đặt cho một nước dùng dấu chấm sau mỗi nhóm ba chữ số, như ở Việt Nam. Nếu có người mở tệp chứa `1.091667` trên một máy như thế, chương trình coi dấu chấm là dấu ngăn hàng nghìn, đọc ra số 1 091 667 rồi viết lại cho đẹp. Một thời điểm nhỏ hơn 1, như `0.991667`, không đọc kiểu ấy được, nên nó còn nguyên. Lời đoán này hợp với cả ba tệp mà chúng tôi đã xem. Nó vẫn chỉ là lời đoán.

Với một lời đoán như thế thì bạn được phép làm gì, @sec:fil-mended sẽ nói. Trước hết, thêm vài lỗi nữa.

## Giá trị nhảy ra ngoài {#sec:fil-odd-one}

Hai dấu chấm trong một con số thì dễ thấy. Hai chữ số đổi chỗ cho nhau thì không. Trong hình sau, chúng tôi đã đổi một số đo của chính lần đo ấy từ 0,0927 thành 0,0972, như một bàn tay mỏi mệt vẫn làm.

::: figure fig:fil-odd-one {fig=f5-03-find-the-odd-one width=1 interactive=find-the-odd-one}
Cùng một cột trong hai cửa sổ, bên trái là cả 133 số đo, bên phải là hai mươi số trong đó. Một số đo đã bị chúng tôi đổi. Trên trang web, bạn kéo cửa sổ dọc theo cột và làm nó rộng ra hay hẹp lại.
:::

Ở hình bên trái, mắt tinh thì tìm được một chiếc răng nhỏ. Ở hình bên phải thì không ai bỏ sót được. Lỗi vẫn là một, 0,0045. Nhưng bên trái nó bằng 4 phần trăm chiều cao của hình, còn bên phải bằng khoảng một phần tư. Vậy quy tắc là: nhìn toàn bộ, rồi nhìn lại từng khúc.

Giá trị nhỏ nhất và lớn nhất không tìm ra được lỗi này. Giá trị bị đổi nằm ở giữa cột. Vì thế bạn cần cả hai: sáu câu hỏi và một hình vẽ.

## Số dòng {#sec:fil-count-lines}

Câu hỏi buồn tẻ nhất trong sáu câu thường lại là câu hay nhất. Nếu biết lần đo dài bao lâu và thiết bị đọc bao lâu một lần, bạn biết phải có bao nhiêu dòng:
$$ N = \frac{t_\text{cuối} - t_\text{đầu}}{\Delta t} + 1. $$ {#eq:fil-lines}

Vì sao có số 1? Hãy nghĩ đến hàng rào. Mười mét rào, cứ mỗi mét một cọc, thì cần mười một cọc.

::: figure fig:fil-line-count {fig=f5-03-line-count-tells width=1}
Lần đo từ 0 đến 66,0 s, cứ 0,5 s một số đo, cần 133 dòng. Một bản sao có 132. Dòng bị mất là do chúng tôi bịa ra, và hai hình bên dưới trông giống hệt nhau.
:::

Với lần đo của chúng ta, đó là $66{,}0/0{,}5 + 1 = 133$, và tệp có 133 số đo. Tốt. Trong bản sao ở @fig:fil-line-count thiếu một dòng, mà đồ thị thì không cho thấy. Nếu một chương trình đánh số các số đo lần lượt rồi nhân với nửa giây, mọi thời điểm sau chỗ thiếu đều sớm mất 0,5 s.

::: figure fig:fil-check-odd {fig=f5-03-check-odd width=0.8}
Dùng cho phần tự kiểm tra: một cốc nước ấm nguội đi, mỗi phút một số đo. Tệp này bịa ra, và nó có ba lỗi.
:::

::: check chk:look-first
1. Hãy tìm ba lỗi trong @fig:fil-check-odd. Với mỗi lỗi, hãy nói câu nào trong sáu câu hỏi tìm ra nó.
2. Một thiết bị cứ 2 s lại đọc một lần, trong 10 phút. Theo bạn thì phải có bao nhiêu dòng có số?
3. Một cột ghi áp suất không khí tính bằng hPa. Giá trị nhỏ nhất là 0, lớn nhất là 1021. Bạn hỏi điều gì?
4. Chương trình đọc của chúng ta coi thời điểm `1.091.667` là "không phải số". Một chương trình khác coi nó là 1091667. Với bạn thì cái nào tệ hơn, và vì sao?
:::
