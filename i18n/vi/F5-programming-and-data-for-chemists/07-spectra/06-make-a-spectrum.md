---
title: Làm một phổ
source: content/F5-programming-and-data-for-chemists/07-spectra/06-make-a-spectrum.md
source_hash: 9aea6763
translator: agent:vi-2026-12
reviewed_by: ""
---

Đây là một bản ghi đúng như đầu dò sẽ viết ra, có 1024 con số. Không ai nói cho chương trình biết trong đó có gì, và chúng tôi chỉ nói với bạn rằng nó do máy tính tính ra. Bạn tìm được bao nhiêu vạch?

## Một bản ghi, ba phổ {#sec:fou-lab-spectrum}

**Chưa có người nào làm thử.** Các chương trình đã được chạy kiểm tra, và những con số dưới đây lấy từ chúng. Nhưng chưa ai làm hết bài thực hành này giúp chúng tôi.

**Câu hỏi.** Bạn làm ba phổ: một từ cả bản ghi, một từ nửa ở giữa của nó, và một từ cả bản ghi với kết thúc êm. Cả ba có cho thấy cùng một số vạch không?

Hãy viết số đoán của bạn trước khi bắt đầu: cả bản ghi ____ vạch, một nửa ____ vạch, kết thúc êm ____ vạch.

::: lab lab:fou-make-a-spectrum (Làm một phổ) {kind=data data="examples/F5/data/07-three-lines.csv, computed for this book"}

Bạn cần bút chì, giấy kẻ ô, và khoảng một tiếng. Có máy tính thì bạn tự chạy được chương trình. Không có thì hãy lấy các con số trong bảng ở dưới bài.

**Bản ghi.** Trong đó không có phân tử nào, và nó không đến từ thiết bị nào. Chúng tôi chọn vài sóng, cộng chúng lại, rồi cộng thêm nhiễu cao khoảng 0,02. Cột đầu là hiệu đường đi, tính bằng micrômét, cột thứ hai là số đo. Những dòng đầu của tệp là:

```text
# computed for the lab of F5, Chapter 7: an interferometer that never existed, three lines and noise
path_um,reading
```

**Việc của bạn.**

1. **Lập kế hoạch.** Bước đo là bốn sóng của ánh sáng đỏ, $4 \times \qty{632.8}{nm} = \qty{2.5312}{µm}$. Hãy tính nửa nhịp đọc. Đến số sóng nào thì bạn còn tin được trục?
2. **Độ dài.** Bản ghi đi từ $-L$ đến $L$. Hãy tính $L$ theo xentimét. Ở nửa độ cao, một vạch rộng bao nhiêu với kết thúc gắt, và rộng bao nhiêu với cửa sổ Hann?
3. **Ba phổ.** Hãy chạy chương trình, hoặc lấy bảng số. Vẽ ba phổ trên giấy kẻ ô, cái này trên cái kia, từ 985 đến 1055 cm⁻¹.
4. **Đếm.** Đánh dấu mỗi chỗ mà bạn cho là một vạch. Bên cạnh mỗi dấu, viết "chắc" hoặc "không chắc".
5. **Nhìn vào chân.** Trong phổ thứ nhất, những con số nằm giữa 1020 và 1040 ở đâu ra? Bạn sẽ kiểm tra điều đó thế nào?
6. **Kết luận.** Viết cho mỗi phổ một câu: nó cho thấy gì và nó giấu gì.

:::

Còn đây là phần chương trình làm việc ấy. Hàm `Read` trả về bước đo và danh sách các số đo, rồi chương trình gọi `spectrum` ba lần.

```go file=examples/F5/cmd/07-record/main.go region=three
quarter := len(whole) / 4
spectrum("whole record, hard end", whole, step)
spectrum("half of it, hard end", whole[quarter:3*quarter], step)
spectrum("whole record, soft end", transform.Hann(whole), step)
```

Nửa bản ghi được cắt ở giữa ra, để cú vọt vẫn nằm trong đó. Hàm `spectrum` đổi số vòng thành số sóng: $j$ vòng trong một bản ghi dài $2L$ là $j/2L$ sóng trong một xentimét.

```go file=examples/F5/cmd/07-record/main.go region=spectrum
// spectrum prints the sizes between 970 and 1070 per centimetre.
// The highest of all is 100. The step is in centimetres.
func spectrum(name string, readings []float64, step float64) {
    fmt.Println(name)
    numbers := transform.Forward(transform.Numbers(readings))
    half := numbers[:len(numbers)/2] // the second half is a mirror
    highest := 0.0
    for _, number := range half {
        highest = max(highest, cmplx.Abs(number))
    }
    length := float64(len(readings)) * step
    for j, number := range half {
        wavenumber := float64(j) / length
        if wavenumber > 970 && wavenumber < 1070 {
            fmt.Printf("%7.1f %6.1f\n", wavenumber, 100*cmplx.Abs(number)/highest)
        }
    }
}
```

