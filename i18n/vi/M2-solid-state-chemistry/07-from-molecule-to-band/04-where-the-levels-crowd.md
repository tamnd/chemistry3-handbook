---
title: Chỗ các mức chen nhau
source: content/M2-solid-state-chemistry/07-from-molecule-to-band/04-where-the-levels-crowd.md
source_hash: 40292aef
translator: agent:vi-2026-12
reviewed_by: ""
---

Một vùng có đáy, có đỉnh và có bề rộng. Đã hết chưa? Hết, nếu các mức trải đều giữa hai đầu. Nhưng chúng không trải đều. Bạn đã thấy điều này với các đỉnh trên hình tròn: nhiều ở đáy, nhiều ở trên cùng, ít ở giữa. Trong chất rắn điều này quan trọng, vì các electron lấp chiếc thang từ dưới lên, và chuyện gì xảy ra ở chỗ chúng dừng lại thì tuỳ vào việc ở đó có bao nhiêu bậc.

## Lật nghiêng vùng {#sec:rtb-on-its-side}

Việc này cần một cái thước và không cần công thức nào. Lấy đường cong của vùng. Chấm lên nó những chấm cách đều nhau theo $k$, vì các làn sóng của chuỗi cách đều nhau. Bây giờ hãy quên $k$ đi. Nhìn các chấm từ bên cạnh, để chỉ còn lại độ cao của chúng.

::: figure fig:rtb-turned {fig=m2-07-band-turned-on-its-side width=1}
Bốn mươi làn sóng của một chuỗi. Bên trái, các chấm trên đường cong. Ở giữa, độ cao của chúng. Bên phải, số mức trong mỗi bước năng lượng.
:::

Chỗ nào đường cong nằm ngang thì nhiều chấm có độ cao gần như nhau, và các vạch chen nhau. Chỗ nào đường cong dốc thì các chấm cách xa nhau về độ cao, và các vạch thưa ra. Đếm chúng trong tám bước bằng nhau, bạn được 9, 4, 4, 3, 3, 4, 4, 9. Tổng là 40, đúng như phải thế.

::: definition def:rtb-density-of-states (Mật độ trạng thái) {concept=density-of-states lean="none: định nghĩa một từ, không có gì để chứng minh"}
**Mật độ trạng thái** $g(E)$ nói một chất rắn có bao nhiêu mức trong một bước năng lượng nhỏ ở $E$, chia cho độ lớn của bước ấy. Chúng ta tính cho mỗi nguyên tử, nên đơn vị của nó là 1/eV.
:::

Cái tên thì dài mà ý thì ngắn: *vùng nằm ngang thì dày, vùng dốc thì thưa.* "Trạng thái" là từ của vật lí để chỉ một orbital ở đúng chỗ của nó trên thang.

Với chuỗi, bạn cũng có thể rút $g$ ra từ @eq:rtb-band. Đường cong càng dốc thì càng ít mức, nên $g$ tỉ lệ với một chia cho độ dốc. Độ dốc của cosin là một sin, và sin ở độ cao $E$ là một căn bậc hai:

