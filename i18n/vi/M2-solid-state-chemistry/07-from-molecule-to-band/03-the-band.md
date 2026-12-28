---
title: Vùng năng lượng
source: content/M2-solid-state-chemistry/07-from-molecule-to-band/03-the-band.md
source_hash: 7b0edea9
translator: agent:vi-2026-12
reviewed_by: ""
---

Chiếc thang có hai đầu không nhúc nhích, và ở giữa có một bậc cho mỗi nguyên tử. Không ai viết 10²⁰ con số lên một trang giấy. Chúng ta cần một cách nói về tất cả cùng một lúc, và muốn vậy thì cần một cái tên cho mỗi bậc.

## Một con số cho mỗi làn sóng {#sec:rtb-number-for-each-wave}

Trong vòng, mỗi mức có số $j$, và $j$ nói có bao nhiêu sóng trọn vẹn nằm vừa quanh vòng. Đó là cái tên tốt cho một vòng nhỏ và cái tên dở cho một sợi dây. "Sóng số 37 triệu" không cho bạn biết gì cả khi bạn chưa biết sợi dây dài bao nhiêu.

Một nguyên tử trong lòng sợi dây nhận ra điều gì của làn sóng? Chỉ nhận ra làn sóng thay đổi bao nhiêu từ đây đến nguyên tử bên cạnh. Nếu một sóng trọn vẹn cần mười nguyên tử thì mỗi bước làn sóng quay 36°. Vậy hãy lấy *điều này* làm tên. Viết góc quay từ nguyên tử này sang nguyên tử kia là $ka$, trong đó $a$ là khoảng cách giữa hai hàng xóm. Khi ấy $k$ là góc quay của sóng cho mỗi đơn vị độ dài dọc theo chuỗi.

::: figure fig:rtb-waves {fig=m2-07-waves-on-a-chain width=1 interactive=waves-on-a-chain}
Ba orbital của một chuỗi dài. Đường mảnh là làn sóng, và mỗi nguyên tử lấy giá trị của làn sóng tại chỗ của mình. Trong hình động, bạn vặn $k$ từ đầu này đến đầu kia.
:::

Hãy đi qua @fig:rtb-waves từ trên xuống dưới.

- $k = 0$. Làn sóng không quay chút nào. Nguyên tử nào cũng có cùng một dấu, và mối nối nào cũng giữ.
- $k = \pi/2a$. Mỗi bước làn sóng quay 90°, nên một sóng trọn vẹn cần bốn nguyên tử. Cứ hai nguyên tử thì một nguyên tử có số 0. Không mối nối nào làm gì cả, vì lúc nào một trong hai đầu của nó cũng trống.
- $k = \pi/a$. Mỗi bước làn sóng quay 180°, nên hàng xóm nào cũng bị lộn ngược. Giữa mỗi mối nối có một nút, và mối nối nào cũng đẩy.

Vậy $k$ đếm các nút. $k$ càng lớn thì orbital càng nhiều nút và nằm càng cao. Bạn đã biết điều này từ hạt trong hộp và từ benzene, và ở đây không có gì mới. Hoffmann cũng nói với các nhà hoá học như vậy: $k$ là một cái nhãn, và nó đếm các nút [@hoffmann1988].

Sau $\pi/a$ thì có gì? Hãy thử quay 270° ở mỗi bước. Từ nguyên tử này sang nguyên tử kia, nó trông y như quay 90° về phía bên kia. Không nguyên tử nào phân biệt được hai cách, vì trong mô hình này làn sóng không có nghĩa gì ở *giữa* các nguyên tử. Vì vậy mọi orbital của chuỗi đều có $k$ từ $-\pi/a$ đến $\pi/a$. Làn sóng chạy sang trái có cùng năng lượng với làn sóng chạy sang phải, nên chúng ta chỉ vẽ nửa từ 0 đến $\pi/a$.

::: informal ($k$ không phải là gì)
$k$ không phải là một chỗ. Nếu một hình vẽ có trục $k$ hướng sang phải thì đầu bên trái không phải là "đầu bên trái của sợi dây". Mỗi điểm của hình là một orbital, và mỗi orbital ấy chạy qua *cả* chuỗi.
:::

