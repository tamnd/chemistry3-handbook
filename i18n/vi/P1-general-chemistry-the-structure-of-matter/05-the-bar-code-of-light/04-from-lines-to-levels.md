---
title: Từ vạch đến mức
source: content/P1-general-chemistry-the-structure-of-matter/05-the-bar-code-of-light/04-from-lines-to-levels.md
source_hash: 16f7d4f0
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy lấy các gói của ba vạch hydrogen, với bước sóng đo trong chân không. Hai vạch là tử ngoại, một vạch là vạch đỏ.

| bước sóng, nm | $n_1$ và $n_2$ | năng lượng một gói, eV |
|---|---|---|
| 121,57 | 1 và 2 | 10,199 |
| 656,46 | 2 và 3 | 1,889 |
| 102,57 | 1 và 3 | 12,088 |

Cộng hai năng lượng đầu lại. Tổng là 12,088 eV, đúng bằng số thứ ba.

Hãy nghĩ đến một cầu thang có các bậc không đều. Bạn đi từ bậc thứ ba xuống bậc thứ nhất. Bạn có thể nhảy một lần, hoặc đứng ở bậc thứ hai một lát rồi nhảy tiếp. Độ cao mất đi vẫn như nhau. Các gói của hydrogen cộng lại với nhau như thể electron bước xuống một cầu thang như thế, và @fig:lin-uneven-stair vẽ các bậc của nó.

::: figure fig:lin-uneven-stair {fig=p1-05-uneven-stair width=1}
Một cầu thang, đi xuống theo hai cách. Các độ cao là ba năng lượng trong bảng, vẽ đúng tỉ lệ. Độ cao ở đây là năng lượng, và trong nguyên tử không có cầu thang nào.
:::

## Mỗi vạch là một hiệu {#sec:lin-a-line-is-a-difference}

