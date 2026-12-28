---
title: Những sóng mềm
source: content/Q2-computational-chemistry/06-from-one-molecule-to-a-mole/05-the-soft-ones.md
source_hash: "cb2bd83d"
translator: agent:vi-2026-12
reviewed_by: ""
---

Trong bảng mở đầu có một hàng bị lệch. Mọi hàng khác đều đến từ cùng những phép cộng và cùng loại con số đo được. Vậy lỗi nằm ở phân tử, hoặc ở điều chúng ta đã giả định về nó. Mục này tìm ra lỗi ấy. Trên đường đi, bạn học được thói quen có ích nhất của chương: *nhìn các sóng thấp nhất trước tiên.*

## Một cái lò xo không có điểm cuối {#sec:ens-soft}

Hãy lấy một cái lò xo và làm cho nó mềm dần, mềm dần. Các mức xích lại gần nhau. Ở nhiệt độ phòng, càng lúc càng nhiều mức mở ra, và entropy tăng lên. Nó dừng ở đâu?

::: law law:ens-low-wave (Entropy của một lò xo mềm không có trần) {lean="none: giới hạn của một hàm khi sóng nhỏ là một bài tập của chương này, còn việc tự nhiên dừng lại sớm hơn là một sự kiện"}
Với một sóng thấp hơn nhiều so với 207 cm⁻¹ ở nhiệt độ phòng, tức là với $x = hc\tilde\nu/(kT) \ll 1$,
$$ S_\mathrm{shake} \approx R\,(1 - \ln x). $$ {#eq:ens-soft}
Khi $\tilde\nu$ tiến đến không, entropy này tăng không giới hạn. Mỗi lần sóng giảm một nửa thì thêm $R\ln2 = 5{,}8$ J/(mol K).
:::

::: example ex:ens-soft (Năm sóng mềm)
Với một sóng ở 298,15 K, @eq:ens-shake cho:

| sóng, cm⁻¹ | $S_\mathrm{shake}$, J/(mol K) | $TS$, kJ/mol |
| ---: | ---: | ---: |
| 200 | 8,92 | 2,66 |
| 100 | 14,45 | 4,31 |
| 50 | 20,16 | 6,01 |
| 20 | 27,76 | 8,28 |
| 10 | 33,52 | 9,99 |

*Nhìn lại.* Bước từ 20 đến 10 cm⁻¹ dời $G$ đi $9{,}99 - 8{,}28 = \qty{1.7}{kJ/mol}$. Hãy so nó với bước từ 3000 đến 2990 cm⁻¹, bước này chỉ dời năng lượng điểm không, và chỉ 0,06 kJ/mol. Cũng mười đơn vị số sóng ấy mà ở đầu mềm thì đắt gần gấp ba mươi lần.
:::

Điều này sẽ không hại gì nếu ta biết rõ các sóng mềm. Nhưng chúng lại là những sóng ta biết kém nhất. Chương trình tính một độ cong, và số sóng là *căn bậc hai* của nó. Giả sử độ cong lệch đi một lượng nhỏ, đủ để biến 20 cm⁻¹ thành 10. Các bình phương là 400 và 100, nên lượng ấy là 300 cm⁻². Hãy đặt cũng lượng ấy lên một sóng cứng: $\sqrt{3000^2 - 300} = 2999{,}95$ cm⁻¹. Bạn sẽ không bao giờ nhìn ra. *Một cái nhiễu không ai thấy ở dao động kéo giãn lại đổi một sóng mềm đi một nửa.*

(Con số 300 cm⁻² là do chúng tôi nghĩ ra cho phép tính này. Trong một lần chạy thật thì nhiễu lớn đến đâu, chúng tôi sẽ cho thấy với acetone, phân tử có hai nhóm $\ce{CH3}$ quay dễ dàng. Lần chạy ấy chưa xong, xem @rem:ens-to-come.)

Cái nhiễu như thế từ đâu ra? Cuộc tìm kiếm cực tiểu dừng lại khi độ dốc nhỏ, chứ không phải khi nó bằng không (Chương 4). Và một phiếm hàm được cộng trên các điểm trong không gian, tức là một lưới điểm, mà một lưới thô thì cảm nhận khác đi khi phân tử quay so với nó. Cả hai sai số đều nhỏ khi đặt cạnh một liên kết cứng. Cả hai đều lớn khi đặt cạnh một dao động xoắn mềm.

## Dao động xoắn không phải là lò xo {#sec:ens-twist}

Cái nhiễu chỉ là một nửa rắc rối. Giả sử bạn biết sóng mềm ấy một cách hoàn hảo. Khi đó công thức có đúng không? Hãy nhìn xem một sóng mềm *là* gì.

::: figure fig:ens-twist-is-not-a-spring {fig=q2-06-twist-is-not-a-spring width=1}
Năng lượng của ethane khi một nhóm $\ce{CH3}$ quay so với nhóm kia, từ hàng rào đo được là 12,25 kJ/mol [@cccbdbrotation2022]. Đường cong có ba thung lũng giống nhau. Đường nét đứt là parabol có cùng độ cong ở đáy, thứ mà công thức đặt vào chỗ của đường cong. Các đường nằm ngang là những mức thấp nhất trong đường cong.
:::

Một sóng mềm thường là một dao động xoắn: một nhóm quay quanh một liên kết đơn. Đường cong của nó đi lên, qua một ngọn đồi rồi đi xuống, và sau một vòng thì trở về chỗ cũ. Parabol của lò xo thì cứ đi lên mãi. Ở đáy, hai đường khớp nhau. Lên đến lưng chừng đồi, chúng tách ra. Một cái lò xo có chỗ vô tận. Một nhóm đang quay có 360 độ, và không hơn.

Vì thế entropy của một dao động xoắn có trần. Khi ngọn đồi hạ xuống đến không còn gì, nhóm ấy quay tự do, và một chuyển động quay tự do có entropy hữu hạn. Với nhóm $\ce{CH3}$ của ethane, entropy ấy sẽ là 12,09 J/(mol K). Công thức của lò xo thì xuyên qua cái trần này và leo tiếp.

::: figure fig:ens-entropy-runs-away {fig=q2-06-entropy-runs-away width=1}
$TS$ của một sóng mềm ở 298,15 K. Nét liền: công thức của lò xo, leo mãi không dứt. Nét đứt: một chuyển động quay tự do có moment quán tính ứng với sóng ấy. Đường thứ ba đi từ đường này sang đường kia, với trọng số bằng nhau ở 100 cm⁻¹.
:::

Với ethane, lò xo không gây hại bao nhiêu. Dao động xoắn đo được nằm ở 289 cm⁻¹, và các mức trong đường cong thật cho 6,92 J/(mol K), trong khi một lò xo 289 cm⁻¹ cho 6,19. Chỗ khác nhau 0,73 chỉ là 0,2 kJ/mol trong $TS$. *Hãy giữ con số 0,73 lại. Bạn sẽ sớm gặp lại nó.* Tập P6 có cùng phép so sánh ấy với các tổng thống kê (@sec:keq-loose-parts). Rắc rối lớn bắt đầu ở dưới khoảng 100 cm⁻¹.

## Ba cách sửa {#sec:ens-repairs}

Bạn có thể làm gì với một sóng mềm? Bạn có thể để nó yên. Bạn có thể nâng nó lên: mọi sóng dưới một giới hạn đều nhận giá trị của giới hạn. Nhóm của Truhlar làm như vậy [@ribeiro2011; @goodvibes2026]. Hoặc bạn có thể trộn. Đây là cách của Stefan Grimme, người đã coi các sóng thấp là chuyển động quay tự do khi ông tính xem hai phân tử giữ nhau trong một dung dịch ra sao [@grimme2012].

::: law law:ens-mix (Quy tắc trộn) {lean="none: một công thức do con người chọn, với một giới hạn khác nhau giữa các chương trình"}
Entropy của một sóng mềm là
$$ S = w\,S_\mathrm{shake} + (1-w)\,S_\mathrm{free}, \qquad w = \frac{1}{1 + (\tilde\nu_0/\tilde\nu)^4}, $$ {#eq:ens-mix}
trong đó $S_\mathrm{free}$ là entropy của một chuyển động quay tự do có moment quán tính ứng với sóng ấy, và $\tilde\nu_0$ là một giới hạn, thường là 100 cm⁻¹.
:::

Trọng số $w$ gần bằng 1 với một sóng cứng, nên ở đó không có gì xảy ra. Nó bằng một nửa ở giới hạn, và tiến đến không với một sóng mềm. Luỹ thừa bậc bốn làm cho sự chuyển đổi diễn ra nhanh. Đây là *hiệu chỉnh giả điều hoà* ở dạng thường gặp.

```go file=examples/Q2/states/states.go region=mixed
// Free gives the entropy of a free turn whose moment belongs to the wave (Grimme 2012).
func Free(wave, T float64) float64 {
    const large = 1e-44 // kg m2, the moment is held under this value
    moment := planck / (8 * math.Pi * math.Pi * wave * light)
    moment = moment * large / (moment + large)
    states := math.Sqrt(8*math.Pow(math.Pi, 3)*moment*boltzmann*T) / planck
    return R * (math.Log(states) + 0.5)
}

// Mixed goes from the free turn to the spring. The two have equal weight at 100/cm.
func Mixed(wave, T float64) float64 {
    w := 1 / (1 + math.Pow(100/wave, 4))
    return w*Shake(wave, T) + (1-w)*Free(wave, T)
}
```

Với quy tắc trộn, sóng ở 50 cm⁻¹ có $TS$ = 4,51 thay vì 6,01 kJ/mol, và sóng ở 10 cm⁻¹ có 6,41 thay vì 9,99. Bước từ 20 đến 10 cm⁻¹ bây giờ tốn 0,9 kJ/mol chứ không còn là 1,7. *Cách sửa làm cho kết quả bình lặng hơn. Nó không làm cho kết quả đúng.*

Ít ra giới hạn có cố định không? Không. Chương trình GoodVibes lấy 100 cm⁻¹ nếu bạn không nói gì [@goodvibes2026], còn trang của `xtb` cho thấy 50 cm⁻¹ [@xtbhessian2026]. Trang ấy in ra một sóng mềm ở 40,69 cm⁻¹ với $TS$ = 6,52 kJ/mol nếu là lò xo, 4,66 nếu là chuyển động quay tự do và 5,23 nếu trộn. Với giới hạn 100 cm⁻¹, chương trình của chúng tôi làm nó thành 4,72. Nửa kilôjun trên mol nằm giữa hai chương trình trung thực, chỉ vì một sóng. Vậy báo cáo phải nêu tên quy tắc *và* giới hạn.

::: definition def:ens-quasi-harmonic (Hiệu chỉnh giả điều hoà)
**Hiệu chỉnh giả điều hoà** là một quy tắc thay entropy của một sóng mềm bằng entropy của một thứ có trần, hoặc nâng sóng ấy lên đến một giới hạn. Nó phải có mặt trong đoạn phương pháp: tên của quy tắc, giới hạn tính bằng cm⁻¹, và người ta đã làm gì với nhiệt của chính các sóng ấy.
:::

## Hàng lạ được giải thích {#sec:ens-the-row}

Hãy trở lại hình đầu tiên. Hàng lạ là ethane: phép cộng của ta cho 228,41, còn bảng ghi 229,16 J/(mol K). Ta thấp quá 0,75. Trong ba phần, phần nào có lỗi?

*Phần bay* chỉ hỏi khối lượng. Nó không thể sai.

*Phần quay* hỏi độ dài các liên kết. Nếu tất cả đều dài quá 1 %, ba hằng số sẽ nhỏ quá 2 %, và entropy sẽ tăng $R\times0{,}03 = 0{,}25$ J/(mol K). Muốn được thêm 0,75 thì cần một sai số 3 %, và với một liên kết đo được thì như thế là nhiều quá mức.

*Phần dao động* cho 8,93, mà 6,19 trong đó đến từ một sóng duy nhất. Đó là sóng thấp nhất, ở 289 cm⁻¹. Đó là dao động xoắn, và bạn biết dao động xoắn không phải là lò xo. Đặt 6,92 vào chỗ của 6,19 thì tổng là 229,14. Độ lệch đã đi từ 0,75 xuống 0,02.

::: figure fig:ens-the-row-explained {fig=q2-06-the-row-explained width=1}
Tổng của chúng tôi cho ethane trừ đi bảng [@cccbdb2022], với ba cách xử lí một sóng. Các dải là đo được, các hằng số quay đến từ một cấu trúc, và các mức đến từ hàng rào đo được [@cccbdbrotation2022].
:::

Cột cuối trúng đích tốt hơn mức chúng tôi xứng đáng được hưởng. Chính bảng ấy ghi giá trị của mình với độ không đảm bảo 0,10. Và con số 6,92 của chúng tôi còn cần thêm một con số: hằng số quay của hai đầu quay ngược nhau. Mỗi đầu có một nửa moment quán tính của cả phân tử, và hai đầu quay ngược nhau thì tính như nửa của một đầu. Vậy hằng số này gấp bốn lần hằng số của trục dài.

Mà ở chỗ này, trang ấy không khớp với chính nó. Nó in 2,5197 cm⁻¹ cho trục dài, lấy từ một tập hợp các cấu trúc năm 1998. Nó cũng in chỗ của mọi nguyên tử, lấy từ một cuốn sách năm 1966 [@cccbdb2022]. Hãy làm phép cộng trên những chỗ này, và ba hằng số là 2,684, 0,664 và 0,664 cm⁻¹.

| Cấu trúc | hydrogen cách trục dài, pm | hằng số xoắn, cm⁻¹ | phần quay | phần xoắn | độ lệch |
| --- | ---: | ---: | ---: | ---: | ---: |
| ba hằng số | 105,2 | 10,08 | 68,18 | 7,14 | $+0{,}20$ |
| chỗ của các nguyên tử | 101,9 | 10,73 | 68,16 | 6,92 | $-0{,}04$ |

Table: Ethane với hai cấu trúc từ cùng một trang. Ba cột cuối tính bằng J/(mol K). Chúng tôi tự tính.

Chúng tôi đã lấy 10,7 cm⁻¹, từ chỗ của các nguyên tử. Đó là lựa chọn tốt hơn. Một liên kết 109 pm giữa carbon và hydrogen, như trong methane, đưa các nguyên tử hydrogen ra cách trục 102 pm. Muốn có 105 pm, với cùng các góc ấy, liên kết phải dài 113 pm. Phần quay hầu như không để ý đến thay đổi này, vì trục dài nhận một hằng số lớn hơn còn hai trục kia nhận hằng số nhỏ hơn. *Hãy tin rằng dao động xoắn lấy đi gần hết con số 0,75. Đừng tin con số 0,02.*

Hãy nhìn cột ở giữa. Quy tắc trộn hầu như không giúp gì. Ở 289 cm⁻¹, lò xo có trọng số 0,986, nên quy tắc để sóng ấy gần như nguyên vẹn. Người ta làm ra nó để chống lại những sóng mềm đến mức không tin được. Nó không biết gì về những ngọn đồi. *Thứ đã sửa được ethane là một câu hỏi hay hơn về phân tử, chứ không phải một quy tắc.*

(Chúng tôi phải thêm một lời cảnh báo về con số 229,16. Nó không phải là số đọc được trên một dụng cụ. Trang ấy nêu một cuốn sách làm nguồn cho nó, một bộ sưu tập các bảng năm 1989, và cũng nêu chính cuốn ấy làm nguồn cho hàng rào [@cccbdb2022]. Vậy rất có thể đã có người làm ra nó từ những phép cộng trên các mức, giống như chúng tôi, và với cùng hàng rào ấy. Chúng tôi chưa mở cuốn sách đó. Vì thế cột cuối cho thấy dao động xoắn giải thích được hàng ấy, chứ không chứng minh được hàng rào.)

Bao nhiêu công sức chỉ vì 0,2 kJ/mol! Để làm gì? Vì ethane là trường hợp nhỏ nhất. Hãy lấy butane, $\ce{C4H10}$. Nó có ba dao động xoắn, và liên kết ở giữa có một mánh mới: phân tử có thể nghỉ ở ba hình dạng, một thẳng và hai gập. Một chương trình tính một hình dạng thì không biết đến các hình dạng kia. Chương 7 tìm ra phần chúng thêm vào, $\qty{7.87}{J/(mol K)}$ (@ex:cnf-entropy). Đó là gấp mười lần độ lệch của ethane, và là 2,3 kJ/mol trong $TS$. Không quy tắc nào cho các sóng mềm tìm ra được nó.

Chúng tôi chờ đợi gì ở lần chạy butane của chính mình? Entropy tính từ một hình dạng của nó hẳn sẽ quá thấp, và các hình dạng còn thiếu hẳn là phần lớn nhất. Quy tắc trộn hạ entropy của mọi sóng dưới khoảng 200 cm⁻¹, nên nó có thể làm hàng ấy *tệ hơn*. Đây là một điều chờ đợi. Lần chạy chưa xong, và nó có thể nói với chúng tôi một điều khác (@rem:ens-to-come).

::: check chk:the-soft-ones
1. Danh sách sóng của một phân tử, do chúng tôi nghĩ ra cho câu hỏi này, bắt đầu bằng 31, 74, 122, 263 và 790 cm⁻¹. Bạn sẽ xem lại những sóng nào trước khi tin entropy, và vì sao không cần xem các sóng kia?
2. Một chương trình tìm thấy một sóng ở 12 cm⁻¹, và với một lưới mịn hơn thì ở 25 cm⁻¹. Nếu không sửa gì, $TS$ của hai lần khác nhau bao nhiêu? Hãy dùng @eq:ens-soft.
3. Vì sao một sóng 1600 cm⁻¹ giữ nguyên entropy của nó dưới quy tắc trộn?
:::
