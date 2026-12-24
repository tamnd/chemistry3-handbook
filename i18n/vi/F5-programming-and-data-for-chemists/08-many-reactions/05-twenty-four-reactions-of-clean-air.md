---
title: Hai mươi bốn phản ứng của không khí sạch
source: content/F5-programming-and-data-for-chemists/08-many-reactions/05-twenty-four-reactions-of-clean-air.md
source_hash: 12fd16e6
translator: agent:vi-2026-12
reviewed_by: ""
---

Không khí trên một đồng cỏ có vẻ là chất buồn tẻ nhất trên đời. Nitrogen, oxygen, một ít nước. Nhưng Mặt Trời chiếu vào nó, và ánh sáng bẻ gãy vài phân tử. Có những mảnh sống chưa đến một giây, vậy mà chúng làm biến đổi mọi thứ con người và cây cối thải lên. Không ai vẽ được đường cong của những mảnh ấy bằng bút chì. Ta thì có một chương trình nhận danh sách.

## Danh sách lấy từ ba bài báo {#sec:mny-air-list}

Hai trong số các bài báo ta dùng chỉ làm đúng một loại việc. Các tác giả gom mọi phép đo của một phản ứng lại, so chúng với nhau, rồi đề nghị một hằng số tốc độ [@atkinson2004; @atkinson2006]. Bài thứ ba cho những giai đoạn cần ánh sáng, với bầu trời quang đãng ngày mồng một tháng bảy ở 45 độ vĩ bắc [@saunders2003]. Ta chọn từ đó 24 giai đoạn. Đây là chín:

```text
O3 -> O* + O2 ; sun 6.073e-5 1.743 0.474
NO2 -> NO + O ; sun 1.165e-2 0.244 0.267
O* + H2O -> HO + HO ; 2.2e-10
O + O2 + N2 -> O3 + N2 ; 5.6e-34
HO + CO -> H + CO2 ; 2.1e-13
HO + CH4 -> CH3 + H2O ; 6.4e-15
HO2 + NO -> HO + NO2 ; 8.8e-12
NO + O3 -> NO2 + O2 ; 1.8e-14
HO + NO2 -> HNO3 ; 1.0e-11
```

Hãy đọc chúng như một câu chuyện. Ánh sáng bẻ gãy ozone, và một mảnh là nguyên tử oxygen có thêm năng lượng, viết là `O*`. Phần lớn các nguyên tử ấy va vào nitrogen hay oxygen rồi mất phần năng lượng đó. Một số ít gặp một phân tử nước, và thế là có hai HO. Mảnh nhỏ này tấn công gần như mọi thứ có thể nhường một nguyên tử hydrogen, và cả carbon monoxide. Những gì nó để lại thì phản ứng với oxygen, và HO quay trở lại qua đường $\ce{HO2}$ và NO (@fig:mny-air-network).

::: figure fig:mny-air-network {fig=f5-08-air-as-a-network width=1}
Danh sách vẽ thành bản đồ. Các đường màu cam cần ánh sáng. Những mảnh sống ngắn nằm giữa hai ô thì không vẽ, và nitrogen, oxygen, nước cũng vậy.
:::

Bây giờ các lượng là số hạt trong một xentimét khối, và các hằng số hợp với đơn vị ấy. Một xentimét khối không khí có $2{,}43 \times 10^{19}$ hạt ở 25 °C và 1 bar. Ta bắt đầu lúc nửa đêm. Cứ mỗi nghìn triệu hạt thì có 30 hạt ozone, 100 carbon monoxide, 1800 methane, 0,2 formaldehyde, HCHO, và 0,1 $\ce{NO2}$. Đó là những tỉ lệ mà bài báo thứ ba dùng cho không khí sạch bao quanh mô hình của mình.

Đây là phép tính xem ánh nắng làm gì với không khí sạch. Chương này không có danh sách nào cho một hỗn hợp có thể phản ứng mất kiểm soát, không có cách điều chế khí nào, và không có hỗn hợp nào trong bình.

## Một ngày có Mặt Trời {#sec:mny-air-day}