Bây giờ hãy nói điều đó mà không cần cầu thang. Electron trong nguyên tử không thể có năng lượng nào cũng được. Nó chỉ có thể có một số giá trị nhất định, và mỗi giá trị được phép là một **mức năng lượng**. Khi electron ở yên trên một mức, nguyên tử không phát ánh sáng. Khi nó đi từ mức cao xuống mức thấp, nguyên tử mất năng lượng, và một [[photon]] mang năng lượng ấy đi:
$$ h\nu = E_\text{trên} - E_\text{dưới}. $$ {#eq:lin-jump}

@fig:lin-three-views-lamp đi theo vạch đỏ từ cái ống đến các kí hiệu. Năng lượng từ đâu ra? Từ dòng điện. Các electron của dòng điện va vào nguyên tử của chất khí và nâng chúng lên những mức cao hơn. Nguyên tử như vậy là một [nguyên tử kích thích]{.idx}, viết là $\ce{H}^*$. Nó không ở trên cao được lâu. Nó tự rơi xuống, và ánh sáng phát ra.

::: figure fig:lin-three-views-lamp {fig=p1-05-three-views-lamp width=1}
Vạch đỏ của hydrogen, nhìn theo ba cách. Ở giữa, lên một bậc nghĩa là có nhiều năng lượng hơn. Điều đó không có nghĩa là electron ở cao hơn trong ống, và dấu chấm không cho biết electron ở đâu.
:::

Bây giờ những chỗ tối trong quang phổ đã có lí do. Một màu vắng mặt khi không có hai mức nào cách nhau đúng khoảng ấy.

Quy tắc của mục trước cũng cho ta các mức. Hãy nhìn dáng của nó: hai số hạng, số này trừ số kia.

::: derivation der:lin-ladder (Cái thang của hydrogen)
Nhân định luật trong @eq:lin-rydberg với $hc$. Vế trái là $hc/\lambda$, năng lượng của gói:
$$ h\nu = \frac{hcR_\mathrm{H}}{n_1^2} - \frac{hcR_\mathrm{H}}{n_2^2}. $$
So với @eq:lin-jump. Mức trên có số lớn hơn, $n_2$, và nó đứng trong hiệu với dấu cộng. Vậy ta phải đọc số hạng thứ hai là $E_\text{trên} = -hcR_\mathrm{H}/n_2^2$, và số hạng thứ nhất là $E_\text{dưới} = -hcR_\mathrm{H}/n_1^2$. Hằng số đứng trước là
$$ hcR_\mathrm{H} = \qty{1239.84}{eV.nm} \times \qty{1.09678e-2}{1/nm} = \qty{13.598}{eV}. $$
Mỗi số nguyên dương có một mức:
$$ E_n = -\frac{\qty{13.598}{eV}}{n^2}, \qquad n = 1, 2, 3, \ldots $$ {#eq:lin-ladder}
:::

Trong bước này có một điều là do ta chọn. Bạn có thể cộng cùng một năng lượng vào mọi mức mà không vạch nào dịch chuyển, vì các vạch chỉ biết đến hiệu (@fig:lin-shift-the-zero). Ta đã chọn số không cho mức có $n$ lớn vô cùng. Lát nữa bạn sẽ thấy số không ấy có ý nghĩa gì.

::: lean der:lin-ladder
**Máy tính đã kiểm tra điều này.** Lean đã kiểm tra rằng không có cái thang nào khác cho những vạch này, một khi các mức có $n$ lớn tiến gần đến không bao nhiêu tuỳ ý. Nó cũng kiểm tra vì sao các vạch của một dãy chen chúc lại. Bước nhảy bắt đầu càng cao thì cho càng nhiều năng lượng. Mọi bước nhảy xuống mức $n_1$ đều ở dưới $hcR_\mathrm{H}/n_1^2$, và chúng tiến gần đến giới hạn này bao nhiêu tuỳ ý. @eq:lin-jump và @eq:lin-rydberg được đưa vào nguyên như thế, cho mọi số nguyên dương. Việc hydrogen tuân theo chúng không nằm trong chứng minh. Điều đó chỉ các vạch đo được mới cho thấy.
:::

::: figure fig:lin-shift-the-zero {fig=p1-05-shift-the-zero width=0.85}
Một cái thang với hai cách chọn số không. Cả bốn con số bên cạnh các mức đều khác nhau. Các mũi tên thì giống nhau, và chỉ các mũi tên mới đo được bằng cách tử.
:::

Sáu mức đầu tiên là $-13{,}598$, $-3{,}400$, $-1{,}511$, $-0{,}850$, $-0{,}544$ và $-0{,}378$ eV. Dấu trừ rất dễ làm ta nhầm. $-1{,}511$ *lớn hơn* $-3{,}400$, cũng như 2 độ dưới không ấm hơn 3 độ dưới không. @fig:lin-lines-over-levels treo bốn vạch bạn thấy được lên trên các bước nhảy của chúng.

::: figure fig:lin-lines-over-levels {fig=p1-05-lines-over-levels width=1}
Dải ở trên cho màu, cái thang cho năng lượng. Mũi tên nào cũng đứng dưới vạch của nó, và số bên cạnh là năng lượng tính bằng eV. Mức $n = 1$ nằm rất xa bên dưới mép hình này, thấp hơn mức 2 tới 10,2 eV.
:::

Mọi vạch nhìn thấy đều kết thúc ở mức 2. Vậy ra đây là số hai của Balmer: đó là bậc mà những bước nhảy này đáp xuống. Các vạch Lyman đáp xuống mức 1, các vạch Paschen đáp xuống mức 3. @fig:lin-jumps-and-lines đặt các bước nhảy của cả ba dãy cạnh nhau.

::: figure fig:lin-jumps-and-lines {fig=p1-05-jumps-and-lines width=1 interactive=jumps-and-lines}
Bốn mức, mọi bước nhảy giữa chúng, và những vạch mà chúng cho ra, tính bằng nm. Trục được nén lại để tử ngoại và hồng ngoại đều vừa. Quãng từ mức 2 xuống mức 1 được cắt ngắn. Trên trang web, bạn tự chọn hai mức.
:::

## Bốn vạch cần mấy mức? {#sec:lin-how-many-levels}

Hãy lấy hình bạn đã vẽ ở đầu chương ra. Bạn có vẽ bốn mức, mỗi vạch một mức không? Vậy thì nó giống hình A trong @fig:lin-lines-are-not-levels. Câu hỏi này khó hơn vẻ ngoài của nó. Trong một nghiên cứu, hơn một nghìn sinh viên đại học được hỏi về các mức đứng sau một quang phổ vạch, và họ gặp khó khăn lớn [@ivanjek2015].

::: figure fig:lin-lines-are-not-levels {fig=p1-05-lines-are-not-levels width=1}
Hai câu trả lời cho cùng một câu hỏi. Trong hình A, mũi tên kết thúc ở đâu? Nó kết thúc trên tờ giấy, chứ không phải trên một mức.
:::

Trong hình A, electron đứng trên một mức rồi rơi vào chỗ không có gì. Nhưng một lần rơi cần có hai đầu, và ánh sáng mang hiệu giữa hai đầu ấy. Hình B mới đúng. Bốn vạch cần năm mức, từ 2 đến 6.

Chiều ngược lại cũng vậy. Với bốn mức, bạn có sáu cách chọn một cặp: 4 và 3, 4 và 2, 4 và 1, 3 và 2, 3 và 1, 2 và 1. Vậy bốn mức có thể cho sáu vạch, như @fig:lin-jumps-and-lines cho thấy. Trong $N$ mức, mỗi mức ghép được với $N - 1$ mức khác, và cặp nào cũng bị đếm từ hai phía, nên $N$ mức cho nhiều nhất $N(N-1)/2$ vạch. Ít mức mà nhiều vạch. Vì thế danh sách vạch của một nguyên tố thì dài, còn danh sách mức của nó thì ngắn.

::: pitfall pit:lin-a-line-is-not-a-level (Vạch không phải là mức)
"Vạch đỏ của hydrogen là mức năng lượng ở 1,889 eV." Không có mức nào của hydrogen mang năng lượng ấy. Hai mức nằm ở $-1{,}511$ và $-3{,}400$ eV, còn 1,889 eV là quãng giữa chúng. Khi thấy bước sóng của một vạch, hãy hỏi ngay: từ đâu, đến đâu?
:::

## Đỉnh của cái thang {#sec:lin-top-of-the-ladder}

Vẽ đúng tỉ lệ thì cái thang trông rất lạ. Nó ở trong @fig:lin-ladder-to-zero. Bậc đầu tiên lớn hơn hẳn các bậc khác, còn gần đỉnh thì các bậc sát nhau đến mức ngòi bút không vẽ tách ra được.

::: figure fig:lin-ladder-to-zero {fig=p1-05-ladder-to-zero width=0.85}
Các mức của hydrogen, vẽ đúng tỉ lệ trên một thang. Dưới số không, electron thuộc về nguyên tử, và chỉ các mức là được phép. Trên số không, nó tự do, và có thể có năng lượng bất kì.
:::

Số không là năng lượng của một electron đã rời hạt nhân và đứng yên ở rất xa. Electron trong nguyên tử có ít năng lượng hơn thế, nên năng lượng của nó âm. Con số cho biết phải trả bao nhiêu để đưa electron ra ngoài. Từ mức 1 phải trả 13,598 eV, và đó là [[ionization-energy>|năng lượng ion hoá]] của hydrogen. Phép đo cho 13,5984 eV [@sansonetti2005]. Với một mol nguyên tử, đó là $13{,}598 \times 96{,}485 = 1312$ kJ. Bây giờ cảnh chen chúc ở cuối dãy Balmer rất dễ đọc: đó là những bước nhảy từ các bậc trên cùng, nơi electron gần như đã tự do, xuống mức 2.

Cái thang có dừng lại ở $n = 6$ không? Không. Nhưng một nguyên tử ở mức cao chỉ cần bị chạm nhẹ là mất electron, nên trong một ngọn đèn có nhiều khí, bạn không tìm thấy những vạch cao nhất.

## Cũng vạch ấy, nhưng tối {#sec:lin-the-same-line-dark}

Electron cũng có thể đi lên, nếu nguyên tử nhận được đúng lượng năng lượng cần thiết. Một photon có thể mang đến. Khi ấy photon biến mất, và phía sau chất khí thiếu mất màu của nó. @fig:lin-up-and-down cho thấy cả hai chiều. Quang phổ có những vạch tối như vậy là một [quang phổ hấp thụ]{.idx}.

::: figure fig:lin-up-and-down {fig=p1-05-up-and-down width=1}
Một cặp mức, hai quang phổ. Vạch sáng và vạch tối có cùng bước sóng, vì đường lên dài đúng bằng đường xuống.
:::

Sau đó nguyên tử lại rơi xuống, và phát ra ánh sáng đúng màu ấy. Sao nó không lấp đầy vạch tối? Ánh sáng đến từ một phía, còn khi phát ra thì nó đi mọi hướng. Chỉ một phần nhỏ đi tiếp về phía mắt bạn.

Quang phổ hấp thụ có ít vạch hơn ánh sáng của đèn. Một photon chỉ nâng được electron từ mức mà electron đang đứng. Trong hydrogen lạnh, mọi nguyên tử đều ở mức 1, tức là [trạng thái cơ bản]{.idx}, nên chất khí nhận các vạch Lyman và để vạch đỏ đi qua. Vạch đỏ chỉ thành vạch tối ở nơi đã có sẵn một số nguyên tử ở mức 2. Muốn thế phải có nhiệt độ cao, và những ngôi sao trắng có nhiệt độ ấy.

Một photon có năng lượng không khớp thì đi xuyên qua chất khí. Có một ngoại lệ, nằm ở phần tô nền trong @fig:lin-ladder-to-zero. Có hơn 13,598 eV thì photon nào cũng giải phóng được electron từ mức 1, vì trên số không năng lượng nào cũng được phép. Phần còn thừa trở thành chuyển động của electron.

## Đầu nào ở trên? {#sec:lin-which-end-is-up}

Với hydrogen, ta đã có một công thức. Nếu chỉ có danh sách các vạch mà không có công thức, bạn có tìm được các mức không? Hãy thử với ba năng lượng ở đầu mục này. Đặt mức thứ nhất ở 0. Đặt mức tiếp theo cách nó một khoảng vừa bằng một vạch, và làm tiếp cho đến khi vạch nào cũng là hiệu của hai mức. Nếu bị kẹt, hãy quay lại và thử về phía kia. Máy tính rất kiên nhẫn với công việc như thế, và những dòng Go sau đây làm việc đó:

```go file=examples/P1/levels-from-lines/main.go region=ladder
// ladder adds at most more levels, until each line is a difference.
func ladder(levels, lines []float64, more int) []float64 {
    open := unexplained(levels, lines)
    if len(open) == 0 {
        return levels
    }
    if more == 0 {
        return nil
    }
    for _, line := range open {
        for _, e := range levels {
            for _, next := range []float64{e + line, e - line} {
                try := append(slices.Clone(levels), next)
                if found := ladder(try, lines, more-1); found != nil {
                    return found
                }
            }
        }
    }
    return nil
}
```

`levels` chứa các mức đã tìm được cho đến lúc này. Hàm ngắn `unexplained` cho biết những vạch chưa phải là hiệu của hai mức nào trong số đó. Toàn bộ chương trình nằm trong thư mục `examples/P1/levels-from-lines` ở kho mã của sách.

Với ba vạch này có hai đáp án. Một cái thang có các mức ở 0; 1,89 và 12,09 eV, cái kia ở 0; 10,20 và 12,09 eV. Cái thứ hai là hydrogen. Cái thứ nhất cũng là cái thang ấy lộn ngược, và nó cho các vạch y như vậy, vì các hiệu y như vậy. Thế là các vạch của một ngọn đèn không nói được cho bạn biết đầu nào ở trên. Vạch tối thì nói được. Hydrogen lạnh nhận 10,20 và 12,09 eV và để 1,89 eV đi qua. Các nguyên tử của nó đứng ở mức mà từ đó hai bước lớn bắt đầu, và đó là mức thấp nhất.

::: check chk:from-lines-to-levels
1. Một photon đưa hydrogen từ mức 1 lên mức 4. Nó phải có năng lượng bao nhiêu? Khi đi xuống, những nguyên tử như thế có thể cho bao nhiêu vạch khác nhau?
2. Một nguyên tử của một nguyên tố tưởng tượng có các mức ở $-9{,}0$, $-5{,}0$ và $-3{,}0$ eV. Các photon của nó có những năng lượng nào?
3. Có người dời cả ba mức của nguyên tố ấy lên 2 eV. Các vạch thay đổi thế nào?
4. Một photon 11,0 eV gặp một nguyên tử hydrogen lạnh. Điều gì xảy ra? Với 15,0 eV thì sao?
5. Hãy xếp theo năng lượng từ thấp đến cao: $n = 5$, $n = 1$, một electron tự do đứng yên, $n = 2$.
:::
