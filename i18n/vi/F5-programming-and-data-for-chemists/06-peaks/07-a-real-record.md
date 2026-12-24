---
title: Một bản ghi thật
source: content/F5-programming-and-data-for-chemists/06-peaks/07-a-real-record.md
source_hash: 9e786fd0
translator: agent:vi-2026-12
reviewed_by: ""
---

Ở Aachen có một nhóm theo dõi xem một loại đường có nitrogen mất nước và biến thành một vòng, một furan, như thế nào. Với mỗi mẫu, họ chạy một sắc kí đồ, và năm 2023 họ đưa tất cả các tệp lên một máy chủ mở cho mọi người [@fischer2023]. Muốn biết một pic ứng với bao nhiêu chất, họ còn chạy những dung dịch furan đã biết nồng độ. Bốn bản ghi như thế và một mẫu trắng nằm trong thư mục `data/F5/liquid-chromatogram`. Mẫu trắng ấy không phải là dung môi nguyên chất. Nó chứa loại đường kia, 1 mg/mL, và không có furan.

Bạn biết bốn nồng độ. Vậy bạn làm được một việc mà hầu như chẳng bao giờ làm được: đem một cái nền ra so với sự thật.

## Một pic, ba cái nền {#sec:pks-real-floors}

:::: lab lab:pks-real-record (Ba cái nền trên một bản ghi thật) {kind=data data=F5/liquid-chromatogram}

*Câu hỏi.* Cái nền nào làm cho diện tích đi theo nồng độ?

*Tệp.* Hai cột, thời gian tính bằng phút và tín hiệu. Có 1408 số đo, cứ 0,64 s một số. Tệp không ghi đơn vị của tín hiệu, nên ta gọi nó là *số đếm*, và diện tích có đơn vị là số đếm nhân phút. Ở cả bốn dung dịch chuẩn, pic của furan đến lúc 4,93 min. Trước đó, từ 2,2 min trở đi, dung môi cho một tín hiệu lớn hơn mức máy dò chịu được rất nhiều, và đến 5 min cái đuôi của nó vẫn còn (@fig:pks-without-sample).

*Trước khi tính.* Hãy nhìn hình mà quyết định hai giới hạn: 4,7 và 5,2 min. Trong ba cái nền, cái nào sẽ tốt: vạch thẳng nối hai chân, nền bằng ở chân bên phải, hay số 0? Hãy viết dự đoán của bạn ra.

1. Chạy chương trình cho từng tệp trong bốn tệp.
2. Chia mỗi diện tích cho nồng độ ghi trong tên tệp: 1,00; 0,50; 0,25 hoặc 0,10 mg/mL.
3. Với cái nền đúng, cả bốn thương phải bằng nhau. Hãy so.
4. Chạy cho mẫu trắng. Chương trình in ra ba diện tích, rồi dừng với một thông báo: không có pic nào để nó tìm chân.
5. Dời giới hạn phải từ 5,2 sang 5,4 min rồi làm lại. Mỗi cái nền cho kết quả thay đổi bao nhiêu?

::::

Chương trình đọc tệp bằng gói của Chương 3. Mỗi chân của nền là trung bình của năm số đo, chứ không phải một số đo.

```go file=examples/F5/cmd/06-record/main.go region=record
left, right := near(x, y, from), near(x, y, to) // means of 5 readings
straight := peaks.Line(from, left, to, right)
names := []string{"straight", "level", "zero"}
for i, floor := range []peaks.Floor{straight, peaks.Level(right), peaks.Level(0)} {
    area, err := peaks.Area(x, y, from, to, floor)
    if err != nil {
        return err
    }
    fmt.Printf("%-8s  area %7.0f\n", names[i], area)
}
```

`near` không in ra ở đây. Nó lấy trung bình của năm số đo quanh một thời điểm. Với dung dịch chuẩn loãng nhất, bạn sẽ thấy thế này:

```text
$ go run ./F5/cmd/06-record ../data/F5/liquid-chromatogram/extract/standard-0.10.csv 4.7 5.2
straight  area   11699
level     area   12902
zero      area   18530
top at 4.93 min, height 117340, asymmetry 1.46
```

Một pic, ba diện tích, và số lớn nhất hơn số nhỏ nhất 58 phần trăm.

