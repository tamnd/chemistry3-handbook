---
title: Đi mà không có đích
source: content/T2-transport-phenomena-and-unit-operations/01-why-stir/01-a-walk-with-no-aim.md
source_hash: cd2dc9fb
translator: agent:vi-2026-12
reviewed_by: ""
---

Một giọt nước rời tấm khăn ướt và thành hơi. Hãy đi theo một phân tử của nó qua không khí trong phòng.

## Nhanh mà chẳng đến đâu {#sec:stw-fast}

Ở 25 °C, phân tử hơi nước có tốc độ trung bình 592 m/s. Máy bay chở khách cũng không bay nhanh bằng. Sau một giây, phân tử đã đi được 592 m đường.

Nhưng nó không bay thẳng. Cứ khoảng 0,13 µm nó lại va vào một phân tử không khí và rẽ sang hướng khác. Mỗi giây chuyện ấy xảy ra gần năm nghìn triệu lần. Ta sẽ tìm ra các con số này ở @sec:stw-gas. Đường đi thì dài và ngoằn ngoèo, như một sợi chỉ nửa kilômét rối thành một búi.

::: figure fig:stw-fast-and-going-nowhere {fig=t2-01-fast-and-going-nowhere width=1}
Đường đi của một phân tử hơi nước trong không khí, qua 400 lần bay, tức là trong khoảng một phần mười micro giây. Mô phỏng với một hạt giống cố định. Đường đi dài 50 µm, còn điểm cuối cách điểm đầu vài micrômét.
:::

Sau đúng một giây thì điểm cuối cách điểm đầu bao xa? Câu trả lời của mục này là: khoảng 7 mm theo hướng bạn đang quan tâm. Từ 592 m còn lại 7 mm (@fig:stw-fast-and-going-nowhere). Muốn hiểu vì sao, ta cần một đồng xu và một hành lang dài.

## Một đồng xu, một bước {#sec:stw-one-coin}

Một người đứng trong hành lang. Trước mỗi bước, người ấy tung một đồng xu. Mặt ngửa thì bước một bước sang phải, mặt sấp thì bước một bước sang trái. Bước nào cũng dài như nhau. Đồng xu không nhớ gì, và người đi không có đích.

::: definition def:stw-random-walk (Chuyến đi ngẫu nhiên) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Chuyến đi ngẫu nhiên** là một dãy bước, trong đó hướng của mỗi bước lại do may rủi quyết định từ đầu. Ở loại đơn giản nhất, bước nào cũng dài $\ell$, và hai hướng trái, phải có cơ hội như nhau.
:::

::: figure fig:stw-coin-walk {fig=t2-01-coin-walk width=1 interactive=stw-coin-walk}
Mười người đi với mười đồng xu, mỗi người 20 bước, vẽ cạnh nhau. Thời gian chạy từ dưới lên. Mô phỏng với một hạt giống cố định. Trên màn hình, một thanh trượt thêm từng bước một.
:::

Hãy nhìn mười chuyến đi ở @fig:stw-coin-walk. Bạn có nói được một người sẽ ở đâu sau 20 bước không? Không ai nói được. Có người dừng ở bên trái, có người ở bên phải, một hai người ở gần chỗ xuất phát. Nhưng nói về cả mười người thì có được không? Được, và nói được hai điều. Chỗ giữa của đám đông vẫn ở nguyên, vì trái và phải ngang nhau. Và đám đông rộng dần ra.

Bước một bước sang phải không làm cho bước sau dễ rơi vào bên trái hơn. Đồng xu không biết là nó đang nợ bạn một mặt sấp. Nhiều người chờ đợi một sự bù trừ như vậy. Với đồng xu thì điều đó sai, và với phân tử cũng sai.

## Đám đông rộng dần ra {#sec:stw-crowd}

Rộng đến đâu? Hãy lấy một đám đông gồm rất nhiều người. Tất cả xuất phát ở cùng một chỗ, và mỗi người có đồng xu riêng. Sau 4 bước, đám đông trông như một đống nhỏ. Sau 16 bước, đống ấy rộng hơn, và sau 64 bước thì rộng hơn nữa.

::: figure fig:stw-crowd-after-steps {fig=t2-01-crowd-after-steps width=1}
Những người đi ở đâu sau 4, 16 và 64 bước. Đếm từ mọi khả năng của các đồng xu, không phải mô phỏng. Số bước gấp bốn thì đống rộng gấp đôi, và thấp đi một nửa.
:::

Trong @fig:stw-crowd-after-steps có một quy tắc. Từ 4 lên 16 bước, số bước gấp bốn, và bề rộng gấp đôi. Từ 16 lên 64 cũng thế. Vậy bề rộng không tăng theo số bước. Nó tăng theo căn bậc hai của số bước.

