---
title: Bài tập
source: content/P6-statistical-thermodynamics/04-a-gas-from-its-mass/exercises.md
source_hash: 16b0c32b
translator: agent:vi-2026-12
reviewed_by: ""
---

Các hằng số của thiên nhiên và khối lượng của các nguyên tử có ở phần đầu tập sách. Nếu bài không nói gì thì chất khí ở 25 °C và 1 bar. Để tính nhanh: $\Lambda$ của argon là 16,0 pm ở 25 °C, và $\Lambda$ đi theo $1/\sqrt{mT}$.

::: exercise exr:mon-two-beads {level=1 kind=computation}
**Đếm trước đã.** Bạn bỏ hai hạt cườm vào bốn cái hộp.

*(a)* Hai hạt mang số 1 và 2. Có bao nhiêu cách? Hãy vẽ chúng thành một hình vuông gồm 4 × 4 ô.

*(b)* Xoá các số đi. Có bao nhiêu cách nếu một hộp chứa nhiều nhất một hạt? Bao nhiêu cách nếu một hộp chứa được hai hạt?

*(c)* Hai câu trả lời của (b) nằm ở đâu trong hình vuông của bạn? Đường chéo có liên quan gì?

*(d)* Phép chia cho $2!$ cho bao nhiêu? Nó đếm sai những ô nào?
:::

::: exercise exr:mon-nitrogen-wave {level=1 kind=computation}
Một phân tử $\ce{N2}$ có 28,01 u.

*(a)* Bắt đầu từ argon, tìm bước sóng nhiệt của phân tử này ở 25 °C.

*(b)* Bước sóng ấy là bao nhiêu ở điểm sôi của nitrogen, 77,36 K?

*(c)* Ở 25 °C, một phân tử trong một lít có bao nhiêu trạng thái?

*(d)* Bạn muốn làm cho $\Lambda$ dài bằng khoảng cách trung bình giữa hai phân tử. Chất khí giữ nguyên khối lượng riêng ở 25 °C và 1 bar, khi khoảng cách trung bình là 3,45 nm. Phải lạnh đến mức nào? Vì sao không ai thấy được điều này?
:::

::: exercise exr:mon-xenon-hot {level=1 kind=computation}
Xenon ở 400 K và 1 bar. Một nguyên tử có 131,29 u.

*(a)* Tính $\Lambda$ và $q/N$.

*(b)* Tính entropy của một mol.

*(c)* Tìm lại con số ấy từ 169,69 J/(K mol) ở 25 °C, chỉ với một logarit.
:::

::: exercise exr:mon-more-states {level=1 kind=context views=true}
@fig:mon-problem-neon cho thấy entropy của ba loại nguyên tử neon. Khối lượng của chúng là 19,992; 20,994 và 21,991 u.

*(a)* Các mức của ba loại khác nhau ở đâu, và giống nhau ở đâu?

*(b)* Đọc trên hình xem loại nặng nhất có nhiều entropy hơn loại nhẹ nhất bao nhiêu. Hãy tính con số ấy nữa.

*(c)* Bây giờ là bốn mẫu, mỗi mẫu một nguyên tử: helium trong một lít, helium trong hai lít, argon trong một lít, và helium trong một lít ở nhiệt độ gấp đôi. Hãy xếp chúng theo số trạng thái.

*(d)* Mỗi mẫu lớn hơn mẫu đầu tiên bao nhiêu lần?
:::

::: figure fig:mon-problem-neon {fig=p6-04-problem-neon-and-its-brothers width=1}
Entropy của một mol của ba loại nguyên tử neon ở 25 °C và 1 bar, tính từ khối lượng.
:::

::: exercise exr:mon-heat-capacity {level=2 kind=derivation}
*(a)* Tìm $C_V$ của một chất khí gồm các nguyên tử riêng lẻ từ @eq:mon-energy. Vì sao helium và xenon có cùng giá trị?

*(b)* Tìm $C_p$: lấy entropy @eq:mon-sackur-tetrode ở áp suất cố định và dùng $C_p = T\,\partial S/\partial T$.

*(c)* Lấy entropy ở *thể tích* cố định và làm như thế. Bạn được gì?

*(d)* Một sinh viên muốn dùng dây đốt để xem nguyên tử có tên hay không. Vì sao cách ấy không được?
:::

::: exercise exr:mon-cold-argon {level=2 kind=data}
Argon sôi ở 87,30 K dưới áp suất 1 atm.

*(a)* Tính entropy của khí ở đó.

*(b)* Flubacher và những người khác đo nhiệt hoá hơi được 1555,0 cal/mol, với sai số 4,6 [@gosman1969, p. 19]. Bước nhảy entropy là bao nhiêu, với sai số bao nhiêu?

*(c)* Chất lỏng ở 87,30 K phải có entropy bao nhiêu? Bạn phải đo gì để biến con số này thành một phép thử?

