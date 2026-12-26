---
title: Một số đoán tốt hơn
source: content/T1-chemical-engineering-principles/11-the-whole-flow-sheet/04-a-better-guess.md
source_hash: 5b7eebd1
translator: agent:vi-2026-12
reviewed_by: ""
---

Hai trăm vòng, chỉ vì argon quá chậm. Nhưng chẳng phải ngay sau hai vòng bạn đã biết mỗi bước bằng 0,975 lần bước trước rồi sao? Thế thì đi hết cả quãng đường làm gì? Bạn có thể tính xem nó dừng ở đâu.

Trong mục này, bạn làm việc đó với một cây thước.

## Cầu thang {#sec:wfs-staircase}

::: figure fig:wfs-staircase {fig=t1-11-staircase width=1 interactive=wfs-staircase-slider}
Các vòng vẽ thành một cầu thang. Đường dốc hơn là "số quay về bằng số tôi đoán". Đường thoải hơn là số nhà máy trả lại cho mỗi số đoán. Trong hình động, bạn thay đổi độ dốc của đường nhà máy.
:::

Hãy vẽ hai đường thẳng vào cùng một hình (@fig:wfs-staircase). Sang phải là số bạn đoán, lên trên là số quay về. Đường thứ nhất là quy tắc của nhà máy, $g$. Với chất phản ứng, nó bắt đầu ở độ cao 77,2 và cứ sang phải một bước thì lên 0,78. Đường thứ hai gồm những điểm mà hai số bằng nhau.

Bây giờ hãy đi một vòng. Từ số đoán, đi thẳng lên đến đường của nhà máy: đó là số quay về. Đi ngang sang đường hai số bằng nhau: số ấy trở thành số đoán tiếp theo. Lại đi lên, lại đi ngang. Bạn leo một cầu thang nằm giữa hai đường, và các bậc nhỏ dần. Trên cùng, hai đường cắt nhau, và đó là đích: đưa vào bao nhiêu thì ra bấy nhiêu.

Cầu thang của argon trông thế nào? Đường nhà máy của nó có độ dốc 0,975, gần bằng độ dốc 1 của đường kia. Giữa hai đường chỉ có một khe hẹp. Vì vậy các bậc thấp, có rất nhiều bậc, và chỗ cắt nhau ở rất xa.

Còn khi không có dòng xả? Lúc ấy độ dốc bằng 1. Hai đường song song và không bao giờ gặp nhau. Cầu thang cứ lên mãi. Đó là điều bạn đã thấy ở @ex:rec-no-purge: một vòng không có lối ra thì không có đích đứng yên, nên không phương pháp nào tìm ra đích được.

## Nhảy theo đường thẳng {#sec:wfs-jump}

Hai điểm là đủ cho một đường thẳng. Mà sau hai vòng thì bạn có hai điểm.

::: figure fig:wfs-jump-along-the-line {fig=t1-11-jump-along-the-line width=1}
Hai vòng cho hai điểm. Đường thẳng qua hai điểm ấy cắt đường hai số bằng nhau ở đích của mọi vòng.
:::

