---
title: Hình dạng của bảng
source: content/P1-general-chemistry-the-structure-of-matter/07-why-does-the-table-have-this-shape/04-the-shape-of-the-table.md
source_hash: 710966ed
translator: agent:vi-2026-12
reviewed_by: ""
---

Năm 1871, một nhà hoá học mô tả một nguyên tố mà chưa ai từng thấy. Dmitri Mendeleev đã xếp các nguyên tố thời ấy biết đến theo khối lượng nguyên tử, và cứ mỗi lần những tính nết cũ trở lại thì ông xuống một hàng mới. Trong cột của silicon và thiếc, thứ tự của ông có một chỗ hổng. Ông không lấp nó đi. Ông để trống chỗ ấy, và dựa vào các nguyên tố xung quanh để nói xem ở đó phải là cái gì. Năm 1886, Clemens Winkler tìm thấy một nguyên tố mới trong một quặng bạc ở Sachsen, nước Đức. @fig:per-mendeleev-gap đặt lời dự đoán bên cạnh kết quả tìm được [@mendeleev1897].

::: figure fig:per-mendeleev-gap {fig=p1-07-mendeleev-gap width=1}
Chỗ trống giữa silicon và thiếc. X thay cho nguyên tố chưa biết. Mọi con số đều là những số Mendeleev đã in, của chính ông và của Winkler. Nguyên tố ấy ngày nay gọi là germanium (gecmani).
:::

Vậy bảng tuần hoàn đã là một công cụ tốt từ rất lâu trước khi có ai biết đến electron. Nhưng câu hỏi của chương này vẫn còn đó. *Vì sao* những tính nết ấy trở lại, và vì sao sau 2, 8, 8, 18, 18, 32 rồi 32 bước? Bây giờ bạn có trong tay hai thứ mà Mendeleev không có. Một là thứ tự đúng: các nguyên tố được đếm theo điện tích hạt nhân, như @sec:nuc-what-is-counted cho thấy, tức là theo số electron trong nguyên tử. Hai là danh sách các căn phòng.

## Một hàng mới bắt đầu bằng một lớp mới {#sec:per-a-new-row}

Hãy trở lại với electron rẻ nhất, electron ở mép phải của các rặng núi. Ở neon nó có giá 21,6 eV, còn ở nguyên tố kế tiếp, natri, chỉ 5,1 eV. Từ argon sang kali, giá tụt từ 15,8 xuống 4,3 eV, và từ krypton sang rubidium (rubiđi) thì từ 14,0 xuống 4,2 eV [@kramida2024]. Lần nào cũng vậy, electron mới phải mở một lớp mới, xa hẳn ở bên ngoài các lớp kia. Nó mở lớp ấy bằng một phòng s: 3s ở natri, 4s ở kali, 5s ở rubidium.

Đây chính là chỗ để xuống dòng trên giấy. Quy tắc rất ngắn: *mỗi phân lớp s bắt đầu một hàng mới*. Rồi xếp vào hàng ấy những gì đến tiếp trong danh sách, cho đến phân lớp s kế tiếp. @fig:per-row-lengths làm như vậy với cả danh sách.

::: figure fig:per-row-lengths {fig=p1-07-row-lengths width=0.95}
Các phân lớp theo thứ tự xếp vào, gặp mỗi s thì sang hàng mới. Mỗi ô là một electron, tức là một nguyên tố.
:::

Chúng đây rồi: 2, 8, 8, 18, 18, 32, 32. Ta chỉ đưa vào hai điều, sức chứa của mỗi loại phòng và thứ tự xếp vào. Độ dài của các hàng tự hiện ra. Sách giáo khoa gọi mỗi hàng của bảng là một chu kì, và từ đây ta cũng gọi như vậy.

::: example ex:per-rows (Chu kì kết thúc ở krypton)
Trong chu kì thứ tư, electron lần lượt vào những phân lớp nào, và chu kì ấy có bao nhiêu nguyên tố? Chu kì bắt đầu bằng 4s. Tổng $n + \ell$ của 4s là 4. Tiếp theo là các phân lớp có tổng bằng 5: 3d, rồi 4p, rồi 5s. Nhưng 5s mở đầu chu kì sau. Vậy chu kì thứ tư có 4s, 3d và 4p, và độ dài của nó là
$$ 2 + 10 + 6 = 18. $$
Có một cách kiểm tra chỉ dùng số thứ tự nguyên tố. Chu kì này bắt đầu ở kali, nguyên tố số 19, và kết thúc ở krypton, nguyên tố số 36. Từ 19 đến 36, tính cả hai đầu, có $36 - 18 = 18$ nguyên tố.
:::

