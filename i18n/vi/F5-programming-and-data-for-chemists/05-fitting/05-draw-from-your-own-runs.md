---
title: Rút từ chính các lần đo của bạn
source: content/F5-programming-and-data-for-chemists/05-fitting/05-draw-from-your-own-runs.md
source_hash: 74135370
translator: agent:vi-2026-12
reviewed_by: ""
---

Có người hỏi bạn đi đến trường mất bao lâu. Hôm nay bạn đã nhìn đồng hồ: 14 phút 20 giây, hơn kém một giây. Đồng hồ tốt đấy. Nhưng ngày mai trời mưa, và thứ sáu thì gặp toàn đèn đỏ. Một giây là độ không đảm bảo của chiếc đồng hồ. Nó không phải là độ không đảm bảo của quãng đi học. Nhiều hằng số trong tài liệu mang dấu ± của một chiếc đồng hồ.

## Mười tám lần đo trong một phép khớp {#sec:cur-eighteen-runs}

Ở P4, bạn đã gặp một enzyme mở vòng một phẩm màu, và phẩm màu đổi từ vàng sang đỏ. Jean-Marie Frère, Olivier Verlaine và André Matagne đã làm 18 lần đo với năm lượng phẩm màu, rồi cho mọi người toàn bộ số đo của mình [@frere2023]. Mỗi lần đo được theo dõi trong một phút hay hơn một chút, và chúng ta có một số đo sau mỗi 3 giây, tất cả là 405. Lần đo nào cũng theo cùng một định luật với cùng hai con số: $K_\mathrm{M}$, lượng phẩm màu mà ở đó enzyme chạy với nửa tốc độ tối đa, và $V$, tốc độ tối đa (@law:hel-briggs-haldane). Với trọn một lần đo, định luật ấy là

