---
title: Ít hạt lớn hay nhiều hạt nhỏ
source: content/A1-quantitative-analysis/09-precipitates-and-gravimetry/02-few-large-or-many-small.md
source_hash: 5862d4e3
translator: agent:vi-2026-12
reviewed_by: ""
---

Một gam chất rắn màu trắng có thể là một nhúm tinh thể nhỏ lấp lánh. Nó cũng có thể là một thứ như sữa, cả tuần không chịu lắng và chạy xuyên qua giấy lọc như thể không có giấy. Cả hai có cùng công thức và cùng khối lượng. Điều gì quyết định bạn nhận được thứ nào?

## Một tinh thể cần một khởi đầu {#sec:grv-seeds}

Ở F2 bạn đã gặp một dung dịch giữ quá nhiều rồi chờ (@sec:cry-wait). Vì sao nó chờ? Vì một ion thì không làm nên tinh thể. Vài ion phải gặp nhau ở cùng một chỗ vào cùng một lúc rồi giữ lấy nhau, cho đến khi cái nhúm nhỏ ấy đủ lớn. Phần lớn những nhúm này lại rã ra. Nhúm nào đủ lớn thì gọi là [mầm tinh thể]{.idx}, và việc những mầm như thế ra đời gọi là [sự tạo mầm]{.idx}.

Khi đã có mầm thì mọi việc dễ hơn. Một ion đi tới không cần ai đi cùng. Nó tìm được một chỗ trên bề mặt và ở lại. Mầm lớn lên.

Vậy mỗi ion phải rời dung dịch có hai ngả: góp phần mở đầu một tinh thể mới, hoặc nhập vào một tinh thể đã có (@fig:grv-seeds). Nếu phần lớn chúng nhập vào, bạn có ít tinh thể lớn. Nếu phần lớn chúng mở đầu cái mới, bạn có một đám đông tinh thể nhỏ.

::: figure fig:grv-seeds {fig=a1-09-seeds-or-growth interactive=slow-or-fast width=1}
Cùng 72 cặp ion. (a) Trong một dung dịch đông đúc, nhiều mầm khởi đầu cùng lúc, và không mầm nào tìm đủ ion để lớn. (b) Trong một dung dịch chỉ hơi quá đầy, hai mầm khởi đầu, và chúng nhận được tất cả. Trong bản web, bạn có thể chọn cho hai dung dịch gặp nhau nhanh hay chậm. Số tinh thể được chọn cho hình vẽ.
:::

Chỗ khác nhau nằm ở mức đông đúc. Chúng ta cần một con số cho nó.

