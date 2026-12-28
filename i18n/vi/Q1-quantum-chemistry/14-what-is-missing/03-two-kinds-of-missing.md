---
title: Hai kiểu thiếu
source: content/Q1-quantum-chemistry/14-what-is-missing/03-two-kinds-of-missing.md
source_hash: 5472e158
translator: agent:vi-2026-12
reviewed_by: ""
---

Hai người dùng chung một căn bếp nhỏ. Lúc nào người này cũng nấu ở chỗ mà người kia đang không đứng. Không ai phải lên kế hoạch cho việc ấy. Bây giờ hai người có chung một chiếc xe đạp, một người phải đi về phía bắc, người kia phải đi về phía nam. Có né sang một bên thì chuyện cũng không xong. Họ phải quyết định.

Electron biết cả hai tình huống ấy. Phần mà một định thức bỏ sót có hai kiểu, và mỗi kiểu cần một cách chữa riêng.

## Những electron né nhau {#sec:mis-dodge}

Hãy lấy helium ở trạng thái thấp nhất, và tìm thấy một electron ở phía trên hạt nhân 0,6 bohr. Lúc này electron kia ở đâu? @fig:mis-they-dodge trả lời hai lần.

::: figure fig:mis-they-dodge {fig=q1-14-they-dodge width=1}
Khả năng gặp electron thứ hai của helium trên một đường thẳng đi qua hạt nhân, khi electron thứ nhất được tìm thấy ở chỗ đánh dấu. Nét đứt: một định thức. Nét liền: tất cả các cấu hình của một bộ hàm lớn. Do máy tính tính ra.
:::

Định thức tốt nhất chẳng để ý đến chỗ đánh dấu. Đường cong của nó cao như nhau ở hai phía của hạt nhân. Đường cong tốt hơn thì thấp xuống ở phía có electron thứ nhất và cao lên ở phía xa. Ngay tại chỗ đánh dấu, hơn một phần ba khả năng đã mất. Ở phía xa, cũng cách hạt nhân chừng ấy, khả năng lớn hơn 14 phần trăm. Vậy mà vẫn là một ngọn đồi ấy, ở gần như một chỗ ấy.

Đó là né nhau. Chuyện ấy diễn ra trong mọi nguyên tử và mọi phân tử, ở mọi lúc, giữa mọi cặp. Bức tranh của định thức đúng về nét chính, và vô số thay đổi tí hon làm nó tốt hơn. Cái giá là điều @sec:mis-count-pairs đã đếm, từ 1 đến 2 eV cho mỗi cặp.

## Những electron phải quyết định {#sec:mis-must-decide}

Bây giờ hãy kéo một phân tử hydrogen ra đến 6 bohr, gấp bốn lần độ dài của nó. Bạn tìm thấy một electron ở hạt nhân bên trái. Electron kia ở đâu?

::: figure fig:mis-they-must-decide {fig=q1-14-they-must-decide width=1}
Cũng câu hỏi ấy cho $\ce{H2}$, khi hai hạt nhân cách nhau 6 bohr. Một electron được tìm thấy ở hạt nhân bên trái. Theo định thức, electron kia ở bên này hay bên kia với khả năng như nhau. Sự thật là nó ở hạt nhân bên phải.
:::

Bạn biết câu trả lời mà không cần tính gì: ở hạt nhân *kia*. Định thức thì nói: một nửa ở đây, một nửa ở đó (@fig:mis-they-must-decide). Đây không phải là một lỗi nhỏ trong một bức tranh tốt. Chính bức tranh đã sai. Cứ hai lần nhìn thì một lần nó có hai electron ở một proton và không có electron nào ở proton kia, và điều đó tốn nhiều electronvolt (@sec:pic-far-away).

Cách chữa cũng khác. Ở đây không cần rất nhiều thay đổi nhỏ. Chỉ cần *một* thay đổi lớn, một định thức thứ hai có trọng số gần bằng định thức thứ nhất. "Trái và phải" cùng "phải và trái" phải đứng cạnh nhau trong hàm sóng.

::: definition def:mis-static-and-dynamic (Tương quan động và tương quan tĩnh) {concept=static-correlation lean="none: tên của hai tình huống, không có ranh giới rõ"}
Phần mà một định thức bỏ sót được gọi là