Ta cần một con số cho bề rộng. Lấy trung bình của các vị trí thì không dùng được, vì nó luôn bằng không. Vậy hãy lấy *bình phương* của mỗi vị trí, vì bình phương không bao giờ âm, rồi lấy trung bình của tất cả các bình phương. Căn của số ấy là *khoảng cách điển hình* từ người đi đến chỗ xuất phát. Ở Tập F3 bạn đã gặp nó với tên độ lệch chuẩn.

## Vì sao lại là căn bậc hai? {#sec:stw-squares}

::: theorem thm:stw-square-root (Căn của số bước) {lean="none: bài chứng minh điều này bằng cách cộng các bình phương; phát biểu hình thức sẽ có trong tệp Lean của tập"}
Những người đi bước $N$ bước, mỗi bước dài $\ell$, và ở mỗi bước, trái với phải có cơ hội như nhau. Khi ấy trung bình của các vị trí bằng không, còn trung bình của các bình phương là
$$ \langle x^2\rangle = N\ell^2 . $$ {#eq:stw-mean-square}
Vậy khoảng cách điển hình đến chỗ xuất phát là $\sqrt{\langle x^2\rangle} = \sqrt N\,\ell$.
:::

Muốn chứng minh, bạn chỉ cần một hình có các ô vuông. Giả sử một người đang ở vị trí $x$ và bước thêm một bước. Nếu là mặt ngửa, bình phương mới là $(x+\ell)^2 = x^2 + 2x\ell + \ell^2$. Nếu là mặt sấp, nó là $(x-\ell)^2 = x^2 - 2x\ell + \ell^2$. Hai trường hợp có cơ hội như nhau, nên ta lấy trung bình:
$$ \tfrac12(x+\ell)^2 + \tfrac12(x-\ell)^2 = x^2 + \ell^2 . $$

Số hạng $2x\ell$ có mặt một lần với dấu cộng, một lần với dấu trừ, nên nó mất đi (@fig:stw-squares-add-up). Vậy mỗi bước cộng thêm $\ell^2$ vào trung bình của các bình phương. Người ấy đang đứng ở đâu, hay đã đến đó bằng cách nào, đều không quan trọng. Sau $N$ bước kể từ số không, ta có $N\ell^2$. Thế là xong.

::: figure fig:stw-squares-add-up {fig=t2-01-squares-add-up width=1}
Một bước sang phải làm hình vuông lớn thêm hai dải và một góc. Một bước sang trái lấy đi hai dải và thêm vào một góc. Tính trung bình thì chỉ còn lại cái góc.
:::

Hai dải ấy là phần mà một người đi có đích sẽ gom được. Nếu bước nào cũng sang phải, vị trí sẽ là $N\ell$, và các dải cộng hết vào nhau. Không có đích thì chúng triệt tiêu, chỉ còn những cái góc nhỏ. Vì thế một phân tử rất nhanh mà chẳng đi đến đâu.

::: figure fig:stw-width-against-root {fig=t2-01-width-against-root width=1}
Khoảng cách điển hình của một đám đông mô phỏng gồm 400 người, vẽ theo căn bậc hai của số bước. Đường thẳng là định lí.
:::

::: example ex:stw-ten-thousand-steps (Mười nghìn bước)
*Câu hỏi.* Một người bước $N = \qty{10000}{}$ bước. Người ấy đi được bao xa?
$$ \sqrt N = \sqrt{\qty{10000}{}} = \qty{100}{}. $$
Khoảng cách điển hình là 100 bước. Khoảng 68 % số người ở cách chỗ xuất phát không quá 100 bước, và khoảng 95 % ở cách không quá 200 bước. Còn những người đi có đích thì đã ở xa 10 000 bước.

*Nhìn lại.* Muốn đi xa gấp đôi, đám đông không cần số bước gấp đôi mà cần gấp bốn. Muốn xa gấp mười thì cần số bước gấp một trăm.
:::

@fig:stw-crowd-after-steps còn giấu một điều nữa. Các đống có hình quả chuông. Đó không phải là tình cờ: nhiều chuyện ngẫu nhiên nhỏ cộng lại thì cho một quả chuông (@sec:sca-not-a-bell cho biết khi nào thì không phải thế). Với chuyến đi này, bạn có thể tự đếm cho bốn bước ở @exr:stw-four-steps-and-the-bell.

::: figure fig:stw-check-which-crowd {fig=t2-01-check-which-crowd width=1}
Dùng cho phần tự kiểm tra. Ba đám đông xuất phát từ số không. Bước của tất cả đều dài như nhau.
:::

::: check chk:a-walk-with-no-aim
1. Ba đám đông ở @fig:stw-check-which-crowd đã bước 25, 100 và 400 bước. Đám nào là đám nào? Khoảng cách điển hình của mỗi đám là bao nhiêu?
2. Một người đang ở bên phải chỗ xuất phát 30 bước. Bước sau của người ấy có dễ sang trái hơn không?
3. Một đám đông bước 900 bước, mỗi bước 1 mm. Một đám khác bước 100 bước, mỗi bước 3 mm. Đám nào rộng hơn?
:::