Bạn có thể làm như thế cho mọi chu kì cùng một lúc. Chỉ cần một mạch suy luận.

::: derivation der:per-lengths (Độ dài của mỗi chu kì)
Gọi $k$ là số thứ tự của chu kì. Chu kì ấy bắt đầu bằng $k\mathrm{s}$. Phân lớp này có tổng $n + \ell = k$, và là phân lớp cuối cùng có tổng ấy, vì $n$ của nó lớn nhất. Vậy sau nó là các phân lớp có tổng $k + 1$, theo thứ tự $n$ tăng dần. Phân lớp cuối cùng trong số đó là $(k+1)\mathrm{s}$, và nó đã mở đầu chu kì sau.

Do đó chu kì $k$ gồm $k\mathrm{s}$ và mọi phân lớp có tổng $k + 1$ với $\ell \ge 1$. Một phân lớp chỉ tồn tại khi $\ell$ nhỏ hơn $n$. Với $n = k + 1 - \ell$, điều đó có nghĩa là $2\ell$ không vượt quá $k$. Vậy $\ell$ chạy đến một giá trị lớn nhất $L$, bằng $k/2$ làm tròn xuống.

Một phân lớp có $2\ell + 1$ phòng và chứa $2(2\ell + 1)$ electron. Với $\ell = 0$, đó là hai electron của $k\mathrm{s}$. Độ dài của chu kì là tổng
$$ 2\,(1 + 3 + 5 + \dots + (2L+1)). $$
Tổng của các số lẻ đầu tiên là một số chính phương: $1 + 3 = 4$, $1 + 3 + 5 = 9$, và cứ thế. @fig:per-rooms-make-a-square cho thấy vì sao lúc nào cũng vậy. Ở đây có $L + 1$ số lẻ, nên
$$ \text{độ dài của chu kì } k = 2\,(L+1)^2, \qquad L = k/2 \text{ làm tròn xuống}. $$ {#eq:per-lengths}
:::

::: figure fig:per-rooms-make-a-square {fig=p1-07-rooms-make-a-square width=0.85}
Mỗi ô là một phòng. Mỗi loại phòng mới có nhiều hơn loại trước hai phòng. Nó vừa khít thành một góc bao quanh hình vuông đang có, và tạo ra hình vuông kế tiếp. Mỗi phòng nhận hai electron.
:::

Với $k = 1$ đến 7, giá trị lớn nhất $L$ là 0, 1, 1, 2, 2, 3, 3. Các độ dài bằng hai lần bình phương của 1, 2, 2, 3, 3, 4, 4. Vậy @eq:per-lengths cho 2, 8, 8, 18, 18, 32, 32. Nó cũng cho biết vì sao các độ dài đi thành từng đôi. Cứ hai chu kì mới có thêm một loại phòng mới, p, d hay f. Chu kì thứ nhất không có bạn cùng đôi, vì không có chu kì số 0.

::: lean der:per-lengths
**Máy tính đã kiểm tra điều này.** Lean là một chương trình kiểm tra chứng minh, từng bước một. Nó được cho danh sách mọi cặp $(n, \ell)$ với $\ell$ nhỏ hơn $n$, thứ tự xếp vào, và quy tắc rằng mỗi phân lớp s bắt đầu một chu kì. Kết quả là @eq:per-lengths, cho mọi số thứ tự chu kì từ 1 trở đi, kể cả những chu kì mà chưa nguyên tử nào vươn tới. Lean không kiểm tra việc các nguyên tử có xếp electron theo thứ tự này hay không. Điều đó đến từ những năng lượng đo được.
:::

Hãy kiểm tra từ một phía khác. Cộng dần các độ dài: 2, 10, 18, 36, 54, 86, 118. Đó là số thứ tự của các nguyên tố ở cuối mỗi chu kì. Sáu nguyên tố đầu là helium, neon, argon, krypton, xenon và radon, tức là các khí hiếm. Nguyên tố thứ bảy là oganesson, mà con người mới chỉ tạo ra được vài nguyên tử. Không ai nói với quy tắc rằng có khí hiếm cả.

Bây giờ hãy đọc tên các khu trong toà nhà. Mỗi loại phân lớp chiếm một **khối** của bảng, có 2, 6, 10 hoặc 14 ô trong một hàng, như trong @fig:per-blocks. Vị trí của một nguyên tố cho biết electron cuối cùng của nó đã vào đâu. Lưu huỳnh đứng ở chu kì 3, ô thứ tư của khối p, vậy cấu hình của nó kết thúc bằng $3\mathrm{p}^4$. Trong khối d, con số nhỏ hơn số chu kì một đơn vị: sắt, ở chu kì 4, xếp electron vào 3d.

::: figure fig:per-blocks {fig=p1-07-blocks width=1}
Bốn khối. Helium có màu của khối s, dù nó đứng ở đầu bên kia. Hai hàng ở dưới cùng thuộc về chỗ có dấu sao.
:::

Hai hàng ở dưới cùng không phải là phần phụ lục. Chúng nằm đó vì tờ giấy không đủ rộng. Đặt chúng trở lại, bạn được @fig:per-long-table. Bây giờ bảy chu kì đã đầy đủ, không thiếu bước nào.

::: figure fig:per-long-table {fig=p1-07-long-table width=1}
Cũng cái bảng ấy, không cắt bớt gì. Nó có 32 cột.
:::

Còn một chi tiết chưa ngã ngũ, và bạn sẽ gặp những cuốn sách không nói giống nhau. Bảng thường gặp có 15 nguyên tố trong mỗi hàng dưới cùng, từ lanthanum (lantan) đến lutetium (luteti) và từ actinium (actini) đến lawrencium, mà một phân lớp f chỉ nhận 14 electron. Một trong 15 nguyên tố ấy thuộc về khối d. Trong @fig:per-blocks, đó là nguyên tố cuối, lutetium. Trong các sách khác, đó là nguyên tố đầu, lanthanum, có electron cuối cùng đo được ở 5d. Cả hai trường hợp, chu kì vẫn có 32 ô.

## Vì sao mỗi cột là một gia đình

Bây giờ hãy nhìn dọc một cột. Trong @fig:per-outer-electrons, từ trên xuống dưới, cột đầu tiên đều có một electron trong phòng s cuối cùng. Cột 17 có hai electron ở s và năm electron ở p. Phần lõi bên trong mỗi lúc một lớn, nhưng nó nằm ngoài tầm với: không ngọn lửa nào, không thứ nước nào có đủ năng lượng để chạm đến nó.

::: figure fig:per-outer-electrons {fig=p1-07-outer-electrons-column width=1}
Các electron ngoài cùng của hai cột. Con số bên phải cột 1 là năng lượng để lấy đi electron cuối cùng [@kramida2024].
:::

Đó là câu trả lời cho điều mà ba kim loại trên mặt nước còn bỏ ngỏ. Lithium, natri và kali có 3, 11 và 19 electron, nhưng thứ mà nước gặp phải thì ở cả ba đều như nhau: một electron trong một phòng s, ở tít bên ngoài và rẻ. Beryllium có bốn electron, chỉ hơn lithium một electron, nhưng phòng cuối của nó đã đầy, và lấy electron đầu tiên ra khỏi đó tốn 9,3 eV. Ở đây tổng số electron chẳng quyết định điều gì. Tầng trên cùng mới quyết định.

Các electron ngoài cùng tham gia vào những gì nguyên tử làm là **electron hoá trị**. Chúng làm cho các nguyên tố trong một cột giống nhau, chứ không phải y hệt nhau. Trong cột 1, giá giảm từ 5,39 eV ở lithium xuống 3,89 eV ở caesium (xesi), vì càng xuống dưới, căn phòng cuối càng ở xa hơn. Còn hydrogen đứng trên đầu các kim loại ấy với một electron trong phòng s, mà nó lại là chất khí. Electron của nó có giá 13,6 eV. Quanh hạt nhân không có phần lõi nào, nên căn phòng gần nhất, 1s, còn mở cửa cho nó. Nếu ở 2s thì nó chỉ còn giá 3,4 eV, thấp hơn electron cuối của lithium. Vậy cách sắp xếp các electron ngoài cùng cho bạn biết một nguyên tố có kiểu tính chất nào. Tính chất ấy mạnh đến đâu thì tuỳ vào lực hút mà các electron ấy chịu, và Chương 8 đo lực hút này.

Helium cho thấy bảng tuần hoàn là do con người làm ra. Hai electron của nó ở trong 1s, vậy nó có thể đứng trên đầu cột 2, phía trên beryllium. Trong hầu hết các bảng, nó đứng phía trên neon. @fig:per-helium-where có cả hai cách chọn. Cách bên trái hỏi helium làm gì: nó là chất khí gồm các nguyên tử riêng lẻ và giữ electron chặt hơn mọi nguyên tố khác. Cách bên phải hỏi phòng nào nhận electron sau cùng. Cả hai đều đúng. Cách bên trái có ích hơn cho nhà hoá học.

::: figure fig:per-helium-where {fig=p1-07-helium-where width=1}
Hai chỗ cho helium. Các năng lượng là của electron dễ lấy nhất [@kramida2024].
:::

::: misconception mis:per-shell-of-8 (Mỗi lớp chứa tám electron)
*"Các lớp chứa 2, 8, 8 và cứ thế. Kali là 2, 8, 8, 1, vậy lớp thứ ba đầy khi có tám electron."* Các số 2, 8, 8, 1 thì đúng, còn vế cuối của câu thì sai. Lớp thứ ba có các phòng 3s, 3p *và* 3d, tổng cộng 18 chỗ. @fig:per-shell-of-8 vẽ những chỗ ấy. Ở kali, mười chỗ trong 3d vẫn trống, vì 4s là phòng thấp hơn. Chúng được lấp sau, từ scandium (scanđi) đến kẽm, và kẽm có 2, 8, 18, 2. Tám là độ dài của hai *chu kì* trong bảng, như @sec:per-a-new-row cho thấy. Nó là tổng của một phân lớp s và một phân lớp p, không phải một định luật mà các nguyên tử phải theo.
:::

::: figure fig:per-shell-of-8 {fig=p1-07-misconception-shell-of-8 width=1}
Kali và kẽm. Những ô tô màu là các chỗ của lớp thứ ba còn trống ở kali.
:::

## Dựng một bảng khác

Muốn biết hình dạng của bảng phụ thuộc vào quy tắc đến mức nào, bạn hãy đổi quy tắc. @fig:per-table-builder có hai bảng, mỗi bảng 118 nguyên tố. Ở bảng bên trái, các phòng được xếp theo $n + \ell$. Ở bảng bên phải, lớp nào xếp cho đầy lớp ấy rồi mới sang lớp sau. Nghe có vẻ gọn gàng hơn. Nhưng khi ấy argon đứng giữa một hàng, và kali đứng ngay bên cạnh. Kali không cư xử như một láng giềng của argon chỉ hơn một electron trong cùng một lớp. Trên mặt nước, nó tạo ra một chất khí bốc cháy. Bảng bên phải là một hình vẽ có thể có, và là bảng của một thế giới khác.

::: figure fig:per-table-builder {fig=p1-07-table-builder width=1 interactive=table-builder}
Các hàng mà hai quy tắc xếp electron tạo ra. Trong hình động, bạn chọn quy tắc, số electron mà một orbital nhận, và số nguyên tố.
:::

Trong hình động, bạn còn đổi được số electron ở chung một orbital. Trong thế giới của chúng ta, con số ấy là hai, vì spin của electron có hai chiều. Với một hoặc ba, các hàng ngắn lại hoặc dài ra, còn hình bậc thang thì vẫn thế. Vậy hình dạng của bảng có hai nguồn gốc. Thứ tự của các năng lượng tạo ra các bậc thang, và spin tạo ra thừa số 2 trong mỗi độ dài.

::: check chk:the-shape-of-the-table
1. Trong chu kì thứ năm, electron vào những phân lớp nào? Hãy cho số thứ tự của nguyên tố đầu và nguyên tố cuối.
2. Một nguyên tố đứng ở chu kì 4, ô thứ năm của khối p. Cấu hình của nó kết thúc bằng gì? Đó là nguyên tố nào?
3. Radium (rađi), nguyên tố số 88, là một kim loại. Theo bạn, nó sẽ làm gì trên mặt nước, và vì sao?
4. Hãy tìm lỗi: "Chu kì 3 có 8 nguyên tố, vì lớp thứ 3 có 8 chỗ."
5. Một cái bảng kết thúc các hàng ở 2, 10, 28, 60. Người làm ra nó đã dùng quy tắc xếp nào?
:::
