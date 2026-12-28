---
title: Đọc một tệp thông tin với lòng nghi ngờ
source: content/M2-solid-state-chemistry/05-reading-a-structure/06-a-record-read-with-doubt.md
source_hash: b9dbba10
translator: agent:vi-2026-12
reviewed_by: ""
---

## Trong một tệp có gì {#sec:pdr-what-stands}

Bạn đã đọc một cấu trúc từ các vạch của nó. Phần lớn thời gian thì có người đã làm việc ấy trước bạn, và bạn mở một tệp. Các tệp như thế làm ra cho máy, nhưng người cũng đọc được.

::: definition def:pdr-crystallographic-record (Tệp thông tin tinh thể học) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Tệp thông tin tinh thể học** là tệp ghi ô mạng, tính đối xứng, loại và chỗ của từng nguyên tử, và bài báo mà tất cả những điều ấy lấy từ đó.
:::

Nó là một tệp theo nghĩa của @def:dbs-record: một mục có giá trị, điều kiện, nguồn và một con số. Crystallography Open Database đã thu thập chúng từ năm 2003, và ai cũng được đọc [@grazulis2012]. Tệp 9003308 của nó là muối [@cod9003308]. Các thầy cô dùng bộ sưu tập này để dạy mà không cần dụng cụ nào [@grazulis2015], và chúng tôi cũng vậy.

::: figure fig:pdr-a-record-with-notes {fig=m2-05-a-record-with-notes width=1}
Sáu dòng của tệp về muối, và mỗi dòng một câu hỏi. Hai câu trả lời là "không ghi" [@cod9003308].
:::

Từ những dòng này bạn tính được mọi thứ trong chương: khoảng cách, góc, cường độ và khối lượng riêng. Nhóm $Fm\bar{3}m$ cho biết mạng là tâm mặt, và các chỗ $0\,0\,0$ và $\tfrac12\,\tfrac12\,\tfrac12$ được lặp lại cho đến khi mỗi loại có bốn ion.

## Ba câu hỏi {#sec:pdr-three-questions}

Một tệp là điều mà ai đó *khẳng định*. Nó đã qua tay một người, qua một dụng cụ và một chương trình. Ba câu hỏi tìm ra được phần lớn những gì bạn nên biết.

**1. Những con số nào được tự do?** Trong muối, các ion nằm ở đỉnh và ở giữa cái hộp, và tính đối xứng không cho chúng lựa chọn nào khác. Không ai đo những số 0 và số một nửa ấy. Ở thạch anh thì khác: chỗ của oxygen có ba con số, 0,4146; 0,2678 và 0,7854, và số nào cũng phải đi tìm [@cod9013321]. Một con số tự do thì có sai số. Một con số do tính đối xứng ấn định thì không, nhưng việc chọn tính đối xứng có thể sai.

**2. Sai số lớn bao nhiêu, và ở nhiệt độ nào?** Độ không đảm bảo đứng trong ngoặc sau con số và tính theo chữ số cuối của nó: 5,6401(2) nghĩa là từ 5,6399 đến 5,6403, hoặc ra ngoài một chút. Tệp về muối của chúng ta không có ngoặc nào. Khi ấy bạn không biết bao nhiêu chữ số là tin được. Và tinh thể nở ra khi ấm lên, nên một cạnh không kèm nhiệt độ chỉ là nửa con số.

**3. Cấu trúc giải thích phép đo tốt đến đâu?** Bạn đã tính các cường độ và so chúng với một bảng. Thước đo thường dùng cho việc này là giá trị $R$.

## Một con số cho độ khớp {#sec:pdr-r-value}

