---
title: Vặn nhỏ vòi lại
source: content/E2-environmental-chemistry/01-where-it-goes/04-turn-the-tap-down.md
source_hash: 89d93878
translator: agent:vi-2026-12
reviewed_by: ""
---

## Nguồn giảm một nửa, rồi bạn chờ {#sec:wdg-tap-down}

Một thị trấn quyết định giảm một nửa những gì các ống khói thải ra. Việc ấy làm xong trong một đêm. Sáng hôm sau không khí thế nào?

Hãy lấy cuốn sổ ra và đi từng bước. Trước khi thay đổi, lượng chứa là 100 đơn vị, và thời gian lưu là một ngày. Vậy nguồn là 100 đơn vị mỗi ngày, và mất đi cũng bấy nhiêu. Bây giờ nguồn là 50 đơn vị mỗi ngày. Ta đi từng bước một phần mười ngày. Trong một bước có 5 đơn vị vào, và một phần mười của lượng chứa đi ra.

| Thời gian, ngày | Lượng chứa lúc đầu | Vào | Ra | Lượng chứa lúc cuối |
| ---: | ---: | ---: | ---: | ---: |
| 0,0 | 100 | 5 | 10 | 95 |
| 0,1 | 95 | 5 | 9,5 | 90,5 |
| 0,2 | 90,5 | 5 | 9,05 | 86,5 |
| 0,3 | 86,5 | 5 | 8,65 | 82,8 |
| 0,4 | 82,8 | 5 | 8,28 | 79,5 |

Hãy tự làm tiếp vài dòng nữa. Lượng chứa giảm, và bước sau nhỏ hơn bước trước. Sau một ngày còn 67,4, và sau ba ngày còn 52,1. Lượng chứa không bao giờ xuống dưới 50, vì ở mức 50 thì ra bằng vào. Trạng thái dừng mới bằng *một nửa trạng thái dừng cũ*. Một nửa nguồn cho một nửa lượng chứa, nhưng không phải ngay sáng hôm sau (@fig:wdg-tap-turned-down).

::: figure fig:wdg-tap-turned-down {fig=e2-01-tap-turned-down width=1}
Nguồn giảm một nửa ở thời điểm 0. Lượng chứa đi theo, lúc đầu nhanh rồi chậm dần, cho đến khi còn một nửa lượng cũ. Các chấm là những bước một phần mười ngày của ta, và đường cong là công thức của mục này. Tính cho thời gian lưu một ngày.
:::

Có một công thức cho đường cong này. Bạn không cần nó để hiểu chương này, nhưng nó giúp bạn khỏi viết nhiều dòng của bảng.

::: derivation der:wdg-approach (Đường tới trạng thái dừng mới)
Hãy nhìn vào *khoảng cách* tới trạng thái dừng mới, $d = m - m_\infty$, chứ đừng nhìn vào chính lượng chứa.

