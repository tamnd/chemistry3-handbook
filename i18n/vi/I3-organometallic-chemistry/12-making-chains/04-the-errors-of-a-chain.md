---
title: Các lỗi của một mạch
source: content/I3-organometallic-chemistry/12-making-chains/04-the-errors-of-a-chain.md
source_hash: 993d83b1
translator: agent:vi-2026-12
reviewed_by: ""
---

Một mạch hoàn hảo không nói gì về kẻ đã làm ra nó. Dù các vòng lựa chọn hay đơn vị cuối lựa chọn, mọi nhóm đều hướng lên. Chỉ ở chỗ có điều gì đó sai đi, hai câu chuyện mới chia tay nhau. Vậy ta làm như một thám tử, và đi tìm các lỗi.

## Hai câu chuyện của một lỗi {#sec:zng-two-stories}

::: figure fig:zng-two-stories {fig=i3-12-one-error-two-stories width=1}
Câu trả lời cho phần dự đoán ở trang đầu. Đơn vị thứ tư đi vào bằng mặt sai. Bên trên, các vòng quyết định, và đơn vị thứ năm quay về phía cũ. Bên dưới, đơn vị cuối quyết định, và mọi đơn vị theo sau ở lại phía mới.
:::

Hãy lấy hai hình vẽ của bạn ra. Khi *các vòng* quyết định, kim loại không biết rằng có điều gì đã sai. Propene tiếp theo vẫn gặp những cái vòng như mọi khi và đi vào bằng mặt đúng. Chỉ một nhóm đứng sai phía, và trong các chữ có hai chữ *r* cạnh nhau: *mmrrmm*.

Khi *đơn vị cuối* quyết định, đơn vị sai bây giờ là đơn vị cuối. Đơn vị tiếp theo đi theo nó. Từ đó trở đi, mọi nhóm đứng ở phía mới, và trong các chữ chỉ có một chữ *r*: *mmrmm*.

Natta đã thấy sự khác nhau này từ năm 1963. Ông nói rằng một sự ngẫu nhiên chịu ảnh hưởng của đầu mạch thì truyền tiếp sang mọi đơn vị về sau, còn một cánh cổng tự nó không trùng với ảnh trong gương của mình thì giữ nguyên lựa chọn [@nattalecture1963].

::: figure fig:zng-grow {fig=i3-12-grow-a-chain-with-errors width=1 interactive=grow-a-chain-with-errors}
Hai mạch lớn lên với cùng những lỗi. Các đơn vị được đánh dấu đã đi vào bằng mặt sai, theo một danh sách số ngẫu nhiên cố định. Hãy đi từng đơn vị một và đếm các chữ.
:::

## Năm cửa sổ {#sec:zng-five-windows}

Một phổ không cho thấy một mạch từ đầu này đến đầu kia. Nó cho thấy những cửa sổ. Nguyên tử carbon của một nhóm methyl "nhìn thấy" hai đơn vị ở bên trái và hai đơn vị ở bên phải, nên nó cảm được *năm* đơn vị, tức là bốn chữ. Một cửa sổ như thế gọi là khúc năm. M1 chỉ dùng một trong số đó, *mmmm* (@eq:tac-pentad).

*Hãy làm việc này với một cây bút chì.* Viết *mmmmrrmmmm*, tức là mạch có một đơn vị sai khi tâm xúc tác điều khiển. Đặt lên đó một cửa sổ rộng bốn chữ và đẩy nó đi, mỗi lần một chỗ. Những cửa sổ nào có chữ *r* ở trong?

::: figure fig:zng-windows {fig=i3-12-derive-two-two-one width=1}
Một đơn vị sai nhìn qua một cửa sổ rộng năm đơn vị. Bên trên, khi tâm xúc tác điều khiển: năm cửa sổ thấy nó, hai là *mmmr*, hai là *mmrr*, một là *mrrm*. Bên dưới, khi đầu mạch điều khiển: bốn cửa sổ thấy chữ *r* lẻ loi, hai là *mmmr* và hai là *mmrm*.
:::

Bạn tìm được *mmmr*, *mmrr*, *mrrm*, *rrmm*, *rmmm*. Một cửa sổ không có chiều, nên *rmmm* cũng là *mmmr*. Cộng lại, ta được 2 : 2 : 1. Với mạch kia, *mmmmrmmmm*, đó là *mmmr*, *mmrm*, *mrmm*, *rmmm*, và *mmrr* không hề xuất hiện.

::: proposition prop:zng-errors-tell (Các lỗi cho biết ai đã chọn) {lean="none: suy ra trong bài bằng cách đếm các tích của xác suất"}
Giả sử mỗi đơn vị đi vào bằng mặt đúng với xác suất $p$.

*Điều khiển bởi tâm xúc tác:* $mmmr : mmrr : mrrm = 2 : 2 : 1$, với mọi $p$.

