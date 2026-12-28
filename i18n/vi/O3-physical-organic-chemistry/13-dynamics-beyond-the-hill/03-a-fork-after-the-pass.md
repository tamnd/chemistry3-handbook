---
title: Một ngã ba sau đèo
source: content/O3-physical-organic-chemistry/13-dynamics-beyond-the-hill/03-a-fork-after-the-pass.md
source_hash: ea8de46d
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn đã biết hai sản phẩm đến từ một chất ra sao. Có hai ngọn đèo, đèo thấp hơn thắng, và hiệu của hai độ cao cho tỉ số (@def:cjg-kinetic-control). Mục này có một ngọn đèo và hai sản phẩm.

## Một ngọn đèo, hai thung lũng {#sec:dyn-one-pass}

::: figure fig:dyn-fork-in-the-road {fig=o3-13-fork-in-the-road width=1}
Một mô hình với các con số bịa ra. Mọi viên bi đến từ bên trái và vượt qua cùng một ngọn đèo. Sau đèo, đáy thung lũng nhô lên ở giữa thành một sống đồi. Hai thung lũng bên phải là ảnh gương của nhau. Các đường cách nhau 10 kJ/mol, và độ cao tính từ đèo.
:::

Hãy nhìn dọc đường ở giữa của @fig:dyn-fork-in-the-road. Ngay sau đèo, đường này là đáy của một thung lũng: viên bi nào lệch ra một chút thì lăn trở về. Đi xa hơn, vẫn đường ấy lại là đỉnh của một sống đồi, và viên bi nào lệch ra một chút thì lăn đi luôn. Ở đâu đó giữa hai chỗ ấy, mặt đất theo chiều ngang của đường là phẳng. Ở đó con đường đã tách làm hai, và không có biển chỉ đường nào.

::: definition def:dyn-bifurcation (Ngã ba phía sau đèo) {lean="none: một định nghĩa, không có gì để chứng minh"}
Ở **sự phân nhánh của đường phản ứng**, con đường phía sau một ngọn đèo tách thành hai thung lũng, và trước chúng không có ngọn đèo thứ hai nào.
:::

Một giản đồ không vẽ được điều này. Nó có chỗ cho một đường, nên nó vẽ một ngọn đồi và một sản phẩm (@fig:dyn-one-pass-two-products).

::: figure fig:dyn-one-pass-two-products {fig=o3-13-one-pass-two-products width=1}
Các hình vẽ phác, không có con số. Bên trái: hai sản phẩm, mỗi sản phẩm một ngọn đèo; hiệu của hai độ cao định ra tỉ số. Bên phải: hai sản phẩm sau một ngọn đèo. Không có hiệu độ cao nào để bạn đưa vào công thức.
:::

Ngoài mô hình của chúng ta thì có chuyện như vậy không? Một cái vòng có hai liên kết đôi và một ketene (phân tử có C=C=O) cho hai sản phẩm, và cả hai đều đi ra trực tiếp. Máy tính chỉ tìm thấy *một* ngọn đèo thấp cho cả hai [@ussing2006]. Một bài tổng quan năm 2008 nói những ngã ba như thế phổ biến đến mức đáng ngạc nhiên [@ess2008]. Với cả hai bài báo, chúng tôi đã đọc bản tóm tắt, chưa đọc toàn văn.

::: law law:dyn-no-second-hill (Không có ngọn đồi thứ hai nào quyết định) {lean="none: suy ra từ ý nghĩa của một ngã ba; còn chính tỉ số thì cần đến chuyển động"}
Nếu hai sản phẩm có chung ngọn đèo cuối cùng, tỉ số của chúng không do hiệu độ cao của hai ngọn đèo định ra. Nó do cách các phân tử vượt qua đèo, và do hình dạng của vùng đất phía sau đèo, định ra.
:::

Độ sâu của hai thung lũng cũng không quyết định, chừng nào không có gì từ đó đi trở ra. Các viên bi đã chọn trước khi xuống tới đáy.

