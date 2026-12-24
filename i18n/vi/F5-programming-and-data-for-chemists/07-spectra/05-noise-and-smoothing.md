---
title: Nhiễu, và cái giá của việc làm trơn
source: content/F5-programming-and-data-for-chemists/07-spectra/05-noise-and-smoothing.md
source_hash: a962e788
translator: agent:vi-2026-12
reviewed_by: ""
---

Một vạch yếu đứng giữa đám cỏ nhiễu. Bạn có thể quay lại thiết bị và đo thêm một tiếng nữa. Hoặc bạn có thể bấm một cái nút ghi "làm trơn", và sau một giây đường cong trông sạch sẽ. Một tiếng ấy và cái nút ấy không mua được cùng một thứ.

## Mười sáu lượt quét {#sec:fou-many-scans}

Gương đi tới rồi đi lui, và mỗi lượt bạn được một bản ghi mới. Ánh sáng trong mọi bản ghi là như nhau, còn nhiễu thì mỗi lần một khác. Hãy cộng 16 bản ghi lại rồi chia cho 16. Nhiễu ra sao?

::: law law:fou-many-scans (Nhiễu giảm theo căn bậc hai của số lượt quét) {lean="none: đó là định luật cho trung bình của nhiều lần đọc ở F3 Chương 3, dùng cho từng điểm của bản ghi"}
Nếu nhiễu của lượt quét này độc lập với nhiễu của các lượt khác, và thiết bị không trôi, thì trung bình của $n$ lượt quét có nhiễu
$$ s_n = \frac{s_1}{\sqrt n}. $$ {#eq:fou-many-scans}
Các vạch giữ nguyên độ cao và độ rộng.
:::

Đó là @eq:sca-mean-of-many, dùng một lần cho mỗi điểm của bản ghi. Mười sáu lượt quét để lại một phần tư nhiễu, và 256 lượt để lại một phần mười sáu. Mười lăm phút đầu giúp nhiều hơn hẳn mười lăm phút cuối.

::: figure fig:fou-sixteen-scans {fig=f5-07-sixteen-scans width=1}
Cùng một vạch yếu sau 1, 16 và 256 lượt quét. Nhiễu do máy tính tính ra cao gấp đôi vạch, rồi bằng một nửa, rồi bằng một phần tám. Bản thân vạch thì không thay đổi.
:::

Có một giới hạn, và định luật đã nêu nó: thiết bị không được trôi. Nếu trong đêm đèn yếu dần, lượt quét thứ một trăm không còn là bản sao của lượt thứ nhất.

## Nhờ hàng xóm giúp {#sec:fou-neighbours}

Còn nếu chỉ có một lượt quét? Khi ấy hãy dùng điều này: một điểm trên đường cong trơn chẳng khác mấy những điểm bên cạnh. Nhiễu của một điểm thì không dính dáng gì đến nhiễu của điểm bên cạnh. Vậy hãy lấy trung bình của năm điểm liền nhau và viết nó vào chỗ của điểm ở giữa. Rồi đi tới một điểm và làm lại. Nhờ các điểm bên cạnh mà ép nhiễu xuống theo cách ấy gọi là **làm trơn**.

::: figure fig:fou-neighbours {fig=f5-07-mean-of-neighbours width=1}
Năm điểm, một trung bình, tới một bước. Hai điểm đầu và hai điểm cuối không có đủ hàng xóm, nên chúng rơi mất.
:::

Hãy thử bằng tay trên một pic nhỏ: 0; 0; 1; 3; 8; 3; 1; 0; 0. Trung bình của năm số đầu là $(0 + 0 + 1 + 3 + 8)/5 = 2{,}4$. Các trung bình tiếp theo là 3,0; 3,2; 3,0 và 2,4. Pic lúc đầu cao 8, bây giờ cao 3,2. Trong đó không hề có nhiễu. Ta đã ép chính cái pic xuống.

::: algorithm alg:fou-mean (Làm trơn bằng trung bình với hàng xóm)
1. Chọn $m$, số hàng xóm ở mỗi bên.
2. Bắt đầu từ số đo đầu tiên có $m$ hàng xóm đứng trước.
3. Cộng số đo ấy với mọi hàng xóm của nó, tất cả $2m + 1$ số.
4. Chia cho $2m + 1$ và viết kết quả vào một danh sách mới.
5. Đi tới một số đo, và dừng ở chỗ thiếu $m$ hàng xóm.
:::

```go file=examples/F5/transform/smooth.go region=mean
// Mean puts the mean of a reading and its m neighbours on each side in
// the place of the reading. The first m and the last m readings fall away.
func Mean(readings []float64, m int) []float64 {
    smooth := []float64{}
    for i := m; i < len(readings)-m; i++ {
        sum := 0.0
        for k := -m; k <= m; k++ {
            sum += readings[i+k]
        }
        smooth = append(smooth, sum/float64(2*m+1))
    }
    return smooth
}
```

Với chín con số của ta và `m = 2`, vòng lặp ngoài bắt đầu ở `i = 2`, tại số đo 1. Vòng lặp trong cộng các số đo từ 0 đến 4, và đó là tổng 12 ở trên. Nó kết thúc ở `i = 6`, nên ra năm con số. Các trung bình đi vào một danh sách mới. Nếu chúng đi vào danh sách cũ, trung bình tiếp theo sẽ dùng một hàng xóm đã được làm trơn rồi.

## Một parabol qua năm điểm {#sec:fou-parabola}

Trung bình thất bại ở đỉnh của một pic, vì ở đó mọi hàng xóm đều thấp hơn. Nó coi cái pic như thể bằng phẳng. Parabol thì uốn cong được. Vậy hãy đặt parabol khớp nhất qua năm điểm và lấy độ cao của nó ở giữa.

::: figure fig:fou-parabola {fig=f5-07-parabola-through-five width=1}
Các điểm 6; 9; 10; 9; 6 nằm trên một parabol. Ở chính giữa, parabol cho 10, còn trung bình cho 8.
:::

Bạn không cần lần nào cũng đi tìm một parabol. Tính ra thì ở chỗ nào cũng được đúng năm trọng số ấy.

::: algorithm alg:fou-savitzky-golay (Làm trơn bằng một parabol qua năm điểm)
1. Lấy một số đo và hai hàng xóm ở mỗi bên.
2. Nhân năm số ấy với $-3$; $12$; $17$; $12$; $-3$.
3. Cộng các tích rồi chia cho 35.
4. Viết kết quả vào một danh sách mới, và đi tới một số đo.
:::

Hãy thử với hình trên: $-18 + 108 + 170 + 108 - 18 = 350$, và $350/35 = 10$. Pic nhỏ của ta được $(-3 + 36 + 136 + 36 - 3)/35 = 5{,}8$ ở giữa, tốt hơn 3,2 mà vẫn chưa phải 8. Nó quá nhọn so với năm điểm.

Cách làm này được biết dưới tên Savitzky và Golay. Hai người công bố nó năm 1964, kèm các bảng trọng số cho nhiều điểm hơn, trong một tạp chí hoá học phân tích. Năm 1972, người khác đã sửa những chỗ sai trong các bảng ấy [@wikipediasavitzky2026]. Ngày nay chương trình tự tính ra các trọng số. Với nhà hoá học, đó đã thành một dụng cụ dùng hằng ngày.

## Cái nút giá bao nhiêu {#sec:fou-cost}

Bây giờ hãy đo cái giá. Chương trình của ta làm một pic sạch hình cái chuông với $\sigma$ = 4 điểm, nên nó rộng 9,4 điểm ở nửa độ cao. Chương trình làm trơn pic ấy, và cũng theo cách đó làm trơn một số 1 đứng một mình giữa các số 0. Danh sách thứ hai chứa các trọng số, và căn bậc hai của tổng các bình phương của chúng cho biết còn lại bao nhiêu phần nhiễu.

::: example ex:fou-smooth (Sáu cách làm trơn một pic)
```text
$ go run ./F5/cmd/07-smooth
mean      1 points: height 1.000 area 1.000 noise 1.000
parabola  1 points: height 1.000 area 1.000 noise 1.000
mean      5 points: height 0.941 area 1.000 noise 0.447
parabola  5 points: height 0.999 area 1.000 noise 0.697
mean     11 points: height 0.758 area 1.000 noise 0.302
parabola 11 points: height 0.974 area 1.000 noise 0.455
mean     21 points: height 0.473 area 1.000 noise 0.218
parabola 21 points: height 0.827 area 1.000 noise 0.328
```

Hãy đọc cặp đầu tiên: với một điểm thì không có gì xảy ra. Trung bình của 5 điểm lấy đi hơn một nửa nhiễu và 6 phần trăm độ cao. Với 21 điểm thì mất hơn một nửa độ cao. Khi ấy độ rộng, thứ mà chương trình không in ra, lớn gấp 2,24 lần lúc trước.

Parabol nhẹ tay hơn. Với 11 điểm nó để lại 97 phần trăm độ cao, nhưng cũng để lại gần một nửa nhiễu. Còn diện tích thì hàng nào cũng như nhau.
:::

::: figure fig:fou-smooth-too-much {fig=f5-07-smooth-too-much width=1 interactive=smooth-too-much}
Một pic có nhiễu và trung bình của nó trên 11 điểm. Trên trang web, bạn kéo trung bình cho dài mãi ra. Đám cỏ hạ xuống, rồi pic lún xuống và rộng ra.
:::

Vì sao diện tích ở lại? Mỗi số đo được chia thành nhiều phần đem cho hàng xóm, và các phần ấy cộng lại thì đủ. Không mất gì cả, chỉ là nằm ở chỗ khác. Vì vậy một lượng chất tính từ diện tích không bị thiệt, miễn là pic không tràn sang pic bên cạnh. Lượng chất tính từ độ cao thì bị thiệt.

::: figure fig:fou-same-area {fig=f5-07-same-area-less-height width=1}
Cái chuông sau sáu lần làm trơn. Ba lần bằng trung bình, ba lần bằng parabol. Tất cả có cùng diện tích.
:::

::: misconception mis:fou-smoothing-improves (Làm trơn thì số liệu tốt lên)
*Ý nghĩ:* đường cong trơn gần sự thật hơn, vì nhiễu đã hết. Vậy lúc nào cũng nên làm trơn trước khi đo.

*Sự thật:* làm trơn không đem thêm chút ánh sáng nào. Nó đổi nhiễu lấy bề rộng, và nó đem phần của điểm này cho điểm kia, nên các điểm đứng gần nhau bây giờ cùng sai với nhau (@sec:fou-cost). Nó có thể giúp mắt nhìn. Muốn tìm độ cao hay độ rộng thì nên cho một đường cong khớp với chính các số đo. Chúng tôi không biết nghiên cứu nào đã hỏi người học về ý nghĩ này.
:::

::: figure fig:fou-error-smooth {fig=f5-07-error-smooth-is-better width=1}
Ý nghĩ sai, vẽ thành hình. Trái: các điểm có nhiễu, và đường cong thật đi qua giữa chúng. Phải: sau trung bình của 21 điểm, đường cong trơn tru, còn đỉnh thì thấp đi quá nhiều.
:::

Làm trơn không phải là gian lận, nếu bạn nói mình đã làm gì. "Trung bình của năm điểm" chỉ có năm chữ. Hãy giữ cả các số đo, để người khác còn chọn lại được.

::: figure fig:fou-check-smooth {fig=f5-07-check-smooth width=1}
Dùng cho phần tự kiểm tra: một pic có nhiễu do máy tính tính ra, và ba đường cong đã làm trơn A, B và C.
:::

::: check chk:noise-and-smoothing
1. Trong @fig:fou-check-smooth, một đường cong là trung bình của 5 điểm, một đường là trung bình của 21 điểm, và một đường là parabol qua 21 điểm. Đường nào là đường nào?
2. Một lượt quét mất 2 s, và nhiễu là 0,8 phần trăm. Bạn phải đo bao lâu để xuống đến 0,1 phần trăm?
3. Hãy làm trơn 2; 2; 7; 2; 2 với năm điểm, một lần bằng trung bình và một lần bằng parabol. Bạn được gì ở chính giữa?
4. Bạn tìm một lượng chất từ diện tích của một pic, còn một đồng nghiệp tìm nó từ độ cao. Ai trong hai người cần biết đường cong đã được làm trơn thế nào?
:::

Bốn lựa chọn đứng giữa đầu dò và trang giấy: dài bao nhiêu, dày bao nhiêu, êm đến đâu, trơn đến đâu. Trong bài thực hành, bạn tự mình chọn cả bốn.