*Điều khiển bởi đầu mạch*, với $P$ là xác suất để một đơn vị đi theo đơn vị trước nó: $mmmr : mmrm = 1 : 1$ với mọi $P$, và *mmrr* nhỏ hơn theo thừa số $(1-P)/P$. Khi ít lỗi, $mmmr : mmrr : mmrm$ gần bằng $1 : 0 : 1$.
:::

::: derivation der:zng-two-two-one (Vì sao điều đó không phụ thuộc vào p) {lean="none: các tổng của các tích, làm trong bài"}
Khi tâm xúc tác điều khiển, mỗi đơn vị đúng (xác suất $p$) hoặc sai (xác suất $1-p$), và không đơn vị nào hỏi láng giềng của mình. Hãy nhìn năm đơn vị có một đơn vị sai.

- Đơn vị sai đứng ở đầu của khúc năm. Các chữ là *mmmr*. Có hai đầu, nên xác suất là $2p^4(1-p)$.
- Nó đứng ở vị trí thứ hai hoặc thứ tư: *mmrr*, lại là $2p^4(1-p)$.
- Nó đứng ở giữa: *mrrm*. Chỉ có một điểm giữa, $p^4(1-p)$.

Cũng những chữ ấy xuất hiện khi *bốn* đơn vị sai và một đơn vị đúng. Điều này thêm vào $2p(1-p)^4$, $2p(1-p)^4$ và $p(1-p)^4$. Trong mỗi tổng, các thừa số là 2, 2 và 1, dù $p$ bằng bao nhiêu.

Khi đầu mạch điều khiển, *các chữ* độc lập với nhau chứ không phải các đơn vị. Một chữ *m* có xác suất $P$, một chữ *r* có $1-P$. Khi đó *mmmr* và *mmrm* đều đọc được theo hai chiều, và mỗi khúc có $2P^3(1-P)$. Với *mmrr* có hai chữ *r*, nên nó có $2P^2(1-P)^2$.
:::

::: example ex:zng-one-error-in-twenty (Hai mươi đơn vị có một lỗi, do các vòng)
*Đã cho.* Tâm xúc tác điều khiển, $p = 0{,}95$.

*Không có lỗi:* $mmmm = 0{,}95^5 + 0{,}05^5 = 0{,}774$.

*Một lỗi:* $0{,}95^4 \times 0{,}05 = 0{,}0407$. Vậy *mrrm* có 0,041, còn *mmmr* và *mmrr* mỗi khúc có 0,081.

*Đọc kết quả.* Năm đơn vị của một cửa sổ cùng đúng trong 77 trên 100 trường hợp, dù 95 trên 100 đơn vị là đúng. Một cửa sổ không tha thứ điều gì.
:::

::: example ex:zng-the-other-story (Mười lần có một lần đổi phía, do đầu mạch)
*Đã cho.* Đầu mạch điều khiển, $P = 0{,}90$.

*Không có r:* $0{,}90^4 = 0{,}656$. *Một r:* $2 \times 0{,}90^3 \times 0{,}10 = 0{,}146$ cho *mmmr*, và *mmrm* cũng thế. *Hai r:* $mmrr = 2 \times 0{,}90^2 \times 0{,}10^2 = 0{,}016$ và *mrrm* $= 0{,}008$.

*Đọc kết quả.* Một chất xúc tác do tâm điều khiển với $p = 0{,}92$ có *mmmm* gần bằng thế, 0,659. Xét như chất dẻo, hai chất trông đều đặn như nhau, và chỉ các lỗi mới phân biệt được chúng.
:::

::: figure fig:zng-bars {fig=i3-12-pentads-as-bars width=1}
Hai mạch có cùng phần *mmmm*, kết quả tính. Bên trái, các vòng đã chọn, $p = 0{,}92$. Bên phải, đầu mạch đã chọn, $P = 0{,}90$. Chín phần của mỗi mạch nằm trong thư mục dữ liệu của chương này.
:::

## Các cửa sổ đứng ở đâu trong một phổ {#sec:zng-read-spectrum}

::: figure fig:zng-lines {fig=i3-12-lines-of-a-carbon-spectrum width=1}
Vùng của các nhóm methyl trong một phổ carbon-13. Vị trí các vạch là số đo [@boggioni2017], còn độ cao của chúng được tính cho hai mạch của @fig:zng-bars. Vạch của *mmrm* nằm trùng lên vạch của *rmrr*.
:::

Mỗi cửa sổ có chỗ riêng trong phổ carbon-13. Với *mmmm*, đó là 19,6 ppm, với *rrrr* là chừng 18,1 [@boggioni2017]. Khi phổ được đo đủ kiên nhẫn, các diện tích đếm số nguyên tử carbon (@law:shi-area-counts). Vậy diện tích các vạch chính là phần của các cửa sổ. Tất cả những điều này nằm gọn trong chưa đến 2 ppm.

Khi đó phép thử cần hai phép chia. Hãy chia *mmmr* và *mmrr* cho *mrrm*. Có được 2 và 2 không?