## Một công thức cho cả chiếc thang {#sec:rtb-one-formula}

Bây giờ hãy đặt cái tên mới vào quy tắc cũ. Góc quay từ nguyên tử này sang nguyên tử kia trong vòng là $2\pi j/N$, và bây giờ chúng ta gọi nó là $ka$.

$$ E(k) = \alpha + 2\beta\cos ka $$ {#eq:rtb-band}

@fig:rtb-band-over-k cho thấy đường cong ấy. Nó bắt đầu ở đáy với $\alpha + 2\beta$, leo qua $\alpha$ ở giữa và kết thúc ở đỉnh với $\alpha - 2\beta$.

::: figure fig:rtb-band-over-k {fig=m2-07-band-over-k width=1}
Vùng của một chuỗi. Mỗi điểm của đường cong là một orbital. Ba orbital được vẽ ở bên cạnh.
:::

::: definition def:rtb-band (Vùng năng lượng) {concept=energy-band lean="none: định nghĩa một từ, không có gì để chứng minh"}
**Vùng năng lượng** là tập hợp mọi mức mà một loại orbital tạo thành khi nó ngồi ở mỗi nguyên tử, hay ở mỗi ô mạng, của một chất rắn. *Bề rộng* $W$ của nó là khoảng cách từ mức thấp nhất đến mức cao nhất trong các mức ấy.
:::

Với chuỗi có một orbital s ở mỗi nguyên tử, đọc được bề rộng ngay từ công thức:
$$ W = 4|\beta|. $$ {#eq:rtb-width}

Trong đó không có $N$. Số nguyên tử quyết định vùng có bao nhiêu mức, còn mối nối quyết định hai đầu của nó cách nhau bao xa. *Bao nhiêu* và *rộng bao nhiêu* là hai câu hỏi với hai câu trả lời.

Đường trong hình trông liền một nét. Nó không liền. Nó là một hàng điểm, mỗi điểm cho một làn sóng nằm vừa chuỗi, và chỉ cây bút chì của chúng ta biến nó thành một đường. Các điểm ấy gần nhau đến đâu?

::: example ex:rtb-step (Mười triệu mức)
*Một chuỗi mô hình có mười triệu nguyên tử và mối nối $\beta = -2{,}0$ eV. Mức này cách mức kế tiếp bao xa?*

*Vùng.* $W = 4 \cdot 2{,}0 = 8{,}0$ eV.

*Bước trung bình.* Mười triệu mức chia nhau 8,0 eV, nên bước trung bình là $8{,}0 \times 10^{-7}$ eV.

*Bước lớn nhất.* Đường cong dốc nhất ở giữa vùng. Một chuỗi hở có $ka$ cách nhau từng bước $\pi/N$, và độ dốc ở đó là $2|\beta|$. Vậy bước ấy là $4{,}0 \cdot \pi/10^7 = 1{,}3 \times 10^{-6}$ eV.

*So sánh.* Ở 300 K, năng lượng nhiệt $k_\mathrm{B}T$ là 0,026 eV, gấp 20 000 lần bước lớn nhất. Nếu bạn đẩy được một electron ở mép các mức đã đầy, nó sẽ tìm thấy ngay bậc trống kế tiếp.

*Nhìn lại.* Với khoảng cách của đồng, 256 pm, chuỗi này sẽ dài 2,6 mm. Các bước không bằng 0. Chúng nhỏ so với mọi thứ khác diễn ra trong sợi dây.
:::

Đó là câu trả lời cho câu hỏi ở trang đầu. Chiếc thang có thật, và bậc nào cũng sắc nét. Bạn vẽ được *bất kì bậc nào*: chọn $k$ của nó, đặt các dấu, rồi tính độ cao. Điều bạn không làm được là vẽ tất cả cạnh nhau, và cũng không ai cần đến.

::: check chk:rtb-count-nodes
::: figure fig:rtb-check-nodes {fig=m2-07-check-count-nodes width=1}
Bốn orbital của một chuỗi tám nguyên tử, chỉ vẽ dấu của chúng.
:::

1. Orbital nào có năng lượng cao nhất, và orbital nào thấp nhất?
2. Xếp hai orbital còn lại theo thứ tự.
3. Hàng c lặp lại sau bốn nguyên tử. Nó có $k$ nào?
:::

## Có những vùng đi xuống {#sec:rtb-s-and-p}

Đáy của một vùng có luôn nằm ở $k = 0$ không? Hãy đặt một orbital khác lên các nguyên tử rồi xem. Lấy các orbital p hướng dọc theo chuỗi. Mỗi orbital có một đầu dương và một đầu âm.

Ở $k = 0$, nguyên tử nào cũng có orbital giống hệt hàng xóm. Vậy mọi đầu dương đều chỉ sang phải, và mỗi đầu dương gặp đầu *âm* của nguyên tử kế tiếp. Mọi mối nối đều đẩy, và đó là đỉnh của vùng. Ở $k = \pi/a$, cứ hai orbital thì một orbital bị lật ngược. Bây giờ dương gặp dương và âm gặp âm, và mọi mối nối đều giữ. Đó là đáy của vùng (@fig:rtb-s-and-p).

::: figure fig:rtb-s-and-p {fig=m2-07-s-up-p-down width=1}
Vùng của các orbital s đi lên theo $k$, còn vùng của các orbital p dọc theo chuỗi đi xuống. Các orbital ở hai đầu cho thấy vì sao. Mô hình.
:::

Vậy không có quy tắc "$k$ nhỏ thì năng lượng thấp". Quy tắc thật có trước các vùng, và bạn đã có nó từ đầu: *hai dấu giống nhau ở hai đầu mối nối thì giữ.* Khi bạn thấy trong sách một đường cong đi xuống, hãy hỏi nó làm từ orbital nào và các hàng xóm của orbital ấy làm gì.

## Điều gì làm một vùng rộng ra {#sec:rtb-width}

$W = 4|\beta|$, nên câu hỏi "rộng bao nhiêu?" chính là câu hỏi "mối nối mạnh bao nhiêu?". Và mối nối phụ thuộc vào việc các orbital vươn vào nhau đến đâu.

::: figure fig:rtb-distance {fig=m2-07-width-and-distance width=1}
Cùng một chuỗi ở những khoảng cách khác nhau. Khi ở xa nhau, mọi nguyên tử có chung một năng lượng $\alpha$. Khi chúng đến gần, vùng mở ra. Mô hình: cứ thêm 60 pm thì mối nối giảm đi e lần.
:::

Hãy đọc @fig:rtb-distance từ phải sang trái. Ở xa thì không có mối nối, và mọi mức nằm trên một vạch. Đó là một chất khí. Đưa các nguyên tử lại gần, và vùng loe ra như miệng kèn. Từ đó có ba điều.

- *Vẫn những nguyên tử ấy, đứng gần nhau hơn thì cho vùng rộng hơn.* Hoffmann đã tính các chuỗi nguyên tử hydrogen cách nhau 3, 2 và 1 Å, tức là 300, 200 và 100 pm. Các nguyên tử càng gần, vùng càng rộng [@hoffmann1988].
- *Orbital vươn xa thì cho vùng rộng.* Các orbital s và p ngoài cùng của một kim loại xen phủ nhau nhiều. Các orbital bên trong thì nhỏ, nên các orbital 1s của những nguyên tử đồng trong sợi dây tạo thành một vùng gần như chỉ là một vạch. Chúng cũng có 10²⁰ mức, tất cả ở cùng một độ cao.
- *Vùng hẹp nghĩa là electron khó đi khỏi chỗ.* Mối nối yếu nghĩa là electron ở lại lâu tại một nguyên tử rồi mới sang nguyên tử kế tiếp. Điều đó làm gì với một tinh thể là chuyện của Chương 8.

Lời cuối về lí do vì sao tất cả những điều này dùng được. Bạn có thể hỏi ai cho phép electron trong tinh thể có một làn sóng với một $k$, khi mà một hạt nhân thật hút mạnh hơn một chữ $\alpha$ nhiều. Câu trả lời là một định lí của Felix Bloch trong vật lí chất rắn: trong bất cứ thứ gì lặp lại, luôn chọn được các orbital là những làn sóng như thế, và chỉ hình dạng ở *bên trong* một bước là riêng của từng chất. Chúng ta dùng định lí và để phần chứng minh cho các nhà vật lí.
