---
title: Enzyme dùng điều đó để làm gì
source: content/O3-physical-organic-chemistry/12-catalysis-by-acids-bases-and-neighbours/05-what-an-enzyme-does-with-it.md
source_hash: a64ad08e
translator: agent:vi-2026-12
reviewed_by: ""
---

Một enzyme có những acid và base trên mạch của nó. Chúng chẳng phải là acid và base tốt hơn những chất trong dung dịch đệm của bạn. Glutamic acid là họ hàng của giấm. Vậy vì sao enzyme nhanh hơn dung dịch đệm nhiều đến thế?

Một phần câu trả lời hoàn toàn không cần đến hoá học mới. Đó là sợi dây.

## Hoá đơn cho việc gặp nhau {#sec:nbr-bill}

Phải trả gì khi hai phân tử tự do trở thành một cặp trên ngọn đèo? Về năng lượng, có lẽ chẳng phải trả gì. Về *tự do* thì phải trả nhiều.

::: figure fig:nbr-freedom {fig=o3-12-freedom-lost-before width=1}
Bên trái, hai phân tử tự do: mỗi phân tử đi được theo ba hướng và quay được theo ba kiểu. Bên phải, một cặp: nó đi và quay như một vật. Sáu trong mười hai cách chuyển động tự do đã mất. Thứ còn lại của chúng là những rung lắc nhỏ của mảnh này so với mảnh kia.
:::

Một phân tử tự do đi khắp nơi trong bình và quay tuỳ ý. Trong một cặp thì nó không làm thế được (@fig:nbr-freedom). Ít cách tồn tại hơn nghĩa là ít entropy hơn, và bạn biết rằng mất entropy làm hằng số tốc độ nhỏ đi (@def:pas-entropy-of-activation). Năm 1971, M. I. Page và W. P. Jencks tính ra là bao nhiêu. Chúng tôi đã đọc phần tóm tắt của bài báo của họ [@page1971]. Khi hai phân tử thành một, với trạng thái chuẩn 1 mol/L, việc đi và quay tốn khoảng 45 đơn vị cũ của entropy. Một đơn vị cũ là 1 calo trên mol và kelvin. Một phần được trả lại, vì cặp ấy rung lắc theo những kiểu mới.

Bây giờ hãy buộc hai chất tham gia vào nhau từ trước, và buộc cho thật tốt. Khi đó hoá đơn này đã được trả trước khi phản ứng bắt đầu. Có người đã trả nó khi làm ra phân tử.

::: example ex:nbr-entropy (Từ entropy đến nồng độ mol)
*Cả hoá đơn.* 45 đơn vị cũ là $45 \times 4{,}184 = 188$ J/(mol K). Trong hằng số tốc độ, đó là một thừa số
$$ e^{188/\qty{8.314}{}} = e^{\qty{22.6}{}} \approx 7 \times 10^{9}. $$

*Hoá đơn thường gặp.* Page và Jencks tính cả những rung lắc và nói rằng một tốc độ có thể được lợi khoảng $10^8$ mol/L. Hãy tính ngược lại: $8{,}314 \times \ln 10^8 = 153$ J/(mol K), tức là 37 đơn vị cũ. Vậy khoảng 8 trong 45 đơn vị được trả lại trên ngọn đèo.

*Tính bằng năng lượng.* Ở 25 °C, một thừa số $10^8$ là $8{,}314 \times 298 \times \ln 10^8 = 45{,}6$ kJ/mol của hàng rào. Không có liên kết nào phải mạnh lên hay yếu đi vì nó.
:::

::: figure fig:nbr-entropy-paid {fig=o3-12-entropy-paid-in-advance width=1}
Hoá đơn ở 25 °C, với trạng thái chuẩn 1 mol/L. Bên trái là một cặp tự do với hàng rào mô hình 100 kJ/mol. Bên phải là chính giai đoạn ấy trong một cặp được giữ sẵn, nếu được trọn $10^8$ mol/L: 54 kJ/mol. Chỗ chênh chỉ là entropy.
:::

Vì sao phải nói "với trạng thái chuẩn 1 mol/L"? Vì con số thay đổi theo nó. Một cặp tự do trong dung dịch loãng có nhiều tự do để mất hơn một cặp trong dung dịch đặc (@sec:pas-standard-state). Nồng độ mol hiệu dụng có đơn vị mol/L cũng vì lí do ấy.

Vậy $10^8$ mol/L là khoảng tốt nhất mà chỉ riêng trật tự làm được. Nhiều nhóm lân cận thật còn ở dưới mức này rất xa. Chúng được buộc, nhưng buộc lỏng, như cặp DNA với 25 mol/L của nó. Và nếu có người đo được *nhiều hơn* $10^8$, thì trật tự không thể là cả câu chuyện. Khi ấy hãy tìm một thứ khác, chẳng hạn một sức căng ở điểm đầu mà trên ngọn đèo thì mất đi.