::: figure fig:pks-real-three-floors {fig=f5-06-real-three-floors width=1}
Furan ở 0,10 mg/mL, với ba cái nền. Bên dưới là diện tích chia cho nồng độ, cho cả bốn dung dịch chuẩn. Số liệu: Fischer và các cộng sự, 2023 [@fischer2023].
:::

## Bốn dung dịch chuẩn nói gì {#sec:pks-real-answer}

| Nồng độ, mg/mL | nền thẳng | nền bằng | số 0 | trừ mẫu trắng |
| ---- | ---- | ---- | ---- | ---- |
| 1,00 | 124 400 | 125 100 | 131 600 | 124 900 |
| 0,50 | 119 000 | 121 100 | 133 100 | 119 600 |
| 0,25 | 116 700 | 121 200 | 144 800 | 117 900 |
| 0,10 | 117 000 | 129 000 | 185 300 | 117 900 |

Đây là diện tích chia cho nồng độ, tính bằng số đếm nhân phút cho 1 mg/mL. Ở cột cuối, chúng tôi lấy diện tích của mẫu với nền ở số 0, trừ đi diện tích của mẫu trắng với nền ở số 0, là 6743.

Với nền ở số 0, dung dịch loãng nhất có vẻ cho nhiều hơn dung dịch đặc nhất khoảng 40 phần trăm, tính trên mỗi miligam. Đó là cái đuôi của dung môi. Ở lần chạy nào nó cũng gần như nhau, khoảng 6700 số đếm nhân phút, và pic càng nhỏ thì nó càng đáng kể. Với nền thẳng, bốn con số chỉ cách trung bình của chúng, 119 300, khoảng 4 phần trăm. Trừ mẫu trắng thì được gần như vậy.

Vậy ta có hai cái nền hợp lí, đến từ hai ý khác nhau, và chúng chênh nhau 0,4 đến 1 phần trăm. Đó là con số bạn có thể viết bên cạnh diện tích. Ở đây nền thẳng là tốt, dù ở đầu chương nó tệ đến thế. Cái đuôi của dung môi rất dài, và trong nửa phút nó gần như thẳng. Không loại nền nào tự nó tốt hay xấu. Nó tốt hay xấu *ở đây*.

Dung dịch đặc nhất vẫn cho nhiều hơn các dung dịch khác 4 đến 7 phần trăm. Cả hai cái nền hợp lí đều nói vậy, nên không phải tại nền. Có thể là tại lúc cân, lúc pha loãng hoặc tại máy dò. Bản ghi không nói được là tại đâu, và chúng tôi không biết. Cách dùng một đường chuẩn như vậy thì xem @sec:cal-read-down.

Còn một điều nữa. Các tác giả đã làm theo cách khác. Họ khớp một cái chuông có đuôi vào pic, ở một màu ánh sáng khác. Cách của họ và cách của chúng ta không nhất thiết cho cùng diện tích, và chúng tôi chưa so hai cách với nhau.

**Không có máy tính.** Hãy lấy cứ bốn số đo một số của dung dịch chuẩn loãng nhất:

| min | 4,693 | 4,736 | 4,779 | 4,821 | 4,864 | 4,907 | 4,949 |
| -- | -- | -- | -- | -- | -- | -- | -- |
| số đếm | 16 259 | 15 636 | 15 074 | 15 350 | 32 979 | 106 555 | 120 515 |

| min | 4,992 | 5,035 | 5,077 | 5,120 | 5,163 | 5,205 |
| -- | -- | -- | -- | -- | -- | -- |
| số đếm | 55 479 | 23 823 | 15 065 | 12 456 | 11 698 | 11 065 |

Bước là 0,0427 min. Hãy cộng các dải tính từ số 0, rồi trừ đi phần dưới nền, một dải lớn đi từ 16 259 đến 11 065. Bạn sẽ được khoảng 18 700 và 11 700. Một phần tư số đo cho cùng một diện tích.

**Đổi một thứ.** Lấy hai giới hạn 4,8 và 5,05 min, chỗ mà pic có vẻ hết khi bạn xem cả bản ghi trên một màn hình. Bây giờ nền thẳng cho 10 451, ít hơn 11 phần trăm, vì hai chân đứng trên pic (@sec:pks-foot).
