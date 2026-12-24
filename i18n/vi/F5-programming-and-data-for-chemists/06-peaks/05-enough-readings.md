---
title: Đủ số đo
source: content/F5-programming-and-data-for-chemists/06-peaks/05-enough-readings.md
source_hash: 1e00e703
translator: agent:vi-2026-12
reviewed_by: ""
---

Mưa rơi trên mái nhà, và mỗi giờ bạn nhìn ra cửa sổ một lần. Nếu trời mưa cả ngày thì bạn sẽ biết. Một trận mưa rào mười phút thì nhiều khả năng qua đi lúc bạn không nhìn, còn nếu tình cờ bạn thấy nó, bạn có thể tưởng trời đã mưa một tiếng. Giữa hai lần nhìn, bạn không biết gì cả. Phải nhìn một pic dày đến đâu?

## Bước đo {#sec:pks-step}

Khoảng thời gian giữa hai số đo liền nhau gọi là *bước đo*, nói gọn là bước.

::: figure fig:pks-readings-on {fig=f5-06-readings-on-a-peak width=1}
Một pic với 20, 6 và 3 số đo từ −3 đến +3 $\sigma$. Nóc thẳng của các dải là hình ảnh mà chương trình có về pic.
:::

Với 20 số đo, các dải đi sát đường cong. Với 6 số đo, các nóc nghiêng để hở, và ở đỉnh thì thiếu một mảnh. Bạn sẽ đoán rằng diện tích nhỏ hơn vài phần trăm. Không phải. Ở hai sườn bên dưới, chỗ đường cong lõm, các nóc thẳng nằm trên nó, và ở đó các dải lại thừa. Với một cái chuông, hai sai số gần như triệt tiêu hẳn.

Gần như, và chỉ đến một mức nào đó. Khi bước rộng thì số đo đầu tiên rơi vào đâu trở nên quan trọng. Nó có thể trúng đỉnh hoặc trượt, và bạn không chọn được.

::: figure fig:pks-slide {fig=f5-06-slide-the-readings width=1}
Một bước 2,5 $\sigma$, với số đo đầu tiên ở năm chỗ. Năm diện tích đi từ 91,5 đến 108,5 phần trăm của diện tích thật.
:::

Vì vậy ta hỏi về trường hợp xấu nhất. Chương trình thử 200 chỗ cho số đo đầu tiên và giữ lại sai số lớn nhất.

```go file=examples/F5/peaks/plan.go region=worst
// Worst gives the largest error of the area of a bell, as a share, for readings with
// this step. The width of the bell is 1, and the first reading comes at 200 places.
func Worst(step float64) (float64, error) {
    largest := 0.0
    exact := math.Sqrt(2 * math.Pi)
    for k := range 200 {
        x := Times(-10*step+float64(k)*step/200, 10*step+step, step)
        area, err := Area(x, Sum(x, Bell(1, 0, 1)), x[0], x[len(x)-1], Level(0))
        if err != nil {
            return 0, err
        }
        largest = max(largest, math.Abs(area/exact-1))
    }
    return largest, nil
}
```

::: example ex:pks-step (Sai số xấu nhất của một bước)
Bước tính theo đơn vị $\sigma$.

```text
$ go run ./F5/cmd/06-step
step in sigma   worst error of the area
            1   0.00 %
          1.5   0.03 %
            2   1.44 %
          2.5   8.50 %
            3   22.34 %
```

Mỗi $\sigma$ một số đo là thừa đủ, và mỗi $2\sigma$ một số đo thì xấu nhất cũng chỉ mất 1,4 phần trăm. Sau đó sai số lớn lên rất nhanh. Một pic từ chân này đến chân kia rộng khoảng $6\sigma$. Vậy sáu số đo trên cả pic là đủ cho diện tích, nếu pic là một cái chuông và nếu không có nhiễu.
:::

::: figure fig:pks-error-step {fig=f5-06-error-against-step width=1}
Sai số xấu nhất của diện tích theo bước. Mỗi vạch trên trục đứng bằng một phần mười vạch ngay trên nó. Từ 2 xuống 1 $\sigma$, sai số giảm gần ba triệu lần.
:::

Vậy vì sao phần lớn chương trình lấy 10 đến 20 số đo? Diện tích không cần đến chừng ấy. Mọi thứ còn lại thì cần. Với sáu số đo, số đo cao nhất có thể trượt đỉnh nửa $\sigma$, và ở đó cái chuông thấp hơn 12 phần trăm. Độ cao, thời điểm của đỉnh, độ bất đối xứng và thung lũng đều cần đến hình dạng. Và phải *nhìn thấy* cái đuôi hay pic thứ hai thì mới xử lí được nó.

