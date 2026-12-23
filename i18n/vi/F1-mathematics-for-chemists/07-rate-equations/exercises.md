---
title: Bài tập
source: content/F1-mathematics-for-chemists/07-rate-equations/exercises.md
source_hash: 392bc8df
translator: agent:vi-2026-12
reviewed_by: ""
---

Một sao là bước đầu. Hai sao cần hai ý. Ba sao có thể mất cả buổi tối, và mỗi bài ấy có một gợi ý ở phần lời giải. Trước khi tính, hãy đọc phương trình. Đường cong đi lên hay đi xuống, và nó dừng ở đâu? Hãy viết điều đó ra trước, để kết quả của bạn có cái mà đối chiếu. Mọi bình, bể và hạt nhân ở đây đều là bài tính trên giấy.

## Những bước đầu

::: exercise exr:req-fields {level=1 kind=data views=true}
@fig:req-prob-field có ba trường độ dốc, và đây là bốn quy tắc: (1) $0{,}6 - 0{,}2\,c$, (2) $0{,}8 - 0{,}2\,t$, (3) $-0{,}25\,c$, (4) $0{,}2\,c$. Mỗi quy tắc là vế phải của một phương trình $\mathrm{d}c/\mathrm{d}t = \ldots$, với $c$ tính bằng mol/L và $t$ bằng giờ. Quy tắc nào thuộc về trường nào? Còn thừa một quy tắc. Hãy vẽ các vạch ngắn của nó ở các độ cao 0, 1, 2 và 4, và một đường cong đi theo chúng.
:::

::: figure fig:req-prob-field {fig=f1-07-prob-field width=1}
Cho @exr:req-fields. Ba trường độ dốc không ghi phương trình.
:::

::: exercise exr:req-test-it {level=1 kind=derivation}
Một chất xúc tác tốt dần theo thời gian, và có người viết $\mathrm{d}c/\mathrm{d}t = -a\,t\,c$. Một người bạn đưa ra nghiệm $c = c_0\,\mathrm{e}^{-at^2/2}$. Hãy thử nó: lấy độ dốc rồi thay trở lại. Điểm xuất phát có đúng không? $a$ có đơn vị gì? Đường cong này có một chu kì bán huỷ luôn như nhau không?
:::

::: exercise exr:req-two-lives {level=1 kind=computation}
Một chất trong nước bị phân huỷ theo phản ứng bậc một. Sau 30 phút đã mất 12 phần trăm. Hãy tìm $k$, chu kì bán huỷ và thời gian sống trung bình. Khi nào chỉ còn 1 phần trăm?
:::

::: exercise exr:req-which-is-b {level=1 kind=data}
@fig:req-prob-curves có bốn đường cong không ghi tên. Ba đường là A, B và C của cùng một chuỗi A → B → C. Đường thứ tư đến từ một bình khác. Đó là đường nào, và nhờ đâu bạn thấy được? Hãy đọc thời điểm có nhiều B nhất, và lượng A và B vào lúc ấy. $k_2/k_1$ bằng bao nhiêu? Bây giờ hãy dùng chu kì bán huỷ của A để tìm cả hai hằng số.
:::

::: figure fig:req-prob-curves {fig=f1-07-prob-curves width=1}
Cho @exr:req-which-is-b. Bốn lượng, tính bằng phần trăm của lượng ban đầu.
:::

::: exercise exr:req-pond {level=1 kind=computation}
Một cái ao chứa \qty{2000}{m^3}. Mỗi ngày một con suối đưa vào \qty{100}{m^3}, và ở phía bên kia có chừng ấy nước chảy ra. Nước suối có \qty{0.30}{mg/L} một chất diệt cỏ, và trong ao chất này bị phân huỷ với $k = 0{,}10$ mỗi ngày. Nồng độ trong ao dừng ở đâu? Lúc đầu ao sạch. Khi nào đạt được một nửa giá trị ấy? Rồi người nông dân ở thượng nguồn thôi dùng chất diệt cỏ. Phải mất bao lâu để trong ao lại chỉ còn một nửa giá trị dừng?
:::

::: exercise exr:req-boxes {level=1 kind=context views=true}
Hãy vẽ các ô và mũi tên, như trong @fig:req-chain-boxes, cho mỗi bộ quy tắc trong ba bộ sau. Viết tốc độ lên mỗi mũi tên. Tổng nào không đổi?

