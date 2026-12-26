---
title: Một pic có đuôi
source: content/F5-programming-and-data-for-chemists/06-peaks/04-a-peak-with-a-tail.md
source_hash: b054cb47
translator: agent:vi-2026-12
reviewed_by: ""
---

Một lớp học đi xuyên qua khu chợ. Ở cổng vào, cả lớp đi cùng nhau. Ở cổng ra, phần lớn các em ra thành một tốp, rồi sau đó rất lâu vẫn còn lác đác, chỗ này một em, chỗ kia hai em. Các em ấy đã dừng lại ở quầy kẹo. Chẳng em nào nhờ thế mà ra sớm hơn. Lớp học có một cái đuôi, và đuôi thì lúc nào cũng ở phía sau.

Nhiều pic trông như thế. Trong cột, phần lớn chỗ trên các hạt chỉ giữ một phân tử trong chốc lát. Một vài chỗ giữ nó lâu hơn nhiều. Phân tử nào gặp phải chỗ như vậy thì đến muộn, và không phân tử nào đến sớm hơn.

::: figure fig:pks-tail-from {fig=f5-06-where-a-tail-comes-from width=1}
Các phân tử trong cột, vẽ to hơn thật rất nhiều và ít hơn thật rất nhiều. Có những chỗ trên hạt giữ một phân tử lâu hơn. Những phân tử gặp phải chúng ra sau cùng.
:::

## Nửa trước và nửa sau {#sec:pks-halves}

Một cái chuông giống nhau ở hai bên đỉnh. Muốn nói một pic khác điều đó bao nhiêu, các nhà hoá học so hai nửa của nó ở gần mặt đất.

::: definition def:pks-asymmetry (Độ bất đối xứng của pic) {lean="none: một định nghĩa, không có gì để chứng minh"}
Hãy kẻ một vạch ngang ở một phần mười độ cao của pic. **Độ bất đối xứng của pic** là đoạn vạch nằm sau đỉnh chia cho đoạn nằm trước đỉnh:
$$ A_\mathrm{s} = \frac{b}{a}. $$
:::

::: figure fig:pks-front-back {fig=f5-06-front-and-back width=1}
Hai nửa ở một phần mười độ cao. Với pic này, độ bất đối xứng là 2,06.
:::

Một cái chuông có độ bất đối xứng bằng 1. Trên 1 thì pic có đuôi, dưới 1 thì sườn trước của nó thoai thoải. Còn có những con số khác mang tên gần giống, đo ở một phần hai mươi độ cao hoặc ghép lại theo cách khác. Vì thế hãy ghi rõ bạn đã dùng số nào.

Làm bằng tay thì bạn cần một cái thước. Chương trình thì đi bộ. Nó bắt đầu ở số đo cao nhất và đi xuống sườn trước cho đến khi tín hiệu thấp hơn vạch ngang. Lúc ấy nó đứng giữa hai số đo, và nó lấy vị trí trên đoạn thẳng nối hai số đo ấy. Rồi nó làm y như vậy ở phía sau.

```go file=examples/F5/peaks/tail.go region=halves
// Halves gives the front half and the back half of a peak at a share of its height.
// Asymmetry is the back half over the front half, at the share 0.1.
func Halves(x, y []float64, from, to, share float64, floor Floor) (float64, float64, error) {
    top, err := topReading(x, y, from, to, floor)
    if err != nil {
        return 0, 0, err
    }
    above := func(i int) float64 { return y[i] - floor(x[i]) }
    level := share * above(top)
    i := top
    for i > 0 && x[i] > from && above(i) > level {
        i-- // down the front
    }
    j := top
    for j < len(x)-1 && x[j] < to && above(j) > level {
        j++ // down the back
    }
    if above(i) > level || above(j) > level {
        return 0, 0, fmt.Errorf("the signal does not fall to %v of the height on both sides", share)
    }
    front := x[i] + (x[i+1]-x[i])*(level-above(i))/(above(i+1)-above(i))
    back := x[j] - (x[j]-x[j-1])*(level-above(j))/(above(j-1)-above(j))
    return x[top] - front, back - x[top], nil
}
```

`topReading` không in ra ở đây. Đó là một hàm nhỏ tìm số thứ tự của số đo cao nhất giữa hai giới hạn. Hãy thử đi bộ như vậy trên bảy số đo ở @sec:pks-seven. Một phần mười độ cao là 10 mV. Trên đường đi xuống sườn trước, 14 còn ở trên và 1 đã ở dưới. Vậy vị trí ấy nằm giữa 0 và 2 s, ở $2 \times 9/13$ = 1,4 s. Đỉnh ở 6 s, nên nửa trước dài 4,6 s. Nửa sau cũng vậy.

## Cái đuôi làm gì với các con số {#sec:pks-tail-numbers}

Muốn biết con số nào đáng tin, ta cần những pic đã biết sự thật. Lấy một cái chuông có độ rộng $\sigma$, và cho mỗi phần của nó đến muộn đi một thời gian chờ. Lần chờ ngắn thì nhiều, lần chờ dài thì hiếm: cứ dài thêm một khoảng $\tau$ thì số lần chờ còn lại $1/\mathrm{e}$. Kết quả là một cái chuông có đuôi. Các nhà hoá học hay dùng hình dạng này cho các cột [@wikipediaexgaussian2026].

::: figure fig:pks-grow {fig=f5-06-grow-a-tail width=1 interactive=grow-a-tail}
Một diện tích, với cái đuôi dài dần. Trong hình, $\tau = \sigma$. Cái chuông vẽ đứt nét có cùng diện tích và không có đuôi. Trên trang web, bạn kéo cho đuôi dài ra rồi đọc vị trí đỉnh, độ cao, độ bất đối xứng và diện tích.
:::

