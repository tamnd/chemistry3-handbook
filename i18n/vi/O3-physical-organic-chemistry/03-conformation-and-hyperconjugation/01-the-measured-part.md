---
title: Phần đo được
source: content/O3-physical-organic-chemistry/03-conformation-and-hyperconjugation/01-the-measured-part.md
source_hash: a40df584
translator: agent:vi-2026-12
reviewed_by: ""
---

Trước khi hai người có thể cãi nhau về lí do của một con số, họ phải có con số ấy. Vậy chúng ta bắt đầu bằng phần mà không ai tranh cãi. Phần này đáng để bỏ thời gian, vì về sau ta sẽ muốn biết chính xác cuộc tranh cãi bắt đầu từ đâu.

::: figure fig:eth-three-views {fig=o3-03-three-views-ethane width=1}
Ethane trong ba góc nhìn: điều bạn sẽ nhìn thấy, một mô hình của phân tử trên đường vượt qua đỉnh, và đường cong năng lượng. Đường cong cao 12,5 kJ/mol.
:::

Ta gọi hai hình dạng ấy là *dạng xen kẽ* và *dạng che khuất*. Sách tiếng Anh viết *staggered* và *eclipsed*. Đường cong của @fig:eth-three-views chính là đường cong ở @sec:trn-ethane, và bạn đọc được nó theo hai cách. Nó cho biết các phân tử *ở* đâu, và nó cho biết chúng *đi* thường xuyên đến mức nào.

## Chúng ở đâu {#sec:eth-where}

Ba thung lũng và ba đỉnh đồi chia nhau cả vòng tròn. Nếu năng lượng không có tiếng nói nào thì mọi góc đều có khả năng như nhau. Nhưng một phân tử trên đỉnh cần nhiều hơn một phân tử trong thung lũng 12,5 kJ/mol, nên cứ mỗi phân tử ở đúng góc của thung lũng thì chỉ có

$$ \mathrm{e}^{-\qty{12.5}{}/\qty{2.48}{}} = \qty{0.0065}{} $$

phân tử ở đúng góc của đỉnh. Giữa hai góc ấy, phần này thay đổi dần dần.

::: figure fig:eth-shares {fig=o3-03-ethane-shares-by-angle width=1}
Một nghìn phân tử ethane ở 298 K, xếp theo góc của chúng. Mỗi chấm là một phân tử. Một chương trình đã vẽ các chấm theo các phần của đường cong; không ai đo từng phân tử.
:::

Hãy đếm trong @fig:eth-shares. Khoảng 860 trong 1000 phân tử nằm cách một thung lũng không quá 20°. Chỉ có 4 hay 5 phân tử nằm cách một đỉnh không quá 10°. Trong một thế giới không có ngọn đồi thì con số ấy là 167.

Vậy "ethane ở dạng xen kẽ" là cách nói ngắn của một điều dài hơn. Không phân tử ethane nào đứng yên ở 60°. Chúng đung đưa qua lại trong thung lũng của mình, và 10° hay 20° chẳng có gì đặc biệt. Dạng xen kẽ là một điểm giữa, không phải một tư thế.

## Chúng đi bao nhiêu lần {#sec:eth-speed}

Bạn đã biết một công thức cho tốc độ vượt đồi (@law:pas-eyring). Thừa số đứng trước, $k_\mathrm{B}T/h$, bằng $6{,}2 \times 10^{12}$ trong một giây ở nhiệt độ phòng. Với ethane, ta gần như chỉ cần có thế.

::: example ex:eth-share-and-speed (Từ 12,5 kJ/mol ra một phần và một tốc độ)
*Ngọn đồi của ethane là 12,5 kJ/mol. Ở 298 K, đỉnh đồi hiếm đến mức nào, mỗi giây có bao nhiêu lần vượt qua, và ở 100 K thì bao nhiêu? Hãy coi ngọn đồi là toàn bộ cái giá, không có phần nào của entropy.*

*Lời giải.* Thừa số ở 298 K là $\mathrm{e}^{-12{,}5/2{,}479} = 0{,}00646$. Tốc độ là

$$ k = \frac{k_\mathrm{B}T}{h}\,\mathrm{e}^{-E/RT} = \qty{6.21}{} \times 10^{12} \times \qty{0.00646}{} = \qty{4.0}{} \times 10^{10} \text{ trong một giây.} $$