1. Trong một thời gian ngắn $\Delta t$, lượng chứa thay đổi $(S - m/\tau)\,\Delta t$. Đó là định luật của lượng chứa.
2. Ở trạng thái dừng mới, $S = m_\infty/\tau$. Thay vào, ta được thay đổi là $-(m - m_\infty)\,\Delta t/\tau = -d\,\Delta t/\tau$.
3. Vậy trong mỗi khoảng thời gian ngắn, khoảng cách nhỏ đi một *tỉ lệ* cố định của chính nó. Đó là quy tắc của phản ứng bậc nhất, và bạn đã biết đường cong ấy từ Tập P2: $d$ giảm theo $\mathrm{e}^{-t/\tau}$.
4. Gọi $m_0$ là lượng chứa lúc đầu. Khi đó
$$ m(t) = m_\infty + (m_0 - m_\infty)\,\mathrm{e}^{-t/\tau}. $$ {#eq:wdg-approach}
:::

::: lean der:wdg-approach
**Máy tính đã kiểm tra điều này.** Lean kiểm tra cả hai chiều, với mọi thời gian lưu lớn hơn không. Một lượng chứa tuân theo định luật của lượng chứa thì đi theo @eq:wdg-approach ở mọi thời điểm kể từ lúc đầu, và một lượng chứa đi theo đường cong này thì tuân theo định luật. Vậy không có đường cong thứ hai với cùng điểm bắt đầu. Việc lượng thay đổi trong một khoảng thời gian ngắn trở thành tốc độ ở một thời điểm thì đưa vào làm giả thiết. Việc nguồn và thời gian lưu không thay đổi kể từ lúc đầu cũng vậy.
:::

Hãy thử công thức với bảng. Sau một ngày, công thức cho $50 + 50 \times 0{,}368 = 68{,}4$, còn các bước của ta cho 67,4. Các bước đi hơi nhanh, vì suốt cả một bước ta cứ cho một phần mười của lượng chứa *cũ* đi ra. Với bước một phần trăm ngày, bạn được 68,3.

Công thức cũng đúng cho một nguồn tăng lên. Khi đó $m_0$ nhỏ hơn $m_\infty$, và lượng chứa đi lên, lúc đầu nhanh rồi chậm dần.

::: figure fig:wdg-box-with-a-tap {fig=e2-01-box-with-a-tap width=1 interactive=box-with-a-tap}
Một chiếc hộp có vòi. Hãy đặt nguồn và thời gian lưu, rồi chờ. Trong hai thứ ấy, thứ nào quyết định đường cong dừng *ở đâu*, và thứ nào quyết định nó đến đó *sớm hay muộn*? Tính từ @eq:wdg-approach.
:::

Hãy thử hai việc với @fig:wdg-box-with-a-tap. Tăng gấp đôi nguồn và giữ nguyên thời gian lưu. Sau đó tăng gấp đôi thời gian lưu và giữ nguyên nguồn. Điểm dừng ở hai lần giống nhau, còn đường đi tới đó thì không.

## Một, hai, ba lần thời gian lưu {#sec:wdg-what-is-left}

Nếu nguồn ngừng hẳn thì sao? Khi đó $m_\infty = 0$, và phần còn lại là $\mathrm{e}^{-t/\tau}$ của lượng chứa. Có ba con số đáng nhớ (@fig:wdg-what-is-left):

- sau một lần thời gian lưu, còn lại 37 phần trăm;
- sau hai lần thời gian lưu, còn lại 14 phần trăm;
- sau ba lần thời gian lưu, còn lại 5 phần trăm.

::: figure fig:wdg-what-is-left {fig=e2-01-what-is-left width=1}
Phần còn lại sau khi nguồn đã ngừng, theo thời gian tính bằng số lần thời gian lưu. Đường gạch đánh dấu chu kì bán huỷ, ở 0,69 lần thời gian lưu. Hình tính ra.
:::

Vậy thời gian lưu *không phải* là thời gian mà sau đó chất đã hết sạch. Thời gian lưu cũng không phải là chu kì bán huỷ. Một nửa đã mất sau $t_{1/2} = 0{,}693\,\tau$, tức là sớm hơn.

::: example ex:wdg-sulfate-stops (Một vùng thôi đốt than có lưu huỳnh)
Sulfate trong màn mù của một vùng có thời gian lưu 4 ngày. Tất cả các nguồn ngừng trong cùng một ngày. Khi nào thì còn lại một phần mười?

Ta cần $\mathrm{e}^{-t/\tau} = 0{,}1$. Logarit tự nhiên của 10 là 2,303, nên $t = 2{,}303\,\tau = 2{,}303 \times 4 = 9{,}2$ ngày.

*Điều này có nghĩa là:* chưa đến mười ngày, dài chừng một kì nghỉ Tết ở trường. Màn mù là loại ô nhiễm trả lời ngay.
:::

::: example ex:wdg-cfc-stops (Cả thế giới thôi dùng CFC-11)
CFC-11 là một chất khí có chlorine, làm hại tầng ozone. (Chương 4 kể câu chuyện của nó.) Chất này ở lại 52 năm [@wmo2022]. Nếu từ một ngày nào đó không còn gì thải thêm vào không khí, thì một nửa còn lại sau $0{,}693 \times 52 = 36$ năm, và một phần mười còn lại sau $2{,}303 \times 52 = 120$ năm.

*Điều này có nghĩa là:* một em bé sinh đúng ngày ấy có thể thấy nửa đầu mất đi. Còn phần mười cuối cùng là chuyện của các cháu em bé đó.
:::

::: figure fig:wdg-three-stops {fig=e2-01-three-stops width=1}
Ba chất sau khi nguồn của chúng ngừng: sulfate, methane và CFC-11. Ba đường cong là cùng một đường cong. Chỉ có thang ở dưới là khác nhau: ngày, năm và chục năm. Tính với 4 ngày, 9,1 năm và 52 năm.
:::

@fig:wdg-three-stops cho thấy điều cốt lõi của cả chương. Chỉ có một đường cong cho mọi chất, và $\tau$ kéo dãn nó ra. Biết $\tau$ là bạn biết một sai lầm kéo dài bao lâu, kể cả trước khi có ai phạm phải.

::: example ex:wdg-one-factory (Một nguồn nhỏ không bao giờ ngừng)
Năm 2019, thế giới vẫn còn thải ra khoảng 45 Gg CFC-11 trong năm, tức 45 000 tấn [@wmo2022]. Như vậy có nhiều không?

*Trong một năm:* một mol nặng 137,4 g, nên đó là $3{,}28\times 10^{8}$ mol. Trải đều trong $1{,}77\times 10^{20}$ mol không khí, tỉ lệ là $1{,}85\times 10^{-12}$, tức 1,9 ppt.

*Nếu cứ thế mãi mãi:* lượng chứa sẽ dừng ở $S\tau = 45 \times 52 = 2340$ Gg, tức $1{,}85 \times 52 = 96$ ppt.

*Điều này có nghĩa là:* một chất khí ở lại 52 năm thì dồn lại thành 52 lần nguồn của một năm. Cũng 45 000 tấn mỗi năm, nhưng của một chất ở lại 4 ngày, thì chỉ dồn lại chừng 500 tấn. Nguồn như nhau. Thời gian ở lại quyết định nguồn ấy gây ra điều gì.
:::

## Vẫn còn tăng {#sec:wdg-still-rising}

Bây giờ đến câu hỏi của trang đầu. Nguồn của một chất khí đã tăng nhiều năm. Từ hôm nay nguồn giữ nguyên. Lượng chứa sẽ thế nào?

Lượng chứa vẫn tiếp tục tăng. Trong lúc nguồn tăng, lượng mất đi chạy theo sau. Lượng mất đi là một tỉ lệ của lượng chứa, mà lượng chứa thì chưa đuổi kịp. Vậy hôm nay nguồn vẫn lớn hơn lượng mất đi. Chừng nào còn như thế thì lượng chứa còn tăng, và việc nguồn thôi tăng chẳng thay đổi gì ở đây. Chỉ khi lượng mất đi đã bằng nguồn thì lượng chứa mới đứng yên (@fig:wdg-source-steady).

::: figure fig:wdg-source-steady {fig=e2-01-source-steady-store-grows width=1}
Ở trên: nguồn, tăng trong bốn mươi năm rồi giữ nguyên. Đường đứt là lượng mất đi. Ở dưới: lượng chứa. Hãy nhìn vào năm mà nguồn thôi tăng. Lượng chứa không hề để ý. Tính cho thời gian lưu hai mươi năm, với các đơn vị tự nghĩ ra.
:::

Bạn đã vẽ khác đi phải không? Vậy là bạn có nhiều bạn đồng hành giỏi. John Sterman và Linda Booth Sweeney đã đưa một câu hỏi kiểu này cho các học viên cao học của Viện Công nghệ Massachusetts [@sterman2007]. Câu hỏi nói về các khí nhà kính. Phần lớn họ tin rằng lượng khí trong không khí có thể giữ nguyên trong khi lượng thải ra vẫn ở *trên* lượng bị lấy đi. Hai tác giả so sánh điều ấy với niềm tin rằng một cái bồn sẽ không bao giờ tràn, dù nước vào nhanh hơn nước ra. Đó là những người giải được những phương trình khó hơn nhiều. Vậy đây không phải chuyện thông minh hay không. Con mắt lấy hình dạng của đường cong này gán cho đường cong kia.

*Một thói quen tốt hơn:* đừng bao giờ hỏi trước tiên "nguồn đang tăng hay giảm?". Hãy hỏi "nguồn đang ở trên hay ở dưới lượng mất đi?"

::: check chk:wdg-still-rising
Một chất khí có thời gian lưu 50 năm. Năm 2030, nguồn của nó lớn gấp đôi lượng mất đi.

1. Năm 2031, nguồn giảm một phần mười. Lượng chứa tăng hay giảm?
2. Nguồn phải giảm bao nhiêu phần thì lượng chứa mới giữ nguyên?
3. Người ta cắt nguồn đúng chừng ấy rồi giữ nguyên. Có khi nào lượng chứa trở về giá trị nhỏ hơn của năm 2000 không?
:::