$$ s_0 - s + K_\mathrm{M} \ln\frac{s_0}{s} = V t , $$ {#eq:cur-whole-run}

trong đó $s_0$ là lượng phẩm màu lúc đầu và $s$ là lượng còn lại. Không thể giải phương trình này ra $s$ bằng những kí hiệu thông thường. Vì vậy bản thân mô hình là một chương trình nhỏ. Nó nhận $K_\mathrm{M}$, $V$ và số thứ tự của một số đo, tra xem đó là lần đo nào, thời điểm nào, rồi tìm $s$ bằng phương pháp Newton. Đối với phép khớp, đây là một mô hình như mọi mô hình khác.

```text
$ go run ./F5/cmd/05-enzyme
18 runs, 405 readings
one fit:    K 30.2 ± 0.45   V 0.551 ± 0.004   tied 0.967
```

Các giá trị đầu là 30 và 0,5, và câu trả lời đến sau chưa đầy một giây. $K_\mathrm{M} = 30{,}2 \pm 0{,}45$ µmol/L, $V = 0{,}551 \pm 0{,}004$ µmol/(L s). Đó là độ không đảm bảo 1,5 phần trăm cho số thứ nhất và 0,7 phần trăm cho số thứ hai. Độ lệch điển hình của một số đo là 0,30 µmol/L, và các đường cong chạy qua các điểm như thể có người tô. Bạn có dám in nó ra không?

## Dấu ± từ đâu ra? {#sec:cur-where-from}

Quy tắc của chương trình rất ngắn. Nó lấy độ lệch điển hình của các điểm chia cho độ dài của các độ dốc riêng của một số. "Độ dài" ở đây là căn bậc hai của tổng các bình phương. Với đường thẳng, bạn đã biết quy tắc này từ F3 (@der:fit-slope-error). Có hai điều giấu bên trong.

- *Nó dùng những điểm bạn đưa cho nó, ngoài ra không gì khác.* Nó nhìn xem các điểm nhảy múa quanh đường cong ra sao.
- *Nó coi mỗi điểm là một nhân chứng mới và tự do.* 405 số đo là 405 nhân chứng, và nếu có nhiều gấp bốn lần thì số sau dấu ± sẽ nhỏ đi một nửa.

Nhưng chúng có tự do không? Trong một lần đo chỉ có một phần enzyme. Nếu hôm ấy phần đó ít hơn 3 phần trăm, thì mọi số đo của lần đo này đều chậm, và chúng chậm *cùng nhau*. Các điểm nằm trên một đường cong hoàn hảo, một đường cong sai hoàn hảo. Chúng không nhảy múa, nên chương trình không thấy gì cả.

Chúng ta kiểm tra được. Hãy giữ $K_\mathrm{M}$ ở 30,2 và khớp $V$ cho riêng từng lần đo.

::: figure fig:cur-within-between {fig=f5-05-within-a-run-between-runs width=1}
Giá trị $V$ từ từng lần đo trong 18 lần, với $K_\mathrm{M}$ giữ ở 30,2 µmol/L. Dải hẹp là số ± của chương trình. Dữ liệu: Frère và cộng sự 2023 [@frere2023].
:::

18 giá trị trải từ 0,497 đến 0,585. Trung bình của chúng là 0,550, và một lần đo riêng lẻ lệch khỏi trung bình 0,025, tức là 4,5 phần trăm. Bài báo không nói vì sao, và chúng ta không biết. Có thể do phần enzyme, phần phẩm màu, nhiệt độ, lúc trộn. Nhưng nó có đó, còn chương trình thì nói 0,004 và chẳng biết gì về nó.

## Những cái tên trong túi {#sec:cur-names-in-a-bag}

Vậy độ không đảm bảo lớn bao nhiêu? Cách thật thà là làm lại cả 18 lần đo, rồi lại làm lại, một trăm lượt, và xem câu trả lời dịch chuyển đến đâu. Không ai trả tiền cho việc đó. Đây là một mẹo chẳng tốn gì. Thoạt nhìn nó như gian lận, nhưng không phải.

Bạn có 18 lần đo. Đó là bức tranh tốt nhất bạn có về các lần đo trong phòng thí nghiệm này. Vậy hãy viết số của mỗi lần đo lên một mẩu giấy rồi bỏ các mẩu giấy vào túi. Rút một mẩu, ghi lại số, *rồi bỏ nó trở lại*. Rút tiếp, tất cả 18 lượt. Có lần đo được rút hai hay ba lượt, có lần đo không được rút lượt nào. Khớp các hằng số với 18 lần đo ấy. Rồi bắt đầu lại với cái túi đầy.

::: figure fig:cur-draw-again {fig=f5-05-draw-again width=1}
Rút một mẩu giấy, ghi lại, rồi bỏ trở vào. Sau 18 lượt rút, bạn có một bộ lần đo mới, và phép khớp cho các hằng số mới. Rồi lại làm như thế.
:::

Vì sao phải bỏ nó trở lại? Không bỏ lại thì lượt nào bạn cũng rút ra đúng 18 lần đo ấy, và câu trả lời không bao giờ nhúc nhích. Có bỏ lại thì mỗi túi là những gì mà một tuần khác trong cùng phòng thí nghiệm có thể đã cho: thêm vài lần đo nhanh, bớt vài lần đo chậm.

Hãy làm thử một lượt với một cái túi nhỏ, có năm lần đo với lượng phẩm màu thấp nhất. Các giá trị $V$ của chúng là 0,582 (lần đo 201); 0,497 (202); 0,528 (203); 0,522 (204) và 0,583 (205). Xúc xắc có sáu mặt, nên mặt 6 nghĩa là "gieo lại". Các lần gieo 3, 1, 3, 5, 2 cho các giá trị 0,528; 0,582; 0,528; 0,583 và 0,497, trung bình 0,544. Các lần gieo 4, 4, 2, 1, 3 cho 0,530. Sau một trăm lượt, bạn thấy trung bình của năm lần đo như thế dao động đến đâu.

::: definition def:cur-bootstrap (Bootstrap) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Bootstrap**, hay phép lấy mẫu lại, tìm độ không đảm bảo của một kết quả từ chính dữ liệu. Nó rút từ bộ cũ ra một bộ mới có cùng số phần tử, rút xong phần tử nào thì bỏ lại phần tử ấy, tính lại kết quả, và làm như vậy nhiều lần. Độ phân tán của các kết quả là độ không đảm bảo.
:::

Trong tiếng Anh, bootstrap là cái quai ở cổ giày. Cái tên này đến từ một chuyện cười xưa về người tự nắm quai giày của mình mà kéo mình lên. Nhưng phương pháp này không kéo cái gì ra từ hư không. Nó dùng những gì 18 lần đo biết về nhau, và phép khớp thứ nhất đã không dùng đến điều đó.

::: algorithm alg:cur-bootstrap (Rút lại trọn từng lần đo)
1. Cho mỗi lần đo trong $n$ lần một con số.
2. Rút một con số $n$ lượt, lượt nào cũng bỏ nó trở lại.
3. Khớp mô hình với những lần đo rút được. Lần đo nào ra hai lượt thì tính hai lần.
4. Ghi lại các hằng số.
5. Làm các quy tắc 2 đến 4 vài trăm lượt.
6. Lấy độ lệch chuẩn của các hằng số làm độ không đảm bảo của chúng.
:::

Trong tên của khung này, một chữ quan trọng hơn mọi chữ khác: *trọn*. Nếu bạn bỏ vào túi 405 số đo chứ không phải các lần đo, bạn lại coi chúng là những nhân chứng tự do. Kết quả là một số ± nhỏ như trước. Hãy bỏ vào túi thứ mà mỗi lần đo đều được làm mới từ đầu. Ở đây, đó là lần đo.

## Con xúc xắc ai cũng kiểm tra được {#sec:cur-a-die}

Chương trình cần một con xúc xắc. Con xúc xắc này là một phép tính làm được trên giấy: nhân số trước đó với 16 807, chia cho 2 147 483 647, và giữ lại số dư.

```go file=examples/F5/fit/again.go region=dice
// Dice gives a die for the seed. Each call of the die gives a whole number from 0 to n-1.
// The same seed gives the same numbers again.
func Dice(seed int) func(n int) int {
    state := seed
    return func(n int) int {
        state = state * 16807 % 2147483647
        return state % n
    }
}
```

Hàm này trả về một hàm khác, giống như cái cân ở Chương 4. Con xúc xắc nhớ con số gần nhất của mình trong `state`, và `%` là số dư của phép chia. Các con số trông như ngẫu nhiên, nhưng cùng một *hạt giống* (`seed`) lại cho đúng dãy ấy. Đó là chủ ý. Người đọc báo cáo của bạn có thể rút đúng những cái túi ấy và phải nhận được đúng kết quả ấy. Đến Chương 10, ngẫu nhiên trở thành một đề tài riêng, và ở đó bạn dùng những con xúc xắc có sẵn trong Go.

Khi ấy, rút từ trong túi chỉ là một vòng lặp:

```go file=examples/F5/fit/again.go region=draw
// Draw takes n times one of the numbers 0 to n-1 from a bag, and puts it back each time.
func Draw(n int, die func(n int) int) []int {
    drawn := []int{}
    for range n {
        drawn = append(drawn, die(n))
    }
    return drawn
}
```

Với hạt giống 1921, túi đầu tiên có các lần đo 403, 202, 201, 601, 202, 404, 402, 402, 1001, 201, 203, 1002, 604, 203, 1001, 404, 404 và 401. Lần đo 404 ra ba lượt. Lần đo 801 không ra lượt nào. Bây giờ chương trình rút 300 túi và khớp từng túi một.

```go file=examples/F5/cmd/05-enzyme/main.go region=bag
die := fit.Dice(1921)
manyK, manyV := []float64{}, []float64{}
for range 300 {
    chosen := []float64{}
    for _, i := range fit.Draw(len(all), die) {
        chosen = append(chosen, all[i])
    }
    again, err := fitRuns(chosen)
    if err != nil {
        fmt.Println(err)
        return
    }
    manyK = append(manyK, again.P[0])
    manyV = append(manyV, again.P[1])
}
_, uK := fit.Scatter(manyK)
_, uV := fit.Scatter(manyV)
```

`all` có số của 18 lần đo. `fitRuns` gom các số đo của những lần đo được chọn rồi gọi `fit.Fit`. `Scatter` cho trung bình và độ lệch chuẩn của một danh sách, và dấu gạch dưới nói rằng chúng ta không cần đến trung bình.

::: example ex:cur-eighteen-runs (Hai độ không đảm bảo cho một hằng số)
```text
300 bags:   K ± 2.3   V ± 0.024
bag 1: K 33.8  V 0.601
bag 2: K 27.8  V 0.526
bag 3: K 30.6  V 0.558
bag 4: K 28.5  V 0.533
bag 5: K 29.2  V 0.549
```

Năm túi (`bag`) đầu tiên đã kể hết câu chuyện. $K_\mathrm{M}$ trải từ 27,8 đến 33,8, trong khi phép khớp thứ nhất đã hứa ± 0,45. Các túi cho ± 2,3 đối với $K_\mathrm{M}$ và ± 0,024 đối với $V$. Cả hai đều lớn gấp năm đến sáu lần con số mà chương trình đã in ra.
:::

::: figure fig:cur-bag {fig=f5-05-bag-of-runs width=1 interactive=bag-of-runs}
Mỗi chấm là một túi: một cặp hằng số từ 18 lần đo rút được. Đám mây dài và mảnh, vì hai con số ràng buộc với nhau. Dấu chữ thập nhỏ là điều chương trình đã hứa. Trên trang web, bạn tự rút từng túi một.
:::

Hãy nhìn hình dạng đám mây. Túi nào có $K_\mathrm{M}$ lớn thì $V$ cũng lớn. Đó là thung lũng dài ở @fig:cur-valley-of-two, và bây giờ chính các lần đo đi dọc theo nó.

Vậy bản báo cáo viết: $K_\mathrm{M} = 30 \pm 2$ µmol/L và $V = 0{,}55 \pm 0{,}02$ µmol/(L s), từ 18 lần đo, bằng cách rút lại trọn từng lần đo. Các tác giả của bài báo dùng một cách khác và đưa ra $31 \pm 3$ µmol/L [@frere2023]. Hai kết quả khớp nhau. Với ± 0,45, một người đọc thật thà hẳn đã đi tìm một khác biệt không hề có.

::: figure fig:cur-two-uncertainties {fig=f5-05-two-uncertainties width=1}
Cùng một hằng số với số ± của chương trình, với số ± của các túi, và như các tác giả đưa ra. Dữ liệu: Frère và cộng sự 2023 [@frere2023].
:::

## Điều mà dấu ± không biết {#sec:cur-what-pm-does-not-know}

::: misconception mis:cur-plus-minus (Số ± của chương trình là độ không đảm bảo)
*Người ta nghĩ:* Chương trình tính độ không đảm bảo theo một quy tắc chặt chẽ. Vậy giá trị thật nằm trong khoảng ấy, hoặc ở sát bên.

*Thật ra:* Quy tắc ấy hỏi các điểm của bộ này giữ chắc các số của mô hình này đến đâu, nếu mô hình đúng và điểm nào cũng tự do. Nó không thấy một lần đo chậm từ đầu đến cuối, một nhiệt kế chỉ cao hơn một độ, hay một định luật không còn đúng. Số ± là độ không đảm bảo nhỏ nhất bạn có thể có, và độ không đảm bảo thật thì lớn hơn. Chúng tôi không tìm thấy nghiên cứu nào cho biết bao nhiêu người tin vào ý nghĩ này. Chúng tôi chỉ biết nó có mặt trong nhiều bản báo cáo. Các túi ở @sec:cur-a-die cho thấy khoảng cách có thể lớn đến đâu.
:::

Cái túi cũng có giới hạn. Với năm lần đo bên trong, nó cho một ý niệm thô, không hơn, và với hai lần đo thì nó vô dụng. Nó cũng không thấy được điều gì sai trong *tất cả* các lần đo. Nếu ngày nào thiết bị cũng chỉ cao hơn 10 phần trăm, thì mẩu giấy nào trong túi cũng mang cái sai ấy. Chống lại điều này chỉ có một thiết bị khác, hoặc một mẫu đã biết giá trị.

Rồi còn các chữ số. Chương trình giữ các số với mười sáu chữ số, và sẽ in ra hết nếu bạn để yên cho nó: 30.219876543. Hai chữ số đầu có ý nghĩa ở đây. Những chữ số còn lại là tiếng ồn từ chính phép tính của bạn. *Hãy làm tròn số ± đến một chữ số, hoặc hai nếu nó bắt đầu bằng 1. Rồi cắt giá trị ở cùng chỗ ấy.*

::: figure fig:cur-error-digits {fig=f5-05-error-more-digits width=1}
Mười sáu chữ số trên màn hình, và hai chữ số mà các lần đo gánh nổi.
:::

::: figure fig:cur-check-uncertainty {fig=f5-05-check-uncertainty width=1}
Dùng cho phần tự kiểm tra: một dòng trong một bản báo cáo bịa ra.
:::

::: check chk:draw-from-your-own-runs
1. Dòng trong @fig:cur-check-uncertainty còn thiếu gì? Hãy nêu hai câu bạn sẽ hỏi.
2. Bạn có một lần đo với 1000 số đo. Chương trình cho bạn được độ không đảm bảo nào, và độ không đảm bảo nào thì không cái túi nào cho được?
3. Các lần gieo 2, 5, 2, 4, 4 với năm lần đo của cái túi nhỏ. Trong túi có những lần đo nào, và trung bình của $V$ là bao nhiêu?
4. Một người bạn rút từ túi mà không bỏ mẩu giấy trở lại. Bạn ấy tìm thấy độ không đảm bảo là bao nhiêu?
:::

Bây giờ bạn đã có đủ mọi dụng cụ. Đã đến lúc có một đường cong của riêng bạn, và một đường cong hơn một trăm tuổi.