Trung bình một lần vượt qua mất $1/k = 25$ ps. Ở 100 K, $RT$ là 0,831 kJ/mol. Thừa số tụt xuống $3{,}0 \times 10^{-7}$ và tốc độ xuống $6{,}2 \times 10^{5}$ trong một giây.

*Kiểm tra.* Dòng thứ ba của phần dự đoán đã đúng: bốn mươi nghìn triệu. Kết quả này còn thô, vì hai lí do. Phân tử có hai lối ra khỏi mỗi thung lũng, mỗi bên một lối, mà ta chỉ đếm một. Và công thức của ta không nói gì về độ rộng của thung lũng. Lệch hai lần thì chẳng ai ngạc nhiên, lệch một trăm lần thì có.
:::

Hãy nhìn lại phía lạnh. Nếu một phân tử chỉ có phần năng lượng ứng với −173 °C, nó vẫn vượt qua sáu trăm nghìn lần trong một giây. Nói "đông cứng" là sai. Muốn mỗi giây chỉ còn một lần vượt qua, bạn phải xuống đến khoảng 55 K.

::: figure fig:eth-speed {fig=o3-03-speed-of-turning width=1}
Số lần vượt qua trong một giây theo nhiệt độ, với ngọn đồi cao 12,5 kJ/mol. Mỗi nấc đi lên là gấp một trăm lần. Đường cong được tính bằng công thức ở @ex:eth-share-and-speed.
:::

Vì thế không ai có thể cho ethane vào hai cái bình, một bình đựng các phân tử xen kẽ và một bình đựng phần còn lại. Trong lúc bạn đọc xong câu này, mỗi phân tử đã đổi chỗ khoảng vài trăm nghìn triệu lần.

## Làm sao đo một ngọn đồi không có ai đứng trên đó? {#sec:eth-found}

Gần như không có ai ở trên đỉnh. Không bức ảnh nào cho thấy nó, không nhiệt kế nào chạm vào nó. Bằng chứng tốt đầu tiên đến từ một nơi có lẽ bạn chưa nghĩ tới: từ nhiệt.

Entropy đếm những cách mà một chất có thể có (@law:prt-entropy). Bạn *đo* được nó: làm lạnh một chất đến mức thấp nhất có thể, làm nó ấm lên từng bước, và ghi lại ở mỗi nhiệt độ có bao nhiêu nhiệt đi vào (@law:low-third-law). Và bạn *tính* được nó cho một chất khí, nếu bạn biết khối lượng, hình dạng và các dao động của một phân tử. Hai con số phải khớp nhau.

Với ethane, chúng không khớp. Phép tính coi như hai nửa xoay tự do so với nhau, như một bánh xe trên một cái trục tốt. Nó cho 213,7 J/(K mol) với chất khí ở 184,1 K, gần bằng nhiệt độ sôi. Còn nhiệt thì cho 207,4, với sai số 0,6 [@chao1973]. Thiếu mất khoảng 6 J/(K mol). Ở chỗ nào đó, phân tử thật có ít cách hơn phép tính tưởng.

::: figure fig:eth-found {fig=o3-03-how-the-barrier-was-found width=1}
Entropy của khí ethane ở 184,1 K, tính với năm độ cao của ngọn đồi. Dải màu là giá trị đo được cùng sai số của nó [@chao1973]. Sự xoay tự do bị loại. Một ngọn đồi khoảng 12 kJ/mol phù hợp với dải ấy.
:::

Những cách ấy đi đâu mất? Hãy đặt một ngọn đồi vào đường xoay, và hai nửa không còn đứng được ở mọi góc nữa. Chúng bị giữ trong các thung lũng và đung đưa ở đó. Như thế thì mất entropy, và ngọn đồi càng cao, mất càng nhiều. Trong @fig:eth-found bạn thấy năm phép tính do một chương trình của cuốn sách này làm. Chỉ những ngọn đồi cao từ khoảng 9,5 đến 12,8 kJ/mol mới chạm tới dải màu.