Một quy tắc để lên kế hoạch: hãy tìm pic hẹp nhất mà bạn quan tâm, đo độ rộng của nó ở nửa độ cao, và lấy ít nhất năm số đo trong độ rộng ấy. Đó là một bước dài $0{,}5\sigma$.

## Nhiễu trong các dải {#sec:pks-strip-noise}

Số đo nào cũng rung một chút. Vậy tổng của các dải rung bao nhiêu?

::: derivation der:pks-noise-of-an-area (Nhiễu của một tổng các dải)
Giữa hai giới hạn có $N$ số đo với bước $\Delta$. Trong tổng các dải, mỗi số đo có mặt ở hai dải, mỗi dải một nửa bước, nên nó được tính với trọng số $\Delta$. Số đo đầu và số đo cuối chỉ có một dải và được tính với $\Delta/2$.

Mỗi số đo có độ không đảm bảo chuẩn $u$, và các số đo rung độc lập với nhau. Khi đó các bình phương cộng lại. Với nhiều số đo, hai đầu không đáng kể, và
$$ u_\text{strips} = \sqrt{N}\,\Delta\,u. $$

Thời gian giữa hai giới hạn là $W = N\Delta$. Thay $\Delta = W/N$ vào, ta được
$$ u_\text{strips} = \frac{W u}{\sqrt{N}}. $$

Cửa sổ rộng hơn thì xấu đi. Nhiều số đo hơn trong cùng một cửa sổ thì tốt lên, theo căn bậc hai, như ở @law:sca-mean-of-many.
:::

Hãy nhìn dạng thứ nhất và diện tích của một cái chuông, $2{,}507\,h\sigma$. Với $W = 6\sigma$, bước $0{,}2\sigma$ và nhiễu bằng 1 phần trăm độ cao, ta có 30 dải. Độ không đảm bảo là $\sqrt{30} \times 0{,}2 \times 0{,}01\,h\sigma = 0{,}011\,h\sigma$, tức 0,44 phần trăm diện tích. Chương trình bên dưới được 0,43, vì nó tính hai đầu với nửa bước. Diện tích tốt hơn từng số đo của nó.

```go file=examples/F5/peaks/plan.go region=noise
// Noise gives the standard uncertainty of an area when each reading has the
// standard uncertainty u, and the floor is known.
func Noise(x []float64, from, to, u float64) float64 {
    weight := map[int]float64{} // how much time each reading stands for
    for i := 1; i < len(x); i++ {
        middle := (x[i-1] + x[i]) / 2
        if middle < from || middle > to {
            continue
        }
        weight[i-1] = weight[i-1] + (x[i]-x[i-1])/2
        weight[i] = weight[i] + (x[i]-x[i-1])/2
    }
    squares := 0.0
    for _, w := range weight {
        squares = squares + w*w*u*u
    }
    return math.Sqrt(squares)
}
```

Đây là phần dẫn ra ở trên, viết bằng Go: trước hết là trọng số của mỗi số đo, rồi tổng của các bình phương. Nó cũng chạy đúng khi các bước không đều.

Nhưng ta đã quên một thứ, mà lại là phần lớn hơn. Nền cũng làm từ các số đo.

::: example ex:pks-noise (Cái nền trên hai chân)
Nền là một vạch thẳng nối hai chân. Nếu mỗi chân là một số đo, thì điểm giữa của vạch có độ không đảm bảo $u/\sqrt2$. Sai số này như nhau cho mọi dải. Nó không triệt tiêu, và nó được tính trên cả bề rộng: $W u/\sqrt2$. Nếu mỗi chân là trung bình của mười số đo, thì nó là $W u/\sqrt{20}$.

```text
$ go run ./F5/cmd/06-noise
step   strips   floor from 1 reading at each foot   from 10
0.05   0.22 %             1.71 %                   0.58 %
 0.1   0.31 %             1.72 %                   0.62 %
 0.2   0.43 %             1.75 %                   0.69 %
 0.5   0.68 %             1.82 %                   0.86 %
   1   0.94 %             1.93 %                   1.08 %
```

Với bước 0,2 $\sigma$, các dải cho 0,43 phần trăm. Với cái nền đặt trên hai số đo, diện tích có 1,75 phần trăm, gấp bốn lần.
:::

Giờ bạn thấy vì sao lấy mãi thêm số đo trên pic cũng không ích gì. Cột thứ nhất giảm, còn cột thứ hai gần như đứng nguyên. Mười số đo yên tĩnh ở mỗi chân giúp cho diện tích nhiều hơn là lấy gấp mười lần số đo ở trên đỉnh.

::: figure fig:pks-noise-strips {fig=f5-06-noise-in-strips width=1}
Hai mươi bản ghi có nhiễu của cùng một pic, và diện tích của chúng khi đã biết nền. Nhiễu bằng 1 phần trăm độ cao, nên bạn thấy nó như một nét vẽ sần sùi. Các diện tích tản mát chưa đến nửa phần trăm. Các bản ghi này do máy tính tính ra.
:::

