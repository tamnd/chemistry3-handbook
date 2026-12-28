---
title: Thực hành số liệu, những hàng chữ dài
source: content/M2-solid-state-chemistry/03-stacking-oranges/08-long-letters.md
source_hash: d22adcfb
translator: agent:vi-2026-12
reviewed_by: ""
---

Trong ngăn kéo có chín tinh thể với những chồng dài. Hai chất, từ 12 đến 60 lớp. Bạn đọc các chồng, và bạn thử xem lớp nào có cao như lớp nào không.

::: lab lab:ccp-long-letters (Những hàng chữ dài) {kind=data data=M2/polytypes}
**Câu hỏi.** Chiều cao của một lớp có tuỳ vào những chữ cái quanh nó không? Và trong hai chất, chất nào gần với chồng lập phương hơn?

**Dữ liệu.** Cả chín đều là tệp của Crystallography Open Database: bốn tệp của zinc sulfide [@cod2310812; @cod2310815; @cod2310813; @cod2310814] và năm tệp của cadmium iodide [@cod8103827; @cod2106203; @cod2106204; @cod2106205; @cod2106999]. Cạnh $a$ là 382 pm ở bốn tệp đầu và 424 pm ở các tệp còn lại. Một lớp ở đây là một lớp lưu huỳnh hoặc một lớp iodine.

| Tên | Chất | Số lớp trong ô mạng | $c$, pm |
| ---- | -------------- | ---: | ------: |
| Z16 | zinc sulfide | 16 | 5008 |
| Z20 | zinc sulfide | 20 | 6260 |
| Z48 | zinc sulfide | 48 | 15 024 |
| Z60 | zinc sulfide | 60 | 18 780 |
| C12 | cadmium iodide | 12 | 4101 |
| C14 | cadmium iodide | 14 | 4784,5 |
| C16 | cadmium iodide | 16 | 5468 |
| C20 | cadmium iodide | 20 | 6835 |
| C30 | cadmium iodide | 30 | 10 252 |

Chỗ của 12 lớp iodine trong C12, từ dưới lên trên, viết thành $(x, y)$ theo phần của cạnh:

| Các lớp | Chỗ |
| ------ | ------------------------------------------------------ |
| 1 đến 4 | (0, 0), (⅔, ⅓), (⅓, ⅔), (⅔, ⅓) |
| 5 đến 8 | (0, 0), (⅔, ⅓), (⅓, ⅔), (⅔, ⅓) |
| 9 đến 12 | (⅓, ⅔), (⅔, ⅓), (0, 0), (⅔, ⅓) |

Các chữ cái của năm tinh thể khác:

| Tên | Các chữ cái |
| ---- | ------------------------------------------------ |
| Z16 | C A B C A B C A B A C B A C B A |
| Z20 | A B C A B C B A C A B C B A C B C A C B |
| C14 | A C A C B C A C A C B C A C |
| C16 | A C B C A C B C A C A C A C A C |
| C20 | A C B C A C A C A C A C A C A C A C A C |

**An toàn.** Bài này làm với một cái bảng và một cây bút chì. Các hợp chất của cadmium thì độc, và không ai cần đến chất rắn ấy ở đây.

**Cách làm.**

1. Lấy chữ A cho (0, 0), B cho (⅓, ⅔) và C cho (⅔, ⅓). Viết 12 chữ cái của C12.
2. Viết các dấu h và c dưới các chữ cái của cả sáu chồng. Lớp đầu tiên nằm trên lớp cuối của ô mạng bên dưới.
3. Tính phần của h cho từng chồng.
4. Vẽ $c$ theo số lớp cho cả chín tinh thể. Bạn thấy gì?
5. Tính chiều cao của một lớp cho mỗi chất, và so nó với chiều cao của bóng cứng, $\sqrt{2/3}\,a$.
6. Trong Z48, các dấu là h ở những lớp 1, 10, 17, 26, 33 và 42, và là c ở mọi lớp khác. Sau bao nhiêu lớp thì *các dấu* lặp lại? Vì sao ô mạng dài hơn thế?

**Bạn ghi lại gì.** Một bảng chín hàng với các cột tên, chiều cao của một lớp, phần của h (cho sáu chồng), và một câu cho mỗi câu hỏi trong hai câu hỏi.
:::

## Chúng tôi tìm thấy gì {#sec:ccp-lab-letters}

Hãy che phần này lại cho đến khi bảng của bạn đã xong. Một chương trình của chúng tôi đọc chín tệp, sắp các lớp theo chiều cao rồi viết ra các chữ cái. Nó cho các dấu sau đây.

| Tên | Các dấu | Phần của h |
| ---- | ------------------------------------------------ | -----: |
| Z16 | h c c c c c c c h c c c c c c c | 0,13 |
| Z20 | h c c c c h c c h c c h c c c h c c h c | 0,30 |
| C12 | h c h c h c h h h c h h | 0,67 |
| C14 | h h h c h c h h h c h c h h | 0,71 |
| C16 | h c h c h c h c h h h h h h h h | 0,75 |
| C20 | h c h c h h h h h h h h h h h h h h h h | 0,90 |

*Bước 1.* C12 là A C B C A C B C B C A C.

*Bước 4.* Các điểm của zinc sulfide nằm trên một đường thẳng qua gốc toạ độ, và các điểm của cadmium iodide nằm trên một đường thẳng khác. Vậy lớp nào cũng thêm vào cùng một chiều cao, dù hàng xóm của nó là gì.

*Bước 5.* Một lớp của zinc sulfide cao 313,0 pm, còn những quả bóng thì đòi 311,9. Một lớp của cadmium iodide cao 341,75 pm, còn những quả bóng thì đòi 346,2. Vậy chồng thứ nhất cao quá một chút xíu, và chồng thứ hai dẹt đi 1,3 phần trăm.

Bây giờ hãy cẩn thận với bước 4. Nó có đẹp quá không? Trong cả chín tệp, các điểm nằm trên đường thẳng đến tận chữ số cuối cùng. Phép đo thật thì bao giờ cũng tản ra một chút. Chúng tôi nghĩ rằng những người viết các tệp đã đo chiều cao của một lớp một lần rồi nhân lên. Các tệp không nói điều đó. Nếu đúng thế thì đường thẳng trong hình bạn vẽ cho thấy điều họ *giả định*, chứ không phải điều họ tìm ra. Muốn thử nó, bạn cần chín lần đo $c$ riêng rẽ.

*Bước 6.* Các dấu lặp lại sau 16 lớp. Các chữ cái thì không: sau 16 lớp, hàng chữ bắt đầu lại ở một chữ khác. Phải sau ba vòng, 48 lớp, thì lớp đầu tiên mới lại nằm ngay trên chính nó. Z60 cũng làm như thế với $3\times20$. Một ô mạng dài gấp ba cho bạn biết có một bước đẩy sang bên, chứ không cho biết hình mẫu phong phú hơn.

*Hai chất.* Zinc sulfide phần lớn là c, với vài h. Cadmium iodide phần lớn là h, với vài c. Đó là một gợi ý về năng lượng của chúng, nhưng là gợi ý yếu: một cơ sở dữ liệu chỉ cho thấy những tinh thể mà ai đó thấy đáng viết một bài báo.