Năm hằng số thay đổi theo giờ. Chữ `sun` trong danh sách nói điều đó, và ba con số đứng sau nó là $l$, $m$ và $n$ trong công thức của bài báo:
$$ k = l\, x^m\, \mathrm{e}^{-n/x}. $$ {#eq:mny-sun}
Ở đây $x$ cho biết Mặt Trời đứng cao bao nhiêu. Nó bằng 1 khi Mặt Trời ở đỉnh đầu và bằng 0 ở chân trời. Về chiều, $x$ nhỏ đi, $n/x$ lớn lên, và ánh sáng tắt nhanh, vì nó phải đi một đoạn dài trong không khí.

```go file=examples/F5/network/rate.go region=light
// Light gives the same list for a sun that stands high (1, overhead) or low (near 0).
// At 0 and below the horizon no step gets light.
func (n Network) Light(high float64) Network {
    k := make([]float64, len(n.K))
    copy(k, n.K)
    for j, s := range n.Sun {
        if len(s) == 3 && high > 0 {
            k[j] = s[0] * math.Pow(high, s[1]) * math.Exp(-s[2]/high)
        }
    }
    n.K = k
    return n
}
```

`Rates` và `Slopes` vẫn như cũ. Cứ năm phút, chương trình đặt Mặt Trời vào chỗ mới, tính các hằng số cho chỗ ấy, rồi đi tiếp với độ dài của bước mà nó đã tìm được. Dung sai là $10^{-4}$.

```text
go run ./F5/cmd/08-air
```

```text
hour       O3       NO      NO2       HO      HO2     HCHO
   0 7.29e+11 0.00e+00 2.43e+09 0.00e+00 0.00e+00 4.86e+09
   3 7.29e+11 0.00e+00 2.43e+09 0.00e+00 0.00e+00 4.86e+09
   6 7.30e+11 4.37e+08 1.98e+09 7.03e+05 9.19e+07 4.85e+09
   9 7.42e+11 5.29e+08 1.34e+09 5.48e+06 4.46e+08 7.16e+09
  12 7.50e+11 3.22e+08 7.97e+08 7.08e+06 5.68e+08 7.40e+09
  15 7.46e+11 1.96e+08 5.10e+08 4.34e+06 4.31e+08 6.05e+09
  18 7.43e+11 1.04e+08 4.82e+08 6.36e+05 1.36e+08 5.42e+09
  21 7.43e+11 4.69e-28 5.80e+08 1.11e+02 6.15e+04 5.40e+09
  24 7.43e+11 5.14e-93 5.80e+08 5.64e-03 3.13e+00 5.40e+09
10553 steps, 1103 refused
```

Trước lúc Mặt Trời mọc, không có gì thay đổi. Rồi ánh sáng làm ra NO từ $\ce{NO2}$, và HO bám theo Mặt Trời như một cái bóng. Giữa trưa, trong mỗi xentimét khối có 7 triệu HO. Nghe thì đông, nhưng đó là một hạt trong ba triệu triệu hạt. Chiều đến, HO nhạt dần theo ánh sáng. Formaldehyde, thứ mà HO làm ra từ methane, thì còn lại suốt đêm, vì trong danh sách của ta không có gì lấy nó đi trong bóng tối.

::: figure fig:mny-day {fig=f5-08-one-day-in-the-air width=1}
Bốn trong 23 chất, trong một ngày tính trên máy. Không có phép đo nào đứng sau những đường cong này.
:::

Hãy nhìn NO ở dòng cuối: $5 \times 10^{-93}$ hạt trong một xentimét khối. Cả Trái Đất không có đủ không khí để chứa một hạt như thế. Còn chương trình thứ hai của ta, đi qua danh sách ấy bằng một lối khác, in ra $6 \times 10^{-80}$ ở chỗ đó. Cả hai đều đúng trong mức ta đã xin, vì mức sàn của dung sai là một phần triệu hạt. Dưới mức sàn, các chữ số không có nghĩa gì, và nồng độ còn mất nghĩa sớm hơn nữa, khi chỉ còn chưa đến một hạt.

::: figure fig:mny-powers {fig=f5-08-twenty-powers-of-ten width=1}
Mười chín chất của danh sách lúc giữa trưa. Từ O* đến oxygen là một thừa số $10^{20}$.
:::

Vì sao ta cần mọi công cụ của chương này? Mỗi giây, năng lượng của O* bị lấy đi $7 \times 10^8$ lần. Vì thế một bước Euler không được dài quá $3 \times 10^{-9}$ s, và một ngày sẽ mất 30 triệu triệu bước. Chương trình của ta đã thử 11 656 bước, tính cả những bước bị từ chối. Đó là khoảng 40 bước cho mỗi chỗ đứng của Mặt Trời.

## Con số nào nên đo cho tốt hơn? {#sec:mny-air-weigh}

Bạn có thể hỏi mô hình một câu mà bạn không hỏi không khí được. Nếu *hằng số này* lớn hơn 10 phần trăm thì sao? Chương trình `08-weigh` lần lượt làm cho từng hằng số lớn thêm một phần mười, và mỗi lần tính lại cả buổi sáng.

::: figure fig:mny-which {fig=f5-08-which-step-matters width=1 interactive=which-step-matters}
HO lúc giữa trưa đáp lại ra sao khi một hằng số tăng 10 phần trăm. Trên trang web, bạn chọn được giai đoạn và xem cả ozone lẫn formaldehyde.
:::

Vài giai đoạn quyết định gần như tất cả (@fig:mny-which). Giai đoạn 1 là ánh sáng chiếu vào ozone, và giai đoạn 8 là O* với nước. Thêm 10 phần trăm cho giai đoạn nào trong hai giai đoạn ấy thì HO cũng tăng hơn 5 phần trăm. Có bảy giai đoạn chỉ làm nó thay đổi chưa đến một phần mười của một phần trăm, mặc dù vài giai đoạn trong đó thuộc loại nhanh nhất. H gặp oxygen nhanh đến nỗi nhanh thêm một phần mười cũng chẳng để làm gì: đằng nào thì mọi H cũng đi đường ấy. Một giai đoạn nhanh mà không có đối thủ thì không quyết định gì cả. Nhà hoá học đọc hình này sẽ biết nên đo lại hằng số nào.

## Điều mà không bài kiểm thử nào thấy được {#sec:mny-air-blind}

Danh sách có làm mất nguyên tử không? @law:mny-atoms-stay cho một bài kiểm thử chẳng cần chạy gì cả. Với mỗi giai đoạn, chương trình đếm nguyên tử ở hai vế, bằng bộ đọc công thức của Chương 1:

```go file=examples/F5/network/air.go region=atoms
// Atoms counts the atoms that step j makes out of nothing (more than zero)
// or loses (less than zero).
// A balanced step gives an empty map.
func (n Network) Atoms(j int) (map[string]float64, error) {
    sum := map[string]float64{}
    for i, change := range n.Change[j] {
        if change == 0 {
            continue
        }
        name := strings.TrimRight(n.Names[i], "*") // O* is an O
        atoms, err := formula.Parse(name)
        if err != nil {
            return nil, fmt.Errorf("step %d, %s: %w", j+1, name, err)
        }
        for element, count := range atoms {
            sum[element] += change * float64(count)
            if sum[element] == 0 {
                delete(sum, element)
            }
        }
    }
    return sum, nil
}
```

```text
go run ./F5/cmd/08-atoms ../data/F5/clean-air-24/extract/steps.txt
```

```text
24 of 24 steps are balanced
```

**Làm hỏng nó.** Ở giai đoạn 18, `CH3O2 + NO -> CH3O + NO2`, hãy gạch bỏ $\ce{NO2}$. Cái ngày ấy vẫn chạy, mọi đường cong đều trơn, và không lượng nào âm. Nhưng hãy cộng nitrogen trong các chất vết lại (@fig:mny-atoms). Trong lượt chạy có lỗi, nó tan dần suốt buổi sáng, và đến mười giờ thì 95 phần trăm đã biến mất. Đó là loại lỗi mà bài kiểm thử đếm nguyên tử tìm ra. Nó sẽ không bao giờ tìm ra một hằng số sai.

::: figure fig:mny-atoms {fig=f5-08-atoms-counted width=1}
Toàn bộ nguyên tử nitrogen trong các chất vết, với danh sách đã cân bằng và với danh sách quên một $\ce{NO2}$.
:::

Và có một lỗi mà không bài kiểm thử nào tìm ra, dù bạn làm gì với chương trình đi nữa.

::: misconception mis:mny-model-is-air (Mô hình cho thấy điều đang xảy ra)
Các đường cong của @sec:mny-air-day trông như một phép đo. Mọi nguyên tử đều còn, một chương trình thứ hai với phương pháp khác cho đúng những con số ấy, và các hằng số là những hằng số tốt nhất ta có. Vậy đó là điều đang xảy ra trong không khí?

::: figure fig:mny-only-list {fig=f5-08-model-knows-only-its-list width=1}
Một giai đoạn không ai viết vào thì không để lại dấu vết nào trong kết quả in ra.
:::

Đó là điều sẽ xảy ra nếu chỉ có 24 giai đoạn này. Ta đã bỏ ra ngoài mưa, gió, mặt đất và tất cả những gì cây cối toả ra. Ta đã bỏ mọi phân tử lớn hơn có carbon, và cả cách mà chính HO lấy ozone đi. Bài báo thứ ba nói về một danh sách có hàng nghìn giai đoạn. Không tổng nào và không dung sai nào cho bạn biết còn thiếu gì. Muốn biết thì phải ra ngoài mà đo. Chỗ nào không khí không khớp với danh sách, chỗ ấy có điều để tìm.

Chúng tôi chưa đọc nghiên cứu nào về ý này. Bạn hãy tự hỏi mình đã gặp nó bao nhiêu lần.
:::

::: figure fig:mny-check-air {fig=f5-08-check-air width=1}
Dùng cho phần tự kiểm tra: ba chất trong bảng, mỗi chất chia cho giá trị lớn nhất của chính nó.
:::

::: check chk:twenty-four-reactions-of-clean-air
1. P, Q và R trong @fig:mny-check-air là NO, HO và HCHO. Đường nào là chất nào? Hãy nêu lí do cho từng đường.
2. Mặt Trời ở $x = 0{,}5$. Hằng số của `NO2 -> NO + O` lớn bao nhiêu, và một $\ce{NO2}$ tiêu biểu sống bao lâu dưới ánh sáng ấy?
3. Có người lỡ tay nhân đôi hằng số của `HO + CO`. Bài kiểm thử nào của ta tìm ra chuyện đó?
4. Hãy kể một thứ bạn phải thêm vào danh sách trước khi so nó với không khí của một thành phố.
:::
