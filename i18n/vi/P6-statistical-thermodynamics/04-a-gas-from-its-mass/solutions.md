---
title: Lời giải
source: content/P6-statistical-thermodynamics/04-a-gas-from-its-mass/solutions.md
source_hash: 60e744e6
translator: agent:vi-2026-12
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:mon-count-the-points
Có 15 điểm, còn diện tích là 19,6. Từng hàng một: ở hàng $j_y = 1$ có 4 điểm, hàng tiếp theo 4, rồi 4, rồi 3. Hai điểm $(3,4)$ và $(4,3)$ nằm trên đường cong và được tính. Chúng có cùng năng lượng, vì $9 + 16 = 16 + 9$, và chúng là hai trạng thái khác nhau.
:::

::: answer chk:mon-which-wavelength
Hydrogen nhẹ nhất, nên có sóng dài nhất, 71 pm. Helium ở 25 °C có 50,5 pm. Cũng helium ấy ở 100 °C có sóng ngắn hơn, 45 pm, vì căn của 373/298 là 1,12. Krypton nặng nhất và có 11 pm.
:::

::: answer chk:mon-divide-or-not
*(a)* Chia cho $N!$. *(b)* Không chia. Mỗi nguyên tử có chỗ của mình. *(c)* Chia cho $N!$ của neon và cho $N!$ của argon. Tráo hai nguyên tử neon không có gì mới, nhưng tráo một nguyên tử neon với một nguyên tử argon thì có. *(d)* Không chia, nếu chúng không rời được chỗ của mình. Nếu chúng trượt trên bề mặt thì chia.
:::

::: answer chk:mon-another-metal
Cho con đường đi xuống: khối lượng của nguyên tử, áp suất hơi ở vài nhiệt độ gần một điểm, và nhiệt dung của chất lỏng xuống đến điểm nóng chảy. Cho con đường đi lên: nhiệt dung của chất rắn từ vùng rất lạnh trở lên, và nhiệt nóng chảy. Bạn không cần khối lượng riêng của kim loại, cũng không cần màu của nó. Nếu một bảng số đưa cho bạn entropy của hơi thì hãy để nó đấy. Nó được tính bằng chính công thức mà bạn muốn thử.
:::

## Những bước đầu tiên

::: solution exr:mon-two-beads
*(a)* $4\times4 = 16$.

*(b)* Nhiều nhất một hạt: $4\times3/2 = 6$. Được phép hai hạt: $6 + 4 = 10$.

*(c)* Sáu cách nằm ở một phía của đường chéo, và ảnh gương của chúng nằm ở phía kia. Đường chéo có bốn cách mà cả hai hạt ở chung một hộp. Với luật "nhiều nhất một" thì đường chéo trống, còn với luật "được phép hai" thì nó được tính trọn.

*(d)* $16/2 = 8$. Các ô ngoài đường chéo thì đúng: mười hai ô là sáu cách. Bốn ô trên đường chéo, mỗi ô được tính một nửa. Đáng lẽ chúng phải tính là không hoặc là một.
:::

::: solution exr:mon-nitrogen-wave
*(a)* $16{,}0\times\sqrt{39{,}95/28{,}01} = 19{,}1$ pm.

*(b)* $19{,}1\times\sqrt{298{,}15/77{,}36} = 37{,}5$ pm.

*(c)* $q = 10^{-3}/(1{,}910\times10^{-11})^3 = 1{,}44\times10^{29}$.

*(d)* Sóng phải dài ra từ 19,1 pm đến 3,45 nm, tức là 181 lần. Vậy nhiệt độ phải giảm $181^2$ lần, tức là chừng 33 000 lần. Đó là 0,009 K. Từ lâu trước đó, nitrogen đã là chất rắn.
:::

::: solution exr:mon-xenon-hot
*(a)* $\Lambda = 7{,}62$ pm. $kT/p = 5{,}52\times10^{-26}$ m³, và $q/N = 1{,}25\times10^8$.

*(b)* $8{,}3145\times(18{,}643 + 2{,}5) = 175{,}8$ J/(K mol).