Bây giờ bạn thấy đây là loại bằng chứng gì. Nhiệt không *cho thấy* một ngọn đồi. Nó loại hết mọi phân tử không có ngọn đồi. Năm 1937, J. D. Kemp và Kenneth Pitzer báo cáo giá trị 3,15 kcal/mol, tức là 13,2 kJ/mol, và khi đó Pitzer vẫn còn là sinh viên [@chao1973; @wikipediapitzer2026]. Giá trị trước họ, năm 1932, là 1,5 kJ/mol, và nhiều người coi như sự xoay là tự do.

Ánh sáng đến sau và làm tốt hơn. Một phân tử bị vặn đung đưa với một tần số nhất định, và từ khoảng cách giữa các mức của nó, người ta tính được độ cao của ngọn đồi. Năm 1968, có người báo cáo theo cách này giá trị 12,25 với sai số 0,10 kJ/mol, và năm 1973, một báo cáo cân nhắc tất cả các giá trị đã chọn 12,4 [@chao1973]. Con số 12,5 của chúng ta là con số tròn của sách giáo khoa.

::: remark rem:eth-two-ways (Hai con đường đến một con số)
Nhiệt và ánh sáng không có gì chung để có thể gây ra cùng một sai lầm ở cả hai. Khi những con đường khác nhau như thế gặp nhau, ta có thể tin con số. Hãy nhớ điều này cho nửa sau của chương, nơi nhiều con đường *xuất phát* từ cùng một chỗ.
:::

## Một phép thử cho bảng giá {#sec:eth-propane}

Ở @sec:trn-prices bạn đã lập một bảng giá: 4,17 kJ/mol cho một cặp nguyên tử hydrogen che nhau, và 5,9 cho một nhóm methyl che một nguyên tử hydrogen. Bảng ấy dự đoán một ngọn đồi cho propane, một chất khí cực kì dễ cháy [@pubchem2026]. Hai cặp loại thứ nhất và một cặp loại thứ hai cho $2 \times 4{,}17 + 5{,}9 = 14{,}3$ kJ/mol. Khi ấy chúng ta hẹn thử sau. Đây là phép thử.

::: figure fig:eth-years {fig=o3-03-barriers-through-the-years width=1}
Những ngọn đồi của ethane và propane mà các nhà hoá học đã báo cáo từ năm 1932 đến 1970, tất cả lấy từ một báo cáo [@chao1973]. Hai điểm rỗng là tính ra từ các electron, không phải đo được. Mũi tên nghĩa là "ít nhất bằng chừng này". Các đường kẻ là những giá trị mà báo cáo đã chọn.
:::

Hãy bỏ ra một giá trị chỉ ghi "lớn hơn" và một giá trị tính ra. Với propane còn lại mười một giá trị, từ 12,3 đến 15,4 kJ/mol. Báo cáo chọn 13,8. Con số 14,3 của ta nằm giữa đám đông, cao quá nửa đơn vị. Bảng giá đã qua một phép thử mà nó có thể thua.

Nhưng hãy xem các điểm trong @fig:eth-years cách xa nhau đến đâu! Hai giá trị của cùng một năm, 1970, chênh nhau 3 kJ/mol. Vậy câu nói trung thực là: bảng giá phù hợp với propane *trong khoảng tản mát của các phép đo*. Một bảng tốt hơn cũng sẽ không ai nhận ra ở đây.

## Trước khi bạn đi tiếp {#sec:eth-check-one}

::: figure fig:eth-check-share {fig=o3-03-check-share-on-top width=1}
Ba chất khí ở 298 K, mỗi chất hai trăm phân tử, xếp theo góc giữa hai nửa của chúng. Các ngọn đồi cao 0; 4,5 và 12,5 kJ/mol, nhưng không theo thứ tự này.
:::

::: check chk:eth-share
1. Dải nào trong @fig:eth-check-share ứng với ngọn đồi nào?
2. Dải của ngọn đồi cao nhất sẽ trông thế nào ở 100 K?
3. Một người bạn nói: "Trong dải không có ngọn đồi, các phân tử đứng yên ở mọi góc." Sai ở đâu?
4. Entropy mà bạn đo sẽ thay đổi thế nào nếu ai đó hạ được ngọn đồi của ethane xuống bằng 0?
:::

Đó là phần đo được. Có một ngọn đồi, nó cao 12,5 kJ/mol, và một vòng xoay có ba đỉnh. Từ đây trở đi ta hỏi *vì sao*, và mặt đất dưới chân bắt đầu mềm ra.
