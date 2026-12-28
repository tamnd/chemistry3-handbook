---
title: Ba danh sách cho alanine
source: content/Q2-computational-chemistry/07-too-many-shapes/08-three-lists-for-alanine.md
source_hash: "d1a28a97"
translator: agent:vi-2026-12
reviewed_by: ""
---

**Một bài thực hành với số liệu có sẵn.** Bạn cần một chương trình bảng tính hoặc một máy tính bỏ túi. Bài này mất khoảng một giờ. Nếu thích, bạn có thể để chương trình ở cuối làm các phép tính.

## Câu hỏi

Ba phương pháp cho ba danh sách năng lượng của cùng một phân tử. Những câu nào về alanine đúng với từng danh sách trong cả ba?

::: lab lab:cnf-alanine-by-three (Cái gì còn đứng vững khi đổi phương pháp?) {kind=data data=alanine-shapes}

Bảng có các hình dạng của @sec:cnf-three-lists chia thành sáu họ. Cột số thứ nhất là năng lượng theo trường lực MMFF94. Cột thứ hai là năng lượng Gibbs ở 298 K theo GFN2-xTB. Cả hai do chúng tôi tự tính. Cột thứ ba là năng lượng Gibbs của nghiên cứu năm 2023 [@barone2023]. Nghiên cứu có nhiều chỗ xoắn nhỏ hơn danh sách của chúng tôi, nên ở đó một số họ có nhiều con số hơn.

| Họ | MMFF94, $E$ | GFN2-xTB, $G$ | Nghiên cứu, $G$ |
| --- | --- | --- | --- |
| I | 17,3 | 0,0 | 0,0 |
| II, cùng IIa | 0,0; 0,1 | 11,7; 13,7 | 2,9; 3,3 |
| III | 16,7 | 5,2 | 5,0 |
| I′ | 27,0 | 5,4 | 5,1; 5,5 |
| III′ | 21,4; 26,2 | 9,3; 12,6 | 7,6; 9,6 |
| phía xa, không được giữ | 41,7; 43,0 | 24,5; 32,4 | 20,1; 22,0; 24,4; 24,6 |

Ở họ cuối cùng, hydrogen của nhóm acid nằm ở phía xa, và không nitơ nào giữ nó. Mọi con số tính bằng kJ/mol phía trên hình dạng thấp nhất của cùng danh sách. Alanine không có cặp ảnh gương nào trong các hình dạng của nó, nên mỗi con số được tính một lần.

**Việc của bạn.**

1. *Đoán.* Trong mỗi danh sách, họ nào có phần lớn nhất?
2. *Tính* phần của mỗi họ ở 298 K. $RT$ là 2,479 kJ/mol. Cộng các phần của mọi con số trong một họ.
3. *Làm lại* cho 20 K, ở đó $RT$ là 0,166 kJ/mol. Dùng cùng các năng lượng ấy.
4. *Phán xét* năm câu sau với từng danh sách: đúng hay sai?

   - *(a)* Những hình dạng có hydrogen của nhóm acid ở phía xa mà không nitơ nào giữ thì không có mặt.
   - *(b)* Ở 298 K, hơn một nửa số phân tử thuộc họ I.
   - *(c)* Ở 298 K, họ III phổ biến hơn họ II.
   - *(d)* Ở 298 K, không một hình dạng riêng lẻ nào có hơn 90 phần trăm.
   - *(e)* Ở 20 K chỉ còn lại một họ.
5. *So* với phép đo: hai hình dạng được nhìn thấy trong chùm khí lạnh, I và IIa.

:::

## So sánh

Hãy làm phần của mình trước. Các phần tính bằng phần trăm.

| Họ | MMFF94 | GFN2-xTB | Nghiên cứu |
| --- | --- | --- | --- |
| I | 0,0 | 78,4 | 49,7 |
| II, cùng IIa | 99,8 | 1,0 | 28,7 |
| III | 0,1 | 9,6 | 6,7 |
| I′ | 0,0 | 8,7 | 11,6 |
| III′ | 0,0 | 2,3 | 3,3 |
| phía xa, không được giữ | 0,0 | 0,0 | 0,0 |

Ở 20 K, danh sách thứ nhất chỉ có họ II, và hai danh sách kia chỉ có hình dạng I.

Câu (a) đúng với từng danh sách. Câu (d) cũng vậy. Câu (b) đúng với GFN2-xTB, sai với MMFF94, còn với nghiên cứu thì không ai nói được: 49,7 gần một nửa đến mức một sai số nhỏ của một năng lượng là đủ để quyết định. Câu (c) đúng với GFN2-xTB và sai với hai danh sách kia.

Còn (e) đúng với từng danh sách, nhưng chùm khí có hai hình dạng. **Ba danh sách nhất trí với nhau, và phép đo thì không.** Cả ba danh sách đều giả định rằng các phân tử đạt cân bằng ở 20 K. Chúng không đạt, vì con đèo giữa I và IIa đã đóng (@sec:cnf-went). Các phương pháp nhất trí với nhau thì cũng không nói gì về một giả định mà chúng cùng có.

Thêm một bước nữa đưa bạn đến gần phép đo. Hãy để các họ III, I′ và III′ trượt vào I, như nghiên cứu nói. Với các con số của nó, khi ấy I có 71 phần trăm, và II có 29. Ước lượng từ các tín hiệu đo được là khoảng 80 phần trăm cho I.

## Cũng việc ấy, bằng một chương trình

Những dòng này làm các phép tính. Mỗi hình dạng có một năng lượng và số bản của nó. Chương trình tìm năng lượng thấp nhất trước, để không số mũ nào trở nên quá lớn.

```go file=examples/Q2/shapes/shapes.go region=shares
// Shape has an energy in kJ/mol and the number of its equal copies.
type Shape struct {
    Energy float64
    Copies float64
}

// Shares gives the share of each shape at the temperature t in kelvin.
func Shares(list []Shape, t float64) []float64 {
    lowest := math.Inf(1)
    for _, s := range list {
        lowest = math.Min(lowest, s.Energy)
    }
    total := 0.0
    shares := make([]float64, len(list))
    for i, s := range list {
        shares[i] = s.Copies * math.Exp(-(s.Energy-lowest)/(R*t))
        total += shares[i]
    }
    for i := range shares {
        shares[i] /= total
    }
    return shares
}
```

Nó đọc danh sách của chúng tôi và in ra các phần của chín hình dạng.

```text
$ go run ./Q2/cmd/07-shares
shape   MMFF94: 298 K   20 K   GFN2-xTB: 298 K   20 K
    1           51.1%  67.3%              0.7%   0.0%
    2           48.7%  32.7%              0.3%   0.0%
    3            0.1%   0.0%              9.6%   0.0%
    4            0.0%   0.0%             78.4% 100.0%
    5            0.0%   0.0%              0.5%   0.0%
    7            0.0%   0.0%              1.8%   0.0%
    8            0.0%   0.0%              8.7%   0.0%
    9            0.0%   0.0%              0.0%   0.0%
   10            0.0%   0.0%              0.0%   0.0%
```

Hình dạng 4 là hình dạng I, còn các hình dạng 1 và 2 là họ II. Trường lực đặt hình dạng 4 cao đến mức nó không hề xuất hiện.