*(c)* Ở áp suất cố định, $q/N$ tăng theo $T^{5/2}$. Vậy $\tfrac52R\ln(400/298{,}15) = 6{,}11$, và $169{,}69 + 6{,}11 = 175{,}80$ J/(K mol).
:::

::: solution exr:mon-more-states
*(a)* Nguyên tử càng nặng thì các mức của chuyển động bay càng sát nhau. Điện tích và các electron thì giống nhau, nên trong gần như mọi việc khác, ba loại xử sự như nhau.

*(b)* Chừng 1,2 J/(K mol). Tính ra: $\tfrac32R\ln(21{,}991/19{,}992) = 1{,}19$ J/(K mol).

*(c)* và *(d)* Helium trong một lít có $7{,}75\times10^{27}$ trạng thái. Helium trong hai lít có nhiều gấp 2 lần. Helium ở nhiệt độ gấp đôi có nhiều gấp $2^{3/2} = 2{,}83$ lần. Argon trong một lít có nhiều gấp $(39{,}95/4{,}003)^{3/2} = 31{,}5$ lần.
:::

## Hai ý cùng một lúc

::: solution exr:mon-heat-capacity
*(a)* $U = \tfrac32NkT$, nên một mol có $C_V = \tfrac32R = 12{,}47$ J/(K mol). Khối lượng nằm trong $\Lambda$ như một thừa số không thay đổi theo $T$. Trong độ dốc của một logarit, thừa số cố định biến mất.

*(b)* Ở áp suất cố định, $\ln(kT/(p\Lambda^3)) = \tfrac52\ln T$ và các số hạng không có $T$. Vậy $\partial S/\partial T = \tfrac52R/T$ và $C_p = \tfrac52R$.

*(c)* Ở thể tích cố định, $\ln(V/(N\Lambda^3)) = \tfrac32\ln T$ và các số hạng không có $T$. Vậy $C_V = \tfrac32R$. Kết quả khớp với (a).

*(d)* Dây đốt đo *những thay đổi* của entropy theo nhiệt độ. Những cái tên cộng thêm $k\ln N!$, và lượng ấy như nhau ở mọi nhiệt độ. Ta phải đi xuống một trạng thái mà số cách đã biết, chẳng hạn một tinh thể ở gần không.
:::

::: solution exr:mon-cold-argon
*(a)* $\Lambda = 29{,}6$ pm và $q/N = 4{,}60\times10^5$. Vậy $S = 8{,}3145\times(13{,}040 + 2{,}5) = 129{,}2$ J/(K mol).

*(b)* $1555{,}0\times4{,}184/87{,}30 = 74{,}5$ J/(K mol), với sai số 0,2.

*(c)* $129{,}2 - 74{,}5 = 54{,}7$ J/(K mol). Muốn có một phép thử, ta cần nhiệt dung của argon rắn từ vùng rất lạnh lên đến điểm nóng chảy, nhiệt nóng chảy, và nhiệt dung của chất lỏng lên đến 87,30 K. Đó là con đường đi lên. Chúng tôi không tìm các con số này.

*(d)* Nhỏ hơn. Các nguyên tử hút nhau thì ở gần nhau nhiều hơn mức ngẫu nhiên. Vậy các chỗ được dùng kém đều hơn, và có ít cách hơn.
:::

::: solution exr:mon-mixing
*(a)* Lúc trước: $\frac{q_1^N}{N!}\times\frac{q_2^N}{N!}$. Lúc sau, mỗi nguyên tử có chỗ rộng gấp đôi: $\frac{(2q_1)^N}{N!}\times\frac{(2q_2)^N}{N!}$. Thừa số là $2^{2N}$. Vậy entropy tăng $2Nk\ln2$, tức là $R\ln2 = 5{,}76$ J/(K mol) cho mỗi mol nguyên tử.

*(b)* Lúc sau: $\frac{(2q)^{2N}}{(2N)!}$. Với $\ln N! = N\ln N - N$, cả hai logarit đều là $2N\ln(q/N) + 2N$. Không có gì tăng.