*Bây giờ với những con số thật.* Một bài báo năm 2026 cho các khúc năm của tám mẫu từ những chất xúc tác loại rắn [@li2026pentads]. Trong một mẫu, *mmmr*, *mmrr* và *mrrm* có 2,13, 2,07 và 1,05 phần trăm. Đó là 2,03 : 1,97 : 1, gần 2 : 2 : 1 đến mức không thể mong hơn. Ở đó không có vòng nào, nhưng cánh cổng ở cạnh tinh thể làm đúng việc ấy: nó quyết định bằng hình dạng của chính nó.

Nhưng hãy cẩn thận. Từ *mrrm* = 0,0105, ta suy ra chừng 90 đơn vị thì có một lỗi, và khi đó *mmmm* phải là 94,6 phần trăm. Số đo là 90,2. Bốn phần trăm còn thiếu ở đâu? Ở những cửa sổ như *rmmr* và *rrrr*, mà một cánh cổng duy nhất với ít lỗi như thế hầu như không làm ra. Vậy bên cạnh những cánh cổng tốt, trên tinh thể còn có những cánh cổng kém hơn. Tỉ số ấy là một phép thử cần chứ không đủ.

Trong một mẫu khác của cùng bảng, đó là 8,0 : 3,4 : 1, và không câu chuyện nào trong hai câu chuyện khớp. Bạn sẽ gặp cả tám mẫu ở @lab:zng-read-the-errors.

::: figure fig:zng-check-choice {fig=i3-12-check-who-made-the-choice width=1}
Cho @chk:zng-choice. Phần của vài cửa sổ trong ba chất dẻo, tính bằng phần trăm, do chúng tôi đặt ra.
:::

::: check chk:zng-choice (Ai đã lựa chọn?)
Hãy nhìn ba chất dẻo trong @fig:zng-check-choice.

1. Trong chất nào kim loại đã chọn, và trong chất nào đầu mạch đã chọn?
2. Chất thứ ba có gì lạ? Hãy nêu một hỗn hợp có thể trông như thế.
3. Vì sao *mmmm* không giúp được bạn ở câu 1?
4. Hãy viết các chữ của một mạch trong đó kim loại lựa chọn và *hai* đơn vị liền nhau đi vào sai.
:::

## Một lựa chọn nhỏ đến đâu {#sec:zng-small-choice}

Mặt sai phải tốn thêm bao nhiêu để hai mươi đơn vị chỉ có một đơn vị sai? Hai mặt đi vào với hai tốc độ, và tỉ số của hai tốc độ là $p/(1-p)$. Nó đến từ hiệu độ cao của hai con đèo, $\Delta\Delta G^\ddagger$ (@sec:zng-quarters):

$$ \Delta\Delta G^\ddagger = RT \ln\frac{p}{1-p} . $$ {#eq:zng-choice}

::: example ex:zng-how-small-a-choice (Giá của một lỗi)
*Ở 25 °C*, $RT = 8{,}314 \times 298{,}15 = 2479$ J/mol.

*Hai mươi đơn vị có một lỗi:* $2{,}479 \times \ln(0{,}95/0{,}05) = 2{,}479 \times 2{,}944 = 7{,}3$ kJ/mol.

*Một trăm đơn vị có một lỗi:* $2{,}479 \times \ln 99 = 11{,}4$ kJ/mol.

*Chênh lệch:* thêm 4 kJ/mol thì mạch sạch lỗi hơn năm lần.
:::

::: figure fig:zng-energy {fig=i3-12-energy-of-a-choice width=1}
Phần các đơn vị đúng theo hiệu độ cao của hai con đèo, tính ở 25 °C và ở 70 °C bằng @eq:zng-choice.
:::

Mười một kilôjun trên mol chưa bằng năm lần $RT$. Một mạch có trật tự và một mạch không có trật tự chỉ cách nhau chừng ấy. Chỉ cần một nhóm methyl đứng gần quá một chút là đủ.

Có tính trước được một chênh lệch như thế không? Năm 2024, một nhóm đã làm điều đó cho chất xúc tác loại rắn với hai chất giúp ở bốn dạng. Với một dạng, họ được chênh lệch 3,2 kcal/mol, tức là 13,4 kJ/mol, và với một dạng khác chỉ được 1,1 kcal/mol. Vậy họ đoán trước 99,0 và 82,7 phần trăm đơn vị đúng. Trong thí nghiệm, chất dẻo thứ nhất có chỉ số isotactic 98,7 và chất thứ hai 91,2 [@feng2024]. Chỉ số ấy là một đại lượng khác với $p$, nên các con số không buộc phải bằng nhau. Nhưng thứ tự thì đúng: lựa chọn nhỏ hơn làm ra chất dẻo kém hơn.

*Còn khi ấm?* Trong @eq:zng-choice, nhiệt độ đứng ở phía trước. Nếu hiệu độ cao của hai con đèo không đổi thì khi ấm có nhiều đơn vị sai hơn. Ở 11,4 kJ/mol, đó là 1,0 phần trăm ở 25 °C và 1,8 phần trăm ở 70 °C.