(a) $\mathrm{d}[\mathrm{A}]/\mathrm{d}t = -k_1[\mathrm{A}] - k_2[\mathrm{A}]$, $\quad\mathrm{d}[\mathrm{B}]/\mathrm{d}t = k_1[\mathrm{A}]$, $\quad\mathrm{d}[\mathrm{C}]/\mathrm{d}t = k_2[\mathrm{A}]$.

(b) $\mathrm{d}[\mathrm{A}]/\mathrm{d}t = -k_1[\mathrm{A}] + k_\mathrm{r}[\mathrm{B}]$, $\quad\mathrm{d}[\mathrm{B}]/\mathrm{d}t = k_1[\mathrm{A}] - k_\mathrm{r}[\mathrm{B}] - k_2[\mathrm{B}]$, $\quad\mathrm{d}[\mathrm{C}]/\mathrm{d}t = k_2[\mathrm{B}]$.

(c) $\mathrm{d}[\mathrm{A}]/\mathrm{d}t = -k_\mathrm{II}[\mathrm{A}]^2$, $\quad\mathrm{d}[\mathrm{B}]/\mathrm{d}t = \tfrac12 k_\mathrm{II}[\mathrm{A}]^2$.
:::

::: exercise exr:req-ninety {level=1 kind=computation}
Hai phản ứng có cùng lượng ban đầu và cùng chu kì bán huỷ đầu tiên là 10 phút. Một phản ứng là bậc một, phản ứng kia là bậc hai. Khi nào mất đi 90 phần trăm, và khi nào mất đi 99 phần trăm? Nếu bạn bắt đầu với một nửa nồng độ thì mỗi chu kì bán huỷ thay đổi ra sao?
:::

::: exercise exr:req-say-it {level=1 kind=context}
Hãy nói $k_2[\mathrm{B}] = k_1[\mathrm{A}]$ thành lời, không dùng chữ cái nào và không dùng từ "hằng số". Với chuỗi A → B → C, khi nào điều ấy đúng hoàn toàn, và khi nào gần đúng? Nó có nói rằng B nhiều bằng A không? Dòng $k_\mathrm{r}[\mathrm{B}] = k_\mathrm{f}[\mathrm{A}]$ của A ⇌ B trông giống hệt. Trong bình thì có gì khác?
:::

## Hai ý cùng lúc

::: exercise exr:req-best-stop {level=2 kind=computation}
Trong A → B → C, chu kì bán huỷ là 2,0 h cho A và 5,0 h cho B, và B là sản phẩm nhà hoá học muốn có. Nên dừng phản ứng lúc nào, và khi ấy có bao nhiêu B, tính bằng phần trăm của lượng ban đầu? Nhà hoá học đến muộn một giờ. Đó có phải tai hoạ không? Nếu hai chu kì bán huỷ đổi chỗ cho nhau thì lúc tốt nhất và lượng nhiều nhất là bao nhiêu?
:::

::: exercise exr:req-tea {level=2 kind=context}
Một tách trà có 85 °C, căn phòng có 20 °C, và $k$ là 0,030 mỗi phút. Hãy tìm nhiệt độ sau 20 phút. Khi nào trà còn 60 °C? Một người bạn nói: "Cứ 23 phút thì nhiệt độ giảm một nửa, vì $\ln 2/0{,}030 = 23$. Vậy sau 23 phút nó là 42,5 °C." Cái gì giảm một nửa sau mỗi 23 phút?
:::

::: exercise exr:req-milk {level=2 kind=estimation}
Mười phút nữa bạn muốn uống tách trà ở @exr:req-tea, có pha sữa, và càng nóng càng tốt. Nên cho sữa vào ngay hay mười phút nữa mới cho? Hãy đoán trước. Rồi hãy tính, với 200 mL trà và 40 mL sữa 5 °C lấy từ tủ lạnh. Coi như sữa và trà cần cùng một nhiệt lượng cho mỗi mililít và mỗi độ, và dùng $k = 0{,}030$ mỗi phút trong cả hai trường hợp. @fig:req-prob-tea vẽ hai cách làm. Câu trả lời thay đổi thế nào nếu sữa có nhiệt độ của căn phòng? Và nếu tách đầy hơn nguội với $k$ nhỏ hơn thì sao?
:::

::: figure fig:req-prob-tea {fig=f1-07-prob-tea width=1}
Cho @exr:req-milk. Cùng tách trà ấy và cùng chỗ sữa ấy, theo hai thứ tự.
:::