*(c)* Có tên thì thừa số là $2^{2N}$ trong cả hai trường hợp. Với (a) thì đúng, với (b) thì sai. Hãy đặt tấm vách trở lại trong trường hợp (b), và mọi thứ lại như lúc đầu. Một entropy đã tăng hẳn rồi thì không thể trở lại theo cách ấy.

*(d)* Không. Chừng nào còn *bất cứ* khác biệt nào để dựa vào đó mà tách riêng các nguyên tử, entropy vẫn tăng trọn $R\ln2$. Khi khác biệt cuối cùng mất đi, entropy không tăng. Câu trả lời nhảy một bước. Điều này chỉ lạ nếu bạn nghĩ rằng khối lượng có thể thay đổi từng bước nhỏ. Trong thiên nhiên, các nguyên tử thuộc một loại hoặc thuộc hai loại.
:::

::: solution exr:mon-air-of-a-room
*(a)* $N = pV/(kT) = 10^5\times50/(4{,}12\times10^{-21}) = 1{,}2\times10^{27}$. $q = 50/(1{,}91\times10^{-11})^3 = 7\times10^{33}$.

*(b)* Chừng sáu triệu.

*(c)* Từ nửa lít đến 50 000 lít là 100 000 lần. Nó làm entropy của phân tử này tăng $k\ln10^5 = 11{,}5\,k$. (Đó là với một phân tử mà bạn nhận lại được, tức là có đánh dấu. Với cả khối không khí thì không có gì xảy ra, nếu hơi thở giống không khí trong phòng.)

*(d)* Hầu như không bao giờ hai phân tử muốn cùng một trạng thái. Vậy trong *phép đếm*, chúng không vướng nhau. Chúng vẫn va vào nhau liên tục, vì chúng có kích thước.
:::

::: solution exr:mon-sodium
*(a)* $\Lambda = 21{,}1$ pm, và $S = 147{,}95$ J/(K mol).

*(b)* Hai trạng thái cùng năng lượng làm $q$ tăng gấp đôi. Điều đó cộng thêm $R\ln2 = 5{,}76$ J/(K mol).

*(c)* $147{,}955 + 5{,}763 = 153{,}718$. Khớp. (Và một lần nữa, đó không phải là phép thử. Bảng số đã đi cùng con đường ấy.)

*(d)* Trong argon, các electron ngồi thành cặp với spin ngược nhau, và mọi lớp đều đầy. Chỉ có một cách làm như thế. Mức tiếp theo của các electron cao đến nỗi thừa số của nó coi như bằng không.
:::

::: solution exr:mon-is-this-a-test
*(a)* 154,85 và 174,97 J/(K mol).

*(b)* Hai chất khí được tính từ khối lượng và các hằng số. Độ không chắc chắn của chúng là của những thứ ấy. Chất lỏng được tìm bằng các phép đo nhiệt, hoặc bằng phép đo nhiệt cùng với hơi, và phép đo nhiệt có sai số lớn hơn.

*(c)* Chỉ chất lỏng mới làm được. Bạn cần thêm áp suất hơi và độ dốc của nó, để đi từ chất lỏng đến hơi mà không dùng công thức. Bạn cũng phải hỏi xem số 75,90 được tìm ra thế nào. Nếu người ta đã dùng đến hơi để tìm ra nó thì nó cũng không phải là nhân chứng.

*(d)* Chẳng hạn: "Bảng số tính argon bằng công thức này. Với thuỷ ngân, công thức khớp với các phép đo nhiệt đến chừng 1 J/(K mol) trên 190."
:::

## Cho một buổi tối dài

::: hint exr:mon-flat-gas
Nhân hai chiều thay cho ba chiều. Rồi đi lại qua @der:mon-sackur-tetrode và tìm xem số 3 đã nằm ở đâu.
:::

::: answer exr:mon-flat-gas
*(a)* Mỗi chiều cho $L/\Lambda$. Hai chiều cho $L^2/\Lambda^2 = A/\Lambda^2$.