*(d)* Khí ở điểm sôi không lí tưởng. Các nguyên tử hút nhau một chút. Entropy thật của nó lớn hơn hay nhỏ hơn con số của bạn ở (a)?
:::

::: exercise exr:mon-mixing {level=2 kind=derivation}
Hai bình đứng cạnh nhau, mỗi bình có $N$ nguyên tử, cùng nhiệt độ và cùng áp suất. Tấm vách ở giữa được bỏ đi.

*(a)* Một bên có argon, bên kia có neon. Hãy viết $Q$ lúc trước và lúc sau. Entropy tăng bao nhiêu?

*(b)* Cả hai bên đều là argon. Hãy làm như thế.

*(c)* Bây giờ hãy cho các nguyên tử argon những cái tên, tức là $Q = q^N$. Bạn được gì cho (a) và cho (b)? Kết quả nào trong hai kết quả là sai, và làm sao thấy điều đó chỉ với một tấm vách, không cần phép đo nào?

*(d)* Hai chất khí ở (a) ngày càng giống nhau. Khối lượng của khí này được đổi từng bước cho đến khi bằng khối lượng của khí kia. Câu trả lời của (a) có tiến dần đến câu trả lời của (b) không? Điều này lạ ở chỗ nào?
:::

::: exercise exr:mon-air-of-a-room {level=2 kind=estimation}
Một căn phòng có 50 m³ không khí ở 25 °C và 1 bar. Hãy coi không khí là nitrogen.

*(a)* Ước lượng số phân tử, và số trạng thái bay của một phân tử.

*(b)* Mỗi phân tử có bao nhiêu trạng thái?

*(c)* Bạn thở ra nửa lít không khí. Một phân tử trong đó lên đường đi khắp phòng. Số trạng thái bay của phân tử ấy tăng lên bao nhiêu lần? Entropy của riêng phân tử ấy tăng bao nhiêu, tính theo $k$?

*(d)* Câu trả lời của (b) nói gì về câu hỏi các phân tử có "vướng nhau" không?
:::

::: exercise exr:mon-sodium {level=2 kind=computation}
Hơi natri phần lớn gồm các nguyên tử riêng lẻ, mỗi nguyên tử 22,99 u. Mỗi nguyên tử có một electron ngoài cùng, và spin của electron ấy hướng được theo hai cách với cùng một năng lượng.

*(a)* Tính entropy của một mol ở 25 °C và 1 bar, chỉ từ chuyển động bay. (Hơi không bền ở đó. Các bảng số vẫn ghi giá trị này, cho một khí lí tưởng.)

*(b)* Electron cộng thêm bao nhiêu?

*(c)* Bảng số ghi 153,718 J/(K mol) [@cox1989]. Có khớp không?

*(d)* Argon có 18 electron, và electron nào cũng có spin. Vì sao ta không cộng thêm gì cho argon?
:::

::: exercise exr:mon-is-this-a-test {level=2 kind=data}
**Đây có phải là một phép thử không?** Một bảng số có các entropy này ở 25 °C [@cox1989]:

| Chất | J/(K mol) |
| ------------------------ | ----------------: |
| argon, khí | 154,846 ± 0,003 |
| thuỷ ngân, khí | 174,971 ± 0,005 |
| thuỷ ngân, lỏng | 75,90 ± 0,12 |

*(a)* Tính hai số đầu từ các khối lượng. (Thuỷ ngân có 200,59 u.)

*(b)* Hai trong ba số có độ không chắc chắn rất nhỏ, còn một số có độ không chắc chắn lớn. Bạn đoán mỗi số đã được tìm ra bằng cách nào?

*(c)* Số nào trong ba số có thể làm nhân chứng cho công thức Sackur và Tetrode, và để làm việc đó bạn cần thêm gì?

*(d)* Một người bạn viết: "Công thức đã được xác nhận với argon đến năm chữ số." Hãy sửa câu ấy cho đúng hơn.
:::

::: exercise exr:mon-flat-gas {level=3 kind=derivation}
Các nguyên tử bám vào một bề mặt nhẵn, nhưng chúng trượt tự do trên đó. Đây là một chất khí chỉ có hai chiều.

*(a)* Chứng tỏ rằng $q = A/\Lambda^2$, trong đó $A$ ở đây là diện tích.

*(b)* Chứng tỏ rằng entropy là $Nk\,(\ln(q/N) + 2)$.

*(c)* Argon ở 25 °C có một nguyên tử trên mỗi 10 nm². Tính $q/N$ và entropy của một mol.

*(d)* Cái gì thay chỗ cho áp suất? Hãy tìm nó từ độ dốc của $\ln Q$ theo diện tích.
:::

