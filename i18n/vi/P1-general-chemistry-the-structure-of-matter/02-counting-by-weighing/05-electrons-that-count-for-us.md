---
title: Những electron đếm hộ ta
source: content/P1-general-chemistry-the-structure-of-matter/02-counting-by-weighing/05-electrons-that-count-for-us.md
source_hash: a3cf878d
translator: agent:vi-2026-12
reviewed_by: ""
---

Trong @sec:the-mole, bạn đã tạm tin một con số: 1 u bằng $\const[4]{m_u}$. Từ đó đến giờ, mọi phép đếm hạt đều dựa vào nó. Thìa muối của bạn có thật $5\times10^{22}$ cặp ion không? Chỉ khi con số ấy đúng.

Chúng tôi đã hứa là bạn sẽ tự đo nó. Đặt một nguyên tử lên cân thì không xong. Nhưng có một thứ đi qua từng cái một và để lại dấu vết mà một đồng hồ đo rẻ tiền cũng đọc được. Đó là electron.

Bạn chọn trước đã. Một viên pin 9 V đẩy 60 mA qua sợi dây, một dòng điện nhỏ. Trong một giây có bao nhiêu electron đi qua: vài nghìn, vài tỉ, hay nhiều hơn số người trên Trái Đất?

## Một đồng hồ đo và một đồng hồ bấm giờ