*(b)* $\ln Q = N(\ln(q/N) + 1)$ như trước. Bây giờ $q$ tăng theo $T$, nên $U = NkT$. $S = U/T + k\ln Q = Nk(\ln(q/N) + 2)$.

*(c)* $\Lambda^2 = 2{,}56\times10^{-22}$ m², nên $q/N = 10^{-17}/(2{,}56\times10^{-22}) = 39\,100$. $S = 8{,}3145\times(10{,}573 + 2) = 104{,}5$ J/(K mol). Con số này kém chất khí ở 1 bar 50 đơn vị.

*(d)* $kT\,\partial\ln Q/\partial A = NkT/A$. Đó là một lực cho mỗi mét của một cạnh, có đơn vị N/m. Một lớp màng đẩy vào thanh chắn nổi trên mặt nước cũng theo cách ấy.
:::

::: hint exr:mon-column
Cắt cột khí thành những lớp mỏng. Mỗi lớp là một cái hộp nhỏ, và các nguyên tử trong đó mang thừa số $\mathrm{e}^{-mgz/(kT)}$.
:::

::: answer exr:mon-column
*(a)* Một lớp dày $\mathrm{d}z$ cho $\frac{A\,\mathrm{d}z}{\Lambda^3}\,\mathrm{e}^{-mgz/(kT)}$. Diện tích dưới đường cong này từ không trở lên là $kT/(mg)$. Vậy $q = Az_0/\Lambda^3$. Cột khí được tính như một cái hộp cao $z_0$. Ở độ cao ấy, khối lượng riêng của khí bằng $1/\mathrm{e}$ khối lượng riêng ở dưới.

*(b)* 6,33 km cho argon và 9,02 km cho nitrogen, với $g = 9{,}81$ m/s².

*(c)* $q$ tăng theo $T^{3/2}\times T$. Độ dốc của $\tfrac52\ln T$ cho $\tfrac52kT$ cho mỗi nguyên tử, và nhiệt dung $\tfrac52R$ cho một mol.

*(d)* Cột khí ấm lên thì cao thêm. Nó nâng trọng lượng của chính mình, như khí trong bình nâng pít-tông. Trong cả hai trường hợp, mỗi nguyên tử bỏ ra $kT$ để nâng.
:::

::: hint exr:mon-pressure-of-a-metal
Viết entropy của hơi thành $S_\mathrm{m} + \Delta H/T$, rồi đặt nó vào @eq:mon-sackur-tetrode.
:::

::: answer exr:mon-pressure-of-a-metal
*(a)* $R(\ln\frac{kT}{p\Lambda^3} + \tfrac52) = S_\mathrm{m} + \Delta H/T$. Vậy $\ln\frac{p\Lambda^3}{kT} = \tfrac52 - \frac{S_\mathrm{m}}{R} - \frac{\Delta H}{RT}$. Lấy luỹ thừa cơ số $\mathrm{e}$ của hai vế.

*(b)* $\Lambda = 7{,}14$ pm, nên $kT/\Lambda^3 = 1{,}13\times10^{13}$ Pa. Số mũ là $2{,}5 - 9{,}129 - 24{,}760 = -31{,}389$. Từ đó $p = 0{,}264$ Pa.

*(c)* $1{,}935\times10^{-3}\times133{,}32 = 0{,}258$ Pa. Hai số chênh nhau 2 %. (Bài báo dùng cũng công thức ấy với các số liệu nhiệt khác. Vậy ở đây ta so sánh số liệu nhiệt, chứ không phải công thức.)

*(d)* $\mathrm{e}^{0{,}12/8{,}3145} = 1{,}0145$, tức là 1,5 %. Và $\mathrm{e}^{40/(8{,}3145\times298{,}15)} = 1{,}016$, tức là 1,6 %.
:::

::: hint exr:mon-cold-helium
Trong (a), mỗi trạng thái của đôi với hai hộp *khác nhau* xuất hiện hai lần trong $q^2$, còn mỗi trạng thái có chung một hộp xuất hiện một lần. Tổng theo các đôi chung một hộp có các thừa số $\mathrm{e}^{-2\varepsilon/(kT)}$.
:::