::: exercise exr:mon-column {level=3 kind=derivation}
Một cột khí cao đứng trong trọng trường của Trái Đất. Nó có đáy $A$ và đi lên vô tận. Một nguyên tử ở độ cao $z$ có thêm năng lượng $mgz$. Nhiệt độ ở mọi nơi đều như nhau.

*(a)* Chứng tỏ rằng cái tổng của một nguyên tử là $q = A z_0/\Lambda^3$ với $z_0 = kT/(mg)$. Chiều dài $z_0$ có nghĩa là gì?

*(b)* Tính $z_0$ cho argon và cho nitrogen ở 25 °C.

*(c)* Tìm năng lượng của một nguyên tử từ độ dốc của $\ln q$. Nhiệt dung của cột khí lớn bao nhiêu?

*(d)* Con số ấy bằng đúng $C_p$ của một chất khí trong bình có pít-tông. Vì sao?
:::

::: exercise exr:mon-pressure-of-a-metal {level=3 kind=derivation}
Một kim loại cân bằng với hơi của nó, gồm các nguyên tử riêng lẻ. Kim loại có entropy $S_\mathrm{m}$ và nhiệt hoá hơi $\Delta H$, cả hai tính cho một mol.

*(a)* Khi cân bằng, bước nhảy entropy là $\Delta H/T$. Chứng tỏ rằng áp suất hơi là
$$ p = \frac{kT}{\Lambda^3}\,\mathrm{e}^{5/2 - S_\mathrm{m}/R - \Delta H/(RT)}. $$

*(b)* Thuỷ ngân ở 25 °C có $S_\mathrm{m} = 75{,}90$ J/(K mol) và $\Delta H = 61{,}38$ kJ/mol [@cox1989]. Tính $p$.

*(c)* Bài báo năm 1951 ghi $1{,}935\times10^{-3}$ mmHg cho 25 °C. Khớp đến đâu?

*(d)* Một sai số 0,12 J/(K mol) ở entropy và một sai số 0,04 kJ/mol ở nhiệt: mỗi sai số dời áp suất đi bao nhiêu phần trăm?
:::

::: exercise exr:mon-cold-helium {level=3 kind=estimation}
Helium ở điểm sôi, 4,22 K và 1 atm, chỉ có 7,5 trạng thái cho mỗi nguyên tử. Công thức sai đến mức nào?

*(a)* Lấy *hai* nguyên tử helium trong bình. Chúng giống hệt nhau, và chúng được phép ở chung một trạng thái. Như với các hạt cườm, hãy chứng tỏ rằng
$$ Q_2 = \tfrac12\left(q(T)^2 + q(T/2)\right). $$

*(b)* Chứng tỏ rằng $q(T/2) = q(T)/2^{3/2}$.

*(c)* Với $N$ nguyên tử có chừng $\tfrac12N^2$ đôi. Mỗi đôi làm $Q$ lớn lên theo thừa số $1 + 1/(2^{3/2}q)$. Chứng tỏ rằng áp suất trở thành
$$ p = \frac{NkT}{V}\left(1 - \frac{N}{2^{5/2}\,q}\right). $$

*(d)* Ở điểm sôi, phần hiệu chỉnh này lớn bao nhiêu? Khí đo được ở đó đặc gấp 1,46 lần so với định luật chất khí [@webbook2026]. Đó có phải là do phép đếm không?
:::

::: exercise exr:mon-electrons {level=3 kind=context}
Trong đồng có $8{,}5\times10^{28}$ electron tự do trong một mét khối. Hãy coi chúng là một chất khí.

*(a)* Tính $\Lambda$ của một electron ở 25 °C. Khối lượng của nó là $9{,}109\times10^{-31}$ kg.

*(b)* Electron có hai trạng thái spin, nên $q = 2V/\Lambda^3$. Mỗi electron có bao nhiêu trạng thái?

*(c)* Ở nhiệt độ nào thì $q/N$ bằng 1? Đồng nóng chảy ở 1358 K. Bạn kết luận gì?

*(d)* Hai electron không bao giờ ở chung một trạng thái. Hãy nói bằng lời các electron phải nằm ở đâu. Vì sao chúng hầu như không nhận nhiệt khi bạn làm kim loại ấm lên một chút?
:::

::: exercise exr:mon-find-h {level=3 kind=data}
Hãy giả vờ rằng không ai biết hằng số Planck. Các phép đo nhiệt của thuỷ ngân nói rằng hơi ở 629,73 K và 101 325 Pa có entropy 191,30 J/(K mol) (@sec:mon-find-h).

*(a)* Từ đó tìm $q/N$.

*(b)* Tìm $\Lambda$.

*(c)* Tìm $h$. Bạn lệch bao nhiêu phần trăm so với giá trị đúng, $6{,}626\times10^{-34}$ J s?

*(d)* Các phép đo nhiệt có sai số chừng 1 J/(K mol). Nó gây ra sai số lớn bao nhiêu ở $h$?
:::