## Một cái túi {#sec:nbr-pocket}

Bây giờ hãy nhìn vào một enzyme.

::: figure fig:nbr-pocket {fig=o3-12-pocket-of-an-enzyme width=1}
Lysozyme từ lòng trắng trứng gà, với cái túi để trống. Bên trái, mạch được vẽ thành một đường đi qua 129 nguyên tử carbon α. Bên phải, phóng to hơn, hai mạch bên ở hai thành túi. Hai nguyên tử oxygen gần nhau nhất của chúng cách nhau 5,5 Å. Dữ liệu: mục 193L của Protein Data Bank [@pdb193l].
:::

Lysozyme cắt các mạch đường trong thành tế bào của vi khuẩn. Hai mạch bên trong túi làm việc này, glutamic acid 35 và aspartic acid 52 (@fig:nbr-pocket). Ở pH mà enzyme làm việc tốt nhất, một nhóm còn proton và nhóm kia đã mất [@wikipedialysozyme2026]. Hãy nghĩ xem điều đó lạ đến đâu. Cả hai là những acid mạnh gần như nhau. Trong một dung dịch đệm, bạn chỉ có acid *và* base cạnh nhau dưới dạng một hỗn hợp tình cờ. Ở đây chúng đứng cách nhau 5,5 Å, với phân tử đường ở giữa, một bên sẵn sàng cho và một bên sẵn sàng nhận. Đó là xúc tác acid tổng quát, và nó không cần 0,1 mol/L dung dịch đệm. Nó cần một phân tử, ở đúng chỗ.

Mục trong ngân hàng dữ liệu không cho thấy các proton. Tia X hầu như không thấy chúng. Việc nhóm này có proton còn nhóm kia không là do các thí nghiệm khác cho biết.

## Cắt enzyme làm hai {#sec:nbr-pieces}

Đây có phải chỉ là một câu chuyện hay không? Bạn có thể thử. Hãy cắt bỏ một mảnh của enzyme hoặc một mảnh của chất tham gia, để sợi dây không còn. Enzyme trở nên chậm. Rồi thêm mảnh bị thiếu vào dung dịch, dưới dạng một phân tử nhỏ tự do. Enzyme có làm việc trở lại không?

Có, và với hơn một enzyme. Từ hai hằng số tốc độ bạn có một nồng độ mol hiệu dụng: cần bao nhiêu mảnh tự do để tốt bằng mảnh được buộc? J. P. Richard đã thu thập những con số như thế. Chúng đi từ 4 mol/L đến $10^9$ mol/L [@richard2026]. Ông cho rằng khoảng 25 kJ/mol của chỗ chênh là do entropy, tức là một thừa số khoảng mười nghìn. Phần còn lại khác nhau từ enzyme này sang enzyme khác, vì một mảnh tự do cũng có thể ngồi không khéo hoặc không lọt vào.

Vậy "trật tự" là một phần lớn của câu trả lời, nhưng không phải là tất cả. Hãy nói cẩn thận: entropy cho một *giới hạn*, và nó nói bao nhiêu phần không cần lí do khác. Nếu một enzyme nhanh gấp $10^{12}$ lần dung dịch đệm, trật tự giỏi lắm lo được $10^8$. Với $10^4$ còn lại, bạn phải tìm một thứ khác. Đó là công việc của tập về enzyme.

William Jencks và những người khác tranh luận nhiều năm về việc hai nhóm phải chĩa vào nhau chính xác đến đâu. Một phía nói rằng vài độ quyết định tất cả. Nhan đề của một bài báo năm 1974 đặt cụm từ ấy trong dấu ngoặc kép: "'Orbital steering', entropy, and rate accelerations", nghĩa là "'Sự lái orbital', entropy và sự tăng tốc độ" [@jencks1974].

## Trước khi bạn đi tiếp {#sec:nbr-check-five}

::: figure fig:nbr-check-order {fig=o3-12-check-what-order-can-do width=1}
Bốn phân tử mô hình có một nhóm lân cận, và nồng độ mol hiệu dụng của chúng. Dải màu cho thấy trật tự giỏi lắm làm được đến đâu.
:::

::: check chk:nbr-order
1. Với những phân tử nào trong bốn phân tử của @fig:nbr-check-order, trật tự có thể giải thích tất cả? Với những phân tử nào thì không?
2. Một enzyme được lợi một thừa số $10^{11}$ so với các chất tham gia tự do ở 1 mol/L. Ít nhất bao nhiêu phần trong đó phải có một lí do khác?
3. Vì sao hoá đơn entropy của hai chất tham gia lớn hơn của một phân tử chỉ cần uốn mình?
:::