::: exercise exr:req-wrong-separation {level=2 kind=derivation}
Một chất được tạo ra với tốc độ đều $r_0$ và mất đi theo bậc một, $\mathrm{d}c/\mathrm{d}t = r_0 - k\,c$. Một người bạn giải nó trong ba dòng:
$$ \frac{\mathrm{d}c}{c} = (r_0 - k)\,\mathrm{d}t, \qquad \ln\frac{c}{c_0} = (r_0 - k)\,t, \qquad c = c_0\,\mathrm{e}^{(r_0 - k)t}. $$
Hãy tìm trong dòng cuối hai dấu hiệu cho thấy có gì đó sai, mà không nhìn vào các bước. Rồi hãy tìm bước mắc lỗi, và đưa ra nghiệm đúng khi $c_0 = 0$.
:::

::: exercise exr:req-early-c {level=2 kind=derivation}
Lúc đầu của A → B → C, đường cong C nằm ngang. Nó khởi đầu ra sao? Trong một thời gian ngắn, bạn có thể coi $[\mathrm{A}]$ là không đổi và quên phần mất của B. Hãy chứng tỏ rằng khi ấy $[\mathrm{C}] = \tfrac12 k_1k_2[\mathrm{A}]_0\,t^2$. Hãy so nó với 64 phân tử ở @ex:req-chain sau 1 phút và sau 4 phút. Với chất cuối cùng của A → B → C → D, bạn đoán là luỹ thừa bậc mấy của thời gian?
:::

::: exercise exr:req-lead {level=2 kind=data}
Chì-210 biến thành bismuth-210, chất này biến thành polonium-210, và chất này biến thành chì-206 bền. Các chu kì bán rã là 22,23 năm, 5,012 ngày và 138,38 ngày [@lnhb]. Lúc đầu chỉ có chì-210 nguyên chất. (a) Sau bao lâu thì bismuth có 99 phần trăm của hoạt độ mà nó sẽ đạt về lâu dài? (b) Hãy bỏ bước bismuth đi và tính hoạt độ của polonium sau 30 ngày và sau 365 ngày, bằng phần trăm của hoạt độ chì lúc đầu. (c) Với đủ ba bước, kết quả là 10,8 và 81,7 phần trăm. Cách tính ngắn tốt ở đâu, và không tốt ở đâu? (d) Sau năm năm, hoạt độ nào lớn hơn, của chì hay của polonium?
:::

::: exercise exr:req-two-tanks {level=2 kind=derivation}
Hai bể có khuấy đứng nối tiếp nhau, như trong @fig:req-prob-tank. Mỗi bể chứa 100 L, và nước sạch chảy qua cả hai với lưu lượng 5,0 L/min. Không có phản ứng nào. Lúc đầu trong bể thứ nhất có 20 g một chất màu. Hãy viết quy tắc cho chất màu trong mỗi bể. Đây là chuỗi nào? Khi nào nước rời bể thứ hai có màu đậm nhất, và nồng độ khi ấy là bao nhiêu? Bây giờ cho bể thứ hai chỉ chứa 50 L. Khi nào màu đậm nhất, và đậm đến đâu? Bể nào đứng trước thì có quan trọng không?
:::

::: figure fig:req-prob-tank {fig=f1-07-prob-tank width=1}
Cho @exr:req-two-tanks. Chất màu ở trong bể thứ nhất, và nước sạch chảy vào.
:::

::: exercise exr:req-second-wash {level=2 kind=context}
Cột ở @sec:req-generator được rửa lúc tám giờ sáng. Bệnh viện muốn rửa thêm một lần trong ngày hôm ấy, và lần rửa sau đó là tám giờ sáng hôm sau. Trong bản chuyển động của @fig:req-generator-curve, bạn chọn được giờ. Rửa lúc nào thì hai lần cộng lại cho nhiều nhất, và như thế là bao nhiêu so với mỗi ngày rửa một lần? Vì sao không được gấp đôi? Rửa lúc năm giờ chiều thì hợp với giờ làm việc hơn. Bạn mất bao nhiêu?
:::

## Những bài dài hơn

::: exercise exr:req-exposure {level=3 kind=data}
Ở @sec:req-decide còn lại một điều đáng ngờ: thanh kim loại đứng trong khí mười phút, mà công thức của ta cho cả lớp bám đến trong một khoảnh khắc. Hãy tính cho đúng. Cho khí đưa A lên thanh với tốc độ đều trong thời gian $\theta$. Gọi $t$ là thời gian tính từ lúc thanh ra ngoài.