Đây là một phần những gì nó in ra, xếp cạnh nhau. Lệnh là `go run ./F5/cmd/07-record F5/data/07-three-lines.csv`.

| Số sóng, cm⁻¹ | Cả bản ghi, kết thúc gắt | Một nửa, kết thúc gắt | Cả bản ghi, kết thúc êm |
| --: | --: | --: | --: |
| 987,7 | 7,1 | 29,2 | 0,8 |
| 991,5 | 11,4 | | 2,7 |
| 995,4 | 22,6 | 60,4 | 21,7 |
| 999,2 | 89,5 | | 100,0 |
| 1003,1 | 100,0 | 100,0 | 91,2 |
| 1007,0 | 55,7 | | 30,8 |
| 1010,8 | 90,3 | 84,5 | 80,4 |
| 1014,7 | 81,2 | | 91,5 |
| 1018,5 | 18,3 | 59,0 | 20,7 |
| 1022,4 | 8,5 | | 2,5 |
| 1026,3 | 5,1 | 29,1 | 0,5 |
| 1030,1 | 3,1 | | 0,5 |
| 1034,0 | 2,5 | 19,7 | 0,2 |
| 1037,8 | 2,3 | | 1,5 |
| 1041,7 | 1,7 | 12,0 | 2,3 |
| 1045,5 | 0,3 | | 0,8 |
| 1049,4 | 0,3 | 11,8 | 0,1 |
| 1053,3 | 0,4 | | 0,1 |

## Bạn nên tìm thấy gì {#sec:fou-lab-answer}

Nửa nhịp đọc là $1/(2 \times \qty{2.5312e-4}{cm}) = \qty{1975}{cm^{-1}}$. Bản ghi có 1024 bước, tất cả dài 0,259 cm, nên $L = \qty{0.130}{cm}$. Một vạch rộng 4,7 cm⁻¹ với kết thúc gắt và 7,7 cm⁻¹ với cửa sổ Hann.

*Cả bản ghi, kết thúc gắt:* hai vạch, gần 1003 và gần 1011, hai bên là sườn dốc. *Một nửa bản ghi:* một ngọn đồi rộng. *Cả bản ghi, kết thúc êm:* hai vạch, và vạch thứ ba ở 1042, cao 2,3 phần trăm, trên đất bằng.

Chúng tôi đã đặt ba sóng vào bản ghi. Chúng có 1001, 1013 và 1041 sóng trên một xentimét, và độ cao là 1; 0,9 và 0,02. Vậy vạch thứ ba là thật. Với kết thúc gắt, chân của hai vạch mạnh nằm đè lên nó, và các con số cứ hạ từ 18 xuống 0,3 mà không có pic nào. Trong nửa bản ghi thì ngay cả hai vạch mạnh cũng nhập làm một. Chỉ có kết thúc êm cho thấy vạch thứ ba.

Làm sao bạn biết cái pic nhỏ ấy không phải là nhiễu? Hãy nhìn vào chỗ không có vạch nào. Dưới 900 và trên 1100, phổ thứ ba không bao giờ cao quá 0,44 phần trăm, còn cái pic thì cao 2,3. Tức là cao gấp năm lần. Với câu 5, một bản ghi dài hơn sẽ cho câu trả lời: chân thì xích lại gần vạch của chúng, còn vạch thật thì ở nguyên.

**Hãy nhìn cả chính mình.** Có phải bạn đánh dấu 1042 trong phổ thứ nhất sau khi đã thấy nó trong phổ thứ ba không? Tìm ra một vạch mà mình đã biết thì dễ lắm. Vì thế bước 4 đứng trước trang này.

**Không thành công?** Nếu chương trình của bạn tìm thấy các vạch ở gần 4000 chứ không gần 1000, thì bạn đã dùng bước một sóng của ánh sáng đỏ cho một tệp chỉ ghi mỗi bốn sóng một lần. Nếu phổ êm trông tệ hơn phổ gắt, hãy xem trọng số 1 có rơi vào chính giữa bản ghi không. Nếu chương trình dừng lại với một thông báo, thông báo ấy nói rõ ở dòng nào của tệp có con số nó không đọc được.

**Đổi một thứ.** Hãy làm trơn *bản ghi* bằng trung bình của năm điểm, rồi làm lại phổ. Mọi vạch sẽ ra sao? Nghĩ trước đã: từ số đo này đến số đo sau, một sóng có số sóng 1000 cm⁻¹ đi được một phần tư vòng, và trung bình của năm điểm liền nhau chỉ để lại một phần năm của nó.