## Năm mươi viên bi {#sec:dyn-slant}

Bây giờ hãy trả lời câu hỏi ở đầu chương. Chương trình của chúng tôi cho năm mươi viên bi xuất phát trên đèo của mô hình. Chúng có các vận tốc và các dao động nhỏ sang hai bên như một đám đông ấm ở 25 °C. Chương trình theo dõi từng viên bi cho đến khi nó xuống sâu trong một thung lũng.

::: figure fig:dyn-many-balls-at-the-fork {fig=o3-13-many-balls-at-the-fork width=1 interactive=slant-of-the-start}
Một mô hình: năm mươi lần xuất phát từ một ngọn đèo, trên một tấm bản đồ. Bên trái: đám đông đi thẳng, và 25 trong 50 viên bi đến thung lũng trái. Bên phải: đám đông đi xiên 38 độ về bên trái, và 39 trong 50 viên bi đến đó. Không độ cao nào thay đổi.
:::

Nếu đám đông đi thẳng qua đèo, một nửa sang trái và một nửa sang phải. Vùng đất là ảnh gương của chính nó, và đám đông cũng vậy. Mỗi viên bi do dao động nhỏ của nó quyết định.

Bây giờ hãy cho đám đông đi xiên. Nó vẫn vượt qua ngọn đèo ấy, nhưng trung bình thì trong lúc vượt nó dịch sang trái một chút. Đi xiên như thế không có gì lạ. Trên phần lớn các bản đồ, con đường lên đèo không thẳng, và các viên bi giữ hướng mà chúng đang có. Trong một phân tử thật, hai bên hiếm khi là ảnh gương của nhau, và khi ấy độ xiên tự nó đã có sẵn.

::: example ex:dyn-fork (Tám mươi trên hai mươi mà không có ngọn đồi thứ hai)
*Câu hỏi.* Trong mô hình của chúng tôi, đám đông đi xiên 38 độ. Điều này làm gì với tỉ số, và hiệu độ cao nào sẽ làm được như vậy?

*Đếm.* Ta theo dõi 400 viên bi, để sự tình cờ có vai trò nhỏ hơn. 319 viên đến bên trái, tức là 80 phần trăm. Tỉ số là 80 : 20, tức là 4.

*Các độ cao.* Đèo là chung cho tất cả. Hai thung lũng sâu như nhau. Hiệu độ cao là 0 kJ/mol.

*Nếu bạn đã tin là có hai ngọn đèo:* tỉ số 4 ở 298 K cần $RT \ln 4 = 2{,}48 \times 1{,}386 = \qty{3.44}{kJ/mol}$. Bạn sẽ ghi con số này vào sổ tay, mà trên bản đồ không hề có ngọn đồi nào như thế.
:::

Vậy đáp án của câu hỏi ở đầu chương là câu thứ ba: *cách các viên bi vượt qua đèo*. "Nửa này nửa kia" chỉ đúng với một đám đông không đi xiên. Độ cao của đèo quyết định viên bi vượt qua nó *thường xuyên đến đâu*. Đó là tốc độ phản ứng, và nó không cho biết gì về trái và phải.

## Có thể đo được gì? {#sec:dyn-fork-tests}

Bạn thấy các sản phẩm, chứ không thấy bản đồ. Làm sao bạn biết sau lưng chúng có một ngã ba? Trước hết hãy nói mỗi mô hình cấm điều gì.

**Hai ngọn đèo.** Tỉ số là $\mathrm{e}^{\Delta/RT}$, với $\Delta$ là hiệu của hai độ cao. Nếu bình nóng lên, tỉ số phải tiến gần đến 1, miễn là hai đèo rộng như nhau.

**Một ngọn đèo và một ngã ba.** Không có $\Delta$ nào. Trong mô hình của chúng tôi, các phần hầu như không nhúc nhích (@fig:dyn-what-a-fork-does-to-temperature).