::: definition def:grv-supersaturation-ratio (Tỉ số quá bão hoà) {lean="none: một định nghĩa, không có gì để chứng minh"}
Gọi $Q$ là nồng độ của chất rắn đã tan vào lúc trộn, trước khi có gì rơi xuống. Gọi $S$ là độ tan của nó. **Tỉ số quá bão hoà** là
$$ \mathrm{RSS} = \frac{Q - S}{S} . $$ {#eq:grv-rss}
Nó nói phần thừa gấp bao nhiêu lần độ tan. Nhiều cuốn sách tiếng Anh gọi nó là *relative supersaturation*, và ba chữ cái RSS là từ cái tên ấy.
:::

P2 có một người họ hàng của con số này, là tỉ số bão hoà $\Omega$ của @eq:sto-omega. Con số ấy so hai *tích* và cho bạn biết một chất rắn có thể rơi xuống không. Con số ở đây so hai *nồng độ* và cho bạn biết nó rơi xuống như thế nào.

::: example ex:grv-crowded (Trong cốc đông đến mức nào?)
Vào lúc trộn, một dung dịch có 0,0100 mol/L ion barium và cũng chừng ấy ion sulfate. Độ tan của barium sulfate trong nước là $1{,}05 \times 10^{-5}$ mol/L. Tỉ số lớn bao nhiêu? Nếu mọi dung dịch loãng hơn mười lần thì sao?

$$ \mathrm{RSS} = \frac{\qty{0.0100}{} - \qty{0.0000105}{}}{\qty{0.0000105}{}} \approx 950 $$
Trong các dung dịch loãng, $Q = 0{,}00100$ mol/L, và tỉ số vào khoảng 94.

*Nhìn lại.* Trong mỗi lít có ít hơn mười lần, và đám đông nhỏ hơn mười lần. Khối lượng chất rắn vẫn như cũ, nếu nhà hoá học lấy lượng dung dịch nhiều gấp mười.
:::

## Hai tốc độ chạy đua {#sec:grv-race}

Dung dịch càng đầy thì cả hai ngả càng nhanh. Nhưng chúng không nhanh lên theo cùng một kiểu. Sự lớn lên tăng gần như cùng nhịp với tỉ số. Còn việc sinh ra mầm thì rất lâu vẫn gần bằng không, rồi vọt lên (@fig:grv-two-roads).

::: figure fig:grv-two-roads {fig=a1-09-rate-of-two-roads width=1}
Việc sinh ra mầm và việc tinh thể lớn lên phụ thuộc vào tỉ số quá bão hoà ra sao. Hình dạng của hai đường là của một mô hình đơn giản, và trên các trục không ghi số vì mỗi chất rắn có những con số khác.
:::

Phải chờ bao lâu thì người ta đã đo từ lâu rồi. Barium sulfate với tỉ số bằng 5 cần gần một tháng mới có người nhìn thấy nó [@harveyac21grav, Section 8.2]. Trong một dung dịch đông đúc, nó không cần khoảng thời gian nào mà bạn nhận ra được.

Vậy bây giờ công việc đã có hình dạng. Hãy ở lại phía bên trái của hình, nơi mầm hiếm khi ra đời mà những tinh thể đã có vẫn lớn lên.

## Loãng, ấm, chậm, có khuấy {#sec:grv-slow}

@eq:grv-rss chỉ có hai chữ cái, nên cũng chỉ có hai cách làm cho nó nhỏ.

*Giữ cho $Q$ nhỏ.* Các dung dịch loãng. Dung dịch thứ hai đi vào chậm, từng giọt một, để chất rắn nhận hết những gì đã đến trước khi giọt tiếp theo rơi. Và người ta khuấy chất lỏng, vì ở chỗ giọt rơi vào, dung dịch đông đúc trong chốc lát.

*Giữ cho $S$ lớn.* Phần lớn chất rắn tan tốt hơn trong nước ấm. Barium sulfate còn tan tốt hơn trong acid, vì ở đó một phần sulfate nhận một proton.

Nhưng khoan. Nếu chất rắn tan tốt hơn thì bạn không mất một ít hay sao? Lúc đầu $S$ lớn thì có lợi, và lúc cuối thì có hại. Vì vậy lúc cuối nhà hoá học bỏ nó đi: cốc nguội lại trước khi lọc, và có một lượng dư nhỏ của bạn cặp. Khi ấy ion chung làm phần mất đi giảm xuống (@sec:sto-common).

::: figure fig:grv-slow-or-fast {fig=a1-09-slow-or-fast width=1}
Cùng một lượng dung dịch thứ hai, cho vào trong một lần rót, trong vài phần, và trong những giọt chậm. Các tinh thể được vẽ phẳng và theo cùng một tỉ lệ. Trong mỗi hình chúng phủ cùng một diện tích giấy, và điều này thay cho cùng một khối lượng.
:::

Bây giờ hãy trở lại dự đoán của bạn. Khối lượng chất rắn như nhau ở cả hai nhà hoá học. Sau khi trộn nhanh, nó bị cắt thành vô số hạt nhỏ, và những hạt nhỏ nhất còn nhỏ hơn các lỗ của giấy lọc (@fig:grv-slow-or-fast). Vậy sau khi trộn *nhanh* thì có nhiều chất rắn chạy xuyên qua hơn.

Mẹo hay nhất tránh hẳn cái giọt. Người ta không rót bạn cặp vào, mà *làm ra* nó ngay trong dung dịch, chậm rãi và ở mọi chỗ cùng một lúc (@fig:grv-from-inside). Urea làm được việc này. Trong nước lạnh nó không làm gì. Trong nước nóng nó từ từ vỡ ra và cho một base, và acid trong cả cốc yếu dần đi, đều khắp, trong suốt một giờ. Một chất rắn không thành hình được trong acid khi ấy rơi xuống chậm đến mức chỉ ít mầm ra đời [@harveyac21grav, Section 8.2]. Đó là [kết tủa đồng thể]{.idx}.

::: figure fig:grv-from-inside {fig=a1-09-reagent-from-inside width=1}
Trái: một giọt từ bên ngoài tạo ra một chỗ đông đúc ở nơi nó rơi. Phải: một chất phản ứng sinh ra trong cả cốc cùng một lúc thì không tạo ra chỗ đông đúc nào.
:::

Nó tốn thời gian, và đôi khi chất rắn mọc thành một lớp màng trên thành cốc. Không có cách chữa nào miễn phí.

## Để yên qua đêm {#sec:grv-overnight}

Rốt cuộc bạn vẫn có một cốc đầy tinh thể nhỏ. Mọi thứ hỏng rồi chăng? Chưa đâu. Hãy để các tinh thể nằm vài giờ trong dung dịch ấm của chúng, và chúng làm một việc lạ. Những tinh thể nhỏ biến mất, còn những tinh thể lớn thì lớn thêm (@fig:grv-ageing).

::: figure fig:grv-ageing {fig=a1-09-ageing width=1}
Cùng một chỗ trong cốc vào buổi tối và vào sáng hôm sau. Các tinh thể nhỏ đã đưa ion của chúng cho các tinh thể lớn. Trong cả hai hình, chất rắn phủ cùng một diện tích, vì khối lượng của nó như nhau.
:::

Một ion ở góc hay ở cạnh có ít láng giềng giữ nó hơn, mà một tinh thể nhỏ thì gần như chỉ toàn góc và cạnh. Vì vậy nó mất ion dễ hơn một tinh thể lớn. Thứ nó mất được dung dịch mang đến một chỗ giữ chặt hơn. Các nhà hoá học gọi đó là [làm muồi kết tủa]{.idx}, hay để cho kết tủa già đi. Việc này còn có món quà thứ hai: một tinh thể bị dỡ ra rồi dựng lại thì buông ra phần lớn những gì không thuộc về nó.

## Giấy lọc thấy gì {#sec:grv-filter}

Giấy lọc dùng cho phân tích được bán theo cỡ hạt mà nó giữ lại. Giấy nhanh giữ các hạt trên 20 đến 25 phần nghìn milimét, giấy vừa giữ các hạt trên 8, và giấy chậm giữ các hạt trên 2 đến 3 [@harveyac21grav, Section 8.2]. Một phần nghìn milimét là một micrômét, µm. Giấy nhanh xong việc trong vài phút. Giấy chậm có thể mất nửa buổi chiều.

::: figure fig:grv-filter-size {fig=a1-09-filter-and-size width=1}
Lỗ của ba loại giấy và hạt của ba chất rắn, tất cả theo cùng một tỉ lệ. Cỡ hạt là những cỡ thường gặp, được chọn cho hình vẽ.
:::

@fig:grv-filter-size nói vì sao bấy nhiêu công sức lại đáng. Nếu hạt lớn thì giấy nhanh là đủ. Nếu hạt nhỏ thì giấy chậm có thể giúp. Nếu hạt còn nhỏ hơn nữa thì không giấy nào giúp được, và cách chữa duy nhất là quay lại và trộn các dung dịch theo một cách tốt hơn.

Còn một điều nữa về giấy. Giấy dùng cho phân tích được làm sao cho nó cháy hết và hầu như không để lại gì, ít hơn 0,01 phần trăm khối lượng của nó. Vì vậy nhà hoá học không phải cạo chất rắn ra. Giấy và chất rắn cùng đi vào một chén nung, và chỉ chất rắn đi ra. Với silver chloride thì cách này không tốt. Carbon nóng của giấy biến một phần của nó thành kim loại bạc, nên nó được dùng một cái chén có tấm lọc ở đáy (@sec:grv-counter).

::: check chk:grv-which-mixing
@fig:grv-check-mixing mô tả bốn cách mà một phòng thí nghiệm đã làm ra cùng một chất rắn.

1. Hãy xếp bốn cách theo thứ tự, từ hạt nhỏ nhất đến hạt lớn nhất.
2. Ở cách nào tỉ số quá bão hoà lớn nhất vào giây phút đầu tiên?
3. Một người bạn nói: "Độ tan lớn thì lúc nào cũng xấu, vì chúng ta mất một ít." Vào lúc nào anh ấy đúng, và vào lúc nào anh ấy sai?
:::

::: figure fig:grv-check-mixing {fig=a1-09-check-which-mixing width=1}
Dùng cho phần kiểm tra. Bốn con đường đến cùng một chất rắn, theo cách một phòng thí nghiệm ghi lại.
:::