$$ \frac{g(E)}{g(\alpha)} = \frac{1}{\sqrt{1 - \left(\dfrac{E - \alpha}{2\beta}\right)^2}} $$ {#eq:rtb-crowd}

Bài tập @exr:rtb-density-by-slope làm việc này từng bước một.

::: example ex:rtb-crowd (Gần đầu vùng dày hơn bao nhiêu?)
*Với cùng một bước năng lượng nhỏ, chuỗi có số mức ở gần $\alpha + 1{,}9\beta$ gấp mấy lần ở giữa vùng?*

*Thay số.* $(E - \alpha)/2\beta = 1{,}9/2 = 0{,}95$, và $0{,}95^2 = 0{,}9025$. Vậy tỉ số là $1/\sqrt{1 - 0{,}9025} = 1/0{,}3122 = 3{,}2$.

*Kiểm tra.* Ở giữa, $E = \alpha$, tỉ số phải bằng 1, và đúng là như vậy. Ở hai giới hạn, căn đi về không, nên $g$ vọt lên. Đó là đầu nằm ngang của đường cong.

*Nhìn lại.* Trong @fig:rtb-turned, cột thấp nhất có 9 mức và cột ở giữa có 3. Cái thước và dấu căn kể cùng một chuyện.
:::

::: figure fig:rtb-density {fig=m2-07-density-of-a-chain width=1}
Mật độ trạng thái của một chuỗi. Năng lượng đi lên trên như trong mọi hình của chúng tôi, nên đường cong nằm nghiêng. Phần đậm là phần đã lấp khi mỗi nguyên tử mang đến một electron.
:::

Có phải chất rắn nào cũng có hai cái sừng như thế ở hai đầu không? Không. Chúng là của chuỗi, nơi đường cong nằm ngang dần khi đến hai đầu. Trong lưới và trong tinh thể, sóng có nhiều hướng để đi, hai cái sừng nhoè mất, và mỗi chất rắn có dáng riêng của mình, có đồi và có thung lũng. Quy tắc đằng sau thì vẫn còn: nằm ngang thì dày.

## Lấp đầy nó {#sec:rtb-fill}

Bây giờ các electron đi vào, mỗi mức hai electron, từ dưới lên. Giả sử mỗi nguyên tử mang đến một electron. Một chuỗi $N$ nguyên tử có $N$ mức với $2N$ chỗ, và $N$ electron lấy một nửa số chỗ. Vùng *đầy một nửa*, và phần được lấp dừng ở $\alpha$, đúng chính giữa.

Chỗ dừng ấy có tên trong vật lí, *mức Fermi*. Hãy nhớ nó như mực nước. Ở dưới nó mọi chỗ đều có người ngồi, ở trên nó mọi chỗ đều trống. Trong một vùng đầy một nửa, chỗ trống kế tiếp gần hơn năng lượng nhiệt đến 20 000 lần (@ex:rtb-step), nên các electron ở mực nước lúc nào cũng có thể đi lên. Chương 8 làm ra một sợi dây dẫn điện từ điều này.

::: check chk:rtb-half-filled
::: figure fig:rtb-check-filled {fig=m2-07-check-half-filled width=1}
Một vùng với bốn vạch. Các đường chấm cho thấy mỗi vạch gặp đường cong ở phần nào của trục $k$: một phần tư, một nửa, ba phần tư, trọn cả trục.
:::

1. Khi mỗi nguyên tử mang đến một electron, vùng được lấp đến vạch nào?
2. Với một electron rưỡi cho mỗi nguyên tử thì đến vạch nào?
3. Vạch a nằm thấp hơn nhiều so với nửa độ cao từ đáy đến vạch b. Thế mà nó ứng với một phần tư số chỗ. Vì sao không có gì mâu thuẫn?
:::

## Nửa dưới giữ, nửa trên đẩy {#sec:rtb-bonding-below}

Tất cả những điều này làm gì cho mẩu kim loại? Hãy nhìn lại các orbital bên cạnh @fig:rtb-band-over-k. Ở gần đáy, các hàng xóm có dấu giống nhau, và các mối nối giữ. Ở gần đỉnh, chúng có dấu ngược nhau, và các mối nối đẩy. Ở đúng chính giữa, mối nối không làm gì. Vậy vùng được cắt làm hai nửa: một nửa *liên kết* ở dưới $\alpha$ và một nửa *phản liên kết* ở trên nó.

Hãy rót electron vào và theo dõi phần lợi. Lúc đầu mỗi electron mới vào một mức có tác dụng giữ, và chất rắn càng lúc càng chắc. Cứ như vậy cho đến khi nửa liên kết đầy. Từ đó trở đi, mỗi electron mới vào một mức có tác dụng đẩy, và lấy lại những gì các electron trước đã cho. Khi cả vùng đầy, phần lợi không còn gì, đúng như với hai nguyên tử helium, ở đó cặp electron thứ hai xoá sạch công của cặp thứ nhất.

::: figure fig:rtb-bonding {fig=m2-07-bonding-below width=1}
Bên trái, hai nửa của vùng. Bên phải, phần lợi của mỗi nguyên tử khi vùng được lấp dần. Phần lợi lớn nhất khi vùng đầy một nửa: $4|\beta|/\pi$ cho mỗi nguyên tử.
:::

::: derivation der:rtb-gain (Phần lợi khi vùng được lấp đến một mức bất kì) {lean="none: tổng trên các mức của một mô hình chuyển thành tích phân, ở đây làm bằng tay"}
Mỗi nguyên tử mang đến $n$ electron, với $n$ từ 0 đến 2. Chúng lấp các mức từ $ka = 0$ đến $ka = \pi n/2$, và mỗi mức có hai electron.

Với mỗi nguyên tử, phần năng lượng ở dưới $\alpha$ là trung bình trên các làn sóng:
$$ \frac{2}{\pi}\int_0^{\pi n/2} 2\beta\cos\theta\,d\theta = \frac{4\beta}{\pi}\sin\frac{\pi n}{2}. $$

*Thử lại.* Với $n = 1$, nó là $4\beta/\pi = 1{,}273\beta$, con số mà các vòng đã ổn định ở đó (@ex:rtb-energy-settles). Với $n = 2$, nó bằng 0. Với $n = 0{,}5$, nó là $0{,}90\beta$: nửa electron đầu tiên đã mang lại 70 phần trăm tất cả những gì có thể được lợi.
:::

Đây có phải chỉ là một trò chơi với những chuỗi không? Hãy đến bảng tuần hoàn và tìm một hàng kim loại lấp dần một vùng, từng electron một. Từ kali đến kẽm, mỗi kim loại có nhiều hơn kim loại đứng trước một electron ngoài. Nếu hình ảnh này đúng thì các kim loại ở giữa hàng phải giữ nhau chắc nhất. Chất rắn giữ nhau chắc thì nóng chảy muộn, vậy hãy nhìn các điểm nóng chảy.

::: figure fig:rtb-melting {fig=m2-07-melting-points-of-a-row width=1}
Điểm nóng chảy của các kim loại từ kali đến kẽm [@robie1995]. Scandium (scanđi) không có giá trị trong bảng của chúng tôi, nên chỗ của nó để trống.
:::

Ngọn đồi ở đó. Nó bắt đầu ở 336 K với kali, lên hơn 2100 K ở vanadium (vanađi) và chromium (crom), và kết thúc ở 693 K với kẽm. Và có một chỗ lõm ở manganese (mangan) mà hình ảnh này không giải thích được. Chúng tôi coi đây là một thành công kèm một lời cảnh báo. Hình ảnh này có một orbital ở mỗi nguyên tử và một mối nối, còn kim loại thật trong hàng này có một orbital s và năm orbital d, và ở vài kim loại các electron giữ spin song song, như Chương 10 sẽ kể. Điểm nóng chảy cũng không chỉ nói về "giữ nhau", vì kim loại lỏng cũng có vùng. Bài thực hành @lab:rtb-melting-row để bạn tự quyết định gán bao nhiêu phần của ngọn đồi cho vùng.

Thêm một trường hợp nữa, vì nó gọn đẹp quá. Có những muối trong đó các ion phẳng, với một nguyên tử platinum (platin) ở giữa, xếp chồng lên nhau như những cái đĩa. Trong muối thường, các nguyên tử platinum cách nhau khoảng 330 pm. Ở đó, mép trên của vùng đã lấp gồm những orbital đẩy các nguyên tử platinum ra xa nhau. Bây giờ hãy lấy đi khoảng 0,3 electron cho mỗi platinum. Chúng rời khỏi *phía trên*, tức là rời khỏi các mức có tác dụng đẩy. Điều gì phải xảy ra? Các đĩa phải xích lại gần nhau, và đúng là như vậy: khoảng cách trong những muối ấy là 270 đến 300 pm [@hoffmann1988]. Lấy electron đi, và liên kết ngắn lại. Với một phân tử, bạn sẽ thấy điều đó lạ. Với một vùng và hai nửa của nó thì đó là điều bạn dự đoán được.
