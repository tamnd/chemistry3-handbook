---
title: Hai chất khí trong một ống
source: content/T4-industrial-chemistry/03-hydrogen-and-synthesis-gas/01-two-gases-in-one-pipe.md
source_hash: 979988d6
translator: agent:vi-2026-12
reviewed_by: ""
---

Một trăm năm trước, bếp ở nhiều thành phố nấu bằng một thứ khí làm từ than. Trong đó có hydrogen và carbon monoxide, và cả hai đều cháy. Rồi các nhà hoá học đặt một câu hỏi hay hơn: nếu ta không đốt thứ khí này mà dùng nó để xây thì sao?

## Một chất khí làm công cụ {#sec:rfm-tool}

Hãy nghĩ đến một hộp đồ chơi xếp hình chỉ có hai loại viên gạch. Một loại mang đến một nguyên tử carbon (cacbon) cùng một nguyên tử oxygen (oxi). Loại kia mang đến hai nguyên tử hydrogen. Với hai loại này, một nhà máy xây được methanol (metanol), sáp, dầu diesel, và bước đầu của nhiều loại nhựa. Methanol không phải là rượu để uống. Nó là một chất độc có thể làm người ta mù [@njmethanol2016]. Hộp gạch ấy có một cái tên.

::: definition def:rfm-synthesis-gas (Khí tổng hợp) {lean="none: đây là một định nghĩa, không có gì để chứng minh"}
**Khí tổng hợp** là hỗn hợp hydrogen và carbon monoxide được làm ra để xây những chất khác từ nó. *Tỉ lệ* của nó là số mol hydrogen ứng với một mol carbon monoxide, $n_{\mathrm{H_2}}/n_{\mathrm{CO}}$.
:::

Người trong nghề, khi nói tiếng Anh, gọi nó là *syngas*. Hầu như lúc nào trong đó cũng có thêm một ít carbon dioxide, hơi nước và methane.

Một trong hai viên gạch là chất độc. **Không ai nhìn thấy hay ngửi thấy carbon monoxide, và nó giết người. Nhà nào có đốt một thứ gì đó thì phải có máy báo khí này** [@epaco2026]. Trong nhà máy, nó ở trong những ống kín, và máy đo canh chừng không khí bên cạnh. Không trang nào của chương này là thứ để làm thử. Chúng ta đi theo chất khí bằng cây bút chì.

## Ai cần hydrogen? {#sec:rfm-who}

::: figure fig:rfm-who-uses {fig=t4-03-who-uses-hydrogen width=1}
94 triệu tấn hydrogen của năm 2021 đã đi đâu, tính bằng triệu tấn và bằng phần trăm.
:::

Hãy nhìn @fig:rfm-who-uses. Hai khách hàng lấy phần lớn [@wikipediahydrogeneconomy2026]. Nhà máy lọc dầu dùng hydrogen để lấy lưu huỳnh ra khỏi nhiên liệu và để bẻ dầu nặng thành dầu nhẹ hơn. Nhà máy ammonia (amoniac) ghép ba phân tử hydrogen với một phân tử nitơ (Chương 4). Methanol đứng thứ ba, còn sắt từ quặng thì nhỏ, nhưng đang lớn lên.

Chiếc xe buýt chạy bằng hydrogen không có trong hình. Ngoài đời thì có, nhưng phần của nó quá nhỏ để vẽ thành một thanh.

Một lời dặn về những danh sách như thế. Một trang ghi 94 triệu tấn cho năm 2021, còn một trang khác của cùng bách khoa toàn thư ghi 87 triệu cho năm 2020 và 112 triệu cho năm 2025 [@wikipediahydrogenproduction2026]. Một phần của khoảng chênh ấy là do tăng trưởng. Phần khác là do cách đếm: khoảng một phần sáu lượng hydrogen là sản phẩm phụ, có người đếm vào và có người không. Khi gặp một con số như vậy, hãy tìm xem nó của năm nào và tìm chữ "được làm ra".

## Tỉ lệ quyết định {#sec:rfm-ratio}