Lấy căn bậc hai của mỗi cường độ đo được, vì nó đi theo độ lớn của $F$. Làm như thế với các cường độ tính được. Cộng mọi độ lệch, bỏ dấu của chúng, rồi chia cho tổng của các giá trị đo được:
$$ R = \frac{\sum \bigl\lvert\, F_\text{đo} - F_\text{tính} \bigr\rvert}{\sum F_\text{đo}}. $$ {#eq:pdr-r-value}

Ở đây mọi $F$ đều lấy là số dương. $R$ nhỏ nghĩa là hình ảnh và phép đo khớp nhau.

::: example ex:pdr-r-value (Hai hình ảnh của muối)
Lấy năm vạch của muối dưới 60°, với căn bậc hai của các cường độ. Phép tính đầy đủ là ở @sec:pdr-against-measurement. Phép tính thứ hai coi sodium và chlorine là những nguyên tử *bằng nhau*, nên các vạch lẻ của nó bằng 0.

| Vạch | đo được | với $\ce{Na+}$ và $\ce{Cl-}$ | với các nguyên tử bằng nhau |
| --- | --: | --: | --: |
| 111 | 3,6 | 2,9 | 0 |
| 200 | 10,0 | 10,0 | 10,0 |
| 220 | 7,4 | 8,1 | 8,1 |
| 311 | 1,4 | 1,4 | 0 |
| 222 | 3,9 | 4,6 | 4,6 |

Cột đo được cộng lại là 26,3. Các độ lệch của phép tính thứ nhất cộng lại là 2,1, vậy $R = 0{,}08$. Các độ lệch của phép tính thứ hai cộng lại là 6,4, vậy $R = 0{,}24$.

Hình ảnh thứ hai sai, vậy mà nó vẫn giải thích được ba vạch mạnh nhất trong năm vạch. $R$ bằng 24 % không có nghĩa là "đúng 76 %".
:::

Một cấu trúc làm cẩn thận từ một đơn tinh thể dùng hàng nghìn vạch và có $R$ bằng vài phần trăm. Chúng tôi đưa điều này ra như kinh nghiệm của ngành và không có nguồn nào ghi một giới hạn. $R$ nhỏ là điều cần, nhưng chưa đủ: một nguyên tử nhẹ đặt sai chỗ hầu như không làm nó thay đổi, vì lí do ở @sec:pdr-cannot-say.

## Năm đo và cách đo {#sec:pdr-year-and-method}

::: figure fig:pdr-one-cell-three-years {fig=m2-05-one-cell-three-years width=1}
Cạnh ô mạng của muối theo mười bốn phép đo từ năm 1923 đến năm 2004. Mọi giá trị trừ giá trị cuối nằm trong một bảng của năm 1953 [@swanson1953]. Giá trị cuối lấy từ một tệp của năm 2004 [@cod9003308].
:::

Muối có đang lớn lên không? Không. Giá trị đầu tiên nhỏ hơn 1,3 pm, tức là một phần tư của một phần trăm. Sau năm 1936 các giá trị khớp nhau đến khoảng 0,1 pm. Cái đã thay đổi là dụng cụ, bước sóng mà người ta tin, và những vạch mà họ dùng.

Danh sách của potassium chloride có một cái bẫy kiểu khác. Phần lớn các giá trị nằm gần 629,3 pm. Hai giá trị, của năm 1942 và năm 1944, là 630,7 và 630,5 pm. Chúng không được đo bằng tia X. Chúng được tính ngược từ khối lượng riêng [@swanson1953a]. Đó cũng là một phương pháp tốt, nhưng sai số của nó thì khác. Nếu không xem phương pháp, bạn sẽ tưởng là tinh thể đã thay đổi.

Với những chất rắn không đơn giản thì còn một câu hỏi nữa. *Mọi chỗ có đầy không?* Một tệp có thể ghi rằng một chỗ được lấp trong 95 % số ô mạng. Đó không phải là lỗi. Ô mạng của một tệp là trung bình của mọi ô mạng trong tinh thể, và tinh thể thật thì có chỗ trống. Chương 9 và Chương 10 nói về chúng.

::: check chk:a-record-read-with-doubt
Hai tệp của cùng một chất rắn ghi cạnh 5,431 Å và 5,4310(2) Å. Tệp nào cho bạn biết nhiều hơn, và cụ thể là nhiều hơn điều gì? Bạn phải hỏi câu nào trước khi so sánh chúng?
:::