- *tương quan động* khi một định thức đúng về nét chính, và phần còn thiếu gồm nhiều cấu hình có trọng số nhỏ: các electron né nhau;
- **tương quan tĩnh** khi hai hay nhiều cấu hình có trọng số lớn, vì năng lượng của chúng gần nhau: các electron phải quyết định.
:::

Hai cái tên này không hay. Trong trường hợp thứ hai chẳng có gì đứng yên cả. Nhưng ai cũng dùng chúng, và bạn sẽ gặp chúng trong mọi tập sau tập này.

Khi nào thì có kiểu thứ hai? Khi một orbital trống nằm *sát phía trên* một orbital đã đầy. Khi ấy một cấu hình thứ hai không tốn bao nhiêu, và một sự ghép nhỏ cũng trộn được nhiều cấu hình ấy vào. Điều đó xảy ra

- khi ta kéo một liên kết ra, vì orbital liên kết và orbital phản liên kết lại gần nhau;
- trong những nguyên tử có các mức gần bằng nhau: ở beryllium, 2p nằm sát phía trên 2s, và chúng tôi tìm được $2\mathrm{s}^2$ chỉ có trọng số chừng 0,9 còn $2\mathrm{p}^2$ chừng 0,1;
- trong nhiều hợp chất của các kim loại có vài electron d;
- trong một số trạng thái kích thích, và trên đỉnh một số ngọn đồi trong phản ứng.

Vậy là lời hứa của Chương 13 được giữ. Vì cặp ngoài, beryllium thiếu nhiều hơn lithium 1,35 eV, tức nhiều hơn một cặp bình thường đứng riêng, vì hai trong số các cấu hình của nó nằm gần nhau. Cặp ngoài có một cách dễ dàng để giữ xa nhau, và đám mây trung bình không biết cách ấy.

## Bạn kéo liên kết {#sec:mis-pull-three}

Giữa né nhau và phải quyết định chỉ có một phân tử và một khoảng cách. Hãy đi từ bên này sang bên kia ở @fig:mis-pull-h2-again.

::: figure fig:mis-pull-h2-again {fig=q1-14-pull-h2-again width=1 interactive=pull-h2-again}
Bạn kéo $\ce{H2}$ từ 1 đến 10 bohr. Ba năng lượng: một định thức, hai cấu hình với các orbital tốt nhất cho chúng, và tất cả các cấu hình của bộ hàm. Bên phải là hai phần đóng góp trong đường cong thứ hai. Bộ hàm là aug-cc-pVTZ. Trang in cho thấy 3 bohr.
:::

Hãy lần theo ba đường cong.

- *Ở 1,4 bohr*, đường thứ nhất cao hơn đường thứ ba 1,1 eV. Đường thứ hai bớt đi chừng 0,5 eV, chưa được một nửa. Phần còn lại là những kiểu né nhau khác.
- *Ở 3 bohr*, đường thứ nhất đã đi sai. Khoảng cách là 1,8 eV.
- *Ở 10 bohr*, đường thứ hai và đường thứ ba trùng nhau, ở mức của hai nguyên tử. Đường thứ nhất cao hơn 6 eV.

Vậy hai cấu hình chữa *hết* kiểu thứ hai, còn kiểu thứ nhất thì chúng chỉ chữa được một phần. Các phần đóng góp cũng nói như thế (@fig:mis-two-natural-shares). Ở độ dài của liên kết, cấu hình thứ hai góp 1 phần trăm. Ở 10 bohr, mỗi cấu hình góp một nửa.

::: figure fig:mis-two-natural-shares {fig=q1-14-two-natural-shares width=0.95}
Phần đóng góp của hai cấu hình trong $\ce{H2}$ theo khoảng cách. Dưới 2 bohr, một cấu hình chiếm gần hết. Ở xa, hai phần bằng nhau.
:::

::: example ex:mis-h2-far-apart (Mười bohr)
*Câu hỏi.* Với một bộ hàm lớn, một định thức và hai cấu hình cho gì ở 10 bohr?

*Các con số.* Một định thức cho $-0{,}7676\ E_\mathrm{h}$, và hai cấu hình cho $-0{,}9996\ E_\mathrm{h}$. Bộ hàm là aug-cc-pVTZ.