::: figure fig:dyn-what-a-fork-does-to-temperature {fig=o3-13-what-a-fork-does-to-temperature width=1}
Hai mô hình với các con số bịa ra. Cả hai cho 80 phần trăm sản phẩm bên trái ở 25 °C. Với hai ngọn đèo, phần này giảm từ 89 phần trăm ở 200 K xuống 70 phần trăm ở 500 K. Với một ngã ba và độ xiên 38 độ, nó ở trong khoảng từ 79 đến 80.
:::

Đây là một gợi ý, chưa phải phán quyết. Hai ngọn đèo cao *bằng nhau* nhưng rộng khác nhau cũng cho một tỉ số không nhúc nhích. Và một ngã ba thật có thể có độ xiên thay đổi theo nhiệt độ. Vì thế bạn cần một nhân chứng thứ hai.

Nhân chứng thứ hai là hiệu ứng đồng vị (@sec:eli-heavy). Một nguyên tử nặng làm phân tử chậm lại trên đèo nếu các liên kết của nguyên tử ấy thay đổi ở đó. Với hai ngọn đèo, mỗi sản phẩm có đèo riêng, và mỗi sản phẩm có các hiệu ứng riêng. Với một ngã ba, cả hai sản phẩm có chung một ngọn đèo, và các hiệu ứng của đèo phải như nhau cho cả hai (@fig:dyn-isotope-map-with-a-fork).

::: figure fig:dyn-isotope-map-with-a-fork {fig=o3-13-isotope-map-with-a-fork width=1}
Điều hai mô hình dự đoán cho các nguyên tử nặng ở hai vị trí của một phân tử. Liên kết ở vị trí 1 được tạo ra trên cả hai con đường. Liên kết ở vị trí 2 chỉ được tạo ra trên đường đến sản phẩm Q. Các chữ trong hình là một quy tắc áng chừng, không phải giá trị đo được.
:::

Nhưng sau đèo còn có một lần chọn thứ hai, và các nguyên tử nặng cũng có thể góp phần ở đó. Chúng chuyển động chậm hơn, và ở một ngã ba thì chừng ấy là đủ để dẫn nhiều phân tử hơn về một phía. Người ta đã tính một trường hợp có ngã ba đối xứng gương, cho một alkene và một phân tử oxygen singlet. Một nguyên tử H và một nguyên tử D đứng ở hai vị trí như nhau, và không có ngọn đồi nào riêng cho H hay cho D. Thế mà nguyên tử H vẫn bị lấy nhiều hơn nguyên tử D [@singleton2003]. Lần chọn ấy không phải là chuyện duy nhất xảy ra sau đèo. Với cái vòng và ketene của @sec:dyn-one-pass, các hiệu ứng đo được của carbon-13 không khớp với đèo và công thức của nó. Các tác giả đưa ra một lí do khác chứ không phải ngã ba: có những quỹ đạo quay lại khi đã ở *phía sau* đèo. Theo họ, tính cả điều này thì các quỹ đạo tính ra có thể giải thích chung các quan sát của họ [@ussing2006].

::: figure fig:dyn-check-hill-or-fork {fig=o3-13-check-hill-or-fork width=1}
Dành cho các câu hỏi. Bốn hình vẽ phác của giản đồ, nhìn từ trên xuống hoặc từ bên cạnh. P và Q là hai sản phẩm.
:::

::: check chk:dyn-fork
1. Với hình nào trong @fig:dyn-check-hill-or-fork bạn tính được tỉ số P : Q từ hai độ cao?
2. Trong mô hình, đám đông đi thẳng, và một thung lũng được đào sâu thêm 20 kJ/mol ở xa phía sau ngã ba. Tỉ số thay đổi ra sao?
3. Một tỉ số là 70 : 30 ở 0 °C và cũng thế ở 80 °C. Điều này loại bỏ mô hình nào, và hai mô hình nào còn lại?
4. Hai sản phẩm có các hiệu ứng đồng vị như nhau ở mọi vị trí. Điều này phù hợp với cái gì?
:::