Dòng điện là điện tích đi qua trong mỗi giây. Một ampe là một culông mỗi giây. Vậy khi một dòng điện đều $I$ chạy trong thời gian $t$, điện tích là
$$ Q = I\,t. $$ {#eq:mol-charge}
Đồng hồ nước cũng vậy: số lít mỗi phút, nhân với số phút.

Mà electron nào cũng mang cùng một điện tích, $e = \const[4]{e}$. Chương 4 kể người ta tìm ra nó thế nào. Vậy hãy làm với điện tích như bạn đã làm với túi xu: lấy tất cả chia cho một cái. Cho 60,0 mA chạy trong mười phút. Điện tích là $\qty{0.0600}{A} \times \qty{600}{s} = \qty{36.0}{C}$, và số electron là
$$ \frac{Q}{e} = \frac{\qty{36.0}{C}}{\const[4]{e}} = \qty{2.25e20}{}. $$
Mỗi giây có $3{,}7\times10^{17}$ electron đi qua, chia cho mỗi người trên Trái Đất được 46 triệu. Câu trả lời thứ ba đúng.

Khi làm thật, dòng điện không đứng yên. Viên pin nhỏ đuối dần. Khi đó người ta đọc đồng hồ cứ 30 s một lần, và coi mỗi nửa phút như một đoạn ngắn có dòng điện đều. Trong @fig:mol-current-log bạn thấy hai mươi số đo và hai mươi hình chữ nhật. Diện tích mỗi hình là một điện tích, và tất cả diện tích cộng lại là điện tích của cả lần đo.

::: figure fig:mol-current-log {fig=p1-02-current-log width=1}
Hai mươi giá trị của một dòng điện giảm chậm. Mô phỏng, không phải số đo. Dải đậm ứng với 1,81 C, cả hai mươi dải cộng lại là 36,0 C. Lấy dòng điện trung bình nhân 600 s cũng ra như vậy.
:::

## Hai electron, một phân tử

Bây giờ phải để electron làm ra một thứ mà ta đếm được bằng mol. Hãy cho chúng làm ra một chất khí.

Có hai cây bút chì gọt nhọn cả hai đầu. Một đầu của mỗi cây nhúng trong nước có pha ít soda giặt (washing soda, tức sodium carbonate, natri cacbonat), đầu kia nối với viên pin. Cực âm đẩy electron vào một trong hai cây. Chúng chạy xuống theo ruột than chì, và ở đầu nhọn ướt chúng gặp nước. @fig:mol-electrons-to-hydrogen vẽ việc chúng làm ở đó.

::: figure fig:mol-electrons-to-hydrogen {fig=p1-02-electrons-to-hydrogen width=1}
Ở đầu nhọn của cây bút chì âm. Hai electron và hai phân tử nước làm ra một phân tử hydrogen và hai ion hydroxide (hiđroxit). Các ion ở lại trong nước, còn hydrogen bay ra thành khí.
:::

Bằng kí hiệu:
$$ \ce{2H2O + 2e- -> H2 + 2OH-}. $$ {#eq:mol-hydrogen}
Hãy kiểm lại như người làm kế toán. Bên nào cũng có bốn nguyên tử hydrogen và hai nguyên tử oxygen. Bên nào cũng có hai điện tích âm. Vậy cứ *hai* electron ta được *một* phân tử hydrogen. Dùng dòng điện để tách một chất ra gọi là [điện phân]{.idx}.

Ở cây bút chì kia, nước nhường electron và oxygen sinh ra. Ta không cần khí ấy, và phải giữ nó ở ngoài ống. Nhưng ta cần các electron của nó, như @fig:mol-battery-circuit cho thấy. Pin, đồng hồ đo, hai cây bút chì và nước làm thành một vòng kín. Bao nhiêu electron qua đồng hồ trong một giây thì cũng bấy nhiêu electron vào cây bút chì âm trong giây ấy. Vì thế đồng hồ đếm được dù nằm xa chỗ sủi bọt. Pin không làm ra electron. Nó đẩy chúng chạy vòng.

::: figure fig:mol-battery-circuit {fig=p1-02-battery-circuit width=1}
Một vòng kín. Trong bất cứ khoảng thời gian nào, số electron đi vào ở bên trái cũng bằng số electron đi ra ở bên phải và qua đồng hồ. Trong nước thì các ion di chuyển, và chúng mang cùng điện tích ấy.
:::

@fig:mol-battery-setup vẽ tất cả trên mặt bàn. Ở đó đồng hồ đo không nằm ngay trong vòng. Trong vòng là năm điện trở mắc song song, gộp lại có 20 ôm, và đồng hồ đọc điện áp trên chúng. Chia điện áp ấy cho 20 ôm thì được dòng điện. Một cái ống đứng trùm lên cây bút chì âm, miệng hở chìm dưới nước. Đó là vỏ của một ống tiêm nhựa. Hydrogen dâng lên trong ống và đẩy nước xuống, và vạch chia cho biết thể tích.

::: figure fig:mol-battery-setup {fig=p1-02-battery-setup width=1}
Một viên pin, năm điện trở với đồng hồ đo mắc hai đầu, một cái ống có vạch chia và hai cây bút chì trong nước. Chỉ cây bút chì âm nằm dưới ống. Oxygen của cây kia bay ra ngoài không khí.
:::

::: remark rem:mol-battery-not-yet (Xin đừng lắp nó theo trang này)
Hydrogen cháy được, và nếu có oxygen trong cùng một ống thì nó có thể nổ. Mục này chỉ giải thích ý tưởng. Hướng dẫn, kèm các giới hạn và quy tắc an toàn, có trang riêng ở cuối chương.
:::

## Cùng một chất khí, đếm hai lần

Đo xong, ta biết hydrogen từ hai phía. Electron cho số phân tử. Thể tích cho lượng chất tính bằng mol, vì một mol khí chiếm 24,79 L ở 25 °C và \qty{1}{bar}. Chia số thứ nhất cho số thứ hai, bạn được số hạt trong một mol.

Còn vướng một điều. Khí đứng trên mặt nước, nên một phần của nó *chính là* nước, ở dạng hơi. Ở 25 °C, hơi nước có áp suất 3,17 kPa [@nistwatervapour2026]. Không khí bên ngoài ép với áp suất \qty{1}{bar}, tức 100 kPa. Phân tử nào cũng góp phần như nhau vào áp suất, như Chương 13 sẽ cho thấy. Vậy cứ 100 phân tử trong ống thì 3,17 là nước, và 96,83 là hydrogen.

::: derivation der:mol-battery (Số hạt trong một mol, từ một viên pin) {lean="none: thương của hai phép đếm, trong đó có những số đo"}
Cho điện tích $Q$ đi qua nước. Theo @eq:mol-hydrogen, nó làm ra
$$ N = \frac{Q}{2e} $$
phân tử hydrogen. Gọi $V$ là thể tích trong ống, $p$ là áp suất của không khí và $p_\mathrm{w}$ là áp suất của hơi nước. Nếu bỏ hơi nước đi, khí có thể tích $V_\mathrm{dry} = V\,(p-p_\mathrm{w})/p$. Đó là lượng chất
$$ n = \frac{V_\mathrm{dry}}{V_\mathrm{m}}. $$
Số hạt trong một mol là số hạt chia cho lượng chất:
$$ N_\mathrm{A} = \frac{N}{n} = \frac{Q/2e}{V_\mathrm{dry}/V_\mathrm{m}}. $$ {#eq:mol-battery}
:::

::: example ex:mol-battery (Một lần đo, từ số đo đến con số)
Một ống ở 25 °C và 100 kPa có 4,8 mL khí sau 600 s, dòng điện trung bình là 60,0 mA. Các số liệu này là mô phỏng. Điện tích là \qty{36.0}{C}. Số phân tử hydrogen, đếm qua electron, là
$$ N = \frac{\qty{36.0}{C}}{2 \times \const[4]{e}} = \qty{1.12e20}{}. $$
Tính theo thể tích thì hydrogen có $V_\mathrm{dry} = \qty{4.8}{mL} \times 0{,}9683 = \qty{4.65}{mL}$, tức
$$ n = \frac{\qty{4.65e-3}{L}}{\qty{24.79}{L/mol}} = \qty{1.88e-4}{mol}. $$
Chia hai số cho nhau, giữ mọi chữ số đến cuối:
$$ N_\mathrm{A} = \frac{\qty{1.123e20}{}}{\qty{1.875e-4}{mol}} = \qty{5.99e23}{}\ \unit{mol^{-1}}. $$
Giá trị trong bảng là $\const[4]{N_A}$. Nếu quên hơi nước thì kết quả là $5{,}80\times10^{23}$.
:::

Lật ngược lại, bạn có khối lượng của một nguyên tử. Một gam chia cho $5{,}99\times10^{23}$ là $1{,}67\times10^{-24}$ g. Đó là 1 u, con số bạn đã tạm tin. Một viên pin, một đồng hồ và một cái ống đã kiểm tra nó.

::: remark rem:mol-what-is-tested (Bạn đo cái gì khi đáp án đã được ấn định?)
Từ năm 2019, số hạt trong một mol là số chính xác, và điện tích của electron cũng vậy. Thế thì còn gì để đo?

Bạn đã đếm cùng một chất khí theo hai cách. Một cách dùng điện tích. Cách kia dùng thể tích mol, và người ta tìm ra thể tích mol bằng cách cân các chất khí. Không có gì trong định nghĩa bắt hai phép đếm của bạn phải khớp nhau. Nếu chúng khớp, thì electron, phân tử và cái cân kể cùng một câu chuyện. Nếu không, thì một số đo của bạn sai, hoặc một ý nghĩ của chúng ta sai. Có thể có những electron không làm ra hydrogen: ta đã giả thiết rằng electron nào cũng làm.
:::

## Con số chắc đến đâu?

Kết quả là 5,99, trong bảng là 6,02. Như vậy là giỏi hay là may? Hãy hỏi từng số đo xem nó có thể sai bao nhiêu.

Bắt đầu với thể tích. Vỏ ống tiêm đứng lộn ngược, nên các số của nó tăng dần xuống dưới, như trong @fig:mol-reading-the-scale. Bạn đọc điểm thấp nhất của mặt cong, mắt đặt ngang với nó. Ta cho nó sai số 0,1 mL, bằng nửa khoảng cách giữa hai vạch. So với 4,8 mL, đó là 2,1 phần trăm. Trong @eq:mol-battery, thể tích nằm dưới dấu gạch, nên 2,1 phần trăm ở $V$ làm kết quả xê dịch 2,1 phần trăm.

::: figure fig:mol-reading-the-scale {fig=p1-02-reading-the-scale width=0.8}
Mặt nước trong vỏ ống tiêm. Điểm thấp nhất ở 4,8 mL. Dải tô màu rộng 0,1 mL về mỗi phía.
:::

Làm như thế với các số đo khác. Ta cho đồng hồ đo sai 2 phần trăm, đồng hồ bấm giờ sai 2 s trong 600 s, áp suất sai 1 kPa. Nhiệt độ sai 2 K thì gây hại hai lần. Nó làm thể tích khí thay đổi 0,7 phần trăm. Và bạn trừ đi một áp suất hơi nước sai, thế là thêm 0,4 nữa. Năm thanh đầu của @fig:mol-error-budget là các câu trả lời.

::: figure fig:mol-error-budget {fig=p1-02-error-budget width=1}
Bảng kê sai số của lần đo. Mỗi thanh cho biết kết quả xê dịch bao nhiêu khi một số đo sai đi mức ghi bên cạnh. Thanh cuối gộp tất cả.
:::

Gộp lại thì được bao nhiêu? Tổng của cả năm là 6,5 phần trăm. Nhưng muốn thế thì năm số đo đều phải xấu và đều đẩy về cùng một phía. Thường thì cái này đẩy lên, cái kia đẩy xuống. Với những sai số độc lập, cái này không liên quan gì đến cái kia, có một quy tắc: cộng các bình phương rồi lấy căn:
$$ \sqrt{\qty{2.1}{}^2 + \qty{2.0}{}^2 + \qty{1.1}{}^2 + \qty{1.0}{}^2 + \qty{0.3}{}^2} = \qty{3.3}{}\ \text{phần trăm}. $$ {#eq:mol-budget}
Đó là quy tắc của người đi bộ: đi 3 km về phía đông rồi 4 km về phía bắc thì bạn cách nhà 5 km, chứ không phải 7. Trong @fig:mol-walk-of-errors, bạn có thể đi chuyến ấy với năm sai số của ta. Hai bước đầu đưa bạn đi gần hết quãng. Bước cuối, của đồng hồ bấm giờ, hầu như không đưa bạn đi xa thêm.

::: figure fig:mol-walk-of-errors {fig=p1-02-walk-of-errors width=0.8}
Năm sai số tính bằng phần trăm, vẽ thành những bước đi. Trên: tất cả về một hướng, cách chỗ xuất phát 6,5. Dưới: mỗi bước vuông góc với đoạn đã đi được, cách chỗ xuất phát 3,3.
:::

Vậy kết quả của ta là $(5{,}99 \pm 0{,}20)\times10^{23}$, và giá trị thật nằm gọn bên trong. Bảng kê còn cho bạn biết nên bỏ công vào đâu. Đồng hồ bấm giờ hoàn hảo cũng chẳng làm thay đổi gì mà bạn nhìn ra được. Một cái ống đọc được đến 0,05 mL thì kéo 3,3 xuống còn 2,7 phần trăm.

## Mười nghìn gian bếp

Bạn không thể làm thí nghiệm mười nghìn lần. Một chương trình thì được, và @fig:mol-ten-thousand-tables là kết quả của nó.

::: simulation sim:mol-battery-mole (Mười nghìn gian bếp) {sim=battery-mole}
Chương trình biết con số thật. Trong mỗi gian bếp ảo, nó làm ra lượng khí của lần đo trên, rồi cho mỗi số đo một sai số ngẫu nhiên lớn cỡ trong bảng kê. Sau đó nó tính số hạt trong một mol, như bạn đã làm. Không có người nào làm những lần đo này.

Trung bình là $6{,}03\times10^{23}$ và độ tản mát là 3,3 phần trăm, như trong @eq:mol-budget. Khoảng hai phần ba số gian bếp cách giá trị thật không quá một lần độ tản mát. Trong những gian bếp cẩn thận này, không có khí nào bị mất.
:::

::: figure fig:mol-ten-thousand-tables {fig=p1-02-ten-thousand-tables width=1}
Kết quả của 10 000 gian bếp mô phỏng. Các cột tô đặc là của người đọc cẩn thận. Hai đường viền là chính những gian bếp ấy, mỗi bên mắc một lỗi: quên hơi nước, hoặc không chờ trước khi đo.
:::

Hãy nhìn hai đường viền trong hình. Hai quả chuông ấy hẹp gần bằng quả thứ nhất, nhưng chúng đứng sai chỗ. Người quên hơi nước ra kết quả thấp hơn 3 phần trăm, ở gian bếp nào cũng thế. Chạy thêm nhiều lần không chữa được. Trung bình của mười nghìn kết quả sai vẫn là một kết quả sai.

Lỗi thứ hai khó thấy hơn. Nước hoà tan một ít hydrogen, nhiều nhất \qty{0.00078}{mol} mỗi lít ở \qty{1}{bar} [@nisthydrogenwater2026]. Nghe thì chẳng đáng gì. Vậy mà 25 mL nước quanh cây bút chì có thể nuốt nửa mililít trong 4,8 mL của ta. @fig:mol-volume-against-time cho thấy cách chữa: để dòng điện chạy năm phút trước khi đặt ống lên trên cây bút chì. Lúc đó nước đã gần bão hoà khí.

::: figure fig:mol-volume-against-time {fig=p1-02-volume-against-time width=1}
Hydrogen trong ống, mô phỏng. Đường nét đứt gồm toàn bộ khí sinh ra. Nước uống mất bao nhiêu và nhanh chừng nào là do chúng tôi đoán: 25 mL nước, và phần lớn là trong năm phút đầu. Chỉ một lần đo thật mới nói được là đoán có đúng không.
:::

Có chờ thì trong chương trình vẫn mất 3 phần trăm, không chờ thì mất 9 phần trăm. Khí bị mất làm $V$ quá nhỏ, nên số hạt trong một mol ra quá lớn. Điều này không nằm trong 3,3 phần trăm của bảng kê. Nó không phải ngẫu nhiên: lúc nào nó cũng đẩy về cùng một phía, nên một lần đo cẩn thận rất có thể ra gần 6,2. Nếu có lúc nào bạn được 7 thay vì 6, hãy đi tìm bọt khí trước khi nghi ngờ nguyên tử.

Còn nếu 3 phần trăm chưa đủ tốt? Ống tốt hơn sẽ cho bạn thêm một chữ số. Muốn có tám chữ số, người ta bỏ hẳn chất khí và đếm nguyên tử trong một quả cầu silicon (silic). Chuyện đó ở @sec:eight-atoms-in-a-cube.

::: check chk:electrons-that-count-for-us
1. Dòng điện \qty{100}{mA} chạy trong một phút. Bao nhiêu electron đi qua, và chúng làm ra được bao nhiêu phân tử hydrogen?
2. Hai dây bị nối nhầm, và ống gom oxygen. Một phân tử $\ce{O2}$ cần bốn electron. Sau 600 s với 60,0 mA, bạn dự đoán thể tích chừng bao nhiêu?
3. Có người được $6{,}7\times10^{23}$. Cách giải thích nào hợp hơn: quên hơi nước, hay bọt khí đi trượt ra ngoài ống?
4. Một cô bạn mua đồng hồ bấm giờ chính xác đến 0,01 s. Con số 3,3 phần trăm sẽ ra sao?
5. Vì sao đồng hồ đo có thể nằm ở đầu kia căn phòng?
:::