*Kiểm tra.* Hai nguyên tử hydrogen tự do có $2 \times (-\tfrac12) = -1$. Số thứ hai đúng đến 0,01 eV, và chỗ lệch ấy là do bộ hàm. Số thứ nhất cao hơn thật $0{,}2324\ E_\mathrm{h}$, tức 6,3 eV. Thế là nhiều hơn cả liên kết, 4,75 eV.

*Vì sao nó không tệ như ở Chương 11?* Ở đó, đám mây của các nguyên tử giữ nguyên kích thước, và đường cong kết thúc ở $-0{,}71$. Trong một bộ hàm lớn, orbital được chọn dạng của mình, và nó rộng ra, điều này giúp các ion được chút ít. Nhưng không dạng nào của một orbital làm cho các ion biến mất.
:::

## Trường hợp fluorine {#sec:mis-fluorine}

Bây giờ đến dòng kì lạ trong bảng ở @sec:mis-does-not-cancel. $\ce{F2}$ có một cặp mới mà thiếu 3 eV chứ không phải 1 hay 2. Ở đây cả hai kiểu cùng góp phần.

Liên kết của fluorine dài và yếu, và orbital phản liên kết của nó nằm thấp. Vì vậy cấu hình thứ hai góp phần lớn hơn so với ở $\ce{H2}$ tại độ dài của phân tử ấy. Đó là dấu hiệu đầu tiên của việc phải quyết định. Còn quanh liên kết có sáu cặp electron riêng, mỗi nguyên tử ba cặp, chen chúc nhau. Khi cả hai electron của liên kết ở cùng một nguyên tử trong một khoảnh khắc, tất cả các cặp riêng ở đó phải nhường chỗ ngay. Đó là né nhau, nhân lên nhiều lần.

Vậy phân tử này cần cả hai cách chữa. Hai cấu hình giữ được nó lại, nhưng quá yếu: thung lũng sâu 0,7 eV chứ không phải 1,7. Chùm tương tác thêm nhiều cấu hình nhỏ vào một định thức, và với cùng bộ hàm thì đạt 1,5 eV (@ex:mis-four-bonds).

## Đây là kiểu nào? {#sec:mis-which-kind}

@fig:mis-two-kinds-table đặt hai kiểu cạnh nhau.

::: figure fig:mis-two-kinds-table {fig=q1-14-two-kinds-table width=1}
Hai kiểu của điều còn thiếu: bạn gặp chúng ở đâu, nhận ra chúng bằng cách nào, và cái gì chữa được chúng.
:::

Có một cách nhìn đường cong rất đơn giản mà cho biết nhiều điều. Hãy kéo một liên kết ra và so phép tính với sự thật. Nếu hai đường cong đi cạnh nhau, khoảng cách hầu như không đổi, thì các electron né nhau. Nếu chúng rời nhau ra, các electron phải quyết định.

Và có một cách nhìn vào hàm sóng: hãy hỏi chương trình trọng số lớn nhất là bao nhiêu. Nếu một cấu hình có 0,9 hay hơn, định thức là một khởi đầu tốt. Nếu trọng số lớn nhất là 0,6, không sự sửa chữa nhỏ nào là đủ.

::: check chk:mis-kind
1. @fig:mis-check-kind có bốn cặp đường cong. Ở cặp nào các electron phải quyết định?
2. Ion $\ce{HeH+}$ khi kéo ra xa là He và H⁺. Vì sao với $\ce{HeH+}$, một định thức làm việc tốt ở mọi khoảng cách?
3. Hai electron *cùng* spin ở trong hai nguyên tử hydrogen cách xa nhau. Ở đây một định thức có làm việc tốt không?
4. Một chương trình nói: trọng số lớn nhất 0,52, số tiếp theo 0,47. Người dùng vẫn đi tiếp với một phương pháp thêm nhiều trọng số nhỏ vào một định thức. Bạn nói gì với người ấy?
:::

::: figure fig:mis-check-kind {fig=q1-14-check-kind width=1}
Dành cho câu 1. Năng lượng theo khoảng cách: nét liền là tất cả các cấu hình, nét đứt là một định thức. Mức không là năng lượng của hai mảnh khi ở xa nhau. Với $\ce{F2}$, đường nét liền tính bằng chùm tương tác. Nó dừng ở 3,8 bohr, vì ra xa hơn thì phương pháp này cũng hỏng. Được tính riêng cho sách này.
:::
