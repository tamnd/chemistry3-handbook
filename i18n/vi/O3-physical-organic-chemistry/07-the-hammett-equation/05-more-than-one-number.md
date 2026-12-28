---
title: Nhiều hơn một con số
source: content/O3-physical-organic-chemistry/07-the-hammett-equation/05-more-than-one-number.md
source_hash: 3928dc0b
translator: agent:vi-2026-12
reviewed_by: ""
---

Một vị khách làm hai việc, nó kéo và nó lan. Ta đã gói cả hai vào một con số. Sao không dùng hai con số? Người ta đã làm thế từ lâu [@swain1968]. Khi ấy các điểm nằm gần đường thẳng hơn, và cái giá phải trả ít khi được in bên cạnh. Trong mục này bạn tính cái giá ấy.

## Tách sức đẩy và sự lan ra {#sec:ham-apart}

Bạn tự tách được một cách thô. Khách ở *meta* gửi tin theo con đường thứ nhất, sức kéo qua các liên kết và khoảng không. Khách ở *para* dùng cả hai con đường. Vậy hãy lấy $\sigma_m$ làm phần của sức kéo, và hiệu $\sigma_p - \sigma_m$ làm phần của sự lan ra.

::: figure fig:ham-push-spread {fig=o3-07-push-and-spread width=1}
Một cách tách thô cho mười vị khách. Thanh bên trái: $\sigma_m$, chủ yếu là sức kéo. Thanh bên phải: $\sigma_p - \sigma_m$, chủ yếu là sự lan ra vòng.
:::

@fig:ham-push-spread xếp loại các vị khách tốt hơn bất cứ con số đơn lẻ nào.

- Fluorine, chlorine, methoxy và OH *kéo* dọc theo các liên kết và *đẩy* vào vòng. Hai thanh của chúng ngược chiều nhau.
- Nitro, trifluoromethyl và nhóm acyl kéo theo cả hai con đường.
- Methyl đẩy một chút theo cả hai.

Cách tách này thô. Sức kéo không mạnh như nhau ở *meta* và ở *para*, và một phần nhỏ của sự lan ra cũng đến được *meta*. Các tác giả sau này đã làm những cách tốt hơn. Những cái tên bạn sẽ gặp là Swain và Lupton, với một cách tách như cách này, và Hansch, Leo và Taft, với một bảng tổng kết lớn về các hằng số [@swain1968; @hansch1991]. Chúng tôi chỉ biết hai bài báo này qua tên bài, và không con số nào của chương này lấy từ đó.

Khi đã tách, bạn khớp hai độ dốc, mỗi con đường một cái. Với một vị khách ở *para*:
$$\lg\frac{k}{k_0} = \rho_1\,\sigma_m + \rho_2\,(\sigma_p - \sigma_m).$$ {#eq:ham-two-slopes}
Với khách ở *meta*, chỉ còn phần thứ nhất. Nếu hai độ dốc bằng nhau, bạn trở về phương trình cũ. Nếu độ dốc thứ hai lớn hơn, phản ứng cảm nhận sự lan ra nhiều hơn acid. Đó là một câu hỏi thật về cơ chế, và là một lí do tốt để có con số thứ hai.

## Một con số mới giá bao nhiêu {#sec:ham-price}

Việc các điểm khi ấy nằm gần đường thẳng hơn thì không phải là một lí do tốt. Lúc nào chúng cũng thế. Hãy đưa cho bảng tính bất cứ danh sách số nào làm cái thước thứ hai, chẳng hạn các chữ số cuối của những số điện thoại, và phép khớp sẽ đẹp hơn. Nó không thể xấu đi, vì bảng tính được phép đặt số 0 trước danh sách mới.

::: figure fig:ham-price {fig=o3-07-price-of-a-parameter width=1}
Một trò chơi với máy tính. Chín điểm chỉ là nhiễu, được khớp với một, hai, ba, cho đến tám danh sách số ngẫu nhiên. Trung bình cứ thêm một danh sách thì $R^2$ leo lên một phần tám, và với tám danh sách nó bằng 1.
:::

@fig:ham-price cho thấy một cái thước vô dụng mang lại bao nhiêu. Với chín điểm chỉ là nhiễu, một danh sách vô dụng trung bình cho $R^2 = 1/8$, hai danh sách cho 2/8, và tám danh sách cho 1. Một đồ thị có chín điểm và tám độ dốc đi qua mọi điểm và chẳng nói gì.

Vậy lần nào cũng hãy hỏi: *con số mới có mang lại nhiều hơn một con số vô dụng không?* Với $n$ điểm và $p$ số được khớp (các độ dốc và độ cao tại 0), hãy chia phần còn sót lại cho $n - p$ chứ đừng chia cho $n$. Khi ấy một con số mới phải tự kiếm lấy chỗ của nó. Tập F3 có chính ý này dưới tên độ phân tán tính từ các phần dư (@sec:fit-n-minus-two).

Ở các ester, $R^2$ là 0,985, nên còn lại 0,015 của độ phân tán. Một danh sách vô dụng trung bình lấy đi một phần bảy của số còn lại ấy, và $R^2$ lên đến 0,987. Nếu một đồng nghiệp cho bạn xem một bước tiến như thế và gọi nó là phát hiện, bạn biết phải trả lời gì. Ở @exr:ham-second-parameter, bạn làm phép thử này với các con số thật.

## Quy tắc cho một bài báo {#sec:ham-paper}

Khi đọc một đồ thị Hammett, hãy tìm năm điều. Có bao nhiêu điểm? Có những vị khách nào, và trong đó có khách ở *meta* không? Cái thước nào, và nó được chọn trước hay sau? Sai số của độ dốc là bao nhiêu? Và các tác giả đã làm gì với những điểm không vừa?

::: figure fig:ham-drug-line {fig=o3-07-drug-line width=1}
Từ tốc độ đến các vật sống. Vẫn ý ấy, với những cái thước khác.
:::

Khoảng năm 1960, Corwin Hansch ở Pomona College hỏi: điều một chất làm trong một vật sống có suy ra được từ vài con số của các vị khách trên nó không (@fig:ham-drug-line)? Ông thêm một cái thước cho biết một phân tử đi từ nước vào dầu dễ đến đâu, và ông khớp những đường thẳng có nhiều độ dốc cùng một lúc [@wikipediahansch2026]. Ngày nay việc tìm thuốc vẫn dùng những đường thẳng như thế, nên ở đó, câu hỏi một con số mới giá bao nhiêu là chuyện hằng ngày.

::: check chk:ham-price
1. Trong mười vị khách ở @fig:ham-push-spread, vị nào lan ra vòng nhiều nhất? Vị nào kéo mạnh nhất?
2. Một phép khớp có sáu điểm và một độ dốc. Người ta thêm một độ dốc thứ hai, và $R^2$ đi từ 0,90 lên 0,92. Một danh sách vô dụng trung bình sẽ mang lại bao nhiêu?
3. Với những phản ứng nào bạn nghĩ $\rho_2$ của @eq:ham-two-slopes sẽ lớn hơn $\rho_1$ nhiều?
4. Tám điểm, một độ dốc, một độ cao tại 0. Còn bao nhiêu điểm "tự do" để cho thấy độ phân tán?
:::