::: answer exr:mon-cold-helium
*(a)* $q(T)^2$ đếm mỗi đôi trạng thái khác nhau hai lần và mỗi trạng thái chung một lần. Một nửa của nó đếm các trạng thái chung bằng một nửa, mà đáng lẽ phải đếm trọn. Vậy phải cộng thêm một nửa của chúng nữa. Tổng theo các trạng thái chung là $\sum\mathrm{e}^{-2\varepsilon/(kT)}$, và đó là $q$ ở nhiệt độ $T/2$.

*(b)* $q$ đi theo $T^{3/2}$.

*(c)* $\ln Q = \ln\frac{q^N}{N!} + \frac{N^2}{2}\times\frac{1}{2^{3/2}q}$, vì $\ln(1+x) \approx x$. Số hạng cuối là $\frac{N^2\Lambda^3}{2^{5/2}V}$. Độ dốc của nó theo $V$ là $-\frac{N^2\Lambda^3}{2^{5/2}V^2} = -\frac{N}{V}\times\frac{N}{2^{5/2}q}$. Nhân với $kT$ rồi cộng vào áp suất cũ.

*(d)* $1/(5{,}66\times7{,}5) = 0{,}024$, tức là 2,4 %. Với khối lượng riêng thật, lớn hơn, thì là 3,4 %. Khí đo được đặc hơn 46 %. Vậy gần như toàn bộ chỗ ấy không phải do phép đếm. Các nguyên tử hút nhau, và khí sắp hoá lỏng đến nơi. Ước lượng ở (c) chỉ tốt khi phần hiệu chỉnh còn nhỏ. Với phép đếm thì đúng là nhỏ.
:::

::: hint exr:mon-electrons
So sánh khối lượng của electron với khối lượng của argon. $\Lambda$ đi theo $1/\sqrt m$.
:::

::: answer exr:mon-electrons
*(a)* 4,32 nm.

*(b)* $2/(8{,}5\times10^{28}\times(4{,}32\times10^{-9})^3) = 2{,}9\times10^{-4}$.

*(c)* Khi mật độ cố định, $q/N$ đi theo $T^{3/2}$. Vậy $T$ phải tăng $(1/2{,}9\times10^{-4})^{2/3} = 227$ lần, đến chừng 68 000 K. Chừng nào đồng còn là kim loại, công thức của chương này không bao giờ đúng cho các electron của nó.

*(d)* Chúng lấp các trạng thái thấp nhất, hết trạng thái này đến trạng thái khác, mỗi trạng thái bay có hai electron với spin ngược nhau. Chúng lên đến những năng lượng cao hơn $kT$ rất nhiều. Một electron ở sâu phía dưới thấy các trạng thái kế tiếp đã đầy, nên không nhận được một gói nhỏ. Chỉ vài electron ở trên cùng nhận được.
:::

::: hint exr:mon-find-h
Đi ngược lại qua @ex:mon-mercury. Entropy cho một logarit, logarit cho $q/N$, và $q/N$ cho $\Lambda$.
:::

::: answer exr:mon-find-h
*(a)* $191{,}30/8{,}3145 - 2{,}5 = 20{,}508$, và $\mathrm{e}^{20{,}508} = 8{,}06\times10^8$.

*(b)* $kT/p = 8{,}581\times10^{-26}$ m³. Chia cho $8{,}06\times10^8$ thì được $1{,}064\times10^{-34}$ m³, và căn bậc ba là 4,74 pm.

*(c)* $h = \Lambda\sqrt{2\pi mkT} = 6{,}39\times10^{-34}$ J s. Nhỏ hơn giá trị đúng 3,5 %.

*(d)* $h$ nằm trong entropy dưới dạng $-3R\ln h$. Một J/(K mol) là $1/(3\times8{,}3145) = 0{,}040$ ở $\ln h$, tức là 4 %. Vậy khoảng hở ở (c) lớn đúng như ta có thể dự đoán.
:::
