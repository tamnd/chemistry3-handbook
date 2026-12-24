---
title: Vitamin C theo đường quay về
source: content/A1-quantitative-analysis/08-redox-titration/05-vitamin-c-by-the-way-back.md
source_hash: 80c5a6f4
translator: agent:vi-2026-12
reviewed_by: ""
---

Một viên thuốc hứa có 500 mg vitamin C. Trong Tập E1, một quả cam đã được hỏi cùng câu ấy, bằng những giọt iodine mua ở hiệu thuốc (@lab:day-orange), và đó là bài thực hành cho gian bếp. Ở đây, bạn lên kế hoạch cho cùng việc ấy trong một phòng thí nghiệm, trên giấy, với một burette thay cho các giọt.

## Cái vòng nhường gì đi {#sec:rdx-ring}

Vitamin C nhường hai electron, và hai proton đi theo chúng (@fig:rdx-ring). Iodine lấy hai electron ấy:
$$ \ce{C6H8O6 + I2 -> C6H6O6 + 2H+ + 2I-} $$ {#eq:rdx-vitamin}

::: figure fig:rdx-ring {fig=a1-08-vitamin-c-gives-two width=1}
Vitamin C trước và sau. Hai nhóm OH được đánh dấu mất hydrogen của mình dưới dạng $\ce{H+}$, và hai electron đi sang iodine. Phần còn lại của phân tử vẫn như cũ.
:::

Hai được nhường và hai được lấy: hệ số là một. Lần này "một đối một" đúng, và nó đúng là nhờ các electron.

::: example ex:rdx-tablet (Kế hoạch cho một viên thuốc)
Với $M = \qty{176.12}{g/mol}$, 500 mg là 2,839 mmol. Chúng cần 2,839 mmol iodine, và đó là $2{,}839 \times 253{,}81 = \qty{720.6}{mg}$, tức 0,72 g.

Trong burette có dung dịch iodine 0,0500 mol/L. Cả viên thuốc sẽ lấy $2{,}839/0{,}0500 = \qty{56.8}{mL}$. Như vậy là nhiều hơn mức một burette 50 mL chứa được. Vì thế kế hoạch nói: hoà tan viên thuốc, thêm nước đến 100,0 mL, và mỗi lần chuẩn độ lấy 25,00 mL của nó. Khi ấy burette cho khoảng 14,2 mL, và vẫn còn các phần cho lần thứ hai và lần thứ ba.
:::

## Đi thẳng, hay đi rồi quay về {#sec:rdx-back}

Có hai con đường, như trong @fig:rdx-direct-or-back.

::: figure fig:rdx-direct-or-back {fig=a1-08-direct-or-back width=1}
Hai kế hoạch cho một viên thuốc. Bên trái, iodine đi từ burette vào vitamin. Bên phải, người ta cho quá nhiều iodine vào cùng một lúc, và thiosulfate đếm phần còn lại. Các thanh cho biết số milimol electron.
:::

**Đi thẳng.** Iodine nhỏ từ burette vào vitamin có sẵn tinh bột. Màu xanh đầu tiên không biến mất là điểm cuối. Cách này nhanh và chỉ dùng một dung dịch.

**Đi rồi quay về.** Một lượng dư iodine đã đo được cho vào cùng một lúc. Vitamin lấy phần nó cần. Thiosulfate đếm phần còn lại. Bạn cần hai dung dịch, và bạn có được vitamin dưới dạng một hiệu:
$$ n_\text{vitamin} = n_\text{iodine} - \tfrac{1}{2}\, n_\text{thiosulfate}. $$ {#eq:rdx-back}

Vì sao lại có người chọn con đường dài hơn? Vitamin C trong nước còn nhường electron cho cả oxygen của không khí. Với một lượng dư iodine, toàn bộ vitamin bị bắt ngay trong phút đầu, và bạn có thể thong thả chuẩn độ phần còn lại. Con đường dài còn giúp với những thứ phản ứng chậm, vì một lượng dư cùng một khắc đồng hồ làm được điều mà từng giọt không làm được.

Nhưng một hiệu có cái giá của nó. Harvey có các con số của một thứ nước cam [@harvey94]. Người ta cho vào 5,00 mL nước cam 50,00 mL iodine 0,01023 mol/L, và 13,82 mL thiosulfate 0,07203 mol/L quay về. Lượng iodine là 0,5115 mmol, phần còn lại là 0,4977 mmol, và vitamin là phần nằm giữa: 0,0138 mmol, tức 48,5 mg trong 100 mL.

Hãy nhìn lại ba con số ấy. Nước cam dùng chưa đến 3 phần trăm iodine! Nếu burette sai 0,10 mL thì phần còn lại sai 0,0036 mmol, và vitamin sai 26 phần trăm. Làm bài tập số học thì được. Làm kế hoạch thì kém. Hãy lấy một phần năm lượng iodine và gấp bốn lần lượng nước cam. Khi ấy nước cam dùng 54 phần trăm iodine, và khoảng một nửa quay về. Trước khi đi rồi quay về, hãy hỏi xem bao nhiêu phần của con đường là của bạn.

## Còn ai khác trả lời? {#sec:rdx-who-else}

Iodine hỏi: "Ai cho tôi electron?" Nó không hỏi tên. Trong một viên thuốc có vitamin C và tinh bột, chỉ vitamin trả lời. Trong một thứ nước quả thì có thể còn những chất khác (@fig:rdx-who-else). Những người đo nước quả viết rằng phép chuẩn độ chỉ tốt cho những mẫu không có chất nào khác nhường electron [@pisoschi2008].

::: figure fig:rdx-who-else {fig=a1-08-who-else-answers width=1}
Trong một mẫu, thứ gì lấy mất iodine, và thứ gì thì không. Người ta thêm sulfite vào một số đồ uống để giữ chúng được tươi, và mỗi đơn vị sulfite được tính như một vitamin C.
:::

Vì vậy kết quả của phép chuẩn độ này có một cái tên cẩn thận: *các chất lấy mất iodine, tính theo vitamin C*. Đó là điều bạn biết. Nó có phải là vitamin C hay không là chuyện của nền mẫu (@sec:qst-analyte-and-matrix), và một phương pháp có bước tách phải trả lời câu đó.

## Bạn đếm thứ nào? {#sec:rdx-which-method}

Đây là phép chuẩn độ cuối cùng của tập này. Hãy nhìn lại. Một acid nhường proton, và bạn đếm proton. Một ion kim loại lấy một cái càng, và bạn đếm càng. Vitamin C nhường electron, còn một số ion thì kết tủa thành một chất rắn mà bạn cân được. @fig:rdx-choice đặt các câu hỏi theo thứ tự, và @fig:rdx-metals làm việc đó cho năm kim loại.

::: figure fig:rdx-choice {fig=a1-08-part-two-choice width=1}
Cách chọn thứ mà bạn đếm. Câu hỏi đầu tiên được trả lời "có" thường là con đường nên đi, nhưng không phải lúc nào cũng là con đường tốt nhất.
:::

::: figure fig:rdx-metals {fig=a1-08-silver-copper-iron-table width=1}
Năm kim loại và các cách đếm chúng. Ô tô kín là cách thường dùng, và dấu chéo là cách không làm được. Ô để trống là cách ít người dùng.
:::

Thường có hai con đường cùng mở. Đồng(II) có thể bị một cái càng bắt lấy, và nó có thể tạo ra iodine từ iodide. Vậy hãy làm cả hai! Hai phương pháp không có gì chung mà cho cùng một con số thì đáng giá hơn mười lần lặp lại của một phương pháp.