::: example ex:pks-tail (Con số nào đáng tin?)
Diện tích lúc nào cũng là 100, và $\sigma$ là 1. Chương trình cho pic một cái đuôi dài dần rồi đo nó. "Height x width" (độ cao nhân độ rộng) là cách nhanh để có diện tích mà không cần dải: $1{,}0645\,h\,w_{1/2}$, với độ rộng ở nửa độ cao, đúng cho một cái chuông (@der:are-gauss).

```text
$ go run ./F5/cmd/06-tail
tail   top at   height   asymmetry   height x width   area
   0     0.00    39.89        1.00            100.0  100.0
 0.5     0.43    36.40        1.09             99.2  100.0
   1     0.70    31.28        1.36             96.3  100.0
   2     1.02    23.76        2.06             90.7  100.0
   3     1.21    19.06        2.77             87.3  100.0
```

Khi $\tau = 2\sigma$, độ cao đã mất 40 phần trăm, và cách nhanh hụt 9 phần trăm. Các dải thì chẳng quan tâm đến hình dạng. Lần nào chúng cũng cho 100.
:::

Đỉnh cũng dời chỗ. Không có gì ở chất ấy thay đổi, vậy mà pic có vẻ đến muộn hơn, muộn 0,7 $\sigma$ khi $\tau = \sigma$. Nếu bạn nhận ra một chất nhờ thời điểm của đỉnh, thì một cái cột đang già đi sẽ làm bạn nhầm.

::: figure fig:pks-top-moves {fig=f5-06-top-moves width=1}
Vị trí của đỉnh theo độ dài của đuôi. Ở bên phải, các đỉnh nằm trên cái chuông cũ: một pic có đuôi có đỉnh đúng ở chỗ nó cắt cái chuông không đuôi.
:::

::: figure fig:pks-height-or-area {fig=f5-06-height-or-area width=1}
Năm pic có cùng một lượng chất. Pic sau rộng hơn pic trước. Độ cao giảm từ 39,9 xuống 16,0, còn diện tích nào cũng là 100.
:::

Vậy sao người ta vẫn dùng độ cao? Độ cao chỉ cần một số đo và gần như không cần giới hạn. Với một pic nhỏ đứng sát một pic lớn, độ cao thường bị hại ít hơn diện tích, vì pic bên cạnh với tới đỉnh ít hơn với tới chân. Dùng độ cao là công bằng nếu hình dạng ở mẫu và ở các dung dịch chuẩn như nhau. Khi đó tỉ số giữa độ cao và diện tích như nhau, và nó tự triệt tiêu. Vậy quy tắc không phải là "diện tích tốt, độ cao xấu". Quy tắc là thế này: diện tích tha thứ cho hình dạng thay đổi, còn độ cao tha thứ cho cái nền dở và pic đứng gần.

## Chỗ cho cái đuôi {#sec:pks-tail-limits}

Diện tích chỉ đáng tin nếu tất cả nằm giữa hai giới hạn. Cái đuôi cần chỗ.

| $\tau$ | từ $3\sigma$ trước đỉnh đến $3\sigma$ sau đỉnh | đến $6\sigma$ sau đỉnh | đạt 99 phần trăm ở |
| ---- | ------ | ---- | ---- |
| 0,5 $\sigma$ | 99,1 % | 99,8 % | 2,8 $\sigma$ |
| 1 $\sigma$ | 95,6 % | 99,5 % | 4,4 $\sigma$ |
| 2 $\sigma$ | 84,4 % | 96,2 % | 8,4 $\sigma$ |
| 3 $\sigma$ | 73,6 % | 90,0 % | 12,8 $\sigma$ |

Và bây giờ hai sai số của chương này cùng ra tay. Nếu bạn dừng ở $3\sigma$ sau đỉnh rồi kẻ ở đó một nền thẳng nối hai chân, thì cái đuôi có $\tau = 2\sigma$ để lại cho bạn 59 phần trăm. Giới hạn cắt mất cái đuôi, còn nền lấy mất phần đứng trên nó.

::: pitfall pit:pks-limits-by-eye (Đuôi mỏng nên chẳng đáng bao nhiêu)
Cái đuôi thì thấp, và mắt bảo rằng trong đó hầu như không có gì. Nhưng nó dài. Khi $\tau = 2\sigma$, phần nằm sau đỉnh hơn $3\sigma$ không chỗ nào cao hơn một phần ba đỉnh, mà chứa 15 phần trăm diện tích.
:::

Hãy nhìn lại mẫu trắng trong @fig:pks-without-sample. Đuôi cũng có thể đến từ một thứ không phải chất của bạn. Khi ấy nới rộng thêm chỉ đem về nhiều thứ kia hơn. Muốn quyết định, hãy nhìn vào một mẫu trắng, đừng nhìn vào độ dài của đuôi.

::: figure fig:pks-check-tail {fig=f5-06-check-tail width=1}
Dùng cho phần tự kiểm tra: một pic trên giấy kẻ ô, với một vạch ở một phần mười độ cao.
:::

::: check chk:a-peak-with-a-tail
1. Hãy đọc độ bất đối xứng của pic trong @fig:pks-check-tail.
2. Một cái cột già đi, và mọi pic mọc đuôi dài hơn. Nếu hai giới hạn đủ rộng thì cái nào giữ nguyên: thời điểm của đỉnh, độ cao, diện tích?
3. Pic của mẫu và pic của các dung dịch chuẩn có cùng hình dạng. Có một pic khác đứng gần. Bạn lấy độ cao hay diện tích?
4. Giả sử những chỗ dính là thứ duy nhất làm hỏng hình dạng. Khi đó có thể có pic với sườn trước thoai thoải mà không có đuôi không? Hãy nêu lí do.
:::