::: theorem thm:wfs-jump (Bước nhảy)
Hai số đoán $x_0$ và $x_1$ cho hai số quay về là $g_0$ và $g_1$. Đường thẳng qua hai điểm này có độ dốc
$$ q = \frac{g_1 - g_0}{x_1 - x_0} , $$
và nếu $q$ khác 1 thì nó cắt đường hai số bằng nhau tại
$$ x^* = x_1 + \frac{g_1 - x_1}{1 - q} . $$ {#eq:wfs-jump}
Nếu quy tắc của nhà máy là một đường thẳng thì $x^*$ là điểm bất động của nó, và bước nhảy đúng chính xác. Hai số đoán phải khác nhau.
:::

::: lean thm:wfs-jump
**Máy tính đã kiểm tra điều này.** Lean kiểm tra đường thẳng qua hai số đoán khác nhau cắt đường hai số bằng nhau ở đâu: tại $x^*$ và không ở chỗ nào khác, nếu $q$ khác 1. Nó cũng kiểm tra rằng bước nhảy rơi đúng vào điểm bất động khi quy tắc của nhà máy là một đường thẳng. Quy tắc của một nhà máy thật thường cong. Khi ấy bước nhảy chỉ là một số đoán mới. Nó thường tốt hơn, nhưng chứng minh này không nói điều đó.
:::

Bạn đã biết công thức này rồi, chỉ là nó mặc áo khác. $g_1 - x_1$ là mức thay đổi của vòng cuối. Bước nhảy bảo: hãy đi bước ấy, rồi cộng luôn mọi bước sẽ đến sau. Với $q = 0{,}5$, bước dài gấp đôi. Với $q = 0{,}975$, bước dài gấp 40 lần.

::: example ex:wfs-jump (Argon trong hai vòng)
*Câu hỏi.* Từ một vòng rỗng, lần đầu argon quay về là 0,975 mol, và vòng thứ hai là 1,925625 mol. Nó dừng ở đâu?

*Hai điểm.* $x_0 = 0$ cho $g_0 = 0{,}975$. Đó là số đoán tiếp theo, vậy $x_1 = 0{,}975$, và nó cho $g_1 = 1{,}925625$.

*Độ dốc.* $q = (1{,}925625 - 0{,}975)/(0{,}975 - 0) = 0{,}975$.

*Bước nhảy.* $x^* = 0{,}975 + (1{,}925625 - 0{,}975)/(1 - 0{,}975) = 0{,}975 + 0{,}950625/0{,}025 = 39{,}0$ mol.

*Kiểm tra.* Đi một vòng từ 39,0: $0{,}975 \times (1 + 39{,}0) = 39{,}0$. Vào bao nhiêu, quay về bấy nhiêu.

*Trả lời.* 39,0 mol, chỉ sau hai vòng chứ không phải hai trăm.

*Nhìn lại.* Sao chúng tôi viết nhiều chữ số thế? Hãy thử với 0,98 và 1,93, làm tròn như trong bảng của @ex:wfs-rounds. Khi đó $q = 0{,}969$, và bước nhảy rơi xuống 32 mol. Khi độ dốc gần 1 như vậy, hai đường gần như song song, và lệch một sợi tóc ở đầu này thì chỗ cắt nhau đã lệch đi rất xa.
:::

Với chất phản ứng, hai vòng cũng đủ: 77,22 và 137,45 cho 351,0 mol. Làm tròn thành 77,2 và 137,5 thì được 353 mol. Ở đây việc làm tròn ít hại hơn nhiều, vì độ dốc là 0,78.

Người ta gọi bước nhảy này là phương pháp Wegstein, theo tên người đã mô tả nó trên một tạp chí năm 1958 [@wegstein1958]. Chúng tôi mới chỉ đọc tên bài báo của ông. Các chương trình tính sơ đồ dòng đã sớm có phương pháp này, bên cạnh cách đi từng vòng thông thường [@biegler1996].

## Những vòng đu đưa, và những vòng chạy xa {#sec:wfs-run-away}

Cho đến giờ, độ dốc nào cũng nằm giữa 0 và 1. Có thể khác không? Hãy lấy hai nồi của Chương 8. Hơi nước của nồi thứ nhất đun nồi thứ hai, và cả hai cùng nhau phải làm bay hơi 769,2 kg nước trong một giờ.

::: example ex:wfs-two-pans (Hai nồi, hai cách đi vòng)
*Câu hỏi.* Nồi thứ nhất làm bay hơi bao nhiêu nước? Trong @ex:enf-two-pans bạn đã giải hai phương trình. Bây giờ hãy đoán.

*Hai cuốn sổ.* Nước: $m_1 + m_2 = 769{,}2$. Nhiệt của nồi thứ hai, sau khi gộp các con số: $2104{,}5\,m_1 + 152\,000 = 2357{,}7\,m_2$.

*Số đoán đầu tiên.* Mỗi nồi làm một nửa: $m_1 = 384{,}6$ kg.

*Cách A.* Dùng sổ nhiệt trước. Sổ này cho $m_2 = 407{,}8$ kg. Rồi sổ nước cho số đoán tiếp theo, $m_1 = 769{,}2 - 407{,}8 = 361{,}4$ kg. Tiếp tục: 382,1; 363,7; 380,1. Số đoán nhảy qua nhảy lại, mỗi lần một ít hơn. Nó sẽ lặng, nhưng cần nhiều vòng.

*Cách B.* Dùng sổ nước trước. Sổ này cho $m_2 = 384{,}6$ kg. Rồi sổ nhiệt cho $m_1 = 358{,}6$ kg. Tiếp tục: 387,7; 355,2; 391,6. Nó cũng nhảy qua nhảy lại, nhưng mỗi lần một *nhiều hơn*. Cách này không bao giờ đến đích.

*Bước nhảy.* Lấy hai vòng đầu của cách dở: $x_0 = 384{,}6$ cho 358,65, và $x_1 = 358{,}65$ cho 387,72. Vậy
$$ q = \frac{\qty{387.72}{} - \qty{358.65}{}}{\qty{358.65}{} - \qty{384.6}{}} = \qty{-1.12}{} , \qquad x^* = \qty{358.65}{} + \frac{\qty{387.72}{} - \qty{358.65}{}}{1 + \qty{1.12}{}} = \qty{372.4}{kg} . $$

*Trả lời.* 372,4 kg ở nồi thứ nhất và 396,8 kg ở nồi thứ hai. Đó là kết quả của Chương 8, và nó đến từ những vòng đang chạy ra xa.

*Nhìn lại.* Hai cuốn sổ trong hai cách là như nhau. Chỉ có *thứ tự* dùng chúng là khác. Vậy nếu một bảng của bạn chạy ra xa, đừng trách nhà máy. Hãy đi vòng theo chiều kia, hoặc nhảy.
:::

Độ dốc cho bạn biết cả câu chuyện:

| Độ dốc của đường nhà máy | Các vòng làm gì |
| ----------------- | -------------------------------------- |
| giữa 0 và 1 | cầu thang đi lên đến đích |
| giữa $-1$ và 0 | đường xoắn đu đưa và đi vào đích |
| lớn hơn 1 | cầu thang chạy ra xa |
| nhỏ hơn $-1$ | đường xoắn chạy ra xa |

Giữa $-1$ và 1 thì các vòng tìm được đích, và độ dốc càng gần 0 thì càng nhanh. Ở 1 thì không có đích. Ở $-1$ thì số đoán nhảy qua nhảy lại mãi mãi giữa hai con số.

## Khi đường ấy cong {#sec:wfs-curve}

Với đường thẳng, bước nhảy đúng chính xác. Đường của nhà máy có thẳng không? (Với đường cong, bảng trên vẫn dùng được ở gần chỗ cắt nhau, theo độ dốc của đường cong ở đó.) Trong vòng của ta thì thẳng, vì một phần năm phản ứng, dù khí pha trộn thế nào. Trong một thiết bị phản ứng thật, argon gây cản trở: càng nhiều argon thì càng ít chất phản ứng. Khi đó đường bị cong.

::: figure fig:wfs-jump-that-misses {fig=t1-11-jump-that-misses width=1}
Một nhà máy có đường cong. Bước nhảy từ hai vòng đầu rơi quá sang phải. Đi thêm vài vòng từ đó rồi nhảy lần thứ hai thì sửa được.
:::

Cho @fig:wfs-jump-that-misses, chúng tôi tự đặt ra một quy tắc như thế: phần phản ứng là 24 phần trăm trừ đi một nửa tỉ lệ argon, và argon đã ở giá trị cuối ngay từ đầu. Đây là một mô hình để chơi, không phải số đo của thiết bị phản ứng nào. Từ vòng rỗng, chất phản ứng quay về là 87,2 rồi 154,1 mol. Bước nhảy rơi vào 372,5 mol. Đích thật là 352,4 mol.

Vậy bước nhảy có hỏng không? Trước khi nhảy còn thiếu 198 mol. Sau khi nhảy thì thừa 20 mol. Chưa phải đích, nhưng đó là một số đoán tốt hơn nhiều. Từ đó đi hai vòng, được 367,4 và 363,6 mol, rồi nhảy lần nữa. Bạn rơi đúng 352,4 mol. Với đường cong, bạn không nhảy một lần là xong. Bạn đi vòng, nhảy, đi vòng, nhảy.

Có hai chuyện có thể hỏng, và nên biết trước khi gặp.

- *Bước nhảy rơi vào chỗ vô lí.* Nếu độ dốc gần 1 thì bước nhảy dài, và có thể rơi xuống dưới 0. Không ống nào có dòng nhỏ hơn 0. Những người đầu tiên dùng phương pháp này đã gặp chuyện ấy trong chương trình của mình, và họ đặt giới hạn cho bước nhảy [@barchers1975]. Khi bạn gặp, hãy đi thêm hai vòng thông thường rồi thử lại.
- *Các dòng ảnh hưởng lẫn nhau.* Nếu argon làm thay đổi phần hydrogen phản ứng, thì đường của hydrogen dịch chuyển trong lúc bạn đang leo. Chỉ nhảy khi tỉ số của các mức thay đổi đã ổn định.

Sau mỗi lần nhảy, hãy đi một vòng. Chỉ mất một phút, và bạn biết mình đã đáp đúng chỗ chưa.

::: figure fig:wfs-check-staircase {fig=t1-11-check-staircase width=1}
Câu hỏi tự kiểm tra. Ba nhà máy và ba chỗ bắt đầu. Trong hình nào thì số đoán chạy ra xa?
:::

::: check chk:wfs-jump
1. Trả lời câu hỏi của @fig:wfs-check-staircase.
2. Số đoán 100 cho số quay về 90, và số đoán 90 cho 84. Đích ở đâu?
3. Trong cách A của @ex:wfs-two-pans, độ dốc là $-0{,}89$. Nếu độ dốc là $-0{,}1$ thì các vòng sẽ làm gì?
4. Với một vòng không có dòng xả, có người dùng @eq:wfs-jump và gặp phép chia cho 0. Công thức đang muốn nói gì với anh ấy?
:::