*(a)* Hãy cộng phần đóng góp của mọi thời điểm và chứng tỏ rằng hoạt độ tỉ lệ với $g_1\,\mathrm{e}^{-k_1t} - g_2\,\mathrm{e}^{-k_2t}$, trong đó $g = (1 - \mathrm{e}^{-k\theta})/k$ cho mỗi hằng số. (b) Hãy chứng tỏ rằng khi $k\theta$ nhỏ, đó là đường cong cũ với $t + \theta/2$ ở chỗ của $t$. (c) Lấy các chu kì bán rã ngày nay, 637,8 và 60,54 min. Hãy tính sáu giá trị theo phần của đỉnh cho một đồng hồ bắt đầu chạy khi thanh được đưa vào, và cho một đồng hồ bắt đầu chạy khi thanh được lấy ra. Trong cả hai trường hợp, hãy tìm độ lệch khớp với các số đo ở @ex:req-misfit. Điều đáng ngờ ấy có phải là thủ phạm không?
:::

::: exercise exr:req-way-back {level=3 kind=derivation}
Cho B cũng trở lại thành A: A → B với $k_1$, B → A với $k_\mathrm{r}$, và B → C với $k_2$. Lúc đầu chỉ có A.

*(a)* Hãy viết các quy tắc cho A và B. (b) Hãy thử $[\mathrm{A}] = a\,\mathrm{e}^{-\lambda t}$ và $[\mathrm{B}] = b\,\mathrm{e}^{-\lambda t}$ với cùng một $\lambda$ trong cả hai. $\lambda$ phải thoả mãn phương trình bậc hai nào? (c) Hãy giải nó với $k_1 = 2$, $k_2 = 3$ và $k_\mathrm{r} = 2$ mỗi giờ, và tìm đường cong của B. Đỉnh của nó ở đâu? Hãy thử lại bằng phần được và phần mất. (d) Hãy dùng các thời gian đợi ở @sec:req-bottleneck để chứng tỏ rằng thời gian trung bình để thành C là
$$ \frac{1}{k_1} + \frac{1}{k_2} + \frac{k_\mathrm{r}}{k_1k_2}. $$
*(e)* Hãy đổi chỗ $k_1$ và $k_2$. C có nhận ra không?
:::

::: exercise exr:req-drug {level=3 kind=context}
Một viên thuốc đưa hoạt chất của nó vào máu với hằng số $k_\mathrm{a}$, và cơ thể thải chất ấy ra với $k_\mathrm{e}$. Trong mô hình này, viên thuốc là A, máu là B, và phần đã thải là C. Các con số ở đây là tự đặt ra. (a) Một viên thuốc nhanh có $k_\mathrm{a} = 1{,}5$ và $k_\mathrm{e} = 0{,}10$ mỗi giờ. Khi nào trong máu có nhiều nhất, và đó là bao nhiêu phần của viên thuốc? (b) Một viên thuốc chậm với cùng hoạt chất có $k_\mathrm{a} = 0{,}05$ mỗi giờ. Hãy trả lời những câu hỏi ấy. (c) Về muộn, cả hai đường cong đều giảm như một hàm mũ. Mỗi trường hợp có chu kì bán huỷ nào? Có người đọc "chu kì bán thải trong cơ thể" từ phần về muộn của đường cong thứ hai. Người ấy được con số nào, và đó là cái gì? (d) Với một chất mới, các số đo về muộn cứ 14 giờ lại giảm một nửa. Phép đo nào cho biết đó là chuyện của viên thuốc hay của cơ thể?
:::

::: exercise exr:req-fifty-or-hundred {level=3 kind=estimation}
Hai cơ chế nói rằng bước thứ hai của một chuỗi nhanh gấp 50 lần hoặc gấp 100 lần bước thứ nhất. Bạn biết $k_1$ và muốn phân định giữa hai cơ chế. Các số đo của bạn phải đúng đến mức nào, tính bằng phần trăm của lượng ban đầu, (a) nếu bạn chỉ đo được C, và (b) nếu bạn đo được B? Trong mỗi trường hợp, bạn đo vào lúc nào? (c) Bạn sẽ mua dụng cụ nào, dụng cụ đo C đúng đến 0,5 phần trăm của lượng ban đầu, hay dụng cụ đo B đúng đến 0,2 phần trăm của lượng ban đầu? (d) Câu trả lời (a) của bạn còn lại gì nếu không biết $k_1$ và phải lấy nó ra từ chính đường cong ấy?
:::