::: misconception mis:pks-smooth-first (Làm trơn trước thì diện tích tốt hơn)
*Ý nghĩ:* nhiễu làm hỏng diện tích. Vậy hãy lọc nhiễu đi, và diện tích sẽ tốt lên.

*Sự thật:* tổng của các dải vốn đã là một trung bình, và nhiễu triệt tiêu ở trong đó. Lấy trung bình trượt qua chín số đo, với một pic có $\sigma$ = 5 số đo, thì diện tích vẫn như cũ. Nó lấy mất 12 phần trăm độ cao và làm pic rộng thêm 14 phần trăm (@sec:pks-strip-noise). Nó có thể lấp mất thung lũng bên cạnh. Hãy làm trơn một bản sao cho mắt nhìn, còn diện tích thì tính trên các số đo. Chúng tôi không tìm nghiên cứu nào xem ý nghĩ này phổ biến đến đâu. Chúng tôi đoán là nó phổ biến, vì cái nút ấy có sẵn ở đó.
:::

## Diện tích nhỏ nhất còn có nghĩa {#sec:pks-smallest}

Chương trình lúc nào cũng cho ra một con số. Đặt hai giới hạn lên một đoạn trống của bản ghi, nó vẫn báo một diện tích, nhỏ thôi, có khi âm. Khi nào thì một diện tích là một pic?

Hãy tính độ không đảm bảo của diện tích cho một cửa sổ không có gì bên trong, với cùng hai giới hạn và cùng loại nền. Hoặc tốt hơn, để thiết bị trả lời: đặt cùng hai giới hạn ấy lên mười chỗ trống của một mẫu trắng, rồi xem mười diện tích tản mát bao nhiêu. Gọi độ tản mát ấy là $u_0$. Các nhà hoá học coi một diện tích là thật khi nó lớn hơn khoảng $3u_0$, và viết ra một con số cho nó khi nó vào khoảng $10u_0$. Ở giữa hai mức ấy, bạn được nói "có gì đó" mà không nói bao nhiêu. Với một kết quả nằm dưới giới hạn thì viết gì, @mis:cal-not-found-is-zero sẽ nói.

Con số như thế chỉ đúng cho cái nền có hình dạng đúng. Nó không nói gì về một cái nền có hình dạng sai. Phần 0,59 mà vạch thẳng lấy mất ở @sec:pks-on-a-tail không phải là nhiễu, và lấy bao nhiêu số đo cũng không làm nó nhỏ đi.

## Kế hoạch cho một bản ghi {#sec:pks-plan}

Bạn sắp đo, và pic thì chưa có. Bạn quyết định trước những gì?

1. Pic hẹp nhất mà bạn quan tâm rộng bao nhiêu? Bước đo là một phần năm độ rộng của nó ở nửa độ cao, hoặc ngắn hơn.
2. Đoạn yên trước pic đầu và sau pic cuối dài bao nhiêu? Hãy để bản ghi chạy cho đến khi nó nằm phẳng, rồi thêm mười số đo nữa.
3. Có mẫu trắng không? Hãy chạy nó với cùng bước đo và cùng độ dài.
4. Pic gần nhất ở cách bao xa? Dưới $R_\mathrm{s}$ = 1,5, nhát cắt làm pic nhỏ mất một phần. Một cái cột tốt hơn thắng một chương trình tốt hơn.
5. Nền nào, giới hạn nào? Hãy viết quy tắc ra ngay bây giờ, khi bạn chưa biết các diện tích.

Và trong sổ của bạn, bên cạnh mỗi diện tích có năm điều: hai giới hạn, loại nền, đã cắt nó khỏi các pic bên cạnh thế nào, số lượng số đo, và một cái nền hợp lí khác thì cho bao nhiêu. Có vậy thì hai người ở đầu chương đã chẳng phải cãi nhau. Họ sẽ thấy ngay rằng một người đã kẻ vạch thẳng, mà mặt đất thì không thẳng.

::: check chk:enough-readings
1. Một pic có độ rộng ở nửa độ cao là 3 s. Bạn chọn bước nào, và khi đó có bao nhiêu số đo nằm giữa ±3 $\sigma$?
2. Nhiễu của mỗi số đo giảm một nửa. Nhiễu của diện tích thì sao?
3. Bạn lấy số đo nhiều gấp bốn trong cùng khoảng thời gian, và nhiễu của mỗi số đo giữ nguyên. Nhiễu đến từ các dải thay đổi thế nào? Còn nhiễu đến từ cái nền đặt trên một số đo ở mỗi chân?
4. Một chương trình báo diện tích 12 ở một chỗ mà mười cửa sổ trống tản mát 8. Bạn viết gì?
:::