Methanol có công thức $\ce{CH3OH}$. Đếm các nguyên tử của nó, bạn thấy ngay nó cần gì:
$$ \ce{CO + 2 H2 -> CH3OH} . $$ {#eq:rfm-methanol}
Hai hydrogen cho một carbon monoxide, vậy tỉ lệ là 2. Nếu khí có tỉ lệ 3 thì một phần ba lượng hydrogen không tìm được bạn ghép. Nếu tỉ lệ là 1 thì một nửa carbon monoxide bị thừa.

::: figure fig:rfm-ratio-ruler {fig=t4-03-ratio-ruler width=1}
Một cái thước cho tỉ lệ. Phía trên là thứ mà mỗi sản phẩm cần, phía dưới là thứ mà mỗi phản ứng cho.
:::

@fig:rfm-ratio-ruler còn có những khách hàng khác. Các aldehyde (anđehit), điểm xuất phát của nhiều loại nhựa và chất tẩy rửa, lấy một và một. Mạch dài để làm sáp và dầu diesel cần hơn hai một chút: từng $\ce{CH2}$ nối tiếp nhau, và thêm hai nguyên tử hydrogen cho hai đầu mạch. Với ammonia thì phải *không* còn chút carbon monoxide nào, vì khí này làm hỏng chất xúc tác của nó.

Dưới cái thước là các nguồn. Mỗi tỉ lệ này bạn đều tìm ra bằng cách đếm:
$$ \begin{aligned} \ce{C + H2O &-> CO + H2} && \text{tỉ lệ 1} \\ \ce{CH4 + CO2 &-> 2 CO + 2 H2} && \text{tỉ lệ 1} \\ \ce{2 CH4 + O2 &-> 2 CO + 4 H2} && \text{tỉ lệ 2} \\ \ce{CH4 + H2O &-> CO + 3 H2} && \text{tỉ lệ 3} \end{aligned} $$ {#eq:rfm-four-ways}
Nguồn càng có nhiều hydrogen thì đứng càng xa về bên phải. Than hầu như không có hydrogen và cho 1. Methane với hơi nước cho 3.

Bây giờ nhà máy có hai cách để chiều khách hàng. Nó có thể trộn các nguồn. Hoặc nó lấy một thứ khí rồi dịch khí ấy dọc theo cái thước, bằng phản ứng của Mục 3.3. Phản ứng này làm ra hydrogen từ carbon monoxide và hơi nước, nên nó dịch sang bên phải.

*Bạn* làm được gì với cái thước? Bạn nghe câu "chúng tôi làm methanol từ than" và nói được ngay: vậy các vị phải dịch khí của mình từ 1 đến 2, và cứ mỗi phân tử methanol thì có nửa phân tử carbon monoxide biến thành carbon dioxide dọc đường. Ta kiểm tra câu ấy trong khung dưới đây.

::: example ex:rfm-coal-to-methanol (Từ một đến hai)
*Câu hỏi.* Một thứ khí có 1 mol carbon monoxide và 1 mol hydrogen. Một phần carbon monoxide phản ứng với hơi nước, và mỗi phân tử ấy cho một hydrogen và một carbon dioxide. Phải có bao nhiêu phản ứng thì tỉ lệ thành 2?

*Phép đếm.* Cho $a$ mol phản ứng. Khi ấy còn $1-a$ mol carbon monoxide và có $1+a$ mol hydrogen.

*Tỉ lệ.* $(1+a)/(1-a) = 2$, nên $1 + a = 2 - 2a$, và $a = 1/3$.

*Methanol.* $2/3$ mol carbon monoxide và $4/3$ mol hydrogen cho $2/3$ mol methanol. Đi kèm là $1/3$ mol carbon dioxide.

*Nhìn lại.* Đó là nửa mol carbon dioxide cho mỗi mol methanol, khi chưa đốt thứ gì. Các nguyên tử carbon cộng lại vừa đủ: $2/3 + 1/3 = 1$.
:::

::: figure fig:rfm-check-which-ratio {fig=t4-03-check-which-ratio width=1}
Câu hỏi tự kiểm tra. Ba thứ khí tự nghĩ ra. Hãy đếm các phân tử.
:::

::: check chk:rfm-ratio
1. Tìm tỉ lệ của từng thứ khí trong @fig:rfm-check-which-ratio. Thứ nào đi thẳng được vào nhà máy methanol?
2. Thứ nào trong ba thứ có thể đến từ methane và hơi nước?
3. Kể tên ba sản phẩm của khí tổng hợp và tỉ lệ mà mỗi thứ cần.
4. Khi nhà máy methanol nhận khí C thì thứ gì bị thừa, và thừa bao nhiêu?
:::
